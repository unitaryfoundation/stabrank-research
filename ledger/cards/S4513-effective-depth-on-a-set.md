---
id: S4513
aliases: [S4513]
kind: proposition
title: Effective depth on a set - independence gives the global depth, cubes force a lower bound, and a rank-versus-depth trade-off
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0100, S4510]
assumes: []
concludes: []
related: [S1481, S2107, S0420, S4374]
proofs: [attacks/round39-fullsupport/L07-note.md]
referees: [attacks/round39-fullsupport/referee-T13.md]
superseded_by:
tags: [full-support, depth, flattening, trade-off, round39]
lean:
statement_sha: fa2113fb3daad277
---

## Statement

Let $\phi_1,\dots,\phi_s$ be phases on $\mathbb F_2^n$, $t$ in their $\mathbb Q(i)$-span, $E\subseteq\mathbb F_2^n$, and $\mathcal D_E=\min\{D\ge0:\varpi^Dt|_E\in\sum_jR\phi_j|_E\}$.

1. If the $\phi_j|_E$ are linearly independent, then $\mathcal D_E$ is the depth of the unique decomposition of $t$.
2. If $C=x_0+\langle v_1,\dots,v_d\rangle\subseteq E$ with $v_i$ independent, and $\Sigma_C(t)=\sum_{w\subseteq[d]}(-1)^{|w|}t(x_0+\sum_{i\in w}v_i)\ne0$, then $\mathcal D_E\ge d-v(\Sigma_C(t))$.
3. If $t$ is $R$-valued, $A+B\subseteq E$ and $d=\mathcal D_E$, then
$$\mathrm{rank}_{\mathbb F_2}\big([t(a\oplus b)]_{a\in A,b\in B}\bmod\varpi\big)\le s\sum_{0\le i\le d/2}\binom ni(d+1-2i)\le s(d+1)\binom n{\le\lfloor d/2\rfloor}.$$

## Description

Clause 3 is the Croot-Lev-Pach inequality with the depth made explicit. For $t=\delta_0$ the left side is $|A|$, so $s(d+1)\binom n{\le\lfloor d/2\rfloor}\ge|A|$. Effective depth at most 3 on $A+A$ for one set of size $n^{3+\epsilon}$ would give $s\ge n^{2+\epsilon}/8$. For a 6-independent $A$ cubes through 0 force only $d\ge2$ (note, Lemma 3.2). The obstruction is clause 1: if the phases are independent on $E$, effective depth is global depth, at least $n$ for $\delta_0$, and S4514 applies. So a bound needs dependence on $E$, and nothing known forces it.

Proof of 3: subadditivity of Smith length on $\varpi^dM_t=\sum_jc_jM_{\phi_j}$, with $H_{\bar S}=\sum_T(-2)^{|T|}a^T(\bar Sb)^T$, so at most $\binom n{\le i}$ exponents are $\le2i$. Proof of 2: after an affine substitution $\Sigma_C(g)=\pm g_{[d]}$ for $g\in L_n$.

Tight: $s=1$, $t=\phi^*$, $d=0$, both sides 1.

## Evidence

`attacks/round39-fullsupport/L07-note.md`, Proposition 3.1, Lemma 3.2, Corollary 3.3.

## History

- 2026-10-31 created in round 39 by agent L07.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T13.md`): Correct. All three clauses proved; Abel summation and generator count in clause 3 checked. Sealed text is fine, but the Description's "depth at most 3" hypothesis can never hold; see the flag. |
- 2026-10-31 Referee `attacks/round39-fullsupport/referee-T13.md` shows clause 3 can never prove more than $s\ge2$, for any depth-$d$ set: its left side is bounded for every decomposition. The clause stays true, and the conditional use in the Description is void.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
