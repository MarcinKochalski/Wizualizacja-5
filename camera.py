import math
import glm

class Camera:
    def __init__(self):
        self.pos   = glm.vec3(0, 0, 3)
        self.yaw   = -90.0
        self.pitch = 0.0
        self.front = glm.vec3(0, 0, -1)
        self._update_front()

    def get_view(self):
        return glm.lookAt(self.pos, self.pos + self.front, glm.vec3(0, 1, 0))

    def move_forward(self):  self.pos += 0.3 * self.front
    def move_back(self):     self.pos -= 0.3 * self.front

    def rotate_left(self):   self.yaw -= 3.0;  self._update_front()
    def rotate_right(self):  self.yaw += 3.0;  self._update_front()
    def rotate_up(self,angle = 3):     self.pitch = min(89.0, self.pitch + angle); self._update_front()
    def rotate_down(self,angle = 3):   self.pitch = max(-89.0, self.pitch - angle); self._update_front()

    def _update_front(self):
        yr = math.radians(self.yaw)
        pr = math.radians(self.pitch)
        self.front = glm.normalize(glm.vec3(
            math.cos(yr) * math.cos(pr),
            math.sin(pr),
            math.sin(yr) * math.cos(pr)
        ))