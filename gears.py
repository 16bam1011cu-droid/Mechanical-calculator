"""
gears.py — Gear ratio, speed, and torque calculations.
"""


def gear_ratio(driver_teeth: int, driven_teeth: int) -> float:
    """
    Velocity ratio of a gear pair.
    GR = N_driven / N_driver

    Args:
        driver_teeth   Number of teeth on the driving gear
        driven_teeth   Number of teeth on the driven gear

    Returns:
        Gear ratio (>1 means speed reduction, torque increase)
    """
    if driver_teeth <= 0 or driven_teeth <= 0:
        raise ValueError("Tooth counts must be positive integers.")
    return driven_teeth / driver_teeth


def output_speed(input_rpm: float, driver_teeth: int, driven_teeth: int) -> float:
    """
    Output shaft speed after a gear reduction/increase.

    Args:
        input_rpm      Speed of the driver shaft [RPM]
        driver_teeth   Teeth on driver gear
        driven_teeth   Teeth on driven gear

    Returns:
        Output speed [RPM]
    """
    gr = gear_ratio(driver_teeth, driven_teeth)
    return input_rpm / gr


def output_torque(input_torque: float, driver_teeth: int, driven_teeth: int, efficiency: float = 0.98) -> float:
    """
    Output torque after a gear pair, accounting for efficiency losses.

    Args:
        input_torque   Torque on driver shaft [N·m]
        driver_teeth   Teeth on driver gear
        driven_teeth   Teeth on driven gear
        efficiency     Gear mesh efficiency (default 0.98)

    Returns:
        Output torque [N·m]
    """
    gr = gear_ratio(driver_teeth, driven_teeth)
    return input_torque * gr * efficiency


def gear_train_ratio(teeth_list: list[int]) -> float:
    """
    Overall ratio of a compound gear train.
    Pass teeth as [driver1, driven1, driver2, driven2, ...]

    Args:
        teeth_list   Alternating driver/driven tooth counts

    Returns:
        Overall gear ratio
    """
    if len(teeth_list) % 2 != 0:
        raise ValueError("teeth_list must have an even number of elements (pairs).")
    ratio = 1.0
    for i in range(0, len(teeth_list), 2):
        ratio *= teeth_list[i + 1] / teeth_list[i]
    return ratio


def pitch_diameter(module: float, teeth: int) -> float:
    """
    Pitch circle diameter for a metric spur gear.
    d = m · z

    Args:
        module   Module [mm]
        teeth    Number of teeth

    Returns:
        Pitch diameter [mm]
    """
    return module * teeth
