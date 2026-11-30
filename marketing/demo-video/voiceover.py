"""Generate the voiceover (out/voiceover.wav) with Kokoro, a local open-weight TTS (no online service).

Each line is written as it reads on screen; SAY turns it into what the voice speaks.
"ACSE" is always spoken "Ace". Every line starts at a scene cue and must end before the next one.

  python voiceover.py            -> out/voiceover.wav + out/voiceover_lines.txt (timings)
  python voiceover.py --voice am_michael --speed 1.0
"""
import argparse
import re
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

HERE = Path(__file__).resolve().parent
DURATION = 98.0

# (start s, must end by s, line as written)
LINES = [
    (0.4, 7.0, "Still keying invoices into Oracle by hand? Line by line, with templates that break?"),
    (7.1, 14.0, "Meet Touchless AP from ACSE Solutions. AI reads every invoice, your team approves, Oracle posts it."),
    (14.0, 21.4, "Step one: drop in any invoice. PDFs, scans, photos, spreadsheets, emails. No templates to build."),
    (21.9, 33.4, "Step two: a vision AI model reads it like a person would, and links every value back to the spot on the page it came from."),
    (33.9, 44.4, "Step three: AI agents find the purchase order, check quantity and price against the receipt, and suggest GL accounts from similar past invoices."),
    (44.9, 51.6, "Step four: plain code checks every number, to the cent. The AI never guesses the math."),
    (52.1, 61.2, "Step five: your team only handles the exceptions, with the reason and the source highlighted. Then, one click to approve."),
    (61.7, 70.2, "Step six: straight into Oracle EBS, through Oracle's standard Payables Open Interface, with every step in the audit trail."),
    (70.7, 82.2, "Under the hood: proven open technology, private by design. The AI runs on your own hardware, so invoice data never goes to a public AI service."),
    (82.7, 90.8, "Less keying. Faster payment. Full control. And it gets sharper with every invoice your team confirms."),
    (91.3, 97.6, "Touchless AP for Oracle EBS, from ACSE Solutions. Book a demo today."),
]

# written -> spoken. ACSE is always said "Ace" (left alone, the voice reads it "AK-see").
# AP, AI, EBS and GL are already read as letters; "PDFs" would lose its "s".
SAY = [
    (r"\bACSE\b", "Ace"),
    (r"\bPDFs\b", "P-D-Fs"),
]


# phoneme-level fixes, applied after the text is turned into phonemes.
# "Ace Solutions" runs the two s sounds together and is heard as "A Solutions"; a short pause
# keeps "Ace" whole (checked with a speech recogniser: heard as "ACE Solutions").
PHONEMES = [
    ("ˈeɪs səl", "ˈeɪs, səl"),
]


def spoken(text):
    for pat, rep in SAY:
        text = re.sub(pat, rep, text)
    return text


def phonemes(tts, say):
    ph = tts.tokenizer.phonemize(say, "en-us")
    for a, b in PHONEMES:
        ph = ph.replace(a, b)
    return ph


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="af_heart")
    ap.add_argument("--speed", type=float, default=1.0)
    args = ap.parse_args()

    tts = Kokoro(str(HERE / "tts" / "kokoro-v1.0.onnx"), str(HERE / "tts" / "voices-v1.0.bin"))
    sr = 24000
    track = np.zeros(int(DURATION * sr), dtype=np.float32)
    report, over = [], 0
    for start, end, text in LINES:
        say = spoken(text)
        audio, sr = tts.create(phonemes(tts, say), voice=args.voice, speed=args.speed, is_phonemes=True)
        # trim silence, keeping a lead-in so soft first consonants ("T" of Touchless) survive;
        # the cue time is when the loud part of the speech starts
        lead = int(0.15 * sr)
        idx = np.where(np.abs(audio) > 0.01)[0]
        a0 = max(0, idx[0] - lead)
        audio = audio[a0: idx[-1] + int(0.15 * sr)].copy()
        pre = idx[0] - a0
        audio[:pre] *= np.linspace(0, 1, pre, dtype=np.float32) if pre else 1
        dur = (len(audio) - pre) / sr
        fits = start + dur <= end
        over += not fits
        i0 = max(0, int(start * sr) - pre)
        track[i0:i0 + len(audio)] += audio[: len(track) - i0]
        report.append(f"{start:5.1f}-{start + dur:5.1f}s (slot to {end:5.1f}) {'ok ' if fits else 'OVER'} | {say}")
    peak = np.abs(track).max()
    track = track / peak * 0.89  # about -1 dBFS peak
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    sf.write(out / "voiceover.wav", track, sr)
    (out / "voiceover_lines.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))
    print(f"wrote {out / 'voiceover.wav'} ({'all lines fit' if not over else f'{over} line(s) run over their slot'})")


if __name__ == "__main__":
    main()
