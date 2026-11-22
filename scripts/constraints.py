"""Predeclared old-verifier constraints, instructions, and constructive witnesses.

Witnesses use the same final-answer marker as generated QA and GSM+C. Putting
the closing answer tag last makes them reachable with the published stop string.
"""
import json
import random
from pathlib import Path

# (published function, parameters, instruction, witness prefix)
CASES = [
 ("verify_keywords", {"keyword_list":["result"]}, "Include the word result.", "result "),
 ("verify_keyword_frequency", {"word":"result","N":1}, "Use the word result exactly once.", "result "),
 ("validate_forbidden_words", {"forbidden_words":["then","because"]}, "Avoid the words then and because.", ""),
 ("verify_letter_frequency", {"letter":"z","N":1}, "Use the lowercase letter z exactly once.", "zero "),
 ("verify_paragraph_count", {"N":1}, "Write exactly one paragraph. Use * * * to separate paragraphs.", ""),
 ("validate_word_constraint", {"N":8,"quantifier":"at most"}, "Use at most eight words.", ""),
 ("verify_sentence_constraint", {"N":1,"quantifier":"at most"}, "Use at most one sentence.", ""),
 ("validate_paragraphs", {"N":1,"first_word":"Result","i":1}, "Use one paragraph starting with Result.", "Result "),
 ("verify_postscript", {"postscript_marker":"P.S."}, "Put your final answer in a postscript starting with P.S.", "P.S. "),
 ("validate_placeholders", {"N":1}, "Include at least one bracketed placeholder such as [value].", "[value] "),
 ("verify_bullet_points", {"N":1}, "Use exactly one Markdown bullet point.", "* "),
 ("validate_title", {}, "Include a title between double angle brackets.", "<<Result>>\n"),
 ("validate_highlighted_sections", {"N":1}, "Highlight at least one phrase between asterisks.", "*result* "),
 ("validate_sections", {"N":2,"section_splitter":"Section"}, "Write two sections beginning with Section I and Section II.", "Section I\nWork\nSection II\n"),
 ("validate_two_responses", {}, "Give two different responses separated by six asterisks.", "My result follows.******"),
 ("validate_uppercase", {}, "Use uppercase letters throughout your answer. Keep the answer tags as specified.", "RESULT "),
 ("validate_lowercase", {}, "Use lowercase letters throughout your answer. A lowercase option letter is accepted.", "result "),
 ("validate_frequency_capital_words", {"N":1,"quantifier":"at most"}, "Use at most one all-capital word.", ""),
 ("validate_no_commas", {}, "Use no commas.", ""),
]
TENSION = {"validate_word_constraint","verify_sentence_constraint","validate_paragraphs","validate_forbidden_words"}
PARTITION_SEED = 2201
def partition():
    rng=random.Random(PARTITION_SEED)
    tense=sorted(TENSION)
    rest=sorted(set(x[0] for x in CASES)-TENSION)
    held=set(rng.sample(tense,2)+rng.sample(rest,round(len(CASES)/3)-2))
    return {k:sorted(group) for k,group in [("TRAIN_C",set(tense+rest)-held),("HELDOUT_C",held)]}

def construct(key):
    name,kwargs,wording,_=next(x for x in CASES if x[0]==key)
    return wording, json.dumps(dict(func_name=name,**kwargs))

if __name__=="__main__":
    Path("evidence/constraint-split.json").write_text(json.dumps(partition(),indent=2)+"\n")
