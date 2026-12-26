#!/usr/bin/env python3
"""Types every sequence in tests/cases.tsv through Keyman's own engine.

Needs Linux with libkeymancore 17 or later (Ubuntu 24.04: sudo apt install libkeymancore1)
and a built keyboard in build/ (npx -p @keymanapp/kmc@18.0.255 kmc build .).

Usage: python3 tests/run.py               run all cases
       python3 tests/run.py "f d a"       show what a key sequence types

Every case runs twice: once as an app that hides its text from Keyman (Word),
and once as an app that Keyman can read (TextEdit, Notes).
"""
import ctypes as C
import ctypes.util
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KMX = ROOT / "build" / "marathi_remington2.kmx"
CASES = ROOT / "tests" / "cases.tsv"

SYMBOLS = {"`": 192, "-": 189, "=": 187, "[": 219, "]": 221, "\\": 220, ";": 186, "'": 222, ",": 188, ".": 190, "/": 191}
NAMED = {"space": 32, "backspace": 8}
MODIFIERS = {"Ctrl": 1, "RAlt": 8, "Shift": 16}


class Actions(C.Structure):  # km_core_actions
    _fields_ = [
        ("delete", C.c_uint), ("output", C.POINTER(C.c_uint32)), ("options", C.c_void_p), ("alert", C.c_int),
        ("emit_keystroke", C.c_int), ("caps", C.c_int), ("deleted", C.POINTER(C.c_uint32)),
    ]


class Option(C.Structure):  # km_core_option_item
    _fields_ = [("key", C.c_void_p), ("value", C.c_void_p), ("scope", C.c_uint8)]


def load_engine():
    name = ctypes.util.find_library("keymancore")
    if not name:
        sys.exit("libkeymancore not found. On Ubuntu 24.04: sudo apt install libkeymancore1")
    if not KMX.exists():
        sys.exit("No build found. Run: npx -p @keymanapp/kmc@18.0.255 kmc build .")
    core = C.CDLL(name)
    core.km_core_state_get_actions.restype = C.POINTER(Actions)
    core.km_core_state_get_actions.argtypes = [C.c_void_p]
    core.km_core_process_event.argtypes = [C.c_void_p, C.c_uint16, C.c_uint16, C.c_uint8, C.c_uint16]
    core.km_core_state_context_set_if_needed.argtypes = [C.c_void_p, C.c_void_p]
    core.km_core_state_dispose.argtypes = [C.c_void_p]
    keyboard = C.c_void_p()
    if hasattr(core, "km_core_keyboard_load"):
        status = core.km_core_keyboard_load(str(KMX).encode(), C.byref(keyboard))
    else:
        data = KMX.read_bytes()
        status = core.km_core_keyboard_load_from_blob(
            KMX.name.encode(), data, C.c_size_t(len(data)), C.byref(keyboard))
    assert status == 0, "could not load the keyboard, status %d" % status
    return core, keyboard


def parse(token):
    *mods, key = token.split("+")
    code = NAMED.get(key.lower()) or SYMBOLS.get(key) or ord(key.upper())
    return code, sum(MODIFIERS[m] for m in mods)


def type_keys(core, keyboard, keys, readable):
    state = C.c_void_p()
    assert core.km_core_state_create(keyboard, C.byref(Option()), C.byref(state)) == 0
    text = []
    for token in keys.split():
        code, mods = parse(token)
        if readable:
            context = "".join(text)[-60:].encode("utf-16-le") + b"\0\0"
            core.km_core_state_context_set_if_needed(state, context)
        assert core.km_core_process_event(state, code, mods, 1, 0) == 0
        done = core.km_core_state_get_actions(state).contents
        if done.delete:
            del text[-done.delete:]
        i = 0
        while done.output[i]:
            text.append(chr(done.output[i]))
            i += 1
        if done.emit_keystroke:  # the keyboard has no rule, so the app handles the key
            if code == 8:
                del text[-1:]
            else:
                text.append(" " if code == 32 else "\ufffd")
        core.km_core_process_event(state, code, mods, 0, 0)
    core.km_core_state_dispose(state)
    return "".join(text)


def main():
    core, keyboard = load_engine()
    if len(sys.argv) > 1:
        text = type_keys(core, keyboard, sys.argv[1], False)
        print(text, " ".join("U+%04X" % ord(c) for c in text))
        return
    count = failed = 0
    for number, line in enumerate(CASES.read_text(encoding="utf-8").splitlines(), 1):
        if not line or line.startswith("# "):
            continue
        keys, expected = line.split("\t")
        expected = re.sub(r"\\u([0-9a-f]{4})", lambda m: chr(int(m[1], 16)), expected)
        for readable in (False, True):
            count += 1
            got = type_keys(core, keyboard, keys, readable)
            if unicodedata.normalize("NFC", got) != unicodedata.normalize("NFC", expected):
                failed += 1
                print("FAIL line %d: %s\n  expected %s\n  got      %s  %s" % (
                    number, keys, expected, got, " ".join("U+%04X" % ord(c) for c in got)))
    print("%d checks, %d failed" % (count, failed))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
