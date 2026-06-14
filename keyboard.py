import sys
import glm
from OpenGL.GLUT import glutPostRedisplay

from ksztalty.prostopadloscian import Prostopadloscian
from ksztalty.ostroslup import Ostroslup
from ksztalty.stozek import Stozek
from ksztalty.cylinder import Cylinder
from ksztalty.kula import Kula
from shape import Shape


def ask_float(text):
    while True:
        try: return float(input(text))
        except ValueError: print("Podaj liczbe.")

def ask_int(text):
    while True:
        try: return int(input(text))
        except ValueError: print("Podaj liczbe calkowita.")

def ask_bool(text):
    while True:
        x = input(text).strip().lower()
        if x == 'y': return True
        if x == 'n': return False
        print("Wpisz y/n.")

def ask_color():
    print("Kolor RGB:")
    return (ask_float("r = "), ask_float("g = "), ask_float("b = "), 1.0)

def ask_position():
    print("Pozycja:")
    return glm.vec3(ask_float("x = "), ask_float("y = "), ask_float("z = "))

def ask_axis():
    print("Osie obrotu (0 lub 1):")
    return glm.vec3(ask_int("x = "), ask_int("y = "), ask_int("z = "))

def ask_common():
    return ask_color(), ask_position(), ask_float("Kat poczatkowy = "), ask_axis(), ask_bool("Czy ma sie obracac? (y/n): ")

def list_shapes(shapes):
    if not shapes: print("Brak bryl."); return
    print("\nLista bryl:")
    for i, s in enumerate(shapes):
        print(f"{i}: {s.__class__.__name__}, pozycja = {s.position}")

def remove_shape(shapes):
    if not shapes: print("Brak bryl do usuniecia."); return
    list_shapes(shapes)
    i = ask_int("Podaj numer bryly do usuniecia: ")
    if 0 <= i < len(shapes): print(f"Usunieto: {shapes.pop(i).__class__.__name__}")
    else: print("Niepoprawny numer.")

def add_prostopadloscian(shapes):
    print("\nDodawanie prostopadloscianu")
    color, position, angle, axis, flag = ask_common()
    s = Prostopadloscian(color=color, position=position, rotation_angle=angle,
                         rotation_axis=axis, flag_if_rotate=flag,
                         a=ask_float("a = "), b=ask_float("b = "), c=ask_float("c = "))
    s.init(); shapes.append(s); print("Dodano prostopadloscian.")

def add_ostroslup(shapes):
    print("\nDodawanie ostroslupu")
    color, position, angle, axis, flag = ask_common()
    s = Ostroslup(color=color, position=position, rotation_angle=angle,
                  rotation_axis=axis, flag_if_rotate=flag,
                  h=ask_float("h = "), d=ask_float("d = "))
    s.init(); shapes.append(s); print("Dodano ostroslup.")

def add_stozek(shapes):
    print("\nDodawanie stozka")
    color, position, angle, axis, flag = ask_common()
    s = Stozek(color=color, position=position, rotation_angle=angle,
               rotation_axis=axis, flag_if_rotate=flag,
               r=ask_float("r = "), h=ask_float("h = "))
    s.init(); shapes.append(s); print("Dodano stozek.")

def add_cylinder(shapes):
    print("\nDodawanie walca")
    color, position, angle, axis, flag = ask_common()
    s = Cylinder(color=color, position=position, rotation_angle=angle,
                 rotation_axis=axis, flag_if_rotate=flag,
                 r=ask_float("r = "), h=ask_float("h = "))
    s.init(); shapes.append(s); print("Dodano walec.")


def make_keyboard(shapes, rotate_ref, proj_ref, update_projection, get_size):
    def keyboard(key, x, y):
        cam = Shape.camera

        if   key == b'\x1b': sys.exit()
        elif key == b'w':    cam.move_forward()
        elif key == b's':    cam.move_back()
        elif key == b'a':    cam.rotate_left()
        elif key == b'd':    cam.rotate_right()
        elif key == b'q':    cam.rotate_up()
        elif key == b'e':    cam.rotate_down()

        elif key == b'v':
            if proj_ref["mode"] == "perspective":
                proj_ref["mode"] = "ortho"
            else:
                proj_ref["mode"] = "perspective"
            ww, hh = get_size()
            update_projection(ww, hh)
            print("Tryb projekcji:", proj_ref["mode"])

        elif key == b'+':
            proj_ref["fov"] = min(120.0, proj_ref["fov"] + 2.0)
            ww, hh = get_size()
            update_projection(ww, hh)
            print("FOV =", proj_ref["fov"])

        elif key == b'-':
            proj_ref["fov"] = max(10.0, proj_ref["fov"] - 2.0)
            ww, hh = get_size()
            update_projection(ww, hh)
            print("FOV =", proj_ref["fov"])

        elif key == b'1':
            proj_ref["near"] = max(0.1, proj_ref["near"] - 0.1)
            ww, hh = get_size()
            update_projection(ww, hh)
            print("NEAR =", proj_ref["near"])

        elif key == b'2':
            proj_ref["near"] += 0.1
            ww, hh = get_size()
            update_projection(ww, hh)
            print("NEAR =", proj_ref["near"])

        elif key == b'3':
            proj_ref["far"] = max(proj_ref["near"] + 1.0, proj_ref["far"] - 1.0)
            ww, hh = get_size()
            update_projection(ww, hh)
            print("FAR =", proj_ref["far"])

        elif key == b'4':
            proj_ref["far"] += 1.0
            ww, hh = get_size()
            update_projection(ww, hh)
            print("FAR =", proj_ref["far"])

        elif key == b'p':    add_prostopadloscian(shapes)
        elif key == b'o':    add_ostroslup(shapes)
        elif key == b'f':    add_stozek(shapes)
        elif key == b'c':    add_cylinder(shapes)
        elif key == b'x':    remove_shape(shapes)
        elif key == b'l':    list_shapes(shapes)

        elif key == b'r':
            rotate_ref[0] = not rotate_ref[0]
            for sh in shapes:
                sh.flag_if_rotate = rotate_ref[0]
            print("Obrot =", rotate_ref[0])

        glutPostRedisplay()
    return keyboard