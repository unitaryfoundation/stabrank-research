---
id: S3502
title: Exact degree-k multilinear expansion and universal top-degree valuation law of F_{B,k}
kind: theorem
status: refereed
priority: high
tags: [dicke, walsh-hadamard, 2-adic, multilinear-polynomial, Kravchuk]
uses: [S4260]
related: [S1481, S2545, S0001]
proofs: [attacks/round32-krypton/13-diagonal-clifford-walsh-dicke-attack.md]
date: 2026-10-26
round: attacks/round32-krypton
referees: [attacks/round36-referee/referee-N44.md]
statement_sha: bf697f82970c9c50
---

## Statement

For any $n \ge 1$, $0 \le k \le n$, and $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, the unnormalized Walsh-domain Dicke polynomial $F_{B,k}(z) := \sum_{x \in \Lambda_k} i^{q_B(x)} (-1)^{z \cdot x} \in \mathbb{Z}[i]$ has the exact multilinear expansion on $\{0,1\}^n \subset \mathbb{Z}^n$:
$$
F_{B,k}(z) = \sum_{r=0}^k (-2)^r \sum_{S \in \binom{[n]}{r}} C_{B,S} \prod_{j \in S} z_j, \qquad C_{B,S} := \sum_{\substack{x \in \Lambda_k \\ S \subseteq \mathrm{supp}(x)}} i^{q_B(x)}.
$$
In particular:
1. For all $S \subseteq [n]$ with $|S| > k$, $[z^S] F_{B,k}(z) = 0$.
2. For all $S \in \binom{[n]}{k}$, the unique $x \in \Lambda_k$ with $S \subseteq \mathrm{supp}(x)$ is $x = \mathbf{1}_S$, so $C_{B,S} = i^{q_B(\mathbf{1}_S)} \in \mu_4$ and
   $$
   [z^S] F_{B,k}(z) = (-2)^k i^{q_B(\mathbf{1}_S)} \qquad \forall S \in \binom{[n]}{k},
   $$
   which is non-vanishing with universal $\varpi$-adic valuation $v_\varpi([z^S] F_{B,k}) = 2k$ (and $2$-adic valuation $k$) for every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ and every $S \in \binom{[n]}{k}$.
3. Since $i^{q_B(x)} \equiv 1 \pmod{\varpi}$ (and $\pmod 2$ for $B \in \mathrm{Alt}_n(\mathbb{F}_2)$), $C_{B,S} \equiv \binom{n-|S|}{k-|S|} \pmod{\varpi}$, splitting $F_{B,k}(z)$ into the $B$-independent Kravchuk polynomial $K_k(n; |z|)$ plus a $B$-dependent perturbation divisible by $(-2)^r \varpi$ (or $(-2)^{r+1}$ for $B \in \mathrm{Alt}_n(\mathbb{F}_2)$) at each degree $r \le k$.

## Proof

Substitute $(-1)^{z \cdot x} = \prod_{j \in \mathrm{supp}(x)} (1 - 2 z_j) = \sum_{S \subseteq \mathrm{supp}(x)} (-2)^{|S|} z^S$ into $F_{B,k}(z)$ and interchange the sums over $x \in \Lambda_k$ and $S \subseteq [n]$. Since $|\mathrm{supp}(x)| = k$, no $S$ with $|S| > k$ occurs, and for $|S| = k$ only $x = \mathbf{1}_S$ satisfies $S \subseteq \mathrm{supp}(x)$. Verified exhaustively in `scripts/r32_13_walsh_dicke_check.py` (Test 1).

## History

- 2026-10-29 round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 13, Agent 13): verdict Minor: expansion, vanishing above degree $k$, valuation $2k$, Kravchuk congruence verified; $q_B$ undefined in uses, S0047 spurious Status unchanged.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Correct. Expansion, top-degree law, valuations, Kravchuk splitting all follow from $\prod_{j\in\mathrm{supp}(x)}(1-2z_j)$; checked also at $k=0$ and for the two divisibility claims. |
- 2026-10-30 Round 36 referee N44: S0047 and S2320 never invoked, removed. See attacks/round36-referee/Y4-report.md.
- 2026-10-31 Notation $D_B$ and the general identity, now S4260(3); referee N44 kept this edge; see attacks/round36-referee/Y10-report.md.
