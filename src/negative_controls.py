#!/usr/bin/env python3
"""Mutated certificates must be rejected by verify.check_certificate."""
import copy, json, sys
sys.path.insert(0, 'src')
from verify import check_certificate
cert = json.load(open('data/witness71.json'))
check_certificate(cert); print("original accepted")
mutants = []
m = copy.deepcopy(cert); m['trajectory'][5]['n'] += 2; mutants.append(("term+2", m))
m = copy.deepcopy(cert); m['F'] = 70; mutants.append(("F=70 claim", m))
m = copy.deepcopy(cert); m['trajectory'][-1]['n'] += 2; mutants.append(("terminal+2", m))
m = copy.deepcopy(cert)
k = next(iter(m['trajectory'][0]['factorization']))
m['trajectory'][0]['factorization'][k] += 1; mutants.append(("exponent+1", m))
m = copy.deepcopy(cert); m['trajectory'] = m['trajectory'][:-1]; m['F'] = 70
mutants.append(("truncated trajectory", m))
for name, mut in mutants:
    try:
        check_certificate(mut)
    except AssertionError as e:
        print(f"rejected {name}: {e}")
    else:
        raise SystemExit(f"FAIL: mutant {name} accepted")
print("ALL NEGATIVE CONTROLS REJECTED")
