def compute_layers(min_z, max_z, layer_height=0.2):
    """
    Computes number of layers based on height
    """
    height = max_z - min_z
    layers = int(height // layer_height)

    return height, layers