---
id: S2905
kind: theorem
title: "Punctured-cell L2 slicing and Kraft-sum thresholds upgraded to multiplicity 8"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0100, S0425, S2165, S2220, S2485, S2902, S2904, S3805]
assumes: []
concludes: []
related: [S1908, S2107, S2108]
proofs: [attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [punctured-cell, kraft-sum, cell-closure, multiplicity-8]
superseded_by: S3805
statement_sha: 26a0632e99458745
---

## Statement

Let $C = A \setminus \bigcup_{j=1}^k B_j$ be a punctured cell of an intersection flat $A \cong \mathbb{F}_2^d$ with $M_0 := |T| \le 8$ active stabilizer pieces, where $B_j \subsetneq A$ has codimension $c_j = \mathrm{codim}_A(B_j) \ge 1$ and Kraft sum $K(C) := \sum_{j=1}^k 2^{-c_j}$. Using the single-flat Log Law bound $c_1(M_0) = 2\lceil\log_2 M_0\rceil \le 6$ for $M_0 \le 8$ (`S2902`, `S2904`):

1. **($k$-Subflat Slicing Ceiling for $M_0 \le 8$):** By `S2485`(1), for any $k \ge 1$ punctured subflats and any $M_0 \le 8$ in the single-flat $c_1(M_0) \le 6$ regime,
   $$a_{\max}(V_{T, C}) \le c_1(M_0) + 2(k-1) = 2\lceil\log_2 M_0\rceil + 2(k-1) \le 6 + 2(k-1).$$
   In particular, for $k = 1$ (any single-punctured cell $C = A \setminus B_1$ with $M_0 \le 8$), $a_{\max}(V_{T, C}) \le 2\lceil\log_2 M_0\rceil \le 6$, and for $k \le 3$, $a_{\max}(V_{T, C}) \le 10$.
2. **(Kraft-Sum $K(C) < 1$ Unpunctured-Slice Regime for $M_0 \le 8$):** By `S2484` and `S2485`(2), whenever $K(C) = \sum_{j=1}^k 2^{-c_j} < 1$, the cell $C$ contains an unpunctured affine subflat $F^* = x_0 + U \subseteq C$ of dimension $\dim U = d - k$. Whenever $\mathrm{rank}(V_T|_{F^*}) = \mathrm{rank}(V_{T, C})$ (in particular whenever $F^*$ contains a separating common isotropic coset for $V_T$), single-flat restriction to $F^*$ yields
   $$a_{\max}(V_{T, C}) \le a_{\max}(V_T|_{F^*}) \le c_1(M_0) = 2\lceil\log_2 M_0\rceil \le 6 \qquad (\forall M_0 \le 8).$$
   In particular, for $k \in \{2, 3\}$ and $r = d - k \ge 4$ (where $K \le (2^k - 1)2^{-(r-1)} \le 7/8 < 1$), `S2485`(2) extends from $M_0 \le 6$ to $M_0 \le 8$.
3. **(Zero-Loss Odd-$|T|$ Singleton and Collision-Free Subflat Punctures at $|T| = 7, \mu_0 = 8$):** By `S2165` and `S2220`, whenever a separating character subflat $F \subseteq A_T$ ($|F| = 2^m$, $m \le 3$) for a cell of size $|T| = 7$ ($\mu_0 = 8$) is punctured at a single point ($|F \setminus C| = 1$) or along a subflat $S \subsetneq F$ of codimension $c$ with odd collision multiplicities $m_S(\psi_l)$, $2^m - 7 = 1 \in R^\times$ is a unit and $\epsilon_T(V) \le 2m \le 6 = 2\lceil\log_2 7\rceil$.

## Proof

Substitute $c_1(M_0) = 2\lceil\log_2 M_0\rceil \le 6$ ($M_0 \le 8$, `S2902`, `S2904`) into `S2484` and `S2485`, and apply `S2165` and `S2220` at $|T| = 7, m = 3$. $\blacksquare$

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-X3.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-X3.md`): Wrong. Last sentence of (2): $K\le(2^k-1)2^{-(r-1)}$ fails for two independent hyperplanes at $d=6$ ($K=1$). (1) has no source, and its $k=1$ case is false as $\epsilon_T(V)$ (example E). |
- 2026-10-30 attacks/round35-repair/W2-B-report.md: citation is to a nonexistent Theorem 3.3; clause 1 has no source; last sentence of (2) false (note N5); not caused by S2484.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: first sentence of (2) is S3805; (3) stands by S2165, S2220, no user; (1) and the last sentence of (2) are false (attacks/round35-repair/referee-X3.md).
