from fastapi import APIRouter, UploadFile, Response
from urllib.parse import quote


router = APIRouter()

@router.post("/echo")
async def echo_file(file: UploadFile):
    content: bytes = await file.read()
    media_type = file.content_type or "application/octet-stream"
    filename = file.filename or "file"
    encoded_name = quote(filename)
    headers = {"Content-Disposition": f"attachment; filename*=UTF-8''{encoded_name}"}

    return Response(content=content, media_type=media_type, headers=headers)
