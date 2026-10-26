# Round 31 Route 02: Diagonal-Clifford Simultaneous Full-Support Reduction (`F = H^{\otimes n}D`) and Structural Consequences

**Agent:** 02 (Branch `argon`, Round 31)  
**Assigned ID Block:** `S2320`–`S2339` (used: `S2320`–`S2324`)  
**Status:** Complete — All main theorems unconditionally proved.

---

## Executive Summary

1. **Diagonal-Clifford Simultaneous Full-Support Reduction (`S2321`, `S2322`):**
   In Appendix B of Sinha–Lovitz (`literature/2610.06819v1.pdf`, Proposition B.1 and Theorem B.2, carded in [[S2320]]), a uniformly random **full** Clifford unitary $F \in \mathcal{C}_n$ is used to rotate any $k$ stabilizer states $|s_1\rangle, \dots, |s_k\rangle$ so that their computational support codimensions $t_i(F) = \mathrm{codim}(\mathrm{supp}(F|s_i\rangle))$ satisfy $\mathbb{E}_F[\sum_{i=1}^k 2^{t_i(F)}] = k \frac{2^{n+1}}{2^n + 1} < 2k$, hence $\sum_{i=1}^k 2^{t_i(F)} \le 2k - 1$ for some $F \in \mathcal{C}_n$.
   We prove a strictly stronger structural refinement ([[S2322]]): it suffices to take
   $$F = H^{\otimes n} D_B, \qquad D_B = \prod_{j=1}^n S_j^{B_{j,j}} \prod_{1 \le j < \ell \le n} CZ_{j,\ell}^{B_{j,\ell}},$$
   where $D_B$ is sampled uniformly from the finite family $\mathcal{Q}_n \cong \mathrm{Sym}_n(\mathbb{F}_2)$ of $2^{\binom{n+1}{2}}$ canonical diagonal Clifford quadratic-phase gates ($D_B|x\rangle = i^{x^T B x}|x\rangle$).
   Using the exact surjectivity of the symmetric matrix evaluation map $E_a : \mathrm{Sym}_n(\mathbb{F}_2) \to \mathbb{F}_2^n$, $B \mapsto Ba$, for every nonzero $a \in \mathbb{F}_2^n \setminus \{0\}$ ([[S2321]]), we prove that for any stabilizer state $|s\rangle$ of initial support codimension $t_0 = \mathrm{codim}(\mathrm{supp}(|s\rangle))$,
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n} D_B |s\rangle)}\big] = 2 - 2^{t_0 - n} < 2.$$
   Note that $2 - 2^{t_0 - n} \le 2 - 2^{-n} < \frac{2^{n+1}}{2^n + 1}$ for all $t_0 \ge 1$, so $H^{\otimes n} D_B$ achieves an even smaller expected full-support expansion cost than a Haar-random full Clifford $F \in \mathcal{C}_n$. By linearity of expectation over $k$ stabilizer states $|s_1\rangle, \dots, |s_k\rangle$,
   $$\mathbb{E}_B\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}\right] = 2k - 2^{-n}\sum_{i=1}^k 2^{t_{i,0}} < 2k,$$
   so there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ with $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$, embedding $H^{\otimes n} D_B \mathrm{span}\{|s_1\rangle, \dots, |s_k\rangle\}$ into the common span of $r \le 2k - 1$ **full-support** stabilizer states $D_1|+^n\rangle, \dots, D_r|+^n\rangle$. We also show that the single-qubit $S_j$ gates on the diagonal of $B$ are essential: restricting to $CZ$ gates alone ($B \in \mathrm{Alt}_n(\mathbb{F}_2)$) drops the rank of $B \mapsto Ba$ to $n-1$ and raises the expectation on $|+^n\rangle$ to $3 - 2^{1-n} > 2$ (and forces $2^t \ge 2$ deterministically for odd $n$).

2. **Walsh-Modulated Full-Support Rank Equivalence and Single-Flat Smith Reduction (`S2323`, `S2324`):**
   On the computational basis, $(H_u^{\otimes n} D_B \psi)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} i^{x^T B x} \psi(x)$ is the **unnormalized Walsh–Hadamard transform of a quadratic phase modulation of $\psi$**. Theorem [[S2322]] implies that the unrestricted stabilizer rank $\chi(\psi)$ and the full-support quadratic-phase rank $\chi_{\mathrm{fs}}$ are equivalent up to a factor of $2$:
   $$\frac{1}{2}\Big(\min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi) + 1\Big) \le \chi(\psi) \le \min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi).$$
   For any $R$-integral target $t \in R^{2^n}$ (such as a $0/1$ vector $t \in \{0,1\}^{2^n}$ or Dicke layer indicator $t = \mathbf{1}_{\Lambda_k}$) of stabilizer rank $\chi(t) = r$, the transformed vector $\tilde{t} = H_u^{\otimes n} D_B t \in \mathbb{Z}[i]^{2^n}$ lies in a **single-flat** stabilizer space $W_{\mathrm{fs}}$ on $\mathbb{F}_2^n$ of dimension $M_{\mathrm{fs}} \le 2r - 1$, so its $\varpi$-adic depth inside $W_{\mathrm{fs}}$ is bounded unconditionally by $(2r-1)\log_2(2r-1) - (2r-3)$ via [[S0420]] and conditionally on [[S2107]] by $2\lceil \log_2(2r-1) \rceil$. We give a complete analysis of the three structural consequences and barriers connecting this reduction to [[S2107]], [[S0685]], [[S1485]], `writeup/qup2.tex`, and Dicke states $\mathbf{1}_{\Lambda_k}$.

---

## 1. Proof of the Diagonal-Clifford Simultaneous Full-Support Reduction

### 1.1 Phase-Free Pauli Group and Symplectic Coordinates

