"""Plugin facade of the pipe sizing."""
from pathlib import Path

from pipingplumbingharness.contracts.envelope import Output
from pipingplumbingharness.core import language
from pipingplumbingharness.core.formatting import compact
from pipingplumbingharness.core.module import Module
from pipingplumbingharness.core.storage import read_json
from pipingplumbingharness.modules.pipe_sizing import domain, parameters

HERE = Path(__file__).parent


def words():
    return read_json(HERE / f"words.{language.current()}.json")


def _n(value, digits=2):
    return compact(round(value, digits))


class PipeSizingModule(Module):
    def parse(self, raw):
        return parameters.parse(raw)

    def compute(self, p, requirements):
        return tuple((line, *domain.size_line(line, p.sizes, p.fluid, p.limits)) for line in p.lines)

    def outputs(self, p, r):
        rows = [dict(tag=line.tag, nominal=res.size.nominal, inner_diameter_mm=res.size.inner_mm, velocity_m_s=round(res.velocity_m_s, 3),
                     reynolds=round(res.reynolds), friction_factor=round(res.friction, 5), gradient_pa_m=round(res.gradient_pa_m, 1),
                     pressure_drop_kpa=round(res.drop_kpa, 3), within_limits=ok) for line, res, ok in r]
        return [Output("piping.lines", rows, "-")]

    def markers(self, p, r):
        w = words()
        table = [w["header"], "|---|---|---|---|---|---|---|---|---|"]
        table += [f"| {line.tag} | {_n(line.flow_m3_h)} | {_n(line.length_m + line.fittings_m, 1)} | {res.size.nominal} | "
                  f"{_n(res.size.inner_mm, 1)} | {_n(res.velocity_m_s)} | {compact(round(res.reynolds))} | {_n(res.gradient_pa_m, 0)} | "
                  f"{_n(res.drop_kpa)} |" for line, res, ok in r]
        matters = [w["matters"]["none_fits"].format(tag=line.tag, nominal=res.size.nominal) for line, res, ok in r if not ok]
        matters += [w["matters"]["transitional"].format(tag=line.tag, re=compact(round(res.reynolds))) for line, res, ok in r if res.transitional]
        gradient = w["gradient_limit"].format(limit=_n(p.limits.max_gradient_pa_m, 0)) if p.limits.max_gradient_pa_m else w["no_gradient_limit"]
        return {"FLUID": p.fluid.name, "DENSITY": _n(p.fluid.density_kg_m3, 1), "VISCOSITY": compact(p.fluid.viscosity_pa_s),
                "FLUID_SOURCE": p.fluid.source, "V_MAX": _n(p.limits.max_velocity_m_s), "GRADIENT_LIMIT": gradient,
                "LIMITS_SOURCE": p.limits.source, "CATALOGUE": p.catalogue, "LINES": str(len(r)), "TABLE": "\n".join(table),
                "TOTAL_OK": str(sum(1 for *_, ok in r if ok)),
                "OPEN_MATTERS": "\n".join(f"- {m}" for m in matters) or w["no_matters"]}

    def serialize(self, p, r):
        return dict(lines=[dict(tag=line.tag, nominal=res.size.nominal, ok=ok) for line, res, ok in r])

    def blockers(self, p, r):
        return [words()["matters"]["none_fits"].format(tag=line.tag, nominal=res.size.nominal) for line, res, ok in r if not ok]
