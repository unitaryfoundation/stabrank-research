---
id: S40482
aliases: [S40482]
kind: theorem
title: deficit-weighted single-step elimination barrier for arbitrary stabilizer codes including Z-type stabilizers closes open door (b) of S39692
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S39483, S39692]
assumes: []
concludes: []
related: [S4271, S4394, S39404, S39565, S39690]
proofs: [attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md]
referees: [attacks/round62-dicke-beyond-32-25/05-referee-03.md]
superseded_by:
tags: [barrier, block-elimination, quadratic-uncertainty-principle, sparsity, Z-stabilizers, NORM-BASED, round62]
lean:
statement_sha: f2b471ace57f888b
---

## Statement

Let $P$ be an orthogonal projector on functions $\mathbb F_2^n\to\mathbb C$, $f\ne0$ with $u=(I-P)f\ne0$, and $u=\sum_\alpha\lambda_\alpha M_\alpha f$ (finite sum) with $\lambda_\alpha\in\mathbb C$ and linear maps $M_\alpha$ whose ranges lie in stabilizer codes $\mathcal C'_\alpha$ (common $+1$ eigenspaces of abelian groups $G'_\alpha$ of Hermitian signed Paulis without $-I$). For each $\alpha$, let $U'_\alpha=\{u_g:g=\theta X^{u_g}Z^{w_g}\in G'_\alpha\}$, $G'_{\alpha,Z}=G'_\alpha\cap\{\pm Z^w:w\in\mathbb F_2^n\}$, $t_\alpha=\log_2|G'_{\alpha,Z}|$ (so every nonzero vector in $\mathcal C'_\alpha$ is supported on an affine flat of codimension at least $t_\alpha$), and $\sigma_U(f)=\max_x|\mathrm{supp}\,f\cap(x+U)|$ ([[S39483]]). Then
$$\Big(\sum_\alpha|\lambda_\alpha|\,2^{t_\alpha/2}\|M_\alpha f\|\Big)^2\ \ge\ \Big(1-\frac{\|Pf\|^2}{\|f\|^2}\Big)\Big(\min_\alpha\frac{|G'_\alpha|}{\sigma_{U'_\alpha}(f)}\Big)\|u\|^2.$$
In particular, at $f=\delta_x$ and for arbitrary proper stabilizer codes ($\dim\mathcal C'_\alpha\le2^{n-1}$, i.e. $|G'_\alpha|\ge2$, with arbitrary $Z$-type stabilizers allowed), the left side is at least $2(1-\|P\delta_x\|^2)\|u\|^2$, with equality attained at $P=0$, $f=\delta_0$ by pure $Z$-splitting $\delta_0=\frac{I+Z_1}{2}\delta_0+\frac{I-Z_1}{2}\delta_0$.

## Description

NORM-BASED barrier. Closes open door (b) of [[S39692]] and Round 60 referee 09 (`attacks/round60-skeleton-uncertainty/09-referee-03.md` §2(b)). In [[S39692]], pieces landing in codes with $Z$-type stabilizers lost the factor $|G'_{\alpha,Z}|=2^{t_\alpha}$ because $|U'_\alpha|=|G'_\alpha|/2^{t_\alpha}$. In the full-support extent accounting ([[S4271]], [[S4394]](A)), every piece $M_\alpha f\in\mathcal C'_\alpha$ has support codimension at least $t_\alpha$ and carries the deficit weight $2^{t_\alpha/2}$ in its extent bound. Incorporating $2^{t_\alpha/2}$ into the Cauchy–Schwarz proof of [[S39692]] cancels $|G'_{\alpha,Z}|$ exactly, restoring $|G'_\alpha|=2^n/\dim\mathcal C'_\alpha\ge2$ for every proper stabilizer code regardless of $Z$-type content, with exact tightness even for pure $Z$-splitting.

## Evidence

- `attacks/round62-dicke-beyond-32-25/03-beating-n2-extent-leverage-and-tower.md` §1.2 (Theorem 3).

## History

- 2026-11-25 created in round 62 by line 03.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
