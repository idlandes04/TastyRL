import unittest
import numpy as np
import torch
from transformers import AutoTokenizer
from open_instruct.rl_utils import pack_sequences
from open_instruct.grpo_fast import estimate_kl,masked_mean
from spans import apply_packed

class SpanGradientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.tok=AutoTokenizer.from_pretrained('models/DPO',local_files_only=True)
    def loss(self,task,fc):
        queries=[[7,8],[9,10]]; responses=[self.tok.encode(s,add_special_tokens=False) for s in ('Forecast: 15\n<answer>2</answer>', 'Forecast: 90\n<answer>4</answer>')]
        masks=[[1]*len(x) for x in responses];lp=[[0.]*len(x) for x in responses]
        result=pack_sequences(queries,responses,masks,80,self.tok.pad_token_id,lp,mask_tool_use=True)
        original=[m.clone() for m in result.response_masks]
        apply_packed(result,dict(taste_task=task,taste_forecast=fc,taste_header=[True,True]),self.tok,2)
        inspected=[]
        for ix, (m,ad) in enumerate(zip(result.response_masks,result.advantages)):
            logp=torch.full(m.shape,.04,requires_grad=True);ratio=logp.exp()
            pg=torch.maximum(-ad*ratio,-ad*ratio.clamp(.8,1.2))
            kl=estimate_kl(logp-.2,ratio)[3]
            loss=masked_mean(pg+.01*kl,m.bool(),None,int(m.bool().sum()))
            loss.backward()
            for j in range(2):
                selected=original[ix]==j+1
                if not selected.any():continue
                decoded=[self.tok.decode([x]) for x in responses[j]]
                cut=next(i+1 for i,x in enumerate(decoded) if '\n' in x)
                inspected.append((j,cut,ad[selected],logp.grad[selected]))
        self.assertEqual(len(inspected),2)
        return inspected
    def test_constant_forecast_zero_gradient(self):
        for _,c,_,g in self.loss([0.,10.],[3.,3.]):
            self.assertEqual(float(g[:c].abs().max()),0.); self.assertGreater(float(g[c:].abs().max()),0.)
    def test_constant_task_zero_gradient(self):
        for _,c,_,g in self.loss([10.,10.],[1.,3.]):
            self.assertEqual(float(g[c:].abs().max()),0.); self.assertGreater(float(g[:c].abs().max()),0.)
    def test_control_matches_pinned_task(self):
        s=np.array([0.,10.]).reshape(1,-1);baseline=((s-s.mean(-1,keepdims=True))/(s.std(-1,keepdims=True)+1e-8)).ravel()
        for j,c,adv,_ in self.loss(s[0],[3.,3.]):
            np.testing.assert_allclose(adv[c:].numpy(),baseline[j],atol=1e-6,rtol=0)
if __name__=='__main__':unittest.main(verbosity=2)
