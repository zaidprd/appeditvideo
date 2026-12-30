import unittest
from tools.gen_sfx import rank_results

class LicenseTests(unittest.TestCase):
    def test_reject_noncommercial(self):
        self.assertIsNone(rank_results([{"license": "Attribution NonCommercial", "duration": 1}], 1))
    def test_prefer_cc0(self):
        cc0 = {"license": "Creative Commons 0", "duration": 2}
        self.assertEqual(rank_results([{"license": "Attribution", "duration": 1}, cc0], 1), cc0)
