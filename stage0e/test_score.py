from score import scratch_parts
from archived import native_value
def test_scratch():
    for raw, expected, recovered in [
        ('<scratch>2+2=4</scratch>4',True,'4'),
        ('<scratch>2+2=4</scratch>',False,None),
        ('<scratch>42',False,None),
        ('answer 3',False,'3'),
        ('<scratch></scratch>5',False,'5'),
        ('<SCRATCH>42</SCRATCH>7',False,'7'),
        ('11</scratch>9',False,'9'),
        ('<scratch>4<scratch>5</scratch>6</scratch>7',False,'7'),
        ('<scratch>42</scratch><scratch>99</scratch>',False,None),
        ('<scratch>2</scratch>4<scratch>88',False,'4'),
    ]:
        _,answer,valid,_=scratch_parts(raw)
        assert valid==expected and native_value(answer)==recovered,(raw,answer)
if __name__=='__main__':
    test_scratch()
    print('Passed all 10 scratch extraction and answer-leakage checks')
