from io import BytesIO
from pathlib import Path
from django.core.files.base import ContentFile
from PIL import Image, ImageOps


def compress_image(
    uploaded_file,
    filename: str | None = None,
    max_width: int = 1600,
    max_height: int = 1600,
    quality: int = 100,
    output_format: str = "WEBP",
) -> ContentFile:
    img = Image.open(uploaded_file)
    img = ImageOps.exif_transpose(img)

    if max_width or max_height:
        img.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)

    fmt = output_format.upper()
    if fmt == "JPEG" and img.mode in ("RGBA", "LA", "P"):
        background = Image.new("RGB", img.size, (255, 255, 255))
        if img.mode == "P":
            img = img.convert("RGBA")
        background.paste(img, mask=img.split()[-1] if "A" in img.mode else None)
        img = background
    elif fmt == "JPEG" and img.mode != "RGB":
        img = img.convert("RGB")

    buffer = BytesIO()
    save_kwargs = {"format": fmt, "optimize": True}
    if fmt in ("JPEG", "WEBP"):
        save_kwargs["quality"] = quality

    img.save(buffer, **save_kwargs)
    buffer.seek(0)

    ext = "jpg" if fmt == "JPEG" else fmt.lower()
    base_name = Path(filename).stem if filename else Path(uploaded_file.name).stem
    return ContentFile(buffer.read(), name=f"{base_name}.{ext}")