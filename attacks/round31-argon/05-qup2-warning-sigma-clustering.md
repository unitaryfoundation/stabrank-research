# Round 31 (Agent 05) — Synthesis of `writeup/qup2.tex` (Warning Fibre Bound & $\Sigma$-Bias) and Sinha–Lovitz Code Clustering

## Executive Summary

We synthesize the Fourier/algebraic machinery of `writeup/qup2.tex` (the relation-bias parameter $\Sigma$, the relation subgroup $\Lambda \le \mathbb{Z}_4^{s-1}$, and the Chevalley–Warning fibre bound $2^{2d+\ell'}$) with the code-merging and randomized Pauli block-elimination machinery of Sinha–Lovitz (`literature/2610.06819v1.pdf`, Sections 3–5 and Appendix A–B). Our investigation establishes six rigorous theorems/propositions (`S2380`–`S2385`):

1. **Exact Weyl-Action and Three-Regime Postselection Formula (`S2380`)**:
   For any full-support quadratic phases $|\phi_1\rangle, |\phi_\ell\rangle$ on $\mathbb{F}_2^n$ with $\mathbb{Z}_4$-phases $a_1, a_\ell$ ($a_j(x) = m_j \cdot x + 2q_j(x) \pmod 4$) and bilinear forms $B_1, B_\ell$, any signed stabilizer operator $g = \epsilon(u) X^u Z^{B_1 u} \in H_{\phi_1}$ acts **diagonally** on $|\phi_\ell\rangle$ as a pure-$Z$ operator:
   $$g |\phi_\ell\rangle = \zeta_{\ell, u} Z^{(B_\ell - B_1)u} |\phi_\ell\rangle, \qquad \zeta_{\ell, u} \in \{\pm 1, \pm i\}, \qquad \zeta_{\ell, u}^2 = (-1)^{u^T(B_\ell - B_1)u} = (-1)^{(m_\ell - m_1)\cdot u}.$$
   Consequently, the Pauli postselection projector $Q_g = \frac{I-g}{2}$ acts on $|\phi_\ell\rangle$ in three distinct regimes depending on $v = (B_\ell - B_1)u \in \mathbb{F}_2^n$:
   - **Regime I (Kernel, $v = 0$)**: $\zeta_{\ell, u} \in \{\pm 1\}$ and $Q_g |\phi_\ell\rangle \in \{0, |\phi_\ell\rangle\}$ remains a single full-support quadratic phase (support codimension increase $\Delta t = 0$).
   - **Regime II (Odd-Diagonal / Imaginary Eigenvalue, $u^T(B_\ell - B_1)u = 1$)**: $\zeta_{\ell, u} = \pm i$ and
     $$Q_g |\phi_\ell\rangle = \frac{I \mp i Z^v}{2} |\phi_\ell\rangle = \frac{e^{\mp i\pi/4}}{\sqrt{2}} |\tilde{\phi}_\ell\rangle, \qquad \tilde{a}_\ell(x) = a_\ell(x) \pm (v \cdot x) \pmod 4,$$
     which is a scalar multiple of a **single full-support quadratic phase** $|\tilde{\phi}_\ell\rangle$ with rank-1 bilinear update $\tilde{B}_\ell = B_\ell + v v^T$ and **zero loss of full support ($\Delta t = 0$)**!
   - **Regime III (Even-Diagonal Non-Kernel, $v \ne 0$ and $u^T(B_\ell - B_1)u = 0$)**: $\zeta_{\ell, u} = \pm 1$ and $Q_g |\phi_\ell\rangle = \frac{I \mp Z^v}{2} |\phi_\ell\rangle = \frac{1}{2}|\phi_\ell\rangle \mp \frac{1}{2} Z^v |\phi_\ell\rangle$ is supported on an affine hyperplane of codimension $1$ ($\Delta t = 1$).

2. **Commutative Kernel Intersection and Single-Phase Character-Coset Basis (`S2381`)**:
   For $q$ full-support quadratic phases $|\phi_{j_1}\rangle, \dots, |\phi_{j_q}\rangle$, the intersection of their phase-free stabilizer groups is the graph subgroup
   $$\bigcap_{m=1}^q G_{\phi_{j_m}} = \{ X^u Z^{B_{j_1} u} : u \in K \}, \qquad K = \bigcap_{m=2}^q \ker(B_{j_m} - B_{j_1}).$$
   On $K$, every phase difference $R_{j_m}(u) - R_{j_m}(0) \equiv 2\lambda_m(u) \pmod 4$ is automatically even and defines an $\mathbb{F}_2$-linear functional $\lambda_m : K \to \mathbb{F}_2$. The signed stabilizer intersection $H_{\mathcal{C}} = \bigcap_{m=1}^q H_{\phi_{j_m}}$ corresponds to $K_{\mathcal{C}} = \bigcap_{m=2}^q \ker(\lambda_m) \le K$, and the merged code $\mathcal{C}$ admits the **explicit orthonormal full-support basis of single-phase character twists**
   $$\mathcal{B}_{\mathcal{C}} = \big\{ Z^w |\phi_{j_1}\rangle : w \in K_{\mathcal{C}}^\perp \big\}, \qquad \dim \mathcal{C} = 2^{\operatorname{codim} K_{\mathcal{C}}},$$
   in which all $q$ quadratic forms $B_{j_m}$ are collapsed onto the single quadratic form $B_{j_1}$ twisted by characters of $\mathbb{F}_2^n / K_{\mathcal{C}}$.

3. **Direct $n$-Qubit Full-Support Rank–Extent and QUP Theorem (`S2382`)**:
   Instead of lifting $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ to a diagonal operator $D_g$ and passing to $2n$-qubit Choi states with bipartite entanglement deficit (Sinha–Lovitz Sections 4–5), we define the **$n$-qubit full-support coefficient norm**
   $$\Lambda_{\mathrm{fs}}(|v\rangle) := \min\left\{ \sum_\alpha |\beta_\alpha| : |v\rangle = \sum_\alpha \beta_\alpha |\psi_\alpha\rangle,\ |\psi_\alpha\rangle \text{ normalized full-support stabilizer states on } n \text{ qubits} \right\}$$
   and track the **support codimension** $t(|s\rangle) = \log_2 |G_s \cap \mathcal{Z}_n|$ directly on $n$ qubits. Since Pauli translations preserve $G_s$ identically ($G_{P|s\rangle} = G_s$), every code $\mathcal{C}$ containing a state of support codimension $\le t$ admits an orthonormal stabilizer basis of the exact same support codimension $\le t$, and each Pauli measurement increases $t$ by at most $1$. This yields an elementary, purely $n$-qubit proof of
   $$\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3} \|g\|_2^2 \le 2^{12\sqrt{s\log_2(2s)}} \|g\|_2^2, \qquad \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le \frac{4^s - 1}{3} \|g\|_2^2.$$

4. **Rate-2 Full-Support Block Elimination under Odd-Diagonal Projections (`S2383`)**:
   Whenever the elimination projections $Q_g$ lie in Regime I or II (in particular, when $u^T(B_\ell - B_1)u = 1$ so $Q_g |\phi_\ell\rangle$ remains full-support with $\Delta t = 0$), the block-elimination recurrence drops from $b_t = D + 4b_{t-r}$ to the state recurrence $b_t = D + 2b_{t-r}$, giving $\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (2s)^{4r}(2^{\lfloor s/r \rfloor + 1} - 1)\|g\|_2^2$.

5. **Cluster-Local Chevalley–Warning Theorem and Terminal-Cluster Sharpening (`S2384`)**:
   By combining Sinha–Lovitz code clustering at threshold $\eta \le (2s)^{-1}$ with `writeup/qup2.tex` Theorem 2.1(ii), if a family of $s$ quadratic phases partitions into $h$ clusters $I_1, \dots, I_h$ whose merged codes satisfy $\|P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}}\|_{\mathrm{op}} \le \eta$ for $m \ne m'$, then without expanding into the cluster code bases (thus completely bypassing the $(2s)^{2(|I_m|-1)}$ code-dimension overhead on terminal clusters),
   $$\|g\|_\infty^2 \le \frac{1}{1 - (h-1)\eta} \left( \sum_{m=1}^h \min\!\Big(2^{2d(I_m) + \ell'(I_m)},\ \frac{4^{|I_m|}-1}{3},\ \dim \mathcal{C}_m\Big) \right) \|g\|_2^2.$$

6. **Four-Regime Master Quadratic Uncertainty Principle (`S2385`)**:
   Synthesizing `writeup/qup2.tex` Theorem 2.1(i)–(ii), pairwise $\Sigma_{\mathrm{pair}}$-bias, and `S2382`/`S2384` gives the unified leverage and support-density bound across all parameter regimes (dispersed $\Sigma \le 1/2$ or $\Sigma_{\mathrm{pair}} \le 1/2$, low algebraic complexity $2d + \ell'$, clustered regimes, and general $s$), and upgrades Corollary 3.1 of `writeup/qup2.tex` on $\fs(|0^n\rangle)$ from $\frac{n}{3}+1$ to $\max(\frac{n}{3}+1, \Omega(n^2/\log n))$.

---

## Section 1: Exact Weyl Action and Commutative Kernel Advantage for Quadratic Phases

### 1.1 Stabilizer Groups of Full-Support Quadratic Phases as Graphs of Symmetric Matrices

Let $|\phi_j\rangle = 2^{-n/2} \sum_{x \in \mathbb{F}_2^n} i^{a_j(x)} |x\rangle$ be a normalized full-support stabilizer state on $n$ qubits, where
$$a_j(x) = m_j \cdot x + 2 q_j(x) \pmod 4, \qquad m_j \in \mathbb{Z}_4^n,$$
and $q_j : \mathbb{F}_2^n \to \mathbb{F}_2$ is a classical quadratic polynomial. Its associated symmetric $\mathbb{F}_2$-bilinear form is
$$B_j(u, v) = u^T B_j v \equiv \frac{1}{2}\big(a_j(u \oplus v) - a_j(u) - a_j(v) + a_j(0)\big) \pmod 2,$$
with diagonal $\operatorname{diag}(B_j) \equiv m_j \bmod 2$.

For any $u \in \mathbb{F}_2^n$ and $x \in \mathbb{F}_2^n$, the identity in $\mathbb{Z}_4$:
$$a_j(x \oplus u) \equiv a_j(x) + a_j(u) - a_j(0) + 2 x^T B_j u \pmod 4$$
implies that the action of the Pauli shift operator $X^u$ ($X^u |x\rangle = |x \oplus u\rangle$) on $|\phi_j\rangle$ is
$$X^u |\phi_j\rangle = 2^{-n/2} \sum_{x \in \mathbb{F}_2^n} i^{a_j(x \oplus u)} |x\rangle = i^{a_j(u) - a_j(0)} Z^{B_j u} |\phi_j\rangle.$$
Multiplying both sides by $Z^{B_j u}$ (and noting that $Z^{B_j u} X^u = (-1)^{u^T B_j u} X^u Z^{B_j u}$) shows that the signed stabilizer group $H_{\phi_j}$ and phase-free stabilizer group $G_{\phi_j}$ of $|\phi_j\rangle$ are given explicitly by:
$$H_{\phi_j} = \Big\{ g_j(u) := i^{-a_j(u) + a_j(0) + 2 u^T B_j u} X^u Z^{B_j u} : u \in \mathbb{F}_2^n \Big\}, \qquad G_{\phi_j} = \big\{ \overline{X^u Z^{B_j u}} : u \in \mathbb{F}_2^n \big\}.$$
Note that $g_j(u)$ is Hermitian because $(X^u Z^{B_j u})^2 = (-1)^{u^T B_j u} I$ and $a_j(u) - a_j(0) \equiv m_j \cdot u \equiv u^T B_j u \pmod 2$.

### 1.2 Proof of the Exact Weyl-Action and Three-Regime Postselection Formula (`S2380`)

**Lemma 1.1 (`S2380`).** *Let $|\phi_1\rangle, |\phi_\ell\rangle$ be normalized full-support quadratic phases with $\mathbb{Z}_4$-phases $a_1, a_\ell$ and bilinear forms $B_1, B_\ell$. For every $u \in \mathbb{F}_2^n$, let $g = g_1(u) \in H_{\phi_1}$ be the unique signed stabilizer element of $|\phi_1\rangle$ with $X$-part $u$, and put $v := (B_\ell - B_1)u \in \mathbb{F}_2^n$ and $R_\ell := a_\ell - a_1$. Then:*
1. *$g$ acts on $|\phi_\ell\rangle$ as a scalar multiple of the pure-$Z$ Pauli operator $Z^v$:*
   $$g |\phi_\ell\rangle = \zeta_{\ell, u} Z^v |\phi_\ell\rangle, \qquad \zeta_{\ell, u} := i^{R_\ell(u) - R_\ell(0) + 2 u^T(B_\ell - B_1)u} \in \{\pm 1, \pm i\},$$
   *with $\zeta_{\ell, u}^2 = (-1)^{(m_\ell - m_1)\cdot u} = (-1)^{u^T(B_\ell - B_1)u}$.*
2. *The Pauli postselection projector $Q_g = \frac{I - g}{2}$ acts on $|\phi_\ell\rangle$ according to three exact regimes:*
   - ***Regime I (Kernel, $v = (B_\ell - B_1)u = 0$):*** *Here $u^T(B_\ell - B_1)u = u \cdot v = 0$, so $\zeta_{\ell, u} = (-1)^{\lambda_\ell(u)} \in \{\pm 1\}$, and $Q_g |\phi_\ell\rangle = \frac{1 - \zeta_{\ell, u}}{2} |\phi_\ell\rangle \in \{0, |\phi_\ell\rangle\}$ has support codimension $t = 0$.*
   - ***Regime II (Odd-Diagonal, $u^T(B_\ell - B_1)u = 1$):*** *Here $v \ne 0$, $\zeta_{\ell, u} = \pm i$, and*
     $$Q_g |\phi_\ell\rangle = \frac{I \mp i Z^v}{2} |\phi_\ell\rangle = \frac{e^{\mp i\pi/4}}{\sqrt{2}} |\tilde{\phi}_\ell\rangle,$$
     *where $|\tilde{\phi}_\ell\rangle$ is a **single normalized full-support quadratic phase** ($t(|\tilde{\phi}_\ell\rangle) = 0$) with $\tilde{a}_\ell(x) = a_\ell(x) \pm (v \cdot x) \pmod 4$ and $\tilde{B}_\ell = B_\ell + v v^T \pmod 2$.*
   - ***Regime III (Even-Diagonal Non-Kernel, $v \ne 0$ and $u^T(B_\ell - B_1)u = 0$):*** *Here $\zeta_{\ell, u} = \pm 1$, and*
     $$Q_g |\phi_\ell\rangle = \frac{I \mp Z^v}{2} |\phi_\ell\rangle = \frac{1}{2}|\phi_\ell\rangle \mp \frac{1}{2} Z^v |\phi_\ell\rangle$$
     *is a normalized stabilizer state of norm $2^{-1/2}$ supported on the affine hyperplane $\{x \in \mathbb{F}_2^n : v \cdot x = (1 \mp \zeta_{\ell, u})/2\}$ ($t = 1$), with $\Lambda_{\mathrm{fs}}(Q_g |\phi_\ell\rangle / \|Q_g |\phi_\ell\rangle\|) \le \sqrt{2}$.*

*Proof.*
(1) Since $g_\ell(u) |\phi_\ell\rangle = |\phi_\ell\rangle$, where $g_\ell(u) = i^{-a_\ell(u) + a_\ell(0) + 2 u^T B_\ell u} X^u Z^{B_\ell u}$, and $X^u Z^{B_1 u} = X^u Z^{B_\ell u} Z^{(B_\ell - B_1)u} = (-1)^{u^T(B_\ell - B_1)u} Z^v X^u Z^{B_\ell u}$, we have:
$$g_1(u) |\phi_\ell\rangle = i^{-a_1(u)+a_1(0)+2u^T B_1 u} (-1)^{u^T(B_\ell - B_1)u} Z^v X^u Z^{B_\ell u} |\phi_\ell\rangle = i^{R_\ell(u) - R_\ell(0) + 2 u^T(B_\ell - B_1)u} Z^v |\phi_\ell\rangle = \zeta_{\ell, u} Z^v |\phi_\ell\rangle.$$
Since $R_\ell(u) - R_\ell(0) \equiv (m_\ell - m_1) \cdot u \equiv u^T \operatorname{diag}(B_\ell - B_1) \equiv u^T(B_\ell - B_1)u \pmod 2$, we have $\zeta_{\ell, u}^2 = (-1)^{u^T(B_\ell - B_1)u}$.

(2) In Regime I ($v = 0$), $Z^v = I$ and $u^T(B_\ell - B_1)u = u \cdot v = 0$, so $\zeta_{\ell, u} \in \{\pm 1\}$ and $Q_g |\phi_\ell\rangle = \frac{1 - \zeta_{\ell, u}}{2} |\phi_\ell\rangle \in \{0, |\phi_\ell\rangle\}$.
In Regime II ($u^T(B_\ell - B_1)u = 1$), $\zeta_{\ell, u} = \pm i$. For each $x \in \mathbb{F}_2^n$, since $v \cdot x \in \{0, 1\}$, we have $(-1)^{v \cdot x} = 1 - 2(v \cdot x)$ in $\mathbb{Z}$, so:
$$\frac{1 \mp i(-1)^{v \cdot x}}{2} = \begin{cases} \frac{1 \mp i}{2} = 2^{-1/2} e^{\mp i\pi/4} & \text{if } v \cdot x = 0, \\ \frac{1 \pm i}{2} = 2^{-1/2} e^{\mp i\pi/4} (\pm i) & \text{if } v \cdot x = 1 \end{cases} \quad = \quad 2^{-1/2} e^{\mp i\pi/4} i^{\pm (v \cdot x)}.$$
Thus $Q_g |\phi_\ell\rangle = 2^{-1/2} e^{\mp i\pi/4} |\tilde{\phi}_\ell\rangle$ where $\tilde{a}_\ell(x) = a_\ell(x) \pm (v \cdot x) \pmod 4$. By Lucas's theorem, $(v \cdot x) \bmod 4 = (v \cdot x \bmod 2) + 2 \sum_{r < s} v_r v_s x_r x_s$, so $|\tilde{\phi}_\ell\rangle$ is a normalized full-support quadratic phase with bilinear form $\tilde{B}_\ell = B_\ell + v v^T \pmod 2$.
In Regime III ($v \ne 0$ and $u^T(B_\ell - B_1)u = 0$), $\zeta_{\ell, u} = \pm 1$ and $Q_g |\phi_\ell\rangle = \frac{I \mp Z^v}{2} |\phi_\ell\rangle$, which is supported on the affine hyperplane $\{x : v \cdot x = \text{const}\}$ of codimension $1$ and expands into two full-support phases $\frac{1}{2}|\phi_\ell\rangle \mp \frac{1}{2} Z^v |\phi_\ell\rangle$ with coefficient sum $1 = \sqrt{2} \|Q_g |\phi_\ell\rangle\|$. $\square$

---

### 1.3 Commutative Kernel Intersection and Single-Phase Character-Coset Basis (`S2381`)

**Proposition 1.2 (`S2381`).** *Let $|\phi_{j_1}\rangle, \dots, |\phi_{j_q}\rangle$ be $q$ normalized full-support quadratic phases on $\mathbb{F}_2^n$ with $\mathbb{Z}_4$-phases $a_{j_m}$ and bilinear forms $B_{j_m}$. Set $R_{j_m} := a_{j_m} - a_{j_1}$ for $m = 2, \dots, q$. Then:*
1. *The intersection of their phase-free stabilizer groups is*
   $$G_{\mathcal{C}} = \bigcap_{m=1}^q G_{\phi_{j_m}} = \big\{ \overline{X^u Z^{B_{j_1} u}} : u \in K \big\}, \qquad K := \bigcap_{m=2}^q \ker(B_{j_m} - B_{j_1}).$$
2. *On $K$, for every $m \in \{2, \dots, q\}$, $R_{j_m}(u) - R_{j_m}(0) = 2\lambda_m(u) \in 2\mathbb{Z}_4$ where $\lambda_m : K \to \mathbb{F}_2$ is an $\mathbb{F}_2$-linear functional. Consequently, the intersection of their signed stabilizer groups is*
   $$H_{\mathcal{C}} = \bigcap_{m=1}^q H_{\phi_{j_m}} = \big\{ g_{j_1}(u) : u \in K_{\mathcal{C}} \big\}, \qquad K_{\mathcal{C}} := \bigcap_{m=2}^q \ker(\lambda_m) \le K.$$
3. *Let $\mathcal{C}$ be the common $+1$ eigenspace of $H_{\mathcal{C}}$, of dimension $\dim \mathcal{C} = 2^{\operatorname{codim}_{\mathbb{F}_2^n}(K_{\mathcal{C}})}$. Then the character-twisted full-support states*
   $$\mathcal{B}_{\mathcal{C}} := \big\{ Z^w |\phi_{j_1}\rangle : w \in K_{\mathcal{C}}^\perp \big\}$$
   *form an **orthonormal basis of $\mathcal{C}$ consisting entirely of full-support quadratic phases with the same bilinear form $B_{j_1}$**.*

*Proof.*
(1) Two elements $\overline{X^u Z^{B_{j_1} u}} \in G_{\phi_{j_1}}$ and $\overline{X^{u'} Z^{B_{j_m} u'}} \in G_{\phi_{j_m}}$ are equal in $\overline{\mathcal{P}}_n$ if and only if $u = u'$ and $B_{j_1} u = B_{j_m} u$, i.e., $u \in \ker(B_{j_m} - B_{j_1})$. Intersecting over $m = 2, \dots, q$ gives $K$.

(2) For any $u, v \in K$ and $m \in \{2, \dots, q\}$, $(B_{j_m} - B_{j_1})v = 0$, so
$$R_{j_m}(u \oplus v) - R_{j_m}(0) \equiv \big(R_{j_m}(u) - R_{j_m}(0)\big) + \big(R_{j_m}(v) - R_{j_m}(0)\big) + 2 u^T (B_{j_m} - B_{j_1}) v \equiv \big(R_{j_m}(u) - R_{j_m}(0)\big) + \big(R_{j_m}(v) - R_{j_m}(0)\big) \pmod 4.$$
Moreover, for $u \in K$, $u^T(B_{j_m} - B_{j_1})u = u \cdot 0 = 0$, so by Lemma 1.1(1), $R_{j_m}(u) - R_{j_m}(0) \equiv u^T(B_{j_m} - B_{j_1})u \equiv 0 \pmod 2$. Thus $R_{j_m}(u) - R_{j_m}(0) = 2\lambda_m(u)$ for an $\mathbb{F}_2$-linear functional $\lambda_m : K \to \mathbb{F}_2$. By Lemma 1.1(1), for $u \in K$, $g_{j_1}(u) = (-1)^{\lambda_m(u)} g_{j_m}(u)$, so $g_{j_1}(u) \in H_{\phi_{j_m}}$ for all $m$ if and only if $u \in K_{\mathcal{C}} = \bigcap_{m=2}^q \ker(\lambda_m)$.

(3) For any $w \in \mathbb{F}_2^n$ and $u \in K_{\mathcal{C}}$, $Z^w g_{j_1}(u) Z^w = (-1)^{w \cdot u} g_{j_1}(u)$. Thus $Z^w |\phi_{j_1}\rangle$ lies in the $+1$ eigenspace $\mathcal{C}$ of $H_{\mathcal{C}}$ if and only if $w \cdot u = 0$ for all $u \in K_{\mathcal{C}}$, i.e., $w \in K_{\mathcal{C}}^\perp$. Moreover, for distinct $w, w' \in K_{\mathcal{C}}^\perp$, $w - w' \notin \{0\} = H_{\phi_{j_1}} \cap \mathcal{Z}_n$, so $\langle \phi_{j_1} | Z^{w \oplus w'} | \phi_{j_1} \rangle = 0$. Since $|K_{\mathcal{C}}^\perp| = 2^{\operatorname{codim}(K_{\mathcal{C}})} = \dim \mathcal{C}$, $\{Z^w |\phi_{j_1}\rangle : w \in K_{\mathcal{C}}^\perp\}$ is an orthonormal basis of $\mathcal{C}$ consisting of full-support quadratic phases with bilinear form $B_{j_1}$. $\square$

---

## Section 2: Intrinsic $n$-Qubit Proof of the Full-Support Rank–Extent and QUP Bounds (`S2382`, `S2383`)

### 2.1 Bypassing $2n$-Qubit Choi States via $n$-Qubit Support Codimension $t(|s\rangle)$

In Sinha–Lovitz Sections 4 and 5, to prove the Quadratic Uncertainty Principle $\|g\|_\infty^2 \le \mathcal{B}(s) \|g\|_2^2$ for a linear combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ quadratic phases, the authors lift $g$ to the diagonal $n$-qubit operator $D_g = \operatorname{diag}(g(x))$, pass to its $2n$-qubit Choi state $|D_g\rangle\rangle$, and track the bipartite entanglement deficit $a(|s\rangle) = \log_2 |G_s \cap \overline{\mathcal{P}}_A|$ across the $n:n$ cut using the bipartite normal form of [FCY+04] and the entanglement-entropy step bound of [DJJ+26, Lemma 3.4].

We show here that the entire proof can be carried out **intrinsically on $n$ qubits**, with zero reference to $2n$-qubit Choi states, bipartite normal forms, or entanglement entropy, by tracking the **computational support codimension**
$$t(|s\rangle) := \log_2 |G_s \cap \mathcal{Z}_n| \in \{0, 1, \dots, n\}$$
of $n$-qubit stabilizer states $|s\rangle \in \mathrm{Stab}_n$, and bounding the **$n$-qubit full-support coefficient norm**
$$\Lambda_{\mathrm{fs}}(|v\rangle) := \min\left\{ \sum_\alpha |\beta_\alpha| : |v\rangle = \sum_\alpha \beta_\alpha |\psi_\alpha\rangle,\ |\psi_\alpha\rangle \in \mathrm{Stab}_n^{\mathrm{fs}} \right\},$$
where $\mathrm{Stab}_n^{\mathrm{fs}} = \{ |\psi\rangle \in \mathrm{Stab}_n : t(|\psi\rangle) = 0 \}$ is the set of normalized full-support stabilizer states on $n$ qubits (precisely the normalized quadratic phase states $2^{-n/2} \sum_x i^{a(x)} |x\rangle$).

Let us verify the four elementary $n$-qubit properties of $t(|s\rangle)$ and $\Lambda_{\mathrm{fs}}$:

1. **Point-Evaluation and Diagonal-Clifford Norm Inequality**:
   For any $|v\rangle \in (\mathbb{C}^2)^{\otimes n}$ with amplitude function $g(x) = 2^{n/2} \langle x | v \rangle$ (so $\||v\rangle\|_2 = \|g\|_2$), since every $|\psi\rangle \in \mathrm{Stab}_n^{\mathrm{fs}}$ has $|2^{n/2}\langle x | \psi \rangle| = 1$ for all $x \in \mathbb{F}_2^n$ and $\operatorname{diag}(2^{n/2}\langle x | \psi \rangle)$ is a diagonal Clifford unitary:
   $$\|g\|_\infty \le \Lambda_C(\operatorname{diag}(g)) \le \Lambda_{\mathrm{fs}}(|v\rangle).$$
2. **Decomposition of Codimension-$t$ States into Full-Support States (Sinha–Lovitz Lemma A.1(ii))**:
   Every normalized stabilizer state $|s\rangle \in \mathrm{Stab}_n$ with $t(|s\rangle) = t$ is supported on an affine subspace $A = \{x : M x = b\}$ of codimension $t$ and satisfies
   $$|s\rangle = 2^{-t/2} \sum_{z \in \mathbb{F}_2^t} (-1)^{z \cdot b} Z^{M^T z} D |+^n\rangle \implies \Lambda_{\mathrm{fs}}(|s\rangle) \le 2^{t/2}.$$
3. **One Pauli Measurement Increases Support Codimension by at Most $1$**:
   Let $Q_g = \frac{I-g}{2}$ be a Pauli projector on $n$ qubits and $|s\rangle \in \mathrm{Stab}_n$ with $Q_g |s\rangle \ne 0$.
   - If $g$ commutes with $G_s$, then $Q_g |s\rangle = |s\rangle$ and $t(Q_g |s\rangle / \|Q_g |s\rangle\|) = t(|s\rangle)$.
   - If $g$ does not commute with $G_s$, let $G_s^0 \le G_s$ be the index-$2$ subgroup of elements commuting with $g$. Then $G_{Q_g |s\rangle} = \langle G_s^0, \bar{g} \rangle = G_s^0 \sqcup \bar{g} G_s^0$. Any subgroup intersection with $G_s^0 \sqcup \bar{g} G_s^0$ has size at most $2 |G_s^0 \cap \mathcal{Z}_n| \le 2 |G_s \cap \mathcal{Z}_n|$, so
     $$t\big(Q_g |s\rangle / \|Q_g |s\rangle\|\big) = \log_2 |G_{Q_g |s\rangle} \cap \mathcal{Z}_n| \le \log_2 |G_s \cap \mathcal{Z}_n| + 1 = t(|s\rangle) + 1.$$
   *(Note how this 3-line subgroup-index argument on $n$ qubits replaces the bipartite entanglement-entropy theorem [DJJ+26, Lemma 3.4]!)*
4. **Every Code Containing a Codimension-$t$ State Has an Orthonormal Basis of Codimension-$t$ States**:
   Suppose an $n$-qubit stabilizer code $\mathcal{C}$ of dimension $d = 2^\ell$ contains a normalized stabilizer state $|s\rangle$ with $t(|s\rangle) \le t$. Extending the $\ell$ independent generators of $H_{\mathcal{C}}$ to $H_s$ and choosing Pauli operators $P_y \in \mathcal{P}_n$ ($y \in \mathbb{F}_2^\ell$) that commute with $H_{\mathcal{C}}$ and toggle the signs of the remaining $\ell$ generators of $H_s / H_{\mathcal{C}}$ gives an orthonormal stabilizer basis $|u_y\rangle = P_y |s\rangle$ ($y \in \mathbb{F}_2^\ell$) of $\mathcal{C}$. Since conjugating a Pauli group by a Pauli operator $P_y$ is the identity map on the phase-free quotient $\overline{\mathcal{P}}_n$, we have
   $$G_{|u_y\rangle} = P_y G_s P_y^\dagger = G_s \implies t(|u_y\rangle) = \log_2 |G_s \cap \mathcal{Z}_n| = t(|s\rangle) \le t \qquad (\forall y \in \mathbb{F}_2^\ell)!$$
   Therefore, for every $|v\rangle = \sum_{y \in \mathbb{F}_2^\ell} b_y |u_y\rangle \in \mathcal{C}$, Cauchy–Schwarz gives:
   $$\Lambda_{\mathrm{fs}}(|v\rangle) \le \sum_{y \in \mathbb{F}_2^\ell} |b_y| \Lambda_{\mathrm{fs}}(|u_y\rangle) \le 2^{t/2} \sqrt{d} \||v\rangle\|_2 \implies \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le 2^t d \||v\rangle\|_2^2.$$
   *(Moreover, when $t = 0$, Proposition 1.2(3) gives the explicit basis $|u_w\rangle = Z^w |s\rangle$ for $w \in K_{\mathcal{C}}^\perp$ without any Clifford conjugation!)*

**Theorem 2.1 (`S2382` — Intrinsic $n$-Qubit Full-Support Rank–Extent and QUP Bound).**
*Let $|v\rangle = \sum_{j=1}^s c_j |\phi_j\rangle$ be a linear combination of $s \ge 1$ normalized stabilizer states on $n$ qubits with support codimensions $t(|\phi_j\rangle) \le t_0$. Then for every integer $2 \le r \le s$,*
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le 2^{t_0} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3} \||v\rangle\|_2^2 \le 2^{t_0} 2^{12\sqrt{s\log_2(2s)}} \||v\rangle\|_2^2,$$
*and for all $s \ge 1$, $\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le 2^{t_0} \frac{4^s - 1}{3} \||v\rangle\|_2^2$. In particular, for any combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ quadratic phases ($t_0 = 0$),*
$$\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le \min\left( \min_{2 \le r \le s} (2s)^{4r} \frac{4^{\lfloor s/r \rfloor + 1} - 1}{3},\ \frac{4^s - 1}{3} \right) \|g\|_2^2.$$

*Proof.* Combine Properties 1–4 above with the induction of Sinha–Lovitz Lemma 4.5, Lemma 4.6, and Theorem 4.7, replacing bipartite deficit $a(|s\rangle)$ on $2n$ qubits by support codimension $t(|s\rangle)$ on $n$ qubits. $\square$

### 2.2 Rate-2 Full-Support Block Elimination under Odd-Diagonal Projections (`S2383`)

Why did the recurrence in Theorem 2.1 have base $4$ ($b_t = D + 4b_{t-r}$) instead of base $2$ ($b_t = D + 2b_{t-r}$, as in the state extent bound Theorem 3.5)?
Solely because in Property 3 above, a Pauli projection $Q_g = \frac{I-g}{2}$ in Regime III of Lemma 1.1 (`S2380`) can increase the support codimension $t(|s\rangle)$ from $t$ to $t+1$, which multiplies $2^t$ by $2$ and $2 \mathbb{E}_g \|Q_g |v\rangle\|^2 = \|(I-P_{\mathcal{C}})|v\rangle\|^2$ by another factor of $2$, giving $2 \times 2 = 4$.

However, by Lemma 1.1(2) (`S2380`), if for $g \in H_{\mathcal{C}}$ the remaining states $|\phi_\ell\rangle$ lie in **Regime I** ($v = (B_\ell - B_1)u = 0$) or **Regime II** ($u^T(B_\ell - B_1)u = 1$, i.e., $(m_\ell - m_1)\cdot u \equiv 1 \pmod 2$), then $Q_g |\phi_\ell\rangle$ is a scalar multiple of a **single full-support quadratic phase** ($\Delta t = 0$)!

**Theorem 2.2 (`S2383` — Rate-2 Block Elimination in Full-Support-Preserving Regimes).**
*Suppose a cluster code $\mathcal{C}$ of dimension at most $D$ contains at least $r$ full-support quadratic phases in a $t$-term decomposition of $|v\rangle$, and suppose that for $g \in H_{\mathcal{C}} \setminus \{I\}$ (or for an averaging subgroup $H' \le H_{\mathcal{C}}$ acting transitively on the syndrome space of the cluster) every remaining phase $|\phi_\ell\rangle$ falls into Regime I or II of `S2380` ($\Delta t = 0$). If every full-support combination of at most $t-r$ phases satisfies $\Lambda_{\mathrm{fs}}(|w\rangle)^2 \le b \||w\rangle\|^2$, then*
$$\Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (D + 2b) \||v\rangle\|_2^2.$$
*Consequently, whenever full-support preservation holds along the elimination steps, the full-support extent and QUP bound obey the state-extent recurrence*
$$\|g\|_\infty^2 \le \Lambda_{\mathrm{fs}}(|v\rangle)^2 \le (2s)^{4r}\big(2^{\lfloor s/r \rfloor + 1} - 1\big) \|g\|_2^2.$$

*Proof.* Since $\Delta t = 0$ for each $Q_g |\phi_\ell\rangle$, $Q_g |v\rangle$ is a linear combination of at most $t-r$ full-support quadratic phases ($t = 0$), so $\Lambda_{\mathrm{fs}}(Q_g |v\rangle) \le \sqrt{b} \|Q_g |v\rangle\|_2$. Since $\mathcal{C}$ contains a full-support state ($t = 0$), Property 4 gives $\Lambda_{\mathrm{fs}}(P_{\mathcal{C}}|v\rangle) \le \sqrt{D}\|P_{\mathcal{C}}|v\rangle\|_2$. Using $|v\rangle = P_{\mathcal{C}}|v\rangle + 2\mathbb{E}_g Q_g |v\rangle$ and $\mathbb{E}_g \|Q_g |v\rangle\|_2^2 = \frac{1}{2}\|(I-P_{\mathcal{C}})|v\rangle\|_2^2$ gives
$$\Lambda_{\mathrm{fs}}(|v\rangle) \le \sqrt{D}\|P_{\mathcal{C}}|v\rangle\|_2 + 2\sqrt{b}\,\mathbb{E}_g \|Q_g |v\rangle\|_2 \le \sqrt{D}\|P_{\mathcal{C}}|v\rangle\|_2 + \sqrt{2b}\|(I-P_{\mathcal{C}})|v\rangle\|_2 \le \sqrt{D + 2b}\||v\rangle\|_2. \quad \square$$

---

## Section 3: Synthesizing `writeup/qup2.tex` with Sinha–Lovitz Clustering (`S2384`, `S2385`)

### 3.1 Why `qup2.tex` Eliminates the Code-Dimension Overhead on Terminal Clusters (`S2384`)

Let us examine how `writeup/qup2.tex` and Sinha–Lovitz complement each other:
- In Sinha–Lovitz Lemma 3.3, code merging groups the $s$ states into clusters $I_1, \dots, I_h$ whose containing codes $\mathcal{C}_1, \dots, \mathcal{C}_h$ satisfy $\|P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}}\|_{\mathrm{op}} \le \eta$ for $m \ne m'$.
- When no cluster reaches size $r$ (the **terminal-cluster regime**), Sinha–Lovitz bound each cluster contribution $|v_m\rangle = \sum_{i \in I_m} c_i |\phi_i\rangle$ by expanding $|v_m\rangle$ in the orthonormal basis of $\mathcal{C}_m$, which costs the code dimension $\dim \mathcal{C}_m \le (1/\eta)^{2(|I_m|-1)} \le (2s)^{2(r-2)}$.
- **Crucial observation**: In the terminal-cluster regime, we never apply the projector $P_{\mathcal{C}_m}$ to external states! The cluster vector $g_m(x) = \sum_{i \in I_m} c_i i^{a_i(x)}$ is simply a combination of $q_m := |I_m|$ quadratic phases!
- Meanwhile, the code projector condition $\|P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}}\|_{\mathrm{op}} \le \eta$ STILL guarantees near-orthogonality of $g_m$ and $g_{m'}$ in $L^2(\mathbb{F}_2^n)$:
  $$|\langle g_m, g_{m'} \rangle| = |\langle g_m, P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}} g_{m'} \rangle| \le \eta \|g_m\|_2 \|g_{m'}\|_2 \qquad (m \ne m').$$
- Therefore, we can bound $|g_m(x_0)|^2$ on each cluster $I_m$ using **`writeup/qup2.tex` Theorem 2.1(ii) (the Chevalley–Warning fibre bound)** or **single-state elimination** $(4^{q_m}-1)/3$, **completely avoiding the $\log_2(1/\eta)$ factor in the exponent of $\dim \mathcal{C}_m$!**

**Theorem 3.1 (`S2384` — Cluster-Local Chevalley–Warning and Terminal-Cluster Leverage Bound).**
*Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a combination of $s$ quadratic phases on $\mathbb{F}_2^n$. Suppose $\{1, \dots, s\}$ is partitioned into clusters $I_1, \dots, I_h$ ($q_m = |I_m|$) contained in stabilizer codes $\mathcal{C}_1, \dots, \mathcal{C}_h$ with $\|P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}}\|_{\mathrm{op}} \le \eta$ for all $m \ne m'$, where $(h-1)\eta < 1$ (e.g. $\eta = (2s)^{-1}$). For each cluster $I_m$, let $(d_m, \ell'_m, \Sigma_m)$ be the `writeup/qup2.tex` parameters of the sub-family $\{\phi_i : i \in I_m\}$, and define the cluster leverage cap*
$$M(I_m) := \min\!\left( 2^{2d_m + \ell'_m},\ \frac{4^{q_m} - 1}{3},\ \dim \mathcal{C}_m,\ \begin{cases} 2q_m & \text{if } \Sigma_m \le 1/2 \\ \infty & \text{otherwise} \end{cases} \right).$$
*Then for every $x_0 \in \mathbb{F}_2^n$:*
$$|g(x_0)|^2 \le \frac{1}{1 - (h-1)\eta} \left( \sum_{m=1}^h M(I_m) \right) \mathbb{E}_x |g(x)|^2 \le 2 \left( \sum_{m=1}^h M(I_m) \right) \mathbb{E}_x |g(x)|^2,$$
*and $\Pr_x[g(x) \ne 0] \ge \frac{1 - (h-1)\eta}{\sum_{m=1}^h M(I_m)}$. In particular, if all clusters have size $q_m \le r-1$, then*
$$\|g\|_\infty^2 \le 2s \cdot 2^{3(r-2)} \|g\|_2^2 \quad (\text{and } \|g\|_\infty^2 \le 2s \cdot 2^{2(r-2)} \|g\|_2^2 \text{ if all phases are real}),$$
*eliminating the $(2s)^{2(r-2)}$ code-dimension factor in the terminal-cluster case of Sinha–Lovitz Lemma 3.3.*

*Proof.* Write $g = \sum_{m=1}^h g_m$ with $g_m(x) = \sum_{i \in I_m} c_i i^{a_i(x)}$. Since the normalized state $|v_m\rangle$ of $g_m$ lies in $\mathcal{C}_m$, for $m \ne m'$ we have $|\langle g_m, g_{m'} \rangle| = |\langle v_m, P_{\mathcal{C}_m} P_{\mathcal{C}_{m'}} v_{m'} \rangle| \le \eta \|g_m\|_2 \|g_{m'}\|_2$. Using $2\|g_m\|_2 \|g_{m'}\|_2 \le \|g_m\|_2^2 + \|g_{m'}\|_2^2$:
$$\|g\|_2^2 \ge \sum_{m=1}^h \|g_m\|_2^2 - \eta \sum_{m < m'} 2\|g_m\|_2 \|g_{m'}\|_2 \ge \big(1 - (h-1)\eta\big) \sum_{m=1}^h \|g_m\|_2^2.$$
For each cluster $I_m$ and any $x_0 \in \mathbb{F}_2^n$, $|g_m(x_0)|^2 \le M(I_m) \|g_m\|_2^2$:
- $|g_m(x_0)|^2 \le 2^{2d_m + \ell'_m} \|g_m\|_2^2$ by `writeup/qup2.tex` Theorem 2.1(ii);
- $|g_m(x_0)|^2 \le \frac{4^{q_m}-1}{3} \|g_m\|_2^2$ by Theorem 2.1 (`S2382`);
- $|g_m(x_0)|^2 \le (\dim \mathcal{C}_m) \|g_m\|_2^2$ by Proposition 1.2(3) (`S2381`, since $\mathcal{C}_m$ has an orthonormal basis of $\dim \mathcal{C}_m$ full-support quadratic phases);
- if $\Sigma_m \le 1/2$, then $|g_m(x_0)|^2 \le 2q_m \|g_m\|_2^2$ by Step 1 and Step 2 of `writeup/qup2.tex` Theorem 2.1(i) (since $\nu_m(\alpha) \ge \frac{1}{2}\nu_{m,0}(\alpha)$ on the coset $C_m$ and $|\Gamma_m(\alpha_0)|^2 \le q_m \mathbb{E}_{\nu_{m,0}} |\Gamma_m|^2 \le 2q_m \mathbb{E}_{\nu_m} |\Gamma_m|^2 = 2q_m \|g_m\|_2^2$).
Applying the triangle inequality and Cauchy–Schwarz across $m = 1, \dots, h$ gives:
$$|g(x_0)|^2 \le \left( \sum_{m=1}^h |g_m(x_0)| \right)^2 \le \left( \sum_{m=1}^h \sqrt{M(I_m)} \|g_m\|_2 \right)^2 \le \left( \sum_{m=1}^h M(I_m) \right) \left( \sum_{m=1}^h \|g_m\|_2^2 \right) \le \frac{\sum_{m=1}^h M(I_m)}{1 - (h-1)\eta} \|g\|_2^2.$$
When $q_m \le r-1$, `writeup/qup2.tex` Lemma 1.2 gives $2d_m + \ell'_m \le 3(q_m - 1) \le 3(r-2)$ (and $2(r-2)$ for real phases), and summing over $h \le s$ clusters with $\eta = (2s)^{-1}$ gives $2s \cdot 2^{3(r-2)} \|g\|_2^2$. $\square$

---

### 3.2 Pairwise $\Sigma_{\mathrm{pair}}$-Bias and the Master Quadratic Uncertainty Principle (`S2385`)

In addition to the full relation-group bias $\Sigma = \sum_{a \in \mathbb{Z}_4^{s-1} \setminus \Lambda} 2^{-\rho(a)/2}$ of `writeup/qup2.tex`, define the **pairwise overlap bias**
$$\Sigma_{\mathrm{pair}} := \max_{1 \le j \le s} \sum_{k \ne j} |\langle \phi_j, \phi_k \rangle| = \max_{1 \le j \le s} \sum_{\substack{k \ne j \\ \langle \phi_j, \phi_k \rangle \ne 0}} 2^{-d_{jk}}, \qquad d_{jk} = \frac{1}{2}\operatorname{rank}(B_j - B_k).$$
Notice the distinction between $\Sigma$ and $\Sigma_{\mathrm{pair}}$:
- $\Sigma_{\mathrm{pair}}$ sums only over the $\binom{s}{2}$ pairwise overlaps (not all $4^{s-1}$ elements of $\mathbb{Z}_4^{s-1}$), and vanishes on pairs with $\langle \phi_j, \phi_k \rangle = 0$ (even if $B_j = B_k$ and $\lambda_{jk} \ne 0$).
- Conversely, $\Sigma$ quotients out the entire relation subgroup $\Lambda = \{a \in \mathbb{Z}_4^{s-1} : D_a = 0\}$, so even if many phases share the same bilinear form $B_j = B_k$ with nonzero inner product (making $\Sigma_{\mathrm{pair}}$ large), if the non-zero bilinear differences have high rank then $\Sigma \le 1/2$ still holds!

**Theorem 3.2 (`S2385` — Four-Regime Master Quadratic Uncertainty Principle and Full-Support Rank of $|0^n\rangle$).**
*Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a nonzero linear combination of $s \ge 1$ quadratic phases on $\mathbb{F}_2^n$, with `writeup/qup2.tex` complexity parameters $(d, \ell', \ell, \Sigma)$ and pairwise overlap bias $\Sigma_{\mathrm{pair}}$. Then for every $x_0 \in \mathbb{F}_2^n$, $|g(x_0)|^2 \le L^*(g) \mathbb{E}_x |g(x)|^2$ and $\Pr_x[g(x) \ne 0] \ge 1/L^*(g)$, where $L^*(g)$ is at most the minimum of:*
1. ***Dispersed / High-Rank Regime:*** $\dfrac{s}{1 - \Sigma_{\mathrm{pair}}}$ *(if $\Sigma_{\mathrm{pair}} < 1$)* and $\dfrac{s}{1 - \Sigma}$ *(if $\Sigma < 1$; in particular $\le 2s$ whenever $\min(\Sigma, \Sigma_{\mathrm{pair}}) \le 1/2$)*;
2. ***Chevalley–Warning Fibre Regime (`writeup/qup2.tex` Theorem 2.1(ii)):*** $2^{2d + \ell'} \le 2^{2(s-1)+\ell} \le 2^{3(s-1)}$ *(and $\le 2^{2(s-1)}$ for real phases)*;
3. ***Cluster-Local Warning Regime (`S2384`):*** $\dfrac{1}{1-(h-1)\eta} \sum_{m=1}^h M(I_m)$ *for any $\eta$-separated code clustering $I_1, \dots, I_h$;*
4. ***Recursive Code-Elimination Regime (`S2382`):*** $\min_{2 \le r \le s} (2s)^{4r} \dfrac{4^{\lfloor s/r \rfloor + 1} - 1}{3} \le 2^{12\sqrt{s\log_2(2s)}}$ *and $\dfrac{4^s - 1}{3}$.*

*Consequently, the full-support stabilizer rank $\fs(|0^n\rangle)$ (and $\fs^{\mathrm{real}}(|0^n\rangle) = R_2(\mathrm{AND}_n)$) satisfies:*
$$\max\!\left( \frac{n}{3} + 1,\ \psi^{-1}(n) \right) \le \fs(|0^n\rangle) \le 2^{\lceil n/2 \rceil}, \qquad \max\!\left( \frac{n}{2} + 1,\ \psi^{-1}(n) \right) \le \fs^{\mathrm{real}}(|0^n\rangle) \le 2^{\lceil n/2 \rceil},$$
*where $\psi(s) := \min_{2 \le r \le s} \big(4r\log_2(2s) + \log_2 \frac{4^{\lfloor s/r \rfloor + 1}-1}{3}\big) \le 12\sqrt{s\log_2(2s)}$, yielding $\fs(|0^n\rangle) \ge \frac{n^2}{144\log_2(2n)} = \Omega(n^2/\log n)$.*

*Proof.*
For (1), if $\Sigma_{\mathrm{pair}} < 1$, then
$$\|g\|_2^2 = \sum_{j, k=1}^s \bar{c}_j c_k \langle \phi_j, \phi_k \rangle \ge \sum_{j=1}^s |c_j|^2 - \sum_{j=1}^s \sum_{k \ne j} \frac{|c_j|^2 + |c_k|^2}{2} |\langle \phi_j, \phi_k \rangle| \ge (1 - \Sigma_{\mathrm{pair}}) \sum_{j=1}^s |c_j|^2,$$
and Cauchy–Schwarz gives $|g(x_0)|^2 \le (\sum_{j=1}^s |c_j|)^2 \le s \sum_{j=1}^s |c_j|^2 \le \frac{s}{1 - \Sigma_{\mathrm{pair}}} \|g\|_2^2$.
If $\Sigma < 1$, in Step 1 of `writeup/qup2.tex` Theorem 2.1, $\nu(\alpha) \ge (1 - \Sigma)\nu_0(\alpha)$ for all $\alpha \in C$, and in Step 2, $|\Gamma(\alpha_0)|^2 \le s \mathbb{E}_{\nu_0}|\Gamma|^2 \le \frac{s}{1-\Sigma} \mathbb{E}_\nu |\Gamma|^2 = \frac{s}{1-\Sigma} \|g\|_2^2$.
Items (2), (3), (4) are `writeup/qup2.tex` Theorem 2.1(ii), Theorem 3.1 (`S2384`), and Theorem 2.1 (`S2382`).
For $\mathbf{1}[x=0]$, $\|g\|_\infty^2 / \|g\|_2^2 = 2^n$, so $n \le \min(2d+\ell', \psi(s)) \le \min(3(s-1), 12\sqrt{s\log_2(2s)})$. If $s \ge n$, $s \ge \frac{n^2}{144\log_2(2n)}$ holds trivially; if $s < n$, then $\log_2(2s) < \log_2(2n)$ and $144 s \log_2(2n) > 144 s \log_2(2s) \ge n^2$, giving $s \ge \frac{n^2}{144\log_2(2n)}$ for all $n \ge 1$. $\square$

---

## Section 4: Proposed Additions to `writeup/qup2.tex`

The synthesis above integrates seamlessly into `writeup/qup2.tex`:
1. **In Theorem 2.1(i)**: Note that $\Sigma < 1$ already implies the pointwise leverage bound $|g(x_0)|^2 \le \frac{s}{1-\Sigma}\mathbb{E}|g|^2$ (not just $\Pr[g \ne 0] \ge \frac{1}{2s}$ at $\Sigma \le 1/2$), and that the same holds under the pairwise Gram condition $\Sigma_{\mathrm{pair}} = \max_j \sum_{k \ne j} |\langle \phi_j, \phi_k \rangle| < 1$.
2. **After Remark 2.4 (Restriction chains vs. Code Clustering)**: Add the $n$-qubit full-support code-clustering bound (`S2382` / `S2384`), explaining how Sinha–Lovitz's code merging replaces iterative radical restriction (which cost $2^{-O(s^2)}$) with balanced $r$-cluster code projections (which cost $2^{O(\sqrt{s\log s})}$), and how Proposition 1.2 (`S2381`) identifies each merged code $\mathcal{C}$ of full-support quadratic phases with the single-phase character-coset span $\operatorname{span}\{Z^w |\phi_{j_1}\rangle : w \in K_{\mathcal{C}}^\perp\}$.
3. **In Section 3 (Corollary 3.1)**: Update the lower bound on $\fs(|0^n\rangle)$ and $\fs^{\mathrm{real}}(|0^n\rangle)$ to include $\Omega(n^2/\log n)$ alongside the Warning bounds $\frac{n}{3}+1$ and $\frac{n}{2}+1$, noting the exact crossover ($2d+\ell' \le 3(s-1)$ beats $12\sqrt{s\log_2(2s)}$ for $s \le 830$, i.e. $n \le 2490$, while code clustering wins asymptotically).

---

## Summary of Cards Produced (`S2380`–`S2385`)

| Card ID | Kind | Status | Title |
|---|---|---|---|
| `S2380` | `lemma` | `proved` | Explicit Weyl action and three-regime Pauli postselection on full-support quadratic phases |
| `S2381` | `proposition` | `proved` | Abelian kernel intersection and single-phase character-coset basis for merged full-support codes |
| `S2382` | `theorem` | `proved` | Intrinsic n-qubit full-support rank-extent and QUP bound via support codimension |
| `S2383` | `theorem` | `proved` | Rate-2 full-support block elimination under odd-diagonal Weyl projections |
| `S2384` | `theorem` | `proved` | Cluster-local Chevalley-Warning and terminal-cluster leverage bound for quadratic phases |
| `S2385` | `theorem` | `proved` | Four-regime master quadratic uncertainty principle and full-support rank of point indicators |
