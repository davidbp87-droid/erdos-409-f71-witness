#!/usr/bin/env python3
"""Build trajectory certificate for the smallest F=71 witness found."""
import json, sys
sys.path.insert(0, 'src')
from inverse_bfs import factorint, is_prime, totient
d = json.load(open('data/levels.json'))
w = min(d['levels']['71'])
traj = []
n = w
while True:
    fac = factorint(n)
    traj.append({"n": n, "factorization": {str(q): e for q, e in fac.items()},
                 "is_prime": is_prime(n)})
    if is_prime(n): break
    n = totient(n) + 1
cert = {"witness": w, "F": len(traj) - 1, "terminal_prime": traj[-1]["n"],
        "trajectory": traj}
json.dump(cert, open('data/witness71.json', 'w'), indent=1)
print(w, cert["F"], cert["terminal_prime"])
