import time
import numpy as np
import glm
from shape import Shape
from rotate import *


class Cylinder(Shape):
    def __init__(self, color, position, rotation_angle, rotation_axis, flag_if_rotate,
                 r=0.5, h=1.0):
        super().__init__(color, position, rotation_angle, rotation_axis, flag_if_rotate)
        self.r = r
        self.h = h
        self.last_time = time.time()
        self.angle = 0.0
        self.initial_R = glm.mat4(1.0)

        rad = glm.radians(rotation_angle)
        if rotation_axis[0] == 1:
            self.initial_R *= z2_rotate_x(rad)
        if rotation_axis[1] == 1:
            self.initial_R *= z2_rotate_y(rad)
        if rotation_axis[2] == 1:
            self.initial_R *= z2_rotate_z(rad)


    def init(self):
        verts = []

        y_base = -self.h / 2
        y_top  =  self.h / 2
        step = 10

        for kat in range(0, 360, step):
            a1 = np.radians(kat)
            a2 = np.radians(kat + step)

            x1 = self.r * np.cos(a1)
            z1 = self.r * np.sin(a1)
            x2 = self.r * np.cos(a2)
            z2 = self.r * np.sin(a2)

            # podstawa
            verts.extend([
                0.0, y_base, 0.0,
                x2,  y_base, -z2,
                x1,  y_base, -z1,
            ])
            # góra
            verts.extend([
                0.0, y_top, 0.0,
                x2,  y_top, -z2,
                x1,  y_top, -z1,
            ])
            # bok
            verts.extend([
                x2, y_base, z2,
                x1, y_base, z1,
                x1, y_top,  z1,

                x2, y_base, z2,
                x2, y_top,  z2,
                x1, y_top,  z1,
            ])

        vertex = np.array(verts, dtype=np.float32)
        self.vertex_count = len(vertex) 
        self._upload(vertex)


    def display(self, now):
        dt = now - self.last_time
        self.last_time = now

        if self.flag_if_rotate:
            self.angle += 1.0 * dt

        R = z2_rotate_z(self.angle) * z2_rotate_y(self.angle) * z2_rotate_x(self.angle)

        model = glm.translate(glm.mat4(1.0), self.position)
        model = model * R * self.initial_R
        self._draw(model, self.vertex_count)