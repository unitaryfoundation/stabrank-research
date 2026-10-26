# Round 31 (Branch `argon`) — Route 16: Computational Audit of Diagonal-Clifford Full-Support Reduction, $\varpi$-Adic 3-Cell Parity & Locking, Dicke Product-State Extent, and Column-Multiplicity Graph Structure

**Agent:** 16  
**Assigned ID Block:** `S2600–S2619`  
**Cards Produced:** `S2600`, `S2601`, `S2602`, `S2603`, `S2604`, `S2605`, `S2606`  
**Verification Script:** `scripts/round31_argon_audit.py` (executed via `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/round31_argon_audit.py`, peak RSS `0.14 GiB`, runtime `24.39s`).

---

## Executive Summary

We design and execute a memory-capped verification suite (`scripts/round31_argon_audit.py`) auditing four foundational ingredients of the Round 31 Sinha–Lovitz integration and Dicke super-quadratic lower-bound program across $n \le 8$:

1. **Diagonal-Clifford Simultaneous Full-Support Reduction ($F = H^{\otimes n} D_B$, §1, `S2600`–`S2601`):**
   - We prove and numerically confirm on $n = 3, 4, 5$ (averaging over all $2^{n(n+1)/2}$ binary symmetric matrices $B \in \mathrm{Sym}_n(\mathbb{F}_2)$) that for any stabilizer state $|s\rangle$ whose computational support $A = x_0 + U$ has codimension $t_0 = n - \dim U$, the support codimension $t(H^{\otimes n}D_B|s\rangle)$ satisfies the **exact** identity
     $$\mathbb{E}_{B \in \mathrm{Sym}_n(\mathbb{F}_2)}\left[2^{t(H^{\otimes n} D_B |s\rangle)}\right] = 2 - 2^{t_0 - n} < 2.$$
   - Furthermore, $t(H^{\otimes n} D_B |s\rangle) = \dim_{\mathbb{F}_2}\ker(P_U B|_U - A_s)$ has the exact nullity distribution of a uniformly random symmetric $d \times d$ binary matrix ($d = n - t_0$). Whenever $t_0 \ge 1$, the diagonal-Clifford expectation $2 - 2^{t_0 - n}$ is **strictly smaller** than Sinha–Lovitz's full-Clifford average $\frac{2^{n+1}}{2^n+1} = 2 - \frac{2}{2^n+1}$ (Lemma A.2 / Proposition B.1 of `literature/2610.06819v1.pdf`).
   - Across $2000$ random trials per pair $(n, k)$ for $3 \le n \le 8$ and $2 \le k \le 10$, a single uniformly random $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ achieves $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$ with empirical probability **$58.2\%$ to $81.2\%$**.

2. **Even-Top-Multiplicity & 3-Cell Phase-Atom Locking over $R = \mathbb{Z}_{(2)}[i]$ (§2, `S2602`):**
   - Exhaustive enumeration over all unit classes $u_l \in (R/\varpi^4 R)^\times$ and phases $\tau_l \in \mu_4 = \{\pm 1, \pm i\}$ confirms with $0$ exceptions that for every odd $m \in \{1, 3, 5\}$, $\sum_{l=1}^m u_l \tau_l \equiv 1 \not\equiv 0 \pmod{\varpi}$ ($\varpi = 1+i$).
   - Consequently, at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $H_{\mathrm{deep}}(x) \ne \emptyset$, the number $m_{\mathrm{top}}(x)$ of active deep pieces achieving the maximum $\varpi$-adic depth $e_{\max}(x) = \max_{l \in H_{\mathrm{deep}}(x)} (-v_\varpi(c_l)) \ge e_{\mathrm{sh}}+1$ **must be even**.
   - In particular, every non-empty deep 3-cell $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ must have valuation profile $e_1 = e_2 =: e > e_3$ ($\Delta := e - e_3 \ge 1$). Moreover, when $e \ge e_{\mathrm{sh}}+3$:
     - For $\Delta = 1$, $\zeta_{12}(x) = \bar{\tau}_{l_1}(x)\tau_{l_2}(x)$ is locked to **at most 2 antipodal phase atoms** $\{\pm \zeta_0\} \subseteq \mu_4$.
     - For $\Delta = 2$, because $\varpi^2 u_3 \bar{\tau}_{l_1}(x)\tau_{l_3}(x) \equiv \varpi^2 \pmod{\varpi^3}$ is invariant across all units and $\mu_4$ phases, $\zeta_{12}(x)$ is locked to a **single relative phase atom** $\zeta_* = -\zeta_0 \in \mu_4$ (the unique atom where $v_\varpi(u_1 + u_2 \zeta) = 2$).
     - For $\Delta \ge 3$, $\zeta_{12}(x)$ is locked to the **single relative phase atom** $\zeta_0 \in \mu_4$ (where $v_\varpi(u_1 + u_2 \zeta) \ge 3$).

