---
id: S2283
aliases: [S2283]
kind: theorem
title: "unconditional lossiness of k-ancilla lifts of deep two-strand chain targets with non-single-stabilizer complement atoms"
status: stated
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S0373, S0381, S0662, S0663, S0921, S1320, S1540, S1541, S1680, S2280, S4291]
assumes: []
concludes: []
related: [S1322, S1546, S2183, S4403, S4405]
proofs: [attacks/round30-structure/31-referee26-off-support-lifts.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [chain, lossless-lifts, lower-bound, round30]
lean:
statement_sha: 0c2397bbe17bf07e
---

## Statement

Let $V$ be the span of a non-degenerate two-strand chain ([[S0662]], [[S0663]]) of length $L \ge 1$ ($M = \dim V = 4L+2$, $a_{\max}(V) = 2(L+1)$), and let $c \in V \cap \mathbb{Z}[i]^{2^n}$ be a deep vector with $e^{\min}(V,c) = 2L+\delta \ge 2L+1$ ($\delta \in \{1,2\}$) and $\chi(c) = M$.

1. **(Arbitrary $k \ge 1$, arbitrary stabilizer functional $\varphi \in \mu_4^{2^k}$):** If $\delta = 2$ and $\gamma = c|_{N_0 \times \{0\}} \notin \{0\} \cup \mu_4 \varpi^{\mathbb{Z}_{\ge 0}}$ satisfies $\gamma \not\equiv 0 \pmod{2\mathbb{Z}[i]}$ (e.g., $\gamma = 3$, any odd integer $\gamma \notin \{\pm 1\}$, or $\gamma = 1+2i$), then $c$ admits **no lift in $V$** ([[S1680]]) through **any** full-support stabilizer functional $\varphi \in \mu_4^{2^k}$ for **any** number of ancillas $k \ge 1$.
2. **(All-ones contraction $\varphi = \mathbf{1}_k$ or slice-in-$V$ lifts):** If $\varphi = \mathbf{1}_k$ or every computational slice of $\tilde{t}$ lies in $V$ ($b_z \in V$ for all $z \in \mathbb{F}_2^k$), and $\gamma = c|_{N_0 \times \{0\}} \ne 0$ satisfies either $\gamma \notin \{0\} \cup \mu_4 \varpi^{\{0,1,\dots,2k\}}$ (which simplifies to $\gamma \notin \{0, 1, 2, 4, \dots, 2^k\}$ for $\varphi = \mathbf{1}_k$) or $n^j_a = c|_{N^j_a \times \{j\}} \notin \{0\} \cup \mu_4 \varpi^{\{0,1,\dots,2k\}}$ for some $1 \le j \le L-1$ and $a \in \{1,2\}$, then $c$ admits **no lift in $V$**.
3. **(Strict lossiness $\chi(\tilde{t}) \ge \chi(c) + 1$ on generic [[S0381]] targets):** For any deep vector $c \in V \cap \mathbb{Z}[i]^{2^n}$ outside the finite union of proper intersection subspaces of [[S0381]] (so $V$ is the unique $M$-dimensional stabilizer subspace containing $c$, and every lossless lift of $c$ is a lift in $V$ by [[S1320]](3)) satisfying (1) or (2), **every** $k$-ancilla $0/1$ lift $\tilde{t} \in \{0,1\}^{2^{n+k}}$ with $\Phi_\varphi(\tilde{t}) = c$ satisfies
   $$\chi(\tilde{t}) \;\ge\; M + 1 \;=\; \chi(c) + 1 \qquad \forall L \ge 1,\; \forall k \ge 1.$$

## Description

This corollary combines [[S2280]], [[S2281]], and [[S2282]] with [[S0381]] and [[S1320]](3), removing both the support-preservation hypothesis of [[S2183]](1) and the $L \ge k$ restriction of [[S2183]](2). Because the 2-adic $\bmod\,\varpi$ indicator cascade and direction-space decoupling force complete support preservation $\mathrm{supp}(s'_l(\cdot, z)) = A_l$ across all $M = 4L+2$ pieces and all $z \in \mathbb{F}_2^k$ whenever $k_0(z) = 0$, and because $k_0(z) = 0$ is forced for all $z \in \mathbb{F}_2^k$ under (1) or (2), the fibers of $\tilde{t}$ on $N_0 \times \{0\}$ and $N^j_a \times \{j\}$ ($1 \le j \le L-1$) are forced to be single stabilizer states $\mathbf{1}_{F_x} \in \{0,1\}^{2^k}$, restricting their contracted values $\gamma, n^j_a$ to $\{0\} \cup \mu_4 \varpi^{\{0,1,\dots,2k\}}$ for every $L \ge 1$ and $k \ge 1$.

## Evidence

- Proved in `attacks/round30-structure/31-referee26-off-support-lifts.md` (Corollary 3.2).

## History

- 2026-10-14 created in round 30 by route 31.
- 2026-10-31 Proof needs support preservation at every $z$, false in general (Examples K, K3). Missing step: exclude non-preserving lifts for these gamma values, or assume (S). attacks/round36-referee/Y13-report.md.
- 2026-10-31 Corollary of S2282 with S0381, S1320; S2180 is not invoked directly and S2183 is only a back-reference. attacks/round36-referee/Y9-report.md.
- 2026-10-31 Open. Under (S) clauses (1),(2) hold for every $\gamma$ by S4403. Missing: (S) for $\chi(c)=M$. attacks/round38-prove/P09-report.md.
