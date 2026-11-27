---
id: S0625
aliases: [S0625]
kind: theorem
title: (W) at layer k - one threshold T <= n^(1-2/k-eps'), one rank-attaining decomposition with off-U depth <= (2/k)(T+1-a_N)-3, implies chi(D^n_k) >= n^(2+eps), eps < k eps'
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0041, S0100, S0101, S0621, S4234]
assumes: [S0624]
concludes: [S0622]
related: [S0111, S0112, S0357, S0623]
proofs: [attacks/round29-depth/01-general-k.md]
referees: [attacks/round29-depth/09-referee-01.md]
superseded_by:
tags: [exact, 2-adic, exchange, reduction, general-k]
lean:
statement_sha: 5ebf8c21a9286fe8
---

## Statement

Fix $k\ge3$ and $0<\epsilon'<1-\frac2k$. Suppose $(\mathrm W_k)$: for all large $n$ there are an integer $T\le n^{1-2/k-\epsilon'}$ and a rank-attaining decomposition $B$ of $\mathbf 1_{\Lambda_k}$ whose off-$U_B$ system (route 10 Def 10.0) has a solution of depth $e^\ast_T(B)\le\frac2k(T+1-a_N)-3$. Then $\chi(D^n_k)\ge n^{2+\epsilon}$ for every $\epsilon<k\epsilon'$ and all large $n$. Sufficient for $(\mathrm W_k)$: $e^{\min}(\mathbf 1_{\Lambda_k})\le\frac1kn^{1-2/k-\epsilon'}$ for all large $n$; in particular [[S0624]] (with $\epsilon'=\frac12\min(\delta,1-\frac2k)$) implies [[S0622]].

## Description

General-$k$ form of [[S0111]] (which is $k=5$, range $n^{3/5-\epsilon'}$, factor $\frac25$). Proof: if $\chi(D^n_k)<n^{2+\epsilon}$ at a large $n$, the count of [[S0621]] gives $MD_k(T)<\binom nk$, so route 10's Cor 10.2 (general $k$; [[S0054]]'s proof) leaves a deep layer point, while Lemma 10.0(b) bounds $\nu_T(y)\le e^\ast_T(B)$ at every layer point off $U$. Sufficiency: $e^\ast_T(B)\le e_H(B,T)\le e(B,t)=e^{\min}(V,t)$ for a lattice-maximal basis $B$ ([[S0101]]) of a rank-attaining span attaining $e^{\min}(t)$, and $\frac1kn^{1-2/k-\epsilon'}\le\frac2k(T+1-a_N)-3$ at $T=\lfloor n^{1-2/k-\epsilon'}\rfloor$ for large $n$; and $n^{1-2/k-\delta}\le\frac1kn^{1-2/k-\epsilon'}$ for large $n$ since $\epsilon'<\delta$. The goal follows through [[S0623]].

## Evidence

`attacks/round29-depth/01-general-k.md` §3, Proposition 3.2; audit of Lemma 10.0, Thm 10.1, Cor 10.2 in §1.

## History

- 2026-10-10 created in round 29 by route 01.
- 2026-10-10 refereed Correct by round 29 route 09 (`attacks/round29-depth/09-referee-01.md` §2, §5: Lemma 10.0(b) (odd denominators cleared by a unit), Thm 10.1(1) and Cor 10.2 re-derived at general $k$; the choice $\epsilon'=\frac12\min(\delta,1-\frac2k)$ satisfies $0<\epsilon'<\min(\delta,1-\frac2k)$). Status set to refereed.
- 2026-10-31 Takes Lemma 10.0(b) and Cor 10.2 at general $k$, S4234 clauses 1 and 3; attacks/round36-referee/Y7-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
