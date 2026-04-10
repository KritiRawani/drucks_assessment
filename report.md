# Drucks Technical Assessment

**Role:** Software Developer – Computational Geometry
**Candidate:** Kriti Rawani

---

# 1. Overview

This project implements core geometric computations required in a 3D printing pipeline from first principles. The system parses an STL file and computes:

* Mesh volume
* Axis-aligned bounding box
* Layer count
* Estimated print time

All computations are implemented without using geometry libraries, as required.

---

# 2. Task 1: Volume Computation

## Approach

The volume is computed using the **signed tetrahedra decomposition method**.

Each triangle in the mesh forms a tetrahedron with the origin. The volume contribution of each tetrahedron is calculated using the scalar triple product:

V = (1/6) · dot(v1, cross(v2, v3))

The total volume is obtained by summing all signed volumes and taking the absolute value.

## Result

* **Computed Volume:** 406,550.65 mm³

## Verification (OrcaSlicer)

* **OrcaSlicer Volume:** ~405,000 mm³ *(approximate from slicer UI)*
* **Difference:** ~0.38%

## Explanation of Difference

The small discrepancy is due to:

* Floating-point precision errors
* Mesh triangulation differences
* Internal smoothing/repair done by slicers

---

# 3. Task 2: Bounding Box & Layer Count

## Bounding Box

* X: [-6.95, 282.61]
* Y: [-62.76, 46.27]
* Z: [-6.38, 109.87]

## Model Height

* Height = 109.87 - (-6.38) = **116.25 mm**

## Layer Count

* Layer height = 0.2 mm
* Layers = floor(116.25 / 0.2) = **581 layers**

## Insight: Effect of Orientation

The model is not naturally aligned flat. If rotated:

* Z-height may decrease
* Number of layers reduces
* Print time decreases

Thus, **orientation directly affects manufacturing efficiency**.

---

# 4. Task 3: Print Time Estimation

## Approach

Since the model is printed as a hollow shell, the nozzle follows the **perimeter of each layer**, not the volume.

Exact perimeter computation per layer is complex, so an approximation is used.

## Assumptions

* Perimeter approximated using diagonal of bounding box
* Shape complexity factor (k = 3.0)
* Constant perimeter across layers

## Formula

Time = (k × √(width² + depth²) × layers) / speed

Where:

* width = max_x - min_x
* depth = max_y - min_y
* layers = number of layers
* speed = 60 mm/s

## Result

* **Estimated Time:** 8988 seconds (~150 minutes)

## OrcaSlicer Comparison

* **OrcaSlicer Time:** ~170 minutes *(approximate)*

## Explanation of Difference

The slicer accounts for:

* Acceleration/deceleration
* Travel moves (non-printing motion)
* Path optimization
* Variable per-layer geometry
* Start/stop delays

This implementation assumes:

* Constant speed
* Constant perimeter
* No travel time

Hence, the estimate is lower than the slicer result.

---

# 5. Task 4: OrcaSlicer Codebase Navigation

## Search Strategy

* Searched for `layer_height` across the repository
* Traced its flow from configuration to slicing engine
* Followed how Z positions are generated

## Call Chain

UI → PrintConfig → PrintObject → Slicing → Layer Generation

## Key Files and Observations

### 1. PrintConfig.cpp / PrintConfig.hpp

* Stores `layer_height` as a configurable parameter
* Default value initialized using:

  ```cpp
  def->set_default_value(new ConfigOptionFloat(INITIAL_LAYER_HEIGHT));
  ```

### 2. PrintObject.cpp

* Receives configuration values
* Passes layer height into slicing process

### 3. Slicing.cpp

* Core slicing logic
* Uses layer height to increment Z positions

### 4. Layer.cpp

* Represents individual layers
* Stores Z coordinates for each slice

## Explanation

Layer height is defined in the configuration and passed through the slicing pipeline. During slicing, the Z position is incremented step-by-step using this value to generate layers.

---

# 6. Results Summary Table

| Metric | Computed Value | OrcaSlicer Value |
| ------ | -------------- | ---------------- |
| Volume | 406,550.65 mm³ | ~405,000 mm³     |
| Height | 116.25 mm      | ~116 mm          |
| Layers | 581            | ~580             |
| Time   | ~150 min       | ~170 min         |

---

# 7. Limitations & Improvements

## Limitations

* Perimeter estimation is approximate
* Assumes constant cross-section
* Ignores travel moves and acceleration
* No mesh repair handling

## Improvements

* Slice model layer-by-layer for accurate perimeter
* Implement polygon intersection per Z-plane
* Add acceleration model
* Support adaptive layer height

---

# 8. AI Usage Declaration

AI tools (ChatGPT) were used for:

* Understanding tetrahedra volume computation
* Structuring the report
* Code organization guidance

All code was implemented and understood independently.

Full conversation transcript is included as required.

---

# 9. Conclusion

This implementation demonstrates a foundational understanding of computational geometry in 3D printing, including volume computation, spatial analysis, and slicing principles. While simplified, the approach reflects real-world slicer logic and highlights areas for further improvement.
