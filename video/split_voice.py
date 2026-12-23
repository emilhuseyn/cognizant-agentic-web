"""Find the nine voice lines in Emil's recording and write their timings for assemble.py.

Usage: py video/split_voice.py "<path to his recording>"

Transcribes the recording with faster-whisper (word timestamps), groups words into chunks at pauses,
matches each chunk to one of the nine lines in docs/VOICE-LINES.md (English or Azerbaijani), merges
chunks of one line that a pause split, and keeps the LAST take of each line (he was asked to repeat a
line after a stumble). Writes video/out/voice-lines.json and prints a report to check by ear.
"""
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "out"
PAD = 0.12     # seconds kept before and after each line
TARGET = {1: 10, 2: 11, 3: 3, 4: 10, 5: 11, 6: 5, 7: 5, 8: 9, 9: 8}


def load_lines():
    """English and Azerbaijani text of each line, from docs/VOICE-LINES.md."""
    text = (ROOT / "docs" / "VOICE-LINES.md").read_text(encoding="utf-8")
    lines = {}
    for row in re.findall(r"^\| (\d) \| [^|]+ \| (.+?) \|$", text, re.M):
        n = int(row[0])
        lines.setdefault(n, []).append(row[1].strip())
    return lines


def norm(s):
    s = s.lower().replace("ı", "i").replace("ə", "e")
    return re.sub(r"[^a-z0-9çğöşü ]+", " ", s).split()


def score(said, line_texts):
    a = norm(said)
    return max(difflib.SequenceMatcher(None, a, norm(t)).ratio() for t in line_texts)


def speech_segments(wav):
    """Speech stretches between pauses, found on 100 ms loudness windows. The threshold is halfway
    (in dB) between the room's noise floor and the speech level of this recording, so a quiet
    microphone or background noise does not break it. Gaps under 0.8 s stay inside a stretch."""
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(wav), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], check=True, capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    win = 1600
    n = len(a) // win
    db = 20 * np.log10(np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(axis=1)) + 1e-9)
    noise = float((np.percentile(db, 10) + np.percentile(db, 90)) / 2)
    loud = db > noise
    segs, start, quiet = [], None, 0
    for i, on in enumerate(loud):
        t = i * 0.1
        if on:
            if start is None:
                start = t
            quiet = 0
        elif start is not None:
            quiet += 1
            if quiet >= 8:  # 0.8 s of quiet ends a stretch
                end = t - (quiet - 1) * 0.1
                if end - start > 0.25:
                    segs.append((round(start, 2), round(end, 2)))
                start, quiet = None, 0
    if start is not None:
        segs.append((round(start, 2), round(n * 0.1, 2)))
    return segs, noise


def transcribe_segments(wav, segs):
    """Text of each speech stretch. Tries the GPU, falls back to the CPU (cuBLAS is not installed here)."""
    import numpy as np
    from faster_whisper import WhisperModel
    # Decode with ffmpeg (16 kHz mono float) instead of faster-whisper's own decoder, which fails
    # with the installed PyAV version.
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(wav), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], check=True, capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    for device, compute in (("cuda", "float16"), ("cpu", "int8")):
        try:
            model = WhisperModel("large-v3", device=device, compute_type=compute)
            texts, language = [], None
            for a, b in segs:
                piece = audio[int(a * 16000):int(b * 16000)]
                segments, info = model.transcribe(piece, beam_size=5, language=language)
                language = language or info.language
                texts.append(" ".join(seg.text.strip() for seg in segments).strip())
            return texts, language
        except Exception as error:
            print(f"transcribe on {device} failed: {error}", flush=True)
    raise SystemExit("Could not transcribe the recording.")


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: py video/split_voice.py <recording>")
    src = Path(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    wav = OUT / "voice.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(src), "-ac", "1", "-ar", "48000", str(wav)], check=True)
    lines = load_lines()
    segs, noise = speech_segments(wav)
    texts, language = transcribe_segments(wav, segs)
    chunks = [{"start": a, "end": b, "text": t} for (a, b), t in zip(segs, texts) if t]
    # He reads the lines in order: each piece belongs to the line he is on, or the next one
    # (a stumble repeats the line). A piece jumps further only if it clearly matches a later line.
    cur = 0
    for c in chunks:
        scores = {n: score(c["text"], t) for n, t in lines.items()}
        near = {n: scores[n] for n in (cur, cur + 1) if n in scores}
        n, sc = max(near.items(), key=lambda kv: kv[1])
        far_n, far_sc = max(((k, v) for k, v in scores.items() if k > cur + 1), key=lambda kv: kv[1], default=(None, 0))
        if far_n and far_sc > sc + 0.3:
            n, sc = far_n, far_sc
        c["line"], c["score"] = n, sc
        cur = n
    # Merge neighbours that belong to the same line when together they match it better
    # (a pause inside a line splits it in two).
    merged = []
    for c in chunks:
        if merged and merged[-1]["line"] == c["line"]:
            both = f"{merged[-1]['text']} {c['text']}"
            s2 = score(both, lines[c["line"]])
            if s2 > max(merged[-1]["score"], c["score"]):
                merged[-1].update(end=c["end"], text=both, score=s2)
                continue
        merged.append(dict(c))
    takes = {}
    for c in merged:
        if c["score"] >= 0.3:
            takes[c["line"]] = c  # the last good take wins
    out = {"audio": str(wav), "source": str(src), "language": language, "lines": [],
           "pieces": [{"start": round(c["start"], 2), "end": round(c["end"], 2), "line": c["line"],
                       "score": round(c["score"], 2), "text": c["text"]} for c in chunks]}
    print(f"language: {language}; silence threshold {noise:.0f} dB; {len(chunks)} speech pieces, {len(merged)} after merging")
    for n in range(1, 10):
        c = takes.get(n)
        if not c:
            print(f"  line {n}: MISSING")
            continue
        start, end = max(0.0, c["start"] - PAD), c["end"] + PAD
        out["lines"].append({"n": n, "start": round(start, 2), "end": round(end, 2), "score": round(c["score"], 2), "text": c["text"]})
        flag = "" if c["score"] >= 0.75 else "  <- check"
        print(f"  line {n}: {end - start:5.1f}s (target {TARGET[n]}s) score {c['score']:.2f}{flag}  {c['text'][:90]}")
    (OUT / "voice-lines.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("wrote video/out/voice-lines.json")


if __name__ == "__main__":
    main()
