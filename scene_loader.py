import json
import glm

from camera import Camera
from ksztalty.prostopadloscian import Prostopadloscian
from ksztalty.cylinder import Cylinder
from ksztalty.kula import Kula

def vec3(values):
    return glm.vec3(values[0], values[1], values[2])


def load_scene(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    cam_data = data["camera"]
    camera = Camera()
    camera.pos = vec3(cam_data["position"])
    camera.yaw = cam_data["yaw"]
    camera.pitch = cam_data["pitch"]
    camera._update_front()

    proj_data = data["projection"]
    proj_ref = {
        "mode": proj_data["mode"],
        "fov": proj_data["fov"],
        "near": proj_data["near"],
        "far": proj_data["far"],
        "ortho_size": proj_data["ortho_size"]
    }

    shapes = []

    for obj in data["objects"]:
        common = {
            "color": tuple(obj["color"]),
            "position": vec3(obj["position"]),
            "rotation_angle": obj.get("rotation_angle", 0.0),
            "rotation_axis": vec3(obj.get("rotation_axis", [0, 1, 0])),
            "flag_if_rotate": obj.get("flag_if_rotate", False),
        }

        t = obj["type"].lower()

        if t == "cube":
            shape = Prostopadloscian(
                **common,
                a=obj["a"],
                b=obj["b"],
                c=obj["c"]
            )

        elif t == "cylinder":
            shape = Cylinder(
                **common,
                r=obj["r"],
                h=obj["h"]
            )
        elif t == "kula":
            shape = Kula(
            color=tuple(obj["color"]),
            position=glm.vec3(*obj["position"]),
            rotation_angle=obj["rotation_angle"],
            rotation_axis=glm.vec3(*obj["rotation_axis"]),
            flag_if_rotate=obj["flag_if_rotate"],
            r=obj["r"]
    )

        shape.init()
        shapes.append(shape)

    return camera, proj_ref, shapes