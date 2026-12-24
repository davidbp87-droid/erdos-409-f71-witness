#!/usr/bin/env python3
"""Cross-check inv_phi completeness: brute force for T<=300, and sympy
totients on every level node (skipped if sympy unavailable)."""
import sys
sys.path.insert(0, 'src')
from inverse_bfs import inv_phi, totient
brute = {}
for m in range(1, 200001):
    t = totient(m)
    if t <= 300: brute.setdefault(t, []).append(m)
for T in range(1, 301):
    assert inv_phi(T) == sorted(brute.get(T, [])), T
print("inv_phi matches brute force for all T <= 300")
try:
    import sympy as sp, json
    d = json.load(open('data/levels.json'))
    for v in d['levels'].values():
        for n in v:
            assert int(sp.totient(n)) == totient(n), n
    print("sympy totient agrees on all level nodes")
except ImportError:
    print("sympy not available, skipped")
