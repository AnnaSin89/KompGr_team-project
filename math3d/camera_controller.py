from math import sin, cos, atan2, asin, pi

from core.camera import Camera
from math3d.vectors import Vector3


def orbit(camera: Camera, delta_yaw: float, delta_pitch: float) -> None:
    offset = camera.position - camera.target
    radius = offset.length()

    if radius == 0:
        raise ValueError("Камера совпадает с целью")

    yaw = atan2(offset.x, -offset.z)
    pitch = asin(max(-1, min(1, offset.y / radius)))

    yaw += delta_yaw
    pitch += delta_pitch

    limit = pi / 2 - 0.001
    pitch = max(-limit, min(limit, pitch))

    x = radius * cos(pitch) * sin(yaw)
    y = radius * sin(pitch)
    z = -radius * cos(pitch) * cos(yaw)

    camera.position = camera.target + Vector3(x, y, z)


def pan(camera: Camera, dx: float, dy: float) -> None:
    forward = (camera.target - camera.position).normalized()
    right = camera.up.cross(forward).normalized()
    up = forward.cross(right).normalized()

    shift = right * dx + up * dy

    camera.position = camera.position + shift
    camera.target = camera.target + shift


def zoom(camera: Camera, distance: float) -> None:
    offset = camera.position - camera.target
    radius = offset.length()
    direction = offset.normalized()

    new_radius = max(0.001, radius - distance)

    camera.position = camera.target + direction * new_radius


def move(camera: Camera, direction: Vector3, distance: float) -> None:
    shift = direction.normalized() * distance

    camera.position = camera.position + shift
    camera.target = camera.target + shift