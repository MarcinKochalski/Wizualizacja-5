import time
import math
import numpy as np
import glm
from shape import Shape
from rotate import z2_rotate_x, z2_rotate_y, z2_rotate_z
from ksztalty.prostopadloscian import Prostopadloscian
from ksztalty.cylinder import Cylinder


BODY_W    = 0.6
BODY_H    = 0.35
BODY_D    = 0.4
WHEEL_R   = 0.15
WHEEL_H   = 0.08
AXLE_HALF = BODY_W / 2 + WHEEL_H / 2
AXLE_FULL = AXLE_HALF * 2
WHEEL_OFFSET = AXLE_HALF


class Robot:
    def __init__(self, start_x=0.0, start_z=0.0, heading=0.0,
                 u1=3.0, u2=3.3):
        self.x1 = start_x
        self.x2 = start_z
        self.x3 = heading

        self.u1 = u1
        self.u2 = u2

        self.wheel_angle_l = 0.0
        self.wheel_angle_r = 0.0
        self.last_time = time.time()
        self._debug_timer = 0.0
        self.icc_x = 0.0
        self.icc_z = 0.0

        self._build_parts()

    def _build_parts(self):
        body_color  = (0.3, 0.3, 0.9, 1.0)
        wheel_color = (0.15, 0.15, 0.15, 1.0)

        self.body = Prostopadloscian(
            color=body_color,
            position=glm.vec3(0, 0, 0),
            rotation_angle=0.0,
            rotation_axis=glm.vec3(0, 1, 0),
            flag_if_rotate=False,
            a=BODY_W, b=BODY_H, c=BODY_D
        )
        self.body.init()

        self.wheel_l = Cylinder(
            color=wheel_color,
            position=glm.vec3(0, 0, 0),
            rotation_angle=0.0,
            rotation_axis=glm.vec3(0, 1, 0),
            flag_if_rotate=False,
            r=WHEEL_R, h=WHEEL_H
        )
        self.wheel_l.init()

        self.wheel_r_obj = Cylinder(
            color=wheel_color,
            position=glm.vec3(0, 0, 0),
            rotation_angle=0.0,
            rotation_axis=glm.vec3(0, 1, 0),
            flag_if_rotate=False,
            r=WHEEL_R, h=WHEEL_H
        )
        self.wheel_r_obj.init()

    def update(self, now):
        dt = now - self.last_time
        self.last_time = now

        w1 = 0.5 * (self.u1 + self.u2)
        w2 = (1.0 / AXLE_HALF) * (self.u2 - self.u1)

        heading = self.x3 - math.pi / 2

        if abs(w2) < 1e-9:
            self.x1 += math.cos(heading) * w1 * dt
            self.x2 += math.sin(heading) * w1 * dt
        else:
            R = w1 / w2

            self.icc_x = self.x1 - R * math.sin(heading)
            self.icc_z = self.x2 + R * math.cos(heading)

            dtheta = w2 * dt
            cos_dt = math.cos(dtheta)
            sin_dt = math.sin(dtheta)

            dx = self.x1 - self.icc_x
            dz = self.x2 - self.icc_z
            self.x1 = cos_dt * dx - sin_dt * dz + self.icc_x
            self.x2 = sin_dt * dx + cos_dt * dz + self.icc_z

        self.x3 += w2 * dt

        self.wheel_angle_l += (self.u1 / WHEEL_R) * dt
        self.wheel_angle_r += (self.u2 / WHEEL_R) * dt

        self._debug_timer += dt
        if self._debug_timer >= 0.5:
            self._debug_timer = 0.0
            print(f"x1={self.x1:.3f}  x2={self.x2:.3f}  x3={math.degrees(self.x3):.1f}°  ICC=({self.icc_x:.3f}, {self.icc_z:.3f})")

    def display(self, now):
        self.update(now)

        angle = -self.x3

        world = glm.translate(glm.mat4(1.0), glm.vec3(self.x1, WHEEL_R, self.x2))
        world = world * glm.rotate(glm.mat4(1.0), angle, glm.vec3(0, 1, 0))

        body_local = glm.translate(world, glm.vec3(0, BODY_H / 2, 0))
        self.body._draw(body_local, self.body.vertex_count)

        tilt = glm.rotate(glm.mat4(1.0), math.radians(90.0), glm.vec3(0, 0, 1))

        roll_l = glm.rotate(glm.mat4(1.0), self.wheel_angle_l, glm.vec3(0, 1, 0))
        wl_pos = glm.translate(world, glm.vec3(-WHEEL_OFFSET, 0, 0))
        self.wheel_l._draw(wl_pos * tilt * roll_l, self.wheel_l.vertex_count)

        roll_r = glm.rotate(glm.mat4(1.0), self.wheel_angle_r, glm.vec3(0, 1, 0))
        wr_pos = glm.translate(world, glm.vec3(WHEEL_OFFSET, 0, 0))
        self.wheel_r_obj._draw(wr_pos * tilt * roll_r, self.wheel_r_obj.vertex_count)