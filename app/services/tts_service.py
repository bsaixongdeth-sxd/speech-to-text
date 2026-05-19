import uuid
import os
from typing import AsyncGenerator

import edge_tts

OUTPUT_DIR = "output"


def ensure_output_dir() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)


async def list_voices(locale: str | None = None) -> list[dict]:
    voices = await edge_tts.list_voices()
    if locale:
        voices = [v for v in voices if v["Locale"].lower().startswith(locale.lower())]
    return [
        {
            "name": v["ShortName"],
            "locale": v["Locale"],
            "gender": v["Gender"],
            "friendly_name": v["FriendlyName"],
        }
        for v in voices
    ]


async def generate_audio(
    text: str,
    voice: str,
    rate: str,
    pitch: str,
    filename: str | None = None,
) -> str:
    ensure_output_dir()
    name = filename if filename else f"{uuid.uuid4().hex}.mp3"
    if not name.endswith(".mp3"):
        name += ".mp3"
    path = os.path.join(OUTPUT_DIR, name)
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(path)
    return path


async def stream_audio(
    text: str,
    voice: str,
    rate: str,
    pitch: str,
) -> AsyncGenerator[bytes, None]:
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            yield chunk["data"]