Let $\mathcal{P}_n$ be the $n$-qubit Pauli group (including scalar phases $\{\pm 1, \pm i\}$), and let
$$\overline{\mathcal{P}}_n = \mathcal{P}_n / \{\pm I, \pm i I\} \cong \mathbb{F}_2^n \times \mathbb{F}_2^n$$
be its phase-free quotient. Each element of $\overline{\mathcal{P}}_n$ is uniquely written as $[a, b]$ with $a, b \in \mathbb{F}_2^n$, representing the phase-free class of the Weyl–Pauli operator
$$X^a Z^b := \bigotimes_{j=1}^n X_j^{a_j} Z_j^{b_j}.$$
Group multiplication in $\overline{\mathcal{P}}_n$ is vector addition $[a, b] \cdot [a', b'] = [a + a', b + b']$ over $\mathbb{F}_2$, and two Pauli representatives commute if and only if their symplectic inner product vanishes: $\omega([a, b], [a', b']) = a \cdot b' + b \cdot a' = 0 \pmod 2$.

Define the two standard Lagrangian subgroups of $\overline{\mathcal{P}}_n$:
$$\mathcal{Z}_n := \{[0, b] : b \in \mathbb{F}_2^n\}, \qquad \mathcal{X}_n := \{[a, 0] : a \in \mathbb{F}_2^n\}.$$
Since $H X_j H = Z_j$ and $H Z_j H = X_j$, conjugation by the $n$-fold Hadamard gate $H^{\otimes n}$ acts on $\overline{\mathcal{P}}_n$ by swapping the two coordinates:
$$\overline{H^{\otimes n} (X^a Z^b) H^{\otimes n}} = [b, a],$$
and in particular $H^{\otimes n} \mathcal{Z}_n H^{\otimes n} = \mathcal{X}_n$ and $H^{\otimes n} \mathcal{X}_n H^{\otimes n} = \mathcal{Z}_n$.

For any normalized $n$-qubit stabilizer state $|s\rangle \in (\mathbb{C}^2)^{\otimes n}$, let $H_s = \{P \in \mathcal{P}_n : P|s\rangle = |s\rangle\}$ be its signed stabilizer group and $S_0 = G_s = \{\overline{P} : P \in H_s\} \le \overline{\mathcal{P}}_n$ its phase-free stabilizer group, which is a maximal isotropic (Lagrangian) subgroup of order $|S_0| = 2^n$. By the standard stabilizer normal form (Sinha–Lovitz Lemma A.1, [[S0001]]), the computational support $\mathrm{supp}(|s\rangle) = \{x \in \mathbb{F}_2^n : \langle x | s \rangle \ne 0\}$ is an affine subspace $A \subseteq \mathbb{F}_2^n$ whose codimension $t_0 := \mathrm{codim}(\mathrm{supp}(|s\rangle)) = n - \dim A$ satisfies
$$2^{t_0} = |S_0 \cap \mathcal{Z}_n|.$$
Moreover, by Lemma A.1(ii), $|s\rangle$ can be written as a linear combination of $2^{t_0}$ full-support stabilizer states of the form $D' |+^n\rangle$ with $D'$ a diagonal Clifford unitary: writing $A = \{x \in \mathbb{F}_2^n : M x = b\}$ with $M \in \mathbb{F}_2^{t_0 \times n}$ of full row rank $t_0$, the projector $\Pi_A = \sum_{x \in A} |x\rangle\langle x|$ expands in the characters of $\mathbb{F}_2^n / \mathrm{dir}(A)$ as
$$\Pi_A = \prod_{j=1}^{t_0} \frac{I + (-1)^{b_j} Z^{u_j}}{2} = 2^{-t_0} \sum_{z \in \mathbb{F}_2^{t_0}} (-1)^{z \cdot b} Z^{M^T z},$$
where $u_1, \dots, u_{t_0}$ are the rows of $M$. Thus $|s\rangle = e^{i\theta} 2^{t_0/2} \Pi_A \tilde{D} |+^n\rangle = e^{i\theta} 2^{-t_0/2} \sum_{z \in \mathbb{F}_2^{t_0}} (-1)^{z \cdot b} (\tilde{D} Z^{M^T z}) |+^n\rangle$.

### 1.2 Action of Diagonal Cliffords and the Symmetric Matrix Evaluation Lemma

Let $\mathrm{Sym}_n(\mathbb{F}_2) = \{B \in \mathbb{F}_2^{n \times n} : B^T = B\}$ be the $\mathbb{F}_2$-vector space of symmetric $n \times n$ matrices over $\mathbb{F}_2$, of dimension $\binom{n+1}{2}$. For each $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, define the canonical diagonal Clifford unitary
$$D_B := \prod_{j=1}^n S_j^{B_{j,j}} \prod_{1 \le j < \ell \le n} CZ_{j,\ell}^{B_{j,\ell}},$$
where $S_j = \mathrm{diag}(1, i)$ on qubit $j$ and $CZ_{j,\ell} = \mathrm{diag}(1, 1, 1, -1)$ on qubits $j, \ell$. In the computational basis, viewing $x \in \{0, 1\}^n$ as a $\{0,1\}$-valued integer column vector, $D_B$ acts by the $\mathbb{Z}_4$-quadratic phase
$$D_B |x\rangle = i^{q_B(x)} |x\rangle, \qquad q_B(x) := \sum_{j=1}^n B_{j,j} x_j + 2 \sum_{1 \le j < \ell \le n} B_{j,\ell} x_j x_\ell \equiv x^T B x \pmod 4.$$
(Any general diagonal Clifford unitary $D \in \mathcal{D}_n$ differs from a unique $D_B$ only by a global phase and a Pauli $Z^u$ operator, which acts trivially on $\overline{\mathcal{P}}_n$ by conjugation; thus $D_B$ for $B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))$ has the exact same conjugation law on $\overline{\mathcal{P}}_n$ as a uniformly random $D \in \mathcal{D}_n$.)

**Lemma 1.1 (Conjugation of $\overline{\mathcal{P}}_n$ by $D_B$).** *For every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ and every $[a, b] \in \overline{\mathcal{P}}_n$,*
$$\overline{D_B (X^a Z^b) D_B^\dagger} = [a, b + B a].$$

