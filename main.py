from PIL import Image
from pathlib import Path

input_folder = Path("input")
output_folder = Path("output")
output_folder.mkdir(parents=True, exist_ok=True)


def set_background(img):
    background = Image.new("RGB", img.size, (255, 255, 255))
    if img.mode in ("RGBA", "LA"):
        background.paste(img, mask=img.split()[-1])
    else:
        background.paste(img)
    return background

def convert_image(output_folder, set_background, file_path):
    with Image.open(file_path) as img:
        if img.mode in ("RGBA", "LA"):
            img = set_background(img)
        else:
            img = img.convert("RGB")

                # Neuer Dateiname mit .jpg
        output_path = output_folder / (file_path.stem + ".jpg")

        img.save(output_path, "JPEG", quality=95)
        print(f"Converted: {file_path.name} -> {output_path.name}")

for file_path in input_folder.iterdir():
    if file_path.is_file():
        try:
            if file_path.suffix.lower() == ".webp":
                convert_image(output_folder, set_background, file_path)

        except Exception as e:
            print(f"Error with file {file_path.name}: {e}")