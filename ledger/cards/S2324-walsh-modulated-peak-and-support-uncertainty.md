---
id: S2324
aliases: [S2324]
kind: proposition
title: Walsh-modulated peak-to-average, support, and Warning fibre bounds on H_u^(x n) D psi
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2322, S2303]
assumes: []
concludes: []
related: [S0004, S0041, S2107, S4260]
proofs: [attacks/round31-argon/02-diagonal-clifford-full-support.md, writeup/qup2.tex, "literature: Sinha-Lovitz, Improved bounds on stabilizer extent and Clifford rank, arXiv:2610.06819v1, Theorem 5.2 and Corollary 5.4", attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N65.md]
superseded_by:
tags: [uncertainty-principle, walsh-hadamard, warning-theorem, sinha-lovitz, Dicke, round31]
statement_sha: 90eac230324897ec
---

## Statement

Let $\psi : \mathbb{F}_2^n \to \mathbb{C}$ be any nonzero function with stabilizer rank $\chi(\psi) \le r$ ($r \ge 1$). Then there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $f_B(y) := (H_u^{\otimes n} D_B \psi)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} i^{x^T B x} \psi(x)$ is a linear combination of $s \le 2r - 1$ full-support quadratic phases $i^{a_1(y)}, \dots, i^{a_s(y)}$ on $\mathbb{F}_2^n$ and satisfies:
1. **(Walsh-Modulated Peak and Support Uncertainty):** With $\mathcal{B}(m) = 2^{12\sqrt{m \log_2(2m)}}$,
   $$\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2 \le \mathcal{B}(2r - 1) \|\psi\|_{\ell_2}^2, \qquad |\mathrm{supp}(f_B)| \ge \frac{2^n \|\psi\|_{\ell_2}^2}{\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2} \ge \frac{2^n}{\mathcal{B}(2r - 1)}.$$
2. **(Warning Fibre Constancy and Low-Bias Bound):** Let $R(y) = (a_2(y) - a_1(y), \dots, a_s(y) - a_1(y)) \in \mathbb{Z}_4^{s-1}$ be the phase-difference map of the $s \le 2r - 1$ full-support phases, with bilinear rank $d = \dim_{\mathbb{F}_2}\mathrm{span}\{B_j - B_1\} \le s - 1$, character-relation rank $\ell'$ ($2d + \ell' \le 3(s-1) \le 6r - 6$), and bias $\Sigma = \sum_{a \in \mathbb{Z}_4^{s-1} \setminus \Lambda} 2^{-\mathrm{rk}(D_a)/2}$. Then on every nonempty fibre $F = R^{-1}(\alpha_0) \subseteq \mathbb{F}_2^n$, $|f_B(y)|$ is constant and $|F| \ge 2^{n - 2d - \ell'}$; moreover, if $\Sigma \le \frac{1}{2}$, then
   $$\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2 \le 2(2r - 1) \|\psi\|_{\ell_2}^2, \qquad |\mathrm{supp}(f_B)| \ge \frac{2^n}{2(2r - 1)}.$$

## Description

Combines the Diagonal-Clifford Simultaneous Full-Support Reduction [[S2322]] with Sinha–Lovitz Theorem 5.2 / Corollary 5.4 (arXiv:2610.06819) and the quadratic uncertainty theorem and Warning fibre lemma of `writeup/qup2.tex` (Theorem 2.1 and Lemma 2.2). Because $f_B = H_u^{\otimes n} D_B \psi$ is a linear combination of $s \le 2r - 1$ full-support $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^n$, the diagonal operator $\mathrm{diag}(f_B(y))$ has diagonal-Clifford rank at most $2r - 1$ and normalized Frobenius norm $2^{-n}\|\mathrm{diag}(f_B)\|_F^2 = 2^{-n}\sum_y |f_B(y)|^2 = \|\psi\|_{\ell_2}^2$ by Parseval's identity. Applying Sinha–Lovitz Theorem 5.2 gives (1), and applying `writeup/qup2.tex` Theorem 2.1 and Lemma 2.2 gives (2). For Dicke layer indicators $\psi = \mathbf{1}_{\Lambda_k}$ ($\|\psi\|_{\ell_2}^2 = \binom{n}{k}$), this partitions $\mathbb{F}_2^n$ into Warning fibres of size $\ge 2^{n - 2d - \ell'}$ on each of which the exponential sum $\big|\sum_{x \in \Lambda_k} (-1)^{y \cdot x} i^{x^T B x}\big|$ is constant.

## Evidence

- Proved in `attacks/round31-argon/02-diagonal-clifford-full-support.md` Section 2.4 (Theorem 2.2).
- Uses `writeup/qup2.tex` Theorem 2.1 & Lemma 2.2, and arXiv:2610.06819 Theorem 5.2 & Corollary 5.4.

## History

- 2026-10-22 created in round 31 by agent 02.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N65.md`): Minor. Clause 1 is S-L Theorem 5.2; fibres are qup2 Step 3 and Lemma 2.2. The peak bound under $\Sigma\le1/2$ is not in Theorem 2.1(i); repaired in three lines from its Steps 1-2. |
- 2026-10-31 Per attacks/round36-referee/referee-N65.md, S2303 clause 2 with monotone $\mathcal B$ is clause 1 here, and S2320 gives no operator-to-state transfer; S2323 is left to the repair agents.
- 2026-10-31 Nothing of S2323 is used; $s\le2r-1$ comes from S2322 (referee N65); see attacks/round36-referee/Y10-report.md.
- 2026-11-26 the pointer to the local PDF of Sinha and Lovitz is now the citation arXiv:2610.06819 (`literature/` is no longer in the repository)
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
