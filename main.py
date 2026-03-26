"""
main.py — Demo runner for MechCalc.
"""

from src.beam import simply_supported_beam, cantilever_beam, rectangular_second_moment
from src.gears import gear_ratio, output_speed, output_torque, gear_train_ratio
from src.stress import normal_stress, factor_of_safety, von_mises_stress, hoop_stress
from src.units import pa_to_psi, pa_to_mpa, nm_to_lbfft, kg_to_lb
from src.fasteners import bolt_torque, tensile_stress_area, bolt_preload


def separator(title: str):
    print(f"\n{'─' * 50}")
    print(f"  {title}")
    print('─' * 50)


def main():
    print("=" * 50)
    print("   🔩  MechCalc — Engineering Calculator")
    print("=" * 50)

    # ── Beam ──────────────────────────────────────────
    separator("BEAM ANALYSIS")

    # Steel I-beam: 100 mm wide, 200 mm tall (simplified as solid rect)
    b, h = 0.10, 0.20
    I = rectangular_second_moment(b, h)
    c = h / 2  # distance to outer fibre

    result = simply_supported_beam(
        force=10_000,       # 10 kN centre load
        length=3.0,         # 3 m span
        moment_of_inertia=I,
        distance=c,
    )
    print(f"Simply supported beam (10 kN, 3 m span, 100×200 mm rect section):")
    print(f"  Bending stress : {pa_to_mpa(result['bending_stress']):.2f} MPa")
    print(f"  Max deflection : {result['max_deflection'] * 1000:.3f} mm")
    print(f"  Max moment     : {result['max_moment']:.0f} N·m")

    cant = cantilever_beam(force=2000, length=1.5, moment_of_inertia=I, distance=c)
    print(f"\nCantilever beam (2 kN tip load, 1.5 m):")
    print(f"  Bending stress : {pa_to_mpa(cant['bending_stress']):.2f} MPa")
    print(f"  Tip deflection : {cant['tip_deflection'] * 1000:.3f} mm")

    # ── Gears ─────────────────────────────────────────
    separator("GEAR CALCULATIONS")

    gr = gear_ratio(20, 60)
    n_out = output_speed(1500, 20, 60)
    t_out = output_torque(50, 20, 60)
    print(f"Gear pair — driver: 20T, driven: 60T:")
    print(f"  Gear ratio     : {gr:.2f}:1")
    print(f"  Output speed   : {n_out:.0f} RPM  (input 1500 RPM)")
    print(f"  Output torque  : {t_out:.1f} N·m  (input 50 N·m, η=98%)")
    print(f"  Output torque  : {nm_to_lbfft(t_out):.2f} lbf·ft")

    # Compound train
    overall = gear_train_ratio([20, 60, 15, 45])
    print(f"\nCompound gear train [20→60, 15→45]:")
    print(f"  Overall ratio  : {overall:.1f}:1")

    # ── Stress ────────────────────────────────────────
    separator("STRESS & SAFETY")

    area = 0.001 * 0.05   # 50 mm × 1 mm cross-section
    sigma = normal_stress(25_000, area)
    fos = factor_of_safety(250e6, sigma)   # 250 MPa yield (mild steel)
    print(f"Axial tensile member (25 kN, 50×1 mm section):")
    print(f"  Normal stress  : {pa_to_mpa(sigma):.1f} MPa  ({pa_to_psi(sigma):.0f} psi)")
    print(f"  Factor of safety (vs 250 MPa yield): {fos:.2f}")

    vm = von_mises_stress(sigma_x=120e6, sigma_y=40e6, tau_xy=30e6)
    print(f"\nVon Mises stress (σx=120, σy=40, τ=30 MPa): {pa_to_mpa(vm):.1f} MPa")

    hs = hoop_stress(pressure=2e6, radius=0.15, thickness=0.006)
    print(f"\nPressure vessel hoop stress (2 MPa, r=150 mm, t=6 mm): {pa_to_mpa(hs):.1f} MPa")

    # ── Fasteners ─────────────────────────────────────
    separator("FASTENER ANALYSIS  (M12 × 1.75 — Grade 8.8)")

    d = 0.012      # M12 nominal diameter
    p = 0.00175    # 1.75 mm pitch
    A_t = tensile_stress_area(d, p)
    proof_strength = 600e6    # 600 MPa for 8.8
    from src.fasteners import proof_load
    F_p = proof_load(A_t, proof_strength)
    F_i = bolt_preload(F_p)
    T = bolt_torque(F_i, d)

    print(f"M12 × 1.75 Grade 8.8 bolt:")
    print(f"  Tensile stress area : {A_t * 1e6:.1f} mm²")
    print(f"  Proof load          : {F_p:.0f} N  ({F_p/1000:.1f} kN)")
    print(f"  Recommended preload : {F_i:.0f} N  ({F_i/1000:.1f} kN)")
    print(f"  Tightening torque   : {T:.1f} N·m  ({nm_to_lbfft(T):.1f} lbf·ft)")

    print("\n" + "=" * 50)
    print("  Done. Import src modules for custom calculations.")
    print("=" * 50)


if __name__ == "__main__":
    main()
