# charged-particle-magnetic-field-simulation

## Overview
This project numerically simulates the motion of charged particles confined in a 2D geometry under a perpendicular magnetic field.
It demonstrates:
- Classical cyclotron motion
- Skipping orbits at boundaries
- Emergent edge-state bias analogous to classical Hall transport
The simulation visualizes multi-particle trajectories and computes spatial probability density maps to analyze edge accumulation under strong magnetic fields.

## Physics Background
The particle dynamics follow the Lorentz force:
**F = q (v × B)**

Under a uniform magnetic field perpendicular to the plane:
- Free particles execute circular cyclotron motion
- Boundary reflections produce skipping orbits
- Strong fields lead to edge-localized transport
- The system is integrated numerically using discrete time-stepping methods.

## Features
- Adjustable magnetic field strength
- Multi-particle injection
- Boundary reflections
- Trajectory visualization
- Probability density heatmap generation

## How to Run
pip install -r requirements.txt
python main.py