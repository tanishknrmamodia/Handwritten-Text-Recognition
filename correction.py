import re
from functools import lru_cache

@lru_cache(maxsize=1)
def dictionary():
    from spellchecker import SpellChecker
    return SpellChecker(language='en', distance=2)

def correct(text, protected=(), checker=None):
    """Preserve punctuation, whitespace, numbers and user-protected words."""
    checker = dictionary() if checker is None else checker
    protected = {w.lower() for w in protected}
    changes = []
    def replace(match):
        word = match.group()
        lower = word.lower()
        if lower in protected or word.isupper() or "'" in word or '’' in word or len(word)<3:
            return word
        if not checker.unknown([lower]): return word
        candidate = checker.correction(lower)
        if not candidate or candidate == lower: return word
        if word.istitle(): candidate = candidate.capitalize()
        elif not word.islower(): return word
        changes.append((word,candidate))
        return candidate
    return re.sub(r"(?<![\w])(?:[A-Za-z]+(?:['’][A-Za-z]+)*)(?![\w])",replace,text), changes
