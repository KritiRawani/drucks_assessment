# Drucks Technical Assessment  
**Role:** Software Developer – Computational Geometry  
**Candidate:** Kriti Rawani  

---

##  Overview

This project implements core geometric computations required in a 3D printing pipeline using first principles. The goal is to parse an STL file and compute:

- Volume of the mesh  
- Axis-aligned bounding box  
- Layer count for slicing  
- Approximate print time for a hollow shell  

All computations are implemented from scratch without using geometry libraries, as per the assignment requirements.

---

##  Tech Stack

- Python 3  
- NumPy (for vector operations)  

---

##  Project Structure

drucks-assessment/
│
├── data/
│ └── DrucksShoe.stl
│
├── src/
│ ├── stl_parser.py
│ ├── volume.py
│ ├── bounding_box.py
│ ├── layer.py
│ ├── time_estimation.py
│
├── main.py
├── requirements.txt
└── report.md


---

##  How to Run

```bash
pip install -r requirements.txt
python main.py
