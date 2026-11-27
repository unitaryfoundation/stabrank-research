---
id: S39522
aliases: [S39522]
kind: theorem
title: creation sandwich - the full-support rank F_J(m) of W_m^(x)J on the odd domain O^J lies between max(chi(W_m^(x)J), fs(|0^(J(m-2))>)) and 2^J chi(W_m^(x)J) fs(|0^(J(m-2))>); any gain of skeleton uncertainty over the AND bound is a tower-rank lower bound
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2303, S4483, S39520]
assumes: []
concludes: []
related: [S4484, S39521, S39526, S38253, S38018, S0030]
proofs: [attacks/round60-skeleton-uncertainty/04-embedding-adversary.md]
referees: [attacks/round60-skeleton-uncertainty/07-referee-04.md]
superseded_by:
tags: [W-tower, uncertainty, AND, full-support, direct-sum, barrier, skeleton]
lean:
statement_sha: 30d9b65bf8dea39c
---

## Statement

For $m\ge3$ and $J\ge1$ let $O\subseteq\mathbb F_2^m$ be the odd strings and $F_J(m)$ the least number of $\mathbb Z_4$-quadratic phases on the affine space $O^J\subseteq\mathbb F_2^{mJ}$ whose sum is the restriction of $W_m^{\otimes J}$ to $O^J$. Then
$$\max\{\chi(W_m^{\otimes J}),\ \mathrm{fs}(|0^{J(m-2)}\rangle)\}\ \le\ F_J(m)\ \le\ \chi(W_m^{\otimes J})\,\mathrm{fs}(|0^{J(m-1)}\rangle)\ \le\ 2^J\chi(W_m^{\otimes J})\,\mathrm{fs}(|0^{J(m-2)}\rangle).$$

## Description

Proof.
- A $\mathbb Z_4$-quadratic phase on the flat $O^J$ is a stabilizer state on $mJ$ qubits, which gives $\chi\le F_J$.
- S39520 with complete terms ($c'_t=0$) gives $\mathrm{fs}(|0^{J(m-2)}\rangle)\le F_J$.
- Parity-project an optimal decomposition and price each term by S4483 at its codimension in $O^J$, which is at most $J(m-1)$.
- Finally $\mathrm{fs}(|0^{J(m-1)}\rangle)\le\mathrm{fs}(|0^J\rangle)\,\mathrm{fs}(|0^{J(m-2)}\rangle)$ and $\mathrm{fs}(|0^1\rangle)=2$.

Readings. Write $a(N)=\mathrm{fs}(|0^N\rangle)$ and $\rho_J(m)=F_J(m)/a(J(m-2))$ (the creation ratio).
- $\max\{1,\chi/a\}\le\rho_J\le2^J\chi$. The target is the AND point pushed through $J$ W-creation operators: $W_m=(I+\sum_{i<m}X_iX_m)|0^{m-1}1\rangle$. Equivalently, it is the unique function on $O^J$ all of whose $m^J$ slices $\{x_{q_b}=1\ \forall b\}$ are $\delta_0$. This simultaneity is what skeleton sums have and general phase sums lack, and $\rho_J$ is its whole value.
- A lower bound $\rho_J(m)\ge g$ gives $\chi(W_m^{\otimes J})\ge2^{-J}g$. This is S4484's direct-sum barrier on the tower.
- Phase-count skeleton uncertainty $F_J(m)\ge L$ follows from $a(J(m-2))\ge L$ (no loss) or from $\chi(W_m^{\otimes J})\ge L$. It implies only $\chi(W_m^{\otimes J})\,a(J(m-2))\ge2^{-J}L$.
- **Embedding.** With $\chi\le\lceil m/2\rceil^J$, $F_J(m)\le(m+1)^Ja(J(m-2))$. So $F_J(m)\ge cm^e$ at fixed $J$ gives $a(N)\ge c'N^{e-J}$: the embedding of QUP into the skeleton class costs at most one exponent per block. At the exponents the goal needs ($e>2$ at fixed $J$, S38018) it transfers nothing to AND.
- Calibrations:
  - $J=1$ recovers $\mathrm{fs}(W_n)\le\lfloor n/2\rfloor Q(n-1)+(n\bmod2)Q(n)$ from S4483, up to the domain.
  - For $\chi(W_m^{\otimes J})=\lceil m/2\rceil^J$ (product law), $\rho_J\le(m+1)^J$.
  - The middle bound is the cost of an optimal decomposition priced termwise by S4483. It is an upper bound on $F_J(m)$, not its value; whether cancellation across terms beats it is Question S39526.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.3–§1.4.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/07-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
