import os
import sys

def get_base_dir():
    """
    Mengembalikan base directory project.
    Aman untuk:
    - run python biasa
    - run dari folder lain
    - PyInstaller / exe
    """
    if getattr(sys, 'frozen', False):
        # kalau sudah jadi exe
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


BASE_DIR = get_base_dir()


def resource_path(*paths):
    """
    Gabungkan path secara aman.
    Contoh:
    resource_path("Icon", "logo.png")
    """
    return os.path.join(BASE_DIR, *paths)

def icon_path(*paths):
    return resource_path("Icon", *paths)

def font_path(*paths):
    return resource_path("font", *paths)