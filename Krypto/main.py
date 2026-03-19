import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from vista.app_ventana import AppVentana


def main():
    app = AppVentana()
    app.mainloop()


if __name__ == "__main__":
    main()
