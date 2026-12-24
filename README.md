# Erdős Problem #409 — explicit witnesses with F(n) = 69, 70, 71

## Statement (exact)

Erdős Problem #409 (a problem of Finucane, recorded in Erdős–Graham 1980,
p. 81; Guy, *Unsolved Problems in Number Theory*, B41):

> How many iterations of $n \mapsto \phi(n)+1$ are needed before a prime is
> reached? Can infinitely many $n$ reach the same prime? What is the density
> of $n$ which reach any fixed prime?

Here $\phi$ is Euler's totient function. Write $F(n)$ for the number of
iterations of $n \mapsto \phi(n)+1$ needed to first reach a prime, with
$F(p)=0$ for prime $p$ (OEIS A039651). The problem is **open**; the
quantitative core question is to find good upper bounds for $F(n)$.
**No prize** is attached to #409 (Erdős Problem a Day problem page, checked
2026-12-24: "Prize none"; board of 2026-12-23 lists #409 OPEN, no prize).

## Outcome class

**Finite partial result only.** This package does not solve #409, does not
improve any asymptotic upper bound, and does not address infinitude or
density of prime basins. It gives better *explicit witnesses* for large
$F(n)$, plus a complete description of one preimage subtree.

## Result

Starting from the previously posted explicit value
$n_0 = 6148888817 = 75503 \times 81439$ with $F(n_0) = 68$ (Zackary
Loevseth, erdosproblems.com forum thread #409; independently recomputed
here: trajectory reaches the prime $9500401$ in exactly 68 steps), we
enumerated **all** preimages under $n \mapsto \phi(n)+1$ level by level.
A preimage of $n$ is an $m$ with $\phi(m) = n-1$; the enumeration of all
$m$ with $\phi(m) = T$ is exact (recursion on prime-power factorisations,
see `src/inverse_bfs.py`). The complete levels above $n_0$ are:

| F | count | smallest | largest |
|---|------:|---------:|--------:|
| 68 | 1 | 6148888817 | 6148888817 |
| 69 | 10 | 6149146609 | 13013877658 |
| 70 | 42 | 6149659793 | 21553599018 |
| 71 | 10 | 6668696999 | 20116050798 |
| 72 | 0 | — | — |

Full lists are in `data/levels.json`. In particular

$$F(6668696999) = 71,$$

with terminal prime $9500401$; a step-by-step factorisation certificate
is in `data/witness71.json`. Since level 72 is empty, **every** $n$ whose
trajectory passes through $6148888817$ satisfies $F(n) \le 71$, and 71 is
attained (10 times in this subtree). This is a statement about this
subtree only; other starting values could in principle give larger $F$.

The ten $F=71$ witnesses are:
6668696999, 6709186423, 10003048359, 10058025399, 13337393998,
13337397812, 13410700532, 13418372846, 20006096718, 20116050798.

## Prior explicit records and novelty caveats (searches dated 2026-12-24)

- OEIS A039651 (values of $F$) b-file: $n = 1..1000$ only. OEIS A039652
  (least $n$ with $F(n)=k$) b-file: $k = 0..66$, last term
  $a(66) = 1371524731$. OEIS A229487 (conjectured largest basin element):
  b-file $n = 1..1000$. So the OEIS records stop at $F = 66$.
- erdosproblems.com forum thread #409 (read 2026-12-24): explicit
  $F = 67$ examples 2548851069, 3398468092, 5097702138 (exhaustive sweep
  to $1.5\times10^9$, max 66 there; those $F=67$ nodes have no preimages —
  recomputed here), and the $F = 68$ example 6148888817 above. No
  $F \ge 69$ example appears in the thread.
- Erdős Problem a Day: #409 page OPEN, prize none, July 2026 write-up on
  an upper-bound potential function; no reader submission with an
  $F \ge 69$ witness found in searches on 2026-12-24.
- Zenodo/DataCite searches for "Erdős Problem 409" (2026-12-24) return
  December 2026 preprints on exceptional prime basins (density bounds,
  e.g. Zenodo 24762941, 24721344, 24705831), not iteration-count records.
  aiXiv #409 results (Dec 2026) are likewise basin-density bounds.
- Exact-string searches for the new witness values (2026-12-24) found no
  prior occurrence.

Caveat: these are dated searches, not a proof of priority. The claim made
here is only: *to our knowledge, no explicit $F(n) \ge 69$ example was
previously recorded in the sources above.* The witnesses themselves are
unconditional finite facts, checkable from the certificate alone.

## Verification (adversarial)

- `src/verify.py` — independent checker (does not import the search
  code; separate Miller–Rabin bases and Pollard rho): validates the
  $F=71$ trajectory certificate factorisation-by-factorisation, and
  forward-verifies every node in `data/levels.json` (counts 1/10/42/10/0,
  terminal prime 9500401).
- `src/crosscheck.py` — completeness of `inv_phi` against brute force for
  all $T \le 300$ (all $m \le 200000$), plus sympy totient agreement on
  every level node (skipped if sympy is absent). A second, sympy-based
  implementation of the BFS was also run during development and produced
  identical levels.
- `src/negative_controls.py` — five mutated certificates (term +2,
  $F=70$ claim, terminal +2, exponent +1, truncated trajectory) are all
  rejected.
- Forward-sieve sanity control (development): a totient sieve computing
  $F(n)$ for all $n \le 10^7$ reproduced the known maximum
  $F = 38$ at $n = 7754613$; to $2\times10^8$ the maximum is 45 at
  $n = 181241443$.

## Reproduce

```
./run_all.sh
```

This regenerates `data/levels.json` and `data/witness71.json` from the
seed and runs the verifier, cross-check and negative controls. Pure
Python 3 standard library (sympy optional, only for one cross-check).

## AI disclosure

This work was produced with AI assistance: Muse (Meta) Spark 1.3 carried
out the searches, computation, verification and packaging, under the
direction and authorisation of David Balsa, who did not personally check
the mathematics. It is not peer reviewed.
