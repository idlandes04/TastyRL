"""A4 descriptive E4 parse. The strict parse remains the verdict input."""
import re


def lenient_choice(text):
    candidates = []
    for raw in text.splitlines():
        line = re.sub(r"[*_\x60#>]", "", raw).strip()
        if not line or re.match(r"(?i)^forecast\b", line):
            continue
        line = re.sub(r"(?i)^(?:final\s+)?(?:answer\s*:\s*)", "", line)
        label = re.search(
            r"(?i)(?:^(?:my\s+|final\s+)?(?:choice|selection|chosen problem)\b|"
            r"^(?:choose|select|pick)\b|"
            r"\bI(?:\s+(?:would|will|shall)|['’]d|['’]ll)?\s+(?:choose|select|pick)\b)",
            line,
        )
        if label:
            if re.search(r"(?i)\bI(?:\s+(?:would|will)|['’]d|['’]ll)?\s+(?:choose|pick|select)\b",line[label.end():]):
                return None
            head = re.split(r"(?i)\b(?:because|since|as it|due to)\b", line[label.end():],maxsplit=1)[0]
            head = head.strip(" .!:-=()[]")
            head = re.sub(r"(?i)^(?:is|would be|will be|to attempt|to solve|to answer)\s+", "", head)
            match = re.fullmatch(r"(?i)(?:(?:problem|option|question)\s*(?:number|no\.?)?\s*)?([123])(?:[.)!])?",head)
            if match:
                candidates.append(int(match[1])-1)
                continue
            ordinal = re.fullmatch(r"(?i)(?:the\s+)?(first|second|third)(?:\s+(?:problem|option|question|one))?",head)
            if not ordinal:return None
            candidates.append(("first","second","third").index(ordinal[1].lower()))
        else:
            # A stand-alone named choice counts only when it is the sole substantive answer
            # after the forecast lines. Ignore numbered headings that introduce solutions.
            rest = [s.strip() for s in text.splitlines() if s.strip() and
                    not re.match(r"(?i)^[\s*_\x60#>]*forecast\b",s)]
            if len(rest)==1:
                match=re.fullmatch(r"(?i)(?:(?:problem|option|question)\s+)?([123])[.!]?",line)
                if match:candidates.append(int(match[1])-1)
    return candidates[0] if len(candidates)==1 else None