3. **Dicke State Stabilizer Fidelity & Product-State Extent Witness (§3, `S2603`):**
   - Optimizing the product-state witness $|\phi_c\rangle^{\otimes n} = (\sqrt{1-c}|0\rangle + \sqrt{c}|1\rangle)^{\otimes n}$ against $|D^n_k\rangle$ via Sinha–Lovitz Lemma 2.13 and Proposition 6.3 yields the exact magic crossover parameter
     $$c_* = \frac{2-\sqrt{2}}{4} = \sin^2(\pi/8) \approx 0.1464466094, \qquad F_S(|\phi_{c_*}\rangle) = 1 - c_* = \cos^2(\pi/8) \approx 0.8535533906,$$
     giving optimal exponential base $\alpha_* = 1/F_S(|\phi_{c_*}\rangle) = 4 - 2\sqrt{2} = \sec^2(\pi/8) \approx 1.1715728753$ ($\log_2 \alpha_* \approx 0.2284466968$).
   - Crucially, because $F_S(|\phi_{c_*}\rangle)^n = (1-c_*)^n$ cancels the $(1-c_*)^n$ factor in $|\langle \phi_{c_*}^{\otimes n} | D^n_k\rangle|^2 = \binom{n}{k} c_*^k (1-c_*)^{n-k}$ for **every** $k$ and $n$, we obtain the exact closed-form stabilizer extent lower bound
     $$\xi(|D^n_k\rangle) \ge \binom{n}{k} \left(\frac{c_*}{1-c_*}\right)^k = \binom{n}{k} (\sqrt{2}-1)^{2k} = \binom{n}{k} (3 - 2\sqrt{2})^k \qquad \forall\, 0 \le k \le n,$$
     which is the exact global maximum of $|\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 / F_S(|\phi_c\rangle)^n$ over $c \in (0, 1/2]$ whenever $k \le c_* n$ (establishing $\xi(|D^n_k\rangle) = \Theta_k(n^k)$ for all fixed $k \ge 1$, and $\chi(|D^n_{\lfloor cn\rfloor}\rangle) = \Omega(n^2/\log n)$ via Sinha–Lovitz Theorem 3.5).

4. **Column-Multiplicity & Graph Structure of $A \cap \Lambda_2$ and $A \cap \Lambda_3$ (§4, `S2604`–`S2606`):**
   - For any affine flat $A = \{x \in \mathbb{F}_2^n : Mx = b\}$ of dimension $d = n - r$ with column classes $C_v = \{i \in [n] : M e_i = v\}$ ($m_v = |C_v|$), we prove and computationally verify across $14{,}400$ flats on $n = 5, 6, 7$ ($0$ exceptions) that $A \cap \Lambda_2$ is the vertex-disjoint union of cliques $\bigsqcup_v K_{C_v}$ when $b = 0$ ($|A \cap \Lambda_2| = \sum_v \binom{m_v}{2} \le \binom{d+1}{2}$) and the vertex-disjoint union of complete bipartite graphs $\bigsqcup_{\{v, v+b\}} K_{C_v, C_{v+b}}$ when $b \ne 0$ ($|A \cap \Lambda_2| = \sum_{\{v, v+b\}} m_v m_{v+b} \le \lfloor (d+2)^2/4 \rfloor$).
   - Consequently, for all $d \ge 3$ and all $n \ge d$, $|A \cap \Lambda_2| \le \binom{d+1}{2}$ and the outside-layer protrusion satisfies $|A \setminus \Lambda_2| \ge 2^d - \binom{d+1}{2}$. We also prove and verify the exact column-class decomposition formula for $|A \cap \Lambda_3|$ and the universal column-multiplicity bound $|A \cap \Lambda_k| \le \frac{m_{\max}(A)}{k}\binom{n}{k-1}$.

---

<a id="sec-1"></a>
## 1. Diagonal-Clifford Simultaneous Full-Support Reduction (`S2600`, `S2601`)

### 1.1 Proof of the Exact Expectation Formula (`S2600`)

**Lemma 1.1 (`S2600`).** *Let $|s\rangle$ be a normalized $n$-qubit stabilizer state whose computational support $A = x_0 + U \subseteq \mathbb{F}_2^n$ has dimension $d = \dim_{\mathbb{F}_2} U$ and codimension $t_0 = n - d$. For each symmetric matrix $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, let $D_B$ be the diagonal Clifford unitary*
$$D_B |x\rangle = i^{\sum_{j=1}^n B_{jj} x_j + 2 \sum_{1 \le j < \ell \le n} B_{j\ell} x_j x_\ell} |x\rangle,$$
*and let $t(H^{\otimes n} D_B |s\rangle)$ denote the codimension of the computational support of $H^{\otimes n} D_B |s\rangle$. Then*
$$\mathbb{E}_{B \in \mathrm{Sym}_n(\mathbb{F}_2)}\left[2^{t(H^{\otimes n} D_B |s\rangle)}\right] = 2 - 2^{t_0 - n} < 2.$$

