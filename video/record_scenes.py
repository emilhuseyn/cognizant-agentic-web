"""Record the demo scenes that need no model key (scenes 1, 2, 9 and 10 of docs/VIDEO-SCRIPT.md).

Usage: py video/record_scenes.py
Writes video/out/scene-01.webm ... and video/out/scenes-keyfree.json with the moments to keep.
"""
import json
import shutil
from pathlib import Path

from playwright.sync_api import sync_playwright

from common import CHECKS, DESK, KIT, POINTER_JS, SIZE, TRIAGE, Clock, glide, glide_to, smooth_scroll_by, smooth_scroll_to

OUT = Path(__file__).resolve().parent / "out"


def wait_findings(page):
    page.wait_for_function("document.querySelectorAll('#finding-rows tr').length > 10", timeout=60000)


def scene_01(page, clock):
    page.goto(TRIAGE)
    wait_findings(page)
    page.wait_for_timeout(500)
    clock.mark("start")
    glide(page, 640, 400, 10)
    page.wait_for_timeout(1500)
    glide_to(page, ".topbar h1", steps=40)
    page.wait_for_timeout(3500)
    glide_to(page, "#check-status", 0.3, 0.5, steps=40)
    page.wait_for_timeout(6000)
    clock.mark("end")


def scene_02(page, clock):
    page.goto(TRIAGE)
    wait_findings(page)
    page.wait_for_timeout(500)
    clock.mark("start")
    page.wait_for_timeout(800)
    smooth_scroll_to(page, "#findings", offset=-20, duration_ms=2200)
    page.wait_for_timeout(1200)
    glide_to(page, "#finding-rows tr:first-child td:nth-child(2) a", steps=35)
    page.wait_for_timeout(2500)
    glide_to(page, ".desk-tag", steps=40)
    page.wait_for_timeout(3000)
    smooth_scroll_by(page, 380, duration_ms=2500)
    glide_to(page, ".desk-tag >> nth=1", steps=30)
    page.wait_for_timeout(3500)
    clock.mark("end")


def scene_09(page, clock):
    page.goto(DESK)
    page.wait_for_selector(".advisory")
    page.wait_for_timeout(500)
    clock.mark("start")
    page.wait_for_timeout(1200)
    glide_to(page, "#check-version", steps=30)
    page.click("#check-version")
    page.keyboard.type("3.0.2", delay=140)
    glide_to(page, "#check-form button", steps=20)
    page.wait_for_timeout(300)
    page.click("#check-form button")
    page.wait_for_timeout(2500)
    smooth_scroll_to(page, "#adv-LANTERN-2026-0001", offset=-30, duration_ms=2200)
    glide_to(page, "#adv-LANTERN-2026-0001 .cols", 0.25, 0.35, steps=40)
    page.wait_for_timeout(3500)
    clock.mark("desk-done")
    page.goto(KIT)
    page.wait_for_function("document.querySelector('#desk-json').value.length > 100")
    page.wait_for_timeout(400)
    clock.mark("kit-start")
    page.wait_for_timeout(1200)
    glide_to(page, "#kit-validate", steps=35)
    page.wait_for_timeout(400)
    page.click("#kit-validate")
    page.wait_for_timeout(600)
    smooth_scroll_to(page, "#kit-result", offset=-420, duration_ms=1200)
    glide_to(page, "#kit-result", 0.2, 0.5, steps=25)
    page.wait_for_timeout(3500)
    clock.mark("end")


def scene_10(page, clock):
    page.goto(CHECKS)
    page.wait_for_function("[...document.querySelectorAll('.verdict')].length === 7 && [...document.querySelectorAll('.verdict')].every(v => v.textContent === 'PASS')", timeout=60000)
    page.wait_for_timeout(500)
    clock.mark("start")
    page.wait_for_timeout(1500)
    glide_to(page, ".verdict >> nth=0", steps=30)
    page.wait_for_timeout(1500)
    smooth_scroll_by(page, 700, duration_ms=4000)
    glide_to(page, ".verdict >> nth=4", steps=30)
    page.wait_for_timeout(1500)
    smooth_scroll_by(page, 700, duration_ms=3000)
    page.wait_for_timeout(2500)
    clock.mark("end")


SCENES = [("scene-01", scene_01), ("scene-02", scene_02), ("scene-09", scene_09), ("scene-10", scene_10)]


def main():
    OUT.mkdir(exist_ok=True)
    marks = {}
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome")
        for name, fn in SCENES:
            print(name, flush=True)
            tmp = OUT / f"_tmp_{name}"
            ctx = browser.new_context(viewport=SIZE, record_video_dir=str(tmp), record_video_size=SIZE)
            ctx.add_init_script(POINTER_JS)
            page = ctx.new_page()
            clock = Clock()
            fn(page, clock)
            video = page.video
            ctx.close()
            target = OUT / f"{name}.webm"
            shutil.move(video.path(), target)
            shutil.rmtree(tmp, ignore_errors=True)
            marks[name] = clock.marks
        browser.close()
    (OUT / "scenes-keyfree.json").write_text(json.dumps(marks, indent=2), encoding="utf-8")
    print("done", flush=True)


if __name__ == "__main__":
    main()
