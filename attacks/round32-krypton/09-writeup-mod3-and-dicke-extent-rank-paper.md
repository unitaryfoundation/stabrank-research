# Route 09: Write-up of $\mathrm{MOD}_3$ and Dicke Extent, Fidelity, and Unconditional Stabilizer Rank Paper

**Round:** 32 (`krypton`)  
**Agent:** 09  
**Date:** 2026-10-26  
**Assigned Card Block:** `S3420`–`S3439`  
**Primary Deliverables:**
- Standalone LaTeX manuscript: `writeup/mod3_dicke_extent_rank.tex` (*"Near-Quadratic Stabilizer Rank Lower Bounds and Exact Phase Transitions for $\mathrm{MOD}_3$ and Dicke Quantum States"*, 18 pages, verified with `pdflatex`)
- Verification script: `scripts/round32_agent09_checks.py`
- Proposed ledger cards: `attacks/round32-krypton/cards-09/S3420-*.md` through `S3427-*.md`

---

## 1. Executive Summary

We have written a complete, self-contained, publication-ready standalone paper `writeup/mod3_dicke_extent_rank.tex` synthesizing the unconditional stabilizer rank, stabilizer extent, stabilizer fidelity, and full-support stabilizer rank breakthroughs for the modular Hamming-weight indicators $\mathrm{MOD}_3$ (`S1701`, `S1702`, `S2300`–`S2305`) and the $n$-qubit Dicke states $\ket{D^n_k}$ (`S0345`, `S0348`, `S2440`–`S2443`, `S2545`, `S2603`).

In the course of writing and auditing every proof from first principles, we also obtained and computationally certified (`scripts/round32_agent09_checks.py`) four new mathematical sharpenings and structural results (`S3420`–`S3427`):

1. **Sharpened State Rank–Extent Bound (`S3420`) and Clifford Rank–Norm Bound (`S3421`):**
   - In Sinha and Lovitz's Lemma 3.3 (`S2300`), the first cluster reaching size $\ge r$ is formed by merging two clusters of size $\le r-1$, so its size $q$ satisfies $r \le q \le \min(t, 2r-2)$ and its enclosing stabilizer code has dimension at most $(2t)^{2(q-1)} \le (2k)^{4r-6}$ (which Sinha–Lovitz weakened to $(2k)^{4r}$ in their Theorem 3.5). Furthermore, all $q$ states in the cluster are eliminated simultaneously by Pauli projections onto the code generators, leaving at most $t-q$ states.
   - Retaining $D_r(k) = (2k)^{4r-6}$ and optimizing the threshold $r = \lceil \frac{1}{2}\sqrt{k/\log_2(2k)}\rceil$ for $k \ge 4\log_2(2k)$ (and using $2^k-1$ for $1 \le k < 4\log_2(2k)$) proves the universal inequality
     $$\xi(\ket{v}) \le \mathcal{S}_{\mathrm{DP}}(k)\norm{\ket{v}}_2^2 \le \mathcal{S}_*(k)\norm{\ket{v}}_2^2 \le 2^{4\sqrt{k\log_2(2k)}}\norm{\ket{v}}_2^2 \qquad \forall\,k \ge 1,$$
     improving the universal exponent constant from $12$ to $4$ and **multiplying all resulting state stabilizer rank lower bounds by a factor of $(12/4)^2 = 9$**.
   - Similarly, for operators $A$ of Clifford rank $\chi_C(A) \le s$, retaining $D_r(s) = (2s)^{4r-6}$ and choosing $r = \lceil\sqrt{s/(2\log_2(2s))}\rceil$ for $s \ge 8$ proves
     $$\norm{A}_{\mathrm{op}}^2 \le \Lambda_C(A)^2 \le \mathcal{B}_{\mathrm{DP}}(s)2^{-n}\norm{A}_F^2 \le \mathcal{B}_*(s)2^{-n}\norm{A}_F^2 \le 2^{4\sqrt{2s\log_2(2s)}}2^{-n}\norm{A}_F^2 \qquad \forall\,s \ge 1,$$
     improving the universal exponent constant from $12$ to $4\sqrt{2} \approx 5.6569$ and **multiplying all resulting full-support and quadratic-phase rank lower bounds by a factor of $(12/(4\sqrt{2}))^2 = 4.5$** (e.g., $\mathrm{fs}(\ket{0^n}) \ge \frac{n^2}{64\log_2 n + 32}$ and $\mathrm{fs}(D^n_k) \ge \frac{(n-k\log_2 n)^2}{64\log_2 n + 32}$ instead of $\frac{(n-k\log_2 n)^2}{288\log_2 n + 144}$).
   - At finite rank, the stepwise $r=2$ recurrence beats $2^k-1$ starting at **$k = 13$** ($7{,}324 < 8{,}191$, compared to $k=30$ under $(2k)^{4r}$) and beats $(4^s-1)/3$ starting at **$s = 5$** ($260 < 341$).

