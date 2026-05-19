from fastapi import APIRouter, Query
from app.schemas import VoiceInfo
from app.services.tts_service import list_voices

router = APIRouter(prefix="/voices", tags=["voices"])


@router.get("", response_model=list[VoiceInfo])
async def get_voices(locale: str | None = Query(None, description="Filter by locale prefix, e.g. 'en-US' or 'th'")):
    return await list_voices(locale)
