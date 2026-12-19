from enum import StrEnum
from pathlib import Path
from urllib.parse import quote

from fastapi import APIRouter, UploadFile, Response, HTTPException, status

from api.services.image import convert_image, InvalidImageError


class Target(StrEnum):
    jpg = "jpg"
    png = "png"
    webp = "webp"


MIME_TYPES = {"jpg": "image/jpeg",
              "png": "image/png",
              "webp": "image/webp",
}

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
def convert_uploaded_image(file: UploadFile, target: Target):
    data = file.file.read()
    try:
        converted_data = convert_image(data, target)
    except InvalidImageError:
        raise HTTPException(status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE, detail="Неподдерживаемый формат файла")
    filename = file.filename or "file"
    stem = Path(filename).stem
    new_filename = f"{stem}.{target.value}"
    encoded_name = quote(new_filename)

    headers = {"Content-Disposition": f"attachment; filename*=UTF-8''{encoded_name}"}

    return Response(content=converted_data, media_type=MIME_TYPES[target.value], headers=headers)
