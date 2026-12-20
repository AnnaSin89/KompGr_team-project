from tkinter import Canvas

from PIL import Image, ImageTk

from core.scene import Scene
from core.render_settings import RenderSettings
from renderer.render_engine import render


class Viewport:
    def __init__(
        self,
        canvas: Canvas,
        scene: Scene,
        settings: RenderSettings
    ):
        self.canvas = canvas
        self.scene = scene
        self.settings = settings

        self.photo = None
        self.image_id = None

    def show_image(self, image: Image.Image) -> None:
        # Сохраняем ссылку на изображение для Tkinter
        self.photo = ImageTk.PhotoImage(
            image,
            master=self.canvas
        )

        if self.image_id is None:
            self.image_id = self.canvas.create_image(
                0,
                0,
                anchor="nw",
                image=self.photo
            )
        else:
            self.canvas.itemconfigure(
                self.image_id,
                image=self.photo
            )

    def clear(self) -> None:
        if self.image_id is not None:
            self.canvas.delete(self.image_id)

        self.image_id = None
        self.photo = None

    def redraw(self) -> bool:
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        if width <= 1 or height <= 1:
            return False

        image = render(
            self.scene,
            self.settings,
            width,
            height
        )

        self.show_image(image)
        return True