*Proof.* By Lemma A.1(iii) of Sinha–Lovitz (`literature/2610.06819v1.pdf`), for any stabilizer state $|\psi\rangle$, $2^{t(|\psi\rangle)} = |G_\psi \cap \mathcal{Z}_n|$, where $G_\psi \le \overline{\mathcal{P}}_n$ is the phase-free stabilizer group of $|\psi\rangle$. Since conjugation by $H^{\otimes n}$ exchanges $\mathcal{Z}_n = \{\overline{Z^u} : u \in \mathbb{F}_2^n\}$ and $\mathcal{X}_n = \{\overline{X^u} : u \in \mathbb{F}_2^n\}$, we have
$$\overline{Z^u} \in G_{H^{\otimes n} D_B |s\rangle} \iff \overline{X^u} \in G_{D_B |s\rangle} \iff \overline{D_B^\dagger X^u D_B} \in G_s.$$
In symplectic coordinates $(u, v) \in \mathbb{F}_2^n \times \mathbb{F}_2^n$ representing the phase-free Pauli class $\overline{X^u Z^v}$, conjugation by $S_j$ ($B_{jj}=1$) sends $\overline{X_j} \mapsto \overline{X_j Z_j}$ and conjugation by $CZ_{j\ell}$ ($B_{j\ell}=1$) sends $\overline{X_j} \mapsto \overline{X_j Z_\ell}$, so $\overline{D_B^\dagger X^u D_B} = (u, Bu)$.

On the other hand, for a stabilizer state $|s\rangle$ supported on $A = x_0 + U$ with $\dim U = d = n - t_0$, the projection of $G_s \subseteq \mathbb{F}_2^n \times \mathbb{F}_2^n$ onto the first ($X$) coordinate is $U$, its intersection with $\{0\} \times \mathbb{F}_2^n$ is $\{0\} \times U^\perp$ ($|U^\perp| = 2^{t_0}$), and for each $u \in U$ the fiber $\{v \in \mathbb{F}_2^n : (u, v) \in G_s\}$ is an affine coset $v_s(u) + U^\perp$ of size $2^{t_0}$ (where $u \mapsto v_s(u) \bmod U^\perp$ is the symmetric linear map induced by the quadratic phase of $|s\rangle$ on $U$). Hence
$$2^{t(H^{\otimes n} D_B |s\rangle)} = |\{u \in U : Bu \in v_s(u) + U^\perp\}| = \sum_{u \in U} \mathbf{1}_{Bu \in v_s(u) + U^\perp}.$$
For $u = 0$, $B \cdot 0 = 0 \in U^\perp$ with probability $1$. For any $u \in U \setminus \{0\}$, pick an index $j_0 \in [n]$ with $u_{j_0} = 1$; as the $j_0$-th row $(B_{j_0, 1}, \dots, B_{j_0, n})$ varies uniformly over $\mathbb{F}_2^n$ with all other entries of $B$ held fixed, the vector $Bu \in \mathbb{F}_2^n$ ranges uniformly over $\mathbb{F}_2^n$. Therefore, for every $u \in U \setminus \{0\}$,
$$\Pr_{B \in \mathrm{Sym}_n(\mathbb{F}_2)}\left[Bu \in v_s(u) + U^\perp\right] = \frac{|v_s(u) + U^\perp|}{2^n} = \frac{2^{t_0}}{2^n} = 2^{t_0 - n}.$$
By linearity of expectation over the $|U \setminus \{0\}| = 2^{n - t_0} - 1$ non-zero vectors of $U$,
$$\mathbb{E}_B\left[2^{t(H^{\otimes n} D_B |s\rangle)}\right] = 1 + (2^{n - t_0} - 1) 2^{t_0 - n} = 2 - 2^{t_0 - n} < 2.$$
Finally, given $k$ stabilizer states $|s_1\rangle, \dots, |s_k\rangle$, $\mathbb{E}_B\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}\right] = 2k - \sum_{i=1}^k 2^{t_{0,i}-n} < 2k$. Since $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}$ is an integer, at least one $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ satisfies $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$. Expanding each $H^{\otimes n} D_B |s_i\rangle$ into $2^{t_i}$ full-support diagonal-Clifford states via Sinha–Lovitz Lemma A.1(ii) completes the proof. $\blacksquare$

### 1.2 Computational Verification on $n = 3, 4, 5$ and $k$-Tuples on $n = 3, \dots, 8$ (`S2601`)

Table 1A records the exact average over all $2^{n(n+1)/2}$ symmetric matrices $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ computed both by direct state-vector Fast Walsh–Hadamard Transform (`Exact WHT E[2^t]`) and by the symplectic kernel formula (`Symplectic E[2^t]`), confirming zero error against $2 - 2^{t_0 - n}$:

