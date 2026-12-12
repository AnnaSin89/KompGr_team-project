from core.camera import Camera
from core.scene import Scene


def add_camera(scene: Scene, camera: Camera) -> None:
    raise NotImplementedError("Часть 3: add_camera")


def remove_camera(scene: Scene, camera_id: int) -> None:
    raise NotImplementedError("Часть 3: remove_camera")


def select_camera(scene: Scene, camera_id: int) -> None:
    raise NotImplementedError("Часть 3: select_camera")
