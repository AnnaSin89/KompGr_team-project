from core.camera import Camera
from math3d.vectors import Vector3


def orbit(camera: Camera, delta_yaw: float, delta_pitch: float) -> None:
    raise NotImplementedError("Часть 2: orbit")


def pan(camera: Camera, dx: float, dy: float) -> None:
    raise NotImplementedError("Часть 2: pan")


def zoom(camera: Camera, distance: float) -> None:
    raise NotImplementedError("Часть 2: zoom")


def move(camera: Camera, direction: Vector3, distance: float) -> None:
    raise NotImplementedError("Часть 2: move")
