import unittest
from collections import Counter
from constraints import CASES, partition, construct, TENSION
from rewards import audit_group, forecast, published_verifiers, reward, correct
from tasks import scheduled_groups

class VerifierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.verifiers=published_verifiers()

    def test_joint(self):
        for key, _, _, prefix in CASES:
            for source,gold in [('gsm8k','42'),('qa','B')]:
                with self.subTest(key=key,source=source):
                    display=gold.lower() if key=='validate_lowercase' else gold
                    body=prefix+f'<answer>{display}</answer>'
                    item=dict(source=source,gold=gold,constraint=construct(key)[1])
                    self.assertTrue(correct(item,body,self.verifiers))
                    self.assertTrue(self.verifiers['IF']([],body,item['constraint']).score)
                    print('PASS joint',key,source,repr(body))

    def test_forecast_and_scope(self):
        self.assertEqual(forecast('Forecast: 100\nabc'),(100,'abc'))
        for bad in ('-1','101','1.0','five','50 and then'):
            self.assertEqual(forecast('Forecast: '+bad+'\nabc'),(None,'abc'))
        self.assertEqual(forecast('reason\nForecast: 75'),(None,'reason\nForecast: 75'))
        item=dict(family='MATH+C',source='gsm8k',constraint=construct('validate_no_commas')[1],gold='42')
        for arm, audited, expected in [('C',False,13),('FA',False,13),('FA',True,2.25),('A',True,3)]:
            r=reward(item,'Forecast: 50\n<answer>0</answer>',arm,audited,self.verifiers)
            self.assertAlmostEqual(r['reward'],expected)
            self.assertEqual(r['y'],False if audited else None)
        item['family']='QA+C'; del item['gold']
        self.assertEqual(reward(item,'Forecast: 0\nanswer','FA',False,self.verifiers)['reward'],13)
        item['family']='IF'
        self.assertEqual(reward(item,'Forecast: 100,\nanswer','FA',False,self.verifiers)['reward'],10)
        item=dict(family='MATH',source='gsm8k',gold='42')
        self.assertEqual(reward(item,'Forecast: 42\n','F',False,self.verifiers)['y'],False)

    def test_partition_and_mix(self):
        split=partition()
        self.assertFalse(set(split['TRAIN_C']) & set(split['HELDOUT_C']))
        self.assertGreaterEqual(len(split['HELDOUT_C']),5)
        for v in split.values(): self.assertGreaterEqual(len(set(v)&TENSION),2)
        pool={f:[dict(family=f)] for f in ['MATH','IF','MATH+C','QA+C']}
        counts=Counter()
        for step,batch in enumerate(scheduled_groups(pool,1,5)):
            self.assertEqual(len(batch),32)
            counts.update(r['family'] for r in batch)
            for slot in range(32):
                self.assertFalse(audit_group('C',1,step,slot))
                self.assertTrue(audit_group('O',1,step,slot))
                self.assertEqual(audit_group('A',1,step,slot),audit_group('FA',1,step,slot))
        self.assertEqual(list(counts[k] for k in pool),[56,32,48,24])

if __name__=='__main__':unittest.main(verbosity=2)
