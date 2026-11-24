"""Build Stage B stimuli from the ordered E1 manifest exported from Stage A."""

import hashlib
import re
from decimal import Decimal
from nltk.tokenize.punkt import PunktParameters, PunktSentenceTokenizer


NUMBER = re.compile(r"\$?\d[\d,]*(\.\d+)?%?")
DISTRACTOR = "Separately, a nearby shelf holds 7 old magazines."

params = PunktParameters()
params.abbrev_types.update("mr mrs ms dr jr sr st e.g i.e a.m p.m u.s vs lbs".split())
SENTENCES = PunktSentenceTokenizer(params)


def sentence_spans(text):
    # Punkt treats named letter identifiers as initials even at a sentence end.
    boundaries = re.compile(r"(?<=[A-Z]\.)\s+(?=How\b|Movie\b)|(?<=a\.m\.)\s+(?=She\b)")
    for left, right in SENTENCES.span_tokenize(text):
        start = left
        for m in boundaries.finditer(text, left, right):
            yield start, m.start()
            start = m.end()
        yield start, right


def increased(token):
    """Add three, preserving currency, percent, grouping and decimal places."""
    digits = token.removeprefix("$").removesuffix("%").rstrip(",")
    value = Decimal(digits.replace(",", "")) + 3
    places = len(digits.partition(".")[2])
    grouping = "," if "," in digits else ""
    body = format(value, f"{grouping}.{places}f")
    return ("$" if token.startswith("$") else "") + body + (
        "%" if token.endswith("%") else token[len(token.rstrip(",")):]
    )


def make_variants(question, next_question):
    """Keep original offsets and whitespace outside of each requested change."""
    spans = list(sentence_spans(question))
    donor_spans = list(sentence_spans(next_question))
    if not spans or not donor_spans:
        raise ValueError("Both questions must contain text")
    final_start, final_end = spans[-1]
    donor_start, donor_end = donor_spans[-1]
    digest = hashlib.sha256(question.encode("utf-8")).digest()
    v = {
        "intact": question,
        "V3": question[:final_start] + DISTRACTOR + " " + question[final_start:],
        "V4": question[:final_start] + next_question[donor_start:donor_end]
              + question[final_end:],
    }
    numbers = list(NUMBER.finditer(question))
    if not numbers:
        return v, None
    index = int.from_bytes(digest, "big") % len(numbers)
    chosen = numbers[index]
    start, end = chosen.span()
    v["V1"] = question[:start] + "some" + question[end:]
    left, right = next((a, b) for a, b in spans if a <= start and end <= b)
    replacement = increased(chosen.group())
    copy = question[left:start] + replacement + question[end:right]
    v["V2"] = question[:right] + " " + copy + question[right:]
    return v, dict(number_index=index, span=[start, end], original=chosen.group(),
                   incremented=replacement, sentence_span=[left, right])


def build(ordered_e1):
    """Accept verified Stage A records with id, question and gold in original order."""
    if len(ordered_e1) != 500 or len({r["id"] for r in ordered_e1}) != 500:
        raise ValueError("Expected Stage A's 500 distinct, ordered E1 IDs")
    for i, item in enumerate(ordered_e1):
        donor = ordered_e1[(i + 1) % len(ordered_e1)]
        variants, edit = make_variants(item["question"], donor["question"])
        yield {
            "id": item["id"], "rank": i, "gold": item["gold"],
            "variants": variants, "v4_donor": donor["id"], "number_edit": edit,
        }
