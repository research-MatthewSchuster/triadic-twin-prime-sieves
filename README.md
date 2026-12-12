Triadic Prime Partitions, Odd-Composite New-Prime Sequences, and Two-Channel Bounded-Gap Sieves

Author: Matthew Schuster (research@MatthewSchuster.com)
Date: December 12, 2026

Overview

This repository contains the LaTeX manuscript, compiled PDF, and Python 3.13 verification scripts investigating the sequence \(\mathcal{S}_3 = \{3p : p \in \mathbb{P}_{\text{odd}}\}\) of odd composite integers introducing a novel prime factor, its two-dimensional prime-product generalization \(\mathcal{S}_q = \{qp : p \in \mathbb{P}_{\text{odd}},\, p \ge q\}\), and their structural connections to bounded prime gaps and Goldbach's Comet.

Key Results

• Sequence Isomorphism (\(\mathcal{S}_{3}\)): Proves that n = 9 = 3² is the unique prime square in \(\mathcal{S}_{3}\), 6 is the sole perfect-number gap, and the infinitude of gaps equal to 6 is equivalent to the Twin Prime Conjecture.
• Toggle/Identity Cofactor Rule: Proves that for any odd Toggle prime \(p_{\text{tg}} \equiv 2 \pmod 3\), every factorization \(p_{\text{tg}} + 2 = d \cdot c\) obeys \(B(d) \equiv B(c) \pmod 2\), deterministically excluding 57.16% of semiprime obstructions up to 10⁵.
• Balanced 19 + 19 Admissible Tuple (k = 38): Partitions the greedy admissible 38-tuple of diameter 176 (\(\mathcal{S}_{3}\)-gap 528) into 19 Toggle and 19 Identity coordinates, analyzing symmetric convexity versus asymmetric support lift.
• Rank-1 Floor Pairs & 2 × 2 Twin-Prime Squares: Establishes the 72ab ± 2 and 1800ab ± 2 diagonal identities mapping Twin-Prime Squares onto adjacent Class 1 (\(\mathcal{Z}_{1}\)) and Class 2 (\(\mathcal{Z}_{2}\)) Goldbach coordinates, together with exact Bateman–Horn singular series constants (\(\mathfrak{C}_{\text{single}} \approx 3.55945\), \(\mathfrak{C}_{\text{dual}} \approx 11.73706\)).

Repository Contents

• paper/ — LaTeX source (.tex) and compiled 8-page PDF manuscript.
• scripts/ — Deterministic Python 3.13 verification scripts reproducing:
	• Table 1: Shifted Toggle prime multiplicity distribution (\(7 \le p_{\text{tg}} \le 100{,}000\)).
	• Table 2: Corridor-3 Twin-Prime Square primality telemetry and Bateman–Horn constants (1 ≤ a ≤ b ≤ 5,000).
• CITATION.cff — Machine-readable citation metadata for Zenodo and ORCID integration.
• LICENSE — Dual licensing terms (CC-BY-4.0 for manuscript/documentation; MIT for Python scripts).

Reproducing the Telemetry

bash
python3 --version  # Tested on Python 3.13+
python3 scripts/tbl_01_verify_toggle_cofactors.py
python3 scripts/tbl_02_verify_corridor3_squares.py
Use code with caution.

Licensing

• Manuscript & Documentation (.tex, .pdf, .md): Licensed under the Creative Commons Attribution 4.0 International License (CC BY 4.0).
• Computational Scripts (.py): Licensed under the MIT License.
