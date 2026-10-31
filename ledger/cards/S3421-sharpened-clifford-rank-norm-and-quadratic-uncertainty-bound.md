---
id: S3421
title: Sharpened Clifford rank-norm inequality with universal exponent 4 sqrt 2
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N102.md]
priority: high
uses: [S2300, S2302, S2303, S3420]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: b232f680e10f0ed5
related: [S0001]
---

## Statement

For every $n \ge 1$, every integer $s \ge 1$, and every $n$-qubit operator $A \in M_{2^n}(\mathbb{C})$ with Clifford rank $\chi_C(A) \le s$:
1. The operator norm $\|A\|_{\mathrm{op}}$ and Clifford coefficient $\ell_1$-norm $\Lambda_C(A) := \inf\bigl\{\sum_j |c_j| : A = \sum_j c_j C_j,\, C_j \in \mathcal{C}_n\bigr\}$ satisfy
   $$
   \|A\|_{\mathrm{op}}^2 \le \Lambda_C(A)^2 \le \mathcal{B}_{\mathrm{DP}}(s)\,2^{-n}\|A\|_F^2 \le \mathcal{B}_*(s)\,2^{-n}\|A\|_F^2 \le 2^{4\sqrt{2s\log_2(2s)}}\,2^{-n}\|A\|_F^2 \le 2^{12\sqrt{s\log_2(2s)}}\,2^{-n}\|A\|_F^2,
   $$
   where $\mathcal{B}_*(s) := \min\bigl\{\frac{4^s-1}{3},\,\min_{2\le r\le s}(2s)^{4r-6}\frac{4^{\lfloor s/r\rfloor+1}-1}{3}\bigr\}$, and $\mathcal{B}_{\mathrm{DP}}(t)$ is defined recursively by $\mathcal{B}_{\mathrm{DP}}(0)=0$, $\mathcal{B}_{\mathrm{DP}}(1)=1$, and for $t \ge 2$:
   $$
   \mathcal{B}_{\mathrm{DP}}(t) := \min\left\{\,1 + 4\mathcal{B}_{\mathrm{DP}}(t-1),\;\min_{2\le r\le t}\max\left((2t)^{2r-3},\;\max_{r\le q\le \min(t,2r-2)}\bigl((2t)^{2(q-1)} + 4\mathcal{B}_{\mathrm{DP}}(t-q)\bigr)\right)\right\}.
   $$
   The stepwise $r=2$ recurrence beats $\frac{4^s-1}{3}$ starting at $s = 5$ ($260 < 341$), and $\mathcal{B}_*(s)$ beats $\frac{4^s-1}{3}$ starting at $s = 11$ ($660{,}660 < 1{,}398{,}101$).
2. Every nonzero linear combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s \ge 1$ $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^n$ satisfies
   $$
   \max_{x_0\in\mathbb{F}_2^n}|g(x_0)|^2 \le \mathcal{B}_{\mathrm{DP}}(s)\,\mathbb{E}_{x\in\mathbb{F}_2^n}|g(x)|^2 \qquad\text{and}\qquad \frac{|\mathrm{supp}(g)|}{2^n} \ge \frac{1}{\mathcal{B}_{\mathrm{DP}}(s)} \ge \frac{1}{\mathcal{B}_*(s)} \ge 2^{-4\sqrt{2s\log_2(2s)}}.
   $$
   In particular, $\mathrm{fs}(\ket{0^n}) = \chi_{\mathrm{diag}}(\ket{0^n}\bra{0^n}) \ge \frac{n^2}{64\log_2 n + 32}$ (a $4.5\times$ improvement over the denominator $288\log_2 n + 144$ of `S2303`), beating $\lfloor n/2\rfloor + 1$ at $n = 3$ and exceeding $n$ for all $n \ge 44$.

## Proof

Applying the code-merging and size-aware block-elimination recurrence of `S2302` and `S3420` to the $2n$-qubit Choi-Bell state $\ket{A}\rangle = (A\otimes I)\ket{\Phi_{2^n}}$ across the balanced $n:n$ cut, where each Pauli projection $Q_g = (I-g)/2$ increases the entanglement deficit $a(\ket{s}) = n - \log_2\mathrm{SR}(\ket{s})$ by at most $1$ and multiplies the $\Lambda_{\mathcal{M}}^2$ induction weight by $2\cdot 2 = 4$, establishes $\Lambda_C(A)^2 \le \mathcal{B}_{\mathrm{DP}}(s)2^{-n}\|A\|_F^2 \le \mathcal{B}_*(s)2^{-n}\|A\|_F^2$.

To prove $\mathcal{B}_*(s) \le 2^{4\sqrt{2s\log_2(2s)}}$ for all $s \ge 1$, put $L = \log_2(2s) \ge 1$. For $1 \le s \le 7$, $\log_2\mathcal{B}_*(s) \le \log_2\frac{4^s-1}{3} < 2s - \log_2 3 < 4\sqrt{2sL}$. For $s \ge 8$, we have $s > 2L$, so $r := \lceil\sqrt{s/(2L)}\rceil \ge 2$ satisfies $r < \sqrt{s/(2L)} + 1$ and $2\lfloor s/r\rfloor \le 2s/r \le 2\sqrt{2sL}$, giving
$$
\log_2\mathcal{B}_*(s) \le (4r-6)L + \log_2\frac{4^{\lfloor s/r\rfloor+1}-1}{3} < 4\left(\sqrt{\frac{s}{2L}}+1\right)L - 6L + 2\sqrt{2sL} + \log_2\frac{4}{3} = 4\sqrt{2sL} - 2L + \log_2\frac{4}{3} < 4\sqrt{2sL}.
$$
Part (2) follows by applying Part (1) to $D_g = \mathrm{diag}(g(x))_{x\in\mathbb{F}_2^n} = \sum_{j=1}^s c_j D_j$ with diagonal Cliffords $D_j \in \mathcal{C}_n$.

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10); every step checked. Remark: Lemma 5.1 checked; "$s\ge8\Rightarrow s>2L$" slips at $s=8$ but the bound covers it
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N102.md`): Minor. Proof says $s>2L$ for $s\ge8$, but $s=8$ has $s=2L$, $r=1$; move $s=8$ to the first case. Deficit induction re-derived; $n=3$, $n\ge44$ recomputed by hand. |
