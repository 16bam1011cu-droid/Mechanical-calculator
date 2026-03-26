"""
units.py — SI ↔ Imperial unit conversions for common mechanical quantities.
"""

# ── Force ──────────────────────────────────────────────────────────────────
def n_to_lbf(newtons: float) -> float:
    return newtons * 0.224809

def lbf_to_n(lbf: float) -> float:
    return lbf * 4.44822

# ── Pressure / Stress ──────────────────────────────────────────────────────
def pa_to_psi(pascal: float) -> float:
    return pascal * 0.000145038

def psi_to_pa(psi: float) -> float:
    return psi * 6894.76

def pa_to_mpa(pascal: float) -> float:
    return pascal / 1e6

def mpa_to_pa(mpa: float) -> float:
    return mpa * 1e6

def pa_to_bar(pascal: float) -> float:
    return pascal / 1e5

# ── Length ─────────────────────────────────────────────────────────────────
def m_to_in(meters: float) -> float:
    return meters * 39.3701

def in_to_m(inches: float) -> float:
    return inches * 0.0254

def mm_to_in(mm: float) -> float:
    return mm * 0.0393701

def in_to_mm(inches: float) -> float:
    return inches * 25.4

# ── Torque ─────────────────────────────────────────────────────────────────
def nm_to_lbfft(nm: float) -> float:
    return nm * 0.737562

def lbfft_to_nm(lbfft: float) -> float:
    return lbfft * 1.35582

def nm_to_lbfin(nm: float) -> float:
    return nm * 8.85075

# ── Mass ───────────────────────────────────────────────────────────────────
def kg_to_lb(kg: float) -> float:
    return kg * 2.20462

def lb_to_kg(lb: float) -> float:
    return lb * 0.453592

# ── Temperature ────────────────────────────────────────────────────────────
def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32

def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9

# ── Power ──────────────────────────────────────────────────────────────────
def w_to_hp(watts: float) -> float:
    return watts / 745.7

def hp_to_w(hp: float) -> float:
    return hp * 745.7
