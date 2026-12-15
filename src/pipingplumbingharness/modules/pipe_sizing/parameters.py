"""Inputs of the pipe sizing: the fluid, the limits, the catalogue and the lines. Every value is declared."""
from dataclasses import dataclass

from pipingplumbingharness.core.errors import ParameterError
from pipingplumbingharness.core.parameters import ParameterReader
from pipingplumbingharness.modules.pipe_sizing.domain import Size


@dataclass(frozen=True)
class Fluid:
    name: str
    density_kg_m3: float
    viscosity_pa_s: float
    source: str


@dataclass(frozen=True)
class Limits:
    max_velocity_m_s: float
    max_gradient_pa_m: object  # None: only the velocity limits the size
    source: str


@dataclass(frozen=True)
class Line:
    tag: str
    flow_m3_h: float
    length_m: float
    fittings_m: float


@dataclass(frozen=True)
class Parameters:
    fluid: Fluid
    limits: Limits
    catalogue: str
    sizes: tuple
    lines: tuple


def parse(raw):
    root = ParameterReader(raw, "pipe-sizing")
    f, lim, cat = root.section("fluid"), root.section("limits"), root.section("catalogue")
    fluid = Fluid(f.text("name"), f.number("density_kg_m3", 1, 25000), f.number("viscosity_pa_s", 1e-7, 100), f.text("source"))
    gradient = None if lim.raw("max_gradient_pa_m", None) is None else lim.number("max_gradient_pa_m", 1)
    limits = Limits(lim.number("max_velocity_m_s", 0.01, 100), gradient, lim.text("source"))
    sizes = tuple(Size(s.text("nominal"), s.number("inner_diameter_mm", 1, 5000), s.number("roughness_mm", 0, 50))
                  for s in cat.items("sizes"))
    if not sizes:
        raise ParameterError("pipe-sizing.catalogue.sizes: at least one size")
    lines = tuple(Line(x.text("tag"), x.number("flow_m3_h", 1e-6), x.number("length_m", 0.01),
                       x.number("fittings_equivalent_length_m", 0, default=0.0)) for x in root.items("lines"))
    tags = [x.tag for x in lines]
    if not lines or len(set(tags)) != len(tags):
        raise ParameterError("pipe-sizing.lines: at least one line, each with its own tag")
    return Parameters(fluid, limits, cat.text("name"), sizes, lines)
