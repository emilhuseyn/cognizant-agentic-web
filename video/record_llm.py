"""Record the assistant scenes (3 to 8 of docs/VIDEO-SCRIPT.md) on the hosted Triage Desk.

Usage: double-click video/record_llm.cmd, or run `py video/record_llm.py`.

A Chrome window opens on the Triage Desk with AI model settings open. Paste your own model key
(Otari) there and press "Save and start". The script never reads the key: it only checks whether
one is set. Then it runs the demo by itself and records it: the question, the consent card, the
desk's answer, the proposed decision, Apply, and the OpenVEX download. When it finishes, the
browser profile that holds the key is deleted.

Writes video/out/scene-llm.webm and video/out/scene-llm.json (the moments, for editing).
"""
import json
import os
import shutil
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

from common import POINTER_JS, SIZE, TRIAGE, Clock, glide_to, smooth_scroll_to

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
PROFILE = HERE / "profile"
QUESTION = "We render lanternmd only from our own authors' posts, with html left off. Does LANTERN-2026-0001 apply to us?"
FOLLOW_UP = "Record that decision."
RETRY = "Please propose that not_affected decision on the page now."

TRACE_JS = """
window.__ev = () => { const e = window.__nsweb.engine.trace.export(); return e.spans || e.events || e; };
window.__mark = () => window.__ev().length;
window.__runDone = (start) => window.__ev().slice(start).some(s => s.phase === 'end' && s.kind === 'run');
"""


def has_key(page):
    try:
        return page.evaluate("() => { const e = window.__nsweb && window.__nsweb.engine; return !!(e && e.byokKey && e.byokKey !== 'demo'); }")
    except Exception:
        return False


def pending_card(page):
    cards = page.locator("#ns-msgs .ns-consent:has(button)")
    return cards.last if cards.count() else None


def ask(page, clock, text, label):
    page.evaluate(TRACE_JS)
    start = page.evaluate("window.__mark()")
    glide_to(page, "#ns-input", 0.3, 0.5, steps=30)
    page.click("#ns-input")
    page.keyboard.type(text, delay=38)
    page.wait_for_timeout(500)
    page.keyboard.press("Enter")
    clock.mark(f"{label}-asked")
    deadline = time.monotonic() + 420
    while time.monotonic() < deadline:
        page.wait_for_timeout(700)
        card = pending_card(page)
        if card is not None:
            clock.mark(f"{label}-card")
            box = card.bounding_box()
            if box:
                page.mouse.move(box["x"] + box["width"] * 0.6, box["y"] + 20, steps=30)
            page.wait_for_timeout(4500)
            wrong = card.locator(".consent-warning").count() > 0
            button = card.locator("button", has_text="Decline" if wrong else "Allow").first
            b = button.bounding_box()
            if b:
                page.mouse.move(b["x"] + b["width"] / 2, b["y"] + b["height"] / 2, steps=20)
                page.wait_for_timeout(500)
            button.click()
            clock.mark(f"{label}-{'declined-wrong-desk' if wrong else 'allowed'}")
            continue
        if page.evaluate("(s) => window.__runDone(s)", start):
            clock.mark(f"{label}-answered")
            return True
    clock.mark(f"{label}-timeout")
    return False


def last_reply(page):
    try:
        return page.evaluate("() => { const b = [...document.querySelectorAll('#ns-msgs > .ns-msg.bot:not(.ns-consent)')]; return b.length ? b[b.length - 1].innerText.slice(0, 600) : ''; }")
    except Exception:
        return ""


def show_answer(page, clock, label, seconds=9):
    msgs = page.locator("#ns-msgs")
    box = msgs.bounding_box()
    if not box:
        return
    page.mouse.move(box["x"] + box["width"] * 0.5, box["y"] + box["height"] * 0.5, steps=20)
    # Bring the start of the newest answer into view, then read down through it.
    page.evaluate("""() => {
      const m = document.querySelector('#ns-msgs');
      const bots = [...m.querySelectorAll(':scope > .ns-msg.bot:not(.ns-consent)')];
      const last = bots[bots.length - 1];
      if (last) m.scrollTop = Math.max(0, last.offsetTop - m.offsetTop - 12);
    }""")
    clock.mark(f"{label}-shown")
    steps = int(seconds / 1.5)
    for _ in range(steps):
        page.wait_for_timeout(1500)
        page.mouse.wheel(0, 90)


