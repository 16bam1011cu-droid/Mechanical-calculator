"""
fasteners.py — Bolt torque, clamping force, and thread calculations.
"""
import math


def bolt_torque(
    clamp_force: float,
    nominal_diameter: float,
    friction_coefficient: float = 0.15,
) -> float:
    """
    Approximate tightening torque using the nut factor (K-factor) method.
    T = K · F · d

    Args:
        clamp_force          [N]   Target clamping force
        nominal_diameter     [m]   Bolt nominal diameter
        friction_coefficient        Nut factor K (default 0.15 for zinc-plated)

    Returns:
        Required tightening torque [N·m]
    """
    return friction_coefficient * clamp_force * nominal_diameter


def clamp_force_from_torque(
    torque: float,
    nominal_diameter: float,
    friction_coefficient: float = 0.15,
) -> float:
    """
    Estimate clamping force from applied torque.
    F = T / (K · d)
    """
    return torque / (friction_coefficient * nominal_diameter)


def tensile_stress_area(nominal_diameter: float, pitch: float) -> float:
    """
    Tensile stress area for a metric bolt thread.
    A_t = π/4 · ((d - 0.9382·p))²

    Args:
        nominal_diameter [m]   Bolt nominal diameter
        pitch            [m]   Thread pitch

    Returns:
        Tensile stress area [m²]
    """
    d_s = nominal_diameter - 0.9382 * pitch
    return (math.pi / 4) * d_s**2


def proof_load(tensile_stress_area: float, proof_strength: float) -> float:
    """
    Proof load of a bolt.
    F_p = A_t · S_p

    Args:
        tensile_stress_area  [m²]  From tensile_stress_area()
        proof_strength       [Pa]  Material proof strength

    Returns:
        Proof load [N]
    """
    return tensile_stress_area * proof_strength


def bolt_preload(proof_load: float, utilisation: float = 0.75) -> float:
    """
    Recommended preload as a fraction of proof load.
    F_i = utilisation · F_p  (typically 75 % for reusable joints)
    """
    return utilisation * proof_load
