"""Darcy-Weisbach with the Colebrook-White friction factor. Pure: SI units, no formatting."""
import math
from dataclasses import dataclass

LAMINAR_RE = 2300.0  # below it the flow is laminar and f = 64 / Re
TURBULENT_RE = 4000.0  # between both the regime is uncertain: the turbulent factor is kept and the line is flagged


@dataclass(frozen=True)
class Size:
    nominal: str
    inner_mm: float
    roughness_mm: float


@dataclass(frozen=True)
class Result:
    size: Size
    velocity_m_s: float
    reynolds: float
    friction: float
    gradient_pa_m: float
    drop_kpa: float
    fits: bool  # within the velocity and, when declared, the gradient limit
    transitional: bool


def friction_factor(reynolds, relative_roughness, tolerance=1e-10, steps=100):
    """Darcy friction factor: 64/Re in laminar flow, otherwise the root of Colebrook-White by fixed-point iteration."""
    if reynolds < LAMINAR_RE:
        return 64.0 / reynolds
    x = -1.8 * math.log10(6.9 / reynolds + (relative_roughness / 3.7) ** 1.11)  # Haaland, only as the starting value
    for _ in range(steps):
        new = -2.0 * math.log10(relative_roughness / 3.7 + 2.51 * x / reynolds)
        if abs(new - x) < tolerance:
            break
        x = new
    return 1.0 / x ** 2


def evaluate(size, flow_m3_s, length_m, fluid, limits):
    d = size.inner_mm / 1000
    velocity = flow_m3_s / (math.pi * d ** 2 / 4)
    reynolds = fluid.density_kg_m3 * velocity * d / fluid.viscosity_pa_s
    f = friction_factor(reynolds, size.roughness_mm / size.inner_mm)
    gradient = f / d * fluid.density_kg_m3 * velocity ** 2 / 2
    fits = velocity <= limits.max_velocity_m_s and (limits.max_gradient_pa_m is None or gradient <= limits.max_gradient_pa_m)
    return Result(size, velocity, reynolds, f, gradient, gradient * length_m / 1000, fits,
                  LAMINAR_RE <= reynolds < TURBULENT_RE)


def size_line(line, sizes, fluid, limits):
    """(chosen result, True) for the smallest size within the limits, or (the largest size, False) when none is."""
    found = [evaluate(s, line.flow_m3_h / 3600, line.length_m + line.fittings_m, fluid, limits)
             for s in sorted(sizes, key=lambda s: s.inner_mm)]
    chosen = next((r for r in found if r.fits), None)
    return (chosen, True) if chosen else (found[-1], False)
