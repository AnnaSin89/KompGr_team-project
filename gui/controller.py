from math import degrees, radians, isfinite
from pathlib import Path
from tkinter import filedialog, messagebox, simpledialog

from core.model import Model
from core.transform import Transform
from math3d.vectors import Vector3
from math3d.transforms import transform_mesh
from model_io.mesh_editor import remove_vertices, remove_faces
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

        for key, command in (
            ("apply_transform", self.apply_transform),
            ("reset_transform", self.reset_transform),
            ("remove_vertices", self.delete_vertices),
            ("remove_faces", self.delete_faces)
        ):
            self.window.buttons[key].configure(command=command)
        self.window.file_menu.entryconfigure(
            "Сохранить с трансформациями", command=self.save_transformed
        )
        self.window.model_menu.entryconfigure(
            "Удалить вершины", command=self.delete_vertices
        )
        self.window.model_menu.entryconfigure(
            "Удалить полигоны", command=self.delete_faces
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

    def save_model(self, transformed=False):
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
            mesh = transform_mesh(model.mesh, model.transform) if transformed else model.mesh
            write_obj(mesh, path)
        except NotImplementedError:
            self.show_error(ValueError("Преобразования пока недоступны в этой ветке"))
            return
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

        for key in ("apply_transform", "reset_transform", "remove_vertices", "remove_faces"):
            self.window.buttons[key].configure(state=state)
        for entry in self.window.transform_entries.values():
            entry.configure(state=state)
        self.window.file_menu.entryconfigure("Сохранить с трансформациями", state=state)
        self.window.model_menu.entryconfigure("Удалить вершины", state=state)
        self.window.model_menu.entryconfigure("Удалить полигоны", state=state)
        self.refresh_transform_fields()

    def refresh_transform_fields(self):
        model = self.scene.get_active_model()
        transform = model.transform if model is not None else Transform()
        for key in ("translation", "rotation", "scale"):
            vector = getattr(transform, key)
            for axis in ("x", "y", "z"):
                value = getattr(vector, axis)
                if key == "rotation":
                    value = degrees(value)
                self.window.transform_vars[key][axis].set(str(value))

    def apply_transform(self):
        model = self.scene.get_active_model()
        if model is None:
            return
        try:
            values = {}
            for key in ("translation", "rotation", "scale"):
                numbers = [float(self.window.transform_vars[key][axis].get().replace(",", "."))
                           for axis in ("x", "y", "z")]
                if not all(isfinite(number) for number in numbers):
                    raise ValueError("Введите конечные числа")
                if key == "scale" and 0 in numbers:
                    raise ValueError("Масштаб не может быть нулевым")
                if key == "rotation":
                    numbers = [radians(number) for number in numbers]
                values[key] = Vector3(*numbers)
            model.transform = Transform(**values)
        except ValueError as error:
            self.show_error(error)
            return
        self.refresh_transform_fields()
        self.window.set_status("Трансформации применены")
        self.request_redraw()

    def reset_transform(self):
        model = self.scene.get_active_model()
        if model is None:
            return
        model.transform = Transform()
        self.refresh_transform_fields()
        self.window.set_status("Трансформации сброшены")
        self.request_redraw()

    def save_transformed(self):
        self.save_model(transformed=True)

    @staticmethod
    def parse_indices(text, count):
        indices = [int(part.strip()) - 1 for part in text.split(",")]
        if any(index < 0 or index >= count for index in indices):
            raise ValueError("Номер вне допустимого диапазона")
        return indices

    def delete_vertices(self):
        self.edit_geometry(vertices=True)

    def delete_faces(self):
        self.edit_geometry(vertices=False)

    def edit_geometry(self, vertices):
        model = self.scene.get_active_model()
        if model is None:
            return
        count = len(model.mesh.vertices if vertices else model.mesh.faces)
        if count == 0:
            self.window.set_status("Нет элементов для удаления")
            return
        text = simpledialog.askstring(
            "Удаление геометрии",
            f"Введите номера через запятую (от 1 до {count}):",
            parent=self.window.root
        )
        if text is None:
            return
        try:
            indices = self.parse_indices(text, count)
            if vertices:
                mesh = remove_vertices(model.mesh, indices)
            else:
                cleanup = messagebox.askyesnocancel(
                    "Удаление полигонов", "Удалить неиспользуемые вершины?",
                    parent=self.window.root
                )
                if cleanup is None:
                    return
                mesh = remove_faces(model.mesh, indices, cleanup)
            try:
                prepared = prepare_mesh(mesh)
            except NotImplementedError:
                prepared = None
        except (ValueError, OSError) as error:
            self.show_error(error)
            return
        model.mesh = mesh
        model.render_mesh = prepared
        self.window.set_status(f"Вершин: {len(mesh.vertices)}, полигонов: {len(mesh.faces)}")
        self.request_redraw()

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