2. **Exact Variational Duality for Real-Amplitude Dicke Probes across $c^* = 1 - 1/\sqrt{2}$ (`S3423`):**
   - Optimizing the dual witness ratio $\abs{\braket{\phi_{p,0}^{\otimes n}}{D^n_k}}^2 / F_S(\ket{\phi_{p,0}})^n$ over all real-amplitude single-qubit product states $\ket{\phi_{p,0}} = \sqrt{1-p}\ket{0}+\sqrt{p}\ket{1}$ ($p \in (0,1/2]$) yields the exact maximizer
     $$p_0^*(c) = \begin{cases} \sin^2(\pi/8) = \frac{2-\sqrt{2}}{4} & \text{if } 0 < c \le 1 - \frac{1}{\sqrt{2}}, \\[4pt] \frac{c^2}{c^2+(1-c)^2} & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2}, \end{cases}$$
     which reproduces the **exact** stabilizer fidelity decay rate $\gamma(c)$ of `S2440` across the entire interval $(0,1/2]$ and explains why the magic-state witness $\ket{H}^{\otimes n}$ remains optimal all the way up to $c^* = 2\sin^2(\pi/8) = 1 - 1/\sqrt{2}$ (extending `S2603` from $(0,\sin^2(\pi/8)]$ to $(0, 1-1/\sqrt{2}]$).

3. **Exact Variational Phase Transition for Octant Magic-State Dicke Probes at $c_M^* = \frac{3-\sqrt{3}}{4}$ (`S3424`):**
   - Optimizing the octant dual witness ratio $\abs{\braket{\phi_{p,\pi/4}^{\otimes n}}{D^n_k}}^2 / q_{\pi/4}(p)^n$ over all $p \in (0,1/2]$ reveals a **second-order phase transition at $c_M^* = \frac{3-\sqrt{3}}{4} = \frac{3}{2}p_M \approx 0.3169873$**:
     $$p^*(c) = \begin{cases} p_M = \frac{3-\sqrt{3}}{6} & \text{if } 0 < c \le \frac{3-\sqrt{3}}{4}, \\[6pt] \frac{1}{2}\left(1 - \dfrac{1-2c}{2-\sqrt{1+4c(1-c)}}\right) & \text{if } \frac{3-\sqrt{3}}{4} \le c \le \frac{1}{2}. \end{cases}$$
   - In particular, the Bravyi–Kitaev octant state $\ket{M}^{\otimes n}$ ($p_M = \frac{3-\sqrt{3}}{6} \approx 0.211325$) is the **unique exact global maximizer** not only for $c \le p_M$ (`S2603`), but across the entire interval $0 < c \le \frac{3}{2}p_M = \frac{3-\sqrt{3}}{4} \approx 0.316987$, attaining its global peak exponential extent rate $\beta_{\mathrm{oct}}(p_M) = \log_2(3-\sqrt{3}) \approx 0.342497$ at $c = p_M$. Above $c_M^*$, the closed-form algebraic optimizer $p^*(c)$ strictly improves on the diagonal heuristic $p = c$ of `S2441` for every $c \in (p_M, 1/2)$.

