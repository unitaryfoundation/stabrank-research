---
id: S1141
aliases: [S1141]
kind: lemma
title: gadget lemma - if V = V_0 + V_R with V_R supported in a flat R and V_0 off R, then e_min(V,t) >= e_min(V_R, t 1_R)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0373]
related: [S0586, S0543, S0688, S0422]
proofs: [attacks/round29-depth/27-cheap-deep-layers.md]
referees: [attacks/round29-depth/33-referee-27.md]
superseded_by:
tags: [exact, 2-adic, exchange, lemma]
lean:
statement_sha: d71130fd5f1c581c
---

## Statement

Let $R\subseteq\mathbb F_2^n$ be an affine flat and let $V=V_0\oplus V_R\subseteq\mathbb Q(i)^{2^n}$ with $V_0,V_R$ stabilizer-spanned, $\mathrm{supp}\,V_R\subseteq R$ and $\mathrm{supp}\,V_0\cap R=\emptyset$. Then for every $t\in V$, $t\mathbf 1_R\in V_R$ and $e^{\min}(V,t)\ge e^{\min}(V_R,t\mathbf 1_R)$.

## Description

Restriction to $R$ maps every stabilizer ray $u$ of $V$ to $u\mathbf 1_R$, which is the $V_R$-component of $u$ and is $0$ or a stabilizer state (a flat meets a flat in a flat, a Clifford phase restricts to a Clifford phase); hence $L_S(V)\mathbf 1_R\subseteq L_S(V_R)$, and $\varpi^et\in L_S(V)$ forces $\varpi^et\mathbf 1_R\in L_S(V_R)$ (Nakayama form of $e^{\min}$, [[S0101]]). Same mechanism as [[S0586]] (lossless restriction), but with no rank hypothesis: it is a tool for *building* deep spans. Put a deep gadget inside a flat $R$ that meets the target exactly in the gadget's target, keep every other piece off $R$, and the depth survives whatever the other pieces are. Rays of $V$ may meet both $R$ and its complement; only their restriction to $R$ is used. Hypothesis "off $R$" ($\mathrm{supp}\,V_0\cap R=\emptyset$) is needed: "not inside $R$" would not give $t\mathbf 1_R\in V_R$. Compared with [[S0688]] (restriction to an atom-transversal flat, injective, controls the whole lattice), restriction to $R$ here kills $V_0$ and controls only the $R$-part. When $V_0$ itself splits along the same nested affine hyperplanes that cut out $R$, the lattice equality of [[S0543]] applied at each step gives $L_S(V)=\bigoplus L_S(\text{parts})$ and hence equality $e^{\min}(V,t)=\max$ over the parts; for $\mathrm{codim}\,R\ge2$ without such a splitting only $\ge$ is available.

## Evidence

- Route file Section 3, Lemma 3.1. Exact instances: Computed 4.1 there (`scripts/r29_27_glue.py`).

## History

- 2026-10-10 created in round 29 by route 27.
- 2026-10-10 refereed Correct by round 29 route 33 (`attacks/round29-depth/33-referee-27.md`, S1141): hypothesis, mixed rays, Nakayama step (valid for every $t\in V$) re-derived; compared with S0586, S0688, S0543; exact instances recomputed with own code. Description sharpened (equality clause needs $V_0$ to split along the same hyperplanes); `uses` + S0373, `related` + S0688, S0422. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
