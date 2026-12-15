"""PLB-MC-01: hydraulic sizing of pipes by Darcy-Weisbach and Colebrook-White."""
import json
import unittest

from pipingplumbingharness.core.errors import ParameterError
from pipingplumbingharness.modules.pipe_sizing import domain, parameters
from tests.support import EXAMPLES

RAW = json.loads((EXAMPLES / "utility-water" / "inputs" / "pipe-sizing.json").read_text(encoding="utf-8"))


class FrictionTest(unittest.TestCase):
    def test_laminar_flow_is_64_over_re(self):
        self.assertAlmostEqual(domain.friction_factor(1000, 1e-3), 0.064)

    def test_colebrook_meets_its_own_equation(self):
        import math
        for re, rr in ((1e4, 0.0), (1e5, 1e-4), (1e6, 1e-3)):
            f = domain.friction_factor(re, rr)
            self.assertAlmostEqual(1 / math.sqrt(f), -2 * math.log10(rr / 3.7 + 2.51 / (re * math.sqrt(f))), places=8)

    def test_a_known_point_of_the_moody_chart(self):
        self.assertAlmostEqual(domain.friction_factor(1e5, 1e-4), 0.0185, places=3)


class SizingTest(unittest.TestCase):
    def setUp(self):
        self.p = parameters.parse(RAW)

    def size(self, tag):
        line = next(x for x in self.p.lines if x.tag == tag)
        return domain.size_line(line, self.p.sizes, self.p.fluid, self.p.limits)

    def test_the_smallest_size_within_both_limits_is_chosen(self):
        result, ok = self.size("L-02")  # 2" runs at 3.2 m/s; 3" at 1.46 m/s and about 278 Pa/m by Swamee-Jain
        self.assertTrue(ok)
        self.assertEqual(result.size.nominal, '3"')
        self.assertAlmostEqual(result.gradient_pa_m, 278, delta=3)
        self.assertAlmostEqual(result.drop_kpa, result.gradient_pa_m * 170 / 1000)

    def test_the_velocity_alone_can_decide(self):
        self.assertEqual(self.size("L-03")[0].size.nominal, '6"')  # 4" runs at 2.03 m/s

    def test_transitional_flow_is_flagged(self):
        self.assertTrue(self.size("L-04")[0].transitional)

    def test_when_no_size_fits_the_largest_is_reported_and_not_accepted(self):
        line = parameters.Line("X", 500, 10, 0)
        result, ok = domain.size_line(line, self.p.sizes, self.p.fluid, self.p.limits)
        self.assertFalse(ok)
        self.assertEqual(result.size.nominal, '6"')

    def test_without_a_gradient_limit_only_the_velocity_counts(self):
        raw = json.loads(json.dumps(RAW))
        del raw["limits"]["max_gradient_pa_m"]
        self.assertIsNone(parameters.parse(raw).limits.max_gradient_pa_m)

    def test_lines_need_their_own_tags(self):
        raw = json.loads(json.dumps(RAW))
        raw["lines"][1]["tag"] = "L-01"
        with self.assertRaises(ParameterError):
            parameters.parse(raw)


if __name__ == "__main__":
    unittest.main()
