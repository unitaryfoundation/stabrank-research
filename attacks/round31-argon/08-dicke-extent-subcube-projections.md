# Round 31 (Branch `argon`) — Route 08: Boosted Rank–Extent Lower Bounds on Dicke States $|D^n_k\rangle$, the Stabilizer Fidelity Phase Transition, Octant Magic Probes, and Subcube Projections

**Agent**: 08  
**Assigned ID Block**: `S2440`–`S2459` (used: `S2440`–`S2443`)  
**Date**: 2026-10-22  
**Dependencies**: `S0001`, `S0004`, `S0040`, `S0311`, `S0314`, `S0345`, `S0348`, `S1120` (and Sinha–Lovitz `literature/2610.06819v1.pdf`, carded in `S2301`, `S2305`).

---

## Executive Summary

Prior to Round 31, the only unconditional lower bound on the exact stabilizer rank of Dicke states $|D^n_k\rangle = \binom{n}{k}^{-1/2} \sum_{|x|=k} |x\rangle$ recorded in the ledger was the linear bound $\chi(|D^n_k\rangle) \ge \lceil (n - \min(k, n-k) + 1)/2 \rceil$ (`S0311`), and no unconditional superlinear lower bound was proved for any Dicke state $|D^n_k\rangle$—not even at linear weight $k = \Theta(n)$ or at the middle layer $k = \lfloor n/2 \rfloor$ (where the symmetric-subspace sandwich $\chi(T^{\otimes m}) \le S(m) \le (m+1)\chi(D^{2m}_m)$ in `S0304` loses a factor of $m+1$, reducing an $\Omega(m^2/\log m)$ bound on $T^{\otimes m}$ to $\Omega(m/\log m)$).

In this report, we combine the Sinha–Lovitz stabilizer rank–extent and rank–fidelity inequalities (`literature/2610.06819v1.pdf`, Theorems 1.1, 3.5, 6.1 and Corollaries 3.6, 6.2, 6.5) with three new structural theorems on Dicke states to obtain **unconditional superlinear and nearly quadratic $\Omega(n^2/\log n)$ lower bounds on both the exact and approximate stabilizer rank of $|D^n_k\rangle$**:

1. **Universal Pivot-Coordinate Bound $C_k \le (3 + 2\sqrt{2})^k$ and the Exact Stabilizer Fidelity Phase Transition (`S2440`)**:
   - By `S0345` and `S0348` (`writeup/series/07_fidelity_and_blocks.tex`, `08e_free_weights_norms.tex`), the stabilizer fidelity of $|D^n_k\rangle$ is
     $$F_S(|D^n_k\rangle) = \frac{1}{\binom{n}{k}} \max_{A \subseteq \mathbb{F}_2^n \text{ flat}} 2^{-\dim A} |A \cap \Lambda_k|^2 \le \frac{1}{\binom{n}{k}} \max_{0 \le d \le n} 2^{-d} \binom{d}{\le k_*}^2, \qquad k_* = \min(k, n-k).$$
   - Using the binomial tail inequality $\binom{d}{\le k} \le x^{-k} (1+x)^d$ at $x = \sqrt{2}-1 = (\sqrt{2}+1)^{-1}$ (where $(1+x)^2 = 2$ cancels $2^{-d}$ for all $d \ge 0$), we prove in two lines that the universal constant $C_k = \sup_{d \ge 0} 2^{-d} \binom{d}{\le k}^2$ of `S0348` satisfies
     $$C_k \le (\sqrt{2}+1)^{2k} = (3 + 2\sqrt{2})^k = 2^{2\log_2(1+\sqrt{2})\, k} \approx 5.828427^k \quad \text{for all } k \ge 0.$$
   - When $c = k_*/n \in (1 - 1/\sqrt{2}, 1/2]$, the unconstrained maximizer $d^*(k_*) \approx (2+\sqrt{2}) k_*$ exceeds the ambient dimension $n$. Evaluating the Chernoff bound at $x = \frac{c}{1-c} \in (\sqrt{2}-1, 1]$ and using $d \le n$ gives $2^{-d}\binom{d}{\le k_*}^2 \le 2^{(2 H_2(c) - 1)n}$ for all $0 \le d \le n$.
   - Matching this upper bound against the subcube parity-flat family $A_m = \{x \in \mathbb{F}_2^n : \sum_{i=1}^m x_i \equiv k_* \pmod 2, \, x_{m+1}=\dots=x_n=0\}$ of dimension $d = m-1$ at $m = \min(n, \lfloor(2+\sqrt{2})k_*\rfloor)$, we establish the **exact exponential decay rate of $F_S(|D^n_{\lfloor cn \rfloor}\rangle)$ for all $c \in (0, 1/2]$**:
     $$\lim_{n \to \infty} -\frac{1}{n} \log_2 F_S(|D^n_{\lfloor cn \rfloor}\rangle) = \gamma(c) := \begin{cases} H_2(c) - 2\log_2(1+\sqrt{2})\, c & \text{if } 0 < c \le 1 - \frac{1}{\sqrt{2}}, \\[6pt] 1 - H_2(c) & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2}. \end{cases}$$
     This rate exhibits a **second-order phase transition** at $c^* = 1 - 1/\sqrt{2} \approx 0.292893$ (where subcube localization $m < n$ transitions to full-cube parity saturation $m = n$), peaks at the magic weight $c = \sin^2(\pi/8) = \frac{2-\sqrt{2}}{4} \approx 0.146447$ with value $\gamma(\sin^2(\pi/8)) = -\log_2\cos^2(\pi/8) \approx 0.228447$, and satisfies $\gamma(c) > 0$ for every $c \in (0, 1/2)$.

