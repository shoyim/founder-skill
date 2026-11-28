"""examples/matcha-cafe must stay exactly what the tools produce from its inputs."""

import json
import os
import unittest

from _load import ROOT, load

D = os.path.join(ROOT, "examples", "matcha-cafe", "founder")


def read(name):
    with open(os.path.join(D, name), encoding="utf-8") as fh:
        return fh.read()


class Example(unittest.TestCase):
    def test_cfo_report_matches(self):
        ue = load("founder-cfo", "unit_economics")
        spec = ue.load(os.path.join(D, "numbers.json"))
        self.assertEqual(read("cfo.md"), ue.report(spec, ue.analyse(spec)))

    def test_personas_match_the_seed(self):
        panel = load("founder-consumer", "panel")
        cards = panel.deal(json.loads(read("customer.json")), 20, 7)
        self.assertEqual(json.loads(read(os.path.join("panel", "personas.json"))), cards)

    def test_business_plan_matches(self):
        plan = load("founder-plan", "compile")
        v, text = plan.compile_plan(D)
        self.assertEqual(v, "Profitable")
        self.assertEqual(read("business-plan.md"), text)


if __name__ == "__main__":
    unittest.main()
