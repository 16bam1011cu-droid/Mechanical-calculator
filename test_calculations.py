"""
test_calculations.py — Unit tests for MechCalc modules.
Run with: python -m pytest tests/ -v
"""

import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.beam import simply_supported_beam, cantilever_beam, rectangular_second_moment
from src.gears import gear_ratio, output_speed, output_torque, gear_train_ratio
from src.stress import normal_stress, shear_stress, factor_of_safety, von_mises_stress, hoop_stress
from src.units import pa_to_psi, psi_to_pa, nm_to_lbfft, lbfft_to_nm
from src.fasteners import bolt_torque, clamp_force_from_torque


# ── Beam tests ──────────────────────────────────────────────────────────────

def test_rectangular_second_moment():
    I = rectangular_second_moment(0.1, 0.2)
    assert abs(I - (0.1 * 0.2**3) / 12) < 1e-12

def test_simply_supported_bending_stress():
    I = rectangular_second_moment(0.1, 0.2)
    r = simply_supported_beam(10_000, 3.0, I, 0.1)
    assert r["bending_stress"] > 0
    assert r["max_deflection"] > 0
    assert abs(r["max_moment"] - 7500) < 0.1

def test_cantilever_beam():
    I = rectangular_second_moment(0.05, 0.1)
    r = cantilever_beam(1000, 2.0, I, 0.05)
    assert abs(r["max_moment"] - 2000) < 0.1
    assert r["tip_deflection"] > 0


# ── Gear tests ──────────────────────────────────────────────────────────────

def test_gear_ratio():
    assert gear_ratio(20, 60) == 3.0
    assert gear_ratio(40, 20) == 0.5

def test_output_speed():
    assert output_speed(1500, 20, 60) == 500.0

def test_output_torque():
    assert abs(output_torque(100, 20, 60, efficiency=1.0) - 300.0) < 1e-9

def test_gear_train_ratio():
    ratio = gear_train_ratio([20, 60, 15, 45])
    assert abs(ratio - 9.0) < 1e-9


# ── Stress tests ─────────────────────────────────────────────────────────────

def test_normal_stress():
    assert normal_stress(1000, 0.01) == 100_000

def test_factor_of_safety():
    assert factor_of_safety(250e6, 125e6) == 2.0

def test_von_mises_uniaxial():
    # Pure uniaxial: should equal sigma_x
    vm = von_mises_stress(100e6, 0, 0)
    assert abs(vm - 100e6) < 1

def test_hoop_stress():
    hs = hoop_stress(1e6, 0.1, 0.005)
    assert abs(hs - 20e6) < 1


# ── Unit conversion tests ────────────────────────────────────────────────────

def test_pressure_roundtrip():
    original = 100_000
    assert abs(psi_to_pa(pa_to_psi(original)) - original) < 1

def test_torque_roundtrip():
    original = 50.0
    assert abs(lbfft_to_nm(nm_to_lbfft(original)) - original) < 1e-6


# ── Fastener tests ───────────────────────────────────────────────────────────

def test_bolt_torque_roundtrip():
    d, K, F = 0.012, 0.15, 30_000
    T = bolt_torque(F, d, K)
    F_back = clamp_force_from_torque(T, d, K)
    assert abs(F_back - F) < 1e-6