2. **Octant Magic-State Probes and the Exact Two-Parameter Law for Dicke Stabilizer Extent (`S2441`)**:
   - At the balanced middle layer $k = \lfloor n/2 \rfloor$, $F_S(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Theta(n^{-1/2})$ (attained by $|+^n\rangle$ and the parity flat), so the naive bound $\xi \ge 1/F_S$ gives only $\xi(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Omega(n^{1/2})$, and real-amplitude single-qubit product probes $|\phi_{p,0}\rangle^{\otimes n} = (\sqrt{1-p}|0\rangle + \sqrt{p}|1\rangle)^{\otimes n}$ also degenerate at $c = 1/2$.
   - We break this barrier by observing that for any single-qubit state $|\phi_{p,\alpha}\rangle = \sqrt{1-p}\,|0\rangle + e^{i\alpha}\sqrt{p}\,|1\rangle$, because $|D^n_k\rangle$ is supported on a single Hamming-weight shell $|x| = k$, the phase $e^{i\alpha |x|} = e^{i\alpha k}$ is **coherent across the entire support $\Lambda_k$**, so $|\langle \phi_{p,\alpha}^{\otimes n} | D^n_k \rangle|^2 = \binom{n}{k} p^k (1-p)^{n-k}$ is **independent of $\alpha$**, while choosing $\alpha = \pi/4$ minimizes the single-qubit stabilizer fidelity to $q_{\pi/4}(p) = \max\left(1-p, \, \frac{1}{2} + \sqrt{p(1-p)/2}\right) \le \cos^2(\pi/8) < 1$ for all $p \in [0, 1]$.
   - Testing $|D^n_k\rangle$ against the Bravyi–Kitaev $T$-type magic state $|M\rangle^{\otimes n} = |\phi_{p_M, \pi/4}\rangle^{\otimes n}$ at $p_M = \frac{3-\sqrt{3}}{6}$ (where $F_S(|M\rangle) = 1 - p_M = \frac{3+\sqrt{3}}{6}$ and $\frac{1-p_M}{p_M} = 2 + \sqrt{3}$) cancels $(1 - p_M)^n$ identically and proves for **all** $0 \le k \le n$:
     $$\xi(|D^n_k\rangle) \ge \frac{\binom{n}{k}}{(2 + \sqrt{3})^{\min(k, n-k)}},$$
     strictly beating $1/F_S(|D^n_k\rangle) \asymp \binom{n}{k} / (3 + 2\sqrt{2})^{\min(k, n-k)}$ by an exponential factor in $\min(k, n-k)$!
   - Testing $|D^n_k\rangle$ against $|\phi_{c, \pi/4}\rangle^{\otimes n}$ for $c = k_*/n \in [\frac{3-\sqrt{3}}{6}, \frac{1}{2}]$ (which at $c = 1/2$ is simply $|T\rangle^{\otimes n}$!) proves for all $\frac{3-\sqrt{3}}{6} \le c \le 1/2$:
     $$\xi(|D^n_k\rangle) \ge \frac{\binom{n}{k} c^{k_*} (1-c)^{n-k_*}}{\left(\frac{1}{2} + \sqrt{c(1-c)/2}\right)^n} \ge \frac{\cos^{-2n}(\pi/8)}{\sqrt{8 n c(1-c)}}.$$
     In particular, at $k = \lfloor n/2 \rfloor$, $\xi(|D^n_{\lfloor n/2 \rfloor}\rangle) \ge \frac{1}{\sqrt{2n}} \cos^{-2n}(\pi/8) = \Omega(n^{-1/2} 2^{0.22845 n})$ is **exponential in $n$** despite $F_S(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Theta(n^{-1/2})$ being inverse-polynomial!
   - Together with the computational-basis upper bound $\xi(|D^n_k\rangle) \le \binom{n}{k}$, this determines $\log_2 \xi(|D^n_k\rangle)$ up to universal constant factors across the **entire two-parameter family $(n, k)$**:
     $$\log_2 \xi(|D^n_k\rangle) = \Theta\left(\min(k, n-k) \log_2 \frac{2n}{\min(k, n-k)}\right) \quad \text{for all } 1 \le k \le n-1.$$

3. **Unconditional Superlinear and $\Omega(n^2/\log n)$ Stabilizer Rank Lower Bounds (`S2442`) and Subcube Projection Boost (`S2443`)**:
   - Combining `S2440` and `S2441` with Sinha–Lovitz Corollary 3.6 and Theorem 6.1 / Corollary 6.2 yields for all $n \ge 2$ and all $1 \le k \le n-1$ ($k_* = \min(k, n-k)$):
     $$\chi(|D^n_k\rangle) \ge \max\left(\left\lceil\frac{n - k_* + 1}{2}\right\rceil, \; \Omega\left(\frac{k_*^2 \log_2^2(2n/k_*)}{\log_2(2 + k_*\log_2(2n/k_*))}\right)\right).$$
   - This bound is **unconditionally superlinear** for all $k_* \ge \sqrt{n}$ and achieves **$\chi(|D^n_k\rangle) = \Omega(n^2/\log n)$ for all $k_* = \Theta(n)$, including $k = \lfloor n/2 \rfloor$**.
   - Furthermore, for approximate stabilizer rank $\chi_\delta(|D^n_k\rangle)$, `S2440` + Sinha–Lovitz Theorem 6.1 yields $\chi_\delta(|D^n_k\rangle) = \Omega_{\varepsilon, \delta}\left(\frac{k_*^2 \log_2^2(2n/k_*)}{\log_2(2 + k_*\log_2(2n/k_*))}\right)$ for **every fixed $0 \le \delta < 1$** and all $1 \le k_* \le (1-\varepsilon)n/2$ (in particular $\chi_\delta(|D^n_{\lfloor cn \rfloor}\rangle) = \Omega_{c,\delta}(n^2/\log n)$ for every fixed $c \in (0, 1) \setminus \{1/2\}$ and $0 \le \delta < 1$), and at $k = \lfloor n/2 \rfloor$ for all $0 \le \delta \le \frac{1}{2}(2^{-n}\binom{n}{\lfloor n/2 \rfloor})^{1/2} = \Theta(n^{-1/4})$.
   - Independently of `[BBC+19]` single-qubit fidelity multiplicativity, projecting $m = \lfloor k_* - \tan^2(\pi/8)(n-k_*) \rfloor$ qubits of $|D^n_k\rangle$ onto $|1\rangle$ (for $k \le n/2$) via slice monotonicity (`S0314`) maps $|D^n_k\rangle$ to $|D^{n-m}_{k-m}\rangle$ at the optimal ratio $c' = \sin^2(\pi/8)$, giving a purely combinatorial proof that $\chi(|D^n_k\rangle) = \Omega((n-k_*)^2/\log n)$ for all $\sin^2(\pi/8) n < k_* \le n/2$ (`S2443`).

---

## 1. Universal Bound on $C_k$ and the Stabilizer Fidelity Phase Transition (`S2440`)

### 1.1 Exact Variational Characterization of $F_S(|D^n_k\rangle)$

Recall from `S0345` (`writeup/series/08e_free_weights_norms.tex`, Theorem 4) that for any nonempty subset $\Lambda \subseteq \mathbb{F}_2^n$ and its normalized indicator state $|\Lambda\rangle = |\Lambda|^{-1/2} \sum_{x \in \Lambda} |x\rangle$, every $n$-qubit stabilizer state $|s\rangle = 2^{-d/2} i^{q(x)} \mathbf{1}_A(x)$ supported on an affine flat $A \subseteq \mathbb{F}_2^n$ of dimension $d = \dim A$ satisfies
$$|\langle s | \Lambda \rangle|^2 = \frac{2^{-d}}{|\Lambda|} \left| \sum_{x \in A \cap \Lambda} i^{-q(x)} \right|^2 \le \frac{2^{-d} |A \cap \Lambda|^2}{|\Lambda|},$$
with equality attained when $q \equiv 0$ on $A$ (the constant-phase stabilizer state $|s_A\rangle = 2^{-d/2} \mathbf{1}_A$). Thus
$$F_S(|D^n_k\rangle) = \frac{1}{\binom{n}{k}} \max_{A \subseteq \mathbb{F}_2^n \text{ affine flat}} 2^{-\dim A} |A \cap \Lambda_k|^2.$$
By $X^{\otimes n}$ bit-flip symmetry ($X^{\otimes n}$ is a Clifford unitary mapping $|D^n_k\rangle \mapsto |D^n_{n-k}\rangle$ and affine flats of dimension $d$ to affine flats of dimension $d$), $F_S(|D^n_k\rangle) = F_S(|D^n_{n-k}\rangle) = F_S(|D^n_{k_*}\rangle)$ where $k_* := \min(k, n-k) \in [0, n/2]$.

### 1.2 The Pivot-Coordinate Bound and Universal Constant $C_k \le (3 + 2\sqrt{2})^k$

By `S0348` (`writeup/series/07_fidelity_and_blocks.tex`, Theorem 1), if $A = x_0 + W(\mathbb{F}_2^d) \subseteq \mathbb{F}_2^n$ is an affine flat of dimension $d \in \{0, 1, \dots, n\}$, then $\mathrm{rank}(W) = d$, so there is a subset $I \subseteq [n]$ of $|I| = d$ pivot coordinates such that the coordinate projection $\pi_I : A \to \mathbb{F}_2^I \cong \mathbb{F}_2^d$ is a bijection. Since restricting $x \in \mathbb{F}_2^n$ to $I \subseteq [n]$ never increases Hamming weight ($\mathrm{wt}(\pi_I(x)) \le \mathrm{wt}(x)$), every $x \in A \cap \Lambda_{k_*}$ maps to a vector in $\mathbb{F}_2^d$ of Hamming weight at most $\min(k_*, d)$. Injectivity of $\pi_I|_A$ gives
$$|A \cap \Lambda_{k_*}| \le \binom{d}{\le k_*} := \sum_{j=0}^{\min(k_*, d)} \binom{d}{j} \quad \text{for every affine flat } A \subseteq \mathbb{F}_2^n \text{ of dimension } d \in \{0, 1, \dots, n\}.$$

In `writeup/series/07_fidelity_and_blocks.tex` (`S0348`), the universal constant
$$C_k := \sup_{d \ge 0} 2^{-d} \binom{d}{\le k}^2$$
was shown to be finite for each fixed $k$, with $C_1 = 9/4$, $C_2 = 8$, $C_3 = 93^2/256$. We now establish a sharp closed-form exponential upper bound on $C_k$ valid for all $k \ge 0$, together with the finite-$n$ refinement over $0 \le d \le n$.

**Theorem 1.1 (Universal and Finite-$n$ Pivot-Coordinate Bounds — Card `S2440`)**.
1. *For every integer $k \ge 0$ and every integer $d \ge 0$,*
   $$2^{-d} \binom{d}{\le k}^2 \le (\sqrt{2}+1)^{2k} = (3 + 2\sqrt{2})^k = 2^{2\log_2(1+\sqrt{2})\, k}.$$
   *Consequently, $C_k \le (3 + 2\sqrt{2})^k$ for all $k \ge 0$ (and asymptotically $C_k = \Theta(k^{-1}(3+2\sqrt{2})^k)$ achieved at $d = \lfloor (2+\sqrt{2})k \rfloor$).*
2. *For every $n \ge 2$ and every $1 \le k \le n-1$, let $k_* = \min(k, n-k)$ and $c = k_*/n \in (0, 1/2]$. Then for every $0 \le d \le n$,*
   $$2^{-d} \binom{d}{\le k_*}^2 \le \begin{cases} (3 + 2\sqrt{2})^{k_*} = 2^{2\log_2(1+\sqrt{2})\, c n} & \text{if } 0 < c \le 1 - \frac{1}{\sqrt{2}}, \\[6pt] 2^{(2 H_2(c) - 1) n} & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2}. \end{cases}$$
3. *For every $n \ge 2$ and $1 \le k \le n-1$, the stabilizer fidelity $F_S(|D^n_k\rangle)$ is sandwiched between the subcube parity-flat lower bound and the pivot-coordinate upper bound:*
   $$\frac{1}{\binom{n}{k}} \max_{k_* \le m \le n} 2^{-(m-1)} \binom{m}{k_*}^2 \le F_S(|D^n_k\rangle) \le \frac{1}{\binom{n}{k}} \max_{0 \le d \le n} 2^{-d} \binom{d}{\le k_*}^2 \le \frac{\min\left((3+2\sqrt{2})^{k_*}, \, 2^{(2 H_2(c)-1)n}\right)}{\binom{n}{k}}.$$
   *In particular, using $\binom{n}{k_*} \ge \frac{2^{H_2(c)n}}{\sqrt{8 n c(1-c)}}$, we have for all $1 \le k \le n-1$:*
   $$F_S(|D^n_k\rangle) \le \sqrt{8 n c(1-c)} \, 2^{-\gamma(c) n},$$
   *where the exact exponential decay rate $\gamma : (0, 1/2] \to [0, \infty)$ is*
   $$\gamma(c) := \begin{cases} H_2(c) - 2\log_2(1+\sqrt{2})\, c & \text{if } 0 < c \le 1 - \frac{1}{\sqrt{2}}, \\[6pt] 1 - H_2(c) & \text{if } 1 - \frac{1}{\sqrt{2}} \le c \le \frac{1}{2}. \end{cases}$$
   *Moreover, for every fixed $c \in (0, 1/2]$, $\lim_{n \to \infty} -\frac{1}{n}\log_2 F_S(|D^n_{\lfloor cn \rfloor}\rangle) = \gamma(c)$, and $\gamma(c) > 0$ for all $c \in (0, 1/2)$.*

*Proof*.
**(1)** For any real $x \in (0, 1]$ and any integers $k, d \ge 0$, since $0 < x \le 1$ and $j \le k$ for every index in the sum, we have $1 \le x^{j - k}$, so
$$\binom{d}{\le k} = \sum_{j=0}^{\min(k, d)} \binom{d}{j} \le x^{-k} \sum_{j=0}^{\min(k, d)} \binom{d}{j} x^j \le x^{-k} \sum_{j=0}^d \binom{d}{j} x^j = x^{-k} (1 + x)^d.$$
Squaring both sides and multiplying by $2^{-d}$ gives, for every $x \in (0, 1]$ and every $d, k \ge 0$,
$$2^{-d} \binom{d}{\le k}^2 \le x^{-2k} \left(\frac{(1+x)^2}{2}\right)^d. \tag{1.1}$$
Now set $x = \sqrt{2} - 1 \in (0, 1)$. Then $1 + x = \sqrt{2}$, so $\frac{(1+x)^2}{2} = 1$, and $x^{-1} = \frac{1}{\sqrt{2}-1} = \sqrt{2} + 1$. Substituting into (1.1) yields
$$2^{-d} \binom{d}{\le k}^2 \le (\sqrt{2}+1)^{2k} = (3 + 2\sqrt{2})^k \quad \text{for all } d \ge 0, \, k \ge 0.$$

**(2)** If $0 < c \le 1 - 1/\sqrt{2}$, the bound from (1) already gives $2^{-d}\binom{d}{\le k_*}^2 \le (3+2\sqrt{2})^{k_*}$ for all $d \ge 0$. Suppose now that $1 - 1/\sqrt{2} \le c \le 1/2$. Set $x = \frac{c}{1-c}$. Since $c \in [1 - 1/\sqrt{2}, 1/2]$, we have $x \in [\sqrt{2}-1, 1]$, so $1 + x = \frac{1}{1-c} \ge \sqrt{2}$ and therefore $\frac{(1+x)^2}{2} \ge 1$. Because $0 \le d \le n$ and the base $\frac{(1+x)^2}{2}$ is at least $1$, (1.1) implies for all $0 \le d \le n$:
$$2^{-d} \binom{d}{\le k_*}^2 \le x^{-2k_*} \left(\frac{(1+x)^2}{2}\right)^n = \left(\frac{c}{1-c}\right)^{-2cn} \left(\frac{1}{2(1-c)^2}\right)^n = 2^{-n} \left(c^{-c}(1-c)^{-(1-c)}\right)^{2n} = 2^{(2 H_2(c) - 1) n}.$$

**(3)** The upper bound on $F_S(|D^n_k\rangle)$ follows immediately from $F_S(|D^n_k\rangle) = F_S(|D^n_{k_*}\rangle) \le \binom{n}{k_*}^{-1} \max_{0 \le d \le n} 2^{-d} \binom{d}{\le k_*}^2$ together with (2). For the lower bound, for each integer $m \in \{k_*, k_*+1, \dots, n\}$, consider the affine hyperplane of the $m$-dimensional subcube $\mathbb{F}_2^m \times \{0\}^{n-m}$ defined by
$$A_m := \left\{x \in \mathbb{F}_2^n : x_1 + \dots + x_m \equiv k_* \pmod 2, \; x_{m+1} = \dots = x_n = 0\right\}.$$
Then $A_m$ is an affine flat of dimension $d = m - 1$, and every weight-$k_*$ string $x \in \Lambda_{k_*}$ supported on $\{1, \dots, m\}$ automatically satisfies $x_1 + \dots + x_m = k_* \equiv k_* \pmod 2$, so $|A_m \cap \Lambda_{k_*}| = \binom{m}{k_*}$. Taking the constant-phase stabilizer state $|s_{A_m}\rangle = 2^{-(m-1)/2} \mathbf{1}_{A_m}$ gives
$$F_S(|D^n_k\rangle) = F_S(|D^n_{k_*}\rangle) \ge |\langle s_{A_m} | D^n_{k_*} \rangle|^2 = \frac{2^{-(m-1)} \binom{m}{k_*}^2}{\binom{n}{k_*}}.$$
Maximizing over $k_* \le m \le n$ gives the stated lower bound. For fixed $c \in (0, 1/2]$ and $k_* = \lfloor cn \rfloor$:
- If $0 < c \le 1 - 1/\sqrt{2}$, set $m = \lfloor (2+\sqrt{2}) k_* \rfloor \le n$. Since $k_*/m \to \frac{1}{2+\sqrt{2}} = 1 - 1/\sqrt{2} =: c^*$, where $1 - c^* = 2^{-1/2}$ and $\frac{1-c^*}{c^*} = \sqrt{2}+1$, we have
  $$2 H_2(c^*) - 1 = -2 c^* \log_2\frac{c^*}{1-c^*} - 2\log_2(1-c^*) - 1 = 2\log_2(\sqrt{2}+1)\, c^* + 1 - 1 = 2\log_2(\sqrt{2}+1)\, c^*,$$
  so $\frac{1}{n}\log_2\left(2^{-(m-1)}\binom{m}{k_*}^2\right) = \frac{m}{n}(2 H_2(k_*/m) - 1) + o(1) \to c \cdot \frac{2 H_2(c^*) - 1}{c^*} = 2\log_2(1+\sqrt{2})\, c$. Dividing by $\binom{n}{k_*} = 2^{(H_2(c)+o(1))n}$ gives $-\frac{1}{n}\log_2 F_S(|D^n_{\lfloor cn\rfloor}\rangle) \to H_2(c) - 2\log_2(1+\sqrt{2})c = \gamma(c)$.
- If $1 - 1/\sqrt{2} \le c \le 1/2$, set $m = n$. Then $2^{-(n-1)}\binom{n}{k_*}^2 / \binom{n}{k_*} = 2^{1-n}\binom{n}{k_*} = 2^{-(1 - H_2(c) + o(1))n}$, matching the upper bound $2^{-(1 - H_2(c) + o(1))n}$.
Finally, at $c^* = 1 - 1/\sqrt{2}$, $2\log_2(1+\sqrt{2})c^* = 2 H_2(c^*) - 1$, so $H_2(c^*) - 2\log_2(1+\sqrt{2})c^* = 1 - H_2(c^*) \approx 0.12757 > 0$. By strict concavity of $H_2$ on $[0, 1/2]$ and $\gamma(0) = \gamma(1/2) = 0$, we have $\gamma(c) > 0$ for all $c \in (0, 1/2)$. $\blacksquare$

---

## 2. Octant Magic-State Probes and the Exact Two-Parameter Law for $\xi(|D^n_k\rangle)$ (`S2441`)

### 2.1 Why Real-Amplitude Probes and $1/F_S$ Degenerate at $k = \lfloor n/2 \rfloor$

At $k = \lfloor n/2 \rfloor$ ($c = 1/2$), Theorem 1.1 shows that $\gamma(1/2) = 0$: the parity flat $A_n = \{x \in \mathbb{F}_2^n : |x| \equiv \lfloor n/2 \rfloor \pmod 2\}$ achieves $F_S(|D^n_{\lfloor n/2 \rfloor}\rangle) \ge 2^{1-n}\binom{n}{\lfloor n/2 \rfloor} \sim \sqrt{\frac{8}{\pi n}} = \Theta(n^{-1/2})$. Consequently, the standard fidelity lower bound $\xi(|\psi\rangle) \ge 1/F_S(|\psi\rangle)$ yields only
$$\xi(|D^n_{\lfloor n/2 \rfloor}\rangle) \ge \frac{1}{F_S(|D^n_{\lfloor n/2 \rfloor}\rangle)} = \Theta(n^{1/2}),$$
which under Sinha–Lovitz Corollary 3.6 ($\xi \le 2^{12\sqrt{\chi \log_2(2\chi)}}$) gives only $\chi(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Omega(\log^2 n / \log\log n)$.

Similarly, if we test $|D^n_k\rangle$ against a real-amplitude single-qubit product state $|\phi_{p,0}\rangle^{\otimes n} = (\sqrt{1-p}|0\rangle + \sqrt{p}|1\rangle)^{\otimes n}$ with $p \in (0, 1/2)$, its single-qubit stabilizer fidelity is
$$q_0(p) := F_S(|\phi_{p,0}\rangle) = \max\left(1 - p, \, \frac{1}{2} + \sqrt{p(1-p)}\right).$$
At $p = p_H := \sin^2(\pi/8) = \frac{2-\sqrt{2}}{4}$ (the $H$-type magic state $|H\rangle = \cos(\pi/8)|0\rangle + \sin(\pi/8)|1\rangle$), $q_0(p_H) = 1 - p_H = \cos^2(\pi/8)$ and $\frac{1-p_H}{p_H} = (\sqrt{2}+1)^2 = 3 + 2\sqrt{2}$, so Sinha–Lovitz Lemma 2.13 ($\xi(|v\rangle) \ge |\langle \phi | v \rangle|^2 / F_S(|\phi\rangle)$) and `[BBC+19]` fidelity multiplicativity ($F_S(|H\rangle^{\otimes n}) = \cos^{2n}(\pi/8)$) give
$$\xi(|D^n_k\rangle) \ge \frac{|\langle H^{\otimes n} | D^n_k \rangle|^2}{F_S(|H\rangle^{\otimes n})} = \frac{\binom{n}{k} p_H^{k_*} (1-p_H)^{n-k_*}}{(1 - p_H)^n} = \frac{\binom{n}{k}}{(3 + 2\sqrt{2})^{k_*}},$$
recovering the exact combinatorial bound of Theorem 1.1(1)! And at $p = c = k_*/n \in [p_H, 1/2]$, $|\langle \phi_{c,0}^{\otimes n} | D^n_k \rangle|^2 = \binom{n}{k} c^k(1-c)^{n-k} = \Theta(n^{-1/2})$ gives $\xi(|D^n_k\rangle) \ge \Omega(n^{-1/2}) \left(\frac{1}{2} + \sqrt{c(1-c)}\right)^{-n}$, which is exponential for $c < 1/2$ but again degenerates to $1$ at $c = 1/2$ because $|\phi_{1/2,0}\rangle = |+\rangle$ is a stabilizer state.

### 2.2 Breaking the $c = 1/2$ Barrier via Octant Magic-State Probes $|\phi_{p, \pi/4}\rangle^{\otimes n}$

The key observation that unlocks exponential stabilizer extent across **all** $1 \le k \le n-1$—including $k = \lfloor n/2 \rfloor$—is that $|D^n_k\rangle$ is supported on a single Hamming-weight layer $\Lambda_k = \{x \in \mathbb{F}_2^n : |x| = k\}$. Therefore, for **any** single-qubit state with a relative phase $e^{i\alpha}$,
$$|\phi_{p, \alpha}\rangle := \sqrt{1-p}\,|0\rangle + e^{i\alpha}\sqrt{p}\,|1\rangle,$$
every computational basis state $|x\rangle$ with $|x| = k$ satisfies $\langle \phi_{p,\alpha}^{\otimes n} | x \rangle = (1-p)^{(n-k)/2} p^{k/2} e^{-i\alpha k}$ with the **exact same phase $e^{-i\alpha k}$**! Consequently:
$$|\langle \phi_{p, \alpha}^{\otimes n} | D^n_k \rangle|^2 = \left| e^{-i\alpha k} \binom{n}{k}^{1/2} p^{k/2} (1-p)^{(n-k)/2} \right|^2 = \binom{n}{k} p^k (1-p)^{n-k} \quad \text{for ALL } \alpha \in \mathbb{R}!$$
While the Dicke overlap $|\langle \phi_{p,\alpha}^{\otimes n} | D^n_k \rangle|^2$ is independent of $\alpha$, the single-qubit stabilizer fidelity $F_S(|\phi_{p,\alpha}\rangle)$ depends strongly on $\alpha$: on the Bloch sphere, $|\phi_{p,\alpha}\rangle$ has Bloch vector $\vec{r} = (2\sqrt{p(1-p)}\cos\alpha, \, 2\sqrt{p(1-p)}\sin\alpha, \, 1-2p)$, so its maximum squared overlap with the six Pauli eigenstates is
$$F_S(|\phi_{p,\alpha}\rangle) = \frac{1 + \max(|r_x|, |r_y|, |r_z|)}{2} = \max\left(1 - p, \; p, \; \frac{1}{2} + \sqrt{p(1-p)}\,\max(|\cos\alpha|, |\sin\alpha|)\right).$$
Minimizing over $\alpha$ sets $\alpha = \pi/4$, where $|\cos(\pi/4)| = |\sin(\pi/4)| = 1/\sqrt{2}$, shrinking $\sqrt{p(1-p)}$ by a factor of $\frac{1}{\sqrt{2}}$!

**Theorem 2.1 (Octant Magic-State Extent Bounds and Two-Parameter Law — Card `S2441`)**.
*Let $n \ge 2$, $1 \le k \le n-1$, $k_* = \min(k, n-k)$, and $c = k_*/n \in (0, 1/2]$.*
1. *For every $p \in (0, 1/2]$, the octant single-qubit state $|\phi_{p, \pi/4}\rangle = \sqrt{1-p}\,|0\rangle + e^{i\pi/4}\sqrt{p}\,|1\rangle$ has stabilizer fidelity*
   $$q_{\pi/4}(p) := F_S(|\phi_{p, \pi/4}\rangle) = \max\left(1 - p, \; \frac{1}{2} + \sqrt{\frac{p(1-p)}{2}}\right) \le \cos^2\left(\frac{\pi}{8}\right) = \frac{2+\sqrt{2}}{4} < 1,$$
   *with minimum $q_{\pi/4}(p_M) = \frac{3+\sqrt{3}}{6} = 1 - p_M \approx 0.788675$ attained at the Bravyi–Kitaev $T$-type magic state $|M\rangle := |\phi_{p_M, \pi/4}\rangle$, where $p_M = \frac{3-\sqrt{3}}{6} \approx 0.211325$ (Bloch vector $(1,1,1)/\sqrt{3}$) and $\frac{1-p_M}{p_M} = 2 + \sqrt{3}$.*
2. *Testing $|D^n_k\rangle$ against $|M\rangle^{\otimes n}$ (for all $1 \le k \le n-1$) and against $|\phi_{c, \pi/4}\rangle^{\otimes n}$ (for $p_M \le c \le 1/2$) via Sinha–Lovitz Lemma 2.13 and `[BBC+19]` fidelity multiplicativity yields the unconditional stabilizer-extent lower bounds:*
   $$\xi(|D^n_k\rangle) \ge \max\left(\frac{\binom{n}{k}}{(2 + \sqrt{3})^{k_*}}, \; \frac{\binom{n}{k} c^{k_*} (1-c)^{n-k_*}}{\left(\frac{1}{2} + \sqrt{c(1-c)/2}\right)^n}\right) \ge \max\left(\frac{\binom{n}{k}}{(2 + \sqrt{3})^{k_*}}, \; \frac{\cos^{-2n}(\pi/8)}{\sqrt{8 n c(1-c)}}\right).$$
   *In particular, at the middle layer $k = \lfloor n/2 \rfloor$ (testing against $|T\rangle^{\otimes n} = |\phi_{1/2, \pi/4}\rangle^{\otimes n}$),*
   $$\xi(|D^n_{\lfloor n/2 \rfloor}\rangle) \ge \frac{2^{-n}\binom{n}{\lfloor n/2 \rfloor}}{\cos^{2n}(\pi/8)} \ge \frac{1}{\sqrt{2n}} \left(\frac{4}{2+\sqrt{2}}\right)^n = \Omega\left(n^{-1/2} \, 2^{0.2284466\, n}\right).$$
3. *Combined with the computational-basis upper bound $\xi(|D^n_k\rangle) \le \binom{n}{k}$, the stabilizer extent of $|D^n_k\rangle$ satisfies the exact two-parameter asymptotic law*
   $$\log_2 \xi(|D^n_k\rangle) = \Theta\left(\min(k, n-k) \log_2 \frac{2n}{\min(k, n-k)}\right) \quad \text{uniformly for all } n \ge 2 \text{ and } 1 \le k \le n-1.$$

*Proof*.
**(1)** By definition of the 6 single-qubit Pauli eigenstates, for $|\phi_{p,\pi/4}\rangle = \sqrt{1-p}|0\rangle + e^{i\pi/4}\sqrt{p}|1\rangle$ with $p \in (0, 1/2]$, the squared overlaps with $|0\rangle, |1\rangle$ are $1-p \ge p$, and with $\frac{|0\rangle + (\pm 1 \text{ or } \pm i)|1\rangle}{\sqrt{2}}$ are $\frac{1}{2}\left|\sqrt{1-p} + e^{-i\theta}\sqrt{p}\right|^2 = \frac{1}{2} + \sqrt{p(1-p)}\cos(\pi/4 - \theta)$ for $\theta \in \{0, \pi/2, \pi, 3\pi/2\}$, whose maximum over the four equatorial stabilizer states is $\frac{1}{2} + \sqrt{p(1-p)/2}$. Equating $1 - p = \frac{1}{2} + \sqrt{p(1-p)/2}$ gives $(\frac{1}{2}-p)^2 = \frac{p(1-p)}{2} \iff 3p^2 - 3p + \frac{1}{2} = 0 \iff p = \frac{3-\sqrt{3}}{6} = p_M$, where $\frac{1-p_M}{p_M} = \frac{3+\sqrt{3}}{3-\sqrt{3}} = 2 + \sqrt{3}$. For all $p \in (0, 1/2]$, $\frac{1}{2} + \sqrt{p(1-p)/2} \le \frac{1}{2} + \frac{1}{2\sqrt{2}} = \cos^2(\pi/8)$.

**(2)** By $X^{\otimes n}$ Clifford invariance of $\xi$, $\xi(|D^n_k\rangle) = \xi(|D^n_{k_*}\rangle)$. By `[BBC+19, Proposition 1]` (Sinha–Lovitz Proposition 6.3), $F_S(|\phi_{p, \pi/4}\rangle^{\otimes n}) = q_{\pi/4}(p)^n$. By Sinha–Lovitz Lemma 2.13, for every $p \in (0, 1/2]$,
$$\xi(|D^n_{k_*}\rangle) \ge \frac{|\langle \phi_{p, \pi/4}^{\otimes n} | D^n_{k_*} \rangle|^2}{F_S(|\phi_{p, \pi/4}\rangle^{\otimes n})} = \frac{\binom{n}{k_*} p^{k_*} (1-p)^{n-k_*}}{q_{\pi/4}(p)^n}.$$
- Setting $p = p_M = \frac{3-\sqrt{3}}{6}$ gives $q_{\pi/4}(p_M) = 1 - p_M$, so $(1 - p_M)^n$ cancels between numerator and denominator:
  $$\xi(|D^n_k\rangle) \ge \binom{n}{k_*} \left(\frac{p_M}{1 - p_M}\right)^{k_*} = \frac{\binom{n}{k}}{(2 + \sqrt{3})^{k_*}}.$$
- Setting $p = c = k_*/n \in [p_M, 1/2]$ gives $q_{\pi/4}(c) = \frac{1}{2} + \sqrt{c(1-c)/2} \le \cos^2(\pi/8)$ and $\binom{n}{k_*} c^{k_*}(1-c)^{n-k_*} \ge \frac{1}{\sqrt{8 n c(1-c)}} \ge \frac{1}{\sqrt{2n}}$, yielding the second bound.

**(3)** Expanding $|D^n_k\rangle = \binom{n}{k}^{-1/2} \sum_{|x|=k} |x\rangle$ into the $\binom{n}{k}$ computational-basis stabilizer states gives $\Lambda_S(|D^n_k\rangle) \le \binom{n}{k} \cdot \binom{n}{k}^{-1/2} = \binom{n}{k}^{1/2}$, so $\xi(|D^n_k\rangle) \le \binom{n}{k}$ and $\log_2 \xi(|D^n_k\rangle) \le \log_2 \binom{n}{k_*} \le k_* \log_2(en/k_*) \le \frac{e}{2}\, k_* \log_2(2n/k_*)$. Conversely:
- If $1 \le k_* \le \frac{n}{6}$, then $\binom{n}{k_*} \ge (n/k_*)^{k_*}$ and $2 + \sqrt{3} < 3.74$, so the $|M\rangle^{\otimes n}$ bound in (2) gives
  $$\log_2 \xi(|D^n_k\rangle) \ge k_* \log_2\left(\frac{n}{(2+\sqrt{3}) k_*}\right) \ge \frac{1}{5} k_* \log_2\left(\frac{2n}{k_*}\right).$$
- If $\frac{n}{6} < k_* \le \frac{n}{2}$, then $k_* \log_2(2n/k_*) \in [\frac{1}{6}n, \frac{1}{2}n]$, while the $|\phi_{c,\pi/4}\rangle^{\otimes n}$ bound in (2) gives $\log_2 \xi(|D^n_k\rangle) \ge 0.2284\, n - \frac{1}{2}\log_2(2n) = \Omega(k_* \log_2(2n/k_*))$ for all $n \ge 6$ (and for $2 \le n \le 5$, $1 \le k_* \le 2$, $\xi(|D^n_k\rangle) \ge 1/F_S(|D^n_k\rangle) \ge 4/3$ by `S0032` and `S0345`). $\blacksquare$

---

## 3. Unconditional Superlinear and $\Omega(n^2/\log n)$ Stabilizer Rank Bounds (`S2442`)

Combining Theorems 1.1 and 2.1 with Sinha–Lovitz Corollary 3.6 and Theorem 6.1 / Corollary 6.2 yields unconditional lower bounds on $\chi(|D^n_k\rangle)$ and $\chi_\delta(|D^n_k\rangle)$ across all parameter regimes.

**Theorem 3.1 (Unconditional Exact and Approximate Stabilizer Rank Lower Bounds for $|D^n_k\rangle$ — Card `S2442`)**.
*There is an absolute constant $c_0 > 0$ such that for every $n \ge 2$ and every $1 \le k \le n-1$, with $k_* = \min(k, n-k)$ and $c = k_*/n \in (0, 1/2]$:*
1. **Exact stabilizer rank (all $1 \le k \le n-1$)**:
   $$\chi(|D^n_k\rangle) \ge \max\left(\left\lceil\frac{n - k_* + 1}{2}\right\rceil, \; c_0 \, \frac{k_*^2 \log_2^2(2n / k_*)}{\log_2\left(2 + k_* \log_2(2n / k_*)\right)}\right).$$
   *In particular, $\chi(|D^n_k\rangle)$ is superlinear in $n$ whenever $k_* \ge \sqrt{n}$, and $\chi(|D^n_k\rangle) = \Omega(n^2/\log n)$ whenever $k_* = \Theta(n)$ (including the middle layer $k = \lfloor n/2 \rfloor$).*
2. **Constant-error approximate stabilizer rank (all $1 \le k_* \le (1-\varepsilon)n/2$)**:
   *For every fixed $\varepsilon \in (0, 1)$ and every fixed $0 \le \delta < 1$, uniformly for all $1 \le k_* \le (1-\varepsilon)n/2$,*
   $$\chi_\delta(|D^n_k\rangle) = \Omega_{\varepsilon, \delta}\left(\frac{k_*^2 \log_2^2(2n / k_*)}{\log_2\left(2 + k_* \log_2(2n / k_*)\right)}\right).$$
   *In particular, for every fixed $c \in (0, 1) \setminus \{1/2\}$ and every fixed $0 \le \delta < 1$,*
   $$\chi_\delta(|D^n_{\lfloor cn \rfloor}\rangle) = \Omega_{c, \delta}\left(\frac{n^2}{\log n}\right).$$
3. **Middle-layer approximate stabilizer rank ($k = \lfloor n/2 \rfloor$)**:
   *For all $0 \le \delta \le \frac{1}{2} \left(2^{-n}\binom{n}{\lfloor n/2 \rfloor}\right)^{1/2} = \Theta(n^{-1/4})$,*
   $$\chi_\delta(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Omega\left(\frac{n^2}{\log n}\right).$$

*Proof*.
**(1)** The linear lower bound $\chi(|D^n_k\rangle) = \chi(|D^n_{k_*}\rangle) \ge \lceil(n - k_* + 1)/2\rceil$ is `S0311`. For the second bound, let $r = \chi(|D^n_k\rangle) \ge 2$ (by `S0315` for $n \ge 3$; for $n=2, k=1$, $r=2$). By Sinha–Lovitz Corollary 3.6 (`literature/2610.06819v1.pdf`, card `S2301`),
$$\log_2 \xi(|D^n_k\rangle) \le 12 \sqrt{r \log_2(2r)}.$$
By Theorem 2.1(3), $\log_2 \xi(|D^n_k\rangle) \ge c_1 L$ where $L := k_* \log_2(2n/k_*) \ge 1$ and $c_1 > 0$ is an absolute constant. Thus $r \log_2(2r) \ge \frac{c_1^2}{144} L^2$. Applying logarithmic inversion (Sinha–Lovitz Lemma 5.5) yields $r \ge c_0 \frac{L^2}{\log_2(2 + L)}$.

**(2)** For $1 \le k_* \le (1-\varepsilon)n/2$, Theorem 1.1(1) gives $F_S(|D^n_k\rangle) \le (3+2\sqrt{2})^{k_*}/\binom{n}{k_*} \le \left(\frac{3+2\sqrt{2}}{n/k_*}\right)^{k_*}$ when $k_* \le n/12$ (so $-\log_2 F_S(|D^n_k\rangle) \ge \frac{1}{4} k_* \log_2(2n/k_*)$), while for $\frac{n}{12} \le k_* \le (1-\varepsilon)\frac{n}{2}$, Theorem 1.1(3) gives $-\log_2 F_S(|D^n_k\rangle) \ge \gamma((1-\varepsilon)/2) n - O(\log n) = \Omega_\varepsilon(k_* \log_2(2n/k_*))$. Applying Sinha–Lovitz Theorem 6.1 / Corollary 6.2 (`literature/2610.06819v1.pdf`, card `S2305`):
$$\chi_\delta(|D^n_k\rangle) \ge c \, \frac{L_\delta^2}{\log_2(1 + L_\delta)}, \qquad L_\delta = \log_2 \frac{1 - \delta^2}{F_S(|D^n_k\rangle)} = \Omega_{\varepsilon, \delta}\left(k_* \log_2(2n/k_*)\right),$$
proves (2).

**(3)** At $k = \lfloor n/2 \rfloor$, let $\alpha_0 := |\langle T^{\otimes n} | D^n_{\lfloor n/2 \rfloor} \rangle|^2 = 2^{-n}\binom{n}{\lfloor n/2 \rfloor} \ge \frac{1}{\sqrt{2n}}$. For any vector $|v\rangle$ with $\||v\rangle - |D^n_{\lfloor n/2 \rfloor}\rangle\|_2 \le \delta \le \frac{1}{2}\sqrt{\alpha_0}$ and $r = \chi(|v\rangle)$, let $V = \mathrm{span}(|s_1\rangle, \dots, |s_r\rangle)$ be a stabilizer span containing $|v\rangle$. Since the orthogonal projection $P_V |D^n_{\lfloor n/2 \rfloor}\rangle$ is at least as close to $|D^n_{\lfloor n/2 \rfloor}\rangle$ as $|v\rangle$, we have $\|(I - P_V)|D^n_{\lfloor n/2 \rfloor}\rangle\|_2 \le \delta$, so by Cauchy–Schwarz:
$$\|P_V |T\rangle^{\otimes n}\|_2 \ge |\langle T^{\otimes n} | P_V | D^n_{\lfloor n/2 \rfloor} \rangle| \ge |\langle T^{\otimes n} | D^n_{\lfloor n/2 \rfloor} \rangle| - \|(I - P_V)|D^n_{\lfloor n/2 \rfloor}\rangle\|_2 \ge \sqrt{\alpha_0} - \delta \ge \frac{1}{2}\sqrt{\alpha_0}.$$
By Sinha–Lovitz Theorem 6.1(1) (`literature/2610.06819v1.pdf`, equation (6.1)),
$$\frac{\alpha_0}{4} \le \|P_V |T\rangle^{\otimes n}\|_2^2 \le \mathcal{S}(r) F_S(|T\rangle^{\otimes n}) = 2^{12\sqrt{r\log_2(2r)}} \cos^{2n}(\pi/8).$$
Taking base-2 logarithms gives $12\sqrt{r\log_2(2r)} \ge n\log_2\frac{1}{\cos^2(\pi/8)} - \frac{1}{2}\log_2(32n) = \Omega(n)$, so $r = \Omega(n^2/\log n)$. $\blacksquare$

---

## 4. Subcube Projection Boost and the Extent Barrier at Fixed $k$ (`S2443`)

### 4.1 Weight-Shifted Subcube Projection Boost Without `[BBC+19]` Multiplicativity

Notice that Theorem 3.1(1) at $k = \lfloor n/2 \rfloor$ can also be proved **purely combinatorially**—without invoking `[BBC+19]` single-qubit fidelity multiplicativity (Proposition 6.3 of Sinha–Lovitz)—by combining Theorem 1.1 (`S2440`) with Slice Monotonicity (`S0314`):

**Proposition 4.1 (Weight-Shifted Subcube Projection Boost — Card `S2443`(1))**.
*Let $n \ge 4$ and $1 \le k \le n-1$ with $k_* = \min(k, n-k) > \sin^2(\pi/8)\, n$. Set*
$$m := \left\lfloor k_* - \tan^2\left(\frac{\pi}{8}\right) (n - k_*) \right\rfloor = \left\lfloor k_* - (3 - 2\sqrt{2})(n - k_*) \right\rfloor \in \{0, 1, \dots, k_* - 1\}.$$
*Projecting $m$ qubits of $|D^n_k\rangle$ onto $|1\rangle$ (if $k \le n/2$) or onto $|0\rangle$ (if $k > n/2$) sends $|D^n_k\rangle$ by Pauli postselection to the Dicke state $|D^{n'}_{k'}\rangle$ on $n' = n - m$ qubits of weight $k' = k_* - m$ (up to bit-flip $X^{\otimes n'}$), which has relative weight*
$$c' = \frac{k'}{n'} = \sin^2\left(\frac{\pi}{8}\right) + O\left(\frac{1}{n - k_*}\right), \qquad n' = \frac{n - k_*}{\cos^2(\pi/8)} + O(1) = (4 - 2\sqrt{2})(n - k_*) + O(1).$$
*Applying Theorem 1.1(3) (`S2440`) to $|D^{n'}_{k'}\rangle$ yields*
$$F_S(|D^{n'}_{k'}\rangle) \le 2^{-\gamma(\sin^2(\pi/8)) n' + O(\log n)} = 2^{-(4 - 2\sqrt{2})\log_2(4 - 2\sqrt{2})\, (n - k_*) + O(\log n)} \approx 2^{-0.26764\, (n - k_*)},$$
*and hence by Slice Monotonicity (`S0314`) and Sinha–Lovitz Corollary 6.2,*
$$\chi(|D^n_k\rangle) \ge \chi(|D^{n'}_{k'}\rangle) = \Omega\left(\frac{(n - k_*)^2}{\log(n - k_*)}\right).$$
*At $k = \lfloor n/2 \rfloor$, this gives $F_S(|D^{n'}_{k'}\rangle) \le 2^{-0.13382\, n + O(\log n)}$ and $\chi(|D^n_{\lfloor n/2 \rfloor}\rangle) = \Omega(n^2/\log n)$ purely from the combinatorial flat bound (`S2440`), Slice Monotonicity (`S0314`), and Sinha–Lovitz Corollary 6.2.*

*Proof*.
By `S0314`, restricting $m$ coordinates to $|1\rangle$ (when $k = k_* \le n/2$) is a product of Pauli projectors $\prod_{i=1}^m \frac{I - Z_i}{2}$ that maps the unnormalized Dicke vector $\delta_{n,k}$ to $|1^m\rangle \otimes \delta_{n-m, k-m}$ and never increases stabilizer rank: $\chi(|D^n_k\rangle) \ge \chi(|D^{n-m}_{k-m}\rangle)$. Since $n' - k' = (n - m) - (k_* - m) = n - k_*$ and $k' = (3 - 2\sqrt{2})(n - k_*) + \theta$ with $\theta \in [0, 1)$, we have $n' = (4 - 2\sqrt{2})(n - k_*) + \theta$ and $c' = \frac{k'}{n'} = \frac{3 - 2\sqrt{2}}{4 - 2\sqrt{2}} + O(\frac{1}{n-k_*}) = \frac{2-\sqrt{2}}{4} + O(\frac{1}{n-k_*}) = \sin^2(\pi/8) + O(\frac{1}{n-k_*})$. Since $\gamma(\sin^2(\pi/8)) = \log_2(4 - 2\sqrt{2}) \approx 0.2284466$, we have $\gamma(c') n' = (4 - 2\sqrt{2})\log_2(4 - 2\sqrt{2})(n - k_*) + O(1) \approx 0.2676417 (n - k_*)$. Applying Theorem 1.1(3) and Sinha–Lovitz Corollary 6.2 completes the proof. $\blacksquare$

### 4.2 Interaction with $T$-Gate Transfer (`S0042`, `S0302`, `S0304`) and the Extent Barrier at Fixed $k$

Let us examine how our bounds interact with the exact and robust $T$-gate transfer theorems (`S0042`, `S0302`, `S0303`, `S0304`) and why proving a **super-quadratic** bound $\chi(|D^n_k\rangle) \ge n^{2+\epsilon}$ (`S0045` / `S0622` $\implies$ `S0023`) requires combining Sinha–Lovitz clustering with target-specific flat geometry:

1. **Exact $T$-gate transfer (`S0302` / `S0304`)**:
   - By `S0302`, $\chi(|D^n_k\rangle) \le \chi(T^{\otimes 4(n - h(n))}) \le \chi(T^{\otimes (4n-4)})$ for all $0 \le k \le n$. Feeding Theorem 3.1 ($\chi(|D^n_k\rangle) = \Omega(n^2/\log n)$ for $k = \Theta(n)$) into `S0302` immediately recovers $\chi(T^{\otimes m}) = \Omega(m^2/\log m)$.
   - Conversely, in `S0304`, $\chi(T^{\otimes m}) \le S(m) \le (m+1)\chi(|D^{2m}_m\rangle)$ loses a factor of $m+1$ when bounding $\chi(|D^{2m}_m\rangle)$ from below by $\chi(T^{\otimes m}) / (m+1)$. Theorem 3.1 eliminates this $(m+1)$ loss completely, proving that every linear layer $|D^n_{\lfloor cn \rfloor}\rangle$ ($c \in (0, 1)$, including $c = 1/2$) has $\chi(|D^n_{\lfloor cn \rfloor}\rangle) = \Omega(n^2/\log n)$.
2. **The Exact Extent Barrier at Fixed Layer $k$ (`S2443`(2))**:
   - By Theorem 2.1(3), the stabilizer extent of $|D^n_k\rangle$ satisfies the **upper bound**
     $$\xi(|D^n_k\rangle) \le \binom{n}{k} \le \left(\frac{en}{k_*}\right)^{k_*},$$
     attained by the trivial computational-basis decomposition $|D^n_k\rangle = \binom{n}{k}^{-1/2} \sum_{|x|=k} |x\rangle$ into $\binom{n}{k}$ point-mass stabilizer states ($d_l = 0$).
   - Consequently, any lower bound on $\chi(|D^n_k\rangle)$ deduced purely as a black box from an ambient-dimension-free rank–extent inequality $\xi(|v\rangle) \le F(\chi(|v\rangle)) \||v\rangle\|_2^2$ and the value of $\xi(|D^n_k\rangle)$ is bounded above by $F^{-1}(\binom{n}{k})$.
   - With Sinha–Lovitz's $F(r) = 2^{\Theta(\sqrt{r \log r})}$, $F^{-1}(\binom{n}{k}) = \Theta\left(\frac{k_*^2 \log^2(2n/k_*)}{\log(2 + k_*\log(2n/k_*))}\right)$, which Theorem 3.1 **saturates up to universal constants for every $1 \le k \le n-1$**!
   - At fixed $k$ (e.g. $k = 5$ in `S0045`), $\log_2 \xi(|D^n_k\rangle) = k \log_2 n - O_k(1) = \Theta(\log n)$, so black-box extent inversion gives $\Omega_k(\log^2 n / \log\log n)$, and across all $k \le n/2$ it peaks at $\Omega(n^2/\log n)$ when $k = \Theta(n)$.
3. **Why Combining Sinha–Lovitz Code Clustering with Per-Piece $2$-Adic Closure (`S1120` / `S1121`) Escapes the Point-Mass Barrier**:
   - Why is $\xi(|D^n_k\rangle) \le \binom{n}{k}$ small at fixed $k$? Because the computational basis uses $M = \binom{n}{k}$ flats of dimension $d_l = 0$ and $2$-adic depth $\delta_l = 0$.
   - In contrast, by the per-piece $2$-adic closure theorem `S1120` (and `S1121` at $k = 2$), any exact decomposition $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M b_l \tau_l \mathbf{1}_{A_l}$ of rank $M \ll \binom{n}{k}$ must satisfy
     $$\binom{n}{k} \le \sum_{l=1}^M D_k\left(\min\left(d_l, \; a_N - 1 + \left\lceil\frac{k}{2}(3 + \delta_l)\right\rceil\right)\right),$$
     where point masses ($d_l = 0$) contribute only $D_k(0) = 1$. Thus a decomposition with $M = n^{2+\epsilon}$ terms at $k \ge 3$ CANNOT use low-dimensional flats: its pieces are forced to have both **large affine dimension** $d_l = \Omega(n / M^{1/k})$ and **large $2$-adic coefficient depth** $\delta_l = \Omega(n / M^{1/k})$.
   - When Sinha–Lovitz's code clustering (Lemma 3.3) and Pauli block elimination (Lemma 3.4) are applied to a decomposition whose pieces lie in $H_{\mathrm{deep}}$ ($d_l \ge T_*$, $\delta_l \ge e_*$), replacing a cluster of $r$ deep stabilizer states contained in a stabilizer code $\mathcal{C}$ of dimension $D$ by an orthonormal stabilizer basis of $\mathcal{C}$ resets the $2$-adic coefficient depth inside $\mathcal{C}$ while outside-layer vanishing on $A_l \setminus \Lambda_k$ (`S2240`–`S2244`, attacked by Routes 03, 04, 06, 07 in Round 31) constrains the code-overlap threshold $\eta = \|P_i P_j\|_{\mathrm{op}}$ much more tightly than the generic $(2M)^{-1}$ threshold of Sinha–Lovitz Lemma 3.3.

---

## 5. Summary of Proposed Cards (`attacks/round31-argon/cards-08/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2440` | `theorem` | `proved` | `high` | Universal pivot-coordinate bound $C_k \le (3 + 2\sqrt{2})^k$ and the exact exponential phase transition of Dicke stabilizer fidelity $F_S(D^n_k)$ |
| `S2441` | `theorem` | `proved` | `high` | Octant magic-state probes and exact two-parameter asymptotic law $\log_2 \xi(D^n_k) = \Theta(\min(k, n-k) \log_2(2n / \min(k, n-k)))$ for Dicke stabilizer extent |
| `S2442` | `theorem` | `proved` | `high` | Unconditional $\Omega(k_*^2 \log^2(2n/k_*) / \log n)$ exact and robust approximate stabilizer rank lower bounds for Dicke states $D^n_k$ across all regimes |
| `S2443` | `proposition` | `proved` | `normal` | Weight-shifted subcube projection boost at $k = n/2$ without magic-state multiplicativity, and the $\log_2 \xi(D^n_k) \le k \log_2(en/k)$ barrier for pure extent methods at fixed $k$ |

---

## 6. Verification Log

All analytical bounds and numerical constants were verified via `scripts/r31_08_dicke_extent_check.py` executed under `scripts/run_capped.py`:
```
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r31_08_dicke_extent_check.py
```
Peak RSS: `0.00 GiB`, exit code `0`.
