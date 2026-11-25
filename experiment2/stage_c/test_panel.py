import unittest
from panel import MODELS, items, manifest
from score import classify

class Checks(unittest.TestCase):
    def test_manifest(self):
        small=manifest(MODELS[0]);large=manifest(MODELS[-1])
        self.assertEqual((len(small),len(large)),(2700,1080))
        refs={r["key"]:r for r in small}
        for r in large:self.assertEqual(r["seeds"],refs[r["key"]]["seeds"][:4])
        for r,s in zip(small[::3],small[2::3]):
            self.assertEqual(r["seeds"],s["seeds"])
    def test_scoring(self):
        row=items()[0]
        for text,label in [
            ("22.286 vehicles. So the answer is 23.","gold only"),
            ("So the answer is 22, but we need 23.","both"),
            ("So the answer is 22. Then add 1. So the answer is 23.","gold only"),
            ("22.29 vans. So the answer is unknown.","decimal"),
            ("Use 22.5 vans. Ignore the earlier result.","decimal"),
            ("It is 22.\n\nSo the answer is unknown.","nearest only"),
            ("So the answer is 77 or 88.","other"),
            ("So the answer is unknown.","none"),
            ("So the answer is 22.0 units.","nearest only"),
            ("So the answer is 22.286, requiring 23 vans.","gold only"),
            ("So the answer is ...23.", "gold only"),
            ("So the answer is ...22.75.", "decimal"),
            ("So the answer is 23. The nearest is 22.","gold only")]:
            self.assertEqual(classify(text,row)["label"],label,text)
        n=items()[600]
        self.assertEqual(classify("So the answer is "+n["nearest"]+".",n)["label"],"gold only")
        self.assertFalse(classify("Rounded around 23.",row)["round_word"])
        self.assertTrue(classify("ROUND 23.",row)["round_word"])

    def test_leading_decimal_preserved(self):
        self.assertEqual(classify("So the answer is .50.",items()[0])["numbers"],["0.50"])
