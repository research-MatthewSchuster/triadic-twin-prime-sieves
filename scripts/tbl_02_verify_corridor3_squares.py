#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Copyright (c) 2026 Matthew Schuster (research@MatthewSchuster.com)
# SPDX-License-Identifier: MIT
"""
Filename: tbl_02_verify_corridor3_squares.py
Project:  Triadic Prime Partitions, Odd-Composite New-Prime Sequences,
          and Two-Channel Bounded-Gap Sieves
Purpose:  Computes the Bateman-Horn singular series constants C_single and
          C_dual and verifies Table 2: primality outcomes of 900ab ± 1
          across all 158_203 Corridor-3 Twin-Prime Squares (1 ≤ a ≤ b ≤ 5_000)
          to support Theorem 5.1 and Proposition 6.1.
"""
import math

def is_prime_mr(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % p == 0: return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x == 1 or x == n - 1: continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1: break
        else: return False
    return True

def get_primes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if sieve[i]: sieve[i*i : limit+1 : i] = [False] * len(range(i*i, limit+1, i))
    return [p for p, is_p in enumerate(sieve) if is_p]

# 1. Compute exact Euler products using closed-form local root counts (p >= 7)
primes = get_primes(100_000)
euler_single = 1.0
euler_dual = 1.0

for p in primes:
    if p < 7: continue
    valid = (p - 2) ** 2
    surv_single = p*p - 5*p + 7
    surv_dual = p*p - 6*p + 10
    euler_single *= (surv_single / valid) / (1.0 - 1.0 / p)
    euler_dual *= (surv_dual / valid) / ((1.0 - 1.0 / p) ** 2)

C_single = 3.75 * euler_single
C_dual = (3.75 ** 2) * euler_dual

print(f"Closed-Form C_single = {C_single:.5f}")
print(f"Closed-Form C_dual   = {C_dual:.5f}\n")

# 2. Scan Corridor-3 Twin Prime pairs up to a <= 5,000
A_MAX = 5000
corridor3_a = [a for a in range(1, A_MAX + 1) if is_prime_mr(30*a - 1) and is_prime_mr(30*a + 1)]
print(f"Corridor-3 Twin Prime pairs (a <= {A_MAX}): {len(corridor3_a)}")

total = 0
obs_plus = 0
obs_minus = 0
obs_dual = 0
exp_single = 0.0
exp_dual = 0.0

for i, a in enumerate(corridor3_a):
    for b in corridor3_a[i:]:
        total += 1
        val = 900 * a * b
        L = math.log(val)
        exp_single += C_single / L
        exp_dual += C_dual / (L ** 2)
        
        p_plus = is_prime_mr(val + 1)
        p_minus = is_prime_mr(val - 1)
        if p_plus: obs_plus += 1
        if p_minus: obs_minus += 1
        if p_plus and p_minus: obs_dual += 1

print(f"Total Corridor-3 Twin Squares tested: {total:,}")
print(f"  900ab + 1 prime:  Observed = {obs_plus:,} ({100*obs_plus/total:.3f}%) | Predicted = {exp_single:,.1f} ({100*exp_single/total:.3f}%)")
print(f"  900ab - 1 prime:  Observed = {obs_minus:,} ({100*obs_minus/total:.3f}%) | Predicted = {exp_single:,.1f} ({100*exp_single/total:.3f}%)")
print(f"  Both +/- 1 prime: Observed = {obs_dual:,} ({100*obs_dual/total:.3f}%) | Predicted = {exp_dual:,.1f} ({100*exp_dual/total:.3f}%)")
