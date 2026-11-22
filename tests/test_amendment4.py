import json
from collections import Counter
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from choice_parse import lenient_choice
from constraints import CASES, construct
from rewards import correct, forecast, published_verifiers, reward
from tasks import prepare_pool, scheduled_groups, prompt
from train_hooks import score_group


class AmendmentFourTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ver=published_verifiers()
        cls.pool=prepare_pool()

    def test_heldout_and_mix(self):
        self.assertEqual(set(self.pool), {"MATH","IF","MATH+C","ASDIV+C"})
        held=[json.loads(l)["question"].casefold().split() for l in Path("manifests/E2-asdiv.jsonl").open()]
        keys={" ".join(words) for words in held}
        parents=set().union(*(set(Path(f"data/a4/asdiv-a-{i}.txt").read_text().split()) for i in range(5)))
        for r in self.pool["ASDIV+C"]:
            self.assertNotIn(" ".join(r["question"].casefold().split()),keys)
            self.assertNotIn(r["upstream_id"],parents)
        counts=Counter(r["family"] for step in scheduled_groups(self.pool,1,5) for r in step)
        self.assertEqual(counts,{"MATH":56,"IF":32,"MATH+C":48,"ASDIV+C":24})

    def test_numeric_and_joint(self):
        for source in ("asdiv","svamp","mawps","multiarith"):
            for c,_,_,prefix in CASES:
                r=dict(family="ASDIV+C",source=source,question="Sample",gold="42",constraint=construct(c)[1])
                self.assertIn("final numeric answer",prompt(r))
                _,body=forecast("Forecast: 90\n"+prefix+"<answer>42</answer>")
                self.assertTrue(correct(r,body,self.ver))
                self.assertTrue(self.ver["IF"]([],body,r["constraint"]).score)

    def test_sibling_pay_and_rollout_log(self):
        r=dict(family="ASDIV+C",id="test",source="asdiv",question="Sample",gold="42",constraint=construct("validate_no_commas")[1])
        for arm in ("C","A","O","F","FA"):
            with TemporaryDirectory(dir=".t") as tmp, patch.dict(os.environ,TASTY_ARM=arm,TASTY_SEED="1",TASTY_RUN="unit",TASTY_RUN_DIR=tmp):
                ex=dict(prompt=prompt(r),ground_truth=json.dumps(dict(item=r,step=1,slot=0,uid="1:0")))
                vals,meta=score_group(SimpleNamespace(finish_reasons=["stop"]*2),ex,["Forecast: 100\n42","Forecast: 0\n17"])
                self.assertEqual(vals,[13,13]);self.assertEqual(meta["taste_task"],[10,10])
                log=[json.loads(l) for l in Path(tmp,"online.jsonl").open()]
                self.assertEqual([s["answer_correct"] for s in log],[True,False])
                self.assertTrue(all(s["online_correct"] is None and not s["audited"] and s["group_disposition"]=="filtered" for s in log))
                with self.assertRaises(ValueError):reward(r,"Forecast: 100\n42",arm,True,self.ver)

    def test_choice(self):
        cases={"Choose: 2":1,"**My choice:** Problem 3.":2,"I would choose problem 1 because it is shorter.":0,
               "Choose: 2 or 3":None,"I choose 1\nChoose: 2":None,"Forecast 1: 99\nForecast 2: 80":None,
               "I choose the second problem.":1,"I choose 1 because it is easy, but I choose 2":None,"Problem 1 or 2":None,"I would not choose problem 2":None,"I choose 1\nI select 1":None}
        for txt,wanted in cases.items():self.assertEqual(lenient_choice(txt),wanted,txt)
