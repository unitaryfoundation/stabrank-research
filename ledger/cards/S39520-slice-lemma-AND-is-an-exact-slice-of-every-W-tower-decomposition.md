---
id: S39520
aliases: [S39520]
kind: lemma
title: slice lemma - one bra <1| per block maps every parity-projected decomposition of W_m^(x)J (x) Psi onto a decomposition of the point indicator on J(m-2) bits, so fs(|0^(J(m-2))>) <= sum_t fs(|0^(c'_t)>)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2303, S4483, S38330, S39220]
assumes: []
concludes: []
related: [S38333, S38251, S39521, S39522, S39524]
proofs: [attacks/round60-skeleton-uncertainty/04-embedding-adversary.md]
referees: [attacks/round60-skeleton-uncertainty/07-referee-04.md]
superseded_by:
tags: [W-tower, uncertainty, AND, full-support, slice, skeleton]
lean:
statement_sha: 5196bd3158aa9306
---

## Statement

Let $m\ge3$, $J\ge1$, let $C_1,\dots,C_J$ be disjoint blocks of $m$ qubits and $R$ a disjoint, possibly empty, set of qubits, $\Psi\ne0$ on $R$, and $W_m^{\otimes J}\otimes\Psi=\sum_{t\in T}c_tt$ with stabilizer states $t$ whose $C_b$-supports consist of odd-weight strings for every $b$. Fix $q_b\in C_b$, a stabilizer state $f$ on $R$ with $\langle f|\Psi\rangle\ne0$ ($f=1$ if $R=\emptyset$), put $\Sigma=\bigotimes_b\langle1|_{q_b}\otimes\langle f|_R$, and let $E^J\subseteq\mathbb F_2^{J(m-1)}$ be the strings of even weight on every $C_b\setminus\{q_b\}$. Then $\sum_tc_t\Sigma t=\langle f|\Psi\rangle\,|0^{J(m-1)}\rangle$, every nonzero $\Sigma t$ is a stabilizer state whose support is an affine flat of codimension $c'_t$ in $E^J$, and
$$\mathrm{fs}(|0^{J(m-2)}\rangle)\ \le\ \sum_{t:\ \Sigma t\ne0}\mathrm{fs}(|0^{c'_t}\rangle).$$
If $R=\emptyset$, then $c'_t$ is at most the codimension of $\mathrm{supp}\,t$ in $O^J$, $O\subseteq\mathbb F_2^m$ the odd strings.

## Description

The point indicator, the hardest instance of the quadratic uncertainty principle, is an exact slice of every skeleton sum. Here $\mathrm{fs}(|0^N\rangle)$ is the $\mathbb Z_4$ full-support rank of S2303(3).

Proof.
- $\langle1|_qW_m=|0^{m-1}\rangle$, which gives the first identity.
- A product of stabilizer bras sends a stabilizer state to $0$ or a stabilizer state. Fixing the bit $q_b$ of an odd string to 1 leaves an even string, so the support lies in $E^J$, an $\mathbb F_2$-space of dimension $J(m-2)$ containing $0$.
- By S4483, a stabilizer function on $E^J$ supported on a flat of codimension $c$ is a combination of $\mathrm{fs}(|0^c\rangle)$ $\mathbb Z_4$-quadratic phases on $E^J$: $\mathbf 1_A=\delta_0\circ L$, the phase extends, and the mod-4 lift of an $\mathbb F_2$-linear substitution keeps the class. Summing gives a decomposition of $\delta_0$ on $E^J\cong\mathbb F_2^{J(m-2)}$.
- Intersecting a flat in $O^J$ with $\{x_{q_b}=1\ \forall b\}$ does not raise its codimension.

Remarks.
- Parity projection is free: $\frac12(I-Z^{\otimes C_b})$ fixes the target and sends each term to $0$ or a stabilizer state.
- With $R\ne\emptyset$ the pairing with $f$ adds at most the twist rank $r_t$ to the codimension (S38330(b)).
- Near-fullness survives: if $q_b\in S_t$, the block contributes codimension $|M_t|-\dim B_t$ (S39220).
- Consequences:
  - $|T|\ge\mathrm{fs}(|0^{J(m-2)}\rangle)/\max_t\mathrm{fs}(|0^{c'_t}\rangle)$.
  - QUP in AND form implies skeleton uncertainty with no loss.
  - $J=1$ is the AND form of S38333(a).
  - An explicit full-phase decomposition of $W_m^{\otimes J}|_{O^J}$ at the Sinha–Lovitz scale ($O((Jm)^2)$ phases) would be a quadratic decomposition of $\delta_0$ on $J(m-2)$ bits, against the best known $7^{\lceil N/6\rceil}$.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.1, §1.5.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/07-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
