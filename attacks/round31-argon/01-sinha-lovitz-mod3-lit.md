# Round 31 — Route 01: Sinha–Lovitz Integration, Unconditional $\mathrm{MOD}_3$ $\Omega(n^2/\log n)$ Lower Bounds, and `LITERATURE.md` / `qup2.tex` Synthesis

**Agent**: 01  
**Branch**: `argon` (Round 31)  
**ID Block**: `S2300`–`S2319` (used: `S2300`–`S2306`)  
**Date**: 2026-10-22  

---

## 0. Executive Summary

Sinha and Lovitz (*"Improved bounds on stabilizer extent and Clifford rank"*, `arXiv:2610.06819v1`, 5 Oct 2026; `literature/2610.06819v1.pdf`) prove two foundational subexponential rank-to-norm inequalities:
1. **Stabilizer Rank–Extent Bound (Theorem 1.1 / Theorem 3.5 / Corollary 3.6, carded as `S2300`–`S2301`)**: For every $n\ge 1$, $k\ge 1$, and $n$-qubit vector $|v\rangle$ with $\chi(|v\rangle)\le k$,
   $$\xi(|v\rangle) = \Lambda_S(|v\rangle)^2 \le (2k)^{4r}\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr)\||v\rangle\|^2 \le 2^{12\sqrt{k\log_2(2k)}}\||v\rangle\|^2.$$
   This improves Kalra–Sinha's Barnes–Wall lattice bound $\xi(|v\rangle)\le 2^{O(k\log(k+1))}\||v\rangle\|^2$ (`arXiv:2503.04101`) and Dutt's simultaneous bound $\xi(|v\rangle)\le 2^{O(k)}\||v\rangle\|^2$ (`arXiv:2610.03658`) by a square-root factor in the exponent. Crucially, the decomposition achieving this bound replaces clusters of the original stabilizer states with orthonormal stabilizer bases of containing stabilizer codes.
2. **Clifford Rank–Coefficient Norm Bound (Theorem 1.2 / Theorem 4.7 / Corollary 4.9, carded as `S2302`)**: For every $n$-qubit operator $A$ with Clifford rank $\chi_C(A)\le k$,
   $$\Lambda_C(A)^2 \le (2k)^{4r}\frac{4^{\lfloor k/r\rfloor+1}-1}{3}\,2^{-n}\|A\|_F^2 \le 2^{12\sqrt{k\log_2(2k)}}\,2^{-n}\|A\|_F^2,$$
   proved by tracking the *entanglement deficit* $a(|s\rangle) = n - \log_2\mathrm{SR}(|s\rangle)$ across the $n:n$ Choi cut under Pauli postselection (which increases the deficit by at most $1$ per elimination step).

These two theorems have immediate major consequences across the ledger and `writeup/qup2.tex`:
- **Resolution of the Mehraban–Tahmasbi Quantitative Rank–Fidelity Conjecture (`S2305`)**: For any normalized state $|\phi\rangle$ with $\chi_\delta(|\phi\rangle)\le k$ ($0\le\delta<1$), the capture of $|\phi\rangle$ by any $k$-stabilizer span $V$ satisfies $\|P_V|\phi\rangle\|^2 \le \mathcal{S}(k)F_S(|\phi\rangle)$, so $F_S(|\phi\rangle) \ge (1-\delta^2)2^{-12\sqrt{k\log_2(2k)}}$. At $\delta=0$, this resolves and strengthens the quantitative conjecture $F_S(|\psi\rangle)\ge 2^{-k}/C$ of Mehraban–Tahmasbi (`arXiv:2410.24202`, STOC 2025), and yields $\chi_\delta(|\phi\rangle^{\otimes n}) = \Omega_{\phi,\delta}(n^2/\log n)$ for every fixed non-stabilizer one-qubit state $|\phi\rangle$ and every $0\le\delta<1$.
- **Unconditional $\Omega(n^2/\log n)$ Exact and Approximate Stabilizer Rank of $\mathrm{MOD}_3$ and its Fourier Transform (`S2304`)**: Combining our Round 30 exponential extent bound $\xi(\hat t^{(n)}_{3,j}) \ge \delta_j(8-4\sqrt3)^n$ (`S1701`, `S1702`) with `S2301` and `S2305` proves **unconditionally** that for all $j\in\{0,1,2\}$,
  $$\chi(t^{(n)}_{3,j}) = \chi(\hat t^{(n)}_{3,j}) = \chi(H^{\otimes n}\hat t^{(n)}_{3,j}) = \Omega\left(\frac{n^2}{\log n}\right),$$
  and that for every $0\le\delta<\sqrt{1-\delta_j}$ (the sharp threshold $\to\sqrt{2/3}$, since $\chi_\delta(\hat t^{(n)}_{3,j})=1$ for $\delta\ge\sqrt{1-\delta_j}$ via $|+\rangle^{\otimes n}$),
  $$\chi_\delta(\hat t^{(n)}_{3,j}) = \chi_\delta(H^{\otimes n}\hat t^{(n)}_{3,j}) = \Omega_\delta\left(\frac{n^2}{\log n}\right).$$
