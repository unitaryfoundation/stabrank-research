---
id: S44141
aliases: [S44141]
kind: proposition
title: Degree 3 is sharp on orthogonal spans - k^(-1/2) sum_i |i>|m_i> with m_i from k mutually unbiased stabilizer bases has rank <= k and Psi_2 <= k^(-3) + (k+1) 2^(-m)
status: refereed
date: 2026-12-03
round: attacks/auto-S43108-low-rank-renyi-adversary
uses: [S41400, S0001]
assumes: []
concludes: []
related: [S44140, S43108, S41480]
proofs: [attacks/auto-S43108-low-rank-renyi-adversary/README.md#01-frame-renyi]
referees: [attacks/auto-S43108-low-rank-renyi-adversary/referees.md#03-referee-s44141]
superseded_by:
tags: [stabilizer-renyi, magic-monotone]
lean:
statement_sha: 996230595ff21a34
---

## Statement

Let $k=2^r$ and $m\ge r$.
- Let $\mathcal G_i$, $i\in\mathbb F_2^r$, be $k$ distinct maximal abelian subgroups of the $m$-qubit Pauli group from a symplectic spread, so that any two of them meet only in $\pm I$.
- Let $|m_i\rangle$ be a stabilizer state of $\mathcal G_i$, and put $f=k^{-1/2}\sum_i|i\rangle|m_i\rangle$ on $r+m$ qubits.

Then $f$ is a unit vector in the span of the $k$ orthonormal stabilizer states $|i\rangle|m_i\rangle$, so $\chi(f)\le k$ ([[S0001]]). Its second stabilizer Renyi moment ([[S41400]]) satisfies
$$\Psi_2(f)\le k^{-3}+(k+1)2^{-m}.$$

## Description

With $2^m\ge(k+1)k^3$ this gives $\Psi_2(f)\le2k^{-3}$. Together with [[S44140]](2), the stabilizer-Renyi degree on spans of $k$ orthogonal stabilizer states is exactly 3.

**Proof outline.** Split the Paulis $A\otimes B$ by the $X$-part $a$ of $A$.
- For $a\ne0$, the cross terms pair states from different mutually unbiased bases, so $|x|\le2^{-m/2}$. These Paulis contribute at most $k2^{-m}$.
- For $a=0$ and $B\ne I$, $B$ lies in at most one group, so $|x|=1/k$. These Paulis contribute at most $k^{-3}$.
- The identity block contributes $2^{-n}$.

Symplectic spreads exist for every $m$; they give the complete sets of $2^m+1$ mutually unbiased stabilizer bases.

This is the Kerdock-type construction of [[S41480]](1) with a register that makes the terms orthogonal.

## Evidence

`attacks/auto-S43108-low-rank-renyi-adversary/README.md#01-frame-renyi` (Proposition C).

## History

- 2026-12-03 proved by agent D (claim PR #131, ids S44140-S44179).
- 2026-12-03 refereed: fresh-context referee, verdict Correct. It supplied the Desarguesian spread construction and hand-checked $k=1$ and $k=2,m=1$ ($\Psi_2=9/16$). Wording remark: "meet only in $\pm I$" is meant for signed stabilizer groups whose unsigned strings share only $I$; harmless, and the proof uses that reading.
