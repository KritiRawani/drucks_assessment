import struct


def is_binary_stl(file_path):
    """
    Detect if STL is binary or ASCII
    """
    with open(file_path, 'rb') as f:
        header = f.read(80)
        if b"solid" in header.lower():
            return False
        return True


def parse_binary_stl(file_path):
    triangles = []

    with open(file_path, 'rb') as f:
        f.seek(80)  # skip header
        num_triangles = struct.unpack('<I', f.read(4))[0]

        for _ in range(num_triangles):
            f.read(12)  # skip normal

            vertices = []
            for _ in range(3):
                vertex = struct.unpack('<fff', f.read(12))
                vertices.append(list(vertex))

            triangles.append(vertices)

            f.read(2)  # skip attribute byte count

    return triangles


def parse_ascii_stl(file_path):
    triangles = []

    with open(file_path, 'r') as f:
        vertices = []

        for line in f:
            line = line.strip()

            if line.startswith("vertex"):
                parts = line.split()
                vertex = [float(parts[1]), float(parts[2]), float(parts[3])]
                vertices.append(vertex)

                if len(vertices) == 3:
                    triangles.append(vertices)
                    vertices = []

    return triangles


def parse_stl(file_path):
    """
    Auto-detect and parse STL
    """
    if is_binary_stl(file_path):
        print("Detected Binary STL")
        return parse_binary_stl(file_path)
    else:
        print("Detected ASCII STL")
        return parse_ascii_stl(file_path)