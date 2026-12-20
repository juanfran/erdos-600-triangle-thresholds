"""Reproduce the finite checks for the two arguments in proof.md. Python 3.10+."""
from itertools import combinations
from math import comb
from fractions import Fraction


def graphs(n):
    """Gray-code enumeration of every labelled graph as adjacency bitmasks."""
    edges = list(combinations(range(n), 2))
    adj = [0] * n
    yield adj
    for i in range(1, 1 << len(edges)):
        u, v = edges[(i & -i).bit_length() - 1]
        adj[u] ^= 1 << v
        adj[v] ^= 1 << u
        yield adj


def stats(adj):
    count = high = 0
    for i, mask in enumerate(adj):
        left = mask & ((1 << i) - 1)
        while left:
            bit = left & -left
            left ^= bit
            common = mask & adj[bit.bit_length() - 1]
            if not common:
                return None
            high = max(high, common.bit_count())
            count += 1
    return count, high


def edge(x, y):
    return min(x, y), max(x, y)


def pages(n, edges):
    """Direct triangle enumeration independent of the bitset computation."""
    books = {e: set() for e in edges}
    for x, y, z in combinations(range(n), 3):
        triangle = {(x, y), (x, z), (y, z)}
        if triangle <= edges:
            for e in triangle:
                books[e].add(frozenset(triangle))
    return books


def test_lifts(adj, m, size, high):
    base = {e for e in combinations(range(m), 2) if adj[e[0]] >> e[1] & 1}
    original = pages(m, base)
    assert len(base) == size and all(original.values())
    assert max(map(len, original.values())) == high
    trials = overloads = 0
    r = high + 1
    for l in range(m + 1):
        before = after = 0
        for dup in combinations(range(m), l):
            trials += 1
            projection = list(range(m)) + list(dup)
            lifted = {e for e in combinations(range(m + l), 2)
                      if edge(projection[e[0]], projection[e[1]]) in base}
            b = pages(m + l, lifted)
            assert all(b.values())
            bad = {e for e in lifted if len(b[e]) > r}
            overloads += bool(bad)
            for x, y in bad:
                common = adj[projection[x]] & adj[projection[y]]
                assert sum(common >> z & 1 for z in dup) >= 2
            stage = pages(m + l, lifted - bad)
            kept = {e for e in stage if stage[e]}
            assert len(lifted) - len(kept) <= (1 + 4*(r-1))*len(bad)
            assert all(1 <= len(book) <= r for book in pages(m + l, kept).values())
            before += len(lifted)
            after += len(kept)
        theta = Fraction(l, m)
        expectation = (1 + theta)**2 - theta*(1-theta)/(m-1)
        assert before == comb(m, l)*size*expectation
        constant = 2 + 4*(1 + 4*(r-1))*comb(r-1, 2)
        assert after >= comb(m, l)*size*((1 + theta)**2 - constant*theta**2)
    return trials, overloads


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep checks enabled")
    table = {}
    total = trials = overloads = 0
    for n in range(3, 8):
        row = [0]*8
        for adj in graphs(n):
            total += 1
            result = stats(adj)
            if result is None:
                continue
            size, high = result
            for r in range(max(2, high + 1), 8):
                row[r] = max(row[r], size)
            if n <= 5 and size:
                a, b = test_lifts(adj, n, size, high)
                trials += a
                overloads += b
        table[n] = row
        print("n =", n, "e(n,r), r=2..7:", [v+1 for v in row[2:]])
    assert total == sum(2**comb(n, 2) for n in range(3, 8))
    # Independent comparison with the July 2026 working report for problem 600.
    assert [row[2]+1 for row in table.values()] == [4, 4, 7, 7, 10]
    assert [row[3]+1 for row in table.values()] == [4, 7, 9, 13, 16]
    assert [row[4]+1 for row in table.values()] == [4, 7, 11, 13, 17]
    for m in table:
        for n in range(m, min(2*m, 7)+1):
            t = Fraction(n-m, m)
            assert table[n][3] >= table[m][2]*((1+t)**2 - t*(1-t)/(m-1))
            for r in range(2, 8):
                assert table[m][r]*comb(n, 3) >= table[n][r]*comb(m, 3)
    print("labelled graphs:", total, "partial lifts:", trials,
          "lifts needing repair:", overloads)
    # A two-vertex duplication in K4 triggers the overload rule.
    assert overloads > 0


if __name__ == "__main__":
    main()