4. **Explicit Finite-$n$ Crossover Thresholds (`S3422`, `S3425`, `S3426`, `S3427`):**
   - Using the size-aware DP recurrences $\mathcal{S}_{\mathrm{DP}}(k)$ and $\mathcal{B}_{\mathrm{DP}}(s)$, we determine the exact finite-$n$ crossover points where the unconditional lower bounds beat the linear lower bounds and where they exceed $n$ (see Section 5 below).

---

## 2. Structure of the Manuscript (`writeup/mod3_dicke_extent_rank.tex`)

The manuscript is organized into 5 sections (692 lines of LaTeX, compiling to 18 pages):

1. **Section 1 (`\section{Introduction}`):**
   - Defines exact stabilizer rank $\chi(\ket{\psi})$, $\ell_2$-approximate stabilizer rank $\chi_\delta(\ket{\hat{\psi}})$, full-support stabilizer rank $\mathrm{fs}(\ket{\psi})$, real quadratic-phase rank $R_2(\psi)$, stabilizer extent $\xi(\ket{\psi}) = \Lambda_S(\ket{\psi})^2$, stabilizer fidelity $F_S(\ket{\hat{\psi}})$, and the fundamental dual witness inequality $\xi(\ket{\psi}) \ge \abs{\braket{\hat{\phi}}{\psi}}^2 / F_S(\ket{\hat{\phi}})$.
   - Places the paper in the context of the $\mathrm{MOD}_3$ challenge of Peleg–Shpilka–Volk and Labib (`S1702`), the Dicke state family $\ket{D^n_k}$, and the Sinha–Lovitz breakthrough (`S2300`–`S2305`).
   - States the five main theorems in full detail: Theorem 1.1 ($\mathrm{MOD}_3$ and $\widehat{\mathrm{MOD}}_3$), Theorem 1.2 (Dicke fidelity constant $C_k \le (\sqrt{2}+1)^{2k}$ and $c^* = 1-1/\sqrt{2}$ phase transition), Theorem 1.3 (Octant magic-state probes, $c_M^* = \frac{3-\sqrt{3}}{4}$ phase transition, and two-parameter extent law), Theorem 1.4 (Unconditional Dicke stabilizer rank, subcube projection boost, and fixed-$k$ extent barrier), and Theorem 1.5 (Unconditional $\Omega(n^2/\log n)$ full-support rank of fixed-weight Dicke states and local-on-flat sparsity obstruction).

2. **Section 2 (`\section{Exponential Stabilizer Extent and Sharp Approximation Threshold for $\MOD_3$ and $\widehat{\MOD}_3$}`):**
   - Proves Lemma 2.1 (Code Merging and State Clustering Dichotomy, `S2300`), Theorem 2.2 (Pauli Block Elimination and Sharpened Subexponential Rank–Extent Bound with $\mathcal{S}_{\mathrm{DP}}(k)$, $\mathcal{S}_*(k)$, and universal exponent $4\sqrt{k\log_2(2k)}$, `S2301`, `S3420`), and Lemma 2.3 (Uniform Stabilizer-Span Capture and Robust Rank–Fidelity Bound, `S2305`).
   - Proves Lemma 2.4 (`S1701`): self-contained slice-induction proof that the $30^\circ$-equatorial state $\ket{\hat{\psi}_3} = \frac{\ket{0}+e^{2\pi i/3}\ket{1}}{\sqrt{2}}$ has exact multiplicative stabilizer fidelity $F_S(\ket{\hat{\psi}_3}^{\otimes n}) = \cos^{2n}(\pi/12) = (8-4\sqrt{3})^{-n}$.
   - Proves Theorem 1.1 (`S1702`, `S2304`, `S3422`): exponential coefficient mass $\sum_i\abs{c_i}2^{-\mathrm{codim}(A_i)/2} \ge \delta_j(\sqrt{6}-\sqrt{2})^n$, extent $\xi(\hat{t}^{(n)}_{3,j}) \ge \delta_j(8-4\sqrt{3})^n$, exact rank $\chi(t^{(n)}_{3,j}) = \chi(H^{\otimes n}\hat{t}^{(n)}_{3,j}) \ge \frac{(\log_2(8-4\sqrt{3}))^2}{32+o(1)}\frac{n^2}{\log_2 n}$, and the sharp approximation phase transition at $\delta = \sqrt{1-\delta_j} \to \sqrt{2/3}$ via the augmented subspace $V' = V + \mathrm{span}\{\ket{+}^{\otimes n}\}$ and character decomposition $\ket{u_j} = \frac{1}{3\sqrt{\delta_j}}(\bar{\zeta}^j\ket{\hat{\psi}_3}^{\otimes n} + \zeta^j\ket{\bar{\hat{\psi}}_3}^{\otimes n})$.

