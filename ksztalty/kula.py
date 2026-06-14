import math
import numpy as np
import glm

from shape import Shape
from rotate import *
import time

class Kula(Shape):
    STACKS = 20
    SECTORS = 20

    def __init__(self, color, position, rotation_angle, rotation_axis, flag_if_rotate, r):
        super().__init__(color, position, rotation_angle, rotation_axis, flag_if_rotate)
        self.r = r
        self.vertices = None
        self.vertex_count = 0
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

    def init(self) -> None:
        verts = []

        for i in range(self.STACKS):
            stack1 = math.pi / 2 - i * math.pi / self.STACKS
            stack2 = math.pi / 2 - (i + 1) * math.pi / self.STACKS

            y1 = self.r * math.sin(stack1)
            y2 = self.r * math.sin(stack2)

            xr1 = self.r * math.cos(stack1)
            xr2 = self.r * math.cos(stack2)

            for j in range(self.SECTORS):
                sector1 = j * 2 * math.pi / self.SECTORS
                sector2 = (j + 1) * 2 * math.pi / self.SECTORS

                p1 = [xr1 * math.cos(sector1), y1, xr1 * math.sin(sector1)]
                p2 = [xr2 * math.cos(sector1), y2, xr2 * math.sin(sector1)]
                p3 = [xr1 * math.cos(sector2), y1, xr1 * math.sin(sector2)]
                p4 = [xr2 * math.cos(sector2), y2, xr2 * math.sin(sector2)]

                if i != 0:
                    verts.extend(p1)
                    verts.extend(p2)
                    verts.extend(p3)

                if i != self.STACKS - 1:
                    verts.extend(p3)
                    verts.extend(p2)
                    verts.extend(p4)

        self.vertices = np.array(verts, dtype=np.float32)
        self.vertex_count = len(verts) // 3
        self._upload(self.vertices)

    def display(self, now):
        dt = now - self.last_time
        self.last_time = now

        if self.flag_if_rotate:
            self.angle += 1.0 * dt

        R = z2_rotate_z(self.angle) * z2_rotate_y(self.angle) * z2_rotate_x(self.angle)

        model = glm.translate(glm.mat4(1.0), self.position)
        model = model * R * self.initial_R
        self._draw(model, self.vertex_count)