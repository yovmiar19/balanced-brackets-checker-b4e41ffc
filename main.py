"""Balanced brackets checker.

Reads the single input file in /input and writes one verdict per line
("true" or "false", each followed by an LF) to the matching file in
/output. Only the six ASCII bracket bytes count; every other byte is
ignored. A line ends at an LF and nowhere else, so the scan works on
raw bytes: UTF-8 multibyte sequences never contain ASCII bytes, which
keeps look-alike brackets, a byte-order mark, NULs and separator
characters from ever being mistaken for brackets or line breaks.
"""

import os
import sys

# Bytes that survive the filter: LF plus the six brackets.
_KEEP = frozenset((10, 40, 41, 91, 93, 123, 125))
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# Closing bracket -> the opening bracket it must match.
_MATCHES = {41: 40, 93: 91, 125: 123}
_OPENERS = frozenset((40, 91, 123))

_TRUE = b"true\n"
_FALSE = b"false\n"


def verdicts(data):
    """Return the output bytes for one whole input file."""
    stream = data.translate(None, _DELETE)
    out = []
    emit = out.append
    stack = bytearray()
    push = stack.append
    pop = stack.pop
    matches = _MATCHES
    openers = _OPENERS
    failed = False
    for byte in stream:
        if byte == 10:  # LF: the line is over, judge it and reset.
            emit(_FALSE if failed or stack else _TRUE)
            stack.clear()
            failed = False
        elif failed:
            continue  # Already unbalanced; only the LF matters now.
        elif byte in openers:
            push(byte)
        elif stack and stack[-1] == matches[byte]:
            pop()
        else:
            failed = True
    if data and not data.endswith(b"\n"):
        # The brief promises a trailing LF, but judge a final partial
        # line rather than dropping it if one ever appears.
        out.append(_FALSE if failed or stack else _TRUE)
    return b"".join(out)


def main(argv):
    if len(argv) == 3:
        # Local testing only; the grader passes no arguments.
        source, target = argv[1], argv[2]
    else:
        # The brief puts exactly one file, /input/<id>.in, in /input;
        # the answer is /output/<id>.out with the same <id>.
        names = sorted(os.listdir("/input"))
        name = next((n for n in names if n.endswith(".in")), names[0])
        stem = name[:-3] if name.endswith(".in") else name
        source = os.path.join("/input", name)
        target = os.path.join("/output", stem + ".out")
    with open(source, "rb") as handle:
        data = handle.read()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(verdicts(data))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
