import io

from PIL import Image, UnidentifiedImageError


class InvalidImageError(Exception):
    """Файл не удалось распознать как изображение"""


def convert_image(data: bytes, target_format: str) -> bytes:


    input_bytes = io.BytesIO(data)

    fmt = target_format.upper()
    if fmt == "JPG":
        fmt = "JPEG"
    try:
        with Image.open(input_bytes) as img:
            if fmt == "JPEG" and img.mode in ("RGBA", "P", "LA"):
                img = img.convert("RGB")

            output_bytes = io.BytesIO()
            img.save(output_bytes, format=fmt)
    except UnidentifiedImageError as e:
        raise InvalidImageError("Неподдерживаемый формат файла") from e

    return output_bytes.getvalue()