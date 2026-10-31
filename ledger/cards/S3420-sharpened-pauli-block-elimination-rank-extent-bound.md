---
id: S3420
title: Sharpened Pauli block elimination and universal exponent 4 for state rank-extent
kind: theorem
status: refereed
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N102.md]
priority: high
uses: [S2300, S2301]
proofs: [attacks/round32-krypton/09-writeup-mod3-and-dicke-extent-rank-paper.md, writeup/mod3_dicke_extent_rank.tex]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: cc0973fa53e859b7
related: [S0001, S0040]
---

## Statement

For every $n \ge 1$, every integer $k \ge 1$, and every $n$-qubit vector $\ket{v} \in (\mathbb{C}^2)^{\otimes n}$ of exact stabilizer rank $\chi(\ket{v}) \le k$, the stabilizer extent $\xi(\ket{v}) = \Lambda_S(\ket{v})^2$ satisfies the hierarchy of upper bounds
$$
\xi(\ket{v}) \le \mathcal{S}_{\mathrm{DP}}(k)\,\|\ket{v}\|_2^2 \le \mathcal{S}_*(k)\,\|\ket{v}\|_2^2 \le 2^{4\sqrt{k\log_2(2k)}}\,\|\ket{v}\|_2^2 \le 2^{12\sqrt{k\log_2(2k)}}\,\|\ket{v}\|_2^2,
$$
where:
1. $\mathcal{S}_*(k) := \min\bigl\{\,2^k-1,\;\min_{2\le r\le k}(2k)^{4r-6}\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr)\bigr\}$ retains the exact cluster-dimension exponent $4r-6$ from `S2300` (which beats $2^k-1$ starting at $k = 25$, where $\mathcal{S}_*(25) = 20{,}477{,}500 < 2^{25}-1 = 33{,}554{,}431$, whereas the stepwise $r=2$ recurrence $b_t = (2t)^{4r-6} + 2b_{t-r}$ beats $2^k-1$ starting at $k = 13$, where $7{,}324 < 8{,}191$).
2. $\mathcal{S}_{\mathrm{DP}}(t)$ is the size-aware dynamic programming bound defined by $\mathcal{S}_{\mathrm{DP}}(0)=0$, $\mathcal{S}_{\mathrm{DP}}(1)=1$, and for $t \ge 2$:
   $$
   \mathcal{S}_{\mathrm{DP}}(t) := \min\left\{\,1 + 2\mathcal{S}_{\mathrm{DP}}(t-1),\;\min_{2\le r\le t}\max\left((2t)^{2r-3},\;\max_{r\le q\le \min(t,2r-2)}\bigl((2t)^{2(q-1)} + 2\mathcal{S}_{\mathrm{DP}}(t-q)\bigr)\right)\right\}.
   $$
3. Replacing the universal exponent constant $12$ (`S2301`) by $4$ holds for all $k \ge 1$ and multiplies every resulting state stabilizer rank lower bound $\chi(\ket{\psi}) = \Omega((\log_2\xi(\ket{\hat{\psi}}))^2/\log n)$ by a factor of $(12/4)^2 = 9$.

## Proof

In the greedy code-clustering process of `S2300` on $t \le k$ normalized stabilizer states $\ket{s_1},\dots,\ket{s_t}$ with operator-norm merge threshold $\eta = (2t)^{-1}$, each cluster $I_j$ of size $q = |I_j|$ is contained in a stabilizer code $\mathcal{C}_j$ of dimension $d_j \le (2t)^{2(q-1)}$. Stopping as soon as a cluster first reaches size $q \ge r$ guarantees either:
- no cluster reaches size $r$, so all clusters have size $\le r-1$, $d_j \le (2t)^{2r-4}$, and Cauchy-Schwarz across clusters gives $\xi(\ket{v}) \le t(2t)^{2r-4}\cdot 2\|\ket{v}\|_2^2 = (2t)^{2r-3}\|\ket{v}\|_2^2 \le (2k)^{4r-6}\|\ket{v}\|_2^2$; or
- the first cluster reaching size $\ge r$ was formed by merging two clusters of size $\le r-1$, so its size $q$ lies in $\{r,r+1,\dots,\min(t,2r-2)\}$ and its code dimension is at most $(2t)^{2(q-1)} \le (2k)^{4r-6}$. Since all $q$ states in this cluster lie in the $+1$ eigenspace of the code's canonical stabilizer group $H_{\mathcal{C}}$, Pauli block elimination (`S2301`) annihilates all $q$ states simultaneously under $Q_g = (I-g)/2$ ($g \in H_{\mathcal{C}}$), leaving at most $t-q$ states and giving $\Lambda_S(\ket{v})^2 \le \bigl((2t)^{2(q-1)} + 2\mathcal{S}_{\mathrm{DP}}(t-q)\bigr)\|\ket{v}\|_2^2$.

Induction on $t$ establishes $\xi(\ket{v}) \le \mathcal{S}_{\mathrm{DP}}(k)\|\ket{v}\|_2^2 \le \mathcal{S}_*(k)\|\ket{v}\|_2^2$. Finally, put $L = \log_2(2k) \ge 1$. For $1 \le k < 4L$, $\mathcal{S}_*(k) \le 2^k - 1 < 2^k$ and $k = \sqrt{k}\cdot\sqrt{k} < 2\sqrt{kL} < 4\sqrt{kL}$. For $k \ge 4L$, choosing $r = \lceil\frac{1}{2}\sqrt{k/L}\rceil \in [2,k]$ gives $r < \frac{1}{2}\sqrt{k/L} + 1$ and $\lfloor k/r\rfloor \le k/r \le 2\sqrt{kL}$, whence
$$
\log_2\mathcal{S}_*(k) \le (4r-6)L + \log_2\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr) < 4\left(\frac{1}{2}\sqrt{\frac{k}{L}}+1\right)L - 6L + 2\sqrt{kL} + 1 = 4\sqrt{kL} - 2L + 1 < 4\sqrt{kL}.
$$

## History

- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 09 and 10, Agents 09 and 10); every step checked. Remark: Thm 2.2 re-derived; constants $k=13,25$ recomputed
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N102.md`): Correct. Clustering, block elimination, DP induction, $\mathcal S_{\mathrm{DP}}\le\mathcal S_*$ and the $4\sqrt{kL}$ closure all re-derived; the numbers at $k=13,25$ hand-checked. |