| $n$ | $t_0$ | $d = n-t_0$ | $|\mathrm{Sym}_n(\mathbb{F}_2)|$ | Exact WHT $\mathbb{E}_B[2^t]$ | Symplectic $\mathbb{E}_B[2^t]$ | Formula $2 - 2^{t_0 - n}$ | Sinha–Lovitz $\frac{2^{n+1}}{2^n+1}$ | Max $|\text{err}|$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 0 | 3 | 64 | `1.8750000000` | `1.8750000000` | `1.8750000000` | `1.7777777778` | `0.00e+00` |
| 3 | 1 | 2 | 64 | `1.7500000000` | `1.7500000000` | `1.7500000000` | `1.7777777778` | `0.00e+00` |
| 3 | 2 | 1 | 64 | `1.5000000000` | `1.5000000000` | `1.5000000000` | `1.7777777778` | `0.00e+00` |
| 3 | 3 | 0 | 64 | `1.0000000000` | `1.0000000000` | `1.0000000000` | `1.7777777778` | `0.00e+00` |
| 4 | 0 | 4 | 1024 | `1.9375000000` | `1.9375000000` | `1.9375000000` | `1.8823529412` | `0.00e+00` |
| 4 | 1 | 3 | 1024 | `1.8750000000` | `1.8750000000` | `1.8750000000` | `1.8823529412` | `0.00e+00` |
| 4 | 2 | 2 | 1024 | `1.7500000000` | `1.7500000000` | `1.7500000000` | `1.8823529412` | `0.00e+00` |
| 4 | 3 | 1 | 1024 | `1.5000000000` | `1.5000000000` | `1.5000000000` | `1.8823529412` | `0.00e+00` |
| 4 | 4 | 0 | 1024 | `1.0000000000` | `1.0000000000` | `1.0000000000` | `1.8823529412` | `0.00e+00` |
| 5 | 0 | 5 | 32768 | `1.9687500000` | `1.9687500000` | `1.9687500000` | `1.9393939394` | `0.00e+00` |
| 5 | 1 | 4 | 32768 | `1.9375000000` | `1.9375000000` | `1.9375000000` | `1.9393939394` | `0.00e+00` |
| 5 | 2 | 3 | 32768 | `1.8750000000` | `1.8750000000` | `1.8750000000` | `1.9393939394` | `0.00e+00` |
| 5 | 3 | 2 | 32768 | `1.7500000000` | `1.7500000000` | `1.7500000000` | `1.9393939394` | `0.00e+00` |
| 5 | 4 | 1 | 32768 | `1.5000000000` | `1.5000000000` | `1.5000000000` | `1.9393939394` | `0.00e+00` |
| 5 | 5 | 0 | 32768 | `1.0000000000` | `1.0000000000` | `1.0000000000` | `1.9393939394` | `0.00e+00` |

Table 1C gives the empirical success probability $\Pr_B\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n}D_B)} \le 2k - 1\right]$ over $2000$ random trials per $(n, k)$ for $3 \le n \le 8$ and $1 \le k \le 10$:

| $n \setminus k$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ | $k=5$ | $k=6$ | $k=7$ | $k=8$ | $k=9$ | $k=10$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **3** | 47.3% | 62.8% | 68.2% | 72.3% | 73.4% | 74.4% | 77.2% | 78.2% | 81.2% | 80.0% |
| **4** | 45.8% | 61.9% | 66.1% | 66.3% | 68.2% | 68.4% | 71.7% | 74.5% | 74.5% | 77.6% |
| **5** | 47.0% | 61.9% | 61.4% | 62.1% | 63.9% | 66.2% | 68.8% | 67.1% | 69.5% | 70.3% |
| **6** | 44.5% | 59.6% | 61.7% | 60.6% | 61.7% | 64.5% | 65.7% | 65.1% | 67.6% | 66.6% |
| **7** | 43.7% | 58.9% | 58.9% | 61.9% | 59.6% | 60.4% | 62.3% | 63.5% | 65.5% | 65.5% |
| **8** | 43.3% | 58.2% | 58.6% | 58.9% | 59.2% | 61.9% | 62.1% | 64.2% | 63.7% | 62.1% |

---

<a id="sec-2"></a>
## 2. Even-Top-Multiplicity & 3-Cell Phase-Atom Locking over $R = \mathbb{Z}_{(2)}[i]$ (`S2602`)

### 2.1 Proof of Even Top Multiplicity and 3-Cell Atom Locking (`S2602`)

**Lemma 2.1 (`S2602`).** *Let $R = \mathbb{Z}_{(2)}[i]$ with uniformizer $\varpi = 1+i$ ($\varpi^2 = 2i$, $R/\varpi R \cong \mathbb{F}_2$).*
1. *(Odd-Multiplicity Non-Vanishing Modulo $\varpi$):* For every $m \ge 1$, every $u_1, \dots, u_m \in R^\times$, and every $\tau_1, \dots, \tau_m \in \mu_4 = \{\pm 1, \pm i\}$,
   $$\sum_{l=1}^m u_l \tau_l \equiv m \pmod{\varpi}.$$
   In particular, for odd $m$, $\sum_{l=1}^m u_l \tau_l \equiv 1 \not\equiv 0 \pmod{\varpi}$.
2. *(Global Even Top-Depth Multiplicity Off $U_{\le T_*}$):* In the setting of `S2240`, at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $H_{\mathrm{deep}}(x) \ne \emptyset$ and $e_{\max}(x) := \max_{l \in H_{\mathrm{deep}}(x)} (-v_\varpi(c_l)) \ge e_{\mathrm{sh}}+1$, the top-depth multiplicity
   $$m_{\mathrm{top}}(x) := \big|\{l \in H_{\mathrm{deep}}(x) : v_\varpi(c_l) = -e_{\max}(x)\}\big|$$
   is **even** ($m_{\mathrm{top}}(x) \in \{2, 4, 6, \dots\}$).