*Proof.* Since $D_B$ is diagonal in the computational basis, it commutes with $Z^b$, so $D_B Z^b D_B^\dagger = Z^b$. For each standard basis vector $e_j \in \mathbb{F}_2^n$ ($1 \le j \le n$) and each $x \in \{0,1\}^n$, flipping bit $j$ sends $x_j \mapsto 1 - x_j$, so in $\mathbb{Z}/4\mathbb{Z}$:
$$q_B(x \oplus e_j) - q_B(x) \equiv B_{j,j}(1 - 2x_j) + 2 \sum_{\ell \ne j} B_{j,\ell} x_\ell \equiv B_{j,j} + 2 \sum_{\ell=1}^n B_{j,\ell} x_\ell \pmod 4.$$
Hence
$$D_B X_j D_B^\dagger |x\rangle = i^{q_B(x \oplus e_j) - q_B(x)} |x \oplus e_j\rangle = i^{B_{j,j}} (-1)^{(B e_j) \cdot x} X_j |x\rangle = i^{B_{j,j}} X_j Z^{B e_j} |x\rangle.$$
Passing to the phase-free quotient $\overline{\mathcal{P}}_n$ gives $\overline{D_B X_j D_B^\dagger} = [e_j, B e_j]$. Since conjugation by $D_B$ is a group homomorphism on $\overline{\mathcal{P}}_n$, for any $[a, b] = \prod_{j: a_j=1} [e_j, 0] \cdot [0, b]$ we have
$$\overline{D_B (X^a Z^b) D_B^\dagger} = \Big[\sum_j a_j e_j,\ b + \sum_j a_j B e_j\Big] = [a, b + B a]. \qquad \square$$

**Lemma 1.2 (Symmetric Matrix Evaluation Surjection, [[S2321]]).** *For every integer $n \ge 1$ and every nonzero vector $a \in \mathbb{F}_2^n \setminus \{0\}$, the $\mathbb{F}_2$-linear evaluation map*
$$E_a : \mathrm{Sym}_n(\mathbb{F}_2) \to \mathbb{F}_2^n, \qquad E_a(B) = B a,$$
*is surjective, with $\dim_{\mathbb{F}_2} \ker E_a = \binom{n+1}{2} - n = \binom{n}{2}$. Consequently, for a uniformly random symmetric matrix $B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))$ and any $b \in \mathbb{F}_2^n$,*
$$\Pr_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}[B a = b] = \begin{cases} 2^{-n} & \text{if } a \ne 0, \\ 1 & \text{if } a = 0 \text{ and } b = 0, \\ 0 & \text{if } a = 0 \text{ and } b \ne 0. \end{cases}$$

*Proof.* The map $E_a(B) = Ba$ is $\mathbb{F}_2$-linear in $B$. Since $a \ne 0$, we may fix an index $j \in \{1, \dots, n\}$ with $a_j = 1$. We show that every standard basis vector $e_\ell \in \mathbb{F}_2^n$ ($1 \le \ell \le n$) lies in $\mathrm{im}(E_a)$:
- For $\ell = j$, let $B^{(j,j)} := e_j e_j^T \in \mathrm{Sym}_n(\mathbb{F}_2)$ be the symmetric matrix with $1$ at entry $(j,j)$ and $0$ elsewhere. Then
  $$E_a(B^{(j,j)}) = (e_j e_j^T) a = a_j e_j = e_j.$$
- For $\ell \ne j$, let $B^{(j,\ell)} := e_j e_\ell^T + e_\ell e_j^T \in \mathrm{Sym}_n(\mathbb{F}_2)$ be the symmetric matrix with $1$ at entries $(j, \ell)$ and $(\ell, j)$ and $0$ elsewhere. Then
  $$E_a(B^{(j,\ell)}) = a_\ell e_j + a_j e_\ell = a_\ell e_j + e_\ell.$$
  By linearity,
  $$E_a\big(B^{(j,\ell)} + a_\ell B^{(j,j)}\big) = (a_\ell e_j + e_\ell) + a_\ell e_j = e_\ell.$$

Since $\{e_1, \dots, e_n\} \subseteq \mathrm{im}(E_a)$, $E_a$ is surjective onto $\mathbb{F}_2^n$. By the rank-nullity theorem, $\dim_{\mathbb{F}_2} \ker E_a = \dim_{\mathbb{F}_2} \mathrm{Sym}_n(\mathbb{F}_2) - n = \binom{n+1}{2} - n = \binom{n}{2}$, and every fibre $E_a^{-1}(b)$ ($b \in \mathbb{F}_2^n$) is an affine coset of $\ker E_a$ of size $2^{\binom{n}{2}} = 2^{-n} |\mathrm{Sym}_n(\mathbb{F}_2)|$. Hence $\Pr_B[Ba = b] = 2^{-n}$ whenever $a \ne 0$. When $a = 0$, $B a = 0$ for all $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, giving probability $1$ if $b = 0$ and $0$ if $b \ne 0$. $\square$

### 1.3 Proof of the Diagonal-Clifford Simultaneous Full-Support Reduction

**Theorem 1.3 (Diagonal-Clifford Simultaneous Full-Support Reduction, [[S2322]]).**
1. *Let $|s\rangle \in (\mathbb{C}^2)^{\otimes n}$ be any normalized stabilizer state whose computational support has codimension $t_0 = \mathrm{codim}(\mathrm{supp}(|s\rangle)) \in \{0, 1, \dots, n\}$. For a uniformly random symmetric matrix $B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))$ (or a uniformly random diagonal Clifford $D \in \mathcal{D}_n$), the computational support codimension $t(H^{\otimes n} D_B |s\rangle) = \mathrm{codim}(\mathrm{supp}(H^{\otimes n} D_B |s\rangle))$ satisfies*
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n} D_B |s\rangle)}\big] = 2 - 2^{t_0 - n} < 2.$$
2. *Let $V \subseteq (\mathbb{C}^2)^{\otimes n}$ be spanned by $k \ge 1$ normalized stabilizer states $|s_1\rangle, \dots, |s_k\rangle$ with initial support codimensions $t_{i,0} = \mathrm{codim}(\mathrm{supp}(|s_i\rangle))$. Then*
   $$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))}\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}\right] = 2k - 2^{-n} \sum_{i=1}^k 2^{t_{i,0}} \le 2k - k 2^{-n} < 2k,$$
   *where $t_i(H^{\otimes n} D_B) := \mathrm{codim}(\mathrm{supp}(H^{\otimes n} D_B |s_i\rangle))$. Consequently, there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$, and there exist $r \le \sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$ diagonal Cliffords $D_1, \dots, D_r \in \mathcal{D}_n$ such that*
   $$H^{\otimes n} D_B V \subseteq \mathrm{span}\{D_j |+^n\rangle : 1 \le j \le r\}.$$
