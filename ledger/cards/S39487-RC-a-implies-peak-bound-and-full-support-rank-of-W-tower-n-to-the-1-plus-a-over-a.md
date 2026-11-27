---
id: S39487
aliases: [S39487]
kind: theorem
title: reduction - RC_a (S39486) for one minimal list gives log2 of the peak ratio at most ((1 + C 2^a) 2^a + 2) s^(a/(1+a)) L^(1/(1+a)) + log2(s+1), hence fs(W_m^(x)J) >= n^((1+a)/a - o(1)) for J <= m^o(1)
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S0004, S2300, S4394, S39480]
assumes: []
concludes: []
related: [S2301, S2302, S2303, S3421, S39483, S39485, S39486]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [reduction, quadratic-uncertainty-principle, W-tower, full-support, round60]
lean:
statement_sha: 464811db16dca1b1
---

## Statement

Let $f:\mathbb F_2^n\to\mathbb C$ be nonzero, $s=\mathrm{fs}(f)$, $L=\log_2(2s)$, $0<a<1$, $C>0$, and suppose some list $\mathcal L_0$ of $s$ full-support $\mathbb Z_4$-quadratic phase states whose span contains $f$ has the property of S39486 with constants $a$, $C$ (every cluster $I$ of its $a$-run tree has hull dimension at most $(2s)^{C|I|^a}$). Then
$$\log_2\frac{\|f\|_\infty^2}{\mathbb E_x|f(x)|^2}\ \le\ \big((1+C2^a)2^a+2\big)\,s^{\frac a{1+a}}L^{\frac1{1+a}}+\log_2(s+1).$$
In particular, if the hypothesis of S39486 holds for $f=1_{E^J}$ on $n=mJ$ bits, then
$$\mathrm{fs}(W_m^{\otimes J})\ \ge\ \Big(\frac{J(m-\log_2m)-\log_2(s+1)}{\big((1+C2^a)2^a+2\big)L^{1/(1+a)}}\Big)^{\frac{1+a}a},$$
which is $n^{(1+a)/a-o(1)}$ when $J\le m^{o(1)}$.

## Description

Reduction from the rich-cluster hypothesis S39486 to a quadratic uncertainty principle with exponent $\gamma=\frac a{1+a}<\frac12$ for the W-tower target. Proof: run the induction of S4394(A) (Clifford/deficit form of the Sinha-Lovitz recursion, step $D+4b$) along the $a$-run tree of $\mathcal L_0$, with the merged-code bound $(2s)^{2(q-1)}$ replaced by $(2s)^{Cq^a}$ and the terminal bound by $2s\,(2s)^{Cr^a}$ (the terminal estimate of S2300(3) uses only the pairwise separation of the final clusters and $\sum_jd_j$). Stop clusters have size $q\le2r-2$, so the bound $M$ of S39480 satisfies $\log_2M\le(1+C2^a)r^aL$; apply S39480(ii) with $\rho=4$. For $f=1_{E^J}$: $\|f\|_\infty=1$ and $\mathbb E|f|^2=m^J2^{-n}$, so the left side is $J(m-\log_2m)$.

What it does not give: a bound on $\chi(W_m^{\otimes J})$ or on a stalled decomposition. That needs the conversion of a decomposition into a full-support list with controlled count (round 60 line 02) and the height lemma S38018 or the reductions of line 01. With a conversion of cost $K_{\rm eff}\le K\cdot2^{t_0}$ and $2^{t_0}\le n^{(1+a)/a-2-\epsilon}$, it would give $\chi(W_m^{\otimes J})\ge n^{2+\epsilon-o(1)}$; not claimed here.

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.8 (Theorem G).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); one-sided assumes/concludes moved to related: S39486; refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
