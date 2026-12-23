"""Assemble the demo video from the recorded scenes, Emil's voice lines and English subtitles.

Usage:
  py video/assemble.py                         # silent preview (gap card if the assistant scenes are missing)
  py video/assemble.py --voice video/out/voice-lines.json

voice-lines.json (made by video/split_voice.py from Emil's recording):
  {"audio": "<path to his recording>", "lines": [{"n": 1, "start": 0.4, "end": 9.8}, ...]}
Each line n is placed at the start of its scene. A scene lasts as long as its footage or its line,
whichever is longer; when the line is longer, the scene's last frame is held. Waits for the model are
sped up and labelled "sped up" on screen, as the 17 Dec office-hour FAQ asks.

Writes video/out/maintainer-desk.mp4 and video/out/maintainer-desk.srt.
"""
import argparse
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
WORK = OUT / "_work"
FONT = "C\\:/Windows/Fonts/segoeui.ttf"
FPS = 30
W, H = 1280, 800

SUBTITLES = {
    1: "Every scanner alert raises one question. Does this bug really affect my app? I'm Emil, I study software supply chain security. This is Maintainer Desk.",
    2: "This is the Triage Desk. It reads my dependency files. OSV.dev says which advisories hit each version. Two of these packages have a maintainer desk.",
    3: "I ask about one advisory, in plain words.",
    4: "The assistant wants to ask the package's maintainers. Their desk is another website. So my browser asks me first, and shows what it will send.",
    5: "The desk's agents run here, in my browser, with my own key. The desk has no server and never sees my key. The answer: not affected, because html is off.",
    6: "The assistant only proposes a decision. Nothing is saved until I apply it.",
    7: "My decisions download as OpenVEX, a file security tools already read.",
    8: "For maintainers, this is the desk. Each advisory says when it really applies. The Desk Kit builds a desk from one JSON file.",
    9: "Every partner contact needs my approval, and these spec checks run live. Maintainer Desk: security advisories that answer back.",
}


def run(args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"ffmpeg failed: {' '.join(args)}\n{r.stderr[-2000:]}")


def mark(marks, name):
    for m in marks:
        if m["name"] == name:
            return m["t"]
    raise KeyError(name)


class Timeline:
    def __init__(self):
        self.parts = []      # rendered segment files
        self.t = 0.0         # output time so far
        self.cues = []       # (line, out_start)

    def segment(self, src, start, end, speed=1.0, hold=0.0, label=None, line=None):
        """Cut [start, end] from src, optionally speed it up, hold the last frame, and label it."""
        i = len(self.parts)
        dst = WORK / f"seg{i:02d}.mp4"
        length = (end - start) / speed + hold
        # Playwright's webm has few frames while the page is still, so a cut can come out short.
        # Clone the last frame generously, then trim to the exact length: the timeline (and the
        # voice placed on it) then matches the rendered video to the frame.
        filters = [f"setpts=(PTS-STARTPTS)/{speed}", f"fps={FPS}", f"scale={W}:{H}",
                   f"tpad=stop_mode=clone:stop_duration={hold + 5:.2f}", f"trim=duration={length:.3f}", "setpts=PTS-STARTPTS"]
        if label:
            filters.append(
                f"drawtext=fontfile='{FONT}':text='{label}':fontcolor=white:fontsize=26:"
                "box=1:boxcolor=0x000000AA:boxborderw=12:x=w-tw-28:y=24")
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", f"{start:.2f}", "-to", f"{end:.2f}",
             "-i", str(src), "-an", "-vf", ",".join(filters), "-c:v", "libx264", "-preset", "medium",
             "-crf", "20", "-pix_fmt", "yuv420p", str(dst)])
        if line:
            self.cues.append((line, self.t))
        self.parts.append(dst)
        self.t += length
        return length

    def card(self, text, seconds, line=None):
        i = len(self.parts)
        dst = WORK / f"seg{i:02d}.mp4"
        safe = text.replace(":", "\\:").replace("'", "")
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
             f"color=c=0x1f4f99:s={W}x{H}:d={seconds}:r={FPS}", "-vf",
             f"drawtext=fontfile='{FONT}':text='{safe}':fontcolor=white:fontsize=34:x=(w-tw)/2:y=(h-th)/2",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", str(dst)])
        if line:
            self.cues.append((line, self.t))
        self.parts.append(dst)
        self.t += seconds


def fit(footage, line, lines, pad=0.6):
    """Seconds to hold the last frame so the voice line fits in the scene."""
    if not lines or line not in lines:
        return 0.0
    need = (lines[line]["end"] - lines[line]["start"]) + pad
    return max(0.0, need - footage)


