---
id: S0180
aliases: [S0180]
kind: lemma
title: rank-2 support lemma for unit-supported targets (distinct flats depth 0, same flat depth exactly 2)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100]
related: [S0205, S0105, S0181, S4181]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: [attacks/round29-depth/24-referee-r25-05.md, attacks/round36-referee/referee-N59.md]
superseded_by:
tags: [exact, 2-adic, exchange, rank-2]
statement_sha: a5076df9dbb5a84d
---

## Statement

Let $t$ be a vector with $|t(x)|=1$ on its support $S$ and $S$ not an affine flat, and let $t=c_1\tau_1\mathbf 1_{A_1}+c_2\tau_2\mathbf 1_{A_2}$ with two independent stabilizer states (unnormalised, $\mu_4$-valued Clifford phases). If $A_1\ne A_2$ then $c_1,c_2$ are units and either (N) $A_1\subsetneq A_2$ with $\mathrm{codim}_{A_2}A_1\ge2$ and $S=A_2\setminus A_1$, or (X) $A_1,A_2$ incomparable and $S=A_1\triangle A_2$; in both cases $S$ contains a flat of dimension $\max_j\dim A_j-1$ and $|S|\le2^{m(S)+2}-2$, $m(S)$ the largest dimension of a flat inside $S$. If $A_1=A_2=A$ then $A\supsetneq S$, $\mathbf 1_S$ has degree exactly $2$ as an $\mathbb F_2$-polynomial on $A$, the pair is $\{\tau_1\mathbf 1_A,\tau_1(-1)^{\mathbf 1_S}\mathbf 1_A\}$ up to scalars, and $v_\varpi(c_1)=v_\varpi(c_2)=-2$.

## Description

The unit-support hypothesis is what makes rank-2 depth rigid: on a point covered by one flat the coefficient is a unit; on a point covered by both, a sum of two elements of $\mu_4$ never has modulus $1$, so double-covered points are off the support (case X) or the whole target is a scalar times $\tau_1\mathbf 1_S$ with $(-1)^{\mathbf 1_S}$ a Clifford phase (same flat). Depth $1$ never occurs. Route 01's rigid vector $t_1$ ([[S0105]]) escapes because it carries the non-unit value $i-1$. This is Lemma 1.1 and Lemma 1.2 of the route file; it reconciles [[S0110]] with the six-ray pair spans of [[S0205]].

Scope (referee, round 29 route 24): $t$ and the coefficients live in $\mathbb Q(i)$, as in [[S0100]]. The key step is that $|1+u|=1$ with $|u|=1$ forces $u=e^{\pm2\pi i/3}$, which is not in $\mathbb Q(i)$; so a doubly covered point of a distinct-flat pair carries $0$ (and then $c_2/c_1\in\mu_4$). Over $\mathbb C$ the lemma fails: $\mathbf 1_{A_1}+\omega\mathbf 1_{A_2}$ is unit-supported on $A_1\cup A_2$. A coefficient $c\in\mathbb Q(i)$ with $|c|=1$ is a unit since $v(\bar c)=v(c)$. Case (N) is stated after relabeling ($A_2\subsetneq A_1$ is symmetric).

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` section 1.2.

Referee: `attacks/round29-depth/24-referee-r25-05.md` (section S0180). Random check `uv run --with numpy python scripts/r29_24_rank2.py 3000 5`: 3482 distinct-flat and 228 same-flat unit-supported non-flat combinations on 3 and 4 qubits, shapes and valuations as stated, no violation.

## History

- 2026-10-02 created in round 25 by agent 05.
- 2026-10-10 refereed Correct after fixes by round 29 route 24 (`attacks/round29-depth/24-referee-r25-05.md`): proof re-derived; the route's step "a sum of two $\mu_4$ elements never has modulus 1" assumed $c_2/c_1\in\mu_4$ before it was known and is replaced by the cube-root argument over $\mathbb Q(i)$ (Description). Statement unchanged. Status set to refereed.
- 2026-10-30 Edge S0110 dropped: route 05 Lemmas 1.1 and 1.2 are direct, and S0110 appears only in a remark; see attacks/round36-referee/Y2-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N59.md`): Minor. Step "sum of two $\mu_4$ elements" is false for units like $(3+4i)/5$; repaired by $\zeta_3\notin\mathbb Q(i)$. All clauses re-derived. Needs S0100's $\mathbb Q(i)$ setting, which "units" and $v_\varpi$ presuppose. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
