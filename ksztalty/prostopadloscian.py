import time
import numpy as np
import glm
from shape import Shape
from rotate import *


class Prostopadloscian(Shape):
    def __init__(self, color, position, rotation_angle, rotation_axis, flag_if_rotate,
                 a=1.0, b=1.0, c=1.0):
        super().__init__(color, position, rotation_angle, rotation_axis, flag_if_rotate)
        self.a = a
        self.b = b
        self.c = c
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
        ha = self.a / 2
        hb = self.b / 2
        hc = self.c / 2

        v = np.array([
            # przód
            -ha,-hb, hc,   ha,-hb, hc,  -ha, hb, hc,
             ha,-hb, hc,   ha, hb, hc,  -ha, hb, hc,
            # tył
            -ha,-hb,-hc,  -ha, hb,-hc,   ha,-hb,-hc,
             ha,-hb,-hc,  -ha, hb,-hc,   ha, hb,-hc,
            # prawa
             ha,-hb, hc,   ha,-hb,-hc,   ha, hb,-hc,
             ha,-hb, hc,   ha, hb,-hc,   ha, hb, hc,
            # lewa
            -ha,-hb, hc,  -ha, hb,-hc,  -ha,-hb,-hc,
            -ha,-hb, hc,  -ha, hb, hc,  -ha, hb,-hc,
            # góra
            -ha, hb, hc,   ha, hb, hc,   ha, hb,-hc,
            -ha, hb, hc,   ha, hb,-hc,  -ha, hb,-hc,
            # dół
            -ha,-hb, hc,   ha,-hb,-hc,   ha,-hb, hc,
            -ha,-hb, hc,  -ha,-hb,-hc,   ha,-hb,-hc,
        ], dtype=np.float32)

        self.vertex_count = len(v) 
        self._upload(v)


    def display(self, now):
        dt = now - self.last_time
        self.last_time = now

        if self.flag_if_rotate:
            self.angle += 1.0 * dt

        R = z2_rotate_z(self.angle) * z2_rotate_y(self.angle) * z2_rotate_x(self.angle)

        model = glm.translate(glm.mat4(1.0), self.position)
        model = model * R * self.initial_R
        self._draw(model, self.vertex_count)