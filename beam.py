"""
beam.py — Beam bending stress and deflection calculations.

Formulas:
  Bending stress:   σ = M·c / I
  Simply supported: δ_max = F·L³ / (48·E·I)
  Cantilever:       δ_max = F·L³ / (3·E·I)
"""


def simply_supported_beam(
    force: float,
    length: float,
    moment_of_inertia: float,
    distance: float,
    elastic_modulus: float = 200e9,
) -> dict:
    """
    Calculate bending stress and max deflection for a simply supported beam
    with a central point load.

    Args:
        force              [N]   Applied central load
        length             [m]   Beam span
        moment_of_inertia  [m⁴]  Second moment of area
        distance           [m]   Distance from neutral axis to outer fibre
        elastic_modulus    [Pa]  Young's modulus (default: 200 GPa — steel)

    Returns:
        dict with 'bending_stress' [Pa] and 'max_deflection' [m]
    """
    moment = (force * length) / 4  # max moment at centre
    bending_stress = (moment * distance) / moment_of_inertia
    max_deflection = (force * length**3) / (48 * elastic_modulus * moment_of_inertia)

    return {
        "bending_stress": bending_stress,
        "max_deflection": max_deflection,
        "max_moment": moment,
    }


def cantilever_beam(
    force: float,
    length: float,
    moment_of_inertia: float,
    distance: float,
    elastic_modulus: float = 200e9,
) -> dict:
    """
    Calculate bending stress and tip deflection for a cantilever beam
    with a point load at the free end.

    Args:
        force              [N]   Applied tip load
        length             [m]   Beam length
        moment_of_inertia  [m⁴]  Second moment of area
        distance           [m]   Distance from neutral axis to outer fibre
        elastic_modulus    [Pa]  Young's modulus (default: 200 GPa — steel)

    Returns:
        dict with 'bending_stress' [Pa] and 'tip_deflection' [m]
    """
    moment = force * length  # max moment at the fixed end
    bending_stress = (moment * distance) / moment_of_inertia
    tip_deflection = (force * length**3) / (3 * elastic_modulus * moment_of_inertia)

    return {
        "bending_stress": bending_stress,
        "tip_deflection": tip_deflection,
        "max_moment": moment,
    }


def rectangular_second_moment(width: float, height: float) -> float:
    """
    Second moment of area for a solid rectangular cross-section.
    I = b·h³ / 12

    Args:
        width   [m]
        height  [m]  (in the bending direction)

    Returns:
        I [m⁴]
    """
    return (width * height**3) / 12


def hollow_circular_second_moment(outer_radius: float, inner_radius: float) -> float:
    """
    Second moment of area for a hollow circular cross-section.
    I = π/4 · (R_o⁴ − R_i⁴)

    Args:
        outer_radius [m]
        inner_radius [m]

    Returns:
        I [m⁴]
    """
    import math
    return (math.pi / 4) * (outer_radius**4 - inner_radius**4)
