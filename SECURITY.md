# Security

## Reporting a problem

Please report security problems privately, through **Security > Report a vulnerability** on this repository. Do not open a public issue. Only the latest release is supported.

## What the keyboard can and cannot do

The keyboard is a table of rules that Keyman reads. It holds no program code, does not call outside libraries, does not use the network and does not store what you type. `tests/safety.py` checks this on every change.

Keyman itself is a separate program by SIL Global. Its Input Monitoring permission on a Mac lets **Keyman** see your keystrokes, which any keyboard program needs. Report problems in Keyman to the [Keyman project](https://github.com/keymanapp/keyman).

## Checking a download

Download only from this repository's [releases](https://github.com/apoorvdeshmukh/marathi-remington2/releases). A `.kmp` file is a zip archive, so you can open it and look inside. It should hold only `.kmx`, `.kvk`, `.htm`, `.md`, `.json` and `.inf` files.
