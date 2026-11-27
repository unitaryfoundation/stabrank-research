---
id: S39447
aliases: [S39447]
kind: proposition
title: barrier for SBP_a - refereed stall facts (first moments of missing units, entanglement lower bounds) allow hull-type missing units of linear size in every block and spread small-support terms, which make the single-block price Q(eta m) resp. Q(m-2)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S38251, S39220, S39443]
assumes: []
concludes: []
related: [S38252, S39222, S39444, S39446]
proofs: [attacks/round60-skeleton-uncertainty/02-full-support-reduction.md]
referees: [attacks/round60-skeleton-uncertainty/08-referee-02.md]
superseded_by:
tags: [barrier, W-tower, stall, full-support, price, round60]
lean:
statement_sha: 80206fcca0ea6778
---

## Statement

In the notation of S39443 ($O$ odd strings of a block $C$ of $m\ge4$ qubits, $\Gamma_u$, $\sigma_t$):
(a) If $P_t=(\mathbb F_2^{S})\cap O$ with $|C\setminus S|=h\le m/2$ (hull type, $B_t=0$ in S39220), then $\sigma_t=(1-\frac hm)Q(h)$.
(b) Let $T$ span $W_m^{\otimes(j+1)}$ with every term hull type with exactly $h$ missing units in every block. Then S38251(a) holds in every block iff $h|T|\le m(|T|-\chi(W_m^{\otimes j}))$, and then S38251(e) holds at $\eta=h/m$ for all terms.
(c) If $c_1N^A\le Q(N)\le C_1N^A$ for all $N\ge1$, then for such $T$ every block has mean price $(1-\frac hm)Q(h)\ge\frac12c_1h^A$, and the bound $|T|\ge Q(m-2)/(2\cdot\text{mean price})$ that S39443 yields is at most $\frac{Q(m-2)}{2(1-h/m)Q(h)}\le\frac{C_1}{c_1}(m/h)^A$.
(d) If $m$ is even and $P_t=\{e_1,\mathbf 1-e_1\}$, then $\sigma_t=Q(m-2)$.

## Description

What a proof of SBP$_a$ (S39444) must supply beyond the refereed stall facts. Those facts bound missing units in the mean (S38251(a); S39222(a) is a consequence) and entanglement from below (S38252), and twists may be $Z$-type, so they do not constrain block marginals further. (b) shows they allow every term to miss a fraction $\eta<\Delta/|T|<\delta$ of units hull-type in every block; by (c), in the polynomial-$Q$ regime this makes the single-block bound certify only a constant $\approx\eta^{-A}$, and SBP$_a$ would need $a\ge A-O(\log(1/\eta)/\log m)$, which the reduction S39446 cannot use. (d) shows one spread small-support term pays the whole bound by itself; S38251(e) allows up to $17\Delta/\eta$ terms that are not near-full, so the stall facts do not exclude it, while SBP$_a$ allows at most $|T|m^a/Q(m-2)$ of them.

Proof. (a) For $u\in S$, $P_t\cap\Gamma_u$ is the odd part of $\mathbb F_2^S$ with $x_u=1$, of dimension $m-h-2$ in $\Gamma_u$ of dimension $m-2$; for $u\notin S$ it is empty. (b) $\sum_t\mu_{t,b}=h|T|$; S38251(e) is the statement $n_t\ge(1-\eta)m$. (c) (a) and the bounds on $Q$. (d) $\Gamma_1\cap P_t=\{e_1\}$ and $\Gamma_u\cap P_t=\{\mathbf 1-e_1\}$ for $u\ne1$, each of codimension $m-2$.

## Evidence

`attacks/round60-skeleton-uncertainty/02-full-support-reduction.md`, Claim 7.

## History

- 2026-11-23 created in round 60 by line 02.
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