3. *(Deep 3-Cell Valuation Profile and Phase-Atom Locking):* Let $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ be a non-empty deep 3-cell with depths $e_1 \ge e_2 \ge e_3 \ge e_{\mathrm{sh}}+1$ ($c_{l_r} = \varpi^{-e_r} u_r$, $u_r \in R^\times$). Then $e_1 = e_2 =: e > e_3$ ($\Delta := e - e_3 \ge 1$). Moreover, if $e \ge e_{\mathrm{sh}}+3$ and $\zeta_0 \in \mu_4$ denotes the unique fourth root of unity satisfying $u_1 + u_2 \zeta_0 \equiv 0 \pmod{\varpi^3}$:
   - **($\Delta = 1$ — Antipodal 2-Atom Locking):** Every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has $\zeta_{12}(x) = \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \{\zeta_0, -\zeta_0\}$.
   - **($\Delta = 2$ — Single-Atom Locking to $-\zeta_0$):** Every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has $\zeta_{12}(x) = -\zeta_0$ (the unique element of $\mu_4$ with $u_1 + u_2 \zeta \equiv \varpi^2 \pmod{\varpi^3}$).
   - **($\Delta \ge 3$ — Single-Atom Locking to $+\zeta_0$):** Every $x \in C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ has $\zeta_{12}(x) = +\zeta_0$.

*Proof.*
(1) Since $R/\varpi R \cong \mathbb{F}_2$, every unit $u \in R^\times$ satisfies $u \equiv 1 \pmod{\varpi}$, and every $\tau \in \mu_4 \subseteq R^\times$ satisfies $\tau \equiv 1 \pmod{\varpi}$. Hence $\sum_{l=1}^m u_l \tau_l \equiv \sum_{l=1}^m 1 = m \pmod{\varpi}$.

(2) By `S2240(1)`, for every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, $\sum_{l \in H_{\mathrm{deep}}(x)} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Multiplying by $\varpi^{e_{\max}(x)}$ and reducing modulo $\varpi$ (using $e_{\max}(x) - e_{\mathrm{sh}} \ge 1$ and $e_{\max}(x) + v_\varpi(c_l) \ge 1$ for all $l \notin M_{\mathrm{top}}(x)$) gives $\sum_{l \in M_{\mathrm{top}}(x)} u_l \tau_l(x) \equiv 0 \pmod{\varpi}$. By (1), $m_{\mathrm{top}}(x) = |M_{\mathrm{top}}(x)|$ is even.

(3) On $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$, there are 3 active deep pieces, so $m_{\mathrm{top}}(x) \in \{1, 2, 3\}$ must be even by (2), forcing $m_{\mathrm{top}}(x) = 2$, i.e., $e_1 = e_2 = e > e_3$ ($\Delta = e - e_3 \ge 1$). Multiplying $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^e \bar{\tau}_{l_1}(x)$ gives
$$u_1 + u_2 \zeta_{12}(x) + \varpi^\Delta u_3 \zeta_{13}(x) \in \varpi^{e - e_{\mathrm{sh}}} R \subseteq \varpi^3 R,$$
where $\zeta_{12}(x) = \bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \mu_4$ and $\zeta_{13}(x) = \bar{\tau}_{l_1}(x)\tau_{l_3}(x) \in \mu_4$. Since $u_1, u_2 \in R^\times$ and the four elements $\zeta \in \mu_4$ represent the four distinct unit classes in $(R/\varpi^3 R)^\times / \{1, 1+\varpi^2\}$ with valuations $v_\varpi(u_1 + u_2 \zeta)$ taking values $\{1, 1, 2, \ge 3\}$ across $\zeta \in \{\pm i \zeta_0, -\zeta_0, +\zeta_0\}$:
- If $\Delta = 1$, $v_\varpi(\varpi u_3 \zeta_{13}(x)) = 1$, so $u_1 + u_2 \zeta_{12}(x) \equiv -\varpi u_3 \zeta_{13}(x) \equiv \varpi^2 \text{ or } 0 \pmod{\varpi^2}$, meaning $v_\varpi(u_1 + u_2 \zeta_{12}(x)) \ge 2$, which holds iff $\zeta_{12}(x) \in \{\zeta_0, -\zeta_0\}$.
- If $\Delta = 2$, since $u_3 \zeta_{13}(x) \in R^\times$ satisfies $u_3 \zeta_{13}(x) \equiv 1 \pmod{\varpi}$, we have $\varpi^2 u_3 \zeta_{13}(x) \equiv \varpi^2 \pmod{\varpi^3}$ **independently of $u_3$ and $\zeta_{13}(x)$**. Thus $u_1 + u_2 \zeta_{12}(x) \equiv -\varpi^2 \equiv \varpi^2 \pmod{\varpi^3}$, which has valuation $2$ and holds iff $\zeta_{12}(x) = -\zeta_0$.
- If $\Delta \ge 3$, $\varpi^\Delta u_3 \zeta_{13}(x) \equiv 0 \pmod{\varpi^3}$, so $u_1 + u_2 \zeta_{12}(x) \equiv 0 \pmod{\varpi^3}$, which holds iff $\zeta_{12}(x) = +\zeta_0$. $\blacksquare$

### 2.2 Exhaustive Verification Tables (`scripts/round31_argon_audit.py`)