3. **Section 3 (`\section{Universal Dicke Stabilizer Fidelity Constant and the $c^* = 1 - 1/\sqrt{2}$ Phase Transition}`):**
   - Proves Lemma 3.1 (`S0345`, `S0348`): variational flat formula $F_S(\ket{\Lambda}) = \abs{\Lambda}^{-1}\max_A 2^{-\dim A}\abs{A\cap\Lambda}^2$ and RREF pivot-coordinate bound $\abs{A\cap\Lambda_k} \le \binom{d}{\le k}$.
   - Proves Theorem 1.2 (`S2440`, `S2603`, `S3423`): Chernoff–binomial optimization $2^{-d}\binom{d}{\le k}^2 \le x^{-2k}((1+x)^2/2)^d$ at $x = \sqrt{2}-1$ giving $C_k \le (\sqrt{2}+1)^{2k} = (3+2\sqrt{2})^k$, two-sided finite-$n$ sandwich via subcube parity flats $A_m$ of dimension $m-1$, exact asymptotic rate $\gamma(c)$ with its second-order phase transition at $c^* = 1 - 1/\sqrt{2}$ and peak $\log_2(4-2\sqrt{2})$ at $c_* = \sin^2(\pi/8)$, and exact variational duality with real-amplitude product probes $\ket{\phi_{p,0}}^{\otimes n}$.

4. **Section 4 (`\section{Octant Magic-State Probes and Exact Asymptotic Scaling of Dicke Stabilizer Extent}`):**
   - Proves Theorem 1.3 (`S2441`, `S2603`, `S3424`): global phase factorization $\abs{\braket{\phi_{p,\alpha}^{\otimes n}}{D^n_k}}^2 = \binom{n}{k}p^k(1-p)^{n-k}$ on the homogeneous layer $\Lambda_k$, single-qubit octant fidelity $q_{\pi/4}(p) = \max(1-p, \frac{1}{2}+\sqrt{p(1-p)/2}) \le \cos^2(\pi/8)$ uniquely minimized at $p_M = \frac{3-\sqrt{3}}{6}$, exact variational solution $p^*(c)$ with its second-order phase transition at $c_M^* = \frac{3-\sqrt{3}}{4} = \frac{3}{2}p_M$, and the uniform two-parameter scaling law $\log_2\xi(\ket{D^n_k}) = \Theta(k_*\log_2(2n/k_*))$.

5. **Section 5 (`\section{Unconditional Stabilizer Rank and Full-Support Rank of Dicke States}`):**
   - Proves Theorem 1.4 (`S2442`, `S2443`, `S3425`): exact and approximate stabilizer rank bounds across all regimes, the combinatorial subcube projection boost onto $\ket{1^m}$ down to $c' = \sin^2(\pi/8)$ (bypassing fidelity multiplicativity), and the fixed-$k$ global extent barrier $\xi(\ket{D^n_k}) \le \binom{n}{k}$.
   - Proves Lemma 5.1 (`S2302`, `S2303`, `S3421`): self-contained proof of the Clifford rank–norm inequality via the $2n$-qubit Choi–Bell state $\ket{A}\rangle$, entanglement deficit $a(\ket{s}) = n - \log_2\mathrm{SR}(\ket{s})$, and the sharpened exponent $4\sqrt{2s\log_2(2s)}$.
   - Proves Theorem 1.5 (`S2545`, `S3426`): $\mathrm{fs}(D^n_k) \ge \frac{(n-k\log_2 n)^2}{64\log_2 n + 32} = \Omega(n^2/\log n)$, $\mathrm{fs}(W_m\otimes W_m) = \Omega(m^2/\log m)$, and the local-on-flat cluster sparsity bound on any $d$-dimensional affine flat $A$.
   - Concludes in Subsection 5.3 (`S3427`) with explicit non-asymptotic crossover tables.

