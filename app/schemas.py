from pydantic import BaseModel, Field


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    voice: str = "en-US-JennyNeural"
    rate: str = "+0%"   # e.g. "+20%", "-10%"  range: -50% to +100%
    pitch: str = "+0Hz" # e.g. "+5Hz", "-3Hz"  range: -50Hz to +50Hz
    filename: str | None = None


class GenerateResponse(BaseModel):
    file: str
    download_url: str
    voice: str
    rate: str
    pitch: str


class VoiceInfo(BaseModel):
    name: str
    locale: str
    gender: str
    friendly_name: str
