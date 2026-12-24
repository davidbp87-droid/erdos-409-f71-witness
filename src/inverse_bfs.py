#!/usr/bin/env python3
"""Exact inverse-totient enumeration and BFS backwards from a seed node.

For the map T(n) = phi(n) + 1, a preimage of n is an m with phi(m) = n - 1
(only possible for odd n >= 3, since phi(m) is even for m >= 3).
inv_phi(T) returns ALL m with phi(m) = T, by recursion on the prime-power
factorisation m = prod q^e:  phi(m) = prod q^(e-1) (q-1), so each prime
power contributes a factor c = q^(e-1)(q-1) dividing the remaining target.
Pure standard library; deterministic Miller-Rabin for < 2^64 and Pollard rho.
"""
import json, math, random, sys
from functools import lru_cache

# ---------- primality / factorisation (deterministic for < 2^64) ----------
_SMALL = [2,3,5,7,11,13,17,19,23,29,31,37]
def is_prime(n):
    if n < 2: return False
    for p in _SMALL:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    # deterministic bases for n < 2^64
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else:
            return False
    return True

def _rho(n):
    if n % 2 == 0: return 2
    rng = random.Random(n)
    while True:
        x = rng.randrange(2, n); c = rng.randrange(1, n); y = x; d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n; y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n: return d

def factorint(n):
    """Return dict prime -> exponent."""
    out = {}
    def rec(m):
        if m == 1: return
        if is_prime(m): out[m] = out.get(m, 0) + 1; return
        d = _rho(m); rec(d); rec(m // d)
    if n > 1: rec(n)
    return dict(sorted(out.items()))

def phi_from_factors(fac):
    r = 1
    for q, e in fac.items(): r *= q**(e - 1) * (q - 1)
    return r

def totient(n):
    return phi_from_factors(factorint(n)) if n > 1 else 1

def F_value(n):
    """Iterations of phi+1 to first reach a prime (F(p)=0)."""
    c = 0
    while not is_prime(n):
        n = totient(n) + 1; c += 1
    return c, n

# ---------- exact inverse totient ----------
def divisors_from_factors(fac):
    divs = [1]
    for q, e in fac.items():
        divs = [d * q**i for d in divs for i in range(e + 1)]
    return divs

def inv_phi(T):
    """All m >= 1 with phi(m) = T.  Exact and complete."""
    if T == 1: return [1, 2]
    if T % 2 == 1: return []
    sols = []
    def rec(R, last_q, m):
        if R == 1:
            sols.append(m); return
        fac = factorint(R)
        cand = {}  # q -> list of (e, contribution)
        for d in divisors_from_factors(fac):
            q = d + 1
            if q > last_q and is_prime(q):
                cand.setdefault(q, []).append((1, d))
        for q in set(fac) | {2}:
            if q <= last_q: continue
            c, e = q - 1, 1
            while True:
                e += 1; c *= q          # c = q^(e-1)(q-1)
                if c > R: break
                if R % c == 0:
                    cand.setdefault(q, []).append((e, c))
        for q in sorted(cand):
            for e, c in cand[q]:
                rec(R // c, q, m * q**e)
    rec(T, 1, 1)
    return sorted(sols)

def preimages(n):
    """All m with phi(m) + 1 = n."""
    if n < 3 or n % 2 == 0: return []
    return inv_phi(n - 1)

def bfs(seed, seed_F):
    """Complete preimage tree above seed, level by level, until empty."""
    levels = {seed_F: [seed]}
    level, f = [seed], seed_F
    while True:
        nxt = sorted({m for n in level for m in preimages(n)})
        f += 1
        levels[f] = nxt
        if not nxt: break
        level = nxt
    return levels

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 6148888817
    f, term = F_value(seed)
    print(f"seed={seed} F={f} terminal_prime={term}")
    levels = bfs(seed, f)
    out = {str(k): v for k, v in levels.items()}
    for k in sorted(levels):
        v = levels[k]
        print(f"F={k} count={len(v)} min={v[0] if v else None} max={v[-1] if v else None}")
    with open(sys.argv[2], "w") as fh:
        json.dump({"seed": seed, "seed_F": f, "terminal_prime": term,
                   "levels": out}, fh, indent=1)
