from dataclasses import dataclass, field

from core.camera import Camera
from core.model import Model


@dataclass
class Scene:
    models: list[Model] = field(default_factory=list)
    cameras: list[Camera] = field(default_factory=lambda: [Camera(id=0)])
    active_model_id: int | None = None
    active_camera_id: int = 0

    def add_model(self, model: Model) -> None:
        raise NotImplementedError("Часть 1: add_model")

    def remove_model(self, model_id: int) -> None:
        raise NotImplementedError("Часть 1: remove_model")

    def select_model(self, model_id: int) -> None:
        raise NotImplementedError("Часть 1: select_model")

    def get_active_model(self) -> Model | None:
        raise NotImplementedError("Часть 1: get_active_model")

    def get_active_camera(self) -> Camera:
        raise NotImplementedError("Часть 1: get_active_camera")
