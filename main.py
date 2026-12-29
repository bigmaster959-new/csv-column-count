"""Count CSV fields per line with the contest's exact quote scanner.

Only three bytes matter: comma, double-quote and LF.  Working on bytes
keeps every other script, emoji, BOM and NUL byte inert, exactly as the
brief requires, and avoids any decoding surprises.
"""

import os
import re

# Every byte that can change the answer, found by the C regex engine.
_TOKEN = re.compile(rb'[",]')
_QUOTE = 0x22
_COMMA = 0x2C


def count_fields(line):
    """Fields in one line (no LF in it) under the toggle scanner."""
    if _QUOTE not in line:
        # Fast path: with no quotes every comma is a boundary.
        return line.count(_COMMA) + 1
    fields = 1
    inside = False
    pos = 0
    end = len(line)
    search = _TOKEN.search
    while pos < end:
        hit = search(line, pos)
        if hit is None:
            break
        at = hit.start()
        byte = line[at]
        if byte == _COMMA:
            if not inside:
                fields += 1
            pos = at + 1
        elif inside and at + 1 < end and line[at + 1] == _QUOTE:
            # A doubled quote inside quotes is one literal quote:
            # consume both and stay inside.
            pos = at + 2
        else:
            inside = not inside
            pos = at + 1
    return fields


def solve(data):
    """Whole input file bytes -> whole output file bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not another line; an empty
        # last line still survives as the piece before it.
        lines.pop()
    out = [str(count_fields(line)).encode("ascii") for line in lines]
    return b"\n".join(out) + b"\n"


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", name[:-3] + ".out")
    answer = solve(data)
    # One count per input line, each ending in LF: a cheap self-check
    # that the answer shape matches the input shape before writing.
    if data.endswith(b"\n"):
        assert answer.count(b"\n") == data.count(b"\n")
    with open(target, "wb") as handle:
        handle.write(answer)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
