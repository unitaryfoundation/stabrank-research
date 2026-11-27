---
id: S4494
aliases: [S4494]
kind: theorem
title: code-term QUP - sums of t stabilizer-code vectors obey the dynamic bound with d^(2r-2) (2K)^(4r-6), hence K classes of spectral rank l need n < 4 sqrt(K(l + 2 log2(2K))) + 2l + 2 log2(2K) + 1
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2300, S4490]
assumes: []
concludes: []
related: [S4271, S4394, S4391, S2384, S4498, S4499]
proofs: [attacks/round39-fullsupport/L05-note.md]
referees: [attacks/round39-fullsupport/referee-T09.md]
superseded_by:
tags: [quadratic-uncertainty-principle, full-support, trade-off, stabilizer-codes, round39]
lean:
statement_sha: 4576443da228d158
---

## Statement

For a stabilizer code $\mathcal C$ with signed stabilizer group $H$ put $\tau(\mathcal C)=\log_2|H\cap\mathcal Z|$, $\mathcal Z$ the signed diagonal Paulis. For a vector $v$ put $\mathrm{pk}(v)=\max_x|\langle x|v\rangle|$.

1. Let $d\ge1$, $\tau\ge0$, and integers $r\ge2$, $K\ge1$, $0\le t\le K$. If $v=\sum_{i\le t}v_i$ with $v_i\in\mathcal C_i$, $\dim\mathcal C_i\le d$, $\tau(\mathcal C_i)\le\tau$, then
$$2^n\mathrm{pk}(v)^2\le2^\tau\,d^{2r-2}(2K)^{4r-6}\,\frac{4^{\lfloor t/r\rfloor+1}-1}3\,\|v\|^2.$$

2. Let $\delta_0=\sum_{\beta\le K}f_\beta$ on $\mathbb F_2^n$, where each $f_\beta$ is a full-support phase $\psi_\beta$ times a function with Walsh support in a subspace of dimension at most $\ell$, and let $L_K=\log_2(2K)$. Then for every integer $r\ge2$,
$$n<(2r-2)\ell+(4r-6)L_K+2\lfloor K/r\rfloor+1,$$
and consequently
$$n<4\sqrt{K(\ell+2L_K)}+2\ell+2L_K+1.$$

## Description

Item (b) of the line: a trade-off between classes and spectrum. In clause 2 the second factor of each term is an arbitrary function of $\ell$ linear forms, so one group can hold up to $2^\ell$ characters. If $\ell\le n/4$ and $L_K\le n/16$ then $K(\ell+2L_K)>(3n/8-1)^2/16$. So the QUP bound is a bound on the number of classes whenever the within-class spectra have small rank: $K\gtrsim n^2/(\ell+\log K)$, although the number of terms may be near $K2^\ell$. The earlier elementary bound in [[S4498]] gives only $K\gtrsim n/\ell$.

Proof of 1: the induction of S4271 and S4394(A) with code terms in place of states. Merge codes at threshold $(2K)^{-1}$ with [[S2300]](2), stopping at the first cluster of size at least $r$; a cluster of size $q$ has dimension at most $d^q(2K)^{2(q-1)}$, and merging does not raise $\tau$. Terminal case: near-orthogonality, and $\langle x|P|x\rangle\le2^\tau\dim\mathcal C\,2^{-n}$. Stop case with code group $H$, projector $P$: $I-P=\frac2{|H|}\sum_{h\in H}Q_h$ with $Q_h=(I-h)/2$, and $\frac1{|H|}\sum_h\|Q_hw\|^2=\frac12\|w\|^2$ for $w=(I-P)v$. Each $Q_h$ kills the cluster, and maps a code into a code of no larger dimension with $\tau$ raised by at most 1. Hence the step $D+4b$. Clause 2: $\psi_\beta\cdot\mathrm{span}\{\chi_u:u\in L\}$ is a stabilizer code with group $\{h_v:v\in L^\perp\}$, $\tau=0$; take $d=2^\ell$, $t=K$. The closed form uses $r=\max(2,\lceil\sqrt{2K/\Theta}\rceil)$, $\Theta=2\ell+4L_K$.

Grouping: a class of $\sigma_\beta$ terms splits into $\lceil\sigma_\beta/(\ell+1)\rceil$ groups of spectral rank at most $\ell$.

Where it stops: $\sigma$ generic characters have spectral rank $\sigma-1$ and their code has dimension $2^{\sigma-1}$. With $\ell\approx\sigma$ one recovers only $K\sigma\gtrsim n^2$. So this gives no $s\ge n^{2+\epsilon}$. The factor $2$ before $\ell$ in the last bound comes from $d^{2r-2}$; the truth at $K=1$ is $n\le\ell$.

Tests: $\ell=0$ is the QUP in the number of terms with constant $4\sqrt2$. $n=1$, $K=\ell=1$, $r=2$: $1<5$.

## Evidence

`attacks/round39-fullsupport/L05-note.md`, Section 8 (Lemma 8.4, Theorem 8.5, Corollary 8.6).

## History

- 2026-10-31 created in round 39 by agent L05.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T09.md`): Correct. Lemma 8.4 cases, terminal and stop cases, $1+4c_{t-r}=c_t$, $\tau$ bookkeeping and the code of clause 2 rederived; the choice of $r$ gives the closed form exactly. One `uses` addition: S4490. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
