"""Finite diagnostics for extraction.md. Uses only Python's standard library.

The experiment uses m=2r to have positive m at modest sizes, instead of
the asymptotic formula. It checks the graph construction and the cost of
hitting critical books. It does not test the asymptotic probability lemma.
"""
import heapq
from itertools import product
from random import Random


def build(r, seed):
    rng = Random(seed)
    m = 2*r
    joint = range(m)
    A = [rng.getrandbits(m) for _ in range(r)]
    B = [rng.getrandbits(m) for _ in range(r)]
    deficits = {(x, y): r - (A[x] & B[y]).bit_count()
                for x, y in product(range(r), repeat=2)}
    assert min(deficits.values()) >= 0
    selected = [(x, y) for x, y in deficits if rng.random() < r**(-.75)]
    # Vertices of the three parts are numbered in increasing order.
    edges = {(x, r+y) for x, y in selected}
    for base, words in ((0, A), (r, B)):
        for u, word in enumerate(words):
            edges.update((base+u, 2*r+i) for i in joint if (word >> i) & 1)
    nxt = 2*r+m
    for x, y in selected:
        for _ in range(deficits[x, y]):
            edges.update(((x, nxt), (r+y, nxt)))
            nxt += 1

    def support(graph):
        adj = [set() for _ in range(nxt)]
        for x, y in graph:
            adj[x].add(y)
            adj[y].add(x)
        return {(x, y): adj[x] & adj[y] for x, y in graph}

    raw = support(edges)
    cleaned = {e for e in edges if raw[e]}
    books = support(cleaned)
    assert all(1 <= len(pages) <= r and pages == raw[e]
               for e, pages in books.items())
    assert all(len(books[x, r+y]) == r for x, y in selected)
    assert all(len(v) == 1 for e, v in books.items() if e[1] >= 2*r+m)
    assert len(edges) <= r*r + 2*r*m + 2*sum(deficits[e] for e in selected)
    return books, len(selected), sum(deficits.values()), nxt-2*r-m, len(edges)-len(cleaned)


def hit_bounds(books, r):
    # To lower the maximum to r-1 when unsupported edges may remain, each
    # r-page book must lose either its center or at least one of its sides.
    sets = []
    for (x, y), pages in sorted(books.items()):
        if len(pages) == r:
            group = {(x, y)}
            for z in pages:
                for v in (x, y):
                    group.add(tuple(sorted((v, z))))
            assert len(group) == 2*r+1 and group <= books.keys()
            sets.append(group)
    # A packing of disjoint sets lower bounds the minimum. Greedy covering
    # gives an upper bound. Neither bound assumes optimality of the heuristic.
    used, lo = set(), 0
    for group in sets:
        if group.isdisjoint(used):
            used.update(group)
            lo += 1
    deleted = set()
    index = {}
    for i, group in enumerate(sets):
        for edge in group:
            index.setdefault(edge, []).append(i)
    residual = set(range(len(sets)))
    heap = [(-len(rows), e) for e, rows in index.items()]
    heapq.heapify(heap)
    while residual:
        old, hit = heapq.heappop(heap)
        occurs = residual.intersection(index[hit])
        if len(occurs) != -old:
            if occurs:
                heapq.heappush(heap, (-len(occurs), hit))
            continue
        deleted.add(hit)
        residual.difference_update(occurs)
    assert all(not group.isdisjoint(deleted) for group in sets)
    assert 0 < lo <= len(deleted)
    return lo, len(deleted)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep checks enabled")
    print("r  keptXY  private_all  private_used  swept  edges  deletion_lo  deletion_hi")
    for r in (32, 64, 128, 256):
        books, kept, all_cost, cost, swept = build(r, 600 + r)
        print(r, kept, all_cost, cost, swept, len(books), *hit_bounds(books, r))


if __name__ == "__main__":
    main()
