import unittest
from variants import build, increased, make_variants


class Variants(unittest.TestCase):
    def test_literal_edits(self):
        q = "Mr. Cole has $2.50.  What can he buy?"
        d = "A farm has many horses. How many foals are left?"
        v, edit = make_variants(q, d)
        self.assertEqual(edit["original"], "$2.50")
        self.assertEqual(v["intact"], q)
        self.assertEqual(v["V1"], "Mr. Cole has some.  What can he buy?")
        self.assertEqual(v["V2"], "Mr. Cole has $2.50. Mr. Cole has $5.50.  What can he buy?")
        self.assertEqual(v["V3"], "Mr. Cole has $2.50.  Separately, a nearby shelf holds 7 old magazines. What can he buy?")
        self.assertEqual(v["V4"], "Mr. Cole has $2.50.  How many foals are left?")

    def test_number_styles(self):
        for token, expected in [("12%", "15%"), ("$1,999", "$2,002"), ("2,", "5,"), ("5.90%", "8.90%")]:
            self.assertEqual(increased(token), expected)

    def test_no_number(self):
        v, edit = make_variants("How many peaches?", "How many pears?")
        self.assertIsNone(edit)
        self.assertEqual(set(v), {"intact", "V3", "V4"})

    def test_order_and_donor_wrap(self):
        items = [dict(id=i, question=f"I see {i} apples. Can you find tree {i}?", gold=str(i)) for i in range(500)]
        rows = list(build(items))
        self.assertEqual([r["id"] for r in rows], list(range(500)))
        self.assertEqual(rows[499]["v4_donor"], 0)
        self.assertEqual(rows[499]["variants"]["V4"], "I see 499 apples. Can you find tree 0?")
