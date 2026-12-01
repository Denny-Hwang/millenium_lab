#!/usr/bin/env python3
"""scaling_audit.py — A014 L2 check of the scaling exponents in OpenAI's
"Finite Time Blowup for Navier-Stokes" (2026), Section 2.1.

Every quantity is a power tau^(a + b*h) of tau = 1 - t, where 0 < h < 1/100
is the paper's fixed anisotropy exponent. Exponents are affine in h, so each
check is an exact inequality over the whole interval h in (0, 1/100); we
verify it at both endpoints (affine => holds on the interval) with exact
rational arithmetic. No third-party packages.

Inputs taken from the paper (Sec. 2.1), with nu fixed:
  l_r  ~ tau^(1/2)            radial core width
  l_z  ~ tau^(1/2 - h)        axial core length
  |u_theta|, |u_z| ~ tau^(-1/2 - h),   |u_r| = O(tau^(-1/2))

Each check is either (i) an identity the paper states, re-derived here, or
(ii) a necessary condition that any finite-time singularity of the 3D NSE
must satisfy (Leray, Prodi-Serrin-Ladyzhenskaya, ESS/Seregin, CKN). Passing
(ii) shows that the stated scalings do not contradict known theory. It does
not show that the construction is correct.

Usage:  python3 scaling_audit.py        (exit code 0 iff every check passes)
"""
from __future__ import annotations

import sys
from fractions import Fraction as F

H_LO, H_HI = F(0), F(1, 100)  # open interval (0, 1/100); check closure endpoints


class E:
    """Exponent a + b*h of tau."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, o):
        return E(self.a + o.a, self.b + o.b)

    def __sub__(self, o):
        return E(self.a - o.a, self.b - o.b)

    def __mul__(self, k):
        return E(self.a * k, self.b * k)

    __rmul__ = __mul__

    def at(self, h):
        return self.a + self.b * h

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b

    def __repr__(self):
        b = f" {'+' if self.b >= 0 else '-'} {abs(self.b)}h" if self.b else ""
        return f"{self.a}{b}"


def holds(pred, e: E) -> bool:
    """pred on the exponent for every h in [H_LO, H_HI]: affine => endpoints.
    Strict predicates are checked at interior-adjacent points as well, since
    the paper's interval is open at 0."""
    pts = [H_LO + F(1, 10**6), H_HI]
    return all(pred(e.at(h)) for h in pts)


# --- inputs (paper Sec. 2.1) ---
lr = E(F(1, 2))
lz = E(F(1, 2), -1)
u = E(F(-1, 2), -1)       # |u_theta|, |u_z|
ur = E(F(-1, 2))          # |u_r| upper scale
vol = 2 * lr + lz         # core volume  l_r^2 * l_z

checks: list[tuple[str, bool, str]] = []


def check(name, ok, detail):
    checks.append((name, bool(ok), detail))


# (i) identities stated in the paper
check("core volume = tau^(3/2 - h)", vol == E(F(3, 2), -1), f"exp {vol}")
energy = vol + 2 * u
check("core kinetic energy = tau^(1/2 - 3h) -> 0", energy == E(F(1, 2), -3) and holds(lambda x: x > 0, energy), f"exp {energy}")
re_th = u + lr
check("Re_theta = tau^(-h) -> infinity", re_th == E(0, -1), f"exp {re_th}")
re_r = ur + lr
check("Re_r = O(1)", re_r == E(0), f"exp {re_r}")
for nm, e in [("|u_r|/l_r", ur - lr), ("|u_z|/l_z", u - lz), ("nu/l_r^2", E(0) - 2 * lr)]:
    check(f"rate {nm} = tau^(-1)", e == E(-1), f"exp {e}")
ratio = 2 * lr - 2 * lz
check("axial/radial diffusion = tau^(2h) -> 0", ratio == E(0, 2), f"exp {ratio}")

# (ii) necessary conditions for any 3D NSE singularity
# Leray (1934): ||u(t)||_inf >= c (nu/(T-t))^(1/2): need exponent of u <= -1/2.
check("Leray lower bound ||u||_inf >~ tau^(-1/2)", holds(lambda x: x <= F(-1, 2), u), f"exp {u}")
# Prodi-Serrin-Ladyzhenskaya endpoint: int ||u||_inf^2 dt must diverge: exponent of ||u||^2 <= -1.
ps = 2 * u
check("int ||u||_inf^2 dt diverges", holds(lambda x: x <= -1, ps), f"integrand exp {ps}")
# ESS / Seregin: ||u(t)||_L3 -> infinity at a singular time (unforced theory;
# the forced case should not be weaker near the singularity).
l3 = vol + 3 * u
check("||u||_L3^3 on core -> infinity", holds(lambda x: x < 0, l3), f"exp {l3}")
# Type II: velocity x radial length -> infinity (beyond self-similar rate).
t2 = u + lr
check("Type II (|u| l_r -> infinity)", holds(lambda x: x < 0, t2), f"exp {t2}")
# Finite dissipation, consistent with the energy bound: int nu ||grad u||_2^2 dt < infinity.
diss = vol + 2 * (u - lr)                     # ||grad u||_2^2 on the core
check("int ||grad u||_2^2 dt converges", holds(lambda x: x > -1, diss), f"integrand exp {diss}")
# CKN epsilon-regularity: at a singular point,
#   limsup_{r->0} r^-1 int_{Q_r} |grad u|^2 >= eps.
# Take r = l_r = tau^(1/2); the cylinder Q_r meets the core in a region of
# volume ~ r^3 (because l_z > r) over a time span ~ r^2.
ckn = E(F(-1, 2)) + 2 * (u - lr) + E(F(3, 2)) + E(1)
check("CKN local quantity does not -> 0 (must not)", holds(lambda x: x <= 0, ckn), f"exp {ckn}")
# Anisotropy sanity: l_r / l_z -> 0 and l_z -> 0.
check("slender core l_r/l_z -> 0", holds(lambda x: x > 0, lr - lz), f"exp {lr - lz}")
check("l_z -> 0", holds(lambda x: x > 0, lz), f"exp {lz}")

w = max(len(n) for n, _, _ in checks)
for n, ok, d in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {n:<{w}}  {d}")
fails = sum(not ok for _, ok, _ in checks)
print(f"\n{len(checks) - fails}/{len(checks)} checks passed for every h in (0, 1/100).")
sys.exit(1 if fails else 0)
