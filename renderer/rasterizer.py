
from dataclasses import dataclass
from math import ceil, floor

from PIL import Image

from math3d.vectors import Vector2, Vector3
from renderer.framebuffer import FrameBuffer
from renderer.texture import sample_texture


@dataclass
class RasterVertex:
    position: Vector3
    uv: Vector2 | None
    normal: Vector3
    inv_w: float


def rasterize_triangle(
    framebuffer: FrameBuffer,
    v0: RasterVertex,
    v1: RasterVertex,
    v2: RasterVertex,
    color: tuple[int, int, int],
    texture: Image.Image | None = None,
) -> None:
    p0 = v0.position
    p1 = v1.position
    p2 = v2.position

    denominator = (
        (p1.y - p2.y) * (p0.x - p2.x)
        + (p2.x - p1.x) * (p0.y - p2.y)
    )

    if abs(denominator) < 1e-10:
        return

    min_x = max(0, floor(min(p0.x, p1.x, p2.x)))
    max_x = min(framebuffer.width - 1, ceil(max(p0.x, p1.x, p2.x)))

    min_y = max(0, floor(min(p0.y, p1.y, p2.y)))
    max_y = min(framebuffer.height - 1, ceil(max(p0.y, p1.y, p2.y)))

    has_texture = (
        texture is not None
        and v0.uv is not None
        and v1.uv is not None
        and v2.uv is not None
    )

    for y in range(min_y, max_y + 1):
        for x in range(min_x, max_x + 1):
            # Барицентрические координаты.
            a = (
                (p1.y - p2.y) * (x - p2.x)
                + (p2.x - p1.x) * (y - p2.y)
            ) / denominator

            b = (
                (p2.y - p0.y) * (x - p2.x)
                + (p0.x - p2.x) * (y - p2.y)
            ) / denominator

            c = 1.0 - a - b

            if a < -1e-9 or b < -1e-9 or c < -1e-9:
                continue

            z = a * p0.z + b * p1.z + c * p2.z
            pixel_color = color

            if has_texture:
                # Перспективная коррекция UV.
                w0 = a * v0.inv_w
                w1 = b * v1.inv_w
                w2 = c * v2.inv_w

                weight = w0 + w1 + w2

                if weight > 0:
                    u = (
                        w0 * v0.uv.x
                        + w1 * v1.uv.x
                        + w2 * v2.uv.x
                    ) / weight

                    v = (
                        w0 * v0.uv.y
                        + w1 * v1.uv.y
                        + w2 * v2.uv.y
                    ) / weight

                    pixel_color = sample_texture(texture, u, v)

            framebuffer.set_pixel(x, y, z, pixel_color)

def draw_line(
    framebuffer: FrameBuffer,
    start: RasterVertex,
    end: RasterVertex,
    color: tuple[int, int, int],
) -> None:
    p0 = start.position
    p1 = end.position

    dx = p1.x - p0.x
    dy = p1.y - p0.y
    dz = p1.z - p0.z

    steps = ceil(max(abs(dx), abs(dy)))

    if steps == 0:
        framebuffer.set_pixel(
            round(p0.x), round(p0.y), min(p0.z, p1.z) - 1e-6, color
        )
        return

    for i in range(steps + 1):
        t = i / steps

        x = round(p0.x + dx * t)
        y = round(p0.y + dy * t)
        z = p0.z + dz * t

        # Небольшое смещение глубины для отображения сетки.
        framebuffer.set_pixel(x, y, z - 1e-6, color)


def draw_triangle_wireframe(
    framebuffer: FrameBuffer,
    v0: RasterVertex,
    v1: RasterVertex,
    v2: RasterVertex,
    color: tuple[int, int, int],
) -> None:
    draw_line(framebuffer, v0, v1, color)
    draw_line(framebuffer, v1, v2, color)
    draw_line(framebuffer, v2, v0, color)
