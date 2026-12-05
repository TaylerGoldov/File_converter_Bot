import io

from PIL import Image


def convert_image(data: bytes, target_format: str) -> bytes:
    input_bytes = io.BytesIO(data)

    fmt = target_format.upper()
    if fmt == "JPG":
        fmt = "JPEG"

    with Image.open(input_bytes) as img:
        if fmt == "JPEG" and img.mode in ("RGBA", "P", "LA"):
            img = img.convert("RGB")

        output_bytes = io.BytesIO()
        img.save(output_bytes, format=fmt)

        return output_bytes.getvalue()