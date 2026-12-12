from PIL import Image


class FrameBuffer:
    width: int
    height: int
    pixels: bytearray
    z_buffer: list[float]

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.pixels = bytearray()
        self.z_buffer = []
        # Выделение буферов и их заполнение — часть 3.

    def clear(self, color: tuple[int, int, int]) -> None:
        raise NotImplementedError("Часть 3: clear")

    def set_pixel(self, x: int, y: int, z: float, color: tuple[int, int, int]) -> None:
        raise NotImplementedError("Часть 3: set_pixel")

    def to_image(self) -> Image.Image:
        raise NotImplementedError("Часть 3: to_image")
