---
id: S4020
aliases: [S4020]
kind: theorem
title: Deep 4-cell Phi_T with corrected constants and degree 6 or 5 dichotomy on hull subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4019]
assumes: []
concludes: []
related: [S3203, S3383]
proofs: [attacks/round35-repair/W2-L-note.md#s4020]
referees: [attacks/round36-referee/referee-N22.md]
superseded_by:
tags: [round35, deep-4-cell, phase-locking, degree-collapse, layer-cell-hull]
lean:
statement_sha: 8390de6bbd210114
---

## Statement

In the setting of [[S4019]], let $x_0\in\Omega_T^\circ$. Put $\delta:=e_1-e_3$, $\delta_4:=e_1-e_4$, and define on $A_T$
$$\Phi_T:=\begin{cases}\tilde q_{12}\oplus\mathbf 1_{\delta=1}\tilde\lambda_{13}\oplus\mathbf 1_{\delta\ge3}\oplus\mathbf 1_{\delta_4=2}&\text{type I,}\\1\oplus\tilde q_{12}\oplus\mathbf 1_{\delta=1}(\tilde\lambda_{13}\oplus\tilde\lambda_{14})&\text{type II,}\\\tilde q_{12}\oplus\tilde q_{13}\oplus\tilde q_{14}&\text{type III.}\end{cases}$$
Then $\Phi_T(y)=0$ at every $y\in F_*(T)$ with $g_T^H(y)=0$ (in type III with $e=1$ there is no such $y$, by [[S4019]]). Consequently, for every affine flat $F$ with $x_0\in F\subseteq F_*(T)$, exactly one of the following holds.

- **(A)** $\Phi_T|_F\not\equiv0$, and $\mathrm{supp}_F(\Phi_T)\subseteq\mathrm{supp}_F(g_T^H)$ has at least $2^{\dim F-2}$ points.
- **(B)** $\Phi_T|_F\equiv0$, and $\overline{\tau_{l_1}}g_T^H|_F$ is a function of at most two affine bits and two quadratic bits, so every function of it has $\mathbb F_2$-degree at most $6$ on $F$. In types I and II with $\delta\ge2$ it is a function of one affine bit and two quadratic bits, so the degree is at most $5$.

## Description

Corrected form of route 46 Theorem 4.2(2). The bits in (B) are $(\tilde\lambda_{13},\tilde\lambda_{14},\tilde q_{13},\tilde q_{14})$ in types I, II and $(\tilde\lambda_{12},\tilde\lambda_{13},\tilde q_{12},\tilde q_{13})$ in type III. At $\delta\ge2$ a second linear lock holds on $F_*(T)$: $\tilde\lambda_{13}$ is constant in type I, $\tilde\lambda_{13}\oplus\tilde\lambda_{14}$ in type II.

Constants. The route's displayed $\Phi_T$ omits $\mathbf 1_{\delta_4=2}$ in type I (its proof adds it) and has the wrong constant in type II at $\delta\le2$ (its proof line has $1\oplus\tilde q_{12}\oplus\dots$). This changes only (A), never the degree count. So the proof pointer is the note.

What was wrong with S3203 clause 2. The sealed $\Phi_T$ differs from the true one in all three types. In type $2+1+1$ the constant $\mathbf 1_{e_1-e_3\ge2}$ fails at $e=(4,4,2,1)$: $\Phi_T\equiv1$ while $g_T^H$ has zeros on E1 of R19. In type $2+2$ the sealed $\Phi_T=\tilde\lambda_{34}\oplus\mathbf 1_{\delta=1}$ is linear, so Branch B removes no quadratic bit and "at most two quadratic bits" does not follow. In type $4+0$ the added term does not vanish on zeros ($(1,1,-1,-1)$, $(1,i,-1,-i)$). "Pair sum valuation $e_1-1$" is wrong.

Branch B of this card is what S3383(4) needs, and it supplies the "$\le5$" which that card transferred without argument.

## Evidence

- `attacks/round35-repair/W2-L-note.md`, sections 0 and S4020.
- Route 46, proof of Theorem 4.2(2).
- `attacks/round35-repair/referee-R19.md`, S3203.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3203 clause 2.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N22.md`): Correct. All constants of $\Phi_T$ recomputed by case, with small numeric checks; (B) bits verified; the second linear lock at $\delta\ge2$ re-derived, giving degree 5. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
