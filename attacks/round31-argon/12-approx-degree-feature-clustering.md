# Route 12: Approximate Degree via Sinha–Lovitz Code Clustering, Symplectic-Rank Balls, and Parity Decision Trees

Round 31 (Branch `argon`), Agent 12. Assigned ID block: `S2520`–`S2539`. Cards in `attacks/round31-argon/cards-12/`.

## Executive Summary

We investigate the Approximate-Degree Conjecture (`S1425`: $\deg_{\epsilon_0}(f) \le C \chi(f)^\beta$ with $\beta < 1/4$ for Boolean functions $f : \mathbb{F}_2^n \to \{0,1\}$, which implies $\chi(T^{\otimes m}) \ge m^{2+\epsilon}$ via `S1426`) through the lens of Sinha and Lovitz's stabilizer code merging and Pauli block elimination (`literature/2610.06819v1.pdf`, Lemmas 3.1–3.4 and Theorem 3.5).

1. **Audit of Direct Substitution into the Coefficient-Mass Laws (`S1483` / `S1700` / `S1704`)**:
   - In `S1483`, $L = \sum_i |c_i|$ is the unnormalised coefficient $\ell_1$-mass for primitive stabilizer pieces $s_i : \mathbb{F}_2^n \to \{0\} \cup \mu_4$. In `S1700`, $L_\mu = \sum_i |c_i| 2^{-\mathrm{codim}(A_i)/2} = 2^{-n/2} \sum_i |c_i| \|s_i\|_2$ is the measure-weighted mass, whose minimum over all decompositions is $L_\mu(f) = 2^{-n/2} \Lambda_S(|f\rangle) = \sqrt{\delta(f)\,\xi(\hat{f})}$, where $\delta(f) = 2^{-n}\|f\|_2^2$ is the density of $f$ and $\xi(\hat{f})$ is the stabilizer extent of $\hat{f} = f / \|f\|_2$.
   - Substituting Sinha–Lovitz Corollary 3.6 ($\xi(\hat{f}) \le 2^{12\sqrt{k\log_2(2k)}}$ for $k = \chi(f)$) into `S1700` yields the unconditional density-sensitive degree bound (**Proposition 1.1**, card `S2527`):
     $$\deg_\epsilon(f) = O\left(\frac{\sqrt{\delta(f)}}{\epsilon}\, 2^{6\sqrt{k\log_2(2k)}} \sqrt{k\log k}\right).$$
     For constant-density targets like $\mathrm{MOD}_3$ ($t^{(n)}_{3,0}$, where $\delta_0 \approx 1/3$), this gives $\deg_\epsilon(f) \le 2^{O(\sqrt{k\log k})}$, which is weaker than the pointwise feature bound `S1421` ($\deg_\epsilon(f) \le k(\lceil\log_2(k/\epsilon)\rceil + 3)$). The reason is explained by `S1702` and `S1704`: $L_\mu(t^{(n)}_{3,0}) \ge \delta_0(\sqrt{6}-\sqrt{2})^n$ is unconditionally exponential in $n$ (and combining `S1702` with Sinha–Lovitz Corollary 3.6 immediately yields $\chi(t^{(n)}_{3,0}) = \Omega(n^2/\log n)$ without Smolensky), whereas the Sinha–Lovitz recursion tree in Lemma 3.4/Theorem 3.5 branches over $\lfloor k/r \rfloor$ levels of Pauli projectors $Q_g = (I-g)/2$, multiplying the $\ell_2$-normalised extent bound by $\sqrt{2}$ per level and expanding the decomposition into $M \le (2k)^{4r} 2^{\lfloor k/r \rfloor + 1}$ stabilizer states.

2. **New Positive Theorems from Feature-Space Clustering & Block Elimination (`S2520`–`S2526`)**:
   Instead of passing through the global scalar extent $\xi(\hat{f})$, we analyze how Sinha–Lovitz code merging and Pauli block elimination act directly on the **$\mathbb{F}_2$-polynomial features** $(\mathbf{1}_{A_i}, \ell_i, q_i)$ of a stabilizer decomposition:
   - **Canonical Feature Structure of a Stabilizer Code (`S2520`, Lemma 2.1)**: For any stabilizer code $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ of dimension $d = 2^\ell$ and any reference stabilizer state $|u_0\rangle \in \mathcal{C}$ with support flat $A_0$ ($\mathrm{codim}(A_0) = \kappa_0$) and phase $\tau_0(x) = i^{\ell_0(x)}(-1)^{q_0(x)}$, the orthonormal Pauli-translate basis $\{|u_y\rangle = P^y |u_0\rangle : y \in \mathbb{F}_2^\ell\}$ of $\mathcal{C}$ has **identical degree-2 quadratic phase $(-1)^{q_0(x)}$** across all $2^\ell$ basis states! Every vector $v \in \mathcal{C}$ is supported on a single master flat $A_{\mathcal{C}}$ of codimension $\kappa_{\mathcal{C}} = \kappa_0 - \ell_X$ ($\ell_X \le \ell$), and on $A_{\mathcal{C}}$ the twisted function $\overline{\tau_0(x)} v(x)$ depends on **at most $\ell = \log_2(\dim \mathcal{C})$ affine-linear forms** (and zero quadratic forms).
   - **Code-Cluster Feature Degree Bound (`S2521`, Theorem 2.2)**: If $f : \mathbb{F}_2^n \to \{0,1\}$ is decomposed into $C$ code clusters $f = \sum_{j=1}^C v_j$ with $v_j \in \mathcal{C}_j$ ($\dim \mathcal{C}_j = d_j$), factoring out $\tau^{(1)}_0(x)$ via $f(x) = \mathbf{1}\{\overline{\tau^{(1)}_0(x)} f(x) \ne 0\}$ and dropping master flats of codimension $> s = \lceil \log_2(C/\epsilon) \rceil$ yields:
     $$\deg_\epsilon(f) \le C\bigl(\lceil \log_2(C/\epsilon) \rceil + 3\bigr) + \sum_{j=1}^C \log_2 d_j - 2.$$
     This strictly sharpens `S1421` ($C=r$, $d_j=1$) and shows that merging any two clusters with $\mathrm{Tr}(P_a P_b) > \frac{\epsilon}{8C}$ **strictly decreases** the $\mathbb{F}_2$-polynomial degree bound by eliminating a full flat indicator and a quadratic form at the price of only $-\log_2 \mathrm{Tr}(P_a P_b)$ linear forms.
   - **Exact Symplectic Index Formula & Phase-Free Code Merging (`S2522`, Proposition 3.1)**: For any two stabilizer states $|s_1\rangle, |s_2\rangle$ with support direction subspaces $V_1, V_2 \le \mathbb{F}_2^n$ and phase bilinear forms $\tilde{B}_1, \tilde{B}_2$, their phase-free stabilizer intersection $G_{s_1} \cap G_{s_2}$ satisfies the exact identity
     $$\log_2 \frac{2^n}{|G_{s_1} \cap G_{s_2}|} = \dim\bigl(V_1 / (V_1 \cap V_2)\bigr) + \dim\bigl(V_2 / (V_1 \cap V_2)\bigr) + \mathrm{rank}\bigl((\tilde{B}_1 - \tilde{B}_2)\big|_{V_1 \cap V_2}\bigr).$$
     Moreover, for any two stabilizer codes $\mathcal{C}_1, \mathcal{C}_2$ (even when $P_1 P_2 = 0$), the sign discrepancy on $G_1 \cap G_2$ is a group homomorphism into $\{\pm 1\}$, so $[G_1 \cap G_2 : H_1 \cap H_2] \in \{1, 2\}$ and $\dim(\mathcal{C}_1 \vee \mathcal{C}_2) \le 2 \cdot 2^n / |G_1 \cap G_2|$.
   - **Orthonormal Basis Support & Radius-Controlled Tree Clustering (`S2523`, Theorem 3.2)**: In the orthonormal stabilizer basis $\{|u_y\rangle : y \in \mathbb{F}_2^n\}$ of a reference stabilizer state $|s_*\rangle$, every stabilizer state $|s_i\rangle$ is supported on an affine flat $S_i \subseteq \mathbb{F}_2^n$ of size $|S_i| = 2^n / |G_{s_i} \cap G_{s_*}|$. Consequently, for any cluster $T$ of stabilizer states spanning a tree of **radius $\Delta$** from $s_* \in T$ with edge index $[G_{s_i} : G_{s_i} \cap G_{s_j}] \le M$ (e.g. $|\langle s_i | s_j \rangle| \ge M^{-1/2}$), any linear combination $v_T = \sum_{i \in T} c_i |s_i\rangle$ is supported on the **union** $\bigcup_{i \in T} S_i$ of at most $|T| M^\Delta$ orthonormal stabilizer states $|u_y\rangle$, giving
     $$\xi(v_T) \le |T| M^\Delta \|v_T\|_2^2.$$
     This replaces Sinha–Lovitz's exponential-in-size code bound $M^{|T|-1}$ by $|T| M^\Delta$, which is polynomial ($|T| M \le 4k^3$) for star clusters ($\Delta = 1$) of arbitrary size $|T| \le k$.
   - **Symplectic-Rank Ball / Twisted-Parseval Extent, Degree, and Depth Theorem (`S2524`, Theorem 4.1)**: If $f : \mathbb{F}_2^n \to \{0,1\}$ is a sum of $r$ stabilizer terms $c_i s_i$ whose quadratic forms $q_i$ differ from a reference quadratic form $q_*$ by quadratic forms of symplectic rank $2d_i$ on $A_i$, then: (i) partitioning each $A_i$ into $2^{d_i}$ Lagrangian coset subflats eliminates all quadratic phases simultaneously without changing the coefficients $c_i$ or the 2-adic depth $D$; (ii) if all $A_i = \mathbb{F}_2^n$, then $(-1)^{q_*} f \in \{0, \pm 1\}$ has Fourier sparsity $\sigma \le \sum_{i=1}^r 2^{2d_i + 1}$, giving an **orthonormal** full-support stabilizer decomposition of $f$ with $\xi(\hat{f}) \le \sigma$, $L_\mu(f) \le \sqrt{\sigma \delta(f)}$, and unconditional approximate degree $\deg_\epsilon(f) = O(\epsilon^{-1}\sqrt{\sigma\delta(f)}\log(\sigma/\epsilon))$.
   - **Parity Decision Tree & Telescoping Pure-$Z$ / Pure-$X$ Block Elimination (`S2525`, Proposition 5.1)**: Approximate degree over $\mathbb{F}_2$ satisfies the parity-decision-tree subadditivity law $\deg_\epsilon(f) \le d + \max_L \deg_\epsilon(f|_L)$ with **no degradation of $\epsilon$**. Consequently, if $r$ terms lie inside a common flat $A_{\mathcal{C}}$ of codimension $\ge s = \lceil \log_2(1/\delta) \rceil$, telescoping pure-$Z$ block elimination eliminates all $r$ terms simultaneously at an **additive** degree cost of only $+s$ ($\deg_\epsilon(f) \le s + \max_{j \le s} \deg_{\epsilon-\delta}(f|_{B_j})$). Dual pure-$X$ block elimination $Q_g = (I - (-1)^c X^a)/2$ eliminates all $r$ translation-invariant terms while preserving real polynomial degree and reducing $\mathbb{F}_2$-degree modulo $2$ via the directional derivative $\Delta_a f$.
   - **Hybrid Clustering–Sampling Approximate Degree Law (`S2526`, Proposition 5.2)**: Combining `S2521` with `S1700` on any decomposition partitioned into $C$ pairwise $(2k)^{-1}$-nearly-orthogonal codes of dimensions $d_1, \dots, d_C$ gives the simultaneous bound $\deg_\epsilon(f) \le \min\bigl(C(\lceil\log_2(C/\epsilon)\rceil+3) + \sum_j \log_2 d_j,\, \tilde{O}_\epsilon(\sqrt{\delta(f)\sum_j d_j})\bigr)$. In particular, terminal clustering at threshold $r=2$ achieves $\deg_\epsilon(f) = \tilde{O}_\epsilon(\sqrt{k\delta(f)})$ (exponent $\beta = 1/2$).