---

## 3. Mathematical Details of the New Sharpened Bounds (`S3420`–`S3424`)

### 3.1. Sharpened State Rank–Extent Hierarchy (`S3420`)

In Lemma 3.3 of Sinha–Lovitz (`S2300`), a collection of $t \le k$ stabilizer states is iteratively merged whenever $\norm{P_i P_j}_{\mathrm{op}} \ge (2t)^{-1}$. Each merge of clusters of sizes $q_1, q_2$ multiplies the code dimension bound by $(2t)^2$, so a cluster of size $q$ has code dimension $d \le (2t)^{2(q-1)}$. Stopping as soon as a cluster reaches size $q \ge r$ guarantees:
- If no cluster reaches size $r$, every cluster has size $\le r-1$, so $d_j \le (2t)^{2r-4}$ and $\xi(\ket{v}) \le t(2t)^{2r-4}\cdot 2\norm{\ket{v}}_2^2 = (2t)^{2r-3}\norm{\ket{v}}_2^2$.
- If a cluster reaches size $q \ge r$, it was formed by merging two clusters of size $\le r-1$, so $q \in \{r, r+1, \dots, \min(t, 2r-2)\}$ and its code dimension satisfies
  $$D \le (2t)^{2(q-1)} \le (2k)^{2(2r-3)} = (2k)^{4r-6}.$$

Eliminating all $q$ states in this code simultaneously via Pauli block elimination (`S2301`) yields the size-aware dynamic programming bound $\mathcal{S}_{\mathrm{DP}}(t)$ (`eq:S-DP` in the paper) and the closed-form bound
$$\mathcal{S}_*(k) := \min\left\{\,2^k-1,\;\min_{2\le r\le k}(2k)^{4r-6}\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr)\right\}.$$
Putting $L = \log_2(2k) \ge 1$:
- For $1 \le k < 4L$, $\log_2\mathcal{S}_*(k) < k = \sqrt{k}\cdot\sqrt{k} < 2\sqrt{kL} < 4\sqrt{kL}$.
- For $k \ge 4L$, choosing $r = \bigl\lceil\frac{1}{2}\sqrt{k/L}\bigr\rceil \ge 2$ gives $r < \frac{1}{2}\sqrt{k/L} + 1$ and $\lfloor k/r\rfloor \le 2\sqrt{kL}$, so
  $$\log_2\mathcal{S}_*(k) < 4\left(\frac{1}{2}\sqrt{\frac{k}{L}}+1\right)L - 6L + 2\sqrt{kL} + 1 = 4\sqrt{kL} - 2L + 1 < 4\sqrt{kL}.$$
Thus $\xi(\ket{v}) \le 2^{4\sqrt{k\log_2(2k)}}\norm{\ket{v}}_2^2$ for **all** $k \ge 1$.

### 3.2. Sharpened Clifford Rank–Norm Hierarchy (`S3421`)

In the Clifford setting, each Pauli projection $Q_g = (I-g)/2$ increases the entanglement deficit $a(\ket{s})$ by at most $1$, multiplying the $\Lambda_{\mathcal{M}}^2$ induction weight by $2\cdot 2 = 4$ instead of $2$. This yields the size-aware DP bound $\mathcal{B}_{\mathrm{DP}}(s)$ and the closed-form bound
$$\mathcal{B}_*(s) := \min\left\{\,\frac{4^s-1}{3},\;\min_{2\le r\le s}(2s)^{4r-6}\frac{4^{\lfloor s/r\rfloor+1}-1}{3}\right\}.$$
Putting $L = \log_2(2s) \ge 1$:
- For $1 \le s \le 7$, $\log_2\mathcal{B}_*(s) < 2s - \log_2 3 < 4\sqrt{2sL}$.
- For $s \ge 8$, choosing $r = \bigl\lceil\sqrt{s/(2L)}\bigr\rceil \ge 2$ gives $r < \sqrt{s/(2L)}+1$ and $2\lfloor s/r\rfloor \le 2\sqrt{2sL}$, so
  $$\log_2\mathcal{B}_*(s) < 4\left(\sqrt{\frac{s}{2L}}+1\right)L - 6L + 2\sqrt{2sL} + \log_2\frac{4}{3} = 4\sqrt{2sL} - 2L + \log_2\frac{4}{3} < 4\sqrt{2sL}.$$