- **Subexponential Quadratic Uncertainty Principle and $\Omega(n^2/\log n)$ Full-Support / Quadratic-Phase Sparsity of $\mathrm{AND}_n$ (`S2303`, `writeup/qup2.tex`)**: Lifting any linear combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ $\mathbb{Z}_4$-quadratic phases (full-support stabilizer amplitudes, including real quadratic phases $(-1)^{q_j(x)}$) to the diagonal operator $D_g = \mathrm{diag}(g(x))$ of Clifford rank $\le s$ yields
  $$\max_{x_0\in\mathbb F_2^n}|g(x_0)|^2 \le 2^{12\sqrt{s\log_2(2s)}}\,\mathbb E_x|g(x)|^2 \quad\text{and}\quad \Pr_x[g(x)\ne 0] \ge 2^{-12\sqrt{s\log_2(2s)}}.$$
  This improves the worst-case bound $2^{2d+\ell'}\le 2^{3(s-1)}$ of `writeup/qup2.tex` Theorem 2.1(ii) whenever $2d+\ell' \gg \sqrt{s\log s}$, and upgrades the lower bounds on both $\mathrm{fs}(|0^n\rangle)$ and $Q(n) = R_2(\mathrm{AND}_n) = \mathrm{fs}^{\mathrm{real}}(|0^n\rangle)$ from linear ($\frac{n}{3}+1$ and $\frac{n}{2}+1$, Williams CCC 2018) to $\Omega(n^2/\log n)$.

---

## 1. Code Merging and the State Clustering Dichotomy (`S2300`)

Let $\mathcal{P}_n$ be the $n$-qubit Pauli group and $\overline{\mathcal{P}}_n = \mathcal{P}_n/\{\pm I,\pm iI\} \cong \mathbb{F}_2^{2n}$ its phase-free quotient. A *stabilizer code* $\mathcal{C}\subseteq(\mathbb{C}^2)^{\otimes n}$ is the common $+1$ eigenspace of an abelian group $H_{\mathcal{C}}\le\mathcal{P}_n$ of signed Hermitian Paulis not containing $-I$ (taken maximal, i.e., canonical: all signed Paulis acting as $+I$ on $\mathcal{C}$). Its orthogonal projector and dimension are
$$P_{\mathcal{C}} = \frac{1}{|H_{\mathcal{C}}|}\sum_{g\in H_{\mathcal{C}}} g, \qquad \dim\mathcal{C} = \frac{2^n}{|H_{\mathcal{C}}|}.$$

### Lemma 1.1 (Code dimension bound; Sinha–Lovitz Lemma 3.1)
*If $\mathcal{C}\subseteq(\mathbb{C}^2)^{\otimes n}$ is a stabilizer code of dimension $d$, then every $|v\rangle\in\mathcal{C}$ satisfies*
$$\xi(|v\rangle) = \Lambda_S(|v\rangle)^2 \le d\,\||v\rangle\|^2.$$

*Proof.* Let $H_{\mathcal{C}}$ have $n-\ell$ independent generators where $d = 2^\ell$. Extend these generators by $\ell$ independent commuting Hermitian Paulis $g_1,\dots,g_\ell$ to a maximal commuting subgroup of $\mathcal{P}_n$. The $2^\ell = d$ joint eigenspaces of $(g_1,\dots,g_\ell)$ inside $\mathcal{C}$ (fixing the $+1$ eigenvalues on $H_{\mathcal{C}}$ and choosing all $\pm 1$ signs on $g_1,\dots,g_\ell$) are one-dimensional stabilizer codes spanned by orthonormal stabilizer states $|u_1\rangle,\dots,|u_d\rangle$. Expanding $|v\rangle = \sum_{j=1}^d b_j|u_j\rangle$ gives $\sum_{j=1}^d |b_j|^2 = \||v\rangle\|^2$, so by Cauchy–Schwarz,
$$\Lambda_S(|v\rangle) \le \sum_{j=1}^d |b_j| \le \sqrt{d}\left(\sum_{j=1}^d |b_j|^2\right)^{1/2} = \sqrt{d}\,\||v\rangle\|. \qquad \square$$

### Lemma 1.2 (Code merging; Sinha–Lovitz Lemma 3.2)
*Let $\mathcal{C}_1,\mathcal{C}_2\subseteq(\mathbb{C}^2)^{\otimes n}$ be stabilizer codes of dimensions $d_1,d_2$ with orthogonal projectors $P_1,P_2$. If $\|P_1P_2\|_{\mathrm{op}} = \eta > 0$, then the common $+1$ eigenspace $\mathcal{C}$ of $H = H_1\cap H_2$ ($H_i$ the canonical signed stabilizer group of $\mathcal{C}_i$) is a stabilizer code containing $\mathcal{C}_1\cup\mathcal{C}_2$ with*
$$\dim\mathcal{C} = \frac{d_1d_2}{\mathrm{Tr}(P_1P_2)} \le \frac{d_1d_2}{\eta^2}.$$

*Proof.* Every vector in $\mathcal{C}_1$ or $\mathcal{C}_2$ is fixed by $H = H_1\cap H_2$, so $\mathcal{C}_1\cup\mathcal{C}_2\subseteq\mathcal{C}$. Expanding $P_1$ and $P_2$ gives
$$\mathrm{Tr}(P_1P_2) = \frac{1}{|H_1||H_2|}\sum_{g\in H_1}\sum_{h\in H_2}\mathrm{Tr}(gh).$$
For signed Paulis $g\in H_1$ and $h\in H_2$, $\mathrm{Tr}(gh)\ne 0$ iff $g = \pm h$. The case $g = -h$ is impossible because $\mathcal{C}_1$ and $\mathcal{C}_2$ would then lie in the $+1$ and $-1$ eigenspaces of $g$, forcing $P_1P_2 = 0$ and contradicting $\|P_1P_2\|_{\mathrm{op}} = \eta > 0$. Thus only $g = h \in H_1\cap H_2 = H$ contributes $\mathrm{Tr}(I_{2^n}) = 2^n$, yielding
$$\mathrm{Tr}(P_1P_2) = \frac{2^n|H|}{|H_1||H_2|} = \frac{d_1d_2}{\dim\mathcal{C}},$$
since $d_i = 2^n/|H_i|$ and $\dim\mathcal{C} = 2^n/|H|$. Finally, since $P_1,P_2$ are orthogonal projectors,
$$\mathrm{Tr}(P_1P_2) = \mathrm{Tr}(P_2P_1^2P_2) = \|P_1P_2\|_F^2 \ge \|P_1P_2\|_{\mathrm{op}}^2 = \eta^2,$$
so $\dim\mathcal{C} = d_1d_2/\mathrm{Tr}(P_1P_2) \le d_1d_2/\eta^2$. $\square$

### Lemma 1.3 (State clustering dichotomy; Sinha–Lovitz Lemma 3.3)
*Fix $K\ge 2$ and an integer $2\le r\le K$, and set $D = (2K)^{4r}$. If $|v\rangle = \sum_{i=1}^t c_i|s_i\rangle$ is a linear combination of $t\le K$ normalized stabilizer states, then either:*
1. *there is a stabilizer code $\mathcal{C}$ of dimension at most $(2K)^{4r-6}\le D$ containing at least $r$ of the states $|s_i\rangle$, or*
2. *$\xi(|v\rangle) = \Lambda_S(|v\rangle)^2 \le 2K(2K)^{2(r-2)}\||v\rangle\|^2 \le D\||v\rangle\|^2$.*

*Proof.* Maintain a partition of $\{1,\dots,t\}$ into clusters $I_j$, each equipped with a stabilizer code $\mathcal{C}_j$ (projector $P_j$, dimension $d_j$) containing $\{|s_i\rangle : i\in I_j\}$. Initialize with singleton clusters $I_i = \{i\}$, $\mathcal{C}_i = \mathbb{C}|s_i\rangle$, $d_i = 1$. Whenever two current clusters satisfy $\|P_iP_j\|_{\mathrm{op}} \ge (2K)^{-1}$, merge $I_i\cup I_j$ and replace $(\mathcal{C}_i,\mathcal{C}_j)$ by the merged code $\mathcal{C}$ of Lemma 1.2 with $\eta = \|P_iP_j\|_{\mathrm{op}}\ge (2K)^{-1}$, which has dimension at most $(2K)^2 d_id_j$. By induction on cluster size $q = |I_j|$, every cluster of size $q$ maintains
$$d_j \le (2K)^{2(q-1)},$$
since $q=1$ has $d_j=1=(2K)^0$ and merging sizes $q_1,q_2$ gives $(2K)^2(2K)^{2(q_1-1)}(2K)^{2(q_2-1)} = (2K)^{2(q_1+q_2-1)}$.

Stop as soon as a cluster reaches size $\ge r$. Since both merged clusters had size $\le r-1$, the new cluster has size $\le 2r-2$ and dimension at most $(2K)^{2(2r-3)} = (2K)^{4r-6} \le D$, giving (1).

If no cluster ever reaches size $r$, the process terminates with $h\le t\le K$ clusters $I_1,\dots,I_h$ of sizes $\le r-1$, so $d_j \le (2K)^{2(r-2)}$ and $\|P_iP_j\|_{\mathrm{op}} < (2K)^{-1}$ for all $i\ne j$. Put $|v_j\rangle = \sum_{i\in I_j} c_i|s_i\rangle \in \mathcal{C}_j$, so $|v\rangle = \sum_{j=1}^h |v_j\rangle$ and $|\langle v_i,v_j\rangle| = |\langle v_i,P_iP_jv_j\rangle| \le (2K)^{-1}\||v_i\rangle\|\||v_j\rangle\|$ for $i\ne j$. Writing $x_j = \||v_j\rangle\|$ and using $2x_ix_j \le x_i^2+x_j^2$,
$$\||v\rangle\|^2 \ge \sum_{j=1}^h x_j^2 - \frac{1}{K}\sum_{i<j} x_ix_j \ge \left(1 - \frac{h-1}{2K}\right)\sum_{j=1}^h x_j^2 \ge \frac{1}{2}\sum_{j=1}^h x_j^2.$$
Applying Lemma 1.1 to each $|v_j\rangle\in\mathcal{C}_j$ and Cauchy–Schwarz across clusters yields
$$\Lambda_S(|v\rangle)^2 \le \left(\sum_{j=1}^h \sqrt{d_j}\||v_j\rangle\|\right)^2 \le \left(\sum_{j=1}^h d_j\right)\left(\sum_{j=1}^h x_j^2\right) \le K(2K)^{2(r-2)}\cdot 2\||v\rangle\|^2 = (2K)^{2r-3}\||v\rangle\|^2 \le D\||v\rangle\|^2. \qquad \square$$

---

## 2. Pauli Block Elimination and the State Rank–Extent Theorem (`S2301`)

### Lemma 2.1 (State block elimination; Sinha–Lovitz Lemma 3.4)
*Suppose a stabilizer code $\mathcal{C}$ of dimension at most $D$ contains at least $r$ stabilizer states in a $t$-term stabilizer decomposition of $|v\rangle$. Suppose every vector $|w\rangle$ expressible as a combination of at most $t-r$ stabilizer states satisfies $\Lambda_S(|w\rangle)^2 \le b\||w\rangle\|^2$. Then*
$$\Lambda_S(|v\rangle)^2 \le (D + 2b)\||v\rangle\|^2.$$

*Proof.* Let $H$ be the canonical signed stabilizer group of $\mathcal{C}$, $P = \mathbb{E}_{g\in H}[g]$ the code projector, and $Q_g = (I-g)/2$ for $g\in H$. Every stabilizer state $|s_i\rangle\in\mathcal{C}$ is fixed by $g\in H$, so $Q_g|s_i\rangle = 0$. For the remaining $\le t-r$ stabilizer states in the decomposition of $|v\rangle$, Pauli postselection $Q_g|s_j\rangle$ is either $0$ or a scalar multiple of a stabilizer state. Hence $Q_g|v\rangle$ is a combination of at most $t-r$ stabilizer states, so $\Lambda_S(Q_g|v\rangle) \le \sqrt{b}\|Q_g|v\rangle\|$ by hypothesis. Since $\mathbb{E}_{g\in H}[Q_g] = (I-P)/2$ and $Q_g^2 = Q_g$, we have
$$|v\rangle = P|v\rangle + 2\mathbb{E}_{g\in H}[Q_g|v\rangle], \qquad \mathbb{E}_{g\in H}\|Q_g|v\rangle\|^2 = \langle v,\mathbb{E}_g[Q_g]v\rangle = \frac{1}{2}\|(I-P)|v\rangle\|^2.$$
By Lemma 1.1 on $P|v\rangle\in\mathcal{C}$, the triangle inequality for $\Lambda_S$, and Jensen's inequality $\mathbb{E}_g\|Q_g|v\rangle\| \le (\mathbb{E}_g\|Q_g|v\rangle\|^2)^{1/2}$,
$$\Lambda_S(|v\rangle) \le \sqrt{D}\|P|v\rangle\| + 2\sqrt{b}\,\mathbb{E}_{g\in H}\|Q_g|v\rangle\| \le \sqrt{D}\|P|v\rangle\| + \sqrt{2b}\|(I-P)|v\rangle\| \le \sqrt{D+2b}\,\||v\rangle\|,$$
where the final step is Cauchy–Schwarz with $\|P|v\rangle\|^2 + \|(I-P)|v\rangle\|^2 = \||v\rangle\|^2$. $\square$

### Theorem 2.2 (Finite and uniform stabilizer rank–extent bounds; Sinha–Lovitz Theorem 3.5 & Corollary 3.6)
*If $\chi(|v\rangle)\le k$, then for every $k\ge 2$ and integer $2\le r\le k$,*
$$\xi(|v\rangle) \le (2k)^{4r}\bigl(2^{\lfloor k/r\rfloor+1}-1\bigr)\||v\rangle\|^2,$$
*and for all $k\ge 1$, $\xi(|v\rangle)\le (2^k-1)\||v\rangle\|^2$. In particular, with $\mathcal{S}(0)=0$ and $\mathcal{S}(k) = 2^{12\sqrt{k\log_2(2k)}}$ for $k\ge 1$,*
$$\xi(|v\rangle) \le \mathcal{S}(k)\||v\rangle\|^2.$$

*Proof.* Fix $K=k$, $2\le r\le k$, and $D=(2k)^{4r}$. Define $b_t = D\sum_{j=0}^{\lfloor t/r\rfloor} 2^j = D(2^{\lfloor t/r\rfloor+1}-1)$ for $0\le t\le k$, which satisfies $b_t = D$ for $t<r$ and $b_t = D + 2b_{t-r}$ for $t\ge r$. By induction on $t\le k$, every vector $|v\rangle$ with at most $t$ stabilizer summands obeys $\Lambda_S(|v\rangle)^2 \le b_t\||v\rangle\|^2$: for $t<r$ the first alternative of Lemma 1.3 is impossible, giving $\Lambda_S(|v\rangle)^2 \le D\||v\rangle\|^2 = b_t\||v\rangle\|^2$; for $t\ge r$, Lemma 1.3 either gives $\Lambda_S(|v\rangle)^2 \le D\||v\rangle\|^2 \le b_t\||v\rangle\|^2$ or produces a code of dimension $\le D$ containing $\ge r$ states, in which case Lemma 2.1 and the induction hypothesis give $(D+2b_{t-r})\||v\rangle\|^2 = b_t\||v\rangle\|^2$. Taking $t=k$ gives the first bound. Eliminating one state at a time ($D=1$, $r=1$) gives $c_0=0$, $c_t = 1 + 2c_{t-1} = 2^t-1$.

For the uniform bound $\mathcal{S}(k)$, set $L = \log_2(2k)\ge 1$. If $k\le 8L$, then $2^k-1 < 2^k \le 2^{12\sqrt{kL}}$ since $k \le \sqrt{8}\sqrt{kL} < 12\sqrt{kL}$. If $k > 8L$, take $r = \lceil\sqrt{k/(2L)}\rceil \in [2,k]$; then
$$\log_2\bigl((2k)^{4r}(2^{\lfloor k/r\rfloor+1}-1)\bigr) \le 4rL + \frac{k}{r} + 1 \le 4\left(\sqrt{\frac{k}{2L}}+1\right)L + \sqrt{2kL} + 1 = 3\sqrt{2}\sqrt{kL} + 4L + 1 \le 12\sqrt{kL}. \qquad \square$$

---

## 3. Clifford Rank–Coefficient Norm Bound via Entanglement Deficit (`S2302`)

For $A\in M_{2^n}(\mathbb{C})$, let $|A\rangle\rangle = (A\otimes I)|\Phi_{2^n}\rangle$ where $|\Phi_{2^n}\rangle = 2^{-n/2}\sum_{x\in\mathbb F_2^n}|x,x\rangle$, so $\||A\rangle\rangle\|^2 = 2^{-n}\|A\|_F^2$. Let $\mathcal{M}_n\subseteq\mathrm{Stab}_{2n}$ be the $2n$-qubit stabilizer states maximally entangled across the balanced $n:n$ cut; by the bipartite stabilizer normal form, $\mathcal{M}_n = \{|C\rangle\rangle : C\in\mathrm{Cliff}_n\}$, so $\Lambda_C(A) = \Lambda_{\mathcal{M}}(|A\rangle\rangle)$.

For any normalized $2n$-qubit stabilizer state $|s\rangle$, define its *entanglement deficit* across the $n:n$ cut by
$$a(|s\rangle) = n - \log_2\mathrm{SR}(|s\rangle) = \log_2|G_s\cap\overline{\mathcal{P}}_A| \in \{0,1,\dots,n\}.$$
1. **Deficit expansion (Sinha–Lovitz Lemma 4.2)**: Up to local Cliffords across the $n:n$ cut, $|s\rangle \sim |\Phi_2\rangle^{\otimes(n-a)}\otimes|00\rangle^{\otimes a}$ with $a = a(|s\rangle)$. Expanding each $|00\rangle = (|\Phi^+\rangle+|\Phi^-\rangle)/\sqrt2$ writes $|s\rangle$ as a linear combination of $2^a$ states in $\mathcal{M}_n$ with coefficients $2^{-a/2}$, so $\Lambda_{\mathcal{M}}(|s\rangle) \le 2^{a/2}$.
2. **Deficit under Pauli postselection (Sinha–Lovitz Lemma 4.3 / [DJJ+26, Lemma 3.4])**: For $Q = (I-g)/2$ ($g\in\mathcal{P}_{2n}$ signed Hermitian Pauli) with $Q|s\rangle\ne 0$, $a(Q|s\rangle/\|Q|s\rangle\|) \le a(|s\rangle)+1$.
3. **Low-deficit code basis (Sinha–Lovitz Lemma 4.4)**: If a stabilizer code $\mathcal{C}\subseteq(\mathbb{C}^2)^{\otimes 2n}$ of dimension $d = 2^\ell$ contains a stabilizer state $|s\rangle$ with $a(|s\rangle)\le a$, choose a Clifford $F$ mapping $H_{\mathcal{C}}$ to $\langle Z_1,\dots,Z_{2n-\ell}\rangle$ and $H_s$ to $\langle Z_1,\dots,Z_{2n}\rangle$. Then $|u_y\rangle = F^\dagger|0^{2n-\ell},y\rangle = (F^\dagger(I\otimes X^y)F)|s\rangle$ ($y\in\mathbb{F}_2^\ell$) is an orthonormal stabilizer basis of $\mathcal{C}$. Since $F^\dagger(I\otimes X^y)F\in\mathcal{P}_{2n}$ is a tensor product of single-qubit Paulis across the $n:n$ cut, it preserves Schmidt rank, so $a(|u_y\rangle) = a(|s\rangle)\le a$ for every $y$. By Cauchy–Schwarz and Lemma 4.2, every $|v\rangle\in\mathcal{C}$ satisfies $\Lambda_{\mathcal{M}}(|v\rangle)^2 \le 2^a d\||v\rangle\|^2$.
4. **Weighted clustering and block recurrence (Sinha–Lovitz Lemmas 4.5 & 4.6)**: Running Lemma 1.3 on a combination $|v\rangle = \sum_{i=1}^t c_i|s_i\rangle$ ($t\le K$) of states with $a(|s_i\rangle)\le a$ either gives $\Lambda_{\mathcal{M}}(|v\rangle)^2 \le 2^a D\||v\rangle\|^2$ (since each cluster code contains at least one original $|s_i\rangle$ of deficit $\le a$) or produces a code $\mathcal{C}$ of dimension $\le D$ containing $\ge r$ states. In the latter case, for each $g\in H_{\mathcal{C}}$, $Q_g|v\rangle$ is a combination of $\le t-r$ stabilizer states of deficit $\le a+1$, so if $\Lambda_{\mathcal{M}}(|w\rangle)^2 \le 2^{a+1}b\||w\rangle\|^2$ for all such combinations, then
   $$\Lambda_{\mathcal{M}}(|v\rangle) \le 2^{a/2}\sqrt{D}\|P|v\rangle\| + 2\sqrt{2^{a+1}b}\,\mathbb{E}_{g\in H_{\mathcal{C}}}\|Q_g|v\rangle\| \le 2^{a/2}\bigl(\sqrt{D}\|P|v\rangle\| + 2\sqrt{b}\|(I-P)|v\rangle\|\bigr) \le 2^{a/2}\sqrt{D+4b}\,\||v\rangle\|.$$

### Theorem 3.1 (Clifford rank–norm bound; Sinha–Lovitz Theorem 4.7 & Corollary 4.9)
*For every $n$-qubit operator $A$ with $\chi_C(A)\le k$, for $k\ge 2$ and $2\le r\le k$,*
$$\Lambda_C(A)^2 \le (2k)^{4r}\frac{4^{\lfloor k/r\rfloor+1}-1}{3}\,2^{-n}\|A\|_F^2,$$
*and for all $k\ge 1$, $\Lambda_C(A)^2 \le \frac{4^k-1}{3}2^{-n}\|A\|_F^2 \le \mathcal{B}(k)2^{-n}\|A\|_F^2$ where $\mathcal{B}(k) = 2^{12\sqrt{k\log_2(2k)}}$.*

*Proof.* Solving the recurrence $b_t = D + 4b_{t-r}$ gives $b_t = D\sum_{j=0}^{\lfloor t/r\rfloor} 4^j = D\frac{4^{\lfloor t/r\rfloor+1}-1}{3}$. Inducting on $t$ simultaneously over all deficits $a\ge 0$ gives $\Lambda_{\mathcal{M}}(|v\rangle)^2 \le 2^a b_t\||v\rangle\|^2$. Applying $a=0$, $t=k$ to $|A\rangle\rangle$ (which has $\||A\rangle\rangle\|^2 = 2^{-n}\|A\|_F^2$ and $\Lambda_{\mathcal{M}}(|A\rangle\rangle) = \Lambda_C(A)$) proves the theorem. Optimizing $r = \lceil\sqrt{k/(2L)}\rceil$ for $k > 8L$ ($L=\log_2(2k)$) gives $4rL + 2k/r + 2 \le 4\sqrt{2}\sqrt{kL} + 4L + 2 \le 12\sqrt{kL}$. $\square$

---

## 4. Clifford Stable-Rank Uncertainty and Quadratic Phase Sparsity (`S2303`)

### Theorem 4.1 (Stable-rank uncertainty and $\mathbb{Z}_4$-quadratic phase uncertainty; Sinha–Lovitz Theorem 5.2, Corollary 5.4, Corollary 5.6 + $\mathbb{Z}_4$ extension)
1. *Every nonzero $n$-qubit operator $A$ with $\chi_C(A)\le k$ satisfies*
   $$\mathrm{sr}(A) := \frac{\|A\|_F^2}{\|A\|_{\mathrm{op}}^2} \ge \frac{2^n}{\mathcal{B}(k)} = 2^{n - 12\sqrt{k\log_2(2k)}}.$$
2. *Let $g:\mathbb{F}_2^n\to\mathbb{C}$ be a nonzero linear combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s\ge 1$ $\mathbb{Z}_4$-quadratic phases $a_j(x) = m_j\cdot x + 2q_j(x)\pmod 4$ (amplitude functions of full-support stabilizer states $D_j|+^n\rangle$; in particular real quadratic phases $(-1)^{q_j(x)}$ when $m_j\in 2\mathbb{Z}_4^n$). Then for every $x_0\in\mathbb{F}_2^n$,*
   $$|g(x_0)|^2 \le \mathcal{B}_*(s)\,\mathbb{E}_{x\in\mathbb{F}_2^n}|g(x)|^2 \le 2^{12\sqrt{s\log_2(2s)}}\,\mathbb{E}_{x\in\mathbb{F}_2^n}|g(x)|^2,$$
   *where $\mathcal{B}_*(s) = \min\bigl\{\frac{4^s-1}{3}, \min_{2\le r\le s}(2s)^{4r}\frac{4^{\lfloor s/r\rfloor+1}-1}{3}\bigr\} \le \mathcal{B}(s)$, and consequently*
   $$\Pr_{x\in\mathbb{F}_2^n}[g(x)\ne 0] = \frac{|\mathrm{supp}(g)|}{2^n} \ge \frac{\mathbb{E}_x|g(x)|^2}{\max_{x_0}|g(x_0)|^2} \ge \frac{1}{\mathcal{B}_*(s)} \ge 2^{-12\sqrt{s\log_2(2s)}}.$$
3. *Both the full-support stabilizer rank $\mathrm{fs}(|0^n\rangle)$ and the real quadratic-phase rank $Q(n) = R_2(\mathrm{AND}_n) = \mathrm{fs}^{\mathrm{real}}(|0^n\rangle)$ satisfy*
   $$Q(n) \ge \mathrm{fs}(|0^n\rangle) \ge \frac{n^2}{288\log_2 n + O(1)} = \Omega\left(\frac{n^2}{\log n}\right).$$

*Proof.* (1) Since $\|A\|_{\mathrm{op}} \le \Lambda_C(A)$ by the triangle inequality and $\|C_i\|_{\mathrm{op}}=1$, Theorem 3.1 gives $\|A\|_{\mathrm{op}}^2 \le \Lambda_C(A)^2 \le \mathcal{B}(k)2^{-n}\|A\|_F^2$, which rearranges to $\mathrm{sr}(A) \ge 2^n/\mathcal{B}(k)$.
(2) For each $\mathbb{Z}_4$-quadratic phase $i^{a_j(x)}$ with $a_j(x) = m_j\cdot x + 2q_j(x)\pmod 4$, the diagonal matrix $D_j = \mathrm{diag}(i^{a_j(x)})_{x\in\mathbb{F}_2^n}$ is a Clifford unitary generated by single-qubit phase gates $S,Z$ and two-qubit $CZ$ gates (Lemma A.1(i)). Thus $D_g = \mathrm{diag}(g(x)) = \sum_{j=1}^s c_j D_j$ has Clifford rank $\chi_C(D_g)\le s$, $\|D_g\|_{\mathrm{op}} = \|g\|_\infty = \max_{x_0}|g(x_0)|$, and $2^{-n}\|D_g\|_F^2 = \mathbb{E}_x|g(x)|^2$. Applying Theorem 3.1 gives $\|g\|_\infty^2 \le \mathcal{B}_*(s)\mathbb{E}_x|g(x)|^2$, and since $\mathbb{E}_x|g(x)|^2 \le (|\mathrm{supp}(g)|/2^n)\|g\|_\infty^2$, cancelling $\|g\|_\infty^2 > 0$ gives $|\mathrm{supp}(g)|/2^n \ge 1/\mathcal{B}_*(s)$.
(3) Applying (2) to $g(x) = \mathbf{1}[x=0]$ (or $\mathrm{AND}_n(x) = \mathbf{1}[x=1^n]$), which has $|\mathrm{supp}(g)| = 1$, gives $12\sqrt{s\log_2(2s)} \ge n$, i.e. $s\log_2(2s) \ge n^2/144$. For $s\le n^2$, $\log_2(2s) \le 2\log_2 n + 1$, giving $s \ge \frac{n^2}{288\log_2 n + 144}$. $\square$

---

## 5. Uniform Span Capture, Resolution of the MT Rank–Fidelity Conjecture, and Full-Support Reduction (`S2305`, `S2306`)

### Theorem 5.1 (Uniform span capture and robust fidelity; Sinha–Lovitz Theorem 6.1, Corollaries 6.2, 6.4, 6.5, 6.6; `S2305`)
1. *Let $V\subseteq(\mathbb{C}^2)^{\otimes n}$ be spanned by at most $k$ stabilizer states, with orthogonal projector $P_V$. For every vector $|\phi\rangle$,*
   $$\|P_V|\phi\rangle\|^2 \le \mathcal{S}(k)\,F_S(|\phi\rangle), \qquad\text{i.e.,}\qquad \mathrm{cap}_k(|\phi\rangle) \le 2^{12\sqrt{k\log_2(2k)}} F_S(|\phi\rangle).$$
2. *If $|\phi\rangle$ is normalized and $\chi_\delta(|\phi\rangle)\le k$ ($0\le\delta<1$), then*
   $$F_S(|\phi\rangle) \ge \frac{1-\delta^2}{\mathcal{S}(k)} = (1-\delta^2)2^{-12\sqrt{k\log_2(2k)}}.$$
   *In particular, at $\delta=0$, $F_S(|\psi\rangle) \ge 2^{-12\sqrt{k\log_2(2k)}} \ge 2^{-k}/C$ for a universal constant $C>0$, resolving the quantitative conjecture of Mehraban–Tahmasbi (`arXiv:2410.24202`).*
3. *For every fixed non-stabilizer one-qubit pure state $|\phi\rangle\in\mathbb{C}^2$ and every fixed $0\le\delta<1$, $\chi_\delta(|\phi\rangle^{\otimes n}) = \Omega_{\phi,\delta}(n^2/\log n)$. Moreover, if normalized states $|\phi_n\rangle,|v_n\rangle$ satisfy $F_S(|\phi_n\rangle)\le q^n < p^n \le |\langle\phi_n,v_n\rangle|^2$ for fixed $0<q<p<1$, then $\chi(|v_n\rangle) = \Omega_{p,q}(n^2/\log n)$.*

*Proof.* (1) If $P_V|\phi\rangle = 0$ the bound is trivial. Otherwise $|v\rangle = P_V|\phi\rangle/\|P_V|\phi\rangle\|\in V$ is a unit vector with $\chi(|v\rangle)\le k$, so $\Lambda_S(|v\rangle)^2 = \xi(|v\rangle) \le \mathcal{S}(k)$ by Theorem 2.2 (`S2301`). By the triangle inequality on a stabilizer decomposition of $|v\rangle$ (Sinha–Lovitz Lemma 2.13),
$$\|P_V|\phi\rangle\|^2 = |\langle\phi,v\rangle|^2 \le F_S(|\phi\rangle)\,\Lambda_S(|v\rangle)^2 \le \mathcal{S}(k)F_S(|\phi\rangle).$$
(2) If $\chi_\delta(|\phi\rangle)\le k$, some $k$-stabilizer span $V$ satisfies $\|(I-P_V)|\phi\rangle\|\le\delta$, so $\|P_V|\phi\rangle\|^2 \ge 1-\delta^2$ by Pythagoras; combining with (1) gives $F_S(|\phi\rangle)\ge (1-\delta^2)/\mathcal{S}(k)$.
(3) For a fixed one-qubit non-stabilizer $|\phi\rangle$, $\gamma = F_S(|\phi\rangle)\in(0,1)$ and $F_S(|\phi\rangle^{\otimes n}) = \gamma^n$ by single-qubit fidelity multiplicativity ([BBC+19, Prop. 1]), so (2) gives $12\sqrt{k\log_2(2k)} \ge n\log_2(1/\gamma) + \log_2(1-\delta^2)$, whence $k = \Omega_{\phi,\delta}(n^2/\log n)$. Similarly, $|\langle\phi_n,v_n\rangle|^2 \le \|P_V|\phi_n\rangle\|^2 \le \mathcal{S}(k)F_S(|\phi_n\rangle)$ gives $\mathcal{S}(k) \ge (p/q)^n$ and $k = \Omega_{p,q}(n^2/\log n)$. $\square$

### Proposition 5.2 (Simultaneous full-support reduction and operator-to-state transfer; Sinha–Lovitz Proposition B.1 & Theorem B.2; `S2306`)
1. *For any normalized $n$-qubit stabilizer state $|s\rangle$, let $t(|s\rangle) = \log_2|G_s\cap\mathcal{Z}_n|$ be the codimension of its computational support $\mathcal{A}\subseteq\mathbb{F}_2^n$. For a uniformly random Clifford $F\in\mathrm{Cliff}_n$,*
   $$\mathbb{E}_{F\in\mathrm{Cliff}_n}\bigl[2^{t(F|s\rangle)}\bigr] = \mathbb{E}_F|G_{F|s\rangle}\cap\mathcal{Z}_n| = 1 + \frac{2^n-1}{2^n+1} = \frac{2^{n+1}}{2^n+1} < 2.$$
   *Consequently, for any subspace $V\subseteq(\mathbb{C}^2)^{\otimes n}$ spanned by $k\ge 1$ stabilizer states $|s_1\rangle,\dots,|s_k\rangle$, there exist $F\in\mathrm{Cliff}_n$ and $r\le 2k-1$ diagonal Cliffords $D_1,\dots,D_r$ such that $FV \subseteq \mathrm{span}\{D_j|+^n\rangle : 1\le j\le r\}$.*
2. *If a nondecreasing function $B$ satisfies $\Lambda_C(A)^2 \le B(r)2^{-n}\|A\|_F^2$ whenever $\chi_C(A)\le r$, then every $|v\rangle$ with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle) \le B(2k-1)\||v\rangle\|^2$.*

