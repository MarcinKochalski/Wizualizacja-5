VERTEX_SHADER = """
#version 330 core
layout(location = 0) in vec3 aPos;
uniform mat4 mvp;
void main() { gl_Position = mvp * vec4(aPos, 1.0); }
"""

FRAGMENT_SHADER = """
#version 330 core
uniform vec4 uColor;
out vec4 FragColor;
void main() { FragColor = uColor; }
"""