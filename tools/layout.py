"""Reads the key table (Section 1) of the .kmn source. Shared by the other scripts."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KMN = ROOT / "source" / "marathi_remington2.kmn"
KMX = ROOT / "build" / "marathi_remington2.kmx"
HALANT = "\u094d"

ROWS = [
    ["K_BKQUOTE"] + ["K_%d" % n for n in (1, 2, 3, 4, 5, 6, 7, 8, 9, 0)] + ["K_HYPHEN", "K_EQUAL"],
    ["K_" + c for c in "QWERTYUIOP"] + ["K_LBRKT", "K_RBRKT", "K_BKSLASH"],
    ["K_" + c for c in "ASDFGHJKL"] + ["K_COLON", "K_QUOTE"],
    ["K_" + c for c in "ZXCVBNM"] + ["K_COMMA", "K_PERIOD", "K_SLASH"],
]
SYMBOLS = {
    "K_BKQUOTE": "`", "K_HYPHEN": "-", "K_EQUAL": "=", "K_LBRKT": "[", "K_RBRKT": "]", "K_BKSLASH": "\\",
    "K_COLON": ";", "K_QUOTE": "'", "K_COMMA": ",", "K_PERIOD": ".", "K_SLASH": "/",
}
# Keys that do something rather than type one character
LABELS = {"K_BKSLASH": "Lk", "SHIFT K_BKSLASH": "Hf", "RALT K_BKSLASH": "Sp"}


def cap(key):
    """K_COMMA -> ,   K_A -> A"""
    return SYMBOLS.get(key, key[2:])


def show(text):
    """Text for a key cap: combining marks sit on a dotted circle."""
    if text in ("\u200c", "\u200d"):
        return {"\u200c": "ZWNJ", "\u200d": "ZWJ"}[text]
    first = text[0]
    combining = "\u0900" <= first <= "\u0903" or ("\u093a" <= first <= "\u094d" and first != "\u093d")
    return "\u25cc" + text if combining else text


def _stores():
    source = KMN.read_text(encoding="utf-8-sig").replace("\\\n", " ")
    found = {}
    for name, body in re.findall(r"^store\((\w+)\)(.*)$", source, re.M):
        items = []
        for key, code, literal in re.findall(r'\[([^\]]+)\]|U\+([0-9A-F]{4})|"([^"]*)"', re.sub(r"\sc .*$", "", body)):
            if key:
                items.append(key)
            elif code:
                items.append(chr(int(code, 16)))
            else:
                items.extend(literal)
        found[name] = items
    return found


def load():
    """Returns ({key: text}, [(special key, text)])."""
    s = _stores()
    keys = {}

    def put(names, texts):
        assert len(names) == len(texts), "stores out of step: %s / %s" % (names, texts)
        for name, text in zip(names, texts):
            assert name not in keys, "key used twice: " + name
            keys[name] = text

    put(s["fullK"], s["fullU"])
    put(s["halfK"], [c + HALANT for c in s["halfU"]])
    put(s["conjK"], [a + HALANT + b for a, b in zip(s["conjU1"], s["conjU2"])])
    for name in ("matra", "vowel", "digit", "latin", "punct", "extra"):
        put(s[name + "K"], s[name + "U"])
    for store, text in {
        "ikarK": "\u093f", "kanaK": "\u093e", "rephK": "\u0930" + HALANT, "rakarK": HALANT + "\u0930",
        "halantK": HALANT, "linkK": HALANT, "hfK": HALANT + "\u200d", "candraK": "\u0945",
        "anusvaraK": "\u0902", "nuktaK": "\u093c",
    }.items():
        put(s[store], [text] * len(s[store]))
    put(s["l3fullR"], s["l3fullU"])
    put(s["l3nukR"], [c + "\u093c" for c in s["l3nukU"]])
    put(s["l3charR"], s["l3charU"])
    # These keys have their own rules in Section 2
    put(["SHIFT K_COLON", "RALT K_P", "RALT K_F"], ["रू", "त्त", HALANT + "य"])
    return keys, list(zip(s["spK"], s["spU"])) + [("K_W", "श्र")]
