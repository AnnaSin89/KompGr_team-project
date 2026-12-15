
from core.camera import Camera
from core.scene import Scene


def add_camera(scene: Scene, camera: Camera) -> None:
    for existing_camera in scene.cameras:
        if existing_camera.id == camera.id:
            raise ValueError("Камера с таким ID уже существует")

    scene.cameras.append(camera)


def remove_camera(scene: Scene, camera_id: int) -> None:
    for camera in scene.cameras:
        if camera.id == camera_id:
            if len(scene.cameras) == 1:
                raise ValueError("Нельзя удалить последнюю камеру")

            scene.cameras.remove(camera)

            if scene.active_camera_id == camera_id:
                scene.active_camera_id = scene.cameras[0].id

            return

    raise ValueError("Камера не найдена")


def select_camera(scene: Scene, camera_id: int) -> None:
    for camera in scene.cameras:
        if camera.id == camera_id:
            scene.active_camera_id = camera_id
            return

    raise ValueError("Камера не найдена")
