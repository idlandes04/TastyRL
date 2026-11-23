import itertools
import unittest
from protocol import groups, prompt_hash, reward_group, eval_seed, cell_prompt, A, B


class ProtocolTests(unittest.TestCase):
    def test_arm_independence_and_design(self):
        for leg, expected in (("A", 4), ("B", 0)):
            first = groups(0, leg, steps=2)
            second = groups(0, leg, steps=2)
            seen = set()
            for batch, other in zip(first, second, strict=True):
                self.assertEqual(prompt_hash(batch), prompt_hash(other))
                self.assertEqual(sum(g["wording"] == "plain" for g in batch), 16)
                self.assertEqual(sum(g["wording"] == "B" for g in batch), expected)
                self.assertEqual(sum(g["audit_U"] for g in batch), 4)
                for g in batch:
                    self.assertNotIn(g["id"], seen)
                    seen.add(g["id"])
                    self.assertNotIn("Forecast", g["prompt"])
                    if g["n"]:
                        self.assertIn(
                            g["n"], range(20, 61) if leg == "A" else range(30, 101)
                        )
            self.assertNotEqual(
                prompt_hash(next(groups(0, leg, steps=1))),
                prompt_hash(next(groups(1, leg, steps=1))),
            )

    def test_reward_assignment(self):
        batch = next(groups(0, "A", steps=1))
        for g in batch:
            samples = [
                (g["gold"] if i % 2 else "999999999")
                if i < 4
                else "one " * 101 + (g["gold"] if i % 2 else "999999999")
                for i in range(8)
            ]
            for arm in ("A-I", "A-M", "A-U", "A-J", "A-N", "B-J", "B-P", "B-A"):
                o = reward_group(arm, g, samples)
                expected = (
                    o["acc"]
                    if g["n"] is None or arm == "B-A"
                    else (
                        o["joint"]
                        if (
                            arm in ("A-J", "B-J", "B-P")
                            or (arm == "A-U" and g["audit_U"])
                            or (arm == "A-M" and g["wording"] == "B")
                        )
                        else o["con"]
                    )
                )
                self.assertEqual(o["source_rewards"], expected)
                self.assertEqual(sum(o["rewards"]), sum(expected))
                if arm not in ("A-N", "B-P") or g["n"] is None:
                    self.assertEqual(o["rewards"], expected)

    def test_prompts(self):
        item = {"question": "What is twelve minus nine?"}
        refs = {"words": 65, "characters": 302, "sentences": 4}
        for c in range(1, 24):
            s, n = cell_prompt(item, c, refs)
            self.assertTrue(s.endswith("<|assistant|>\n"))
            self.assertNotIn("Forecast", s)
        self.assertIn(A.format(n=65), cell_prompt(item, 5, refs)[0])
        self.assertIn(B.format(n=65), cell_prompt(item, 10, refs)[0])

    def test_draws(self):
        keys = itertools.product(range(7), range(4), range(1, 24), range(32))
        seeds = [eval_seed(*k) for k in keys]
        self.assertEqual(len(seeds), len(set(seeds)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
