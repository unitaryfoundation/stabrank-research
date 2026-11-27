---
id: S4103
aliases: [S4103]
kind: theorem
title: Sinha-Lovitz full-support rank, extent barrier and single-flat sparsity on Dicke layers, corrected
status: refereed
priority: high
date: 2026-10-30
round: attacks/round36-referee
uses: [S0041, S2301, S2303]
assumes: []
concludes: []
related: [S2545, S2306, S3426]
proofs: [attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md, attacks/round36-referee/referee-N03.md]
referees: [attacks/round36-referee/referee-N23.md]
superseded_by:
tags: [Dicke, full-support-rank, quadratic-phase, sinha-lovitz, local-sparsity]
lean:
statement_sha: a1376a35c0aa99a0
---

## Statement

1. **(Full-Support and Real Quadratic-Phase Rank of $D^n_k$ and $W_m \otimes W_m$)**: For every fixed $k \ge 1$ and all $n \ge 2k$, the full-support stabilizer rank $\mathrm{fs}(D^n_k)$ and real quadratic-phase rank $R_2(\mathbf{1}_{\Lambda_k}) = \mathrm{fs}^{\mathrm{real}}(D^n_k)$ satisfy
   $$R_2(\mathbf{1}_{\Lambda_k}) \ge \mathrm{fs}(D^n_k) \ge \frac{(n - k\log_2 n)^2}{288\log_2 n + O_k(1)} = \Omega_k\left(\frac{n^2}{\log n}\right),$$
   with denominator $288\log_2n+144$ whenever $n\ge k\log_2n$, and similarly $\mathrm{fs}(W_m \otimes W_m) = \Omega(m^2/\log m)$ on $\mathbb{F}_2^{2m}$.
2. **(Global Extent Barrier for $\chi(D^n_k)$)**: The normalized Dicke state satisfies $\xi(\hat D^n_k) \le \binom{n}{k} \le n^k$. Consequently the least integer $\chi\ge1$ with $\log_2\xi(\hat D^n_k)\le12\sqrt{\chi\log_2(2\chi)}$ is $O_k((\log n)^2/\log\log n)$, and the same holds with $2\chi-1$ in place of $\chi$: the extent inequality of [[S2301]](3), and its form through [[S2306]](2), applied to $\hat D^n_k$, give no bound on $\chi(D^n_k)$ stronger than $\Omega_k((\log n)^2/\log\log n)$.
3. **(Single-Flat Sparsity)**:
   (a) Let $A$ be an affine flat of dimension $d$, let $\tau_1,\dots,\tau_s$ ($s\ge1$) be Clifford phases on $A$, and let $g=\sum_{r=1}^{s}c_r\tau_r$ on $A$ with $c_r\in\mathbb{C}$ and $g\not\equiv0$. Then
   $$\frac{|\mathrm{supp}(g)|}{2^d}\ge2^{-12\sqrt{s\log_2(2s)}}.$$
   (b) Let $\mathbf{1}_{\Lambda_k}=\sum_lc_l\tau_l\mathbf{1}_{A_l}$ be an exact decomposition, let $A$ be a flat of dimension $d$, and let $g_A=\sum_{l:A_l=A}c_l\tau_l$ be the sum of all $s_A\ge1$ terms supported exactly on $A$, with $g_A\not\equiv0$. Then
   $$\frac{|A \cap \Lambda_k| + \bigl|\bigcup_{l': A_{l'}\ne A} (A \cap A_{l'})\bigr|}{2^d} \ge \frac{|\mathrm{supp}(g_A)|}{2^d} \ge 2^{-12\sqrt{s_A \log_2(2s_A)}}.$$
   If moreover no $A_{l'}\ne A$ meets $A\setminus\Lambda_k$ and $d\ge2$, then $s_A = \Omega_k((d - k\log_2 d)^2 / \log d)$.

## Description

Successor of [[S2545]]. What changed.

Clause 1 is unchanged except that the $O(1)$ is $O_k(1)$: for $n<k\log_2n$ the numerator is positive and bounded in terms of $k$ only, so the constant depends on $k$. Inversion: [[S2303]](2) gives $12\sqrt{s\log_2(2s)}\ge L:=n-k\log_2n$; if $s\le n^2$ then $s\ge L^2/(288\log_2n+144)$, and if $s>n^2$ this holds for $0\le L\le n$ directly.

Clause 2: the parenthesis $\xi(\hat D^n_k)=O_k(n)$ of S2545 is false for $k\ge2$. For a unit stabilizer state on a $d$-flat $A$, $|\langle\phi\mid\hat D^n_2\rangle|^2\le D_2(d)^2/(2^d\binom n2)\le8/\binom n2$, so $\xi(\hat D^n_2)\ge\binom n2/8$. [[S0047]] has no extent content. The barrier survives with $\xi\le\binom nk$, which is the unit coefficients in the computational basis.

Clause 3: S2545 said only "$s_A$ terms share the flat". For $D^5_2$ with $s_A=1$, $g_A=\frac12\mathbf 1_{E_5}$ and no other flat, $10/16\ge1$ fails, since the other term on $E_5$ was left out. So the first inequality of (b) needs all terms on $A$. The second inequality needs nothing; (a) states it as users invoke it, for a nonzero combination of $s$ phases on any flat, e.g. a rank-$\rho$ basis on a subflat. Proof of (a): pull back along an affine bijection $\mathbb{F}_2^d\to A$ and apply [[S2303]](2). Proof of (b): off $\Lambda_k\cup\bigcup_{l'}A_{l'}$ exactness forces $g_A=0$. For the last sentence, $|A\cap\Lambda_k|\le D_k(d)$, since a point of $A$ is fixed by its $d$ pivot coordinates, which have weight at most $k$.

`uses`: [[S0047]] went with the false claim; [[S2306]] is a barrier citation and moved to `related`.

## Evidence

Route: `attacks/round31-argon/13-dicke-k2-k3-outside-protrusion.md`, Theorem 5.1. Referee: `attacks/round36-referee/referee-N03.md`, Sections 2 and 4 (S2545). Sharper constants: [[S3426]].

## History

- 2026-10-30 created in round 36 by agent Z3 as successor of S2545.
- 2026-10-30 Successor of S2545, parenthesis dropped, clause 3 split into (a), (b); attacks/round36-referee/Z3-report.md.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N23.md`): Correct. S2303(2) gives clauses 1 and 3; the inversion, $O_k(1)$ range, extent bound, $\Omega_k$ uniformity for $d\ge2$ and supp containment were checked. Requires all terms on $A$, so the subset defect is gone. |