3. *In particular, Theorem B.2 of Sinha–Lovitz ([[S2320]]) holds with $F = H^{\otimes n} D_B$: for any $|v\rangle \in V$, the diagonal operator $A_v = \sqrt{2^n} \mathrm{diag}((H^{\otimes n} D_B |v\rangle)_y)_{y \in \mathbb{F}_2^n} \in \mathrm{span}\{D_1, \dots, D_r\}$ has diagonal-Clifford rank at most $2k - 1$, Frobenius norm $\|A_v\|_F = \sqrt{2^n}\||v\rangle\|$, and satisfies $\Lambda_S(|v\rangle) \le \Lambda_C(A_v)$.*

*Proof.*
**(1)** Let $S_0 = G_s \le \overline{\mathcal{P}}_n$ be the phase-free stabilizer group of $|s\rangle$, so $|S_0| = 2^n$ and $|S_0 \cap \mathcal{Z}_n| = 2^{t_0}$.
For any $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, the phase-free stabilizer group of $H^{\otimes n} D_B |s\rangle$ is $H^{\otimes n} (D_B S_0 D_B^\dagger) H^{\otimes n}$. By Lemma A.1(iii) and $H^{\otimes n} \mathcal{Z}_n H^{\otimes n} = \mathcal{X}_n$, the support codimension $t(B) := t(H^{\otimes n} D_B |s\rangle)$ satisfies
$$2^{t(B)} = \big|H^{\otimes n} (D_B S_0 D_B^\dagger) H^{\otimes n} \cap \mathcal{Z}_n\big| = \big|D_B S_0 D_B^\dagger \cap \mathcal{X}_n\big|.$$
By Lemma 1.1, an element $[a, b] \in S_0$ maps under conjugation by $D_B$ to $[a, b + Ba]$, which lies in $\mathcal{X}_n = \{[x, 0] : x \in \mathbb{F}_2^n\}$ if and only if $b + Ba = 0 \iff Ba = b$. Thus
$$2^{t(B)} = \sum_{[a, b] \in S_0} \mathbf{1}[B a = b].$$
Taking expectations over $B \sim \mathrm{Unif}(\mathrm{Sym}_n(\mathbb{F}_2))$ and applying Lemma 1.2 term by term:
- The identity element $[0, 0] \in S_0 \cap \mathcal{Z}_n$ has $a = 0, b = 0$ and contributes $\Pr_B[B \cdot 0 = 0] = 1$.
- Each of the $2^{t_0} - 1$ non-identity elements $[0, b] \in (S_0 \cap \mathcal{Z}_n) \setminus \{[0, 0]\}$ has $a = 0, b \ne 0$ and contributes $\Pr_B[B \cdot 0 = b] = 0$.
- Each of the remaining $|S_0 \setminus \mathcal{Z}_n| = 2^n - 2^{t_0}$ elements $[a, b] \in S_0 \setminus \mathcal{Z}_n$ has $a \ne 0$ and contributes $\Pr_B[B a = b] = 2^{-n}$ by Lemma 1.2.

Summing over all $[a, b] \in S_0$ yields
$$\mathbb{E}_B\big[2^{t(H^{\otimes n} D_B |s\rangle)}\big] = 1 + (2^{t_0} - 1) \cdot 0 + (2^n - 2^{t_0}) 2^{-n} = 2 - 2^{t_0 - n} < 2.$$

**(2)** By linearity of expectation over $|s_1\rangle, \dots, |s_k\rangle$,
$$\mathbb{E}_B\left[\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}\right] = \sum_{i=1}^k \big(2 - 2^{t_{i,0} - n}\big) = 2k - 2^{-n} \sum_{i=1}^k 2^{t_{i,0}} \le 2k - k 2^{-n} < 2k.$$
Since $\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)}$ is an integer for every $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, there exists at least one $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ for which
$$\sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1.$$
Fix such a $B$. For each $i \in \{1, \dots, k\}$, Lemma A.1(ii) expands $H^{\otimes n} D_B |s_i\rangle$ as a linear combination of $2^{t_i(H^{\otimes n} D_B)}$ full-support stabilizer states of the form $D |+^n\rangle$ ($D \in \mathcal{D}_n$). Taking the union of these full-support states over $i = 1, \dots, k$ and removing duplicates gives $r \le \sum_{i=1}^k 2^{t_i(H^{\otimes n} D_B)} \le 2k - 1$ diagonal Cliffords $D_1, \dots, D_r \in \mathcal{D}_n$ whose full-support states $D_j |+^n\rangle$ span every $H^{\otimes n} D_B |s_i\rangle$, and hence contain $H^{\otimes n} D_B V$.

**(3)** The proof of Sinha–Lovitz Theorem B.2 applies verbatim with $F = H^{\otimes n} D_B$: if $H^{\otimes n} D_B |v\rangle = \sum_{j=1}^r a_j D_j |+^n\rangle$, then comparing amplitudes at $|y\rangle$ gives $A_v = \sqrt{2^n}\mathrm{diag}((H^{\otimes n} D_B |v\rangle)_y) = \sum_{j=1}^r a_j D_j$, so $\chi_C(A_v) \le r \le 2k - 1$ and $2^{-n}\|A_v\|_F^2 = \|H^{\otimes n} D_B |v\rangle\|^2 = \||v\rangle\|^2$. Conversely, any Clifford decomposition $A_v = \sum_j c_j C_j$ yields $|v\rangle = \sum_j c_j D_B^\dagger H^{\otimes n} C_j |+^n\rangle$, so $\Lambda_S(|v\rangle) \le \Lambda_C(A_v)$. $\square$