Thus $\Lambda_C(A)^2 \le 2^{4\sqrt{2s\log_2(2s)}}2^{-n}\norm{A}_F^2$ for **all** $s \ge 1$.

### 3.3. Exact Variational Phase Transition for Octant Probes (`S3424`)

For $c \in (0,1/2]$ and $p \in (0,1/2]$, the single-qubit octant witness rate is
$$R_{\mathrm{oct}}(c,p) = H_2(c) + c\log_2 p + (1-c)\log_2(1-p) - \log_2 q_{\pi/4}(p), \qquad q_{\pi/4}(p) = \max\left(1-p,\;\frac{1}{2}+\sqrt{\frac{p(1-p)}{2}}\right).$$
- For $p \in (0, p_M]$ ($p_M = \frac{3-\sqrt{3}}{6}$), $q_{\pi/4}(p) = 1-p$, so $R_{\mathrm{oct}}(c,p) = H_2(c) - c\log_2\frac{1-p}{p}$, which is strictly increasing in $p$ for every $c > 0$.
- For $p \in [p_M, 1/2]$, writing $s = \sqrt{p(1-p)/2}$, we have $q_{\pi/4}(p) = \frac{1}{2}+s$ and
  $$(\ln 2)\frac{\partial R_{\mathrm{oct}}(c,p)}{\partial p} = \frac{1}{p(1-p)}\left(c - \frac{p+s}{1+2s}\right).$$
  Since $f(p) := \frac{p+s}{1+2s}$ is strictly increasing on $[p_M, 1/2]$ with
  $$f(p_M) = \frac{p_M + s_M}{1 + 2s_M} = \frac{1/2}{2(1-p_M)} = \frac{3}{2(3+\sqrt{3})} = \frac{3-\sqrt{3}}{4} = \frac{3}{2}p_M =: c_M^* \approx 0.3169873,$$
  we obtain:
  1. For $0 < c \le c_M^* = \frac{3-\sqrt{3}}{4}$, $\frac{\partial R_{\mathrm{oct}}}{\partial p} < 0$ on $(p_M, 1/2]$, so the unique global maximizer is pinned at the corner $p^*(c) = p_M = \frac{3-\sqrt{3}}{6}$, with rate $\beta_{\mathrm{oct}}(c) = H_2(c) - \log_2(2+\sqrt{3})\,c$.
  2. For $c_M^* \le c \le 1/2$, the unique global maximizer $p^*(c) \in [p_M, 1/2]$ solves $f(p) = c$. Setting $z = 1-2p$ and $\gamma = 1-2c$ reduces $f(p) = c$ to $(2+\gamma^2)z^2 - 4\gamma z + \gamma^2 = 0$, giving
     $$p^*(c) = \frac{1}{2}\left(1 - \frac{1-2c}{2-\sqrt{1+4c(1-c)}}\right).$$

| Relative weight $c$ | Diagonal rate $R_{\mathrm{oct}}(c,c)$ (`S2441`) | $\ket{M}^{\otimes n}$ rate $R_{\mathrm{oct}}(c,p_M)$ | Exact optimal probe $p^*(c)$ | Exact optimal rate $\beta_{\mathrm{oct}}(c)$ |
|---:|---:|---:|---:|---:|
| $0.050000$ | $0.068652$ | $0.191408$ | $0.211325 = p_M$ | **$0.191408$** |
| $0.100000$ | $0.163109$ | $0.279013$ | $0.211325 = p_M$ | **$0.279013$** |
| $0.146447 = \sin^2(\pi/8)$ | $0.244862$ | $0.323791$ | $0.211325 = p_M$ | **$0.323791$** |
| $0.200000$ | $0.326455$ | $0.341963$ | $0.211325 = p_M$ | **$0.341963$** |
| $0.211325 = p_M$ | $0.342497$ | $0.342497$ | $0.211325 = p_M$ | **$0.342497$** (global peak) |
| $0.250000$ | $0.329258$ | $0.336319$ | $0.211325 = p_M$ | **$0.336319$** |
| $0.292893 = 1-1/\sqrt{2}$ | $0.308935$ | $0.316879$ | $0.211325 = p_M$ | **$0.316879$** |
| $0.316987 = c_M^*$ | $0.295843$ | $0.301641$ | $0.211325 = p_M$ | **$0.301641$** (phase transition) |
| $0.350000$ | $0.277270$ | $0.276878$ | $0.250869$ | **$0.279784$** |
| $0.400000$ | $0.250806$ | $0.231020$ | $0.321024$ | **$0.251660$** |
| $0.450000$ | $0.231753$ | $0.176382$ | $0.404870$ | **$0.231926$** |
| $0.500000$ | $0.228447$ | $0.112582$ | $0.500000$ | **$0.228447$** |

