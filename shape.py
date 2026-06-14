from abc import ABC, abstractmethod
import numpy as np
import glm
from OpenGL.GL import *
from shaders import VERTEX_SHADER, FRAGMENT_SHADER


def _make_shader() -> int:
    def compile(src: str, t: int) -> int:
        s = glCreateShader(t)
        glShaderSource(s, src)
        glCompileShader(s)
        return s
    p = glCreateProgram()
    glAttachShader(p, compile(VERTEX_SHADER, GL_VERTEX_SHADER))
    glAttachShader(p, compile(FRAGMENT_SHADER, GL_FRAGMENT_SHADER))
    glLinkProgram(p)
    return p


class Shape(ABC):
    _shader:    int      = None
    projection: glm.mat4 = None
    camera               = None      

    def __init__(self, color, position, rotation_angle, rotation_axis, flag_if_rotate):
        self.color          = color
        self.position       = position
        self.rotation_angle = rotation_angle
        self.rotation_axis  = rotation_axis
        self.flag_if_rotate = flag_if_rotate
        self.vao = None
        self.vbo = None

    def _upload(self, vertices: np.ndarray) -> None:
        self.vao = glGenVertexArrays(1)
        self.vbo = glGenBuffers(1)
        glBindVertexArray(self.vao)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, vertices.nbytes, vertices, GL_STATIC_DRAW)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 0, None)
        glEnableVertexAttribArray(0)
        glBindVertexArray(0)

    def _draw(self, model: glm.mat4, n: int) -> None:
        if Shape._shader is None:
            Shape._shader = _make_shader()
        glUseProgram(Shape._shader)

        mvp = Shape.projection * Shape.camera.get_view() * model
        glUniformMatrix4fv(
            glGetUniformLocation(Shape._shader, "mvp"),
            1, GL_FALSE, glm.value_ptr(mvp)
        )

        glBindVertexArray(self.vao)

        glUniform4f(glGetUniformLocation(Shape._shader, "uColor"), *self.color)
        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
        glDrawArrays(GL_TRIANGLES, 0, n)

        glUniform4f(glGetUniformLocation(Shape._shader, "uColor"), 0.0, 0.0, 0.0, 1.0)
        glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
        glDrawArrays(GL_TRIANGLES, 0, n)

        glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
        glBindVertexArray(0)

    @abstractmethod
    def init(self) -> None: pass

    @abstractmethod
    def display(self, t: float) -> None: pass