### 1.4 Remark: Why Single-Qubit $S$ Gates on the Diagonal of $B$ Are Essential

Suppose we restricted $D_B$ to $CZ$ gates only, i.e., $B \in \mathrm{Alt}_n(\mathbb{F}_2) = \{B \in \mathrm{Sym}_n(\mathbb{F}_2) : B_{j,j} = 0 \ \forall j\}$.
For any $a \in \mathbb{F}_2^n \setminus \{0\}$ and any $B \in \mathrm{Alt}_n(\mathbb{F}_2)$, we have $a^T B a = \sum_j B_{j,j} a_j^2 = 0 \pmod 2$, so the evaluation map $E_a^{\mathrm{alt}} : \mathrm{Alt}_n(\mathbb{F}_2) \to \mathbb{F}_2^n$ is **not surjective**: its image is the hyperplane $a^\perp = \{b \in \mathbb{F}_2^n : a \cdot b = 0\}$ of dimension $n - 1$.
Consequently, for $b \in a^\perp$, $\Pr_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}[Ba = b] = 2^{-(n-1)} = 2^{1-n}$ (twice as large as $2^{-n}$!).
In particular, on the state $|s\rangle = |+^n\rangle$ ($S_0 = \mathcal{X}_n$, where every $[a, 0] \in S_0$ has $b = 0 \in a^\perp$), restricting to $CZ$ gates gives
$$\mathbb{E}_{B \sim \mathrm{Unif}(\mathrm{Alt}_n(\mathbb{F}_2))}\big[2^{t(H^{\otimes n} D_B |+^n\rangle)}\big] = 1 + (2^n - 1) 2^{1-n} = 3 - 2^{1-n} > 2 \qquad (\forall n \ge 2),$$
and when $n$ is odd, every skew-symmetric matrix $B \in \mathrm{Alt}_n(\mathbb{F}_2)$ has even rank $\le n - 1$, so $2^{t(H^{\otimes n} D_B |+^n\rangle)} = |\ker B| \ge 2$ for **every** $CZ$ circuit $D_B$! Including the single-qubit $S_j$ gates makes the diagonal of $B$ free, restoring surjectivity of $B \mapsto Ba$ and reducing the expectation from $3 - 2^{1-n}$ to $2 - 2^{-n} < 2$ for all $n$.

---

## 2. Structural Consequences for `S2107` (L1), `S0685`, `S1485`, `qup2.tex`, and Dicke States

### 2.1 Walsh-Modulated Full-Support Rank Equivalence (`S2323`)

In the computational basis, for any function $\psi : \mathbb{F}_2^n \to \mathbb{C}$ and $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, the action of the unnormalized operator $H_u^{\otimes n} D_B = 2^{n/2} H^{\otimes n} D_B$ is
$$(H_u^{\otimes n} D_B \psi)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} i^{x^T B x} \psi(x) \qquad (y \in \mathbb{F}_2^n),$$
which is the **Walsh–Hadamard transform of the quadratic-phase modulation $x \mapsto i^{x^T B x} \psi(x)$**.

Let $\chi_{\mathrm{fs}}(f)$ denote the **full-support stabilizer rank** (called $\mathrm{fs}(f)$ in `writeup/qup2.tex` and full-support rank in [[S1485]]): the least integer $r \ge 0$ such that $f = \sum_{j=1}^r c_j \hat{s}_j$ where each $\hat{s}_j(y) = i^{a_j(y)}$ is a full-support stabilizer state on $\mathbb{F}_2^n$.

**Theorem 2.1 (Walsh-Modulated Full-Support Rank Equivalence, [[S2323]](1)).** *For every $n \ge 1$ and every $\psi : \mathbb{F}_2^n \to \mathbb{C}$,*
$$\frac{1}{2}\Big(\min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi) + 1\Big) \le \chi(\psi) \le \min_{B \in \mathrm{Sym}_n(\mathbb{F}_2)} \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi).$$

*Proof.* Set $k = \chi(\psi)$. By Theorem 1.3(2), there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $H_u^{\otimes n} D_B \psi \in \mathrm{span}\{D_1 |+^n\rangle, \dots, D_r |+^n\rangle\}$ with $r \le 2k - 1$. Since each $2^{n/2} D_j |+^n\rangle$ is a full-support stabilizer state on $\mathbb{F}_2^n$, we have $\min_B \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi) \le r \le 2k - 1$, proving the first inequality. Conversely, for any $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, since $D_B^\dagger H^{\otimes n}$ is a Clifford unitary, it maps any full-support stabilizer decomposition of $H_u^{\otimes n} D_B \psi$ of length $r$ to a stabilizer decomposition of $\psi$ of length $r$, giving $\chi(\psi) \le \chi_{\mathrm{fs}}(H_u^{\otimes n} D_B \psi)$. $\square$

### 2.2 Single-Flat Embedding and Consequences for `S2107` (L1) and `S0420`

Suppose $t \in R^{2^n}$ ($R = \mathbb{Z}[i]_{(\varpi)}$, $\varpi = 1+i$) is an $R$-integral target vector (for instance, a $0/1$ target $t \in \{0,1\}^{2^n}$ such as $t = \mathbf{1}_{\Lambda_k}$ or $\mathrm{MOD}_3$) with $\chi(t) = r$, and let $V = \mathrm{span}\{s_1, \dots, s_r\} \subseteq \mathbb{Q}(i)^{2^n}$ be a rank-attaining stabilizer-spanned subspace containing $t$.
By Theorem 1.3(2), there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $H_u^{\otimes n} D_B V$ is contained in a **single-flat** stabilizer-spanned subspace
$$W_{\mathrm{fs}} = \mathrm{span}\{\hat{s}_1, \dots, \hat{s}_{M_{\mathrm{fs}}}\} \subseteq \mathbb{Q}(i)^{2^n}, \qquad \hat{s}_j = \hat{\tau}_j \mathbf{1}_{\mathbb{F}_2^n}, \qquad M_{\mathrm{fs}} := \dim W_{\mathrm{fs}} \le 2r - 1.$$
Since $t \in R^{2^n}$ and the matrix of $H_u^{\otimes n} D_B$ has entries $(-1)^{y \cdot x} i^{x^T B x} \in \mu_4 \subseteq R$, the transformed target
$$\tilde{t} := H_u^{\otimes n} D_B t \in W_{\mathrm{fs}} \cap R^{2^n} = L_{W_{\mathrm{fs}}}$$
is an $R$-integral vector in the single-flat space $W_{\mathrm{fs}}$!

