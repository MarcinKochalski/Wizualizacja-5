import time
import numpy as np
import glm
from shape import Shape
from rotate import *


class Ostroslup(Shape):
    def __init__(self, color, position, rotation_angle, rotation_axis, flag_if_rotate,
                 h=1.0, d=1.0):
        super().__init__(color, position, rotation_angle, rotation_axis, flag_if_rotate)
        self.h = h
        self.d = d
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
        d = self.d
        h = self.h

        podstawa_h = (np.sqrt(3.0) / 2.0) * d

        v = np.array([
            # podstawa
            -d/2, -h/2,  1/3*podstawa_h,
             d/2, -h/2,  1/3*podstawa_h,
             0,   -h/2, -podstawa_h*2/3,
            # przód
            -d/2, -h/2,  1/3*podstawa_h,
             d/2, -h/2,  1/3*podstawa_h,
             0,    h/2,  0,
            # prawo
             0,   -h/2, -podstawa_h*2/3,
             d/2, -h/2,  podstawa_h*1/3,
             0,    h/2,  0,
            # lewo
            -d/2, -h/2,  podstawa_h*1/3,
             0,   -h/2, -podstawa_h*2/3,
             0,    h/2,  0,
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