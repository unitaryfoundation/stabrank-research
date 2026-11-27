---
id: S40131
aliases: [S40131]
kind: proposition
title: the certificate barriers S4455, S4476, S4517 are target-free - stabilizer certificates, Pauli elimination and Gauss covers prove at most order m^2 for fs(W_m) and fs_U(W_m), so they cannot prove FSW or GAIN
status: refereed
priority: archived
date: 2026-11-23
round: attacks/round61-gain
uses: [S4455, S4476, S4517, S39941, S39601]
assumes: []
concludes: []
related: [S39600, S39942, S39944, S4518, S2303]
proofs: [attacks/round61-gain/06-referee-02.md]
referees: [attacks/round61-gain/09-referee-referee-cards.md]
superseded_by:
tags: [full-support, W-state, barrier, certificate, round61]
lean:
statement_sha: 97bd471a3a6d2e64
---

## Statement

Let $m\ge1$, let $f$ be any function on $\mathbb F_2^m$ (for example $W_m$), and let $U\subseteq\mathbb F_2^m$. Call a list $\Phi$ of phases *certified against $f$ on $U$* by a functional $\mu$ if $\mu$ is supported in $U$, $\mu(\phi)=0$ for all $\phi\in\Phi$, and $\mu(f)\ne0$. Then:
(a) Some list of at most $1.28(\frac{m^2}2+\frac32m+2)+1$ phases is certified against no $f$, on no $U$, by any stabilizer state.
(b) If commuting signed Paulis $P_1,\dots,P_k$ with $\Pi=\prod_l\frac{1-P_l}2$ satisfy $\Pi\phi=0$ for all $\phi\in\Phi$ and $\Pi f\ne0$, then $\Phi$ is certified against $f$ on $\mathbb F_2^m$ by a stabilizer state of the form $\Pi\delta_x$ with $f(x)\ne0$.
(c) For $\rho\in\mathcal P_m$ (notation of [[S4476]]), the condition "$\sum_xf(x)\rho(x)\ne0$ and $\sum_x\rho(x)\phi(x)=0$ for all $\phi\in\Phi$" fails for every $\rho$ when $\Phi$ is a Gauss cover. Gauss covers of size $\lceil1.32(\binom m2+2m)\rceil+1$ exist.
(d) Consequently, a proof of $\mathrm{fs}(W_m)>s$ or $\mathrm{fs}_U(W_m)>s$ that exhibits, for every $s$-list, a stabilizer certificate, a Pauli eliminator as in (b), or a phase $\rho$ as in (c), has $s<0.66m^2+O(m)$. Such proofs cannot prove FSW ([[S39600]]), nor GAIN$_\eta$ for any $\eta>0$, both of which require $\mathrm{fs}(W_m)\ge m^{2+\eta}/(288\log_2m+O(1))$ ([[S39601]](e)).

## Description

Proof.
- (a) is [[S4517]] with $\mathcal T$ the inner products with all stabilizer states. Its list has no stabilizer state orthogonal to all its members, so no certificate exists for any target and any support. The hitting probability $p>0.419$ depends only on $\psi$: a uniform phase restricted to $\mathrm{supp}\,\psi$ and divided by $\psi$ is a uniform phase there.
- (b): $\Pi$ is a self-adjoint projector, and $0\ne\|\Pi f\|^2=\sum_x\overline{f(x)}\langle\Pi\delta_x,\Pi f\rangle$. So some $x$ with $f(x)\ne0$ has $\langle\Pi\delta_x,f\rangle\ne0$. Then $\Pi\delta_x$ is a nonzero stabilizer state, and $\langle\Pi\delta_x,\phi\rangle=\langle\delta_x,\Pi\phi\rangle=0$. Hence the Pauli-elimination clause of [[S4455]] reduces to (a) for every target, including $W_m$, for which $\Pi W_m$ itself is not a stabilizer state.
- (c): applying $\sum_x\rho(x)\cdot$ to $f=\sum_lc_l\phi_l$ gives $\sum_xf\rho=\sum_lc_lG(\rho\phi_l)$. A Gauss cover hits every $\rho$. The size bound is S4476's random cover.
- (d): (a) gives about $0.64m^2$, (b) reduces to (a), and (c) gives about $0.66m^2$. S4455's own threshold, $\frac23m^2+2m+3$, is target-free by the same union bound.

Meaning. Round 39's certificate barriers for $Q(n)$ are not specific to the point: their bad lists are annihilated by no functional of the class. So they cap every target at the same order, and for $W_m$ the cap $\approx0.66m^2$ is below every superquadratic goal. A proof of FSW or GAIN must:
- use certificate families of size $2^{\omega(m^2)}$, such as sums of $\ge m^\epsilon$ phases (S4517 Description), or
- use the hypothesis $W_m\in\mathrm{span}\,\Phi$, or
- be relative, a reduction comparing $\mathrm{fs}(W_m)$ with $Q$, rather than certifying an absolute number.

This answers the question line 02 left unchecked (report `02-direct-sum.md` §2). Read sets play no role here: restricting the support of $\mu$ to $U$ only shrinks the class.

## Evidence

`attacks/round61-gain/06-referee-02.md` §1.7.

## History

- 2026-11-23 created in round 61 by referee 06 (of line 02).
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`); refereed by attacks/round61-gain/09-referee-referee-cards.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