In Task 2A, all $8^1 = 8$ ($m=1$), $8^3 = 512$ ($m=3$), and $8^5 = 32{,}768$ ($m=5$) unit-phase tuples in $(R/\varpi^4 R)^\times$ were checked: **zero tuples** had $v_\varpi(\sum_{l=1}^m u_l \tau_l) \ge 1$.
In Task 2B, all $8^3 = 512$ unit triples $(u_1, u_2, u_3) \in ((R/\varpi^4 R)^\times)^3$ and all $4^3 = 64$ phase triples $(\tau_1, \tau_2, \tau_3) \in \mu_4^3$ were checked for $c_1 \tau_1 + c_2 \tau_2 + c_3 \tau_3 \in \{0, 1\}$:

| $e$ | $e_3$ | $\Delta = e - e_3$ | Valid $(u_1, u_2, u_3)$ | Max #Atoms $\zeta_{12}$ | Verified Atom Locking Structure of $\zeta_{12} = \bar{\tau}_1 \tau_2$ |
|---:|---:|---:|---:|---:|---|
| 2 | 2 | 0 | 0 | 0 | IMPOSSIBLE (odd top multiplicity $m_{\mathrm{top}} = 3$) |
| 3 | 3 | 0 | 0 | 0 | IMPOSSIBLE (odd top multiplicity $m_{\mathrm{top}} = 3$) |
| 3 | 2 | 1 | 512 | 2 | Antipodal pair $\{+\zeta_0, -\zeta_0\}$ |
| 3 | 1 | 2 | 512 | 1 | SINGLE atom $-\zeta_0$ where $v_\varpi(u_1+u_2\zeta)=2$ |
| 4 | 4 | 0 | 0 | 0 | IMPOSSIBLE (odd top multiplicity $m_{\mathrm{top}} = 3$) |
| 4 | 3 | 1 | 512 | 2 | Antipodal pair $\{+\zeta_0, -\zeta_0\}$ |
| 4 | 2 | 2 | 512 | 1 | SINGLE atom $-\zeta_0$ where $v_\varpi(u_1+u_2\zeta)=2$ |
| 4 | 1 | 3 | 256 | 1 | SINGLE atom $+\zeta_0$ where $v_\varpi(u_1+u_2\zeta)\ge 3$ |
| 5 | 5 | 0 | 0 | 0 | IMPOSSIBLE (odd top multiplicity $m_{\mathrm{top}} = 3$) |
| 5 | 4 | 1 | 512 | 2 | Antipodal pair $\{+\zeta_0, -\zeta_0\}$ |
| 5 | 3 | 2 | 512 | 1 | SINGLE atom $-\zeta_0$ where $v_\varpi(u_1+u_2\zeta)=2$ |
| 5 | 2 | 3 | 256 | 1 | SINGLE atom $+\zeta_0$ where $v_\varpi(u_1+u_2\zeta)\ge 3$ |
| 5 | 1 | 4 | 256 | 1 | SINGLE atom $+\zeta_0$ where $v_\varpi(u_1+u_2\zeta)\ge 3$ |

---

<a id="sec-3"></a>
## 3. Dicke State Stabilizer Fidelity & Product-State Extent Witness (`S2603`)

### 3.1 Proof of the Exact Magic-Crossover Extent Lower Bound (`S2603`)

**Proposition 3.1 (`S2603`).** *For every $n \ge 1$ and $0 \le k \le n$, let $|D^n_k\rangle = \binom{n}{k}^{-1/2} \sum_{x \in \Lambda_k} |x\rangle$. For $c \in (0, 1/2]$, set $|\phi_c\rangle = \sqrt{1-c}|0\rangle + \sqrt{c}|1\rangle$. Then:*
1. $|\langle \phi_c^{\otimes n} | D^n_k\rangle|^2 = \binom{n}{k} c^k (1-c)^{n-k}$ and $F_S(|\phi_c\rangle^{\otimes n}) = F_S(|\phi_c\rangle)^n = \big(\max(1-c, \frac{1}{2}+\sqrt{c(1-c)})\big)^n$.
2. The unique parameter $c_* \in (0, 1/2]$ minimizing $F_S(|\phi_c\rangle)$ (and maximizing $\alpha(c) = 1/F_S(|\phi_c\rangle)$) is
   $$c_* = \frac{2-\sqrt{2}}{4} = \sin^2(\pi/8) \approx 0.146446609407, \qquad F_S(|\phi_{c_*}\rangle) = 1 - c_* = \frac{2+\sqrt{2}}{4} = \cos^2(\pi/8) \approx 0.853553390593,$$
   with optimal exponential base $\alpha_* = 1/F_S(|\phi_{c_*}\rangle) = 4 - 2\sqrt{2} = \sec^2(\pi/8) \approx 1.171572875254$ ($\log_2 \alpha_* \approx 0.228446696836$).
3. Evaluating the overlap bound $\xi(|D^n_k\rangle) \ge |\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 / F_S(|\phi_c\rangle)^n$ at $c = c_*$ yields the universal closed-form lower bound
   $$\xi(|D^n_k\rangle) \ge \binom{n}{k} \left(\frac{c_*}{1-c_*}\right)^k = \binom{n}{k} (\sqrt{2}-1)^{2k} = \binom{n}{k} (3 - 2\sqrt{2})^k \qquad \forall\, 0 \le k \le n,$$
   which equals the global maximum of $|\langle \phi_c^{\otimes n}|D^n_k\rangle|^2 / F_S(|\phi_c\rangle)^n$ over $c \in (0, 1/2]$ whenever $k \le c_* n$. In particular, for $k = \lfloor c_* n\rfloor$,
   $$\xi(|D^n_{\lfloor c_* n\rfloor}\rangle) \ge \left(\frac{2}{\sqrt{\pi n}} - O(n^{-3/2})\right) (4 - 2\sqrt{2})^n,$$
   and by Sinha–Lovitz Theorem 3.5 / Corollary 6.2, $\chi_\delta(|D^n_{\lfloor c n\rfloor}\rangle) = \Omega_{c,\delta}(n^2/\log n)$ for every fixed $c \in (0, 1) \setminus \{1/2\}$ and $0 \le \delta < 1$.

