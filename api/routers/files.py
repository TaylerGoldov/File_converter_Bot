from fastapi import APIRouter, UploadFile, Response, Query
from urllib.parse import quote
from typing import Literal


router = APIRouter()

@router.post("/echo")
async def echo_file(file: UploadFile):
    content: bytes = await file.read()
    media_type = file.content_type or "application/octet-stream"
    filename = file.filename or "file"
    encoded_name = quote(filename)
    headers = {"Content-Disposition": f"attachment; filename*=UTF-8''{encoded_name}"}

    return Response(content=content, media_type=media_type, headers=headers)

@router.post("/convert/image")
def convert_image(target: Literal["jpg", "png", "webp"] = Query(..., description="Целевой формат")):
    return {"selected_format": target}
