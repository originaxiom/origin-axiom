"""Is a run made again the run that is kept? Word for word, but for what a machine is free to print otherwise: a rounding error, and the last digits of a
decimal number. Two numbers written with a point or an exponent are the same here if both are smaller than `tiny`, or if they agree to `rel` of their size;
integers, words and the number of lines have to be the same. (2026-12-26, main's M179: six locks compared a printed 4.12e-41 with a kept 3.11e-41, and were red
on every machine but the one where the run was kept.)

    from same_run import differences;  assert differences(out, kept) == []
"""
import re

NUMBER = re.compile(r"(?<![\w.])[-+]?(?:\d+\.\d*(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?|\d+[eE][-+]?\d+)(?![\w.])")


def _same_number(a, b, tiny, rel):
    x, y = float(a), float(b)
    return (abs(x) < tiny and abs(y) < tiny) or abs(x - y) <= rel * max(abs(x), abs(y))


def differences(out, kept, tiny=1e-9, rel=1e-9):
    """[(line number, the line made again, the line kept)] where the two runs differ by more than a machine may; [] if they are the same run"""
    a, b, bad = out.splitlines(), kept.splitlines(), []
    for i in range(max(len(a), len(b))):
        s, t = (a[i] if i < len(a) else None), (b[i] if i < len(b) else None)
        if s == t:
            continue
        if s is None or t is None or NUMBER.sub("#", s) != NUMBER.sub("#", t) or not all(
                _same_number(p, q, tiny, rel) for p, q in zip(NUMBER.findall(s), NUMBER.findall(t))):
            bad.append((i + 1, s, t))
    return bad
