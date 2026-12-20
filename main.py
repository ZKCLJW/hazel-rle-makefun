import os
from itertools import groupby


def encode_grouped(data):
    parts = []
    append = parts.append
    for letter, group in groupby(data.decode()):
        append(letter)
        append(str(len(list(group))))
    return "".join(parts).encode()


def encode_sparse(data):
    import re

    spread = bytearray(2 * len(data))
    spread[0::2] = data
    spread[1::2] = b"1" * len(data)
    pieces = []
    cursor = 0
    for match in re.finditer(rb"(.)\1+", data):
        start, end = match.span()
        pieces.append(spread[cursor * 2:start * 2])
        pieces.append(match.group(1))
        pieces.append(str(end - start).encode())
        cursor = end
    pieces.append(spread[cursor * 2:])
    return b"".join(pieces)


def repeat_rate(data):
    size = len(data)
    if size <= 8192:
        sample = data
    else:
        middle = size // 2
        sample = data[:2048] + data[middle:middle + 2048] + data[-2048:]
    repeats = sum(a == b for a, b in zip(sample, sample[1:]))
    return repeats / max(1, len(sample) - 1)


name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as handle:
    line = handle.read().strip()

answer = encode_sparse(line) if line and repeat_rate(line) < 0.18 else encode_grouped(line)

os.makedirs("/output", exist_ok=True)
stem = name[:-3] if name.endswith(".in") else name
with open("/output/" + stem + ".out", "wb") as handle:
    handle.write(answer)
