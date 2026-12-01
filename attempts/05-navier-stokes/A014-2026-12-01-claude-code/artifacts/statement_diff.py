#!/usr/bin/env python3
"""statement_diff.py — A014 statement-faithfulness check.

Compares OpenAI's Comparator challenge file for Navier-Stokes
(openai/NavierStokesAndEuler, ComparatorChallenges/NavierStokes.lean) with
the upstream third-party statement it says it copied: Google DeepMind's
Formal Conjectures, FormalConjectures/Millenium/NavierStokes.lean at commit
8bf45ed70d48b2b2a501de9c00b26bfa38c573ee.

Comments and attributes are stripped and whitespace is normalized. Every
`def`, `structure` and `theorem` body is then compared by name.

Usage: python3 statement_diff.py <upstream.lean> <openai_challenge.lean>
Exit code 0 iff the two breakdown theorems and every definition they
depend on are textually identical after normalization.
"""
import hashlib
import re
import sys

if len(sys.argv) != 3:
    sys.exit(__doc__)


def norm(path):
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"/-.*?-/", "", s, flags=re.S)
    s = re.sub(r"--.*", "", s)
    s = re.sub(r"@\[[^\]]*\]", "", s)
    s = re.sub(r"\blocal notation\b", "notation", s)  # scoping only
    return re.sub(r"\s+", " ", s)


def decls(s):
    pat = r"(structure|def|theorem) (\S+)(.*?)(?=(?: structure | def | theorem | end )|$)"
    return {m.group(2): m.group(3).strip() for m in re.finditer(pat, s)}


up, oa = sys.argv[1], sys.argv[2]
for p in (up, oa):
    print(f"sha256 {hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {p}")
A, B = decls(norm(up)), decls(norm(oa))
bad = 0
for k in sorted(set(A) | set(B)):
    if k not in B:
        print(f"UPSTREAM-ONLY  {k}")
    elif k not in A:
        print(f"OPENAI-ONLY    {k}"); bad += 1
    elif A[k] == B[k]:
        print(f"IDENTICAL      {k}")
    else:
        print(f"DIFFERENT      {k}"); bad += 1
print("\nverdict:", "statement identical to upstream (C)/(D)" if not bad else f"{bad} differences")
sys.exit(1 if bad else 0)
