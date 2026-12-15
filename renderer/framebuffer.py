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

        self.clear((0, 0, 0))

    def clear(self, color: tuple[int, int, int]) -> None:
        pixel_count = self.width * self.height

        self.pixels = bytearray(color) * pixel_count
        self.z_buffer = [float("inf")] * pixel_count

    def set_pixel(self, x: int, y: int, z: float, color: tuple[int, int, int]) -> None:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return

        index = y * self.width + x

        if z < self.z_buffer[index]:
            offset = index * 3

            self.pixels[offset:offset + 3] = bytes(color)
            self.z_buffer[index] = z

    def to_image(self) -> Image.Image:
        return Image.frombytes(
            "RGB",
            (self.width, self.height),
            bytes(self.pixels),
        )
