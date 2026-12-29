"""CSV column count: one field count per input line.

Quoted sections (with doubled quotes as escapes, or an unterminated
quote running to end of line) are stripped first, so commas inside
quotes never count; the field count is then commas + 1, which also
gives an empty line its single empty field.
"""

import os
import re

QUOTED = re.compile(rb'"(?:[^"]|"")*"|"[^"]*$')


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if lines[-1] == b"":
        lines.pop()
    out = []
    append = out.append
    sub = QUOTED.sub
    for line in lines:
        if b'"' in line:
            line = sub(b"", line)
        append(str(line.count(b",") + 1).encode())
    return b"\n".join(out) + b"\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(solve(data))
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
