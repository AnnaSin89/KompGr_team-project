from dataclasses import dataclass


@dataclass
class RenderSettings:
    draw_wireframe: bool = False
    use_texture: bool = False
    use_lighting: bool = False
    background_color: tuple[int, int, int] = (40, 40, 40)
    wireframe_color: tuple[int, int, int] = (0, 0, 0)
    light_strength: float = 0.8
