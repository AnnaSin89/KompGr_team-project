from pathlib import Path
from tkinter import filedialog, messagebox

from core.model import Model
from model_io.obj_reader import read_obj
from model_io.obj_writer import write_obj
from renderer.render_engine import prepare_mesh


class Controller:

    def __init__(self, window):
        self.redraw_job = None
        self.window = window
        self.scene = window.scene
        self.next_model_id = max(
            (model.id for model in self.scene.models),
            default=-1
        ) + 1

    def bind_events(self):
        self.window.buttons["add_model"].configure(
            command=self.open_model,
            state="normal"
        )

        self.window.buttons["remove_model"].configure(
            command=self.remove_model
        )

        self.window.file_menu.entryconfigure(
            "Открыть OBJ",
            command=self.open_model,
            state="normal"
        )

        self.window.file_menu.entryconfigure(
            "Сохранить OBJ",
            command=self.save_model
        )

        self.window.model_menu.entryconfigure(
            "Добавить модель",
            command=self.open_model,
            state="normal"
        )

        self.window.model_menu.entryconfigure(
            "Удалить модель",
            command=self.remove_model
        )

        self.window.model_list.bind(
            "<<ListboxSelect>>",
            self.select_model
        )

        self.update_model_controls()

        self.window.canvas.bind(
            "<Configure>",
            self.request_redraw
        )

    def load_model(self, path: str | Path) -> Model:
        mesh = read_obj(path)

        # Временно допускаем загрузку без готового рендера
        try:
            render_mesh = prepare_mesh(mesh)
        except NotImplementedError:
            render_mesh = None

        model = Model(
            id=self.next_model_id,
            name=Path(path).stem,
            mesh=mesh,
            render_mesh=render_mesh
        )

        self.scene.add_model(model)
        self.scene.select_model(model.id)

        self.next_model_id += 1

        return model

    def open_model(self):
        path = filedialog.askopenfilename(
            parent=self.window.root,
            title="Открыть OBJ",
            filetypes=[
                ("OBJ-файлы", "*.obj"),
                ("Все файлы", "*.*")
            ]
        )

        if not path:
            return

        try:
            model = self.load_model(path)
        except (ValueError, OSError) as error:
            self.show_error(error)
            return

        self.window.refresh_model_list()
        self.update_model_controls()

        message = f"Загружена модель: {model.name}"

        if model.render_mesh is None:
            message += " (рендер пока недоступен)"

        self.window.set_status(message)

        self.request_redraw()

    def select_model(self, event=None):
        selection = self.window.model_list.curselection()

        if not selection:
            return

        index = selection[0]

        if index >= len(self.scene.models):
            return

        model = self.scene.models[index]

        self.scene.select_model(model.id)
        self.update_model_controls()

        self.window.set_status(
            f"Выбрана модель: {model.name}"
        )

    def remove_model(self):
        model = self.scene.get_active_model()

        if model is None:
            return

        confirmed = messagebox.askyesno(
            "Удаление модели",
            f"Удалить модель «{model.name}»?",
            parent=self.window.root
        )

        if not confirmed:
            return

        self.scene.remove_model(model.id)

        self.window.refresh_model_list()
        self.update_model_controls()

        self.window.set_status(
            f"Модель удалена. Моделей: {len(self.scene.models)}"
        )

        self.request_redraw()

    def save_model(self):
        model = self.scene.get_active_model()

        if model is None:
            return

        path = filedialog.asksaveasfilename(
            parent=self.window.root,
            title="Сохранить OBJ",
            defaultextension=".obj",
            initialfile=f"{model.name}.obj",
            filetypes=[
                ("OBJ-файлы", "*.obj"),
                ("Все файлы", "*.*")
            ]
        )

        if not path:
            return

        try:
            write_obj(model.mesh, path)
        except (ValueError, OSError) as error:
            self.show_error(error)
            return

        self.window.set_status(
            f"Модель сохранена: {Path(path).name}"
        )

    def update_model_controls(self):
        has_model = self.scene.get_active_model() is not None

        state = "normal" if has_model else "disabled"

        self.window.buttons["remove_model"].configure(
            state=state
        )

        self.window.file_menu.entryconfigure(
            "Сохранить OBJ",
            state=state
        )

        self.window.model_menu.entryconfigure(
            "Удалить модель",
            state=state
        )

    def show_error(self, error: Exception):
        messagebox.showerror(
            "Ошибка",
            str(error),
            parent=self.window.root
        )

        self.window.set_status(
            f"Ошибка: {error}"
        )

    def request_redraw(self, event=None):
        # Отменяем предыдущее запланированное обновление
        if self.redraw_job is not None:
            self.window.root.after_cancel(
                self.redraw_job
            )

        self.redraw_job = self.window.root.after(
            100,
            self.redraw
        )

    def redraw(self):
        self.redraw_job = None

        try:
            self.window.viewport.redraw()

        except NotImplementedError:
            self.window.viewport.clear()
            self.window.set_status(
                "Рендер пока не реализован"
            )

        except (ValueError, OSError) as error:
            self.window.viewport.clear()
            self.show_error(error)