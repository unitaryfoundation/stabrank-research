---
id: S3666
aliases: [S3666]
kind: theorem
title: Linear-parity separation of coupled Type 2+2 branches with e_eff >= e_sh + 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2342, S2680, S2940, S3664, S3665]
assumes: []
concludes: []
related: [S3327, S3321, S3329]
proofs: [attacks/round35-repair/succ-04-note.md#sec-3]
referees: [attacks/round36-referee/referee-N73.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, parity-injectivity, affine-subflat]
lean:
statement_sha: 5487055738e36011
---

## Statement

In the setting of S3664 let $T$ be of Type $(2+2)$, and let $b = (\zeta_1, \zeta_2)$ be realized with $e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 3$, with $\eta$ from S3665. Write $a(b) \in \mathbb{F}_2^3$ for the parities of $(\zeta_1, \eta, \zeta_2)$, where a root in $\{\pm 1\}$ has parity $0$ and a root in $\{\pm i\}$ has parity $1$, and let
$$A_{T,a(b)} := \{x \in A_T : (\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x),\ \tilde{\lambda}_{l_3}(x) - \tilde{\lambda}_{l_1}(x),\ \tilde{\lambda}_{l_4}(x) - \tilde{\lambda}_{l_3}(x)) \equiv a(b) \pmod 2\}.$$
Then $\Omega_T^\circ \cap A_{T,a(b)} = \Omega_{T,b}^\circ$ and $A_{T,a(b)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,b}^\circ$. There are at most $2$ such branches $b$ if $e_1 - e_3 \ge 2$ and at most $3$ if $e_1 - e_3 = 1$.

## Description

Route 04 Theorem 3.1(3), successor of the injectivity part of S3327 clause 3. This is the parity subflat on which S3672 supports the rank-1 piece of a coupled branch.

The route proves injectivity only among branches with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$, and then asserts the set equality. That equality needs more: no other realized branch $b'$ of $T$, shallow or boundary included, may meet $A_{T,a(b)}$. On such $b'$ the map $\tau_{l_3}/\tau_{l_1}$ is not constant, so $a(b')$ is not even defined. The proof in the note handles this by comparing the two constant coordinates $a_{12}, a_{34}$ and the depths of S3664, and uses $a_{13}$ only where both branches are deep.

Type $(4)$ is excluded, and not by oversight: at $e_{\mathrm{eff}} = e - 1$ the atoms $(+i, +i)$ and $(-i, -i)$ have the same parity vector, because $\omega(-i) = -i\,\omega(+i)$ on each pair makes $\eta$ equal on both. The ambient identity S3329 claims for Type $(4)$ therefore cannot come from this parity map.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 3.
- Route 04, Theorem 3.1(3) (sign slip $\eta_{2,4} = -i\eta_{2,3}$; the correct relation is $+i$; parity unaffected).

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3327.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N73.md`): Correct. The case split in note section 3 covers every realized $b'$ including shallow ones: each case has $b'$ share $c_{12}$, so $e_{\mathrm{eff}}(b') = e_{\mathrm{eff}}(b)$ and S3665 applies. Both counts recheck. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
