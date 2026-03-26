"""
stress.py — Normal stress, shear stress, factor of safety, and von Mises criterion.
"""
import math


def normal_stress(force: float, area: float) -> float:
    """σ = F / A"""
    return force / area


def shear_stress(shear_force: float, area: float) -> float:
    """τ = V / A"""
    return shear_force / area


def factor_of_safety(ultimate_strength: float, working_stress: float) -> float:
    """FoS = σ_ultimate / σ_working"""
    if working_stress == 0:
        raise ValueError("Working stress cannot be zero.")
    return ultimate_strength / working_stress


def von_mises_stress(sigma_x: float, sigma_y: float = 0.0, tau_xy: float = 0.0) -> float:
    """
    Von Mises equivalent stress for 2D plane stress.
    σ_vm = sqrt(σ_x² − σ_x·σ_y + σ_y² + 3·τ_xy²)

    Args:
        sigma_x  [Pa]  Normal stress in x
        sigma_y  [Pa]  Normal stress in y (default 0)
        tau_xy   [Pa]  Shear stress (default 0)

    Returns:
        Von Mises stress [Pa]
    """
    return math.sqrt(sigma_x**2 - sigma_x * sigma_y + sigma_y**2 + 3 * tau_xy**2)


def thermal_stress(elastic_modulus: float, thermal_expansion: float, delta_temp: float) -> float:
    """
    Thermal stress in a fully constrained member.
    σ = E · α · ΔT

    Args:
        elastic_modulus   [Pa]     Young's modulus
        thermal_expansion [1/°C]  Coefficient of thermal expansion
        delta_temp        [°C]    Temperature change

    Returns:
        Thermal stress [Pa]
    """
    return elastic_modulus * thermal_expansion * delta_temp


def strain(stress: float, elastic_modulus: float) -> float:
    """ε = σ / E"""
    return stress / elastic_modulus


def hoop_stress(pressure: float, radius: float, thickness: float) -> float:
    """
    Hoop (circumferential) stress in a thin-walled pressure vessel.
    σ_h = P · r / t

    Args:
        pressure   [Pa]  Internal pressure
        radius     [m]   Internal radius
        thickness  [m]   Wall thickness

    Returns:
        Hoop stress [Pa]
    """
    return (pressure * radius) / thickness
