import time
import math
import glm
from OpenGL.GL import *
from OpenGL.GLUT import *

from shape import Shape
from keyboard import make_keyboard
from scene_loader import load_scene
from ksztalty.robot import Robot


W, H = 800, 600
rotate_ref = [False]


def update_projection(w, h):
    if h == 0:
        h = 1

    aspect = w / h

    if proj_ref["mode"] == "perspective":
        Shape.projection = glm.perspective(
            glm.radians(proj_ref["fov"]),
            aspect,
            proj_ref["near"],
            proj_ref["far"]
        )
    else:
        s = proj_ref["ortho_size"]
        Shape.projection = glm.ortho(
            -s * aspect, s * aspect,
            -s, s,
            proj_ref["near"],
            proj_ref["far"]
        )


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    t = time.time()
    for s in shapes:
        s.display(t)
    robot.display(t)
    glutSwapBuffers()


def reshape(w, h):
    global W, H
    W, H = w, h
    glViewport(0, 0, W, H)
    update_projection(W, H)


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(W, H)
glutCreateWindow(b"OpenGL")

glEnable(GL_DEPTH_TEST)
glClearColor(0.1, 0.1, 0.15, 1.0)
glViewport(0, 0, W, H)

camera, proj_ref, shapes = load_scene("scene.json")
Shape.camera = camera

robot = Robot(start_x=-1, start_z=2, heading=0.0, u1=0.7, u2=0.9)

update_projection(W, H)

glutDisplayFunc(display)
glutReshapeFunc(reshape)
glutIdleFunc(lambda: glutPostRedisplay())
glutKeyboardFunc(make_keyboard(shapes, rotate_ref, proj_ref, update_projection, lambda: (W, H)))
glutMainLoop()