*Proof.* (1) By transitivity of Clifford conjugation on the $4^n-1$ nonidentity phase-free Paulis, each nonidentity element of $\mathcal{Z}_n$ lies in $F G_s F^\dagger$ with probability $(2^n-1)/(4^n-1) = 1/(2^n+1)$. Linearity of expectation gives $\mathbb{E}_F\sum_{i=1}^k 2^{t(F|s_i\rangle)} = k\frac{2^{n+1}}{2^n+1} < 2k$. Since $\sum_{i=1}^k 2^{t(F|s_i\rangle)}$ is an integer, some $F\in\mathrm{Cliff}_n$ satisfies $\sum_{i=1}^k 2^{t(F|s_i\rangle)} \le 2k-1$. Expanding each affine indicator $\Pi_{\mathcal{A}_i} = 2^{-t_i}\sum_{z\in\mathbb F_2^{t_i}} (-1)^{z\cdot b_i} Z^{M_i^T z}$ writes each $F|s_i\rangle$ as a linear combination of $2^{t_i}$ full-support stabilizer states $D|+^n\rangle$, giving at most $2k-1$ states in total spanning $FV$.
(2) For $|v\rangle\in V$, let $A_v = 2^{n/2}\mathrm{diag}((F|v\rangle)_x)_{x\in\mathbb F_2^n}$. Since $F|v\rangle = \sum_{j=1}^r a_j D_j|+^n\rangle$, we have $A_v = \sum_{j=1}^r a_j D_j$, so $\chi_C(A_v)\le r\le 2k-1$, $2^{-n}\|A_v\|_F^2 = \|F|v\rangle\|^2 = \||v\rangle\|^2$, and $A_v|+^n\rangle = F|v\rangle$. Any Clifford decomposition $A_v = \sum_\ell c_\ell C_\ell$ yields $|v\rangle = \sum_\ell c_\ell F^\dagger C_\ell|+^n\rangle$, so $\Lambda_S(|v\rangle) \le \Lambda_C(A_v) \le \sqrt{B(2k-1)}\||v\rangle\|$. $\square$

