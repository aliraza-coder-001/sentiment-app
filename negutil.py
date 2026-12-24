import re

def mark_neg(t):
    t = str(t).lower()
    t = re.sub(r"\b(not|no|never|isnt|wasnt|dont|doesnt|cant|wont)\s+(\w+)", r"\1 not_\2", t)
    t = re.sub(r"\b(\w+n't)\s+(\w+)", r"\1 not_\2", t)
    t = re.sub(r"\b(\w+)\s+(nahi|nahin|nhi)\b", r"\1 \2 not_\1", t)
    return t
