import tkinter as tk
from ui.app_tkinter import AppGaraje


def main():

    ventana = tk.Tk()

    app = AppGaraje(ventana)

    ventana.mainloop()


if __name__ == "__main__":
    main()