---

## 6. Unconditional $\Omega(n^2/\log n)$ Lower Bounds for $\mathrm{MOD}_3$ and its Fourier Transform (`S2304`)

In Round 30 (`S1701`, `S1702`), we studied the $\mathrm{MOD}_3$ layer-indicator targets:
$$t^{(n)}_{3,j} = \mathbf{1}_{S_j}, \qquad S_j = \{x\in\mathbb{F}_2^n : |x|\equiv j\pmod 3\}, \qquad \delta_j = |S_j|2^{-n} = \frac{1 + 2\mathrm{Re}(\bar\zeta^j(1+\zeta)^n 2^{-n})}{3} \ge \frac{1 - 2^{1-n}}{3},$$
where $\zeta = e^{2\pi i/3}$. Let $\hat t^{(n)}_{3,j} = t^{(n)}_{3,j}/\|t^{(n)}_{3,j}\|_2 = |S_j|^{-1/2} t^{(n)}_{3,j}$ be the normalized state, and let
$$\tilde t^{(n)}_{3,j} = H^{\otimes n}\hat t^{(n)}_{3,j}$$
be its $\mathbb{F}_2^n$-Fourier transform. Since $H^{\otimes n}\in\mathrm{Cliff}_n$, $\hat t^{(n)}_{3,j}$ and $\tilde t^{(n)}_{3,j}$ have identical exact stabilizer rank $\chi$, approximate stabilizer rank $\chi_\delta$, stabilizer extent $\xi$, and stabilizer fidelity $F_S$.

