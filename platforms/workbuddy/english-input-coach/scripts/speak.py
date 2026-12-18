#!/usr/bin/env python3
"""Generate a local American English WAV from an explicitly provided text file.

No network calls, package installation, or external TTS providers. Uses an
available, preinstalled system speech engine; fails cleanly if none works.
"""
from __future__ import annotations

import argparse
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

MAX_CHARS = 2000


def run(args: list[str], work: Path, env: dict[str, str] | None = None) -> None:
    subprocess.run(args, cwd=work, env=env, check=True, timeout=35,
                   stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                   stderr=subprocess.PIPE)


def using_macos(work: Path, slow: bool) -> str:
    say = shutil.which("say")
    afconvert = shutil.which("afconvert")
    if not say or not afconvert:
        raise RuntimeError("macOS say or afconvert is unavailable.")
    listing = subprocess.run([say, "-v", "?"], capture_output=True, text=True,
                             check=True, timeout=5).stdout
    voices = []
    for line in listing.splitlines():
        match = re.match(r"^(.+?)\s+en[_-]US\s+#", line.strip(), flags=re.I)
        if match:
            voices.append(match.group(1).strip())
    preferred = ["Ava (Premium)", "Zoe (Premium)", "Samantha (Enhanced)",
                 "Ava", "Samantha", "Alex"]
    voice = next((name for name in preferred if name in voices), None)
    if voice is None:
        voice = next(iter(voices), None)
    if not voice:
        raise RuntimeError("No installed en-US macOS voice was detected.")
    run([say, "-v", voice, "-r", "145" if slow else "175",
         "-f", "english.txt", "-o", "voice.aiff"], work)
    run([afconvert, "-f", "WAVE", "-d", "LEI16", "voice.aiff", "voice.wav"], work)
    return f"macOS local voice: {voice}"


def using_windows(work: Path, slow: bool) -> str:
    exe = shutil.which("powershell.exe")
    if not exe:
        raise RuntimeError("Windows PowerShell is unavailable.")
    # Fixed program; user text and paths are data, never interpolated into code.
    program = r"""
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
try {
    $v = $s.GetInstalledVoices() | Where-Object {
        $_.Enabled -and $_.VoiceInfo.Culture.Name -eq 'en-US'
    } | Select-Object -First 1
    if ($null -eq $v) { throw 'No enabled en-US voice.' }
    $s.SelectVoice($v.VoiceInfo.Name)
    $s.Rate = [int]$env:ENGLISH_COACH_SPEECH_RATE
    $s.SetOutputToWaveFile($env:ENGLISH_COACH_WAVE_FILE)
    $s.Speak([IO.File]::ReadAllText($env:ENGLISH_COACH_TEXT_FILE, [Text.Encoding]::UTF8))
} finally {
    $s.Dispose()
}
"""
    env = os.environ.copy()
    env.update({"ENGLISH_COACH_TEXT_FILE": str(work / "english.txt"),
                "ENGLISH_COACH_WAVE_FILE": str(work / "voice.wav"),
                "ENGLISH_COACH_SPEECH_RATE": "-2" if slow else "0"})
    run([exe, "-NoProfile", "-NonInteractive", "-Command", program], work, env)
    return "Windows local en-US System.Speech voice"


def using_flite(work: Path, slow: bool) -> str:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg is unavailable.")
    # Fixed relative input path avoids interpreting text as filter syntax.
    args = [ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
            "-f", "lavfi", "-i", "flite=textfile=english.txt:voice=slt"]
    if slow:
        args += ["-af", "atempo=0.82"]
    args += ["-ac", "1", "-ar", "22050", "-c:a", "pcm_s16le", "voice.wav"]
    run(args, work)
    return "FFmpeg/Flite SLT local US English voice (synthetic)"


def validate_wav(path: Path) -> float:
    with wave.open(str(path), "rb") as wav:
        frames = wav.getnframes()
        rate = wav.getframerate()
        if frames == 0 or rate == 0 or wav.getsampwidth() != 2:
            raise RuntimeError("Speech engine did not produce a valid PCM WAV.")
        audio = wav.readframes(min(frames, rate * 3))
        if not audio or not any(audio):
            raise RuntimeError("Speech engine produced an empty or silent WAV.")
        return frames / rate


def synthesize(text: str, output: Path, slow: bool = False) -> tuple[str, float]:
    if not text.strip() or len(text) > MAX_CHARS or "\x00" in text:
        raise ValueError(f"Text must be nonempty and at most {MAX_CHARS} characters.")
    if output.suffix.lower() != ".wav":
        raise ValueError("Output filename must end with .wav.")
    if output.exists():
        raise FileExistsError("Refusing to overwrite an existing audio file.")
    system = platform.system()
    engines = ([using_macos, using_flite] if system == "Darwin"
               else [using_windows, using_flite] if system == "Windows"
               else [using_flite])
    with tempfile.TemporaryDirectory(prefix="english-input-coach-") as directory:
        work = Path(directory)
        (work / "english.txt").write_text(text, encoding="utf-8")
        failures = []
        for engine in engines:
            for name in ("voice.wav", "voice.aiff"):
                candidate = work / name
                if candidate.exists():
                    candidate.unlink()
            try:
                label = engine(work, slow)
                duration = validate_wav(work / "voice.wav")
            except (OSError, RuntimeError, ValueError, EOFError, wave.Error,
                    subprocess.SubprocessError) as exc:
                failures.append(f"{engine.__name__}: {type(exc).__name__}")
                continue
            output.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive write prevents replacing an existing user file.
            with output.open("xb") as dest, (work / "voice.wav").open("rb") as src:
                shutil.copyfileobj(src, dest)
            return label, duration
        raise RuntimeError("No usable local US English TTS engine (" +
                           "; ".join(failures) + ").")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text-file", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--slow", action="store_true")
    args = parser.parse_args()
    try:
        if args.text_file.stat().st_size > MAX_CHARS * 4:
            raise ValueError("Input text file is too large.")
        text = args.text_file.read_text(encoding="utf-8")
        engine, duration = synthesize(text, args.output, args.slow)
    except (OSError, RuntimeError, ValueError) as exc:
        print(f"Local TTS unavailable: {exc}", file=sys.stderr)
        return 1
    print(f"Engine: {engine}; duration: {duration:.2f}s; file: {args.output.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