def build(voice):
    WORK.mkdir(parents=True, exist_ok=True)
    for f in WORK.glob("*"):
        f.unlink()
    kf = json.loads((OUT / "scenes-keyfree.json").read_text(encoding="utf-8"))
    lines = {l["n"]: l for l in voice["lines"]} if voice else {}
    tl = Timeline()

    def scene(name, a, b, line, speed=1.0, label=None):
        m = kf[name]
        s, e = mark(m, a), mark(m, b)
        if line in lines:
            # Keep only as much footage as the voice line needs.
            e = min(e, s + (lines[line]["end"] - lines[line]["start"] + 0.8) * speed)
        footage = (e - s) / speed
        tl.segment(OUT / f"{name}.webm", s, e, speed=speed, hold=fit(footage, line, lines), label=label, line=line)

    scene("scene-01", "start", "end", 1)
    scene("scene-02", "start", "end", 2)

    llm = OUT / "scene-llm.json"
    if llm.exists() and json.loads(llm.read_text(encoding="utf-8")).get("ok"):
        m = json.loads(llm.read_text(encoding="utf-8"))["marks"]
        src = OUT / "scene-llm.webm"
        # Playwright's video timestamps drift from the recorder's clock during long waits. When
        # measured anchors (mark -> video second) exist, map every mark through them.
        anchors_file = OUT / "scene-llm-anchors.json"
        anchors = json.loads(anchors_file.read_text(encoding="utf-8"))["anchors"] if anchors_file.exists() else []

        def to_video(x):
            if not anchors:
                return x
            if x <= anchors[0][0]:
                return x + (anchors[0][1] - anchors[0][0])
            for (a0, v0), (a1, v1) in zip(anchors, anchors[1:]):
                if x <= a1:
                    d0, d1 = v0 - a0, v1 - a1
                    return x + d0 + (d1 - d0) * (x - a0) / (a1 - a0)
            return x + (anchors[-1][1] - anchors[-1][0])

        t = lambda n: to_video(mark(m, n))
        names = [x["name"] for x in m]
        # 3: scroll to the chat and type the question.
        tl.segment(src, t("start"), t("q1-asked") + 0.4, line=3, hold=fit(t("q1-asked") + 0.4 - t("start"), 3, lines))
        # Wait for the first consent card, sped up.
        first_card = t("q1-card")
        if first_card - (t("q1-asked") + 0.4) > 0.5:
            w = first_card - (t("q1-asked") + 0.4)
            sp = max(4, round(w / 3.0))
            tl.segment(src, t("q1-asked") + 0.4, first_card, speed=sp, label=f"sped up {sp}x")
        # 4: the consent card. Hold on it while the line plays, then the click.
        decision = to_video(next(x for x in m if x["name"].startswith("q1-") and x["name"] not in ("q1-asked", "q1-card"))["t"])
        tl.segment(src, first_card, decision - 0.9, line=4, hold=fit(decision - 0.9 - first_card + 1.4, 4, lines))
        tl.segment(src, decision - 0.9, decision + 0.5)
        # Wait for the desk's agents and the answer, sped up (any further card is inside, sped up too).
        w = t("q1-answered") - (decision + 0.5)
        sp = max(6, round(w / 4.0))
        tl.segment(src, decision + 0.5, t("q1-answered"), speed=sp, label=f"sped up {sp}x")
        # 5: read the answer.
        tl.segment(src, t("q1-shown"), t("q2-asked") - 2.5, line=5, hold=fit(t("q2-asked") - 2.5 - t("q1-shown"), 5, lines))
        # Follow-up typed, then the wait sped up.
        tl.segment(src, t("q2-asked") - 2.5, t("q2-asked") + 0.4)
        # A retry ("please propose ...") is part of the same sped-up wait.
        last = t("q3-answered") if "q3-answered" in names else t("q2-answered")
        w = last - (t("q2-asked") + 0.4)
        sp = max(6, round(w / 4.0))
        tl.segment(src, t("q2-asked") + 0.4, last, speed=sp, label=f"sped up {sp}x")
        # The new answer, briefly, then 6: the scroll to the proposal and Apply.
        scroll = max(last, t("applied") - 5.6)
        if scroll - last > 0.3:
            tl.segment(src, last, scroll)
        tl.segment(src, scroll, t("applied") + 0.8, line=6, hold=fit(t("applied") + 0.8 - scroll, 6, lines))
        # 7: the decision and the OpenVEX download.
        tl.segment(src, t("applied") + 0.8, t("end"), line=7, hold=fit(t("end") - t("applied") - 0.8, 7, lines))
        if "no-proposal" in names:
            raise SystemExit("The assistant run made no proposal: record the assistant scenes again.")
    else:
        seq = [n for n in (3, 4, 5, 6, 7) if n in lines]
        if seq:
            start = tl.t
            offset = 0.0
            for n in seq:
                tl.cues.append((n, start + offset))
                offset += lines[n]["end"] - lines[n]["start"] + 0.6
            card_len = offset
        else:
            card_len = 40
        tl.card("Scenes 3 to 7: the assistant demo, recorded with Emil's model key", round(card_len, 2), line=None if seq else 3)

    m = kf["scene-09"]
    desk_len = mark(m, "desk-done") - mark(m, "start")
    kit_len = mark(m, "end") - mark(m, "kit-start")
    if 8 in lines:
        need = lines[8]["end"] - lines[8]["start"] + 0.8
        desk_len = min(desk_len, need * 0.6)
        kit_len = min(kit_len, need - desk_len)
    hold9 = fit(desk_len + kit_len, 8, lines)
    tl.segment(OUT / "scene-09.webm", mark(m, "start"), mark(m, "start") + desk_len, line=8)
    tl.segment(OUT / "scene-09.webm", mark(m, "kit-start"), mark(m, "kit-start") + kit_len, hold=hold9)
    scene("scene-10", "start", "end", 9)
    return tl, lines


