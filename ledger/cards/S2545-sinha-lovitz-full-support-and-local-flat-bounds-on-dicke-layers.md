---
id: S2545
slug: sinha-lovitz-full-support-and-local-flat-bounds-on-dicke-layers
kind: theorem
title: "Sinha-Lovitz Full-Support and Local Flat Cluster Lower Bounds on Fixed-Weight Dicke Layers"
priority: high
status: refuted
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
round: attacks/round31-argon
agent: 04
tags: [Dicke, full-support-rank, quadratic-phase, sinha-lovitz, local-sparsity]
uses: [S0047, S2301, S2303, S2306]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
date: 2026-10-22
superseded_by: S4103
statement_sha: ac6070df9e3faf22
---

## Statement
1. **(Unconditional $\Omega(n^2/\log n)$ Full-Support and Real Quadratic-Phase Rank of $D^n_k$ and $W_m \otimes W_m$)**: For every fixed $k \ge 1$ (in particular $k=2,3$) and all $n \ge 2k$, the full-support stabilizer rank $\mathrm{fs}(D^n_k)$ and real quadratic-phase rank $R_2(\mathbf{1}_{\Lambda_k}) = \mathrm{fs}^{\mathrm{real}}(D^n_k)$ satisfy
   $$R_2(\mathbf{1}_{\Lambda_k}) \ge \mathrm{fs}(D^n_k) \ge \frac{(n - k\log_2 n)^2}{288\log_2 n + O(1)} = \Omega\left(\frac{n^2}{\log n}\right),$$
   and similarly $\mathrm{fs}(W_m \otimes W_m) = \Omega(m^2/\log m)$ on $\mathbb{F}_2^{2m}$.
2. **(Global Extent Barrier for $\chi(D^n_k)$)**: Because the normalized Dicke state $\hat D^n_k$ satisfies $\xi(\hat D^n_k) \le \binom{n}{k} \le n^k$ (and $\xi(\hat D^n_k) = O_k(n)$ via `S0047`), global extent-to-rank bounds (`S2301`) and random-Clifford full-support reduction (`S2306`) cannot yield a bound stronger than $\chi(D^n_k) \ge \Omega_k((\log n)^2/\log\log n)$ without exploiting computational-basis affine support restrictions.
3. **(Local-on-Flat Sparsity Obstruction for Identical-Support Clusters)**: If $s_A$ stabilizer terms in an exact decomposition of $D^n_k$ share the same $d$-dimensional affine flat $A$ and have nonzero sum $g_A = \sum_{r=1}^{s_A} \tau_r \mathbf{1}_A$ on $A$, then
   $$\frac{|A \cap \Lambda_k| + \bigl|\bigcup_{l': A_{l'}\ne A} (A \cap A_{l'})\bigr|}{2^d} \ge \frac{|\mathrm{supp}(g_A)|}{2^d} \ge 2^{-12\sqrt{s_A \log_2(2s_A)}}.$$
   In particular, any flat $A$ of dimension $d$ whose outside-layer points $A \setminus \Lambda_k$ are cancelled purely internally by states supported on $A$ requires $s_A = \Omega((d - k\log_2 d)^2 / \log d)$ states.

## Description
(1) Since $\Pr_{x\in\mathbb{F}_2^n}[\mathbf{1}_{\Lambda_k}(x) \ne 0] = \binom{n}{k}2^{-n} \le 2^{-(n - k\log_2 n)}$, applying `S2303` (Sinha–Lovitz Corollary 5.4 extended to $\mathbb{Z}_4$-quadratic phases) gives $12\sqrt{s\log_2(2s)} \ge n - k\log_2 n$, whence $s \ge \frac{(n-k\log_2 n)^2}{288\log_2 n + O(1)}$. The same bound applies to $W_m \otimes W_m$ on $\mathbb{F}_2^{2m}$ with support density $m^2 2^{-2m}$.
(2) Immediate from $\xi(\hat D^n_k) \le \binom{n}{k}$ and `S2301` ($\log_2 \xi(\hat D^n_k) \le 12\sqrt{\chi\log_2(2\chi)}$).
(3) Pulling back $g_A|_A$ by an affine isomorphism $\mathbb{F}_2^d \cong A$ gives a nonzero combination of $s_A$ $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^d$ that vanishes on $A \setminus (\Lambda_k \cup \bigcup_{l': A_{l'}\ne A} A_{l'})$. Applying `S2303` on $\mathbb{F}_2^d$ yields the stated support inequality. $\square$

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N03.md`, under this card.

## History

- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N03.md`): Wrong. $\xi(\hat D^n_2)\ge\binom n2/8$, so the clause 2 parenthesis $\xi=O_k(n)$ is false; S0047 says nothing on extent. Clause 1 stands. |
- 2026-10-30 Round 36: $\xi(\hat D^n_2)\ge\binom n2/8$ refutes the clause 2 parenthesis; S4103 drops it and fixes clause 3. See attacks/round36-referee/Z3-report.md.