---

## 1. Audit of `S1483`, `S1700`, and `S1704` under Sinha–Lovitz Theorem 3.5

Let $f : \mathbb{F}_2^n \to \{0,1\}$ have density $\delta(f) = 2^{-n}\sum_{x \in \mathbb{F}_2^n} f(x) = 2^{-n}\|f\|_2^2$ (where $\|f\|_2 = (\sum_x |f(x)|^2)^{1/2}$ is the counting $\ell_2$-norm) and exact stabilizer rank $k = \chi(f) \ge 1$.

In `S1483`, a decomposition is written in terms of unnormalised primitive stabilizer states $s_i(x) = \mathbf{1}_{A_i}(x) \tau_i(x) \in \{0\} \cup \mu_4$ as $f = \sum_{i=1}^M \alpha_i s_i$, with unnormalised $\ell_1$-mass $L = \sum_{i=1}^M |\alpha_i|$.
In terms of unit-$\ell_2$ stabilizer states $|s_i\rangle = 2^{-d_i/2} s_i$ (where $d_i = \dim A_i = n - \kappa_i$ and $\kappa_i = \mathrm{codim}(A_i)$), a decomposition $f = \sum_{i=1}^M c_i |s_i\rangle$ has $\alpha_i = c_i 2^{-d_i/2}$, so the measure-weighted mass of `S1700` is:
$$L_\mu = \sum_{i=1}^M |\alpha_i| 2^{-\kappa_i/2} = \sum_{i=1}^M |c_i| 2^{-(d_i + \kappa_i)/2} = 2^{-n/2} \sum_{i=1}^M |c_i|.$$
Minimizing over all stabilizer decompositions of $f$ (of arbitrary length $M$) gives:
$$L_\mu(f) = 2^{-n/2} \Lambda_S(|f\rangle) = 2^{-n/2} \|f\|_2 \Lambda_S(|\hat{f}\rangle) = \sqrt{\delta(f)\,\xi(\hat{f})},$$
where $\hat{f} = f / \|f\|_2$ is the normalized state vector and $\xi(\hat{f}) = \Lambda_S(|\hat{f}\rangle)^2$ is its stabilizer extent. Notice the exact hierarchy between $L_\mu$, $L$, and $\Lambda_S(|f\rangle)$:
$$L_\mu = 2^{-n/2} \sum_{i=1}^M |c_i| \le L = \sum_{i=1}^M |c_i| 2^{-d_i/2} \le \sum_{i=1}^M |c_i| = 2^{n/2} L_\mu.$$

**Proposition 1.1 (Unconditional density–extent approximate degree bound via Sinha–Lovitz; card `S2527`).**
*Let $f : \mathbb{F}_2^n \to \{0,1\}$ have stabilizer rank $\chi(f) = k \ge 1$ and density $\delta(f) = |f^{-1}(1)| 2^{-n}$. Then the infimum $L_\mu(f)$ of $\sum_i |\alpha_i| 2^{-\mathrm{codim}(A_i)/2}$ over all unnormalised stabilizer decompositions $f = \sum_i \alpha_i s_i$ satisfies*
$$L_\mu(f) \le \sqrt{\delta(f)}\, 2^{6\sqrt{k\log_2(2k)}},$$
*and for every $\epsilon \in (0, 1/2)$ and every integer $2 \le r \le k$ (when $k \ge 2$),*
$$L_\mu(f) \le \sqrt{\delta(f)}\,(2k)^{2r} \bigl(2^{\lfloor k/r \rfloor + 1} - 1\bigr)^{1/2}, \qquad \deg_\epsilon(f) \le \frac{404 L_\mu(f)}{\epsilon}\left(2\log_2 \frac{101 L_\mu(f)}{\epsilon} + 1\right).$$

*Proof.* By Sinha–Lovitz Theorem 3.5 and Corollary 3.6 (`literature/2610.06819v1.pdf`, card `S2301`), any vector $|f\rangle$ with $\chi(|f\rangle) = k$ satisfies $\Lambda_S(|f\rangle)^2 = \xi(|f\rangle) \le (2k)^{4r}(2^{\lfloor k/r\rfloor + 1} - 1)\|f\|_2^2 \le 2^{12\sqrt{k\log_2(2k)}} \|f\|_2^2$. Since $\|f\|_2 = 2^{n/2}\sqrt{\delta(f)}$ and $L_\mu(f) = 2^{-n/2}\Lambda_S(|f\rangle)$, taking square roots gives the stated bounds on $L_\mu(f)$. Substituting a decomposition achieving $L_\mu$ within an arbitrarily small tolerance into `S1700` (whose bound is continuous in $L_\mu$ and independent of the number of terms $M$ in the decomposition) yields the bound on $\deg_\epsilon(f)$. $\square$