---

## 4. Explicit Finite-$n$ Crossover Tables (`S3422`, `S3425`, `S3426`, `S3427`)

All numbers below are certified by `scripts/round32_agent09_checks.py` (run under `scripts/run_capped.py --gib 4 --floor 6`, exit code 0, peak RSS `0.02 GiB`):

### 4.1. State Rank–Extent and Clifford Rank–Norm Crossovers Against Single-State Elimination

| Measure | Bound Variant | First beats $2^k-1$ or $(4^s-1)/3$ at | Value vs.\ Single-State Bound |
|---|---|---:|---|
| State extent $\xi(\ket{v})$ | Stepwise $r=2$ with $D_r = (2t)^{4r-6}$ | **$k = 13$** | $7{,}324 < 8{,}191$ |
| State extent $\xi(\ket{v})$ | Closed-form $\mathcal{S}_*(k)$ with $D_r = (2k)^{4r-6}$ | **$k = 25$** | $20{,}477{,}500 < 33{,}554{,}431$ |
| State extent $\xi(\ket{v})$ | Unsharpened $(2k)^{4r}(2^{\lfloor k/r\rfloor+1}-1)$ (`S2301`) | $k = 59$ | $3.62\times 10^{17} < 5.76\times 10^{17}$ |
| Clifford norm $\Lambda_C(A)^2$ | Stepwise $r=2$ with $D_r = (2t)^{4r-6}$ | **$s = 5$** | $260 < 341$ |
| Clifford norm $\Lambda_C(A)^2$ | Closed-form $\mathcal{B}_*(s)$ with $D_r = (2s)^{4r-6}$ | **$s = 11$** | $660{,}660 < 1{,}398{,}101$ |

### 4.2. Finite-$n$ Stabilizer Rank and Full-Support Rank Thresholds

