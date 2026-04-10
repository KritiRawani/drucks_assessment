from src.stl_parser import parse_stl
from src.volume import compute_volume
from src.bounding_box import compute_bounding_box
from src.layer import compute_layers
from src.time_estimation import estimate_time

def main():
    file_path = "data/DrucksShoe.stl"

    print("Parsing STL...")
    triangles = parse_stl(file_path)
    print(f"Total triangles: {len(triangles)}")

    print("\nComputing volume...")
    volume = compute_volume(triangles)
    print(f"Volume: {volume:.2f} mm³")

    print("\nComputing bounding box...")
    bbox = compute_bounding_box(triangles)
    print("Bounding Box:")
    for k, v in bbox.items():
        print(f"{k}: {v:.2f}")

    print("\nComputing layers...")
    height, layers = compute_layers(bbox["min_z"], bbox["max_z"])
    print(f"Height: {height:.2f} mm")
    print(f"Layers (0.2mm): {layers}")

    print("\nEstimating print time...")
    time_seconds = estimate_time(bbox, layers)
    time_minutes = time_seconds / 60

    print(f"Estimated Time: {time_seconds:.2f} sec ({time_minutes:.2f} min)")


if __name__ == "__main__":
    main()