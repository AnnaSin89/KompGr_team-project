from pathlib import Path
from PIL import Image


def load_texture(path: str | Path) -> Image.Image:
    raise NotImplementedError("Часть 3: load_texture")


def sample_texture(texture: Image.Image, u: float, v: float) -> tuple[int, int, int]:
    raise NotImplementedError("Часть 3: sample_texture")