| Target Family | Complexity Measure | Linear Reference Bound | Beats Linear at ($\mathcal{S}_{\mathrm{DP}}$ / $\mathcal{B}_{\mathrm{DP}}$) | Beats Linear at ($\mathcal{S}_*$ / $\mathcal{B}_*$) | Beats $> n$ at ($\mathcal{S}_{\mathrm{DP}}$ / $\mathcal{B}_{\mathrm{DP}}$) | Beats $> n$ at ($\mathcal{S}_*$ / $\mathcal{B}_*$) |
|---|---|---|---:|---:|---:|---:|
| $\ket{0^n}$ / $\mathrm{AND}_n$ | $\mathrm{fs}(\ket{0^n})$ | $\lfloor n/2\rfloor + 1$ | **$n = 3$** ($\ge 3$) | $n = 3$ ($\ge 3$) | **$n = 44$** ($\ge 45$) | $n = 51$ ($\ge 52$) |
| $D^n_1 = W_n$ | $\mathrm{fs}(D^n_1)$ | $\lceil n/2\rceil$ | **$n = 2$** ($\ge 2$) | $n = 2$ ($\ge 2$) | **$n = 61$** ($\ge 62$) | $n = 69$ ($\ge 70$) |
| $D^n_2$ | $\mathrm{fs}(D^n_2)$ | $\lceil(n-1)/2\rceil$ | **$n = 21$** ($\ge 11$) | $n = 29$ ($\ge 15$) | **$n = 77$** ($\ge 78$) | $n = 84$ ($\ge 85$) |
| $D^n_3$ | $\mathrm{fs}(D^n_3)$ | $\lceil(n-2)/2\rceil$ | **$n = 28$** ($\ge 14$) | $n = 34$ ($\ge 17$) | **$n = 93$** ($\ge 94$) | $n = 99$ ($\ge 100$) |
| $D^n_5$ | $\mathrm{fs}(D^n_5)$ | $\lceil(n-4)/2\rceil$ | **$n = 42$** ($\ge 20$) | $n = 56$ ($\ge 27$) | **$n = 113$** ($\ge 114$) | $n = 132$ ($\ge 133$) |
| $\ket{D^n_{\lfloor n/5\rfloor}}$ ($c=1/5$) | $\chi(\ket{D^n_{\lfloor n/5\rfloor}})$ | $\lceil(n-k+1)/2\rceil$ | **$n = 66$** ($\ge 28$) | $n = 96$ ($\ge 40$) | **$n = 426$** ($\ge 427$) | $n = 472$ ($\ge 473$) |
| $\ket{D^n_{\lfloor n/3\rfloor}}$ ($c=1/3$) | $\chi(\ket{D^n_{\lfloor n/3\rfloor}})$ | $\lceil(n-k+1)/2\rceil$ | **$n = 79$** ($\ge 28$) | $n = 121$ ($\ge 42$) | **$n = 695$** ($\ge 696$) | $n = 793$ ($\ge 794$) |
| $\ket{D^n_{\lfloor n/7\rfloor}}$ ($c=1/7$) | $\chi(\ket{D^n_{\lfloor n/7\rfloor}})$ | $\lceil(n-k+1)/2\rceil$ | **$n = 91$** ($\ge 41$) | $n = 119$ ($\ge 53$) | **$n = 504$** ($\ge 505$) | $n = 553$ ($\ge 554$) |
| $\ket{D^n_{n/2}}$ ($c=1/2$, even $n$) | $\chi(\ket{D^n_{n/2}})$ | $\lceil(n/2+1)/2\rceil$ | **$n = 94$** ($\ge 25$) | $n = 154$ ($\ge 40$) | **$n = 1{,}246$** ($\ge 1{,}247$) | $n = 1{,}366$ ($\ge 1{,}367$) |
| $t^{(n)}_{3,j},\,H^{\otimes n}\hat{t}^{(n)}_{3,j}$ | $\chi(t^{(n)}_{3,j})$ | $1$ (or $n$) | **$n = 16$** ($\ge 2$) | $n = 16$ ($\ge 2$) | **$n = 9{,}283$** ($\ge 9{,}284$) | $n = 10{,}288$ ($\ge 10{,}289$) |

---

## 5. Proposed Ledger Cards (`attacks/round32-krypton/cards-09/`)

We propose 8 ledger cards in our assigned block `S3420`–`S3439`:
- `S3420` (`theorem`, `proved`, `high`): *Sharpened Pauli block elimination and universal exponent 4 for state rank-extent*
- `S3421` (`theorem`, `proved`, `high`): *Sharpened Clifford rank-norm inequality with universal exponent 4 sqrt 2*
- `S3422` (`theorem`, `proved`, `high`): *Sharpened MOD_3 stabilizer rank lower bounds and explicit finite-n thresholds*
- `S3423` (`proposition`, `proved`, `normal`): *Variational duality of real-amplitude product probes and Dicke stabilizer fidelity*
- `S3424` (`theorem`, `proved`, `high`): *Exact variational octant phase transition at (3-sqrt(3))/4 for Dicke stabilizer extent*
- `S3425` (`theorem`, `proved`, `high`): *Sharpened Dicke stabilizer rank lower bounds and finite-n crossover thresholds*
- `S3426` (`theorem`, `proved`, `high`): *Sharpened 1/64 full-support stabilizer rank and local-on-flat bounds for Dicke states*
- `S3427` (`computation`, `proved`, `normal`): *Computational verification of DP rank-extent recurrences and finite-n crossovers*