def split_cues(text, limit=78):
    """Split a line into sentence-sized cues of at most about `limit` characters."""
    import re
    sentences = re.split(r"(?<=[.?!])\s+", text.strip())
    cues, cur = [], ""
    for sentence in sentences:
        if cur and len(cur) + 1 + len(sentence) > limit:
            cues.append(cur)
            cur = sentence
        else:
            cur = f"{cur} {sentence}".strip()
    if cur:
        cues.append(cur)
    return cues


def srt_time(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms % 3600000 // 60000:02d}:{ms % 60000 // 1000:02d},{ms % 1000:03d}"


def write_outputs(tl, lines, voice):
    concat = WORK / "concat.txt"
    concat.write_text("".join(f"file '{p.name}'\n" for p in tl.parts), encoding="utf-8")
    silent = WORK / "silent.mp4"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(concat), "-c", "copy", str(silent)])
    # Subtitles: one cue per line; when there is no voice yet, show each line for 6 s as a preview.
    cues = []
    for line, start in tl.cues:
        dur = (lines[line]["end"] - lines[line]["start"]) if line in lines else 6.0
        # Subtitles are the script lines he read (speech recognition mishears accented English).
        chunks = split_cues(SUBTITLES[line])
        total = sum(len(c) for c in chunks)
        t0 = start + 0.15
        for c in chunks:
            d = dur * len(c) / total
            cues.append((t0, t0 + d, c))
            t0 += d
    srt = OUT / "maintainer-desk.srt"
    srt.write_text("".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{text}\n\n" for i, (a, b, text) in enumerate(cues, 1)), encoding="utf-8")
    final = OUT / ("maintainer-desk.mp4" if voice else "maintainer-desk-preview.mp4")
    vf = ("subtitles=maintainer-desk.srt:force_style='FontName=Segoe UI,FontSize=12,PrimaryColour=&H00FFFFFF,"
          "OutlineColour=&H00000000,BackColour=&H26000000,BorderStyle=4,Outline=0,Shadow=0,MarginV=22'")
    if voice:
        delays = []
        inputs = ["-i", str(silent)]
        parts = []
        for k, (line, start) in enumerate([c for c in tl.cues if c[0] in lines]):
            l = lines[line]
            inputs += ["-ss", f"{l['start']:.2f}", "-to", f"{l['end']:.2f}", "-i", voice["audio"]]
            ms = int((start + 0.15) * 1000)
            parts.append(f"[{k + 1}:a]highpass=f=80,afftdn=nr=12:nf=-50,adelay={ms}|{ms},aresample=48000[a{k}]")
            delays.append(f"[a{k}]")
        mix = ";".join(parts) + f";{''.join(delays)}amix=inputs={len(delays)}:normalize=0,loudnorm=I=-16:TP=-1.5,apad[aout]"
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inputs, "-filter_complex", mix,
             "-map", "0:v", "-map", "[aout]", "-vf", vf, "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
             "-c:a", "aac", "-b:a", "160k", "-shortest", str(final)])
    else:
        run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(silent), "-vf", vf,
             "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", str(final)])
    return final


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", help="voice-lines.json from split_voice.py")
    args = ap.parse_args()
    voice = json.loads(Path(args.voice).read_text(encoding="utf-8")) if args.voice else None
    tl, lines = build(voice)
    import os
    os.chdir(OUT)  # the subtitles filter reads the .srt by a relative name
    final = write_outputs(tl, lines, voice)
    print(f"{final.name}: {tl.t:.1f} s")
    if tl.t > 118:
        print("WARNING: longer than 1:58. Shorten a scene or speed up a wait.")


if __name__ == "__main__":
    main()
