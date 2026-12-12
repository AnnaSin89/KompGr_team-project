from PIL import Image
from core.mesh import Mesh
from core.scene import Scene
from core.render_settings import RenderSettings


def prepare_mesh(mesh: Mesh) -> Mesh:
    raise NotImplementedError("Часть 3: prepare_mesh")


def render(scene: Scene, settings: RenderSettings, width: int, height: int) -> Image.Image:
    raise NotImplementedError("Часть 3: render")
