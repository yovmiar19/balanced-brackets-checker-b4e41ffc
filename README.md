# Balanced Brackets, Byte by Byte

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![make.fun rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/yovmiar19/balanced-brackets-checker-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![make.fun reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/yovmiar19/balanced-brackets-checker-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file and writes `/output/<id>.out`: one lowercase
`true` or `false` per input line, each followed by an LF.

How it works:

- The whole file is scanned as raw bytes. A `bytes.translate` filter
  keeps only LF and the six bracket bytes `( ) [ ] { }`, deleting
  everything else in C speed. UTF-8 multibyte sequences never contain
  ASCII bytes, so wide or look-alike brackets, a byte-order mark, NULs
  and Unicode separators can never be mistaken for brackets, and only
  an LF ends a line.
- A bytearray stack holds the open brackets of the current line
  (iterative, so 10,800-deep nests are fine). A closer must match the
  most recent opener; a mismatch or an unmatched closer fails the
  line, and the rest of that line is skipped until its LF.
- Empty lines, blank-only lines and a trailing empty line all count
  as lines and are balanced; nothing carries across lines.

Verified locally against all five public examples from the kit
(byte-for-byte), an exhaustive sweep of every bracket string up to
length 7 (plain and padded with junk), a 20,000-line Unicode fuzz
against an independent oracle, and a synthetic ~12 MB file with
1,000,000-byte lines, 10,800-deep nests and 40,000-bracket lines.
