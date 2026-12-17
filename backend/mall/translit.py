"""Normalize text for search: Cyrillic -> Latin, lowercase, no punctuation.

"Адидас", "ADIDAS" and "adidas" all become "adidas"; "Ўзбекистон" and
"O'zbekiston" both become "ozbekiston". The same rules are implemented in
TypeScript for the website (Stage 2); both are tested against
shared/translit-cases.json so they never drift apart.

Rules (Uzbek Latin alphabet as the base):
- Uzbek Cyrillic ў, ғ, қ, ҳ -> o, g, q, h (the apostrophe in o'/g' is dropped,
  so both scripts give the same result).
- Russian-only letters: ц -> ts, щ -> sh, ы -> i, э -> e, ъ and ь are dropped.
- Accents are removed (é -> e); anything that is not a letter or digit
  becomes a space; repeated spaces collapse.
"""

import re
import unicodedata

CYRILLIC_TO_LATIN = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": "",
    "ы": "i", "ь": "", "э": "e", "ю": "yu", "я": "ya",
    # Uzbek Cyrillic
    "ў": "o", "ғ": "g", "қ": "q", "ҳ": "h",
}

# o' and g' are written with many different apostrophe characters.
APOSTROPHES = "'`‘’ʻʼ´"

_NOT_LETTER_OR_DIGIT = re.compile(r"[^a-z0-9]+")


def normalize(text: str) -> str:
    if not text:
        return ""
    text = text.lower()
    for mark in APOSTROPHES:
        text = text.replace(mark, "")
    text = "".join(CYRILLIC_TO_LATIN.get(ch, ch) for ch in text)
    # é -> e + accent mark; then drop the accent marks.
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return _NOT_LETTER_OR_DIGIT.sub(" ", text).strip()
