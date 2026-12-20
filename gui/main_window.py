import tkinter as tk
from tkinter import ttk
from gui.viewport import Viewport

from core.scene import Scene
from core.render_settings import RenderSettings
from gui.controller import Controller


class MainWindow:

    def __init__(self, root: tk.Tk):
        self.root = root
        self.scene = Scene()
        self.settings = RenderSettings()

        self.root.title("Software Renderer")
        self.root.geometry("1200x750")
        self.root.minsize(900, 600)

        self.transform_vars = {}
        self.transform_entries = {}
        self.render_vars = {}
        self.buttons = {}

        self.status_var = tk.StringVar(
            master=root,
            value="Готово. Моделей: 0"
        )

        self._create_menu()
        self._create_layout()
        self._create_models_panel()
        self._create_cameras_panel()
        self._create_viewport()
        self._create_transform_panel()
        self._create_appearance_panel()
        self._create_render_panel()
        self._create_geometry_panel()
        self._create_status_bar()

        self.refresh_model_list()
        self.refresh_camera_list()

        self.controller = Controller(self)
        self.controller.bind_events()

        self.controller.request_redraw()

    def _create_menu(self):
        self.menu_bar = tk.Menu(self.root)

        # Меню файла
        self.file_menu = tk.Menu(
            self.menu_bar, tearoff=False
        )

        self.file_menu.add_command(
            label="Открыть OBJ",
            state="disabled"
        )
        self.file_menu.add_command(
            label="Сохранить OBJ",
            state="disabled"
        )
        self.file_menu.add_command(
            label="Сохранить с трансформациями",        
            state="disabled"
        )
        self.file_menu.add_separator()
        self.file_menu.add_command(
            label="Выход",
            command=self.root.destroy
        )

        self.menu_bar.add_cascade(
            label="Файл",
            menu=self.file_menu
        )

        # Меню модели
        self.model_menu = tk.Menu(
            self.menu_bar, tearoff=False
        )

        self.model_menu.add_command(
            label="Добавить модель",
            state="disabled"
        )
        self.model_menu.add_command(
            label="Удалить модель",
            state="disabled"
        )
        self.model_menu.add_separator()
        self.model_menu.add_command(
            label="Удалить вершины",
            state="disabled"
        )
        self.model_menu.add_command(
            label="Удалить полигоны",
            state="disabled"
        )

        self.menu_bar.add_cascade(
            label="Модель",
            menu=self.model_menu
        )

        # Меню камеры
        self.camera_menu = tk.Menu(
            self.menu_bar, tearoff=False
        )

        self.camera_menu.add_command(
            label="Добавить камеру",
            state="disabled"
        )
        self.camera_menu.add_command(
            label="Удалить камеру",
            state="disabled"
        )

        self.menu_bar.add_cascade(
            label="Камера",
            menu=self.camera_menu
        )

        self.root.config(menu=self.menu_bar)

    def _create_layout(self):
        self.main_frame = ttk.Frame(
            self.root, padding=5
        )
        self.main_frame.pack(
            fill="both", expand=True
        )

        self.main_frame.columnconfigure(1, weight=1)
        self.main_frame.rowconfigure(0, weight=1)

        # Левая панель
        self.left_panel = ttk.Frame(
            self.main_frame, padding=5
        )
        self.left_panel.grid(
            row=0, column=0, sticky="ns"
        )

        # Центральная область
        self.center_panel = ttk.Frame(
            self.main_frame
        )
        self.center_panel.grid(
            row=0, column=1, sticky="nsew"
        )

        # Правая панель
        self.right_panel = ttk.Frame(
            self.main_frame, padding=5
        )
        self.right_panel.grid(
            row=0, column=2, sticky="ns"
        )

    def _create_button(self, parent, key, text):
        button = ttk.Button(
            parent,
            text=text,
            state="disabled"
        )

        button.pack(
            fill="x", padx=5, pady=3
        )

        self.buttons[key] = button

        return button

    def _create_models_panel(self):
        frame = ttk.LabelFrame(
            self.left_panel,
            text="Модели",
            padding=5
        )
        frame.pack(fill="both", expand=True)

        self.model_list = tk.Listbox(
            frame,
            width=23,
            height=12,
            exportselection=False
        )
        self.model_list.pack(
            fill="both", expand=True
        )

        self._create_button(
            frame, "add_model", "Добавить модель"
        )
        self._create_button(
            frame, "remove_model", "Удалить модель"
        )

    def _create_cameras_panel(self):
        frame = ttk.LabelFrame(
            self.left_panel,
            text="Камеры",
            padding=5
        )
        frame.pack(
            fill="both",
            expand=True,
            pady=(10, 0)
        )

        self.camera_list = tk.Listbox(
            frame,
            width=23,
            height=6,
            exportselection=False
        )
        self.camera_list.pack(
            fill="both", expand=True
        )

        self._create_button(
            frame, "add_camera", "Добавить камеру"
        )
        self._create_button(
            frame, "remove_camera", "Удалить камеру"
        )

    def _create_viewport(self):
        self.canvas = tk.Canvas(
            self.center_panel,
            background="#282828",
            highlightthickness=0
        )

        self.canvas.pack(fill="both", expand=True)

        self.viewport = Viewport(
            self.canvas,
            self.scene,
            self.settings
        )

    def _create_transform_panel(self):
        frame = ttk.LabelFrame(
            self.right_panel,
            text="Трансформации",
            padding=5
        )
        frame.pack(fill="x")

        groups = [
            ("translation", "Перемещение", "0.0"),
            ("rotation", "Поворот (градусы)", "0.0"),
            ("scale", "Масштаб", "1.0")
        ]

        for key, title, default in groups:
            group = ttk.Frame(frame)
            group.pack(fill="x", pady=4)

            ttk.Label(
                group, text=title
            ).pack(anchor="w")

            axes_frame = ttk.Frame(group)
            axes_frame.pack(fill="x")

            self.transform_vars[key] = {}

            for column, axis in enumerate(("x", "y", "z")):
                ttk.Label(
                    axes_frame,
                    text=axis.upper()
                ).grid(
                    row=0,
                    column=column,
                    padx=3
                )

                variable = tk.StringVar(
                    master=self.root,
                    value=default
                )

                self.transform_vars[key][axis] = variable

                entry = ttk.Entry(
                    axes_frame,
                    textvariable=variable,
                    width=7,
                    state="disabled"
                )
                self.transform_entries[key, axis] = entry
                entry.grid(
                    row=1,
                    column=column,
                    padx=3
                )

        self._create_button(
            frame,
            "apply_transform",
            "Применить"
        )
        self._create_button(
            frame,
            "reset_transform",
            "Сбросить"
        )

    def _create_appearance_panel(self):
        frame = ttk.LabelFrame(
            self.right_panel,
            text="Внешний вид",
            padding=5
        )
        frame.pack(fill="x", pady=(8, 0))

        self._create_button(
            frame, "choose_color", "Цвет модели"
        )
        self._create_button(
            frame, "load_texture", "Загрузить текстуру"
        )
        self._create_button(
            frame, "remove_texture", "Удалить текстуру"
        )

    def _create_render_panel(self):
        frame = ttk.LabelFrame(
            self.right_panel,
            text="Режимы рендера",
            padding=5
        )
        frame.pack(fill="x", pady=(8, 0))

        modes = [
            ("draw_wireframe", "Каркас"),
            ("use_texture", "Текстура"),
            ("use_lighting", "Освещение")
        ]

        for key, title in modes:
            variable = tk.BooleanVar(
                master=self.root,
                value=getattr(self.settings, key)
            )

            self.render_vars[key] = variable

            ttk.Checkbutton(
                frame,
                text=title,
                variable=variable,
                state="disabled"
            ).pack(anchor="w", pady=2)

    def _create_geometry_panel(self):
        frame = ttk.LabelFrame(
            self.right_panel,
            text="Геометрия",
            padding=5
        )
        frame.pack(fill="x", pady=(8, 0))

        self._create_button(
            frame,
            "remove_vertices",
            "Удалить вершины"
        )
        self._create_button(
            frame,
            "remove_faces",
            "Удалить полигоны"
        )

    def _create_status_bar(self):
        ttk.Separator(
            self.root,
            orient="horizontal"
        ).pack(fill="x")

        ttk.Label(
            self.root,
            textvariable=self.status_var,
            padding=5
        ).pack(fill="x")

    def refresh_model_list(self):
        self.model_list.delete(0, tk.END)

        for index, model in enumerate(self.scene.models):
            self.model_list.insert(tk.END, model.name)

            if model.id == self.scene.active_model_id:
                self.model_list.selection_set(index)

    def refresh_camera_list(self):
        self.camera_list.delete(0, tk.END)

        for index, camera in enumerate(self.scene.cameras):
            self.camera_list.insert(tk.END, camera.name)

            if camera.id == self.scene.active_camera_id:
                self.camera_list.selection_set(index)

    def set_status(self, message: str):
        self.status_var.set(message)
