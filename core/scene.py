
from dataclasses import dataclass, field

from core.camera import Camera
from core.model import Model


@dataclass
class Scene:
    models: list[Model] = field(default_factory=list)
    cameras: list[Camera] = field(
        default_factory=lambda: [Camera(id=0)]
    )
    active_model_id: int | None = None
    active_camera_id: int = 0

    def add_model(self, model: Model) -> None:
        for existing_model in self.models:
            if existing_model.id == model.id:
                raise ValueError("Модель с таким ID уже существует")

        self.models.append(model)

        if self.active_model_id is None:
            self.active_model_id = model.id

    def remove_model(self, model_id: int) -> None:
        for model in self.models:
            if model.id == model_id:
                self.models.remove(model)

                if self.active_model_id == model_id:
                    if self.models:
                        self.active_model_id = self.models[0].id
                    else:
                        self.active_model_id = None

                return

        raise ValueError("Модель не найдена")

    def select_model(self, model_id: int) -> None:
        for model in self.models:
            if model.id == model_id:
                self.active_model_id = model_id
                return

        raise ValueError("Модель не найдена")

    def get_active_model(self) -> Model | None:
        if self.active_model_id is None:
            return None

        for model in self.models:
            if model.id == self.active_model_id:
                return model

        raise ValueError("Активная модель не найдена")

    def get_active_camera(self) -> Camera:
        for camera in self.cameras:
            if camera.id == self.active_camera_id:
                return camera

        raise ValueError("Активная камера не найдена")
