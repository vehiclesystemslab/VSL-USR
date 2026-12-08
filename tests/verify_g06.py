"""Reproducible G06 audit of the fixed K7 measurement catalog.
Python 3.10+, standard library only. No network, no random trials.
This is a finite check, not a proof of originality or the asymptotic theorem.
"""
from itertools import combinations
from collections import deque

E = list(combinations(range(7), 2))
P = list(combinations(range(1, 7), 2))
masks = [sum(1 << t for t, (u, v) in enumerate(P)
             if edge in [(0, u), (0, v), (u, v)]) for edge in E]
N = 1 << 15
ones = N - 1
# Unit-cost shortest paths in the syndrome space.
L = [100] * N
L[0] = 0
queue = deque([0])
while queue:
    s = queue.popleft()
    for m in masks:
        t = s ^ m
        if L[t] > L[s] + 1:
            L[t] = L[s] + 1
            queue.append(t)
# Independent method: enumerate the six root-edge error bits locally.
root = [(a.bit_count(), sum((((a >> (i-1)) ^ (a >> (j-1))) & 1) << t
                           for t, (i, j) in enumerate(P))) for a in range(64)]
assert all(L[s] == min(w + (s ^ p).bit_count() for w, p in root) for s in range(N))
assert min(L[s] + L[s ^ ones] for s in range(N)) == 9
assert L[ones] == 9
n = 0
for k in range(5):
    for error in combinations(masks, k):
        s = 0
        for v in error:
            s ^= v
        assert L[s] < L[s ^ ones]
        n += 1
# All cuts with the reference vertex outside the chosen set.
cuts = []
for a in range(64):
    S = {i+1 for i in range(6) if a >> i & 1}
    cuts.append([int((i in S) != (j in S)) for i, j in E])
balanced = [c for c in cuts if sum(c) == 12]
assert len(balanced) == 35
assert all(sum(1-c[i] for c in balanced) == 15 for i in range(21))
cycle = {tuple(sorted((i, (i+1) % 7))) for i in range(7)}
cover = {(0,1), (2,3), (4,5), (0,6)}
print('syndromes:', N, 'candidate distance evaluations:', N * 64)
print('local error patterns (b=0):', n, 'min opposite-class distance:', L[ones])
print('balanced cuts:', len(balanced), 'uncut count per edge:', 15)
print('r,e,selective_cost,selective_distance,full_cost,full_distance')
for r in [1, 3, 5, 7, 11, 101]:
    d = 9*r
    a = (d-3)//6
    weights = [a + int(edge in cycle) + int(edge in cover) for edge in E]
    cost = r*sum(weights)
    mc = min(sum(w*c for w,c in zip(weights, cut)) for cut in cuts[1:])
    mb = r*min(sum(w*(1-c) for w,c in zip(weights, cut)) for cut in cuts)
    assert cost == r*(63*r+1)//2 and min(mc,mb) == d
    assert r*min(21-sum(cut) for cut in cuts) == d
    print(r, (d-1)//2, 21*r, d, cost, min(mc,mb), sep=',')
print('PASS: all finite checks. No claim of scientific novelty.')
