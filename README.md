# 🔩 MechCalc — Mechanical Engineering Calculator

A lightweight Python toolkit for common mechanical engineering calculations. Useful for quick design checks, prototyping, and learning.

---

## Features

- **Beam Analysis** — Bending stress, deflection (simply supported & cantilever)
- **Gear Calculations** — Gear ratio, speed, torque transmission
- **Stress & Strain** — Normal stress, shear stress, factor of safety
- **Unit Conversion** — Force, pressure, length, torque (SI ↔ Imperial)
- **Fastener Tools** — Bolt torque, clamping force estimation

---

## Getting Started

### Requirements
- Python 3.8+

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/mech-calc.git
cd mech-calc
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

---

## Usage Example

```python
from src.beam import simply_supported_beam
from src.gears import gear_ratio

# Bending stress in a simply supported beam
result = simply_supported_beam(force=5000, length=2.0, moment_of_inertia=8.33e-6, distance=0.05)
print(f"Bending stress: {result['bending_stress']:.2f} Pa")

# Gear ratio
ratio = gear_ratio(driver_teeth=20, driven_teeth=60)
print(f"Gear ratio: {ratio}")
```

---

## Project Structure

```
mech-calc/
├── src/
│   ├── beam.py          # Beam bending & deflection
│   ├── gears.py         # Gear ratio & torque
│   ├── stress.py        # Stress / strain / FoS
│   ├── units.py         # Unit conversions
│   └── fasteners.py     # Bolt torque & clamping
├── tests/
│   └── test_calculations.py
├── docs/
│   └── formulas.md
├── main.py
├── requirements.txt
└── README.md
```

---

## Formulas Reference

See [`docs/formulas.md`](docs/formulas.md) for all equations used.

---

## License

MIT — free to use, modify, and distribute.
