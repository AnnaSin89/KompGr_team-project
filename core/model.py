from dataclasses import dataclass, field

from PIL import Image

from core.mesh import Mesh
from core.transform import Transform


@dataclass
class Model:
    id: int
    name: str
    mesh: Mesh
    render_mesh: Mesh | None = None
    transform: Transform = field(default_factory=Transform)
    texture: Image.Image | None = None
    color: tuple[int, int, int] = (180, 180, 180)
    visible: bool = True
