---
id: S3349
title: Pure Isotropic 4-Cell and 5-Cell Locking and Sibling Parity Obstruction
kind: theorem
status: refuted
referees: []
priority: normal
tags: [gaussian-integers, symplectic-geometry, isotropic-subspaces, 4-overlap, 5-overlap, sibling-locking]
uses: [S2680, S2683, S2860, S2941, S3347, S3680, S3681, S3840, S3750, S3926]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 587016eb2e75e187
---

## Statement

Let $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ have top pair $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$, and suppose $A_{1234}$ lies in the isotropic regime where $\beta_{12}|_{A_{1234} \cap \{\ell_{12} = \varepsilon\}}$ is affine-linear on $A_{1234}$ (so $\omega_{12}|_{V_{1234}} \equiv 0$).

1. **Affine Hyperplane Slicing on Isotropic $4$-Cells:** On $A_{1234}$, the quadratic lock of Theorems `S3340`–`S3341` degenerates into an **exact $\mathbb{F}_2$-affine hyperplane equation**:
   - Type $(2+1+1)$, $\delta_{13} = 1$: $\ell_{12}(x) = 1$ and $\lambda_{12}(x) \oplus \ell_{13}(x) = \mathbf{1}_{\delta_{34}=1}$, where $\lambda_{12} := \beta_{12}|_{A_{1234} \cap \{\ell_{12}=1\}}$ is affine-linear.
   - Type $(2+1+1)$, $\delta_{13} \ge 2$: $\ell_{12}(x) = 0$ and $\lambda_{12}(x) = \mathbf{1}_{\delta_{13} \ge 3}$.
   - Type $(2+2)$, $\delta = 1$: $\ell_{12}(x) = 0$ and $\lambda_{12}(x) \oplus \ell_{34}(x) = 1$.
   - Type $(2+2)$, $\delta \ge 2$: $\ell_{12}(x) = 0$ and $\lambda_{12}(x) = 1$.
   Consequently, inside an isotropic $4$-way intersection $A_{1234}$, the active quadric slice $Q_{T_4}^{\mathrm{act}} \subseteq A_{1234}$ is an **exact $1$-flat** (affine subspace of codimension $1$ or $2$ in $A_{1234}$).

2. **Sibling Parity Obstruction Between Isotropic $4$-Cells and $5$-Cells:** Suppose $l_5 \in H_{\mathrm{deep}} \setminus T_4$ is a fifth deep index with $e_5 \le e_4$, forming the $5$-tuple $T_5 = T_4 \cup \{l_5\}$. By Theorem `S3342`:
   - If $e_5 = e_1 - 1$ (so $m_1(T_5) = m_1(T_4) + 1$), then $\ell_{12}|_{\Omega_{T_5}^\circ} = \ell_{12}|_{\Omega_{T_4}^\circ} \oplus 1$. Thus **$\Omega_{T_4}^\circ$ and $\Omega_{T_5}^\circ$ lie on opposite $\ell_{12}$-parity hyperplanes of $A_{12}$**, and on $A_{12345}$ the $5$-cell never overlaps the active parity slice of the $4$-cell!
   - If $e_5 = e_1 - 2$ (so $m_1(T_5) = m_1(T_4)$ and $m_2(T_5) = m_2(T_4) + 1$), then $\ell_{12}|_{\Omega_{T_5}^\circ} = \ell_{12}|_{\Omega_{T_4}^\circ}$, while the quadratic bit flips:
     $$
     \left(\beta_{12}(x) \oplus \bigoplus_{e_j = e_1 - 1} \ell_{1j}(x)\right)\Bigg|_{\Omega_{T_5}^\circ} = \left(\beta_{12}(x) \oplus \bigoplus_{e_j = e_1 - 1} \ell_{1j}(x)\right)\Bigg|_{\Omega_{T_4}^\circ} \oplus 1.
     $$
     Thus **$\Omega_{T_4}^\circ$ and $\Omega_{T_5}^\circ$ lie on opposite quadratic level sets of $A_{1234}$**! In particular, on $A_{12345}$, the $5$-cell $\Omega_{T_5}^\circ$ lives entirely inside the **forbidden** quadratic slice $Q_{T_4}^{\mathrm{forb}} = H_{T_4} \setminus Q_{T_4}^{\mathrm{act}}$ of the $4$-cell, and is $100\%$ disjoint from the active $1$-flat $Q_{T_4}^{\mathrm{act}}$ of $\Omega_{T_4}^\circ$.

## Proof Summary

When $\omega_{12}|_{V_{1234}} \equiv 0$, the restriction $\lambda_{12} := \beta_{12}|_{A_{1234} \cap \{\ell_{12}=\varepsilon\}}$ has zero bilinear polarization and is therefore an $\mathbb{F}_2$-affine linear functional, turning every quadratic lock of `S3340`–`S3341` into an affine subspace of codimension $1$ or $2$ in $A_{1234}$. Comparing the universal $m$-cell parity formulas of `S3342` for $T_4$ ($m=4$) and $T_5 = T_4 \cup \{l_5\}$ ($m=5$) shows that adding $l_5$ with $e_5 = e_1 - 1$ increments $m_1$ by $1$ (flipping $\ell_{12}$), whereas adding $l_5$ with $e_5 = e_1 - 2$ preserves $m_1$ and increments $m_2$ by $1$ (flipping $\beta_{12} \oplus \bigoplus_{e_j=e_1-1}\ell_{1j}$), making the active slices of $T_4$ and $T_5$ disjoint on $A_{12345}$.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: needs $+3$ not $+2$; route Thm 4.2 is a different theorem
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: sealed $e_1\ge e_{\mathrm{sh}}+2$ fails, note E1 at $r=0$ (S3688) violates Type (2+2) clause 1; at $+3$ it is S3680, S3681 on isotropic flats.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: neither Statement nor Proof Summary invokes S3348, so it is dropped from `uses`.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 re-pointed to S3750, S3061 to S3926, which hold the four-branch lock and the sibling law.
