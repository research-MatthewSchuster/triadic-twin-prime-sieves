#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2026 Matthew Schuster (research@MatthewSchuster.com)
# SPDX-License-Identifier: MIT
"""
Filename: tbl_01_verify_toggle_cofactors.py
Project:  Triadic Prime Partitions, Odd-Composite New-Prime Sequences,
          and Two-Channel Bounded-Gap Sieves
Purpose:  Table 1. Prime factor multiplicity Ω(p_tg + 2) across
          all 4805 toggle primes 7 ≤ p_tg ≤ 100_000 to support
          Lemma 2.1 Toggle/Identity Cofactor Rule.
"""

import math

def get_primes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]: sieve[i*i : limit+1 : i] = [False] * len(range(i*i, limit+1, i))
    return [p for p, is_p in enumerate(sieve) if is_p]

def prime_factors_with_multiplicity(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1 if d == 2 else 2
    if n > 1: factors.append(n)
    return factors

def verify_table1(limit=100_000):
    primes = get_primes(limit)
    # Odd Toggle primes: p >= 7 and p === 2 (mod 3)
    toggle_primes = [p for p in primes if p >= 7 and p % 3 == 2]

    counts = {
        "omega_1": 0,           # Twin prime: p_tg + 2 is a single Identity prime
        "omega_2_id": 0,        # Semiprime: p_id,1 * p_id,2
        "omega_2_tg": 0,        # Semiprime: p_tg,1 * p_tg,2 (p_tg,i >= 11)
        "omega_2_div5": 0,      # Semiprime: 5 * p_tg,1 (p_tg === 23 mod 30)
        "omega_ge_3": 0,        # Higher composites: Omega(m) >= 3
    }
    even_toggle_weight_ok = 0

    for p_tg in toggle_primes:
        m = p_tg + 2
        factors = prime_factors_with_multiplicity(m)
        omega_total = len(factors)

        # Toggle exponent weight B(m): multiplicity of factors q === 2 (mod 3)
        b_weight = sum(1 for q in factors if q % 3 == 2)
        if b_weight % 2 == 0: even_toggle_weight_ok += 1

        if omega_total == 1: counts["omega_1"] += 1
        elif omega_total == 2:
            q1, q2 = factors
            if q1 % 3 == 1 and q2 % 3 == 1: counts["omega_2_id"] += 1
            elif 5 in (q1, q2): counts["omega_2_div5"] += 1
            else: counts["omega_2_tg"] += 1
        else: counts["omega_ge_3"] += 1

    total = len(toggle_primes)
    assert even_toggle_weight_ok == total, "Cofactor parity check failed!"

    print(f"Table 1 Verification: Odd Toggle Primes in [7, {limit:,}]")
    print("-" * 68)
    rows = [
        ("Omega(m) = 1 (Twin Prime)", counts["omega_1"]),
        ("Omega(m) = 2 (Pure Identity)", counts["omega_2_id"]),
        ("Omega(m) = 2 (Toggle Pair)", counts["omega_2_tg"]),
        ("Omega(m) = 2 (5-Divisible)", counts["omega_2_div5"]),
        ("Omega(m) >= 3 (Higher Composite)", counts["omega_ge_3"]),
    ]
    for label, c in rows: print(f"  {label:<34} | {c:>6,} | {100 * c / total:>6.2f}%")
    print("-" * 68)
    print(f"  {'Total':<34} | {total:>6,} | 100.00% (B(m) even: {even_toggle_weight_ok}/{total})")

    semiprimes_total = counts["omega_2_id"] + counts["omega_2_tg"] + counts["omega_2_div5"]
    odd_toggle_captured = counts["omega_2_tg"] + counts["omega_2_div5"]
    print(f"\nSemiprime obstruction capture rate (d === 2 mod 3): "
          f"{odd_toggle_captured}/{semiprimes_total} ({100 * odd_toggle_captured / semiprimes_total:.2f}%)")

if __name__ == "__main__":
    verify_table1(100_000)
