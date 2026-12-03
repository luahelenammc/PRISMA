# SPDX-License-Identifier: Apache-2.0
import copy, json, pathlib, unittest
from reference.deliberation import validate_receipt
ROOT = pathlib.Path(__file__).resolve().parents[1]

class DeliberationTests(unittest.TestCase):
    def setUp(self):
        self.r = json.loads((ROOT / "examples/deliberation-receipt.json").read_text())
    def test_candidate_only(self):
        self.assertEqual(validate_receipt(self.r), "CANDIDATE_ONLY")
    def test_false_independence(self):
        self.r["contributions"][0]["realization"] = "delegated"
        self.assertEqual(validate_receipt(self.r), "UNVERIFIED_EXECUTION")
        self.r["contributions"][0]["execution_ref"] = "observed:worker"
        self.assertEqual(validate_receipt(self.r), "INVALID")
    def test_mixed(self):
        self.r["realization"] = "mixed"
        self.r["contributions"][0].update(realization="delegated", execution_ref="observed:worker")
        self.assertEqual(validate_receipt(self.r), "CANDIDATE_ONLY")
    def test_no_delta_and_work(self):
        self.r["decision"] = "no_delta"
        self.assertEqual(validate_receipt(self.r), "INVALID")
    def test_unknown_contract(self):
        self.r["contract"] = "future/2"
        self.assertEqual(validate_receipt(self.r), "CONTRACT_INCOMPATIBLE")
    def test_duplicate_work(self):
        self.r["candidate_work"].append(copy.deepcopy(self.r["candidate_work"][0]))
        self.assertEqual(validate_receipt(self.r), "INVALID")
    def test_missing_stop_or_revision(self):
        self.r["revision"] = True
        self.assertEqual(validate_receipt(self.r), "INVALID")
