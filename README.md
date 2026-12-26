# Marathi Remington 2 keyboard

Type Marathi in Unicode with the Remington 2 typewriter layout, on a Mac or any computer that runs [Keyman](https://keyman.com). If you learned to type in Shree-Lipi with Remington 2, your fingers already know this keyboard.

[**Download the keyboard**](https://github.com/apoorvdeshmukh/marathi-remington2/releases/latest) · [**Printable typing chart (PDF)**](docs/marathi_remington2_typing_chart.pdf)

![Keyboard layout, typing rules and vowels](docs/images/chart-page-1.png)

## Install on a Mac

1. Install [Keyman for Mac](https://keyman.com/mac/), or run `brew install --cask keyman`.
2. Download `marathi_remington2.kmp` from the [latest release](https://github.com/apoorvdeshmukh/marathi-remington2/releases/latest) and double-click it. Click **Install**.
3. Open **System Settings > Privacy & Security > Input Monitoring** and turn on **Keyman**. Without this, Microsoft Word loses letters and the Option key shortcuts do not work.
4. Also allow Keyman under **Accessibility**. On some macOS versions it is listed under **System & App Protection Override** instead.
5. Log out and back in, so Keyman starts with these permissions.
6. Choose **Keyman** from the input menu, then **Marathi Remington 2**.

Type `f` `d`. You should see **कि**.

## Install on Windows or Linux

Install [Keyman](https://keyman.com/downloads/), then open `marathi_remington2.kmp`. The keyboard is built for both, but so far it has only been tested on a Mac. Please [open an issue](https://github.com/apoorvdeshmukh/marathi-remington2/issues) if something does not work.

## How to type

| To type | Press | Rule |
|---|---|---|
| कि | `f` `d` | ि comes before its letter. Nothing shows until the letter is typed. |
| र्क | `d` `Shift+Z` | र् comes after the letter and its vowel sign. |
| क्र | `d` `z` | |
| क्त | `d` `\` `r` | `\` joins two letters. |
| **ऱ्या** | `j` `Shift+\` `;` `k` | Hold Shift. Plain `\` gives र्या instead. |
| को | `d` `k` `s` | ा then े |
| ऊ | `m` `q` | |
| दुःख | `n` `q` `Shift+3` `[` | The colon key gives ः after a letter. |
| : after a word | `Shift+3` twice | |
| . | `Shift+-` | |
| = | `Shift+4` | |

### Characters that are not on the main keys

Press `\` **twice**, then a key:

| Key | Gives | Key | Gives | Key | Gives |
|---|---|---|---|---|---|
| `a` | ङ | `g` | ञ | `p` | त्त |
| `v` | ( | `b` | ) | `m` | + |
| `7` | ÷ | `8` | × | `n` | * |
| `-` | – | `=` | — | `o` | ॐ |
| `s` | ऽ | `4` | ॠ | `i` | ऊ |

Press `\` **three times**, then a key: `Shift+4` gives ₹, `[` and `]` give square brackets, `Shift+W` gives ॰.

Holding the right Option key (AltGr on Windows) with a key from the first table works too. So do the Shree-Lipi prefixes `Ctrl+Space` and `Ctrl+Shift+1`, where the system does not use them for something else. macOS usually keeps `Ctrl+Space` for switching input sources.

The [typing chart](docs/marathi_remington2_typing_chart.pdf) lists every letter, about 110 joined letters and more than 100 words with their keys.

## Known limits

* **Very fast typing in Word on a Mac** can swap letters, because Keyman replaces text there in two steps. Normal typing speed is fine.
* **No phone or tablet version yet.** It would need a touch layout.

## Build it yourself

```sh
npx -p @keymanapp/kmc kmc build .
```

The package is written to `build/marathi_remington2.kmp`. You can also open `marathi_remington2.kpj` in [Keyman Developer](https://keyman.com/developer/).

To change a key, edit the key table in Section 1 of [`source/marathi_remington2.kmn`](source/marathi_remington2.kmn). The typing rules in Section 2 follow the table. Update `source/marathi_remington2.kvks` as well, so the on-screen keyboard matches.

[`docs/test-passage.md`](docs/test-passage.md) has a passage that uses the whole keyboard.

## Licence

[MIT](LICENSE.md) © 2026 Apoorv Deshmukh

The layout is compatible with the Remington 2 layout in Shree-Lipi. This project is independent and is not affiliated with or endorsed by Modular Infotech, the maker of Shree-Lipi.
