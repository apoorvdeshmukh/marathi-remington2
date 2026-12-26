# Design notes

Why the keyboard works the way it does. Rule names refer to `source/marathi_remington2.kmn`.

## Where the layout comes from

The keys follow the "Remington 2" (RAMING2) layout in Shree-Lipi, checked against its on-screen keyboard and its help file. Differences from the original:

| Difference | Reason |
|---|---|
| `\` twice and three times as prefixes | Shree-Lipi uses Ctrl+Space and Ctrl+Shift+1. macOS usually takes Ctrl+Space for itself |
| ि is not shown until its letter is typed | Microsoft Word on a Mac, below |
| `Shift+3` twice gives a colon | Shree-Lipi uses one key for ः and `:`. Unicode needs two different characters |
| Digits are always Devanagari | This matches its on-screen keyboard. The help file prints 0-9 |
| Right Option extras: `!`, `;`, “ ”, 0-9 and others | Unicode text needs them and the layout has no place for them |

## Visual order in, stored order out

Typists press keys in the order they see the letters. Unicode stores them in the order they are spoken.

| Typed | Stored | How |
|---|---|---|
| ि then क | क ि | Deadkey `dk(i)` waits for the consonant. Half letters pass through it, so ि स् थ gives स्थि |
| म then र् | र् म | The reph rules move र् in front of the whole cluster, up to three joined consonants plus vowel sign and anusvara |
| ा then े | ो | Two keys combine into one vowel sign |
| ॅ then ं | ँ | |
| half letter then ा | full letter | An old typewriter habit, kept because it does no harm |

## ऱ्या needs its own rule

र + `\` + य gives र्य, where र sits on top. Marathi also needs the "eyelash" form, as in दुसऱ्या. र + `Shift+\` (Hf) types U+0931 U+094D (ऱ्), the form that Unicode recommends for Marathi.

## `J \ p` gives श्च

In Shree-Lipi the श्र key also stands for the joined shape of श. So श्र followed by Lk drops its र.

## Lk as a prefix

`\` joins letters, so pressing it twice in a row had no meaning. That made it free to use as a prefix that works on every keyboard and in every app. `dk(k)` marks a halant typed with Lk, so a half letter from the Shift layer followed by one `\` is left alone.

## macOS lessons

**The waiting ि must stay invisible.** Up to version 1.4 it was shown, then deleted when the consonant came. In Word, one backspace on a loose ि also removes the ं or space before it, so किंचित became किचित. Typing nothing until the consonant arrives means there is nothing to delete.

**Keyman needs Input Monitoring.** In Word, Keyman deletes text by sending backspaces and waits to see them before it inserts the new text. Without Input Monitoring it never sees them, so letters vanish. It also cannot tell the left Option key from the right one. Keyman must be restarted after the permission is granted.

**No left Option rules.** Keyman for Mac lets both Option keys act as right Alt only if the keyboard has no left Alt rules. Version 1.2 added one and broke this.

**Very fast typing in Word can swap letters**, because of the same delete-then-insert steps. This cannot be fixed in the keyboard. Rules that delete less are safer there.

## What the tests cover

`tests/run.py` uses Keyman's own engine, so it checks the compiled keyboard, not a copy of its logic. It runs each case with and without the app's text being readable. It does not imitate how a particular app deletes text, so the Word problem above passed the tests and was found only by typing in Word.

Tried by hand on macOS in TextEdit and Microsoft Word with Keyman 18.0.255. Not yet tried on Windows or Linux desktops.
