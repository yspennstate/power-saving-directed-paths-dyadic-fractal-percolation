"""Exact checks of the numerical claims at p = 3/4, l = 23.

Standard library only; every comparison is between integers or Fractions.
Run: python3 check_constants.py   (prints the checks and exits 0 if all hold)
"""
from fractions import Fraction

ok = True


def check(name, cond):
    global ok
    ok = ok and cond
    print(("PASS " if cond else "FAIL ") + name)


p = Fraction(3, 4)
l = 23
K = 2 ** l

# Condition (1): (2K)^2 (K+1) exp(-(1-p)^4 K/64) <= 2^(-16 l).
expo = (1 - p) ** 4 * K / 64
check("(1-p)^4 K/64 = 512", expo == 512)
check("(2K)^2 (K+1) < 2^72", (2 * K) ** 2 * (K + 1) < 2 ** 72)
# e > 2718/1000, so exp(-512) < (1000/2718)^512; then the left side < 2^72 (1000/2718)^512.
lhs_bound = Fraction(2 ** 72) * Fraction(1000, 2718) ** 512
check("2^72 e^-512 < 2^-440", lhs_bound < Fraction(1, 2 ** 440))
check("2^-440 <= 2^(-16 l)", 440 >= 16 * l)

# delta and n0 as stated in Theorem 1.
delta = Fraction(1, 8 * l * K ** 2)
n0 = l * (16 * K ** 2 + 2)
check("delta = 1/(184 * 2^46)", delta == Fraction(1, 184 * 2 ** 46))
check("8 l K^2 = 12947848928690176", 8 * l * K ** 2 == 12947848928690176)
check("n0 = 23 (16 * 2^46 + 2) = 25895697857380398", n0 == 23 * (16 * 2 ** 46 + 2) == 25895697857380398)

# D/(4K^2) >= 2 + delta n for n >= n0, with D = floor(n/l). The left side minus the right side is
# nondecreasing on average; check every n in [n0, n0 + 3 l] exactly (covers all residues of n mod l).
worst = None
for n in range(n0, n0 + 3 * l + 1):
    D = n // l
    gap = Fraction(D, 4 * K ** 2) - 2 - delta * n
    worst = gap if worst is None or gap < worst else worst
check("D/(4K^2) >= 2 + delta n for n0 <= n <= n0 + 3l", worst >= 0)
# General n >= n0: D > n/l - 1 gives D/(4K^2) - 2 - delta n > n/(8 l K^2) - 2 - 1/(4K^2) >= 0 iff n >= n0.
check("n0 is the threshold of n/(8lK^2) >= 2 + 1/(4K^2)", Fraction(n0, 8 * l * K ** 2) == 2 + Fraction(1, 4 * K ** 2))

# Lemma 2 union bound: 4^n 2^D 2^(-8 l D) <= 2^-n, i.e. 3n + D <= 8 l D, for n >= l.
check("3n + D <= 8 l D for l <= n <= 50 l", all(3 * n + n // l <= 8 * l * (n // l) for n in range(l, 50 * l)))

print("ALL PASS" if ok else "SOME CHECK FAILED")
raise SystemExit(0 if ok else 1)