*Proof.* For $c \in [0, 1/2]$, direct evaluation against the six 1-qubit Pauli eigenstates $\{|0\rangle, |1\rangle, |+\rangle, |-\rangle, |+i\rangle, |-i\rangle\}$ gives squared overlaps $\{1-c, c, \frac{1}{2}+\sqrt{c(1-c)}, \frac{1}{2}-\sqrt{c(1-c)}, \frac{1}{2}, \frac{1}{2}\}$, so $F_S(|\phi_c\rangle) = \max(1-c, \frac{1}{2}+\sqrt{c(1-c)})$. Multiplicativity $F_S(|\phi_c\rangle^{\otimes n}) = F_S(|\phi_c\rangle)^n$ follows from Bravyi et al. [BBC+19] (Sinha–Lovitz Proposition 6.3). Since $1-c$ is strictly decreasing and $\frac{1}{2}+\sqrt{c(1-c)}$ is strictly increasing on $[0, 1/2]$, $F_S(|\phi_c\rangle)$ is uniquely minimized where $1 - c = \frac{1}{2} + \sqrt{c(1-c)}$, i.e., $(\frac{1}{2}-c)^2 = c(1-c) \iff 2c^2 - 2c + \frac{1}{4} = 0$, giving $c_* = \frac{2-\sqrt{2}}{4} = \sin^2(\pi/8)$ and $F_S(|\phi_{c_*}\rangle) = 1 - c_* = \cos^2(\pi/8)$.

By Sinha–Lovitz Lemma 2.13, for every $c \in (0, 1/2]$,
$$\xi(|D^n_k\rangle) \ge g_{n,k}(c) := \frac{|\langle \phi_c^{\otimes n}|D^n_k\rangle|^2}{F_S(|\phi_c\rangle)^n} = \frac{\binom{n}{k} c^k (1-c)^{n-k}}{F_S(|\phi_c\rangle)^n}.$$
On $(0, c_*]$, $F_S(|\phi_c\rangle) = 1 - c$, so $(1-c)^{n-k} / (1-c)^n = (1-c)^{-k}$ and $g_{n,k}(c) = \binom{n}{k}(\frac{c}{1-c})^k$, which is strictly increasing on $(0, c_*]$ and attains at $c = c_*$ the value $\binom{n}{k}(\frac{c_*}{1-c_*})^k = \binom{n}{k}(\sqrt{2}-1)^{2k}$. When $k \le c_* n$, $c^k (1-c)^{n-k}$ is non-increasing on $[c_*, 1/2]$ while $F_S(|\phi_c\rangle)^n$ is strictly increasing on $[c_*, 1/2]$, so $c = c_*$ is the global maximizer on $(0, 1/2]$. At $k = \lfloor c_* n\rfloor$, Stirling's formula and $c_*(1-c_*) = 1/8$ give $\binom{n}{k} c_*^k (1-c_*)^{n-k} = \frac{2}{\sqrt{\pi n}}(1 - O(1/n))$, while $(1-c_*)^{-n} = (4-2\sqrt{2})^n$. Finally, for any fixed $c \in (0, 1/2)$, $F_S(|\phi_c\rangle) < 1$ while $|\langle \phi_c^{\otimes n}|D^n_{\lfloor cn\rfloor}\rangle|^2 = \Theta(n^{-1/2})$, so Sinha–Lovitz Corollary 6.2 with $L = n \log_2(1/F_S(|\phi_c\rangle)) - \frac{1}{2}\log_2 n - O(1) = \Theta_c(n)$ gives $\chi_\delta(|D^n_{\lfloor cn\rfloor}\rangle) = \Omega_{c,\delta}(n^2/\log n)$. $\blacksquare$

---

<a id="sec-4"></a>
## 4. Column-Multiplicity & Graph Structure of $A \cap \Lambda_2$ and $A \cap \Lambda_3$ (`S2604`–`S2606`)

### 4.1 Proof of the Graph Decomposition and Universal Intersection Cap (`S2604`, `S2605`)

