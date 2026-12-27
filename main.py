import os

# Only these six bytes count. Everything else in a line is ignored,
# wherever it stands: quotes, backslashes, angle brackets, look-alike
# Unicode brackets (their UTF-8 bytes never equal these ASCII bytes),
# control characters and separators included.
BRACKETS = b"()[]{}"
DELETE = bytes(b for b in range(256) if b not in BRACKETS)
EXPECTED = {40: 41, 91: 93, 123: 125}  # ( -> )   [ -> ]   { -> }


def verdict(line):
    stack = bytearray()
    for byte in line.translate(None, DELETE):
        closer = EXPECTED.get(byte)
        if closer is not None:
            stack.append(closer)
        elif stack and stack[-1] == byte:
            stack.pop()
        else:
            return b"false\n"
    return b"true\n" if not stack else b"false\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    # Lines end at LF and nowhere else. Every line ends with an LF,
    # the last one too, so the piece after the final LF is not a line.
    # Empty lines first, in the middle and last all survive the split.
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join("/output", stem + ".out"), "wb") as handle:
        handle.write(b"".join(verdict(line) for line in lines))


if __name__ == "__main__":
    main()
