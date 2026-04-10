**Task 1: Volume Computation**

## Approach

The volume is computed using the signed tetrahedra decomposition method.

Each triangle forms a tetrahedron with the origin. The volume is calculated using the scalar triple product:

V = (1/6) * dot(v1, cross(v2, v3))

Summing all signed volumes and taking the absolute value gives the final mesh volume.

Result
Volume = 406,550.65 mm³

**Task 2: Bounding Box & Layer Count**

## Bounding Box
X: [-6.95, 282.61]
Y: [-62.76, 46.27]
Z: [-6.38, 109.87]
Height
116.25 mm
Layer Count (0.2 mm)
581 layers
Insight

The number of layers depends on the orientation of the model. Rotating the model can reduce the Z-height, leading to fewer layers and faster printing.

**Task 3: Print Time Estimation**

## Approach

Since the nozzle traces paths along layer perimeters, print time is estimated based on total path length.

Instead of using a rectangular approximation, a diagonal-based approximation is used:

Perimeter ≈ k × √(width² + depth²)

Where:

k = 3.0 (empirical shape factor)
speed = 60 mm/s
Formula
Time = (k × √(width² + depth²) × layers) / speed
Result
Estimated Time ≈ 8988 sec (~150 minutes)

**Task 4: OrcaSlicer Codebase Navigation**

## Search Strategy

Started by searching for layer_height across the codebase to identify configuration handling, then traced its usage into the slicing pipeline.

Call Chain
UI → PrintConfig → PrintObject → Slicing Engine → Layer Generation
Explanation

Layer height is defined in the print configuration and passed into the slicing engine. During slicing, the Z position is incremented by the layer height to generate successive layers.

Key Files
PrintConfig.cpp / PrintConfig.hpp
PrintObject.cpp
Slicing.cpp
Layer.cpp
![layer_height](image.png)