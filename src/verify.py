#!/usr/bin/env python3
"""Independent certificate checker (does not import the search code).

Checks, from data/witness71.json and data/levels.json alone:
 1. every trajectory factorisation multiplies to n, factors are prime
    (deterministic Miller-Rabin < 2^64, implemented here separately),
    phi(n) recomputed from the factorisation gives the next term,
    all terms before the last are composite, the last is prime,
    and the step count is 71;
 2. every node listed at level F in levels.json really has F(n) = F and
    terminal prime 9500401, by forward iteration with totients computed
    by trial division + Pollard rho implemented here;
 3. level counts are 1, 10, 42, 10, 0 for F = 68..72.
Completeness of the level lists (that no preimage is missing) is the
search code's exact-enumeration claim; it is cross-checked separately by
src/crosscheck.py against brute force (T <= 300) and sympy.
"""
import json, math, random, sys

def is_prime(n):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
    for p in small:
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:  # det. < 2^64
        if a % n == 0: continue
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def _rho(n):
    if n % 2 == 0: return 2
    rng = random.Random(12345 + n)
    while True:
        x = rng.randrange(2, n); c = rng.randrange(1, n); y = x; d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n; y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n: return d

def factorint(n):
    out = {}
    def rec(m):
        if m == 1: return
        if is_prime(m): out[m] = out.get(m, 0) + 1; return
        d = _rho(m); rec(d); rec(m // d)
    rec(n); return out

def totient(n):
    r = n
    for q in factorint(n): r = r // q * (q - 1)
    return r

def F_value(n):
    c = 0
    while not is_prime(n):
        n = totient(n) + 1; c += 1
    return c, n

def check_certificate(cert):
    traj = cert["trajectory"]
    assert cert["F"] == len(traj) - 1 == 71, "step count"
    assert traj[0]["n"] == cert["witness"]
    for i, step in enumerate(traj):
        n = step["n"]; fac = {int(q): e for q, e in step["factorization"].items()}
        prod = 1
        for q, e in fac.items():
            assert is_prime(q), f"factor {q} not prime"
            prod *= q**e
        assert prod == n, f"factorisation of {n}"
        prime = (len(fac) == 1 and list(fac.values())[0] == 1)
        assert prime == step["is_prime"] == is_prime(n)
        if i < len(traj) - 1:
            assert not prime, f"term {i} unexpectedly prime"
            phi = 1
            for q, e in fac.items(): phi *= q**(e - 1) * (q - 1)
            assert phi + 1 == traj[i + 1]["n"], f"transition {i}"
        else:
            assert prime and n == cert["terminal_prime"]
    return True

def main():
    cert = json.load(open("data/witness71.json"))
    check_certificate(cert)
    print(f"certificate OK: F({cert['witness']}) = 71, terminal {cert['terminal_prime']}")
    d = json.load(open("data/levels.json"))
    expect = {"68": 1, "69": 10, "70": 42, "71": 10, "72": 0}
    for k, v in d["levels"].items():
        assert len(v) == expect[k], (k, len(v))
        assert v == sorted(set(v))
        for n in v:
            f, term = F_value(n)
            assert f == int(k) and term == 9500401, (n, f, term)
    print("levels OK: counts 1/10/42/10/0 for F=68..72, all forward-verified")
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