**Why direct substitution into `S1700` cannot give $\deg_\epsilon(f) \le C k^\beta$ for dense targets (`S1702` / `S1704`)**:
1. In Sinha–Lovitz Lemma 3.4, each block-elimination step replaces $|v\rangle$ by $P_{\mathcal{C}}|v\rangle + 2\mathbb{E}_{g \in H_{\mathcal{C}}} Q_g |v\rangle$. Although each individual branch $Q_g |v\rangle$ has stabilizer rank at most $k - r$, reconstructing $|v\rangle$ averages over all $|H_{\mathcal{C}}| = 2^n / \dim\mathcal{C}$ Pauli operators $g \in H_{\mathcal{C}}$ with a prefactor of $2$. Because $\mathbb{E}_g \|Q_g |v\rangle\|_2 \le \frac{1}{\sqrt{2}}\|(I - P_{\mathcal{C}})|v\rangle\|_2$, each of the $\lfloor k/r \rfloor$ recursion steps multiplies the $\ell_2$-normalised coefficient sum by $\sqrt{2}$, producing $2^{\Omega(k/r)}$ branches and total extent $2^{\Theta(\sqrt{k\log k})}$.
2. Moreover, by `S1702`, for the $\mathrm{MOD}_3$ target $t^{(n)}_{3,0}$, **every** stabilizer decomposition of any length $M$ has $L_\mu(t^{(n)}_{3,0}) \ge \delta_0(\sqrt{6}-\sqrt{2})^n$. Combining `S1702` with Proposition 1.1 immediately yields $\chi(t^{(n)}_{3,0}) = \Omega(n^2/\log n)$ (without Smolensky's theorem), and proves that no bound depending on $f$ solely through $L_\mu(f)$ can yield a polynomial upper bound $\deg_{\epsilon_0}(f) \le C \chi(f)^\beta$ unless $\chi(t^{(n)}_{3,0}) = 2^{\Omega(n)}$ is proved simultaneously (`S1704`).

To bypass the $2^{\lfloor k/r \rfloor}$ branch-averaging blowup of $\Lambda_S(|f\rangle)$, we must exploit the fact that the space of $\mathbb{F}_2$-polynomials (or real polynomials) of degree $\le d$ is a **linear subspace**, and analyze the polynomial features of code clusters and Pauli projections directly.

---

## 2. Canonical Feature Structure of a Stabilizer Code and the Code-Cluster Degree Bound

We first prove that when stabilizer states lie in a common stabilizer code $\mathcal{C}$ of dimension $d = 2^\ell$, they do **not** contribute independent quadratic forms or independent flat indicators: the entire code $\mathcal{C}$ shares a **single** degree-2 quadratic phase and a **single** master affine flat.

**Lemma 2.1 (Canonical feature structure of a stabilizer code; card `S2520`).**
*Let $\mathcal{C} \subseteq (\mathbb{C}^2)^{\otimes n}$ be a stabilizer code of dimension $d = 2^\ell$ ($\ell \ge 0$), and let $|u_0\rangle \in \mathcal{C}$ be any normalized stabilizer state in $\mathcal{C}$, written in the computational basis as*
$$|u_0\rangle(x) = 2^{-\dim(A_0)/2} \mathbf{1}_{A_0}(x) \tau_0(x), \qquad \tau_0(x) = i^{\ell_0(x)} (-1)^{q_0(x)},$$
*where $A_0 = x_0 + V_0 \subseteq \mathbb{F}_2^n$ is an affine flat of codimension $\kappa_0 = n - \dim(V_0)$, $\ell_0 : \mathbb{F}_2^n \to \{0,1\}$ is affine-linear ($\deg_{\mathbb{F}_2} \ell_0 \le 1$), and $q_0 : \mathbb{F}_2^n \to \{0,1\}$ is quadratic ($\deg_{\mathbb{F}_2} q_0 \le 2$). Then:*
1. *$\mathcal{C}$ admits an orthonormal stabilizer basis $\{|u_y\rangle : y \in \mathbb{F}_2^\ell\}$ of the form $|u_y\rangle = P_1^{y_1} \cdots P_\ell^{y_\ell} |u_0\rangle$ for Pauli operators $P_r = i^{c_r} X^{a_r} Z^{b_r} \in \mathcal{P}_n$ ($1 \le r \le \ell$).*
2. *Every basis state $|u_y\rangle$ ($y \in \mathbb{F}_2^\ell$) has the **exact same quadratic phase $(-1)^{q_0(x)}$** as $|u_0\rangle$: specifically, writing $a(y) = \sum_{r=1}^\ell y_r a_r \in \mathbb{F}_2^n$, there exist an affine-linear form $\ell_y : \mathbb{F}_2^n \to \{0,1\}$ and a scalar $\zeta_y \in \mu_4$ such that*
   $$|u_y\rangle(x) = 2^{-\dim(A_0)/2} \zeta_y \, \mathbf{1}_{A_0 + a(y)}(x) \, i^{\ell_0(x)} (-1)^{q_0(x) \oplus \ell_y(x)},$$
   *where the linear part of $\ell_y(x)$ depends $\mathbb{F}_2$-linearly on $y \in \mathbb{F}_2^\ell$.*
3. *Let $W_X = \mathrm{span}_{\mathbb{F}_2}(a_1, \dots, a_\ell)$ and $\ell_X = \dim\bigl(W_X / (W_X \cap V_0)\bigr) \le \min(\ell, \kappa_0)$. Then all $2^\ell$ flats $A_0 + a(y)$ are contained in the single master affine flat $A_{\mathcal{C}} := A_0 + W_X$ of codimension $\kappa_{\mathcal{C}} = \kappa_0 - \ell_X$, and there exist $\ell$ affine-linear forms $\lambda_1, \dots, \lambda_\ell : \mathbb{F}_2^n \to \{0,1\}$ (of which $\ell_X$ are defining equations of $A_0$ inside $A_{\mathcal{C}}$) such that for every vector $v \in \mathcal{C}$,*
   $$v(x) = \mathbf{1}_{A_{\mathcal{C}}}(x) \, \tau_0(x) \, \Psi_v\bigl(\lambda_1(x), \dots, \lambda_\ell(x)\bigr)$$
   *for a function $\Psi_v : \{0,1\}^\ell \to \mathbb{C}$.*

*Proof.*
(1) Since $|u_0\rangle \in \mathcal{C}$, the canonical signed stabilizer group $H_{\mathcal{C}}$ of $\mathcal{C}$ ($|H_{\mathcal{C}}| = 2^{n-\ell}$) is a subgroup of index $2^\ell$ in the signed stabilizer group $H_{u_0}$ ($|H_{u_0}| = 2^n$). Choose generators $g_1, \dots, g_n$ of $H_{u_0}$ such that $g_1, \dots, g_{n-\ell}$ generate $H_{\mathcal{C}}$. By Lemma 2.4 of `literature/2610.06819v1.pdf` (standard symplectic duality on $\overline{\mathcal{P}}_n$), there exist Paulis $P_1, \dots, P_\ell \in \mathcal{P}_n$ such that $P_r$ commutes with $g_1, \dots, g_{n-\ell}$ (hence preserves $\mathcal{C}$) and $P_r g_{n-\ell+r'} P_r^\dagger = (-1)^{\delta_{r,r'}} g_{n-\ell+r'}$ for $1 \le r, r' \le \ell$. Then $|u_y\rangle := P_1^{y_1} \cdots P_\ell^{y_\ell} |u_0\rangle$ ($y \in \mathbb{F}_2^\ell$) has signed stabilizer group $\langle g_1, \dots, g_{n-\ell}, (-1)^{y_1} g_{n-\ell+1}, \dots, (-1)^{y_\ell} g_n \rangle$, so $\{|u_y\rangle : y \in \mathbb{F}_2^\ell\}$ are $2^\ell$ mutually orthogonal normalized stabilizer states in $\mathcal{C}$, forming an orthonormal basis of $\mathcal{C}$.

(2) Write $P^y := P_1^{y_1} \cdots P_\ell^{y_\ell} = i^{c(y)} X^{a(y)} Z^{b(y)}$, where $a(y) = \sum_{r=1}^\ell y_r a_r$ and $b(y) = \sum_{r=1}^\ell y_r b_r$ are $\mathbb{F}_2$-linear in $y \in \mathbb{F}_2^\ell$. In the computational basis, $(P^y |u_0\rangle)(x) = i^{c(y)} (-1)^{b(y) \cdot x} |u_0\rangle(x \oplus a(y))$.
First, $\mathbf{1}_{A_0}(x \oplus a(y)) = \mathbf{1}_{A_0 + a(y)}(x)$.
Second, for the degree-1 $\mathbb{F}_2$-polynomial $\ell_0(x) = \gamma_0 \cdot x \oplus \epsilon_0$, using the identity $u \oplus w = u + w - 2uw$ for $u, w \in \{0,1\}$, we have in $\mathbb{Z}_4$:
$$\ell_0(x \oplus a(y)) = (\gamma_0 \cdot x \oplus \epsilon_0) \oplus (\gamma_0 \cdot a(y)) \equiv \ell_0(x) + (\gamma_0 \cdot a(y)) + 2(\gamma_0 \cdot x \oplus \epsilon_0)(\gamma_0 \cdot a(y)) \pmod 4,$$
so $i^{\ell_0(x \oplus a(y))} = i^{\gamma_0 \cdot a(y)} i^{\ell_0(x)} (-1)^{(\gamma_0 \cdot a(y))(\gamma_0 \cdot x \oplus \epsilon_0)}$.
Third, for the degree-2 $\mathbb{F}_2$-polynomial $q_0(x)$, its polarization $B_0(x, a) := q_0(x \oplus a) \oplus q_0(x) \oplus q_0(a) \oplus q_0(0)$ is $\mathbb{F}_2$-bilinear in $(x, a)$, so
$$q_0(x \oplus a(y)) = q_0(x) \oplus B_0\bigl(x, a(y)\bigr) \oplus q_0\bigl(a(y)\bigr) \oplus q_0(0).$$
Combining all factors gives $|u_y\rangle(x) = 2^{-\dim(A_0)/2} \zeta_y \mathbf{1}_{A_0 + a(y)}(x) i^{\ell_0(x)} (-1)^{q_0(x) \oplus \ell_y(x)}$, where $\zeta_y = i^{c(y) + \gamma_0 \cdot a(y)} (-1)^{q_0(a(y)) \oplus q_0(0) \oplus \epsilon_0(\gamma_0 \cdot a(y))} \in \mu_4$ and
$$\ell_y(x) = b(y) \cdot x \oplus (\gamma_0 \cdot a(y))(\gamma_0 \cdot x) \oplus B_0\bigl(x, a(y)\bigr)$$
is linear in $x$ and depends $\mathbb{F}_2$-linearly on $y \in \mathbb{F}_2^\ell$.

(3) Since $A_0 = x_0 + V_0$, the union $\bigcup_{y \in \mathbb{F}_2^\ell} (A_0 + a(y)) = x_0 + V_0 + W_X = A_{\mathcal{C}}$ is an affine flat with direction subspace $V_0 + W_X$ of dimension $\dim(V_0) + \dim(W_X / (W_X \cap V_0)) = \dim(V_0) + \ell_X$, so $\mathrm{codim}(A_{\mathcal{C}}) = \kappa_0 - \ell_X$. Choose $\ell_X$ independent linear forms $\lambda_1, \dots, \lambda_{\ell_X}$ on $\mathbb{F}_2^n$ that vanish on $A_0$ and form a basis of the annihilator of $V_0$ in $(V_0 + W_X)^*$: then for $x \in A_{\mathcal{C}}$, the tuple $(\lambda_1(x), \dots, \lambda_{\ell_X}(x)) \in \mathbb{F}_2^{\ell_X}$ uniquely determines which coset $A_0 + a(y)$ contains $x$. Moreover, as $y$ varies in the $(\ell - \ell_X)$-dimensional subspace $K_X = \{y \in \mathbb{F}_2^\ell : a(y) \in V_0\}$, the linear forms $\ell_y(x)$ span a subspace of dimension at most $\ell - \ell_X$, so choosing $\ell - \ell_X$ linear forms $\lambda_{\ell_X+1}, \dots, \lambda_\ell$ spanning $\{\ell_y : y \in K_X\}$ ensures that every $\ell_y(x)$ ($y \in \mathbb{F}_2^\ell$) is a linear combination of $\lambda_1(x), \dots, \lambda_\ell(x)$. Thus every $|u_y\rangle(x)$, and hence every $v = \sum_{y \in \mathbb{F}_2^\ell} \beta_y |u_y\rangle \in \mathcal{C}$, has the stated form. $\square$

Now we apply Lemma 2.1 to bound the $\mathbb{F}_2$-polynomial approximate degree of any Boolean function $f : \mathbb{F}_2^n \to \{0,1\}$ decomposed into $C$ code clusters.

**Theorem 2.2 (Code-cluster feature degree bound; card `S2521`).**
*Suppose $f : \mathbb{F}_2^n \to \{0,1\}$ is written as $f = \sum_{j=1}^C v_j$, where each $v_j$ lies in a stabilizer code $\mathcal{C}_j \subseteq (\mathbb{C}^2)^{\otimes n}$ of dimension $d_j = 2^{\ell_j}$ ($1 \le j \le C$, $C \ge 1$). Then for every $\epsilon \in (0, 1)$, there exists a polynomial $p \in \mathbb{F}_2[x_1, \dots, x_n]$ with $\Pr_x[p(x) \ne f(x)] \le \epsilon$ of degree at most*
$$\deg_{\mathbb{F}_2}(p) \le C\bigl(\lceil \log_2(C/\epsilon) \rceil + 3\bigr) + \sum_{j=1}^C \log_2 d_j - 2.$$
*In particular, if $C = 1$ ($f \in \mathcal{C}_1$), then $\deg_\epsilon(f) \le \lceil \log_2(1/\epsilon) \rceil + \log_2 d_1$.*

*Proof.*
For each cluster $j \in \{1, \dots, C\}$, apply Lemma 2.1 to $\mathcal{C}_j$ with a reference stabilizer state $|u^{(j)}_0\rangle \in \mathcal{C}_j$ to write
$$v_j(x) = \mathbf{1}_{A_{\mathcal{C}_j}}(x) \, \tau^{(j)}_0(x) \, \Psi_j\bigl(\lambda_{j,1}(x), \dots, \lambda_{j,\ell_j}(x)\bigr), \qquad \tau^{(j)}_0(x) = i^{\ell^{(j)}_0(x)} (-1)^{q^{(j)}_0(x)}.$$
Note that $\tau^{(1)}_0(x) \in \mu_4 = \{\pm 1, \pm i\}$ is defined on all of $\mathbb{F}_2^n$ and satisfies $|\tau^{(1)}_0(x)| = 1$ everywhere. Since $f(x) \in \{0,1\}$, we have the exact pointwise equivalence:
$$f(x) = 1 \iff f(x) \ne 0 \iff \overline{\tau^{(1)}_0(x)} f(x) \ne 0 \iff \sum_{j=1}^C \overline{\tau^{(1)}_0(x)} v_j(x) \ne 0.$$
For $j = 1$, $\overline{\tau^{(1)}_0(x)} \tau^{(1)}_0(x) = 1$, so $\tilde{v}_1(x) := \overline{\tau^{(1)}_0(x)} v_1(x) = \mathbf{1}_{A_{\mathcal{C}_1}}(x) \Psi_1(\lambda_{1,1}(x), \dots, \lambda_{1,\ell_1}(x))$.
For $j \in \{2, \dots, C\}$, using $i^{-a} i^b = i^{(b-a) \bmod 4} = i^{a \oplus b} (-1)^{a(a \oplus b)}$ for $a, b \in \{0,1\}$, we have
$$\overline{\tau^{(1)}_0(x)} \tau^{(j)}_0(x) = i^{\tilde{\ell}_j(x)} (-1)^{\tilde{q}_j(x)},$$
where $\tilde{\ell}_j(x) := \ell^{(1)}_0(x) \oplus \ell^{(j)}_0(x)$ has $\deg_{\mathbb{F}_2} \tilde{\ell}_j \le 1$, and $\tilde{q}_j(x) := q^{(1)}_0(x) \oplus q^{(j)}_0(x) \oplus \ell^{(1)}_0(x)(\ell^{(1)}_0(x) \oplus \ell^{(j)}_0(x))$ has $\deg_{\mathbb{F}_2} \tilde{q}_j \le 2$.

Thus, for each $j \in \{2, \dots, C\}$, $\tilde{v}_j(x) := \overline{\tau^{(1)}_0(x)} v_j(x)$ is completely determined by the tuple of Boolean features
$$z_j(x) = \bigl(\mathbf{1}_{A_{\mathcal{C}_j}}(x),\, \mathbf{1}_{A_{\mathcal{C}_j}}(x)\tilde{q}_j(x),\, \mathbf{1}_{A_{\mathcal{C}_j}}(x)\tilde{\ell}_j(x),\, \mathbf{1}_{A_{\mathcal{C}_j}}(x)\lambda_{j,1}(x), \dots, \mathbf{1}_{A_{\mathcal{C}_j}}(x)\lambda_{j,\ell_j}(x)\bigr),$$
and for $j = 1$, $\tilde{v}_1(x)$ is determined by $z_1(x) = \bigl(\mathbf{1}_{A_{\mathcal{C}_1}}(x),\, \mathbf{1}_{A_{\mathcal{C}_1}}(x)\lambda_{1,1}(x), \dots, \mathbf{1}_{A_{\mathcal{C}_1}}(x)\lambda_{1,\ell_1}(x)\bigr)$.
Notice that in the multilinear expansion of any Boolean function of the components of $z_j(x)$, because $\mathbf{1}_{A_{\mathcal{C}_j}}(x)^m = \mathbf{1}_{A_{\mathcal{C}_j}}(x)$ for all $m \ge 1$, the factor $\mathbf{1}_{A_{\mathcal{C}_j}}(x)$ appears at most once per cluster $j$, multiplied by a polynomial in $(\lambda_{1,1}, \dots, \lambda_{1,\ell_1})$ of degree at most $\ell_1$ (for $j=1$) or a polynomial in $(\tilde{q}_j, \tilde{\ell}_j, \lambda_{j,1}, \dots, \lambda_{j,\ell_j})$ of degree at most $2 + 1 + \ell_j = \ell_j + 3$ (for $j \ge 2$).

Now set $s = \lceil \log_2(C/\epsilon) \rceil$. For each $j \in \{1, \dots, C\}$:
- If $\mathrm{codim}(A_{\mathcal{C}_j}) \le s$, let $P_j(x) = \mathbf{1}_{A_{\mathcal{C}_j}}(x)$ be the exact flat indicator, which has $\deg_{\mathbb{F}_2}(P_j) = \mathrm{codim}(A_{\mathcal{C}_j}) \le s$ and zero error.
- If $\mathrm{codim}(A_{\mathcal{C}_j}) > s$, we may either take $P_j(x)$ to be Razborov's random product of $s$ independent random affine combinations of the defining equations of $A_{\mathcal{C}_j}$ (which has $\deg_{\mathbb{F}_2}(P_j) \le s$ and $\Pr_x[P_j(x) \ne \mathbf{1}_{A_{\mathcal{C}_j}}(x)] \le 2^{-s} \le \epsilon / C$), or even simpler, take $P_j(x) \equiv 0$ (which has degree $0 \le s$ and disagrees with $\mathbf{1}_{A_{\mathcal{C}_j}}(x)$ only on $A_{\mathcal{C}_j}$, of measure $2^{-\mathrm{codim}(A_{\mathcal{C}_j})} \le 2^{-s-1} < \epsilon / C$).

In either case, by the union bound over $j \in \{1, \dots, C\}$, the resulting polynomial $p(x)$ disagrees with $f(x)$ on at most a fraction $C \cdot (\epsilon / C) = \epsilon$ of $\mathbb{F}_2^n$, and its $\mathbb{F}_2$-degree is at most:
$$\deg_{\mathbb{F}_2}(p) \le (s + \ell_1) + \sum_{j=2}^C (s + \ell_j + 3) = C s + 3(C - 1) + \sum_{j=1}^C \ell_j \le C\bigl(\lceil \log_2(C/\epsilon) \rceil + 3\bigr) + \sum_{j=1}^C \log_2 d_j - 3.$$
This proves the theorem (and for $C = 1$ gives $\deg_{\mathbb{F}_2}(p) \le s + \ell_1 = \lceil \log_2(1/\epsilon) \rceil + \log_2 d_1$). $\square$

---

## 3. Exact Symplectic Index Formula, Phase-Free Code Merging, and Radius-Controlled Tree Clustering

Why does Sinha–Lovitz Lemma 3.2 require $\mathrm{Tr}(P_1 P_2) > 0$, and why does Lemma 3.3 produce code dimensions $D = (2K)^{2(q-1)}$ exponential in the cluster size $q$? We resolve both questions cleanly.

### 3.1 The Symplectic Index Formula and Phase-Free Merging

For a normalized stabilizer state $|s\rangle$ on $n$ qubits with support flat $A_s = x_s + V_s$ ($\dim V_s = d_s = n - \kappa_s$) and $\mathbb{Z}_4$-quadratic phase $p_s(x) = c_s + \sum_j d_j x_j + 2 \sum_{j<j'} (B_s)_{jj'} x_j x_{j'} \pmod 4$, let $\tilde{B}_s : \mathbb{F}_2^n \to (\mathbb{F}_2^n)^*$ be the binary symmetric bilinear form associated to $i^{p_s(x)}$ via
$$p_s(x \oplus a) - p_s(x) - p_s(a) + p_s(0) \equiv 2 \, x^T \tilde{B}_s a \pmod 4 \qquad (\forall x, a \in \mathbb{F}_2^n).$$
(Explicitly, $\tilde{B}_s = B_s \oplus \gamma_s \gamma_s^T$, where $\gamma_s \in \mathbb{F}_2^n$ is the mod-2 reduction of the linear coefficient vector $d$.)

**Proposition 3.1 (Exact symplectic index formula and phase-free code merging; card `S2522`).**
1. *Under the isomorphism $\overline{\mathcal{P}}_n \cong \mathbb{F}_2^n \times \mathbb{F}_2^n$ sending $\overline{X^a Z^b} \mapsto (a, b)$, the phase-free stabilizer group $G_s \le \overline{\mathcal{P}}_n$ of $|s\rangle$ is given by*
   $$G_s = \bigl\{(a, b) \in \mathbb{F}_2^n \times \mathbb{F}_2^n : a \in V_s \text{ and } b \in \tilde{B}_s a + V_s^\perp\bigr\}.$$
2. *For any two stabilizer states $|s_1\rangle, |s_2\rangle \in \mathrm{Stab}_n$, their phase-free stabilizer intersection $G_{s_1} \cap G_{s_2}$ satisfies the exact identity*
   $$\log_2 \frac{2^n}{|G_{s_1} \cap G_{s_2}|} = \dim\bigl(V_1 / (V_1 \cap V_2)\bigr) + \dim\bigl(V_2 / (V_1 \cap V_2)\bigr) + \mathrm{rank}_{\mathbb{F}_2}\bigl((\tilde{B}_1 - \tilde{B}_2)\big|_{V_1 \cap V_2}\bigr),$$
   *where $(\tilde{B}_1 - \tilde{B}_2)|_{V_1 \cap V_2} : V_1 \cap V_2 \to (V_1 \cap V_2)^*$ is the restriction of the difference bilinear form to $V_1 \cap V_2$. Moreover, whenever $\langle s_1 | s_2 \rangle \ne 0$, $|\langle s_1 | s_2 \rangle|^2 = |G_{s_1} \cap G_{s_2}| / 2^n$.*
3. *For any two stabilizer codes $\mathcal{C}_1, \mathcal{C}_2 \subseteq (\mathbb{C}^2)^{\otimes n}$ (even when $P_{\mathcal{C}_1} P_{\mathcal{C}_2} = 0$) with signed stabilizer groups $H_1, H_2$ and phase-free stabilizer groups $G_1, G_2$, the subgroup $H_1 \cap H_2$ has index at most $2$ in $G_1 \cap G_2$ ($[G_1 \cap G_2 : H_1 \cap H_2] \in \{1, 2\}$), so the common $+1$ eigenspace $\mathcal{C}$ of $H_1 \cap H_2$ is a stabilizer code containing $\mathcal{C}_1 \cup \mathcal{C}_2$ of dimension*
   $$\dim \mathcal{C} = \frac{2^n}{|H_1 \cap H_2|} \le \frac{2 \cdot 2^n}{|G_1 \cap G_2|}.$$

*Proof.*
(1) A Pauli operator $i^c X^a Z^b$ stabilizes $|s\rangle$ up to scalar iff: (i) translation by $a$ preserves $A_s = x_s + V_s$, i.e., $a \in V_s$; and (ii) on $A_s$, $(-1)^{b \cdot x} i^{p_s(x \oplus a) - p_s(x)}$ is constant, which by definition of $\tilde{B}_s$ holds iff $b \cdot x \equiv x^T \tilde{B}_s a \pmod 2$ for all $x \in V_s$, i.e., $b - \tilde{B}_s a \in V_s^\perp$.

(2) By (1), $(a, b) \in G_{s_1} \cap G_{s_2}$ iff $a \in V_1 \cap V_2$ and $b \in (\tilde{B}_1 a + V_1^\perp) \cap (\tilde{B}_2 a + V_2^\perp)$. For fixed $a \in V_1 \cap V_2$, the two cosets $\tilde{B}_1 a + V_1^\perp$ and $\tilde{B}_2 a + V_2^\perp$ intersect iff $(\tilde{B}_1 - \tilde{B}_2) a \in V_1^\perp + V_2^\perp = (V_1 \cap V_2)^\perp$, which means $a$ lies in the kernel $K_{12} := \ker\bigl((\tilde{B}_1 - \tilde{B}_2)|_{V_1 \cap V_2}\bigr)$ of the restricted bilinear map $V_1 \cap V_2 \to (V_1 \cap V_2)^*$. For each $a \in K_{12}$, the intersection of cosets is a single coset of $V_1^\perp \cap V_2^\perp = (V_1 + V_2)^\perp$, which has cardinality $2^{n - \dim(V_1 + V_2)}$. Since $\dim K_{12} = \dim(V_1 \cap V_2) - \mathrm{rank}((\tilde{B}_1 - \tilde{B}_2)|_{V_1 \cap V_2})$, we obtain
$$|G_{s_1} \cap G_{s_2}| = 2^{n - \dim(V_1 + V_2) + \dim(V_1 \cap V_2) - \mathrm{rank}((\tilde{B}_1 - \tilde{B}_2)|_{V_1 \cap V_2})}.$$
Using $\dim(V_1 + V_2) - \dim(V_1 \cap V_2) = \dim(V_1 / (V_1 \cap V_2)) + \dim(V_2 / (V_1 \cap V_2))$ gives the exact index formula. When $\langle s_1 | s_2 \rangle \ne 0$, $\mathrm{Tr}(P_{s_1} P_{s_2}) = |\langle s_1 | s_2 \rangle|^2 > 0$, and by Sinha–Lovitz Lemma 3.2 (`S2300`), $\mathrm{Tr}(P_{s_1} P_{s_2}) = |H_{s_1} \cap H_{s_2}| / 2^n = |G_{s_1} \cap G_{s_2}| / 2^n$.

(3) For every phase-free class $\bar{g} \in G_1 \cap G_2$, let $g^{(1)} \in H_1$ and $g^{(2)} \in H_2$ be the unique signed Pauli representatives in $H_1$ and $H_2$ with phase-free class $\bar{g}$. Since both $g^{(1)}$ and $g^{(2)}$ are Hermitian Paulis in the same phase-free class, $g^{(1)} = \sigma(\bar{g}) g^{(2)}$ with $\sigma(\bar{g}) \in \{+1, -1\}$. Because $H_1$ and $H_2$ are abelian groups, for any $\bar{g}, \bar{h} \in G_1 \cap G_2$, $(g^{(1)} h^{(1)}) = \sigma(\bar{g})\sigma(\bar{h}) (g^{(2)} h^{(2)})$ must be the unique representatives of $\bar{g}\bar{h}$ in $H_1$ and $H_2$, so $\sigma(\bar{g}\bar{h}) = \sigma(\bar{g})\sigma(\bar{h})$. Thus $\sigma : G_1 \cap G_2 \to \{+1, -1\}$ is a group homomorphism with kernel $\ker(\sigma) = \{\bar{g} \in G_1 \cap G_2 : g^{(1)} = g^{(2)}\} \cong H_1 \cap H_2$. By the First Isomorphism Theorem, $[G_1 \cap G_2 : H_1 \cap H_2] = |\mathrm{im}(\sigma)| \in \{1, 2\}$. $\square$

### 3.2 Orthonormal Stabilizer Basis Support and Radius-Controlled Tree Clustering

In Sinha–Lovitz Lemma 3.3, merging $q$ stabilizer states into a single stabilizer code $\mathcal{C}$ multiplies the code dimension by up to $(2K)^2$ at **every** merge step, giving $\dim \mathcal{C} \le (2K)^{2(q-1)}$. Why? Because a stabilizer code $\mathcal{C}$ corresponds to an **affine/linear span** in the phase-free stabilizer basis, whereas a sum of $q$ stabilizer states only requires the **union** of their basis supports!

**Theorem 3.2 (Orthonormal basis support bound and radius-controlled tree clustering; card `S2523`).**
*Let $|s_*\rangle \in \mathrm{Stab}_n$ be a normalized stabilizer state with phase-free stabilizer group $G_{s_*}$, and let $\{|u_y\rangle : y \in \mathbb{F}_2^n\}$ be the orthonormal basis of $(\mathbb{C}^2)^{\otimes n}$ consisting of the $2^n$ joint eigenstates of $G_{s_*}$ (with $|u_0\rangle = |s_*\rangle$).*
1. *For every normalized stabilizer state $|s\rangle \in \mathrm{Stab}_n$, its support $S(s) := \{y \in \mathbb{F}_2^n : \langle u_y | s \rangle \ne 0\}$ in the orthonormal basis $\{|u_y\rangle\}$ is an affine flat in $\mathbb{F}_2^n$ of cardinality*
   $$|S(s)| = \frac{2^n}{|G_s \cap G_{s_*}|} = [G_{s_*} : G_s \cap G_{s_*}],$$
   *and for all $y \in S(s)$, $|\langle u_y | s \rangle| = |S(s)|^{-1/2}$. In particular, if $|\langle s_* | s \rangle| = \eta > 0$, then $|S(s)| = \eta^{-2}$.*
2. *Let $\{|s_i\rangle : i \in T\}$ be a finite collection of normalized stabilizer states, and suppose $s_* \in T$ is the root of a spanning tree on $T$ of radius $\Delta := \max_{i \in T} \mathrm{dist}_T(s_*, s_i)$ such that every tree edge $(i, j)$ satisfies $[G_{s_i} : G_{s_i} \cap G_{s_j}] \le M$ (which holds in particular whenever $|\langle s_i | s_j \rangle| \ge M^{-1/2}$). Then for every $i \in T$, $|S(s_i)| \le M^{\mathrm{dist}_T(s_*, s_i)} \le M^\Delta$, and every linear combination $|v_T\rangle = \sum_{i \in T} c_i |s_i\rangle$ is supported on $S_T := \bigcup_{i \in T} S(s_i)$ of cardinality at most $\sum_{i \in T} M^{\mathrm{dist}_T(s_*, s_i)} \le |T| M^\Delta$ in the orthonormal stabilizer basis $\{|u_y\rangle : y \in \mathbb{F}_2^n\}$, so*
   $$\xi(|v_T\rangle) = \Lambda_S(|v_T\rangle)^2 \le \left(\sum_{i \in T} M^{\mathrm{dist}_T(s_*, s_i)}\right) \||v_T\rangle\|_2^2 \le |T| M^\Delta \||v_T\rangle\|_2^2.$$

*Proof.*
(1) By Lemma 2.4 of `literature/2610.06819v1.pdf`, there is a Clifford unitary $F$ such that $F |s_*\rangle = |0^n\rangle$ and $F G_{s_*} F^\dagger = \mathcal{Z}_n$, so $|u_y\rangle = F^\dagger |y\rangle$ for all $y \in \mathbb{F}_2^n$. For any stabilizer state $|s\rangle \in \mathrm{Stab}_n$, $F|s\rangle$ is a normalized stabilizer state whose computational-basis amplitudes are $\langle y | F | s \rangle = \langle u_y | s \rangle$. By Lemma A.1(i) and (iii) of `literature/2610.06819v1.pdf`, the computational support $S(s) = \{y \in \mathbb{F}_2^n : \langle y | F | s \rangle \ne 0\}$ is an affine flat of codimension $t$ where $2^t = |G_{F s} \cap \mathcal{Z}_n| = |F G_s F^\dagger \cap F G_{s_*} F^\dagger| = |G_s \cap G_{s_*}|$, and on $S(s)$ all amplitudes have equal modulus $|S(s)|^{-1/2} = (2^{n-t})^{-1/2}$. Thus $|S(s)| = 2^{n-t} = 2^n / |G_s \cap G_{s_*}|$. If $|\langle s_* | s \rangle| = |\langle u_0 | s \rangle| = \eta > 0$, then $0 \in S(s)$ and $\eta = |S(s)|^{-1/2}$, so $|S(s)| = \eta^{-2}$.

(2) For any three subgroups $G_a, G_b, G_c \le \overline{\mathcal{P}}_n$, we have the submultiplicativity of indices:
$$[G_a : G_a \cap G_c] \le [G_a : G_a \cap G_b \cap G_c] = [G_a : G_a \cap G_b] \cdot [G_a \cap G_b : G_a \cap G_b \cap G_c] \le [G_a : G_a \cap G_b] \cdot [G_b : G_b \cap G_c].$$
By induction along the unique path in the spanning tree $T$ from $s_*$ to $s_i$ of length $d_i = \mathrm{dist}_T(s_*, s_i) \le \Delta$, we obtain $[G_{s_*} : G_{s_*} \cap G_{s_i}] \le M^{d_i} \le M^\Delta$. By (1), each $|s_i\rangle$ is supported on $S(s_i) \subseteq \mathbb{F}_2^n$ with $|S(s_i)| \le M^{d_i}$ in the single orthonormal stabilizer basis $\{|u_y\rangle : y \in \mathbb{F}_2^n\}$. Therefore $|v_T\rangle = \sum_{i \in T} c_i |s_i\rangle = \sum_{y \in S_T} \beta_y |u_y\rangle$ where $S_T = \bigcup_{i \in T} S(s_i)$ satisfies $|S_T| \le \sum_{i \in T} |S(s_i)| \le \sum_{i \in T} M^{d_i} \le |T| M^\Delta$. Since $\{|u_y\rangle : y \in S_T\}$ are orthonormal stabilizer states, $\sum_{y \in S_T} |\beta_y|^2 = \||v_T\rangle\|_2^2$, and Cauchy–Schwarz gives $\Lambda_S(|v_T\rangle)^2 \le \bigl(\sum_{y \in S_T} |\beta_y|\bigr)^2 \le |S_T| \||v_T\rangle\|_2^2$. $\square$

---

## 4. Symplectic-Rank Balls and the Twisted-Parseval Theorem

We now work directly in the computational basis $\{|x\rangle : x \in \mathbb{F}_2^n\}$ and analyze stabilizer decompositions whose quadratic forms $q_i$ lie in a **symplectic-rank ball** around a reference quadratic form $q_*$.

**Theorem 4.1 (Symplectic-rank ball: Lagrangian subflat decomposition and Twisted-Parseval theorem; card `S2524`).**
*Let $f : \mathbb{F}_2^n \to \{0,1\}$ have density $\delta(f) = |f^{-1}(1)| 2^{-n}$ and be written as $f(x) = \sum_{i=1}^r c_i s_i(x)$ with $c_i \in \mathbb{C}$ and unnormalised primitive stabilizer states $s_i(x) = \mathbf{1}_{A_i}(x) i^{\ell_i(x)} (-1)^{q_i(x)}$ ($\mathrm{codim}(A_i) = \kappa_i$, $\deg \ell_i \le 1$, $\deg q_i \le 2$). Let $q_* : \mathbb{F}_2^n \to \{0,1\}$ be any quadratic form, and for each $i \in \{1, \dots, r\}$, let $2d_i = \mathrm{rank}_{\mathbb{F}_2}\bigl((B_i - B_*)|_{V_i}\bigr)$ be the symplectic rank of the difference quadratic form $\tilde{q}_i(x) := q_i(x) \oplus q_*(x)$ restricted to $A_i = x_i + V_i$. Set $\tilde{f}(x) := (-1)^{q_*(x)} f(x) \in \{0, +1, -1\}$. Then:*
1. *(Lagrangian subflat decomposition preserving coefficients and 2-adic depth): For each $i \in \{1, \dots, r\}$, $A_i$ partitions into $2^{d_i}$ disjoint affine subflats $A_{i,u}$ ($u \in \mathbb{F}_2^{d_i}$), each of codimension $\kappa_i + d_i$, on which $\tilde{q}_i|_{A_{i,u}}$ is affine-linear ($\deg \le 1$). Consequently, $\tilde{f}(x) = (-1)^{q_*(x)} f(x)$ decomposes into $\sum_{i=1}^r 2^{d_i}$ quadratic-free (degree-1 phase) stabilizer states with the **exact same unnormalised coefficients $c_i$** (hence preserving the 2-adic depth $D = \max(0, -\min_i v_\pi(c_i))$ when $c_i \in \mathbb{Q}(i)^\times$) and measure-weighted mass at most $\sum_{i=1}^r |c_i| 2^{-(\kappa_i - d_i)/2}$.*
2. *(Full-support Twisted-Parseval extent and approximate degree bound): If every $A_i = \mathbb{F}_2^n$ ($\kappa_i = 0$), then $\tilde{f}(x) = (-1)^{q_*(x)} f(x)$ has Fourier support $S = \{\gamma \in \mathbb{F}_2^n : \hat{\tilde{f}}(\gamma) \ne 0\}$ of cardinality at most $\sigma := |S| \le \sum_{i=1}^r 2^{2d_i + 1}$. Expanding $\tilde{f}(x) = \sum_{\gamma \in S} \hat{\tilde{f}}(\gamma) (-1)^{\gamma \cdot x}$ and multiplying by $(-1)^{q_*(x)}$ yields an **orthonormal** full-support stabilizer decomposition*
   $$f(x) = \sum_{\gamma \in S} \hat{\tilde{f}}(\gamma) (-1)^{q_*(x) \oplus \gamma \cdot x}$$
   *with $\sum_{\gamma \in S} |\hat{\tilde{f}}(\gamma)|^2 = \delta(f)$, stabilizer extent $\xi(\hat{f}) \le \sigma \le \sum_{i=1}^r 2^{2d_i + 1}$, measure-weighted mass $L_\mu(f) \le \sqrt{\sigma \delta(f)}$, and for every $\epsilon \in (0, 1/2)$,*
   $$\deg_\epsilon(f) \le 3\bigl(48\sqrt{\sigma \delta(f)}/\epsilon + 2\bigr).$$

*Proof.*
(1) Since $\tilde{q}_i = q_i \oplus q_*$ restricted to $A_i$ has symplectic rank $2d_i$, by Dickson's normal form for quadratic forms over $\mathbb{F}_2$ there exist $2d_i$ independent affine-linear forms $y_{i,1}, \dots, y_{i,2d_i}$ on $A_i$ and an affine-linear form $\beta_i$ on $A_i$ such that for all $x \in A_i$,
$$\tilde{q}_i(x) = \sum_{m=1}^{d_i} y_{i,2m-1}(x) y_{i,2m}(x) \oplus \beta_i(x).$$
For each $u = (u_1, \dots, u_{d_i}) \in \mathbb{F}_2^{d_i}$, define the affine subflat
$$A_{i,u} := \{x \in A_i : y_{i,2m-1}(x) = u_m \text{ for all } 1 \le m \le d_i\}.$$
Since $y_{i,1}, y_{i,3}, \dots, y_{i,2d_i-1}$ are linearly independent on $A_i$, the $2^{d_i}$ subflats $\{A_{i,u} : u \in \mathbb{F}_2^{d_i}\}$ partition $A_i$, and each $A_{i,u}$ has codimension $\kappa_i + d_i$ in $\mathbb{F}_2^n$. On $A_{i,u}$, $y_{i,2m-1}(x) = u_m$ is constant, so $\tilde{q}_i(x)$ equals the affine-linear form $\tilde{\ell}_{i,u}(x) := \sum_{m=1}^{d_i} u_m y_{i,2m}(x) \oplus \beta_i(x)$. Thus
$$(-1)^{q_*(x)} s_i(x) = \mathbf{1}_{A_i}(x) i^{\ell_i(x)} (-1)^{\tilde{q}_i(x)} = \sum_{u \in \mathbb{F}_2^{d_i}} \mathbf{1}_{A_{i,u}}(x) i^{\ell_i(x)} (-1)^{\tilde{\ell}_{i,u}(x)},$$
and summing $\sum_{i=1}^r c_i (-1)^{q_*(x)} s_i(x)$ gives the claimed decomposition of $\tilde{f}(x)$ with unchanged coefficients $c_i$ and measure-weighted mass $\sum_{i=1}^r \sum_{u \in \mathbb{F}_2^{d_i}} |c_i| 2^{-(\kappa_i + d_i)/2} = \sum_{i=1}^r |c_i| 2^{-(\kappa_i - d_i)/2}$.

(2) When $A_i = \mathbb{F}_2^n$, $\tilde{q}_i(x) = \sum_{m=1}^{d_i} y_{i,2m-1}(x) y_{i,2m}(x) \oplus \beta_i(x)$ depends only on the $(2d_i + 1)$ linear forms $y_{i,1}, \dots, y_{i,2d_i}, \beta_i$, and $(-1)^{y_{i,2m-1} y_{i,2m}} = \frac{1}{2}\sum_{a,b \in \{0,1\}} (-1)^{ab} (-1)^{a y_{i,2m-1} \oplus b y_{i,2m}}$ is a linear combination of $4$ parity characters, so $(-1)^{\tilde{q}_i(x)}$ is a linear combination of $4^{d_i} = 2^{2d_i}$ parity characters $(-1)^{\gamma \cdot x}$. Since $i^{\ell_i(x)} = \frac{1+i}{2} + \frac{1-i}{2}(-1)^{\ell_i(x)}$ is a linear combination of at most $2$ parity characters, each twisted state $\tilde{s}_i(x) = i^{\ell_i(x)} (-1)^{\tilde{q}_i(x)}$ has Fourier support $S_i \subseteq \mathbb{F}_2^n$ of size $|S_i| \le 2^{2d_i + 1}$. Therefore $\tilde{f}(x) = \sum_{i=1}^r c_i \tilde{s}_i(x)$ has Fourier support $S \subseteq \bigcup_{i=1}^r S_i$ of size $\sigma = |S| \le \sum_{i=1}^r 2^{2d_i + 1}$.
By Parseval's identity on $\mathbb{F}_2^n$, the Fourier coefficients $\hat{\tilde{f}}(\gamma) = 2^{-n}\sum_x \tilde{f}(x) (-1)^{\gamma \cdot x}$ satisfy
$$\sum_{\gamma \in S} |\hat{\tilde{f}}(\gamma)|^2 = 2^{-n} \sum_{x \in \mathbb{F}_2^n} |\tilde{f}(x)|^2 = 2^{-n} \sum_{x \in \mathbb{F}_2^n} |f(x)|^2 = \delta(f).$$
Multiplying $\tilde{f}(x) = \sum_{\gamma \in S} \hat{\tilde{f}}(\gamma) (-1)^{\gamma \cdot x}$ by $(-1)^{q_*(x)}$ gives $f(x) = \sum_{\gamma \in S} \hat{\tilde{f}}(\gamma) \phi_\gamma(x)$, where the full-support stabilizer states $\phi_\gamma(x) = (-1)^{q_*(x) \oplus \gamma \cdot x}$ ($\gamma \in S$) are mutually orthogonal ($2^{-n}\langle \phi_\gamma, \phi_{\gamma'} \rangle = \delta_{\gamma, \gamma'}$). By Cauchy–Schwarz,
$$L_\mu(f) \le L(\text{this decomposition}) = \sum_{\gamma \in S} |\hat{\tilde{f}}(\gamma)| \le \sqrt{|S| \sum_{\gamma \in S} |\hat{\tilde{f}}(\gamma)|^2} = \sqrt{\sigma \delta(f)}.$$
Finally, since every $\phi_\gamma$ has full support, applying the full-support clause of `S1483` ($\deg_\epsilon(f) \le 3(48L/\epsilon + 2)$) to this decomposition with $L \le \sqrt{\sigma \delta(f)}$ yields $\deg_\epsilon(f) \le 3(48\sqrt{\sigma \delta(f)}/\epsilon + 2)$. $\square$

---

## 5. Parity Decision Trees, Telescoping Block Elimination, and the Hybrid Clustering–Sampling Law

Finally, we analyze how pure-$Z$ and pure-$X$ Pauli block elimination (`S2301`, Lemma 3.4 of Sinha–Lovitz) act directly on $\mathbb{F}_2$-polynomial approximate degree, and combine `S2521` with `S1700`.

**Proposition 5.1 (Parity decision tree subadditivity and telescoping pure-$Z$ / pure-$X$ block elimination; card `S2525`).**
1. *(Parity decision tree subadditivity): Let $T$ be a parity decision tree of depth $d$ on $\mathbb{F}_2^n$ (at each internal node branching on an affine hyperplane $b \cdot x = 0$ vs $b \cdot x = 1$), partitioning $\mathbb{F}_2^n$ into leaf affine flats $L \in \mathrm{Leaves}(T)$ of codimension $d_L \le d$. Then for every $f : \mathbb{F}_2^n \to \{0,1\}$ and every $\epsilon \in (0, 1)$,*
   $$\deg_\epsilon(f) \le \max_{L \in \mathrm{Leaves}(T)} \bigl(d_L + \deg_\epsilon(f|_L)\bigr) \le d + \max_{L \in \mathrm{Leaves}(T)} \deg_\epsilon(f|_L),$$
   *where $\deg_\epsilon(f|_L)$ is the uniform-measure $\mathbb{F}_2$-approximate degree of the restriction $f|_L : L \cong \mathbb{F}_2^{n - d_L} \to \{0,1\}$.*
2. *(Telescoping pure-$Z$ flat block elimination): Suppose $f : \mathbb{F}_2^n \to \{0,1\}$ has a $k$-term stabilizer decomposition $f = \sum_{i=1}^k c_i s_i$ in which $r$ of the terms ($1 \le r \le k$) have supports $A_1, \dots, A_r$ contained in a common affine flat $A_{\mathcal{C}}$ of codimension $\ell_Z = \mathrm{codim}(A_{\mathcal{C}}) \ge 1$.*
   - *If $\ell_Z \ge s := \lceil \log_2(1/\delta) \rceil$ for some $\delta \in (0, \epsilon)$, then there exist $s$ disjoint affine flats $B_1, \dots, B_s \subseteq \mathbb{F}_2^n \setminus A_{\mathcal{C}}$ with $\mathrm{codim}(B_j) = j$ such that $\chi(f|_{B_j}) \le k - r$ for all $1 \le j \le s$, and*
     $$\deg_\epsilon(f) \le \lceil \log_2(1/\delta) \rceil + \max_{1 \le j \le s} \deg_{\frac{\epsilon - \delta}{1 - 2^{-s}}}\bigl(f|_{B_j}\bigr) \le \lceil \log_2(1/\delta) \rceil + \max_{1 \le j \le s} \deg_{\epsilon - \delta}\bigl(f|_{B_j}\bigr).$$
   - *If $1 \le \ell_Z < s$, then $\mathbb{F}_2^n = A_{\mathcal{C}} \sqcup \bigsqcup_{j=1}^{\ell_Z} B_j$ with $\mathrm{codim}(B_j) = j$ and $\chi(f|_{B_j}) \le k - r$, and*
     $$\deg_\epsilon(f) \le \ell_Z + \max\Bigl(\deg_\epsilon\bigl(f|_{A_{\mathcal{C}}}\bigr),\, \max_{1 \le j \le \ell_Z} \deg_\epsilon\bigl(f|_{B_j}\bigr)\Bigr).$$
3. *(Pure-$X$ translation block elimination): Suppose $r$ terms in a $k$-term stabilizer decomposition of $f : \mathbb{F}_2^n \to \{0,1\}$ share a common pure-$X$ signed Pauli stabilizer $g = (-1)^c X^a$ ($a \in \mathbb{F}_2^n \setminus \{0\}$, $c \in \{0,1\}$). Then $2 Q_g f(x) = f(x) - (-1)^c f(x \oplus a)$ takes values in $\{-1, 0, +1\}$ (for $c=0$) or $\{0, 1, 2\}$ (for $c=1$), satisfies $\chi(Q_g f) \le k - r$, and its mod-2 reduction is the directional derivative $(\Delta_a f)(x) = f(x) \oplus f(x \oplus a) \in \{0,1\}$, which satisfies $\deg_{\mathbb{F}_2}(\Delta_a f) \le \max(0, \deg_{\mathbb{F}_2}(f) - 1)$ and $\deg_{2\epsilon}(\Delta_a f) \le \max(0, \deg_\epsilon(f) - 1)$.*

*Proof.*
(1) Each leaf $L \in \mathrm{Leaves}(T)$ is an affine flat of codimension $d_L \le d$ defined by $d_L$ affine-linear equations along the root-to-leaf path, so its indicator $\mathbf{1}_L(x)$ has $\deg_{\mathbb{F}_2}(\mathbf{1}_L) = d_L$ and uniform measure $\Pr_x[x \in L] = 2^{-d_L}$. For each leaf $L$, choose $p_L \in \mathbb{F}_2[x_1, \dots, x_n]$ (depending only on the $n - d_L$ free coordinates of $L$) of degree $\deg_{\mathbb{F}_2}(p_L) = \deg_\epsilon(f|_L)$ such that $\Pr_{x \in L}[p_L(x) \ne f(x)] \le \epsilon$. Set
$$p(x) := \sum_{L \in \mathrm{Leaves}(T)} \mathbf{1}_L(x) p_L(x) \pmod 2.$$
Then $\deg_{\mathbb{F}_2}(p) \le \max_L (d_L + \deg_{\mathbb{F}_2}(p_L)) = \max_L (d_L + \deg_\epsilon(f|_L))$. Since the leaves $L$ partition $\mathbb{F}_2^n$, for every $x \in L$ we have $p(x) = p_L(x)$, so
$$\Pr_{x \in \mathbb{F}_2^n}[p(x) \ne f(x)] = \sum_{L \in \mathrm{Leaves}(T)} 2^{-d_L} \Pr_{x \in L}[p_L(x) \ne f(x)] \le \sum_{L \in \mathrm{Leaves}(T)} 2^{-d_L} \epsilon = \epsilon.$$

(2) Let $b_1 \cdot x = c_1, \dots, b_{\ell_Z} \cdot x = c_{\ell_Z}$ be independent defining equations of $A_{\mathcal{C}}$. For any $m \le \ell_Z$, let $A'_m = \{x : b_1 \cdot x = c_1, \dots, b_m \cdot x = c_m\} \supseteq A_{\mathcal{C}}$, and define the telescoping flats
$$B_j := \{x \in \mathbb{F}_2^n : b_1 \cdot x = c_1, \dots, b_{j-1} \cdot x = c_{j-1},\, b_j \cdot x = c_j \oplus 1\} \qquad (1 \le j \le m).$$
Then $\mathbb{F}_2^n = A'_m \sqcup \bigsqcup_{j=1}^m B_j$ is a parity decision tree partition with $\mathrm{codim}(B_j) = j$ and $\mathrm{codim}(A'_m) = m$. Since $A_1, \dots, A_r \subseteq A_{\mathcal{C}} \subseteq A'_m$ and $B_j \cap A'_m = \emptyset$, the $r$ terms $s_1, \dots, s_r$ vanish identically on every $B_j$, while each remaining stabilizer term $s_i|_{B_j}$ ($i > r$) is either $0$ or a single stabilizer state on $B_j$, so $\chi(f|_{B_j}) \le k - r$.
If $\ell_Z < s$, taking $m = \ell_Z$ ($A'_m = A_{\mathcal{C}}$) and applying (1) gives the second inequality.
If $\ell_Z \ge s = \lceil \log_2(1/\delta) \rceil$, take $m = s$, set $p_{A'_s}(x) \equiv 0$, and for each $1 \le j \le s$ choose $p_j$ on $B_j$ of degree $\deg_{\epsilon'}(f|_{B_j})$ with $\Pr_{x \in B_j}[p_j(x) \ne f(x)] \le \epsilon'$, where $\epsilon' = \frac{\epsilon - \delta}{1 - 2^{-s}} \ge \epsilon - \delta$. Then $p(x) := \sum_{j=1}^s \mathbf{1}_{B_j}(x) p_j(x) \pmod 2$ has degree at most $s + \max_{1 \le j \le s} \deg_{\epsilon'}(f|_{B_j})$ and error probability
$$\Pr_{x \in \mathbb{F}_2^n}[p(x) \ne f(x)] \le \Pr_x[x \in A'_s] + \sum_{j=1}^s 2^{-j} \Pr_{x \in B_j}[p_j(x) \ne f(x)] \le 2^{-s} + (1 - 2^{-s}) \epsilon' \le \delta + (\epsilon - \delta) = \epsilon.$$

(3) Since $g = (-1)^c X^a$ fixes the $r$ terms, $Q_g = (I - g)/2$ annihilates them and maps each of the remaining $k - r$ terms to a single stabilizer state (or $0$) by Lemma 2.9 of `literature/2610.06819v1.pdf`, so $\chi(Q_g f) \le k - r$. Pointwise, $2(Q_g f)(x) = f(x) - (-1)^c f(x \oplus a) \equiv f(x) \oplus f(x \oplus a) = (\Delta_a f)(x) \pmod 2$. For any $p \in \mathbb{F}_2[x_1, \dots, x_n]$ of degree $d = \deg_\epsilon(f)$ with $\Pr_x[p(x) \ne f(x)] \le \epsilon$, the directional derivative $(\Delta_a p)(x) = p(x) \oplus p(x \oplus a)$ has $\mathbb{F}_2$-degree at most $\max(0, d - 1)$, and since $x \oplus a$ is uniformly distributed when $x$ is uniform, the union bound gives $\Pr_x[(\Delta_a p)(x) \ne (\Delta_a f)(x)] \le \Pr_x[p(x) \ne f(x)] + \Pr_x[p(x \oplus a) \ne f(x \oplus a)] \le 2\epsilon$. $\square$

### 5.2 The Hybrid Clustering–Sampling Approximate Degree Law

Combining our Code-Cluster Feature Degree Bound (`S2521`) with Sinha–Lovitz's near-orthogonal cluster norm bound (Lemma 3.3 of `literature/2610.06819v1.pdf`, `S2300`) and the measure-weighted mass law (`S1700`) yields a unified two-regime bound:

**Proposition 5.2 (Hybrid clustering–sampling approximate degree law; card `S2526`).**
*Let $f : \mathbb{F}_2^n \to \{0,1\}$ have density $\delta(f) = |f^{-1}(1)| 2^{-n}$ and a decomposition $f = \sum_{i=1}^k c_i |s_i\rangle$ into $k \ge 1$ normalized stabilizer states that is partitioned into $C$ clusters $I_1, \dots, I_C$ ($1 \le C \le k$) contained in stabilizer codes $\mathcal{C}_1, \dots, \mathcal{C}_C$ of dimensions $d_1, \dots, d_C$. Suppose the codes are pairwise $(2k)^{-1}$-nearly-orthogonal: $\|P_{\mathcal{C}_j} P_{\mathcal{C}_{j'}}\|_{\mathrm{op}} \le (2k)^{-1}$ for all $1 \le j \ne j' \le C$. Then for every $\epsilon \in (0, 1/2)$,*
$$\deg_\epsilon(f) \le \min\Biggl\{\, C\bigl(\lceil \log_2(C/\epsilon) \rceil + 3\bigr) + \sum_{j=1}^C \log_2 d_j - 2,\;\; \frac{404 \sqrt{2\delta(f)\sum_{j=1}^C d_j}}{\epsilon}\left(2\log_2 \frac{101\sqrt{2\delta(f)\sum_{j=1}^C d_j}}{\epsilon} + 1\right) \,\Biggr\}.$$
*In particular, if a $k$-term decomposition has $|\langle s_i | s_{i'} \rangle| \le (2k)^{-1}$ for all $i \ne i'$ (the $r=2$ terminal clustering case of Sinha–Lovitz Lemma 3.3, where $C = k$ and $d_j = 1$), then $L_\mu(f) \le \sqrt{2 k \delta(f)}$ and*
$$\deg_\epsilon(f) \le \frac{404\sqrt{2 k \delta(f)}}{\epsilon}\left(2\log_2 \frac{101\sqrt{2 k \delta(f)}}{\epsilon} + 1\right) = O\left(\frac{\sqrt{k\,\delta(f)}}{\epsilon} \log \frac{k}{\epsilon}\right).$$

*Proof.*
Writing $v_j = \sum_{i \in I_j} c_i |s_i\rangle \in \mathcal{C}_j$, we have $f = \sum_{j=1}^C v_j$, so Theorem 2.2 (`S2521`) immediately gives the first bound $\deg_\epsilon(f) \le C(\lceil \log_2(C/\epsilon) \rceil + 3) + \sum_{j=1}^C \log_2 d_j - 2$.
For the second bound, since $\|P_{\mathcal{C}_j} P_{\mathcal{C}_{j'}}\|_{\mathrm{op}} \le (2k)^{-1}$ for $j \ne j'$ and $C \le k$, the calculation of Sinha–Lovitz Lemma 3.3 (`S2300`) gives
$$\|f\|_2^2 \ge \sum_{j=1}^C \|v_j\|_2^2 - \frac{1}{k}\sum_{j < j'} \|v_j\|_2 \|v_{j'}\|_2 \ge \left(1 - \frac{C - 1}{2k}\right)\sum_{j=1}^C \|v_j\|_2^2 \ge \frac{1}{2}\sum_{j=1}^C \|v_j\|_2^2,$$
and expanding each $v_j \in \mathcal{C}_j$ in an orthonormal stabilizer basis of $\mathcal{C}_j$ (Lemma 3.1 of `literature/2610.06819v1.pdf`) gives
$$\Lambda_S(|f\rangle)^2 \le \left(\sum_{j=1}^C \sqrt{d_j}\,\|v_j\|_2\right)^2 \le \left(\sum_{j=1}^C d_j\right)\left(\sum_{j=1}^C \|v_j\|_2^2\right) \le 2\left(\sum_{j=1}^C d_j\right) \|f\|_2^2.$$
Dividing by $2^n$ yields $L_\mu(f) = 2^{-n/2}\Lambda_S(|f\rangle) \le \sqrt{2\delta(f)\sum_{j=1}^C d_j}$. Substituting this into `S1700` gives the second bound. Taking $C = k$ and $d_j = 1$ gives the $r=2$ corollary. $\square$

---

## 6. Synthesis: What Remains for `S1425` ($\beta < 1/4$)

Our results isolate the exact structural bottleneck of `S1425` after integrating Sinha–Lovitz's code clustering and block elimination:
1. **Small number of code clusters ($C \ll k$)**: By `S2521` (Theorem 2.2), if a rank-$k$ decomposition merges into $C$ stabilizer codes $\mathcal{C}_1, \dots, \mathcal{C}_C$ with $C + \sum_{j=1}^C \log_2 d_j \le k^\beta$, then $\deg_\epsilon(f) = \tilde{O}(k^\beta)$ holds **regardless of cancellation between the clusters**.
2. **Bounded-radius symplectic/phase-free clusters**: By `S2523` (Theorem 3.2) and `S2524` (Theorem 4.1), if clusters have bounded radius $\Delta$ in the overlap graph (or bounded symplectic-rank radius $2d$ around reference quadratic forms), their stabilizer extent is $\le |T| M^\Delta$ (or $\le 2|T| 2^{2d}$) rather than $M^{|T|-1}$, so near-orthogonal clusters of bounded radius give $L_\mu(f) \le \sqrt{2k \delta(f)} M^{\Delta/2}$ and $\deg_\epsilon(f) = \tilde{O}(\sqrt{k} M^{\Delta/2})$ by `S2526`.
3. **Pure-$Z$ / Pure-$X$ block elimination**: By `S2525` (Proposition 5.1), any block of $r$ states sharing a common flat $A_{\mathcal{C}}$ of codimension $\ge \log_2(1/\delta)$ can be eliminated simultaneously across all branches at an **additive** degree cost of only $+\lceil \log_2(1/\delta) \rceil$, and any block of $r$ states sharing a pure-$X$ translation symmetry $g = \pm X^a$ is eliminated by $\Delta_a$.
4. **The remaining barrier to $\beta < 1/2$ (and $\beta < 1/4$)**: Even when $C = k$ and $d_j = 1$ (strictly orthogonal full-support quadratic phases $(-1)^{q_i(x)}$ whose pairwise symplectic differences $B_i - B_j$ all have rank $\ge 2\log_2(2k)$), `S2526` / `S1700` gives $\deg_\epsilon(f) = \tilde{O}(\sqrt{k})$ ($\beta = 1/2$, matching `S1710` at $\lambda_{\min} = 1$), whereas `S2521` gives $\tilde{O}(k)$ ($\beta = 1$). Reaching $\beta < 1/2$ (for super-linear Dicke lower bounds) or $\beta < 1/4$ (for `S1425` $\implies$ `S0023`) for sums of $\ge k$ nearly-orthogonal full-support quadratic phases with $\sum |c_i| \approx \sqrt{k}$ requires improving the sampling degree law `S1483`/`S1700` from $\tilde{O}(L_\mu)$ to $O(L_\mu^\alpha)$ with $\alpha < 1$ (which by `S1480`'s random-point-sum example is impossible for general high-codimension states, as $\deg_\epsilon$ can be $\Theta(\log L_\mu)$, though open for $L_\mu \le \sqrt{k}$) or exploiting the $0/1$-valued constraint $f^2 = f$ across distinct quadratic phases $q_i \ne q_j$.

---

## 7. Summary of Proposed Cards (`cards-12/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2520` | `lemma` | `proved` | `high` | Canonical feature structure of a stabilizer code - shared quadratic form and master flat |
| `S2521` | `theorem` | `proved` | `high` | Code-cluster feature degree bound - deg_eps(f) <= C(ceil(log2(C/eps))+3) + sum log2(d_j) - 2 |
| `S2522` | `proposition` | `proved` | `normal` | Exact symplectic index formula for phase-free stabilizer intersection and orthogonal code merging |
| `S2523` | `theorem` | `proved` | `high` | Orthonormal stabilizer basis support bound and radius-controlled tree clustering |
| `S2524` | `theorem` | `proved` | `high` | Symplectic-rank ball theorem - Lagrangian subflat splitting and twisted-Parseval extent and degree bounds |
| `S2525` | `proposition` | `proved` | `normal` | Parity decision tree subadditivity and telescoping pure-Z and pure-X block elimination for approximate degree |
| `S2526` | `proposition` | `proved` | `high` | Hybrid clustering-sampling approximate degree law for nearly-orthogonal code decompositions |
| `S2527` | `proposition` | `proved` | `normal` | Unconditional density-extent approximate degree bound via Sinha-Lovitz rank-extent inequality |
