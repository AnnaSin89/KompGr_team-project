import tkinter as tk

from gui.main_window import MainWindow


def main() -> None:
    root = tk.Tk()

    window = MainWindow(root)

    root.mainloop()


if __name__ == "__main__":
    main()
