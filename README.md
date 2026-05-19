# Text-to-Speech API

Local REST API service that converts text to speech using Microsoft Edge neural voices (via `edge-tts`). No API key required. Includes a web UI for instant playback.

---

## Features

- 300+ neural voices across many languages
- Lao language support (`lo-LA-KeomanyNeural`, `lo-LA-ChanthavongNeural`)
- Voice selection, speed control, and pitch control
- Stream audio directly to browser or save as MP3
- Web UI at `http://localhost:8001/`
- Auto-generated API docs at `http://localhost:8001/docs`

---

## Project Structure

```
SpeechToText/
├── run.py                  # Entry point — starts server on port 8001
├── requirements.txt        # Python dependencies
├── app/
│   ├── main.py             # FastAPI app, CORS, routers, static file mounts
│   ├── schemas.py          # Pydantic request/response models
│   ├── routers/
│   │   ├── tts.py          # POST /tts/generate, POST /tts/stream
│   │   └── voices.py       # GET /voices
│   └── services/
│       └── tts_service.py  # edge-tts wrappers
├── static/
│   └── index.html          # Web UI
└── output/                 # Saved MP3 files (auto-created)
```

---

## Requirements

- Python 3.10+
- Internet connection (edge-tts streams from Microsoft servers)

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the server
python run.py
```

Server runs at `http://localhost:8001`.

---

## Web UI

Open `http://localhost:8001/` in your browser.

1. Select a language and voice
2. Adjust speed and pitch (optional)
3. Type your text
4. Click **Play** to hear it or **Save** to download the MP3

---

## API Reference

### GET `/voices`

List available voices. Filter by locale using the `locale` query parameter.

```
GET /voices?locale=lo
```

**Response**
```json
[
  { "name": "lo-LA-KeomanyNeural", "locale": "lo-LA", "gender": "Female", "friendly_name": "..." },
  { "name": "lo-LA-ChanthavongNeural", "locale": "lo-LA", "gender": "Male", "friendly_name": "..." }
]
```

---

### POST `/tts/generate`

Generate speech and save it as an MP3 file.

**Request body**
```json
{
  "text": "ສະບາຍດີ",
  "voice": "lo-LA-KeomanyNeural",
  "rate": "+0%",
  "pitch": "+0Hz",
  "filename": "hello.mp3"
}
```

| Field | Type | Default | Description |
|---|---|---|---|
| `text` | string | required | Text to convert (max 5000 chars) |
| `voice` | string | `en-US-JennyNeural` | Voice name from `/voices` |
| `rate` | string | `+0%` | Speed adjustment (`-50%` to `+100%`) |
| `pitch` | string | `+0Hz` | Pitch adjustment (`-50Hz` to `+50Hz`) |
| `filename` | string | auto | Output filename (optional) |

**Response**
```json
{
  "file": "output/hello.mp3",
  "download_url": "/audio/hello.mp3",
  "voice": "lo-LA-KeomanyNeural",
  "rate": "+0%",
  "pitch": "+0Hz"
}
```

---

### POST `/tts/stream`

Stream audio bytes directly — no file saved. Same request body as `/tts/generate`.

Returns `audio/mpeg` binary stream, suitable for direct browser playback.

---

### GET `/audio/{filename}`

Download or play a previously generated MP3 file.

```
GET /audio/hello.mp3
```

---

### GET `/health`

```json
{ "status": "ok" }
```

---

## Supported Languages (examples)

| Locale | Language |
|---|---|
| `lo` | Lao (ລາວ) |
| `en-US` | English (United States) |
| `en-GB` | English (United Kingdom) |
| `th` | Thai (ไทย) |
| `zh-CN` | Chinese Mandarin |
| `ja` | Japanese |
| `ko` | Korean |
| `fr` | French |
| `de` | German |
| `es` | Spanish |

Use `GET /voices?locale=<code>` to list all voices for any locale.
