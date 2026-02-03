# AI-Driven Procedural Terrain Generation

## Overview
This project demonstrates an AI-driven procedural terrain generation system built using Python and NumPy.  
The system generates a 2D grid-based world, applies noise smoothing to create natural terrain gradients, and uses rule-based AI logic to classify terrain into water, land, and mountains.

The project is inspired by terrain generation techniques used in games and simulations.

---

## Features
- Procedural terrain generation using NumPy grids  
- Perlin-like noise smoothing (implemented without external libraries)  
- AI-based rule refinement for terrain classification  
- Clear and modular project structure  
- Terrain visualization using Matplotlib  

---

## Tech Stack
- Python  
- NumPy  
- Matplotlib  

---

## Project Structure
Procedural-Generation-AI/
│
├── src/
│ ├── main.py
│ ├── noise.py
│ ├── ai_refinement.py
│ └── visualize.py
│
├── README.md
└── requirements.txt


---

## How It Works
1. A 2D NumPy grid represents the terrain.
2. Random noise is generated for each grid cell.
3. Noise smoothing is applied to create natural gradients.
4. AI-based rules classify terrain into:
   - Water
   - Land
   - Mountains
5. The final terrain map is visualized.

---

## How to Run
1. Install dependencies:
```bash
pip install -r requirements.txt
cd src
python main.py
