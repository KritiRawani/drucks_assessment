import numpy as np

def triangle_volume(v1, v2, v3):
    """
    Computes signed volume of tetrahedron formed by triangle and origin
    Using scalar triple product
    """
    return np.dot(v1, np.cross(v2, v3)) / 6.0


def compute_volume(triangles):
    total_volume = 0.0

    for tri in triangles:
        v1 = np.array(tri[0])
        v2 = np.array(tri[1])
        v3 = np.array(tri[2])

        total_volume += triangle_volume(v1, v2, v3)

    return abs(total_volume)