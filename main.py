#!/usr/bin/env python3
"""Balanced-brackets checker: one true/false verdict per input line.

Only the six ASCII bracket bytes count; every other character is ignored.
Working on raw bytes is exact here: in UTF-8 no byte of a multi-byte
character can equal an ASCII bracket byte, a byte-order mark or NUL is
just ignored bytes, and only LF (0x0A) ends a line -- so U+2028, U+0085,
vertical tabs and friends stay inside their line, as the brief requires.

Each line's bracket bytes are isolated with bytes.translate (C speed),
then checked with an explicit stack of expected closers, which handles
arbitrarily deep nesting without recursion.
"""

import os

# Delete every byte except ( ) [ ] { }.
_KEEP = bytes.maketrans(b"", b"")
_DELETE = bytes(b for b in range(256) if b not in b"()[]{}")
_EXPECTED = {40: 41, 91: 93, 123: 125}  # ( -> )   [ -> ]   { -> }


def balanced(line):
    brackets = line.translate(_KEEP, _DELETE)
    stack = []
    push = stack.append
    pop = stack.pop
    for byte in brackets:
        closer = _EXPECTED.get(byte)
        if closer is not None:
            push(closer)
        elif not stack or pop() != byte:
            return False
    return not stack


def main():
    names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()  # the LF ending the last line, not an extra empty line
    verdicts = [b"true" if balanced(line) else b"false" for line in lines]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "wb") as handle:
        if verdicts:
            handle.write(b"\n".join(verdicts) + b"\n")


if __name__ == "__main__":
    main()
