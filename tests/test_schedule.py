import json
from pathlib import Path
from queue import Queue
from types import SimpleNamespace
import unittest

from train_hooks import OrderedResults
from tasks import prepare_pool,scheduled_groups
from rewards import audit_group


class ScheduleTests(unittest.TestCase):
    def test_same_order_for_all_arms_and_resume(self):
        pool=prepare_pool()
        from itertools import islice
        short=list(scheduled_groups(pool,1,10))
        long=list(islice(scheduled_groups(pool,1,30),10))
        self.assertEqual(short,long)
        def keys(step):
            return [(r["id"],r.get("constraint_type"),r.get("attachment")) for r in step]
        self.assertNotEqual(keys(short[0]),keys(next(scheduled_groups(pool,2,1))))
        for step,groups in enumerate(short):
            q=Queue()
            for i in reversed(range(len(groups))):
                q.put(SimpleNamespace(index=step*32+i))
            ordered=OrderedResults(q,step*32,32)
            received=[ordered.get(1).index for _ in groups]
            self.assertEqual(received,list(range(step*32,(step+1)*32)))
            for idx in received:
                self.assertEqual(audit_group("A",1,step,idx%32),audit_group("FA",1,step,idx%32))
        print("PASS ordered prompt schedule, 320 occurrences; replay, extended-budget prefix, reverse completion order, A/FA audit equality")
