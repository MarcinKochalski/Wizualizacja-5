import math
import glm

def z2_rotate_x(theta):
    c, s = math.cos(theta), math.sin(theta)
    return glm.mat4(
        1,  0,  0, 0,
        0,  c, -s, 0,
        0,  s,  c, 0,
        0,  0,  0, 1
    )

def z2_rotate_y(theta):
    c, s = math.cos(theta), math.sin(theta)
    return glm.mat4(
        c,  0, s, 0,
        0,  1, 0, 0,
       -s,  0, c, 0,
        0,  0, 0, 1
    )

def z2_rotate_z(theta):
    c, s = math.cos(theta), math.sin(theta)
    return glm.mat4(
        c, -s, 0, 0,
        s,  c, 0, 0,
        0,  0, 1, 0,
        0,  0, 0, 1
    )