**Lemma 4.1 (`S2604`, `S2605`).** *Let $A = \{x \in \mathbb{F}_2^n : Mx = b\} \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = n - r$, where $M \in \mathbb{F}_2^{r \times n}$ has rank $r$ and column classes $C_v := \{i \in [n] : M e_i = v\}$ of sizes $m_v = |C_v|$ ($v \in \mathbb{F}_2^r$) with $m_{\max}(A) := \max_{v \in \mathbb{F}_2^r} m_v$.*
1. *(Clique / Bipartite Decomposition of $A \cap \Lambda_2$):* For any $\{i, j\} \in \binom{[n]}{2}$, $e_i + e_j \in A \iff M e_i + M e_j = b$. Thus:
   - If $b = 0$, $A \cap \Lambda_2 = \bigsqcup_{v \in \mathbb{F}_2^r} K_{C_v}$ is the vertex-disjoint union of cliques on the column classes $C_v$, with $|A \cap \Lambda_2| = \sum_{v \in \mathbb{F}_2^r} \binom{m_v}{2} \le \binom{d+1}{2}$.
   - If $b \ne 0$, $A \cap \Lambda_2 = \bigsqcup_{\{v, v+b\}} K_{C_v, C_{v+b}}$ is the vertex-disjoint union of complete bipartite graphs between paired column classes $\{C_v, C_{v+b}\}$, with $|A \cap \Lambda_2| = \sum_{\{v, v+b\}} m_v m_{v+b} \le \lfloor (d+2)^2 / 4 \rfloor$.
   - In particular, for every $d \ge 3$ and every $n \ge d$, $|A \cap \Lambda_2| \le \binom{d+1}{2}$ and $|A \setminus \Lambda_2| \ge 2^d - \binom{d+1}{2}$.
2. *(Exact Column-Class Identity for $A \cap \Lambda_3$):*
   $$|A \cap \Lambda_3| = \binom{m_b}{3} + m_b \sum_{v \in \mathbb{F}_2^r \setminus \{b\}} \binom{m_v}{2} + \sum_{\substack{\{u, v, w\} \in \binom{\mathbb{F}_2^r}{3} \\ u + v + w = b}} m_u m_v m_w.$$
3. *(Universal Column-Multiplicity Bound):* For every $k \ge 2$, $|A \cap \Lambda_k| \le \frac{m_{\max}(A)}{k}\binom{n}{k-1}$.

*Proof.*
(1) The edge condition $e_i + e_j \in A \iff v_i + v_j = b$ immediately yields the clique partition $\bigsqcup_v K_{C_v}$ for $b = 0$ and the complete-bipartite partition $\bigsqcup_{\{v, v+b\}} K_{C_v, C_{v+b}}$ for $b \ne 0$.
When $b = 0$, since $\mathrm{rank}(M) = r$, the non-zero columns of $M$ span $\mathbb{F}_2^r$, so $S := \{v \in \mathbb{F}_2^r \setminus \{0\} : m_v \ge 1\}$ has $|S| \ge r$. Thus $m_0 + \sum_{v \in S} (m_v - 1) = n - |S| \le n - r = d$. By convexity of $m \mapsto \binom{m}{2}$ on $\mathbb{Z}_{\ge 0}$, $\binom{m_0}{2} + \sum_{v \in S} \binom{m_v}{2}$ is maximized when one class $v_* \in S$ has $m_{v_*} - 1 = d$ ($m_{v_*} = d+1$) and all others have $m_v = 1$ ($m_0 = 0$), giving $\sum_v \binom{m_v}{2} \le \binom{d+1}{2}$.
When $b \ne 0$, let $P_{\{v, v+b\}} := m_v + m_{v+b}$, so $m_v m_{v+b} \le \lfloor P_{\{v, v+b\}}^2 / 4 \rfloor$. Under the quotient map $\pi : \mathbb{F}_2^r \to \mathbb{F}_2^r / \{0, b\} \cong \mathbb{F}_2^{r-1}$, each non-zero pair $\{v, v+b\}$ maps to a single non-zero vector, and these images must span $\mathbb{F}_2^{r-1}$, so at least $r - 1$ non-empty pairs exist in total. Hence $\sum_{\text{non-empty pairs } j} (P_j - 1) \le n - (r - 1) = d + 1$. Since $\lfloor (1+a)^2/4 \rfloor + \lfloor (1+c)^2/4 \rfloor \le \lfloor (1+a+c)^2/4 \rfloor$ for all integers $a, c \ge 0$, $\sum m_v m_{v+b} \le \lfloor (d+2)^2/4 \rfloor$. For $d \ge 3$, $\lfloor (d+2)^2/4 \rfloor \le \binom{d+1}{2}$.

(2) A triple $\{i, j, \ell\} \in \binom{[n]}{3}$ lies in $A \cap \Lambda_3$ iff $v_i + v_j + v_\ell = b$ in $\mathbb{F}_2^r$. Partitioning by whether $|\{v_i, v_j, v_\ell\}|$ equals $1$ ($3v = v = b$, giving $\binom{m_b}{3}$), $2$ ($2v + w = w = b$ with $v \ne b$, giving $m_b \sum_{v \ne b} \binom{m_v}{2}$), or $3$ (distinct $u, v, w$ with $u+v+w=b$, giving $m_u m_v m_w$) yields the exact identity.

(3) Every $S \in A \cap \Lambda_k$ is obtained in $k$ ways as $S' \cup \{i_k\}$ where $S' \in \binom{[n]}{k-1}$ and $i_k \in C_{b + \sum_{i \in S'} v_i} \setminus S'$. Since $|C_w| \le m_{\max}(A)$ for every $w \in \mathbb{F}_2^r$, $k |A \cap \Lambda_k| \le \binom{n}{k-1} m_{\max}(A)$. $\blacksquare$
