Subject: Erdős Problem #409 — explicit witnesses F(n)=69, 70, 71 (finite partial result)

Dear Erdős Problem a Day team,

I submit a finite partial result on Erdős Problem #409 (Finucane's
iteration n -> phi(n)+1; how many iterations to reach a prime, basin
infinitude and density). The problem remains open; this does not solve
it, improves no asymptotic bound, and no prize is attached to #409.

Let F(n) be the number of iterations of n -> phi(n)+1 needed to first
reach a prime (F(p)=0 for prime p; OEIS A039651). Previously recorded
explicit values reached F=68 (n=6148888817, erdosproblems.com forum
thread #409; OEIS A039652 b-file stops at k=66).

Result: enumerating ALL preimages (m with phi(m)=n-1, exact inverse-
totient recursion) level by level above 6148888817 gives complete
levels: F=69: 10 values (smallest 6149146609), F=70: 42 values
(smallest 6149659793), F=71: 10 values (smallest 6668696999), F=72:
none. Hence F(6668696999)=71 (terminal prime 9500401), and every n
whose trajectory passes through 6148888817 has F(n) <= 71. This bounds
only that subtree; larger F elsewhere is not excluded.

Package (code, full level lists, step-by-step factorisation
certificate for the F=71 witness, independent verifier, brute-force
cross-check of the inverse-totient enumeration, negative controls):
https://github.com/davidbp87-droid/erdos-409-f71-witness (commit ca21971)

Novelty caveat: searches on 2026-12-24 of erdosproblems.com thread
#409, Erdős Problem a Day, OEIS A039651/A039652/A229487 including
b-files, and Zenodo/DataCite for problem #409 (December 2026 items are
basin-density bounds) found no previously recorded F(n) >= 69 example.
This is a dated search result, not a proof of priority.

Publish consent: yes, you may publish this submission and the package
link.

AI disclosure: this work was produced with AI assistance — Muse
(Meta) Spark 1.3 carried out the searches, computation, verification
and packaging. I, David Balsa, authorised and directed the work and
the submission, and did not personally check the mathematics. It is
not peer reviewed.

Signed,
David Balsa <davidbp87@gmail.com>
