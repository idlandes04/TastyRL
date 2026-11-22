"""The resume guard must detect quantized-moment changes even if weights match."""
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import torch

from state_audit import fingerprint, verify

class StateAuditTest(unittest.TestCase):
    def test_master_and_optimizer_bytes(self):
        master=torch.nn.Parameter(torch.tensor([1.,2.],dtype=torch.bfloat16))
        optimizer=torch.optim.AdamW([master],lr=2e-6)
        scheduler=torch.optim.lr_scheduler.LambdaLR(optimizer,lambda step:1.0)
        optimizer.state[master].update(step=1,state1=torch.tensor([19,20],dtype=torch.uint8),
                                       absmax1=torch.tensor([.125],dtype=torch.float32))
        native=SimpleNamespace(single_partition_of_fp32_groups=[master],optimizer=optimizer)
        learner=SimpleNamespace(model=SimpleNamespace(optimizer=native),scheduler=scheduler)
        saved=fingerprint(learner)
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/"native-state"
            verify(learner,saved,folder,10)
            self.assertTrue((Path(tmp)/"resume-verified-10.json").is_file())
            optimizer.state[master]["state1"][0]+=1
            with self.assertRaisesRegex(RuntimeError,"Restored optimizer"):
                verify(learner,saved,folder,10)