def main():
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "_tmp_llm"
    ok = False
    notes = {}
    with sync_playwright() as p:
        ctx = p.chromium.launch_persistent_context(
            str(PROFILE), channel="chrome", headless=False, viewport=SIZE,
            record_video_dir=str(tmp), record_video_size=SIZE, accept_downloads=True,
            device_scale_factor=1, args=["--force-device-scale-factor=1", "--high-dpi-support=1"],
        )
        # The video starts with the browser's first page: count every mark from here.
        clock = Clock()
        try:
            ctx.add_init_script(POINTER_JS)
            page = ctx.pages[0] if ctx.pages else ctx.new_page()
            page.goto(TRIAGE)
            page.wait_for_function("document.querySelectorAll('#finding-rows tr').length > 10", timeout=90000)
            if not has_key(page):
                page.evaluate("document.querySelector('#assistant').scrollIntoView({block:'start'}); const s = document.querySelector('.ns-settings'); if (s) s.open = true;")
                print("\n>>> In the Chrome window: paste your Otari key in AI model settings and press 'Save and start'.", flush=True)
                print(">>> Waiting up to 20 minutes. Nothing else to do after that.\n", flush=True)
            deadline = time.monotonic() + float(os.environ.get("RECORDER_WAIT_SECONDS", "1200"))
            while not has_key(page):
                if time.monotonic() > deadline:
                    print("No key was set in 20 minutes. Stopping.", flush=True)
                    return 2
                time.sleep(2)
            print("Key is set. Recording the demo now; please do not touch the window.", flush=True)
            page.wait_for_function("document.querySelectorAll('#finding-rows tr').length > 10", timeout=90000)
            page.evaluate("const s = document.querySelector('.ns-settings'); if (s) s.open = false; window.scrollTo(0, 0);")
            page.wait_for_timeout(1500)
            clock.mark("start")
            smooth_scroll_to(page, "#agent-app", offset=-8, duration_ms=2200)
            page.wait_for_timeout(800)
            if not ask(page, clock, QUESTION, "q1"):
                return 3
            show_answer(page, clock, "q1")
            if not ask(page, clock, FOLLOW_UP, "q2"):
                return 3
            show_answer(page, clock, "q2", seconds=4)
            proposals = lambda: page.locator("#proposal-list .proposal").count()
            for _ in range(10):
                if proposals():
                    break
                page.wait_for_timeout(500)
            if not proposals():
                notes["q2_reply"] = last_reply(page)
                clock.mark("retry-propose")
                if not ask(page, clock, RETRY, "q3"):
                    return 3
                show_answer(page, clock, "q3", seconds=3)
            if not proposals():
                notes["last_reply"] = last_reply(page)
                clock.mark("no-proposal")
                print("The assistant made no proposal this time. Run it again.", flush=True)
                return 4
            smooth_scroll_to(page, "#proposals", offset=-20, duration_ms=2000)
            page.wait_for_timeout(2500)
            glide_to(page, "#proposal-list .proposal >> nth=0 >> button:has-text('Apply this decision')", steps=30)
            page.wait_for_timeout(700)
            page.click("#proposal-list .proposal >> nth=0 >> button:has-text('Apply this decision')")
            clock.mark("applied")
            page.wait_for_timeout(800)
            smooth_scroll_to(page, "#decisions", offset=-20, duration_ms=1600)
            page.wait_for_timeout(1500)
            glide_to(page, "#vex-author", steps=25)
            page.click("#vex-author")
            page.keyboard.type("harbor-notes team", delay=60)
            glide_to(page, "#export-vex", steps=20)
            page.wait_for_timeout(400)
            with page.expect_download() as dl:
                page.click("#export-vex")
            dl.value.save_as(str(OUT / "harbor-notes.openvex.json"))
            clock.mark("downloaded")
            page.wait_for_timeout(3500)
            clock.mark("end")
            ok = True
            return 0
        finally:
            video = ctx.pages[0].video if ctx.pages else None
            ctx.close()
            if video:
                shutil.move(video.path(), OUT / "scene-llm.webm")
            shutil.rmtree(tmp, ignore_errors=True)
            # The profile holds the visitor's key: delete it.
            shutil.rmtree(PROFILE, ignore_errors=True)
            (OUT / "scene-llm.json").write_text(json.dumps({"ok": ok, "marks": clock.marks, "notes": notes}, indent=2, ensure_ascii=False), encoding="utf-8")
            print("Saved video/out/scene-llm.webm" if video else "No video saved.", flush=True)


if __name__ == "__main__":
    sys.exit(main())
