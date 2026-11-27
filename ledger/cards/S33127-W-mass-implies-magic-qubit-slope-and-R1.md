---
id: S33127
aliases: [S33127]
kind: theorem
title: W-mass stability (S33122) implies chi(phi tensor W_b) >= (1/2 + min(eps, eta/12)) b for every non-stabilizer phi, hence lambda(3) > 1/2 and liminf chi(D^n_2)/n > 1/2
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0373, S0320, S32892, S33120]
assumes: [S33122]
concludes: [S33126, S32893, S32804, S32867]
related: [S32869, S32870, S33124, S33121]
proofs: [attacks/round52-first-rungs/13-magic-qubit-W.md]
referees: [attacks/round52-first-rungs/20-referee-13.md]
superseded_by:
tags: [W-state, second-layer, magic-qubit, reduction]
lean:
statement_sha: 285ad18a919cc7be
---

## Statement

If [[S33122]] holds with constants $\epsilon,\eta,m_0$, then for every qubit state $\phi$ that is not a stabilizer state and every $b\ge m_0$, $\chi(\phi\otimes W_b)\ge(\frac12+\min(\epsilon,\frac\eta{12}))\,b$. Consequently [[S33126]] and [[S32893]] have positive answers, $\lambda(3)\ge\frac12+\min(\epsilon,\frac\eta{12})$ ([[S32804]]), and $\liminf_n\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\frac\eta{12})$ ([[S32867]]).

## Description

Reduction card. Let $T$ decompose $\phi\otimes W_b$ with $|T|\le(\frac12+\epsilon)b$. The contraction with $\langle0|$ on the magic qubit is a family $S=\{u_s\}$ spanning $W_b$ with $|S|\le|T|$, and the $R$-support of each term has dimension at most $\dim\operatorname{supp}u_s+1$ (slice lemma [[S0373]]: the other slice is a Pauli image of $u_s$). So [[S33122]] gives $\sum_T2^{-\tilde d_s}\ge\frac\eta2b$, while [[S33120]] gives $\le6(|T|-\lceil b/2\rceil)$. Then $\gamma(3,b)\ge\chi((|0\rangle+2|1\rangle)\otimes W_b)$ ([[S32892]]) and $\chi(D^n_2)\ge\gamma(3,n-3)$ ([[S0320]]).

With [[S33124]] this shows that [[S32869]] implies $\lambda(3)\ge\frac12+\min(\epsilon,\beta2^{-w}/12)$, a shorter route than the wave-2 coordinator SKETCH (through [[S32800]], [[S32802]], constant $\beta/(11.2+56\cdot2^w)$) and from a weaker hypothesis. For R2 alone [[S32870]] has the better constant $\beta2^{-w-2}$. Conversely (line 13, Proposition 7) a positive answer to [[S33126]] for a given $\phi$ is equivalent to the same mass bound for the two rows of decompositions of $\phi\otimes W_b$ jointly; the gap between that and [[S33122]] is the use of the Pauli relation between the rows.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Section 1.6 (Theorem 6 (a), (c), Proposition 7).

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/20-referee-13.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
