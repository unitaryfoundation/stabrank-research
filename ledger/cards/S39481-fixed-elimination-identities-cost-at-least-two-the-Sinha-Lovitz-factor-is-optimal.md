---
id: S39481
aliases: [S39481]
kind: theorem
title: fixed elimination identities cost at least 2 - any identity I - P = sum lambda_a W_a Pi_a with Pi_a projectors of rank at most R killing the code has Haar-average cost at least sqrt(d/(R+1)), so Pauli postselection identities have worst-case factor at least 2(1-2^(-h))/(1+2^(1-N)) and the Sinha-Lovitz factor 2 is optimal
status: refereed
priority: normal
date: 2026-11-23
round: attacks/round60-skeleton-uncertainty
uses: [S0001, S2301]
assumes: []
concludes: []
related: [S2300, S2302, S4394, S4455, S39480, S39482, S39483]
proofs: [attacks/round60-skeleton-uncertainty/03-structured-elimination.md]
referees: [attacks/round60-skeleton-uncertainty/09-referee-03.md]
superseded_by:
tags: [barrier, block-elimination, Pauli-postselection, sinha-lovitz, round60]
lean:
statement_sha: 5b122c603ed4ff14
---

## Statement

Let $H$ be an abelian group of commuting Hermitian signed Paulis on $N$ qubits not containing $-I$, $|H|=2^h\ge2$, $P=\mathbb E_{g\in H}g$, $Y=\mathrm{range}(I-P)$, $d=\dim Y=2^N(1-2^{-h})$, $Q_g=\frac12(I-g)$.

(a) Suppose $I-P=\sum_{\alpha}\lambda_\alpha W_\alpha\Pi_\alpha$ (finite sum) with $\lambda_\alpha\in\mathbb C$, $\Pi_\alpha$ orthogonal projectors with $\Pi_\alpha P=0$ and $\mathrm{rank}\,\Pi_\alpha\le R$, and $W_\alpha$ isometric on $\mathrm{range}\,\Pi_\alpha$. Then for $u$ uniform on the unit sphere of $Y$,
$$\mathbb E_u\sum_\alpha|\lambda_\alpha|\,\|W_\alpha\Pi_\alpha u\|\ \ge\ \sqrt{d/(R+1)},$$
so some unit $u\in Y$ has $\big(\sum_\alpha|\lambda_\alpha|\|W_\alpha\Pi_\alpha u\|\big)^2\ge d/(R+1)$. If every $\Pi_\alpha$ is a stabilizer code projector other than $I$, this is $\ge2(1-2^{-h})/(1+2^{1-N})$.

(b) For the identity $I-P=\frac2{|H|}\sum_{g\in H}Q_g$, the cost $\rho(u)=(2\,\mathbb E_g\|Q_gu\|)^2/\|u\|^2$ satisfies $\rho(u)\le2$ for all $0\ne u\in Y$, and $\rho((I-P)s)=2(1-2^{-h})$ for every normalized stabilizer state $s$ such that $\pm g$ is not in the stabilizer group of $s$ for any $g\in H\setminus\{I\}$.

## Description

Barrier for the "cheap step" lever of S39480: the block-elimination step of S2301(1) writes the residual $(I-P)v$ as an average of Pauli postselections and pays $\rho=2$ per eliminated cluster (4 with the deficit, S2302). Every fixed linear identity built from maps of the form isometry-after-code-projection (Cliffords, Pauli postselections, discarding and re-preparing qubits, their compositions) pays at least $2(1-2^{-h})/(1+2^{1-N})$ on its worst residual, and one stabilizer residual already realizes S-L's value. A cheaper step must depend on the residual (S39482, S39483) or use other kinds of maps.

Proof. $\Pi_\alpha P=0$ puts $\mathrm{range}\,\Pi_\alpha$ in $Y$. Trace: $d=\sum\lambda_\alpha\mathrm{Tr}(W_\alpha\Pi_\alpha)$ and $|\mathrm{Tr}(W_\alpha\Pi_\alpha)|\le\|W_\alpha\Pi_\alpha\|_1=R_\alpha$, so $\sum|\lambda_\alpha|R_\alpha\ge d$. For Haar $u$, $\|\Pi_\alpha u\|^2\sim\mathrm{Beta}(R_\alpha,d-R_\alpha)$, and $\mathbb EX\ge(\mathbb EX^2)^{3/2}(\mathbb EX^4)^{-1/2}$ gives $\mathbb E\|\Pi_\alpha u\|\ge R_\alpha/\sqrt{(R_\alpha+1)d}$. (b) Jensen; for $s$, $\|\Pi_\chi s\|^2=\mathbb E_g\chi(g)\langle s|g|s\rangle=2^{-h}$ for every character, so $\|Q_g(I-P)s\|^2=\frac12$ for $g\ne I$.

Scope: (a) averages over all of $Y$; the recursion only meets residuals of stabilizer combinations, for which (b) shows the S-L identity is already at its worst; for other identities restricted to such residuals the statement is a SKETCH (stabilizer states form a 3-design, and the fourth moment used here is not exactly Haar).

## Evidence

`attacks/round60-skeleton-uncertainty/03-structured-elimination.md` §1.2 (Theorem B).

## History

- 2026-11-23 created in round 60 by line 03 (structured block elimination).
- 2026-11-24 adopted into the ledger from round 60 (`attacks/round60-skeleton-uncertainty/`); refereed by attacks/round60-skeleton-uncertainty/09-referee-03.md (fixes listed there).
