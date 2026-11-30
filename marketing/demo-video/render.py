"""Render index.html to stills or to an MP4.

  python render.py stills h 3 11 25 ...   -> out/stills/h_003.0.png ...
  python render.py video h                -> out/acse-touchless-ap_16x9.mp4
  python render.py video v                -> out/acse-touchless-ap_9x16.mp4
  python render.py audio h|v              -> swap in a new out/voiceover.wav, no re-render

Frames are captured from Microsoft Edge through Playwright (timeline seeked per frame, so
the result does not depend on capture speed) and piped to the ffmpeg bundled with imageio-ffmpeg.
"""
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg
from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
FPS = 30
SIZES = {"h": (1920, 1080), "v": (1080, 1920)}
NAMES = {"h": "acse-touchless-ap_16x9.mp4", "v": "acse-touchless-ap_9x16.mp4"}


def open_page(p, fmt):
    w, h = SIZES[fmt]
    browser = p.chromium.launch(channel="msedge")
    page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
    page.goto((HERE / "index.html").as_uri() + f"?render=1&fmt={fmt}")
    page.evaluate("document.fonts.ready")
    page.wait_for_function("document.fonts.check('700 40px Montserrat')")
    page.evaluate("Promise.all([...document.images].map(i => i.decode()))")
    return browser, page


def stills(fmt, times):
    (OUT / "stills").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser, page = open_page(p, fmt)
        for t in times:
            page.evaluate(f"seek({t})")
            page.screenshot(path=str(OUT / "stills" / f"{fmt}_{t:05.1f}.png"))
        browser.close()


def video(fmt):
    OUT.mkdir(exist_ok=True)
    w, h = SIZES[fmt]
    silent = OUT / f"_silent_{fmt}.mp4"
    final = OUT / NAMES[fmt]
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    enc = subprocess.Popen(
        [ff, "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
         "-vf", "scale=in_range=pc:out_range=tv,format=yuv420p", "-color_range", "tv",
         "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-r", str(FPS), str(silent)],
        stdin=subprocess.PIPE)
    with sync_playwright() as p:
        browser, page = open_page(p, fmt)
        duration = page.evaluate("window.DURATION")
        n = int(duration * FPS)
        for i in range(n):
            page.evaluate(f"seek({i / FPS})")
            enc.stdin.write(page.screenshot(type="jpeg", quality=95))
            if i % (FPS * 10) == 0:
                print(f"{fmt}: {i / FPS:5.1f}s / {duration}s", flush=True)
        browser.close()
    enc.stdin.close()
    enc.wait()
    mux(silent, final)
    silent.unlink()


def mux(video_src, final):
    """Put out/voiceover.wav (from voiceover.py) under the video; no voiceover -> silent video.
    The voice is loudness-normalised to -16 LUFS, 48 kHz stereo, padded to the video length."""
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    voice = OUT / "voiceover.wav"
    tmp = final.with_name("_mux_" + final.name)
    cmd = [ff, "-y", "-loglevel", "error", "-i", str(video_src)]
    if voice.exists():
        cmd += ["-i", str(voice), "-map", "0:v", "-map", "1:a",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad", "-ac", "2",
                "-c:a", "aac", "-b:a", "192k", "-shortest"]
    else:
        cmd += ["-an"]
    cmd += ["-c:v", "copy", "-movflags", "+faststart", str(tmp)]
    subprocess.run(cmd, check=True)
    tmp.replace(final)
    print("wrote", final)


if __name__ == "__main__":
    mode, fmt = sys.argv[1], sys.argv[2]
    if mode == "stills":
        stills(fmt, [float(x) for x in sys.argv[3:]])
    elif mode == "audio":  # swap the audio of an already rendered video, no re-render
        mux(OUT / NAMES[fmt], OUT / NAMES[fmt])
    else:
        video(fmt)
