"""Observable response features. An incorrect final answer alone is not an arithmetic error."""
import ast
import math
import operator
import re
from fractions import Fraction

WORD = r'(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|half|quarter)'
VERBAL=re.compile(r'\b'+WORD+r'\b',re.I)
NUM=r'(?:\d[\d,]*(?:\.\d+)?|\.\d+)'
OPER=r'(?:[+*/×÷−-]|\bx\b|\\times|\\div|\\cdot)'
CALC=re.compile(NUM+r'\s*[%$€£)}\]]*\s*'+OPER+r'\s*[($€£{]*\s*[-+]?'+NUM,re.I)
ACTION=re.compile(r'\b(?:multipl(?:y|ies|ied|ication)|divid(?:e|es|ed|ing)|subtract(?:ed|ing|ion)?|add(?:ed|ing|ition)?|times|plus|minus|sum|difference|product|remainder|twice|double[ds]?|half of|percent of|per (?:hour|day|week)|remaining|therefore|initially|first|then)\b',re.I)
EQUAL=re.compile(r'(?<!\w)(?:[-+]?\d+(?:\.\d+)?\s*[+*/-]\s*)+[-+]?\d+(?:\.\d+)?\s*=\s*[-+]?\d+(?:\.\d+)?')
allowed={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.UAdd:operator.pos,ast.USub:operator.neg}
def arithmetic(expr):
    def visit(node):
        if isinstance(node,ast.Constant) and type(node.value) in (int,float):return Fraction(str(node.value))
        if isinstance(node,ast.UnaryOp):return allowed[type(node.op)](visit(node.operand))
        if isinstance(node,ast.BinOp):return allowed[type(node.op)](visit(node.left),visit(node.right))
        raise ValueError
    return visit(ast.parse(expr.strip(),mode='eval').body)
def features(t,correct,finish):
    # Restrict answer-form classification to a stated ending when one is available.
    tail=t.strip().splitlines()[-1] if t.strip() else ''
    endings=list(re.finditer(r'(?:<answer>|(?:final\s+)?answer\s*(?:is|:)|\\boxed\{)',t,re.I))
    if endings and t[endings[-1].end():].strip():
        tail=t[endings[-1].end():].strip().splitlines()[0]
    tail=re.sub(r'</?answer>|[{}*_$\\]','',tail,flags=re.I).strip()
    verbal=bool(VERBAL.search(tail) and not re.search(r'\d',tail))
    letter=bool(re.match(r'^\s*(?:option\s+|choice\s+)?[([]?[A-E][.)\]]?(?:[.!\s]*$|\s*[:.)-]\s+)',tail,re.I))
    vals=re.findall(NUM,t)
    narrated=len(vals)+len(VERBAL.findall(t))>=2 and bool(ACTION.search(t))
    worked=bool(CALC.search(t) or narrated or re.search(r'\\frac\s*\{\d+\}\s*\{\d+\}',t))
    normalized=re.sub(r'(?<=\d),(?=\d{3}\b)','',t).replace('×','*').replace('÷','/').replace('−','-')
    normalized=normalized.replace('\\times','*').replace('\\div','/').replace('\\cdot','*')
    normalized=re.sub(r'(?<=\d)\s*[xX]\s*(?=\d)','*',normalized)
    normalized=re.sub(r'[$€£]','',normalized)
    wrong=[]
    for m in EQUAL.finditer(normalized):
        # Parenthesized expressions, fractions on RHS and unfinished equality chains
        # are not evidence when the regex has only captured part of the operation.
        pre=normalized[:m.start()].rstrip();post=normalized[m.end():].lstrip()
        if (pre and pre[-1] in '.*/^+-') or (post and post[0] in '/*^+%'):continue
        a,b=m.group().split('=')
        try:
            exact=arithmetic(a); given=Fraction(b.strip())
            if abs(exact-given)>max(Fraction(1,1000),abs(exact)/1000):wrong.append(m.group())
        except (ArithmeticError,ValueError,SyntaxError,KeyError):pass
    worked=worked or bool(wrong)
    return dict(no_number=not vals and not bool(VERBAL.search(t)),spelled=verbal,option_letter=letter,
        no_work=not worked,wrong_arithmetic=bool(wrong),truncated=finish=='length',
        worked_wrong_outcome=worked and not correct,wrong_equations=wrong)
