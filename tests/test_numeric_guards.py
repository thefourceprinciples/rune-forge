import json
import math
import unittest

from rune_forge_mcp import dispatch_tool, eval_cuc
from rune_lexicon import compile_rune_envelope, compose_rune_vectors


class NumericGuardTests(unittest.TestCase):
    def test_eval_cuc_rejects_non_finite_values_in_every_gate_dimension(self):
        for field in ("O", "E", "H", "X"):
            for invalid in (float("nan"), float("inf"), float("-inf")):
                with self.subTest(field=field, invalid=invalid):
                    args = {"O": 0.95, "E": 0.95, "H": 0.95, "X": 0.95}
                    args[field] = invalid
                    result = eval_cuc(args)
                    self.assertEqual(result["gate_status"], "INVALID_NUMERIC_INPUT_HALT")
                    self.assertFalse(result["othala_write_allowed"])
                    self.assertFalse(result["numeric_input_valid"])
                    self.assertEqual(result["invalid_numeric_fields"], [field])
                    self.assertEqual(result["rune_sig"], "ᛰ → ᚺ → ᛁ")
                    json.dumps(result, allow_nan=False)

    def test_eval_cuc_rejects_unparseable_and_null_values(self):
        for invalid in ("not-a-number", None):
            result = eval_cuc({"O": invalid, "E": 0.9, "H": 0.9, "X": 0.9})
            self.assertEqual(result["gate_status"], "INVALID_NUMERIC_INPUT_HALT")
            self.assertEqual(result["invalid_numeric_fields"], ["O"])
            self.assertFalse(result["othala_write_allowed"])

    def test_compile_envelope_rejects_non_finite_and_out_of_range_darkness(self):
        for invalid in (float("nan"), float("inf"), float("-inf"), -0.01, 1.01, "invalid"):
            with self.subTest(invalid=invalid):
                result = compile_rune_envelope("ᛢ → ᛥ → ᛪ", invalid)
                self.assertEqual(result["mode"], "INVALID_NUMERIC_INPUT_HALT")
                self.assertFalse(result["allow_othala_write"])
                self.assertEqual(result["stave"], "ᛰ → ᚺ → ᛁ")
                self.assertEqual(result["invalid_numeric_fields"], ["darkness_dt"])

    def test_mcp_dispatch_does_not_raise_on_unparseable_darkness(self):
        result = dispatch_tool("compile_rune_envelope", {
            "stave": "ᛢ → ᛥ → ᛪ",
            "darkness_dt": "not-a-number",
        })
        self.assertEqual(result["mode"], "INVALID_NUMERIC_INPUT_HALT")
        self.assertFalse(result["allow_othala_write"])

    def test_vector_composition_rejects_non_finite_weights(self):
        for invalid in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(invalid=invalid):
                result = compose_rune_vectors({"ᚨ": invalid}, {})
                self.assertEqual(result["composed_vector"], {})
                self.assertEqual(result["active_opcodes"], [])
                self.assertEqual(result["invalid_numeric_fields"], ["ᚨ"])

    def test_valid_finite_inputs_remain_admissible(self):
        result = eval_cuc({"O": 0.95, "E": 0.95, "H": 0.95, "X": 0.95})
        self.assertTrue(result["numeric_input_valid"])
        self.assertEqual(result["invalid_numeric_fields"], [])
        self.assertNotEqual(result["gate_status"], "INVALID_NUMERIC_INPUT_HALT")

        envelope = compile_rune_envelope("ᛢ → ᛥ → ᛪ", 0.08)
        self.assertEqual(envelope["mode"], "SEALED_ADMISSIBLE")
        self.assertTrue(envelope["allow_othala_write"])


if __name__ == "__main__":
    unittest.main()
