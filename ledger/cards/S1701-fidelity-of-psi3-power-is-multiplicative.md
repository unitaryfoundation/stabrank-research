---
id: S1701
aliases: [S1701]
kind: lemma
title: stabilizer fidelity of (|0> + zeta|1>)^n is ((2 + sqrt 3)/4)^n, zeta a primitive cube root of unity
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0373]
related: [S1702, S0032, S0040, S0345]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md, attacks/round36-referee/referee-N98.md]
superseded_by:
tags: [fidelity, product-states, MOD3, round30]
statement_sha: 18b1dbc5531c92de
---

## Statement

Let $\psi=|0\rangle+\zeta|1\rangle$ with $\zeta=e^{2\pi i/3}$ and $F=\frac{2+\sqrt3}4$. For every $n\ge1$ and every $n$-qubit stabilizer state $s$, $|\langle\psi^{\otimes n},s\rangle|^2\le F^n\,\|\psi^{\otimes n}\|^2\,\|s\|^2$, with equality for $s=(|0\rangle+i|1\rangle)^{\otimes n}$.

## Description

Induction on $n$ over the first-qubit slices $s=|0\rangle s_0+|1\rangle s_1$. If a slice vanishes, or $s$ is a product $\sigma\otimes s_0$, the bound is the product of the one-qubit value $F$ (attained at $|0\rangle+i|1\rangle$, which is $30^\circ$ from $\zeta$ on the equator) and the induction hypothesis. Otherwise $s_1=cPs_0$ (the slice relation of [[S0373]] (2), with $P$ made Hermitian by absorbing a factor $\pm i$ into $c$) with $c\in\mu_4$ and $P$ a Hermitian Pauli anticommuting with a stabilizer of $s_0$, so the six vectors $s_0$, $Ps_0$, $(I+i^mP)s_0/\sqrt2$ are stabilizer states of norm $\|s_0\|$ (Clifford rotations $e^{\pm i\pi P/4}$ for $m$ odd, scaled Pauli measurement outcomes for $m$ even); the overlap is $\langle\hat\psi^{\otimes(n-1)},\alpha_0s_0+\alpha_1Ps_0\rangle$ with $\alpha=2^{-1/2}(1,c\bar\zeta)$, which is a combination of two of the six with $\ell_1$ weight $\frac1{\sqrt2}+\frac{\sqrt3-1}2<\sqrt{2F}$, closing the induction. The general mechanism: the step works for any one-qubit factor $\phi$ with $\xi(\phi)\le2F(\phi)$ (extent at most twice the fidelity). Checked exhaustively for $n\le4$ (all $36720$ states at $n=4$) by `scripts/r30_05_fid.py`. Used in [[S1702]] to show that MOD$_3$ targets have exponential coefficient mass.

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.2, Lemma 1.2; `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r30_05_fid.py 4` (log `attacks/round30-structure/logs/r30_05_fid.log`).

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct after fixes by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 3): base case, slice relation with $c\in\mu_4$, orthogonality of $s_0$ and $Ps_0$, the six stabilizer vectors of norm $\|s_0\|$ (Clifford rotations, scaled measurement outcomes), the two-axis decomposition of weight $1.0731<\sqrt{2F}=1.366$ for all four $c$ re-derived; `r30_05_fid.py 4` re-run (ratio $1.000000$, $n\le4$). `uses` gains S0373; `related` gains S0040. Statement unchanged. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N98.md`): Minor. Slice induction verified: six vectors, $\theta$ split with $\ell_1$ weight $1.0731<\sqrt{2F}$ for all four $c$. Pointer skips $s_0=0$ (symmetric, one line); equality clause is the $n=1$ value and multiplicativity. |