Applying our single-flat lattice theorems to $\tilde{t} \in L_{W_{\mathrm{fs}}}$ gives:
1. **Unconditional Single-Flat Smith Bound (via [[S0420]], carded in [[S2323]](2)):**
   By Proposition [[S0420]], the single-flat space $W_{\mathrm{fs}}$ of dimension $M_{\mathrm{fs}} \le 2r - 1$ satisfies
   $$e^{\min}(W_{\mathrm{fs}}, \tilde{t}) \le a_{\max}(W_{\mathrm{fs}}) \le v_\varpi(d_{M_{\mathrm{fs}}}(N')) \le M_{\mathrm{fs}} \log_2 M_{\mathrm{fs}} - (M_{\mathrm{fs}} - 2) \le (2r - 1)\log_2(2r - 1) - (2r - 3).$$
   Moreover, because [[S0420]] bounds the exponent of $L_{W_{\mathrm{fs}}} / L_{B_{\mathrm{fs}}}$ with respect to the **full-support** basis $B_{\mathrm{fs}} = \{\hat{s}_1, \dots, \hat{s}_{M_{\mathrm{fs}}}\}$ itself, $\tilde{t} = H_u^{\otimes n} D_B t$ unconditionally admits a decomposition into $M_{\mathrm{fs}} \le 2r - 1$ **full-support** stabilizer states with $\varpi$-adic depth at most $(2r - 1)\log_2(2r - 1) - (2r - 3)$!
2. **Conditional Single-Flat Log Law Bound (via [[S2107]]):**
   If the single-flat log law [[S2107]] holds at dimension $M_{\mathrm{fs}} \le 2r - 1$, then $a_{\max}(W_{\mathrm{fs}}) \le 2\lceil \log_2 M_{\mathrm{fs}} \rceil \le 2\lceil \log_2(2r - 1) \rceil$, so
   $$e^{\min}(W_{\mathrm{fs}}, H_u^{\otimes n} D_B t) \le 2\lceil \log_2(2r - 1) \rceil, \qquad \chi_R\big(\varpi^{2\lceil \log_2(2r - 1) \rceil} H_u^{\otimes n} D_B t\big) \le 2r - 1.$$

### 2.3 Careful Comparison: Why `S2107` on $H_u^{\otimes n} D_B t$ Does Not Trivially Collapse Multi-Flat Depth or Degree Barriers

It is essential to compare what [[S2107]] bounds on $W_{\mathrm{fs}}$ versus what happens when we map back to $t \in \{0,1\}^{2^n}$:

1. **Alphabet Expansion and Norm Scaling under $H_u^{\otimes n} D_B$:**
   For a $0/1$ vector $t \in \{0,1\}^{2^n}$ of support size $|t| = \|t\|_1 = |\mathrm{supp}(t)|$, $t$ takes values in the two-element alphabet $\{0, 1\}$. Under $H_u^{\otimes n} D_B$, the vector $\tilde{t}(y) = \sum_{x \in \mathrm{supp}(t)} (-1)^{y \cdot x} i^{x^T B x}$ takes values in $\mathbb{Z}[i]$ with
   $$\|\tilde{t}\|_\infty \le |t|, \qquad \|\tilde{t}\|_{\ell_2} = 2^{n/2}\sqrt{|t|}.$$
   Thus $\tilde{t}$ is no longer $\{0, 1\}$-valued: its entries are Gaussian integers of modulus up to $|t|$ (e.g., $\binom{n}{k}$ for $t = \mathbf{1}_{\Lambda_k}$).

2. **The $\varpi^{2n}$ Inversion Shift (`S0684` Hadamard Transport):**
   Suppose $\tilde{t} = H_u^{\otimes n} D_B t = \sum_{j=1}^{M_{\mathrm{fs}}} \tilde{c}_j \hat{s}_j$ with $v_\varpi(\tilde{c}_j) \ge -D$ (where $D \le 2\lceil \log_2(2r-1)\rceil$ under [[S2107]], or $D \le (2r-1)\log_2(2r-1)$ unconditionally). Since $(H_u^{\otimes n})^2 = 2^n I = \varpi^{2n} I$, inverting $H_u^{\otimes n} D_B$ gives
   $$t = 2^{-n} D_B^\dagger H_u^{\otimes n} \tilde{t} = \sum_{j=1}^{M_{\mathrm{fs}}} \tilde{c}_j 2^{-n} (D_B^\dagger H_u^{\otimes n} \hat{s}_j).$$
   For each full-support state $\hat{s}_j$, its inverse image $D_B^\dagger H_u^{\otimes n} \hat{s}_j$ is supported on an affine flat $\tilde{A}_j \subseteq \mathbb{F}_2^n$ of codimension $\tilde{t}_j = \mathrm{codim}(\tilde{A}_j)$ and has unnormalized Gauss-sum amplitude $2^{(n + \tilde{t}_j)/2} \zeta_j s'_j$ ($\zeta_j \in \mu_8$, $s'_j = \tau'_j \mathbf{1}_{\tilde{A}_j}$ unit-entry). Dividing by $2^n$ produces coefficients
   $$c'_j = \tilde{c}_j 2^{-(n - \tilde{t}_j)/2} \zeta_j, \qquad v_\varpi(c'_j) = v_\varpi(\tilde{c}_j) - (n - \tilde{t}_j) \ge -D - \dim \tilde{A}_j \ge -D - n.$$
   Thus, transporting a depth-$D$ decomposition from $W_{\mathrm{fs}}$ back to the computational basis loses $\dim \tilde{A}_j \le n$ in $\varpi$-adic valuation (matching the Hadamard transport bound $|a_{\max}(CV) - a_{\max}(V)| \le 2n$ of [[S0684]]). As shown in [[S0634]] and `attacks/round29-depth/04-depth-vs-qubits.md` Proposition 6.2, an additive $+n$ loss in $\varpi$-adic depth exceeds the $2$-adic closure lower bound $\frac{2}{k} T < n$ on Dicke layers $\mathbf{1}_{\Lambda_k}$.

3. **Why the Multilinear Degree Bound [[S1481]] Is Automatically Satisfied on $H_u^{\otimes n} D_B t$:**
   By [[S1481]], any full-support decomposition $g = \sum_{j=1}^M \tilde{c}_j \hat{s}_j$ of depth $D = \max(0, -\min_j v_\varpi(\tilde{c}_j))$ forces the multilinear coefficients $a_S(g) = [y^S] g(y)$ ($S \subseteq [n]$) on $\{0,1\}^n$ to obey
   $$v_\varpi(a_S(g)) \ge |S| - D.$$
   For $t \in \{0,1\}^{2^n}$ in the computational basis, $a_S(t) \equiv [x^S](t \bmod 2) \pmod 2$, so $v_\varpi(a_S(t)) = 0$ at $|S| = \deg_{\mathbb{F}_2}(t)$, forcing $D \ge \deg_{\mathbb{F}_2}(t)$ for any full-support decomposition of $t$ itself.
   However, for the transformed vector $\tilde{t}(y) = (H_u^{\otimes n} D_B t)(y) = \sum_{x \in \mathbb{F}_2^n} (-1)^{y \cdot x} i^{x^T B x} t(x)$, expanding $(-1)^{y \cdot x} = \prod_{\ell=1}^n (1 - 2 x_\ell y_\ell) = \sum_{S \subseteq [n]} (-2)^{|S|} x^S y^S$ yields the exact multilinear coefficient identity
   $$a_S(\tilde{t}) = [y^S](H_u^{\otimes n} D_B t)(y) = (-2)^{|S|} \sum_{x \supseteq S} i^{x^T B x} t(x).$$
   Because $v_\varpi((-2)^{|S|}) = 2|S|$ and $\sum_{x \supseteq S} i^{x^T B x} t(x) \in \mathbb{Z}[i]$ has $v_\varpi \ge 0$, every multilinear coefficient of $\tilde{t}$ automatically satisfies
   $$v_\varpi(a_S(\tilde{t})) \ge 2|S| \ge |S| \qquad (\forall S \subseteq [n]),$$
   even at $D = 0$! This explains algebraically why the unconditional full-support depth bound $D \le (2r-1)\log_2(2r-1)$ on $\tilde{t} = H_u^{\otimes n} D_B t$ (and the conditional bound $D \le 2\lceil\log_2(2r-1)\rceil$ under [[S2107]]) is completely consistent with $t$ having high $\mathbb{F}_2$-degree $\deg_{\mathbb{F}_2}(t) = \Omega(n)$.

4. **Comparison Between [[S2107]] and Full-Support Granularity [[S1485]]:**
   In [[S2107]], $a_{\max}(V)$ is the exponent of $L_V / L_S(V)$ where $L_S(V) = \sum_{s \in \Sigma(V)} R s$ ranges over **all** stabilizer states $s \in \Sigma(V)$ contained in $V$, **including** stabilizer states supported on proper affine subflats $A' \subsetneq A$ when $V$ is non-rigid. For example, in the pairs construction $\delta_0(x) = \prod_{i=1}^{n/2} \frac{1}{2}(1 + (-1)^{x_{2i-1} \vee x_{2i}})$ (`writeup/qup2.tex`), $\delta_0$ is a combination of $M = 2^{n/2}$ full-support real quadratic phases, so $\delta_0 \in \Sigma(V)$ is itself a point stabilizer state (supported on $\{0\}$) and has depth $0$ in $L_S(V)$, whereas by [[S1481]] every decomposition of $\delta_0$ into **full-support** stabilizer states has depth $D \ge \deg_{\mathbb{F}_2}(\delta_0) = n = 2\log_2 M$.
   By contrast, [[S1485]] requires a decomposition of $f \in \{0,1\}^{2^n}$ into **full-support** stabilizer states of depth $D \le C \log_2(r + 1)$, which by [[S1481]] immediately implies the exponential Quadratic Uncertainty Principle $\chi_{\mathrm{fs}}(\delta_0) \ge 2^{n/C} - 1$ (`writeup/qup2.tex`) and $\chi_{\mathrm{fs}}(\mathrm{MOD}_3) \ge 2^{(n-1)/C} - 1$ ([[S1482]]). On **rigid** single-flat spaces ([[S0120]], [[S0131]]), $\Sigma(V)$ contains no proper subflat states, so $L_S(V) = L_B$ and [[S2107]] coincides with the full-support depth bound.

5. **Comparison with Clifford Trivialisation [[S0685]]:**
   Conjecture [[S0685]] asks whether every stabilizer-spanned $V$ has a Clifford rotation $CV$ with $a_{\max}(CV) = 0$. Theorem 1.3 ([[S2322]]) proves unconditionally that the specific Clifford rotation $F = H^{\otimes n} D_B$ embeds $V$ into a **single-flat** stabilizer-spanned space $W_{\mathrm{fs}}$ on $\mathbb{F}_2^n$ at dimension cost $\dim W_{\mathrm{fs}} \le 2\dim V - 1$. In particular, all multi-flat sign-chain obstructions (such as the two-strand chains of [[S0663]] with $a_{\max}(V) = (M+2)/2$ that refuted the universal log law [[S0426]]) are eliminated after applying $H^{\otimes n} D_B$ and enlarging to $W_{\mathrm{fs}}$ of dimension at most $2M - 1$.

### 2.4 Walsh-Modulated Peak-to-Average, Support, and Fibre Uncertainty Bounds (`S2324`)

Combining Theorem 1.3 ([[S2322]]) with Sinha–Lovitz Theorem 4.7 / Theorem 5.2 / Corollary 5.4 and `writeup/qup2.tex` Theorem 2.1 / Lemma 2.2 yields unconditional analytic constraints on the Walsh-modulated spectrum $f_B(y) = (H_u^{\otimes n} D_B \psi)(y)$ of any rank-$r$ state $\psi$:

**Theorem 2.2 (Walsh-Modulated Uncertainty and Fibre Structure, [[S2324]]).** *Let $\psi : \mathbb{F}_2^n \to \mathbb{C}$ be any nonzero function with stabilizer rank $\chi(\psi) \le r$ ($r \ge 1$). Then there exists $B \in \mathrm{Sym}_n(\mathbb{F}_2)$ such that $f_B := H_u^{\otimes n} D_B \psi$ is a linear combination of $s \le 2r - 1$ full-support quadratic phases $i^{a_1(y)}, \dots, i^{a_s(y)}$ on $\mathbb{F}_2^n$, and satisfies:*
1. **(Peak-to-Average and Support Uncertainty via Sinha–Lovitz):** *With $\mathcal{B}(m) = 2^{12\sqrt{m \log_2(2m)}}$,*
   $$\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2 \le \mathcal{B}(2r - 1)\, 2^{-n} \sum_{y \in \mathbb{F}_2^n} |f_B(y)|^2 = \mathcal{B}(2r - 1) \|\psi\|_{\ell_2}^2,$$
   $$|\mathrm{supp}(f_B)| \ge \frac{2^n \|\psi\|_{\ell_2}^2}{\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2} \ge \frac{2^n}{\mathcal{B}(2r - 1)}.$$
   *In particular, for a normalized state $|\psi\rangle$, $\max_{y \in \mathbb{F}_2^n} |\langle y | H^{\otimes n} D_B | \psi \rangle|^2 \le 2^{-n} \mathcal{B}(2r - 1)$.*
2. **(Warning Fibre Partition via `writeup/qup2.tex`):** *Let $R(y) = (a_2(y) - a_1(y), \dots, a_s(y) - a_1(y)) \in \mathbb{Z}_4^{s-1}$ be the phase-difference map of the $s \le 2r - 1$ full-support phases, with bilinear-form rank $d = \dim_{\mathbb{F}_2}\mathrm{span}\{B_j - B_1\} \le s - 1$ and character-relation rank $\ell'$ ($2d + \ell' \le 3(s-1) \le 6r - 6$). Then on every nonempty fibre $F = R^{-1}(\alpha_0) \subseteq \mathbb{F}_2^n$, $f_B(y) = \Gamma(\alpha_0) i^{a_1(y)}$ has constant modulus $|f_B(y)| = |\Gamma(\alpha_0)|$, and by Warning's Second Theorem every nonempty fibre has size $|F| \ge 2^{n - 2d - \ell'}$. Moreover, if the relation bias $\Sigma = \sum_{a \in \mathbb{Z}_4^{s-1} \setminus \Lambda} 2^{-\mathrm{rk}(D_a)/2} \le \frac{1}{2}$, then $|\mathrm{supp}(f_B)| \ge \frac{2^n}{2(2r - 1)}$ and $\max_y |f_B(y)|^2 \le 2(2r - 1) \|\psi\|_{\ell_2}^2$.*

