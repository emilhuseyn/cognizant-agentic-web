"""Shared helpers for recording the demo video with Playwright.

The recorder shows a visible pointer (headless video has no mouse cursor) and moves, scrolls and
types at a human pace, so the footage reads like a person using the real site.
"""
import time

TRIAGE = "https://emilhuseyn.github.io/cognizant-agentic-web/"
DESK = "https://lanternmd-desk.vercel.app/"
KIT = TRIAGE + "kit.html"
CHECKS = TRIAGE + "checks.html"
SIZE = {"width": 1280, "height": 800}

POINTER_JS = """
(() => {
  if (window.__pointerInstalled) return;
  window.__pointerInstalled = true;
  const add = () => {
    const dot = document.createElement('div');
    dot.id = '__pointer';
    dot.style.cssText = 'position:fixed;z-index:2147483647;width:18px;height:18px;margin:-9px 0 0 -9px;'
      + 'border-radius:50%;background:rgba(242,183,5,.85);border:2px solid #fff;box-shadow:0 0 0 1px #333;'
      + 'pointer-events:none;left:-40px;top:-40px;transition:transform .12s';
    document.documentElement.appendChild(dot);
    document.addEventListener('mousemove', e => { dot.style.left = e.clientX + 'px'; dot.style.top = e.clientY + 'px'; }, true);
    document.addEventListener('mousedown', () => { dot.style.transform = 'scale(.7)'; }, true);
    document.addEventListener('mouseup', () => { dot.style.transform = 'scale(1)'; }, true);
  };
  if (document.documentElement) add(); else document.addEventListener('DOMContentLoaded', add);
})();
"""


class Clock:
    """Marks named moments, in seconds from the start of a page's video."""

    def __init__(self):
        self.t0 = time.monotonic()
        self.marks = []

    def mark(self, name):
        self.marks.append({"name": name, "t": round(time.monotonic() - self.t0, 2)})
        print(f"  {self.marks[-1]['t']:7.2f}s  {name}", flush=True)


def glide(page, x, y, steps=25):
    page.mouse.move(x, y, steps=steps)


def glide_to(page, selector, dx=0.5, dy=0.5, steps=30):
    box = page.locator(selector).first.bounding_box()
    if not box:
        return None
    x = box["x"] + box["width"] * dx
    y = box["y"] + box["height"] * dy
    page.mouse.move(x, y, steps=steps)
    return x, y


def smooth_scroll_to(page, selector, offset=-90, duration_ms=1600):
    page.evaluate(
        """([sel, offset, dur]) => new Promise(done => {
          const el = document.querySelector(sel);
          if (!el) return done();
          const start = window.scrollY;
          const end = Math.max(0, start + el.getBoundingClientRect().top + offset);
          const t0 = performance.now();
          const step = now => {
            const k = Math.min(1, (now - t0) / dur);
            const e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
            window.scrollTo(0, start + (end - start) * e);
            if (k < 1) requestAnimationFrame(step); else done();
          };
          requestAnimationFrame(step);
        })""",
        [selector, offset, duration_ms],
    )


def smooth_scroll_by(page, dy, duration_ms=1400):
    page.evaluate(
        """([dy, dur]) => new Promise(done => {
          const start = window.scrollY, t0 = performance.now();
          const step = now => {
            const k = Math.min(1, (now - t0) / dur);
            const e = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
            window.scrollTo(0, start + dy * e);
            if (k < 1) requestAnimationFrame(step); else done();
          };
          requestAnimationFrame(step);
        })""",
        [dy, duration_ms],
    )
