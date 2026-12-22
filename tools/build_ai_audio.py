"""Reads each written Thinking Out Loud section aloud into an MP3 (Frankie, 12/14).

Run from this repo's root, then run build_ai_pages.py the same way:
    python tools/build_ai_audio.py "../Thinking Out Loud About AI.md"

For a test build, add an output folder after the draft. The MP3s and their record
(ai_audio.json) go there, and the live ones are left alone.

Writes read-aloud.mp3 into each written section's folder (the Introduction's goes in the main
folder). Only sections whose words changed are made again; --force remakes them all. The
voice is Mark's from Nuitai (nuitai/tools/letsplay/audio.py): Microsoft Edge's free
read-aloud voice through edge-tts. Needs:

    pip install edge-tts lameenc
"""

import asyncio
import io
import json
import sys
from pathlib import Path

import aiohttp
import edge_tts
import lameenc

from build_ai_pages import (AUDIO_NAME, FINGERPRINTS, HOME, audio_folder, fingerprint,
                            read_sections, spoken_chunks)

VOICE, SPEED, PITCH = "en-US-BrianNeural", "-2%", "+0Hz"
# The voice's clips are 24 kHz mono MP3 at 48 kbps; the pauses are made to match.
RATE, KBPS = 24000, 48
# Seconds of silence. Each clip already ends with a short breath of its own.
AFTER_PARAGRAPH, BEFORE_HEADING, AFTER_HEADING = 0.3, 1.0, 0.3


def silence(seconds):
    """An MP3 of nothing, `seconds` long."""
    enc = lameenc.Encoder()
    enc.set_bit_rate(KBPS)
    enc.set_in_sample_rate(RATE)
    enc.set_channels(1)
    enc.set_quality(7)
    return enc.encode(b"\x00\x00" * int(RATE * seconds)) + enc.flush()


async def say(text):
    """One piece of text as MP3 bytes. Stops the whole script if the voice never answers."""
    # The service now and then sends nothing back, or hangs: try ten times, waiting longer each time.
    for attempt in range(10):
        buf = io.BytesIO()

        async def fetch():
            async for chunk in edge_tts.Communicate(text, VOICE, rate=SPEED, pitch=PITCH).stream():
                if chunk["type"] == "audio":
                    buf.write(chunk["data"])

        try:
            await asyncio.wait_for(fetch(), timeout=60 + len(text) // 10)
            if buf.tell():
                return buf.getvalue()
        except (edge_tts.exceptions.NoAudioReceived, asyncio.TimeoutError, aiohttp.ClientError) as error:
            print(f"  no audio yet ({type(error).__name__}), trying again")
        await asyncio.sleep(2 + 3 * attempt)
    sys.exit(f"Stopped: the voice service gave no audio for: {text[:80]}")


async def read_section(chunks):
    """The whole section as one MP3. A paragraph is never left out: say() stops instead."""
    parts, last = [], None
    for kind, text in chunks:
        if last is not None:
            gap = BEFORE_HEADING if kind == "heading" else AFTER_HEADING if last == "heading" else AFTER_PARAGRAPH
            parts.append(silence(gap))
        parts.append(await say(text))
        last = kind
    return b"".join(parts)


async def main():
    args = [a for a in sys.argv[1:] if a != "--force"]
    sections = read_sections(Path(args[0]).read_text(encoding="utf-8"))
    out = Path(args[1]) if len(args) > 1 else HOME
    record = FINGERPRINTS if len(args) < 2 else out / FINGERPRINTS.name
    made = json.loads(record.read_text(encoding="utf-8")) if record.exists() else {}

    for number, (title, paragraphs, _) in enumerate(sections):
        if not paragraphs:
            continue
        chunks = spoken_chunks(title, paragraphs)
        folder = audio_folder(number, title)
        mp3 = out / folder.relative_to(HOME) / AUDIO_NAME
        key, mark = folder.as_posix(), fingerprint(chunks)
        if mp3.exists() and made.get(key) == mark and "--force" not in sys.argv:
            print(f"same     {title}")
            continue
        words = sum(len(text.split()) for _, text in chunks)
        print(f"reading  {title} ({words} words)")
        audio = await read_section(chunks)
        mp3.parent.mkdir(parents=True, exist_ok=True)
        mp3.write_bytes(audio)
        made[key] = mark
        record.write_text(json.dumps(made, indent=2) + "\n", encoding="utf-8", newline="\n")
        seconds = len(audio) * 8 / (KBPS * 1000)
        print(f"made     {mp3.as_posix()}: {int(seconds // 60)}:{int(seconds % 60):02}, "
              f"{len(audio) / 1_000_000:.1f} MB, {words / seconds * 60:.0f} words a minute")


if __name__ == "__main__":
    asyncio.run(main())
