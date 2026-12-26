#!/usr/bin/env python3
"""Writes the files that are derived from the key table in the .kmn source:

  source/marathi_remington2.kvks   on-screen keyboard
  source/welcome.htm               key chart shown by Keyman

Usage: python3 tools/generate.py          write the files
       python3 tools/generate.py --check  fail if they are out of date
"""
import html
import sys

from layout import LABELS, ROOT, ROWS, cap, load, show

KEYS, SPECIAL = load()

EXAMPLES = [
    ('कि', 'f d', 'ि first, then the letter'),
    ('स्थिती', 'f Shift+L Shift+F r h', 'ि before the whole conjunct'),
    ('धर्म', 'Shift+/ e Shift+Z', 'र् after the letter'),
    ('मार्ग', 'e k x Shift+Z', ''),
    ('शाळा', "' k Shift+G k", 'श is a full letter here'),
    ('को', 'd k s', 'ा then े'),
    ('आई', 'v k b Shift+Z', 'इ then र् gives ई'),
    ('शुद्ध', "' q n \\ Shift+/", 'Lk joins two letters'),
    ('तऱ्हा', 'r j Shift+\\ g k', 'र then Hf gives ऱ्'),
    ('निश्चय', 'f u Shift+J \\ p ;', 'श्र then Lk gives श्'),
    ('सत्ता', 'l \\ \\ p k', 'Lk twice, then P gives त्त'),
    ('ऊन', '\\ \\ i u', 'Lk twice, then I gives ऊ'),
    ('व्यवस्था', 'Shift+O ; o Shift+L Shift+F k', ''),
    ('ऑफिस', 'v k Shift+W f Shift+Q l', ''),
    ('काँग्रेस', 'd k Shift+W a x z s l', 'ॅ then ं gives ँ'),
    ('महाराष्ट्र', "e g k j k Shift+' \\ Shift+V z", ''),
    ('दुःख', 'n q Shift+3 [', 'the colon key gives ः after a letter'),
]

STYLE = """body{font:15px/1.5 -apple-system,"Segoe UI",sans-serif;margin:24px;color:#222;background:#fff;max-width:860px}h1{font-size:22px}h2{font-size:17px;margin-top:28px}
.row{display:flex;gap:4px;margin-bottom:4px}.key{width:52px;height:58px;border:1px solid #bbb;border-radius:5px;position:relative;text-align:center;font-family:"Kohinoor Devanagari","Nirmala UI","Noto Sans Devanagari",sans-serif}
.key i{position:absolute;left:4px;top:1px;font:11px sans-serif;color:#666}.key b{display:block;font-weight:400;color:#a11d1d;font-size:16px;line-height:26px;padding-left:10px}.key span{font-size:18px;line-height:26px;color:#0b4a8f}
table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:4px 10px;text-align:left}"""


def label(name):
    if name in LABELS:
        return LABELS[name]
    return show(KEYS[name]) if name in KEYS else ""


def on_screen_keyboard():
    out = """<?xml version="1.0" encoding="utf-8"?>
<visualkeyboard>
  <header>
    <version>10.0</version>
    <kbdname>marathi_remington2</kbdname>
    <flags>
      <usealtgr/>
    </flags>
  </header>
  <encoding name="unicode" fontname="Kohinoor Devanagari" fontsize="12">
"""
    for shift, prefix in (("", ""), ("S", "SHIFT "), ("RA", "RALT "), ("SRA", "SHIFT RALT ")):
        out += '    <layer shift="%s">\n' % shift
        for row in ROWS:
            for key in row:
                if label(prefix + key):
                    out += '      <key vkey="%s">%s</key>\n' % (key, html.escape(label(prefix + key)))
        out += "    </layer>\n"
    return out + "  </encoding>\n</visualkeyboard>\n"


def chart(alone, shifted):
    out = ""
    for row, indent in zip(ROWS, (0, 28, 40, 62)):
        out += '<div class="row" style="margin-left:%dpx">' % indent
        for key in row:
            texts = [html.escape(t) if t else "&nbsp;" for t in (cap(key), label(shifted + key), label(alone + key))]
            out += '<div class="key"><i>%s</i><b>%s</b><span>%s</span></div>' % tuple(texts)
        out += "</div>\n"
    return out


def table(headings, rows):
    out = "<table><tr>" + "".join("<th>%s</th>" % h for h in headings) + "</tr>\n"
    for row in rows:
        out += "<tr>" + "".join("<td>%s</td>" % html.escape(c, quote=False) for c in row) + "</tr>\n"
    return out + "</table>\n"


def welcome():
    special = [(("Shift + " if "SHIFT" in k else "") + cap(k.split()[-1]), show(t)) for k, t in SPECIAL]
    return (
        '<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>Marathi Remington 2</title><style>\n'
        + STYLE
        + "</style></head><body>\n<h1>Marathi Remington 2 keyboard</h1>\n"
        "<p>Types Unicode Marathi in typewriter order. Blue is the key alone, red is with Shift.</p>\n"
        + chart("", "SHIFT ")
        + "<h2>Third layer</h2>\n<p>Press the Lk key (backslash) twice, then the key. Holding right Option (AltGr on Windows) "
        "with the key also works. Red needs right Option + Shift. The nukta key, 1, 3, R, the punctuation keys and "
        "everything in red need right Option and are not in Shree-Lipi.</p>\n"
        + chart("RALT ", "SHIFT RALT ")
        + "<h2>Special keys</h2>\n<p>Press the Lk key (backslash) three times, then the key. Ctrl+Shift+1, or right Option + "
        "backslash (marked Sp above), also works as the prefix.</p>\n"
        + table(("Key", "Gives"), special)
        + "<h2>Examples</h2>\n"
        + table(("Word", "Keys", "Rule"), EXAMPLES)
        + "</body></html>\n"
    )


def main():
    stale = []
    for name, text in (("marathi_remington2.kvks", on_screen_keyboard()), ("welcome.htm", welcome())):
        path = ROOT / "source" / name
        if "--check" not in sys.argv:
            path.write_text(text, encoding="utf-8", newline="\n")
        elif not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(name)
    if stale:
        sys.exit("Out of date: %s. Run: python3 tools/generate.py" % ", ".join(stale))


if __name__ == "__main__":
    main()
