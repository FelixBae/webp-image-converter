from pathlib import Path
from PIL import Image
from config import JPEG_QUALITY


def set_background(img: Image.Image) -> Image.Image:
    background = Image.new("RGB", img.size, (255, 255, 255))
    background.paste(img, mask=img.split()[-1])
    return background


def convert_image(file_path: Path) -> None:
    """Konvertiert ein Bild zu JPG im selben Ordner."""
    with Image.open(file_path) as img:
        if img.mode in ("RGBA", "LA"):
            img = set_background(img)
        else:
            img = img.convert("RGB")

        output_path = file_path.with_suffix(".jpg")
        img.save(output_path, "JPEG", quality=JPEG_QUALITY)