Recall from `S1701` and `S1702`:
- For the single-qubit equatorial state $\hat\psi_3 = \frac{|0\rangle + \zeta|1\rangle}{\sqrt2}$ ($\zeta = e^{2\pi i/3}$, at angle $30^\circ = \pi/6$ from $\frac{|0\rangle+i|1\rangle}{\sqrt2}$ on the Bloch equator), its single-qubit stabilizer fidelity is
  $$F = F_S(\hat\psi_3) = \cos^2\left(\frac{\pi}{12}\right) = \frac{2+\sqrt3}{4} = \frac{1}{8-4\sqrt3} = \frac{1}{(\sqrt6-\sqrt2)^2} \approx 0.9330127,$$
  and by `S1701` (or [BBC+19, Prop. 1]), $F_S(\hat\psi_3^{\otimes n}) = F^n = (8-4\sqrt3)^{-n}$ (and likewise $F_S(\bar{\hat\psi}_3^{\otimes n}) = F^n$ by complex conjugation).
- The inner product of $\hat\psi_3^{\otimes n}$ with $\hat t^{(n)}_{3,j}$ is exact and constant-order:
  $$\langle\hat\psi_3^{\otimes n}, \hat t^{(n)}_{3,j}\rangle = 2^{-n/2}|S_j|^{-1/2}\sum_{x\in S_j}\bar\zeta^{|x|} = 2^{-n/2}|S_j|^{1/2}\bar\zeta^j = \bar\zeta^j\sqrt{\delta_j}, \qquad |\langle\hat\psi_3^{\otimes n},\hat t^{(n)}_{3,j}\rangle|^2 = \delta_j \ge \frac{1-2^{1-n}}{3}.$$
