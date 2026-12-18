"""Check finite examples for OEIS A060014. Python 3.9+, standard library only.
Run with python verify_period.py. These tests complement the proof in the note.
"""
from math import lcm, comb


def sums(limit, p=None):
    """Condition on the cycle containing 1. Exclude p-divisible lengths if p is set."""
    states = [{1: 1}]
    for n in range(1, limit + 1):
        counts = {}
        coeff = 1
        for k in range(1, n + 1):
            if p is None or k % p:
                for d, c in states[n - k].items():
                    order = lcm(k, d)
                    counts[order] = counts.get(order, 0) + coeff * c
            # Next length has (n-k) additional choices for the last point.
            coeff *= n - k
        states.append(counts)
    return [sum(d * c for d, c in state.items()) for state in states]


def factors(m):
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            e += 1
            m //= p
        if e:
            yield p, e
        p += 1
    if m > 1:
        yield m, 1


def start(p, e):
    return p * max(0, 2 * e - 3)


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    limit = 100
    a = sums(limit)
    assert a[:11] == [1, 1, 3, 13, 67, 471, 3271, 31333, 299223, 3291487, 39020911]
    for p in (2, 3, 5, 7):
        b = sums(limit, p)
        e = 1
        while p ** e <= limit:
            q = p ** e
            assert all((a[n] - (1 - p) * b[n]) % q == 0
                       for n in range(start(p, e), limit + 1))
            assert all((b[n] - b[n - q]) % q == 0 for n in range(q, limit + 1))
            if e > 1:
                h = q // p
                r = p if p > 2 else 1
                w = sum((-1) ** (r - i) * comb(r, i) * (b[h + i] - b[i])
                        for i in range(r + 1))
                assert w % h == 0 and w % q != 0
            e += 1
    print("modulus   start_bound   observed_period   first_residues_from_bound")
    for m in range(2, 48):
        n0 = max(start(p, e) for p, e in factors(m))
        target = m // 2 if m % 4 == 2 else m
        assert n0 + 2 * target <= limit + 1
        vals = [x % m for x in a[n0:]]
        least = next(t for t in range(1, len(vals) + 1) if vals[t:] == vals[:-t])
        assert least == target, (m, least, target)
        print(f"{m:7}   {n0:11}   {least:15}   {vals[:min(least, 10)]}")
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
