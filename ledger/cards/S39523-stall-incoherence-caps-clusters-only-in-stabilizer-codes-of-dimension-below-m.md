---
id: S39523
aliases: [S39523]
kind: lemma
title: clusters at a stall - if a stabilizer code of dimension D contains a term of a decomposition of W_m (x) Psi with more than D units, some unit pair is shared by at most 5 Delta terms of the code; so incoherence caps Sinha-Lovitz clusters only in codes of dimension below m
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S38251]
assumes: []
concludes: []
related: [S2300, S2301, S38016, S38330, S39520]
proofs: [attacks/round60-skeleton-uncertainty/04-embedding-adversary.md]
referees: [attacks/round60-skeleton-uncertainty/07-referee-04.md]
superseded_by:
tags: [W-tower, stall, incoherence, clustering, sinha-lovitz, barrier]
lean:
statement_sha: f2a82138a133c2a6
---

## Statement

In the setting of S38251 (a decomposition $T$ of $W_m\otimes\Psi$, $m\ge3$, $\Delta=|T|-\chi(\Psi)$, $S_t=\{i:e_i\in P_t\}$), let $\mathcal C$ be a stabilizer code on $C\cup R$ of dimension $D$ that contains a term $t_0\in T$ with $|S_{t_0}|>D$. Then there are $j\ne k$ in $S_{t_0}$ such that
$$\bigl|\{t\in T:\ t\in\mathcal C,\ j,k\in S_t\}\bigr|\ \le\ 5\Delta .$$
In particular, if $D<m$, then $\mathcal C$ contains at most $5\Delta$ terms of $T$ that are complete on $C$ ($S_t=C$).

## Description

Proof.
- Let $H$ be the signed stabilizer group of $\mathcal C$, so $|H|=2^n/D$, and $H\subseteq G_t$ with index $D$ for every $t\in\mathcal C$ ($G_t$ the stabilizer group of $t$, $|G_t|=2^n$).
- The $X$-parts on $C$ of $G_{t_0}$ form the direction space of $P_{t_0}$, which contains the even vectors $E_S$ supported on $S=S_{t_0}$. The image $V$ of $H$ therefore has $[E_S:V\cap E_S]\le D$.
- The units of $S$ are congruent modulo $E_S$, so they occupy at most $D<|S|$ classes modulo $V\cap E_S$. Some $e_j+e_k\in V$, i.e. $h=\omega Z^uX^{e_j+e_k}\otimes h_R\in H$.
- For $t\in\mathcal C$ with $j,k\in S_t$, applying $\langle e_k|_C$ to $ht=t$ gives $t_{e_k}=\omega(-1)^{u_k}h_R\,t_{e_j}$, with both slices nonzero. S38251(d) with $Q=h_R$ bounds the number of such terms by $5\Delta$.

Reading (SKETCH): stall incoherence and Sinha–Lovitz clustering barely interact.
- The dichotomy S2300(3) produces clusters of $r$ terms in codes of dimension up to $(2K)^{4r-6}$, with $K\ge\chi(\Psi)\ge m^{4/3}$ in the window.
- The lemma constrains only codes of dimension below $m$ (below the number of units a term carries).
- The factor 2 in the elimination recurrence $b_t=D+2b_{t-r}$ (S2301(1)) comes from the $(I-P)$ part and does not depend on $D$.
- So the stall structure of S38251 does not by itself exclude the cancellations behind the $\sqrt k$ exponent, nor improve their elimination. An improvement must come from the elimination step itself (round 60 line 03).
- Multi-block form: the same argument works block by block for $W_m^{\otimes(j+1)}$ at a stall in every block. It gives no more, since the code dimension is compared with $m$ in each block separately.

## Evidence

`attacks/round60-skeleton-uncertainty/04-embedding-adversary.md` §1.6.

## History

- 2026-11-23 created in round 60 by line 04 (embedding adversary).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/07-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
