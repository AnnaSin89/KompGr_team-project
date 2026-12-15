
from pathlib import Path

from PIL import Image


def load_texture(path: str | Path) -> Image.Image:
    with Image.open(path) as image:
        return image.convert("RGB")


def sample_texture(texture: Image.Image, u: float, v: float) -> tuple[int, int, int]:
    u = max(0.0, min(1.0, u))
    v = max(0.0, min(1.0, v))

    x = round(u * (texture.width - 1))
    y = round((1.0 - v) * (texture.height - 1))

    return texture.getpixel((x, y))