*Specialization to Dicke States $\psi = \mathbf{1}_{\Lambda_k}$:*
For $\psi = \mathbf{1}_{\Lambda_k}$ ($\|\mathbf{1}_{\Lambda_k}\|_{\ell_2}^2 = \binom{n}{k}$, $\|f_B\|_\infty \le \binom{n}{k}$), Theorem 2.2 shows that for some $B \in \mathrm{Sym}_n(\mathbb{F}_2)$, the exponential sum
$$f_B(y) = \sum_{x \in \Lambda_k} (-1)^{y \cdot x} i^{x^T B x}$$
is partitioned into fibres $F = R^{-1}(\alpha_0)$ of size $|F| \ge 2^{n - 2d - \ell'}$ on each of which the modulus $\big|\sum_{x \in \Lambda_k} (-1)^{y \cdot x} i^{x^T B x}\big|$ is **strictly constant** and the phase of $f_B(y)$ is a pure quadratic phase $i^{a_1(y)}$. Furthermore, if the $s \le 2r - 1$ full-support phases are in the low-bias regime $\Sigma \le \frac{1}{2}$, then $\max_{y \in \mathbb{F}_2^n} |f_B(y)|^2 \le (4r - 2) \binom{n}{k}$; thus any choice of $y \in \mathbb{F}_2^n$ on which $|f_B(y)|^2 \gg r \binom{n}{k}$ forces $\Sigma > \frac{1}{2}$ (high analytic rank/clustering of the quadratic forms $B_j - B_1$), directly linking the Walsh-modulated correlation of $\mathbf{1}_{\Lambda_k}$ to the $\Sigma$-bias clustering dichotomy explored by Agent 05.

---

## 3. Proposed Ledger Cards (`attacks/round31-argon/cards-02/`)

| Card ID | Kind | Status | Priority | Title |
|---|---|---|---|---|
| `S2320` | `theorem` | `proved` | `high` | Sinha-Lovitz simultaneous full-support reduction and operator-to-state extent bound |
| `S2321` | `lemma` | `proved` | `normal` | Symmetric F2-matrix evaluation map B -> Ba is surjective for every nonzero vector a |
| `S2322` | `theorem` | `proved` | `high` | Diagonal-Clifford simultaneous full-support reduction F = H^(x n) D with E_D[2^t] = 2 - 2^(t_0 - n) |
| `S2323` | `theorem` | `proved` | `high` | Walsh-modulated full-support rank equivalence and single-flat Smith depth bound on H_u^(x n) D t |
| `S2324` | `proposition` | `proved` | `normal` | Walsh-modulated peak-to-average, support, and Warning fibre bounds on H_u^(x n) D psi |
