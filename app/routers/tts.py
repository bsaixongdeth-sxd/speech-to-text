import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from app.schemas import TTSRequest, GenerateResponse
from app.services.tts_service import generate_audio, stream_audio

router = APIRouter(prefix="/tts", tags=["tts"])


@router.post("/generate", response_model=GenerateResponse)
async def tts_generate(req: TTSRequest):
    try:
        path = await generate_audio(req.text, req.voice, req.rate, req.pitch, req.filename)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    filename = os.path.basename(path)
    return GenerateResponse(
        file=path,
        download_url=f"/audio/{filename}",
        voice=req.voice,
        rate=req.rate,
        pitch=req.pitch,
    )


@router.post("/stream")
async def tts_stream(req: TTSRequest):
    async def audio_generator():
        try:
            async for chunk in stream_audio(req.text, req.voice, req.rate, req.pitch):
                yield chunk
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    return StreamingResponse(audio_generator(), media_type="audio/mpeg")