- Consequently, `S1702` proved that the stabilizer extent of $\hat t^{(n)}_{3,j}$ satisfies
  $$\xi(\hat t^{(n)}_{3,j}) \ge \frac{|\langle\hat\psi_3^{\otimes n},\hat t^{(n)}_{3,j}\rangle|^2}{F_S(\hat\psi_3^{\otimes n})} = \delta_j\,F^{-n} = \delta_j(8-4\sqrt3)^n.$$

In Round 30 (`S1704`, `S1710`), this exponential extent lower bound could only be converted into a stabilizer rank lower bound *conditionally* (under the polynomial coefficient-control hypothesis `S1703` or a Gram minimum-eigenvalue hypothesis). With `S2301` and `S2305`, we now obtain **unconditional** $\Omega(n^2/\log n)$ lower bounds for both exact and approximate stabilizer rank!

Furthermore, for the approximate stabilizer rank $\chi_\delta(\hat t^{(n)}_{3,j})$, we determine the **exact approximation threshold** $\delta = \sqrt{1-\delta_j} \to \sqrt{2/3}$:
- For $\delta \ge \sqrt{1-\delta_j}$, the single stabilizer state $\sqrt{\delta_j}|+\rangle^{\otimes n}$ satisfies $\|\hat t^{(n)}_{3,j} - \sqrt{\delta_j}|+\rangle^{\otimes n}\|^2 = 1-\delta_j \le \delta^2$, so $\chi_\delta(\hat t^{(n)}_{3,j}) = 1$.
- Why doesn't a naive application of Theorem 5.1(1) to $\hat\psi_3^{\otimes n}$ reach all the way to $\delta < \sqrt{1-\delta_j}$? A direct Cauchy–Schwarz bound $|\langle\hat\psi_3^{\otimes n}, P_V\hat t^{(n)}_{3,j}\rangle| \ge \sqrt{\delta_j} - \delta$ only works for $\delta < \sqrt{\delta_j} \approx 1/\sqrt3$. However, by adjoining $|+\rangle^{\otimes n}$ to the approximating subspace $V$ to form $V' = V + \mathrm{span}\{|+\rangle^{\otimes n}\}$ (increasing the stabilizer rank from $k$ to at most $k+1$) and using the exact $\mathbb{Z}_3$-Fourier decomposition of $t^{(n)}_{3,j}$, we eliminate the stabilizer component $|+\rangle^{\otimes n}$ completely and reach the **sharp threshold** $\delta < \sqrt{1-\delta_j} \to \sqrt{2/3}$!

### Theorem 6.1 (Unconditional $\Omega(n^2/\log n)$ exact and approximate stabilizer rank for $\mathrm{MOD}_3$ and its Fourier transform; `S2304`)
*Let $t^{(n)}_{3,j} = \mathbf{1}_{S_j}$, $\delta_j = |S_j|2^{-n} \ge \frac{1-2^{1-n}}{3}$, $\hat t^{(n)}_{3,j} = |S_j|^{-1/2}t^{(n)}_{3,j}$, and $\tilde t^{(n)}_{3,j} = H^{\otimes n}\hat t^{(n)}_{3,j}$.*
1. *(Exact stabilizer rank) For every $n\ge 2$ and $j\in\{0,1,2\}$, $k = \chi(t^{(n)}_{3,j}) = \chi(\hat t^{(n)}_{3,j}) = \chi(\tilde t^{(n)}_{3,j})$ satisfies*
   $$12\sqrt{k\log_2(2k)} \ge n\log_2(8-4\sqrt3) - \log_2\frac{3}{1-2^{1-n}},$$
   *and using the finite bound of Theorem 2.2 (`S2301`),*
   $$k \ge \frac{(\log_2(8-4\sqrt3))^2}{32 + o(1)}\frac{n^2}{\log_2 n} = \Omega\left(\frac{n^2}{\log n}\right) \qquad (\log_2(8-4\sqrt3)\approx 0.100034).$$
2. *(Approximate stabilizer rank up to the sharp threshold $\sqrt{1-\delta_j}$) For every $n\ge 2$ and $j\in\{0,1,2\}$, $\chi_\delta(\hat t^{(n)}_{3,j}) = \chi_\delta(\tilde t^{(n)}_{3,j}) = 1$ whenever $\delta \ge \sqrt{1-\delta_j}$. Conversely, for every $0 \le \delta < \sqrt{1-\delta_j}$ (in particular every fixed $0\le\delta<\sqrt{2/3}$ for $n$ large), $k = \chi_\delta(\hat t^{(n)}_{3,j}) = \chi_\delta(\tilde t^{(n)}_{3,j})$ satisfies*
   $$12\sqrt{(k+1)\log_2(2k+2)} \ge n\log_2(8-4\sqrt3) + \log_2\frac{9\delta_j(1-\delta_j-\delta^2)}{4},$$
   *and hence*
   $$\chi_\delta(\hat t^{(n)}_{3,j}) = \chi_\delta(\tilde t^{(n)}_{3,j}) = \Omega_\delta\left(\frac{n^2}{\log n}\right).$$

*Proof.* Since $H^{\otimes n}\in\mathrm{Cliff}_n$ is unitary and maps stabilizer states bijectively to stabilizer states, $\chi(\tilde t^{(n)}_{3,j}) = \chi(\hat t^{(n)}_{3,j}) = \chi(t^{(n)}_{3,j})$ and $\chi_\delta(\tilde t^{(n)}_{3,j}) = \chi_\delta(\hat t^{(n)}_{3,j})$.

(1) By `S1702`, $\xi(\hat t^{(n)}_{3,j}) \ge \delta_j(8-4\sqrt3)^n \ge \frac{1-2^{1-n}}{3}(8-4\sqrt3)^n$. By Theorem 2.2 (`S2301`), $\xi(\hat t^{(n)}_{3,j}) \le \mathcal{S}(k) = 2^{12\sqrt{k\log_2(2k)}}$. Taking base-2 logarithms gives the first displayed inequality. Moreover, in Theorem 2.2, choosing $r = \lfloor\sqrt{k/(4\log_2(2k))}\rfloor$ gives $\log_2\xi(\hat t^{(n)}_{3,j}) \le (4+o(1))\sqrt{k\log_2(2k)}$, so $16(1+o(1))k\log_2(2k) \ge (\log_2(8-4\sqrt3))^2 n^2$. Since $\log_2(2k)\le (2+o(1))\log_2 n$ when $k\le n^2$, we obtain $k \ge \frac{(\log_2(8-4\sqrt3))^2}{32+o(1)}\frac{n^2}{\log_2 n}$.

(2) Since $\langle +^{\otimes n} | \hat t^{(n)}_{3,j}\rangle = 2^{-n/2}|S_j|^{1/2} = \sqrt{\delta_j}$, the vector $\sqrt{\delta_j}|+\rangle^{\otimes n}$ has stabilizer rank $1$ and squared distance $\|\hat t^{(n)}_{3,j} - \sqrt{\delta_j}|+\rangle^{\otimes n}\|^2 = 1-\delta_j$, so $\chi_\delta(\hat t^{(n)}_{3,j}) = 1$ for $\delta\ge\sqrt{1-\delta_j}$.

Now suppose $0\le\delta < \sqrt{1-\delta_j}$ and let $k = \chi_\delta(\hat t^{(n)}_{3,j})$. Then there exists a subspace $V$ spanned by at most $k$ stabilizer states such that $\|(I-P_V)\hat t^{(n)}_{3,j}\| \le \delta$. Define $V' = V + \mathrm{span}\{|+\rangle^{\otimes n}\}$, which is spanned by at most $k+1$ stabilizer states and satisfies $\|(I-P_{V'})\hat t^{(n)}_{3,j}\| \le \|(I-P_V)\hat t^{(n)}_{3,j}\| \le \delta$.

