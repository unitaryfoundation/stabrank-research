---
id: S2322
aliases: [S2322]
kind: theorem
title: Diagonal-Clifford simultaneous full-support reduction F = H^(x n) D with E_D[2^t] = 2 - 2^(t_0 - n)
status: refereed
priority: high
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2320, S2321]
assumes: []
concludes: []
related: [S0684, S0685, S1485, S2107, S2323, S2324]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N65.md]
superseded_by:
tags: [diagonal-clifford, full-support, hadamard, stabilizer-rank, sinha-lovitz, round31]
statement_sha: 06ee190fc58a05ba
---

## Statement

For each symmetric matrix $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, let $D_B = \prod_{j=1}^n S_j^{B_{j,j}} \prod_{1 \le j < \ell \le n} CZ_{j,\ell}^{B_{j,\ell}}$ be the canonical diagonal Clifford unitary acting by $D_B |x\rangle = i^{x^T B x} |x\rangle$ ($x \in \{0,1\}^n$).
1. For any normalized $n$-qubit stabilizer state $|s\rangle$ whose computational support has codimension $t_0 = \mathrm{codim}(\mathrm{supp}(|s\rangle)) \in \{0, 1, \dots, n\}$, the computational support codimension $t(H^{\otimes n} D_B |s\rangle) = \mathrm{codim}(\mathrm{supp}(H^{\otimes n} D_B |s\rangle))$ satisfies
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n} D_B |s\rangle)}\big] = 2 - 2^{t_0 - n} < 2.$$
2. For any $k \ge 1$ normalized stabilizer states $|s_1\rangle, \dots, |s_k\rangle$ spanning $V \subseteq (\mathbb{C}^2)^{\otimes n}$ with initial support codimensions $t_{i,0} = \mathrm{codim}(\mathrm{supp}(|s_i\rangle))$,
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}\right] = 2k - 2^{-n} \sum_{i=1}^k 2^{t_{i,0}} \le 2k - k 2^{-n} < 2k.$$
   Consequently, there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$, and there exist $r \le \sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$ diagonal Cliffords $D_1, \dots, D_r \in \mathcal{D}_n$ such that
   $$H^{\otimes n} D_B V \subseteq \mathrm{span}\{D_j |+^n\rangle : 1 \le j \le r\}.$$

## Description

Strengthens Proposition B.1 of Sinha–Lovitz ([[S2320]]) by replacing a uniformly random full Clifford $F \in \mathcal{C}_n$ with $F = H^{\otimes n} D_B$ for a random canonical diagonal Clifford $D_B$. Proof: if $S_0 \le \overline{\mathcal{P}}_n$ is the phase-free stabilizer group of $|s\rangle$, then $2^{t(H^{\otimes n} D_B |s\rangle)} = |H^{\otimes n} D_B S_0 D_B^\dagger H^{\otimes n} \cap \mathcal{Z}_n| = |D_B S_0 D_B^\dagger \cap \mathcal{X}_n|$. Conjugation by $D_B$ maps $[a, b] \in S_0$ to $[a, b + Ba]$, which lies in $\mathcal{X}_n$ iff $Ba = b$. By [[S2321]], $\Pr_B[Ba = b]$ is $1$ for $[0, 0]$, $0$ for the $2^{t_0} - 1$ elements $[0, b] \in (S_0 \cap \mathcal{Z}_n) \setminus \{[0,0]\}$, and $2^{-n}$ for the $2^n - 2^{t_0}$ elements $[a, b] \in S_0 \setminus \mathcal{Z}_n$, giving $\mathbb{E}_B[2^{t(H^{\otimes n}D_B|s\rangle)}] = 1 + (2^n - 2^{t_0})2^{-n} = 2 - 2^{t_0 - n} < 2$. Linearity of expectation and integrality of $\sum_{i=1}^k 2^{t_i}$ give a single $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ with $\sum_{i=1}^k 2^{t_i(H^{\otimes n}D_B)} \le 2k - 1$, and expanding each $H^{\otimes n}D_B|s_i\rangle$ in the characters of its support coset expresses $H^{\otimes n} D_B V$ in the common span of at most $2k - 1$ full-support stabilizer states.

## Evidence

- Proved in `attacks/round31-argon/02-diagonal-clifford-full-support.md` Section 1.3 (Theorem 1.3).

## History

- 2026-10-22 created in round 31 by agent 02.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N65.md`): Correct. Conjugation law $[a,b]\mapsto[a,b+Ba]$ re-derived; the count over $S_0$ gives $2-2^{t_0-n}$; checked by hand at $n=1,2$; Lemma A.1 expansions give $r\le2k-1$. |
