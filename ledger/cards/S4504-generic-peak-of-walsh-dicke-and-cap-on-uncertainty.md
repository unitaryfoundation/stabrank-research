---
id: S4504
aliases: [S4504]
kind: theorem
title: Generic F_{B,k} has peak-to-average O(n^(k-1) log), so no uncertainty principle certifies more than O(n^((k-1)/2)) from the peak at the transfer's B
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S2322, S3502, S4260]
assumes: []
concludes: []
related: [S3421, S4502, S4506, S2385, S4260]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T11.md]
superseded_by:
tags: [walsh-hadamard, barrier, uncertainty-principle, generic, round39]
lean:
statement_sha: 22e4360d17b201a8
---

## Statement

For nonzero $g$ on $\mathbb F_2^n$ put $\mathrm{pk}(g)=\|g\|_\infty^2/\mathbb E|g|^2$. Let $2\le k\le n$ and $P_k=4\binom k2\binom{n-2}{k-2}(n\ln2+\ln16)$. Call $\Phi:\mathbb N_{\ge1}\to\mathbb R$ valid if $\mathrm{pk}(g)\le\Phi(s)$ for every $n$ and every nonzero combination $g$ of at most $s$ full-support phases. Then every valid $\Phi$ has $\Phi(s)>s^2/4$; and for every decomposition of $D^n_k$ into $M$ stabilizer states, the set of $B\in\mathrm{Sym}_n(\mathbb F_2)$ with both $\chi_{\mathrm{fs}}(F_{B,k})<4M$ and $\mathrm{pk}(F_{B,k})\le P_k$ has density at least $\frac14$. Consequently, at these $B$ the implication $\mathrm{pk}(F_{B,k})>\Phi(s)\Rightarrow\chi_{\mathrm{fs}}(F_{B,k})>s$ can only be applied with $s<\lceil2\sqrt{P_k}\rceil$.

## Description

Sharpens brief Fact 7 and shows that the obstacle is the peak, not the function $\mathcal B$. The peak inequality gives at such $B$ at most $M\ge\frac14\lceil2\sqrt{P_k}\rceil=O_k(n^{(k-1)/2})$. For $k=2,3,4,5$ the cap is about $0.83\sqrt n$, $1.44n$, $1.44n^{3/2}$, $1.07n^2$. So for $k\le5$ no uncertainty principle, even with $Q(n)=2^{n/2}$, gets $n^{2+\epsilon}$ from the peak at the $B$ the transfer supplies.

Proof. $\delta_0=\frac12(1-(-1)^{(1+y_1)(1+y_2)})$ on $\mathbb F_2^2$, so $\delta_0$ on $\mathbb F_2^{2r}$ has $2^r$ phases and $\mathrm{pk}=4^r$. For the peak, fix the diagonal of $B$ and $y$: $F_{B,k}(y)$ is a sum of $\binom nk$ unit terms, each a nonempty product of independent signs $(-1)^{B_e}$, and a flip of one sign changes the value by at most $2\binom{n-2}{k-2}$. McDiarmid's bounded-differences inequality for real and imaginary parts and a union over $2^n$ points give failure probability at most $\frac14$. S2322 and Markov give $\Pr[\chi_{\mathrm{fs}}\ge4M]<\frac12$.

A sum of $n$ orthonormal phases normalised at $0$ has $\mathrm{pk}=n$, so at $k=2$ the peak does not separate generic $F_{B,2}$ from $\mathrm{fs}=O(n)$. Expected but unproved: $\mathrm{pk}=O_k(n)$ for generic $B$ at every $k$.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 4 (Definition 4.1, Lemma 4.2, Theorem 4.3). McDiarmid's inequality is quoted from the literature.

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T11.md`): Minor. McDiarmid constants, union bound, density $\frac14$ and $P_k$ all exact. $\Phi(s)>s^2/4$ needs $s\ge1$: $\mathcal B_{\mathrm{DP}}(0)=0$. Read $\mathbb N\ge1$. `uses` needs S4260. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
