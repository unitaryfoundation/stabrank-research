---
id: S1344
aliases: [S1344]
kind: theorem
title: per-piece 2-adic closure for any unit-valued target - rk_j(S) <= sum_l D_j(min(d_l, a - 1 + ceil((j/2)(3 + delta_l))))
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S1120, S4170]
related: [S0620, S0065, S1345]
proofs: [attacks/round29-depth/37-orthogonal-targets.md]
referees: [attacks/round29-depth/40-referee-37.md]
superseded_by:
tags: [exact, 2-adic, closure, targets, round29]
lean:
statement_sha: 93dc0bc0dd9514b2
---

## Statement

Let $f\in\mathbb Q(i)^{\mathbb F_2^n}$ have support $S$ with $v_\varpi(f(y))=0$ for every $y\in S$ ($\varpi=1+i$), let $a=\lceil\log_2|S|\rceil$, $j\ge2$, $\mathrm{rk}_j(S)$ the dimension of the space of restrictions to $S$ of $\mathbb F_2$-polynomials of degree $\le j$, and $D_j(d)=\sum_{i\le j}\binom di$. For every exact decomposition $f=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$ ($b_l\in\mathbb Q(i)^\times$, $\tau_l$ Clifford phases, $A_l$ flats of dimension $d_l$, $\delta_l=\max(0,-v_\varpi(b_l))$):
$$\mathrm{rk}_j(S)\ \le\ \sum_{l\le M}D_j\big(\min(d_l,\ a-1+\lceil\tfrac j2(3+\delta_l)\rceil)\big).$$

## Description

The proof of [[S1120]] (round 24 Thm 4.2, [[S0052]]) with its two Dicke-specific steps generalised. Isolation: for $y\in S$ some $\le a$ affine forms, each $1$ at $y$, have a product vanishing on $S\setminus\{y\}$ (a random form with value $1$ at $y$ kills each other point with probability $1/2$). Counting: the pairing argument shows that every degree-$\le j$ polynomial vanishing on the union $U$ of the exempt pieces vanishes on $S$ (the left side of the pairing is the unit $f(y)$, every non-exempt piece contributes valuation $\ge1$ by 04 Lemma 4.1, which never uses $S$), so $P_j|_S$ is a quotient of $P_j/\{p:p|_U=0\}$, whose dimension is $\le\sum_{\rm exempt}D_j(d_l)$. At $S=\Lambda_k$, $j=k$, $\mathrm{rk}_k=\binom nk$ and this is S1120. The exempt set is $X=\{l:d_l+\frac j2v(b_l)<a+\frac{3j}2\}$, exactly as in S1120 with $k\to j$; isolation needs only $|S|\le2^a$, and the left side of the pairing needs only that $f(y)$ is a $\varpi$-adic unit. Route 37 labelled this `stated` pending a re-run of the S1120 proof with $\Lambda_k\to S$; route 40 did that re-run (all steps, including 04 Lemma 4.1, which concerns one flat and one phase and never sees the target) and found it complete. Consequences in [[S1345]]: the layer is optimal for this bound, and full-support targets get nothing.

## Evidence

`attacks/round29-depth/37-orthogonal-targets.md` section 2, Proposition 2.1.

## History

- 2026-10-10 created in round 29 by route 37.
- 2026-10-10 refereed Correct by round 29 route 40 (`attacks/round29-depth/40-referee-37.md` section S1344): the proof of 04 Thm 4.2 / S1120 re-run with $\Lambda_k\to S$, $k\to j$ (isolation for any $S$ with $|S|\le2^a$; pairing with $p_1p_2$; non-exempt valuation $\ge1$ by 04 Lemma 4.1; restriction $P_j|_S$ factors through $P_j|_U$; cap from the exemption inequality). Route 37's Sketch label was overcautious: the argument is complete. `proofs` added; status set to refereed (from `stated`).
- 2026-10-30 $j\ge2$: only S4170(1) enters, through the rerun pairing; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
