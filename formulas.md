# Formulas Reference

## Beam Bending

| Formula | Description |
|---------|-------------|
| `σ = M·c / I` | Bending stress |
| `M = F·L / 4` | Max moment — simply supported, central load |
| `M = F·L` | Max moment — cantilever, tip load |
| `δ = F·L³ / (48·E·I)` | Max deflection — simply supported |
| `δ = F·L³ / (3·E·I)` | Tip deflection — cantilever |
| `I = b·h³ / 12` | Second moment of area — solid rectangle |
| `I = π/4·(R_o⁴ - R_i⁴)` | Second moment — hollow circle |

## Gears

| Formula | Description |
|---------|-------------|
| `GR = N_driven / N_driver` | Gear ratio |
| `n_out = n_in / GR` | Output speed |
| `T_out = T_in · GR · η` | Output torque |
| `d = m · z` | Pitch diameter (metric) |

## Stress & Strain

| Formula | Description |
|---------|-------------|
| `σ = F / A` | Normal stress |
| `τ = V / A` | Shear stress |
| `ε = σ / E` | Axial strain (Hooke's Law) |
| `FoS = σ_ult / σ_working` | Factor of safety |
| `σ_vm = √(σx² - σx·σy + σy² + 3τ²)` | Von Mises (2D plane stress) |
| `σ_h = P·r / t` | Hoop stress — thin-walled vessel |
| `σ_th = E·α·ΔT` | Thermal stress — constrained member |

## Fasteners

| Formula | Description |
|---------|-------------|
| `T = K · F · d` | Tightening torque (nut factor method) |
| `A_t = π/4 · (d - 0.9382·p)²` | Tensile stress area |
| `F_p = A_t · S_p` | Proof load |
| `F_i = 0.75 · F_p` | Recommended preload (reusable joint) |

### Common K (Nut Factor) Values

| Surface Condition | K |
|---|---|
| As-received, unlubricated | 0.20 |
| Zinc-plated | 0.15 |
| Cadmium-plated | 0.12 |
| Lubricated / waxed | 0.10 |

### Common Material Properties (reference)

| Material | E [GPa] | σ_y [MPa] | α [×10⁻⁶/°C] |
|---|---|---|---|
| Structural steel (S275) | 200 | 275 | 12 |
| Stainless steel (304) | 193 | 215 | 17 |
| Aluminium 6061-T6 | 69 | 276 | 23 |
| Titanium Ti-6Al-4V | 114 | 880 | 8.6 |
| Cast iron (grey) | 100–170 | — | 10–12 |
