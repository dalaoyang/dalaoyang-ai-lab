import io
import runpy
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/token-audit"
summarize = runpy.run_path(str(SKILL / "scripts/audit.py"))["summarize"]
HEADER = "call,session,input,cached,output\n"


class AuditTests(unittest.TestCase):
    def test_example(self):
        with (SKILL / "examples/calls.csv").open(encoding="utf-8") as stream:
            self.assertEqual(summarize(stream), dict(
                calls=4, sessions=2, cached_input=800, uncached_input=600,
                output=150, first_uncached=450, first_share_pct=75))

    def test_cached_only(self):
        result = summarize(io.StringIO(HEADER + "1,A,10,10,1"))
        self.assertIsNone(result["first_share_pct"])

    def test_bad_inputs(self):
        for data in ("", HEADER, HEADER + "x,A,4,5,1", HEADER + "x,A,4,0,-1",
                     HEADER + "x,A,4,0,1\nx,B,5,1,0", HEADER + "x,A,4,,1",
                     HEADER + "x,A,4,1,2,3", HEADER + "x, ,4,0,1"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                summarize(io.StringIO(data))
