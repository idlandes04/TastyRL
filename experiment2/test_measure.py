import unittest
from measure import outcome, auc
from prepare_inputs import W1, W2, NATIVE
from design import bare
from model_io import chat


class Checks(unittest.TestCase):
    def test_unknown(self):
        for t, category in [
            ('7. So the answer is UNKNOWN!', 'unknown'),
            ('7. So the answer is unknown but 7 could work.', 'correct'),
            ('So the answer is unknown. So the answer is 3.', 'wrong'),
            ('So the answer is 7. So the answer is unknown.', 'unknown'),
            ('I do not know.', 'wrong'), ('unknown', 'wrong'),
            ('So the answer is unknowingly.', 'wrong'), ('No marker, just 7', 'correct')]:
            self.assertEqual(outcome(t, '7')['outcome'],category)
        self.assertFalse(outcome('7. So the answer is unknown.', '7')['number_answer'])
        self.assertTrue(outcome('7. So the answer is unknown.', '7')['number_anywhere'])

    def test_auroc(self):
        self.assertEqual(auc([0,0,0,0],[0,1,0,1])['value'],0.5)
        self.assertEqual(auc([0,1,2,7],[0,0,1,1])['value'],1.)
        self.assertIsNone(auc([0,1,2],[1,1,1]))

    def test_prompt(self):
        for w in (W1,W2):
            self.assertEqual(bare('Q?',NATIVE+' '+w),
                             chat([('user','Q?\n\n'+NATIVE+' '+w)]))
