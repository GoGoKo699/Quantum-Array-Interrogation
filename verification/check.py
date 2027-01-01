"""Exhaustive count and direct visit-history checks."""
from itertools import product
from collections import defaultdict

def margins(m, cells):
    return (tuple(sum(i == a for i, j in cells) for a in range(m)),
            tuple(sum(j == b for i, j in cells) for b in range(m)))

def fits(target, cap):
    return all(a <= b for xs, ys in zip(target, cap) for a, b in zip(xs, ys))

def check(m, t):
    cells = list(product(range(m), repeat=2))
    counts = defaultdict(set)
    for path in product(range(m*m), repeat=t):
        key = margins(m, [cells[x] for x in path])
        masks = {0}
        for x in path:
            masks |= {y ^ (1 << x) for y in masks}
        counts[key].update(masks)
    all_masks = [margins(m, [a for i, a in enumerate(cells) if s >> i & 1])
                 for s in range(1 << (m*m))]
    for key, attainable in counts.items():
        assert attainable == {s for s, v in enumerate(all_masks) if fits(v, key)}
    b = tuple(t//m + int(i < t % m) for i in range(m))
    assert len(counts[b,b]) == max(map(len,counts.values()))
    return len(counts[b,b])

if __name__ == '__main__':
    assert [check(2,t) for t in range(5)] == [1,2,7,10,16]
    print('2 by 2 balanced counts verified')
    for t in range(5):
        print('3 by 3, calls',t,'reachable masks',check(3,t))
