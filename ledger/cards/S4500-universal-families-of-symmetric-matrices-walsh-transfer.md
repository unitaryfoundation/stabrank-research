---
id: S4500
aliases: [S4500]
kind: theorem
title: Universal families of 2^n symmetric matrices suffice in the Walsh-modulated full-support transfer
status: refereed
priority: archived
date: 2026-10-31
round: attacks/round39-fullsupport
uses: [S0001, S2322, S4260]
assumes: []
concludes: []
related: [S2321, S4284, S4501, S4502]
proofs: [attacks/round39-fullsupport/L06-note.md]
referees: [attacks/round39-fullsupport/referee-T11.md]
superseded_by:
tags: [walsh-hadamard, full-support, transfer, spread-set, round39]
lean:
statement_sha: 97666133fe27f1ed
---

## Statement

Call a finite multiset $\mathcal F\subseteq\mathrm{Sym}_n(\mathbb F_2)$ universal if $\Pr_{B\in\mathcal F}[Ba=b]=2^{-n}$ for all $a\ne0$ and all $b\in\mathbb F_2^n$. For a basis $\theta_1,\dots,\theta_n$ of $\mathbb F_{2^n}$ over $\mathbb F_2$, the $2^n$ matrices $(B_\lambda)_{jl}=\mathrm{Tr}(\lambda\theta_j\theta_l)$, $\lambda\in\mathbb F_{2^n}$, form a universal family. For every universal $\mathcal F$, every normalized stabilizer state $s$ of support codimension $t_0$ has $\mathbb E_{B\in\mathcal F}2^{t(H^{\otimes n}D_Bs)}=2-2^{t_0-n}$, and every nonzero $\psi:\mathbb F_2^n\to\mathbb C$ has, with $\chi_{\mathrm{fs}}$ and $H_u^{\otimes n}$ as in S4260,
$$\tfrac12\Big(\min_{B\in\mathcal F}\chi_{\mathrm{fs}}(H_u^{\otimes n}D_B\psi)+1\Big)\le\chi(\psi)\le\min_{B\in\mathcal F}\chi_{\mathrm{fs}}(H_u^{\otimes n}D_B\psi).$$

## Description

S4260(1) with the minimum over $2^n$ explicit matrices in place of $2^{\binom{n+1}2}$. Any lower bound on $\chi$ through full support needs to treat only one universal family. With a polynomial basis the family consists of Hankel matrices. Translates of a universal family are universal. A set of $2^n$ symmetric matrices is universal iff its pairwise differences are invertible.

Proof. S2322's conjugation law gives $2^t=\#\{[a,b]\in S(s):Ba=b\}$, and the count over $S(s)$ uses only the law $\Pr[Ba=b]=2^{-n}$. Field family: $(B_\lambda a)_j=\mathrm{Tr}(\lambda\alpha\theta_j)$ with $\alpha=\sum a_l\theta_l\ne0$, injective in $\lambda$ by nondegeneracy of the trace form.

Size: a family with average cost at most $C$ on every Lagrangian has at least $2^n/C$ members, by testing on $S=\mathcal L_{B_1}$. So $2^n$ is the right order.

## Evidence

`attacks/round39-fullsupport/L06-note.md`, Section 1 (Definition 1.1, Proposition 1.2, Theorem 1.3, Remark 1.4). Checks at $n=1,2$ there.

## History

- 2026-10-31 created in round 39 by agent L06.
- 2026-10-31 round 39 referee (`attacks/round39-fullsupport/referee-T11.md`): Correct. Conjugation law rederived; count over $S(s)$ uses only $\Pr[Ba=b]=2^{-n}$; trace form injective; integrality gives $2M-1$. Rechecked at $n=1,2$. |
- 2026-10-31 Round 39 line report, with what failed and why: `attacks/round39-fullsupport/L06-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