By the character identity $\mathbf{1}_{|x|\equiv j\pmod 3} = \frac{1}{3}(1 + \bar\zeta^j\zeta^{|x|} + \zeta^j\bar\zeta^{|x|})$, we have
$$t^{(n)}_{3,j} = \frac{2^{n/2}}{3}\bigl(|+\rangle^{\otimes n} + \bar\zeta^j\hat\psi_3^{\otimes n} + \zeta^j\bar{\hat\psi}_3^{\otimes n}\bigr),$$
where $\hat\psi_3 = \frac{|0\rangle+\zeta|1\rangle}{\sqrt2}$ and $\bar{\hat\psi}_3 = \frac{|0\rangle+\bar\zeta|1\rangle}{\sqrt2}$. Dividing by $\|t^{(n)}_{3,j}\|_2 = 2^{n/2}\sqrt{\delta_j}$ gives
$$|u_j\rangle := \hat t^{(n)}_{3,j} - \frac{1}{3\sqrt{\delta_j}}|+\rangle^{\otimes n} = \frac{1}{3\sqrt{\delta_j}}\bigl(\bar\zeta^j\hat\psi_3^{\otimes n} + \zeta^j\bar{\hat\psi}_3^{\otimes n}\bigr).$$
Using $\langle\hat t^{(n)}_{3,j}|+^{\otimes n}\rangle = \sqrt{\delta_j}$, the squared norm of $|u_j\rangle$ is
$$\||u_j\rangle\|^2 = 1 - \frac{2}{3} + \frac{1}{9\delta_j} = 1 - \delta_j + \frac{(3\delta_j-1)^2}{9\delta_j} \ge 1 - \delta_j.$$
Since $|+\rangle^{\otimes n}\in V'$, we have $(I-P_{V'})|u_j\rangle = (I-P_{V'})\hat t^{(n)}_{3,j}$, so $\|(I-P_{V'})|u_j\rangle\| \le \delta$. By Pythagoras,
$$\|P_{V'}|u_j\rangle\|^2 = \||u_j\rangle\|^2 - \|(I-P_{V'})|u_j\rangle\|^2 \ge 1 - \delta_j - \delta^2 > 0.$$
On the other hand, by the triangle inequality and Theorem 5.1(1) (`S2305`) applied to $V'$ (spanned by $\le k+1$ stabilizer states) and the two states $\hat\psi_3^{\otimes n},\bar{\hat\psi}_3^{\otimes n}$ (both having stabilizer fidelity $F^n = (8-4\sqrt3)^{-n}$ by `S1701` and conjugation invariance of $\mathrm{Stab}_n$),
$$\sqrt{1-\delta_j-\delta^2} \le \|P_{V'}|u_j\rangle\| \le \frac{1}{3\sqrt{\delta_j}}\bigl(\|P_{V'}\hat\psi_3^{\otimes n}\| + \|P_{V'}\bar{\hat\psi}_3^{\otimes n}\|\bigr) \le \frac{2}{3\sqrt{\delta_j}}\sqrt{\mathcal{S}(k+1)}\,F^{n/2}.$$
Squaring both sides yields
$$\mathcal{S}(k+1) = 2^{12\sqrt{(k+1)\log_2(2k+2)}} \ge \frac{9\delta_j(1-\delta_j-\delta^2)}{4}(8-4\sqrt3)^n.$$
Taking base-2 logarithms gives the stated inequality, and logarithmic inversion (Lemma 5.5 of Sinha–Lovitz) yields $k = \Omega_\delta(n^2/\log n)$. $\square$

---

## 7. Proposed LaTeX Synthesis and Clean Diff for `writeup/qup2.tex`

Do not edit `writeup/qup2.tex` directly yet per the brief; below is the exact diff and self-contained text ready to be merged into `writeup/qup2.tex`.

### 7.1 How Sinha–Lovitz Complements `writeup/qup2.tex`
1. `writeup/qup2.tex` proves that for any nonzero combination $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ of $s$ $\mathbb{Z}_4$-quadratic phases on $\mathbb{F}_2^n$:
   - **(i) High-rank / low-bias regime ($\Sigma \le 1/2$)**: $\Pr_x[g(x)\ne 0] \ge \frac{1}{2s}$ (and $|g(x_0)|^2 \le 2s\,\mathbb{E}|g|^2$).
   - **(ii) Fibre / Warning regime**: $|g(x_0)|^2 \le 2^{2d+\ell'}\mathbb{E}|g|^2 \le 2^{2(s-1)+\ell}\mathbb{E}|g|^2 \le 2^{3(s-1)}\mathbb{E}|g|^2$ (and $\le 2^{2(s-1)}\mathbb{E}|g|^2$ for real phases).
2. As Remark 2.3 of `writeup/qup2.tex` observed, the fibre bound $2^{n-\ell'-2d}$ is sharp for the map $R:\mathbb{F}_2^n\to\mathbb{Z}_4^{s-1}$, so *"Any improvement of (ii) must therefore use the coefficients"*.
3. Sinha and Lovitz (`arXiv:2610.06819`, Theorem 4.7, Corollary 4.9, Theorem 5.2, Corollaries 5.4 and 5.6) supply precisely this coefficient-norm control by viewing $D_g = \mathrm{diag}(g(x)) = \sum_{j=1}^s c_j D_j$ as an operator of Clifford rank at most $s$ and bounding its Clifford coefficient $\ell_1$-norm $\Lambda_C(D_g)^2 \le \mathcal{B}_*(s) 2^{-n}\|D_g\|_F^2 = \mathcal{B}_*(s)\mathbb{E}_x|g(x)|^2$. Since $\|g\|_\infty = \|D_g\|_{\mathrm{op}} \le \Lambda_C(D_g)$, combining Theorem 2.1(ii) with Sinha–Lovitz gives the unified bound
   $$|g(x_0)|^2 \le \min\bigl\{2^{2d+\ell'},\, \mathcal{B}_*(s)\bigr\}\,\mathbb{E}_x|g(x)|^2 \le \min\bigl\{2^{2d+\ell'},\, 2^{12\sqrt{s\log_2(2s)}}\bigr\}\,\mathbb{E}_x|g(x)|^2,$$
   and hence $\Pr_x[g(x)\ne 0] \ge \max\{2^{-(2d+\ell')}, 2^{-12\sqrt{s\log_2(2s)}}\}$.
4. On $\mathbf{1}[x=0]$, this resolves the open question stated in the second bullet of Section 3 of `writeup/qup2.tex` (*"A bound $\Pr[g\ne 0]\ge 2^{-o(s)}$ would give a super-linear lower bound for the quadratic sparsity of AND, open since 2014"*), upgrading Corollary 3.1 to
   $$\Omega\left(\frac{n^2}{\log n}\right) \le \mathrm{fs}(|0^n\rangle) \le \mathrm{fs}^{\mathrm{real}}(|0^n\rangle) \le 2^{\lceil n/2\rceil}.$$

### 7.2 Clean Diff for `writeup/qup2.tex`

```diff
--- a/writeup/qup2.tex
+++ b/writeup/qup2.tex
@@ -37,7 +37,7 @@
-A \emph{quadratic phase} on $\F_2^n$ is a function $i^{a(x)}$ with $a(x) = m\cdot x+2q(x)\in\Z_4$, $m\in\Z_4^n$, $q$ a quadratic polynomial; these are the amplitude functions of full-support stabilizer states. The classical uncertainty principle says that a nonzero combination of $s$ characters is nonzero on at least a $1/s$ fraction of $\F_2^n$. We prove that a nonzero combination $g$ of $s$ quadratic phases satisfies $\abs{g(x)}^2\le 2^{2d+\ell'}\E\abs g^2$ for every $x$, where $d\le s-1$ is the number of independent bilinear forms and $\ell'$ the number of independent characters among the $\Z_4$-relations of the phases; in particular $g$ is nonzero on at least a $2^{-3(s-1)}$ fraction of $\F_2^n$ ($2^{-2(s-1)}$ for real phases), independently of $n$, and on at least a $1/(2s)$ fraction whenever the relations have high rank. The example $\mathbf 1[x = 0] = \prod_{i}\tfrac12\big(1+(-1)^{x_{2i-1}\vee x_{2i}}\big)$ shows that the fraction can be as small as $s^{-2}$ and that the parameters $d,\ell'$ are sharp. On $\mathbf 1[x=0]$ the theorem reproduces the Chevalley--Warning bound $n/2$ of Williams for the quadratic sparsity of AND; a polynomial bound $s^{-O(1)}$ would prove the quadratic uncertainty conjecture of Filmus et al.\ and Williams.
+A \emph{quadratic phase} on $\F_2^n$ is a function $i^{a(x)}$ with $a(x) = m\cdot x+2q(x)\in\Z_4$, $m\in\Z_4^n$, $q$ a quadratic polynomial; these are the amplitude functions of full-support stabilizer states. The classical uncertainty principle says that a nonzero combination of $s$ characters is nonzero on at least a $1/s$ fraction of $\F_2^n$. We prove that a nonzero combination $g$ of $s$ quadratic phases satisfies $\abs{g(x)}^2\le 2^{2d+\ell'}\E\abs g^2$ for every $x$, where $d\le s-1$ is the number of independent bilinear forms and $\ell'$ the number of independent characters among the $\Z_4$-relations of the phases; in particular $g$ is nonzero on at least a $2^{-3(s-1)}$ fraction of $\F_2^n$ ($2^{-2(s-1)}$ for real phases), independently of $n$, and on at least a $1/(2s)$ fraction whenever the relations have high rank. The example $\mathbf 1[x = 0] = \prod_{i}\tfrac12\big(1+(-1)^{x_{2i-1}\vee x_{2i}}\big)$ shows that the fraction can be as small as $s^{-2}$ and that the parameters $d,\ell'$ are sharp. On $\mathbf 1[x=0]$ the fibre bound alone reproduces the Chevalley--Warning bound $n/2$ of Williams for the quadratic sparsity of AND, while combining with the recent subexponential Clifford rank--norm inequality of Sinha and Lovitz (\texttt{arXiv:2610.06819}) replaces $2^{2d+\ell'}$ by $\min(2^{2d+\ell'},2^{12\sqrt{s\log_2(2s)}})$ and yields $\fs(\lvert0^n\rangle),\fs^{\mathrm{real}}(\lvert0^n\rangle)=\Omega(n^2/\log n)$; a polynomial bound $s^{-O(1)}$ would prove the exponential quadratic uncertainty conjecture of Filmus et al.\ and Williams.
 \end{abstract}
@@ -167,6 +167,22 @@
 The real-phase bound is Williams' $n/2$ \cite{Williams}, obtained there from the Chevalley--Warning theorem; its generalisation to nonclassical polynomials of higher degree is Theorem~6.2 of \cite{Labib}. The conjecture that $\fs^{\mathrm{real}}(\lvert0^n\rangle)\ge 2^{\Omega(n)}$ (equivalently, that AND needs exponentially many quadratic phases) is the ``quadratic uncertainty principle'' of \cite{FHHMOSWW,Williams}; see also \cite{PSV,Labib}. Since $\mathbf 1[x=0]$ is a combination of quadratic phases with support density $2^{-n}$, any uncertainty principle of the form $\Pr[g\ne0]\ge\phi(s)$ gives $\fs(\lvert0^n\rangle)\ge\phi^{-1}(2^{-n})$. Therefore:
 \begin{itemize}[nosep]
 \item Theorem~\ref{thm:main}(ii) is, on $\mathbf 1[x=0]$, exactly the state of the art (linear in $n$).
-\item A bound $\Pr[g\ne0]\ge 2^{-o(s)}$ would give a super-linear lower bound for the quadratic sparsity of AND, open since 2014.
+\item A bound $\Pr[g\ne0]\ge 2^{-o(s)}$ gives a super-linear lower bound for the quadratic sparsity of AND (open since 2014 until \cite{SL26}; see Theorem~\ref{thm:sl} below).
 \item A polynomial bound $\Pr[g\ne0]\ge s^{-C}$ would give $\fs(\lvert0^n\rangle)\ge 2^{n/C}$, i.e.\ the conjecture of \cite{FHHMOSWW,Williams} (for real and for $\Z_4$ phases).
 \end{itemize}
+
+\begin{theorem}[Sinha--Lovitz \cite{SL26}, extended to $\Z_4$-quadratic phases]\label{thm:sl}
+Let $g(x) = \sum_{j=1}^s c_j i^{a_j(x)}$ be a nonzero combination of $s\ge 1$ $\Z_4$-quadratic phases on $\F_2^n$. Then for every $x_0\in\F_2^n$,
+\[
+\abs{g(x_0)}^2\ \le\ \min\Bigl\{\,2^{2d+\ell'},\ \mathcal{B}_\ast(s)\,\Bigr\}\,\E_x\abs{g(x)}^2\ \le\ 2^{12\sqrt{s\log_2(2s)}}\,\E_x\abs{g(x)}^2,
+\]
+where $\mathcal{B}_\ast(s) := \min\bigl\{\tfrac{4^s-1}{3},\min_{2\le r\le s}(2s)^{4r}\tfrac{4^{\lfloor s/r\rfloor+1}-1}{3}\bigr\}\le 2^{12\sqrt{s\log_2(2s)}}$. Consequently $\Pr_x[g(x)\ne 0]\ge \max\{2^{-(2d+\ell')},2^{-12\sqrt{s\log_2(2s)}}\}$, and
+\[
+\fs^{\mathrm{real}}(\lvert0^n\rangle)\ \ge\ \fs(\lvert0^n\rangle)\ \ge\ \frac{n^2}{288\log_2 n+O(1)}\ =\ \Omega\Bigl(\frac{n^2}{\log n}\Bigr).
+\]
+\end{theorem}
+\begin{proof}
+Each $\Z_4$-quadratic phase $i^{a_j(x)}$ ($a_j(x)=m_j\cdot x+2q_j(x)\bmod 4$) is the diagonal of a diagonal Clifford unitary $D_j\in\mathrm{Cliff}_n$ generated by $S$, $Z$, and $CZ$. Thus $D_g := \operatorname{diag}(g(x)) = \sum_{j=1}^s c_j D_j$ has Clifford rank $\chi_{\mathrm C}(D_g)\le s$, $\norm{D_g}_{\mathrm{op}} = \norm g_\infty$, and $2^{-n}\norm{D_g}_F^2 = \E_x\abs{g(x)}^2$. By the Clifford rank--coefficient norm inequality of Sinha and Lovitz \cite[Theorem~4.7 and Corollary~4.9]{SL26} (proved by stabilizer code merging and Pauli block elimination while tracking the entanglement deficit across the $n:n$ Choi cut), $\abs{g(x_0)}^2 \le \norm{D_g}_{\mathrm{op}}^2 \le \Lambda_{\mathrm C}(D_g)^2 \le \mathcal{B}_\ast(s)\,2^{-n}\norm{D_g}_F^2 = \mathcal{B}_\ast(s)\,\E_x\abs{g(x)}^2$. Combining with Theorem~\ref{thm:main}(ii) and setting $g(x)=\mathbf 1[x=0]$ ($\Pr[g\ne 0]=2^{-n}$) gives $12\sqrt{s\log_2(2s)}\ge n$ and hence $s=\Omega(n^2/\log n)$.
+\end{proof}
@@ -188,4 +204,5 @@
 \bibitem{PSV} S.~Peleg, A.~Shpilka, B.~L.~Volk, \emph{Lower bounds on stabilizer rank}, Quantum 6 (2022), 652.
+\bibitem{SL26} P.~Sinha, B.~Lovitz, \emph{Improved bounds on stabilizer extent and Clifford rank}, arXiv:2610.06819 (October 2026).
 \bibitem{Warning} E.~Warning, \emph{Bemerkung zur vorstehenden Arbeit von Herrn Chevalley}, Abh. Math. Sem. Univ. Hamburg 11 (1935), 76--83. See also P.~L.~Clark, A.~Forrow, J.~R.~Schmitt, \emph{Warning's second theorem with restricted variables}, Combinatorica 37 (2017), 397--417.
 \bibitem{Williams} R.~R.~Williams, \emph{Limits on representing Boolean functions by linear combinations of simple functions: thresholds, ReLUs, and low-degree polynomials}, CCC 2018.
 \end{thebibliography}
```

---

## 8. Deliverables Summary
- **New Cards in `attacks/round31-argon/cards-01/`**:
  - `S2300-code-merging-and-state-clustering-dichotomy.md` (`lemma`, `proved`)
  - `S2301-pauli-block-elimination-and-rank-extent-bound.md` (`theorem`, `proved`)
  - `S2302-clifford-rank-norm-and-entanglement-deficit-bound.md` (`theorem`, `proved`)
  - `S2303-clifford-stable-rank-uncertainty-and-quadratic-phase-and.md` (`theorem`, `proved`)
  - `S2304-unconditional-mod3-and-fourier-mod3-quadratic-lower-bound.md` (`theorem`, `proved`)
  - `S2305-uniform-span-capture-and-robust-rank-fidelity-bound.md` (`theorem`, `proved`)
  - `S2306-simultaneous-full-support-reduction-and-state-operator-transfer.md` (`proposition`, `proved`)
- **Proposed Updates to Existing Cards**:
  - `attacks/round31-argon/cards-01/REFEREE-UPDATES.md` (proposed frontmatter/Description/History updates for `S1702`, `S1703`, `S1704`, `S1710`, `S1422`, `S0059`).
- **Direct Update to `LITERATURE.md`**:
  - Updated scoreboard, technique barriers, recent items, and added Section 9 documenting Sinha & Lovitz (`arXiv:2610.06819`, Oct 2026) and Dutt (`arXiv:2610.03658`, Oct 2026).
