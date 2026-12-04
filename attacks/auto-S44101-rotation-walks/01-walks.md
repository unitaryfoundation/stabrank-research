## 01 - Pauli-rotation walks have Kac–Murdock–Szegő Gram matrices

Notation as in S44620. For $a,b\in\mathbb F_2^n$ let $W(a,b)=i^{a\cdot b}Z(a)X(b)$, with $a\cdot b\in\mathbb Z$ the number of common ones; $W(a,b)$ is Hermitian and squares to $I$. A *signed Pauli* is $P=\pm W(p)$, with vector $p\in\mathbb F_2^{2n}$. Put
$$R_P=\tfrac1{\sqrt2}(I-iP)=e^{-i\pi P/4},$$
a Clifford unitary. A *rotation walk* is a list $\psi_0,\dots,\psi_k$ with $\psi_0$ a unit stabilizer state and $\psi_{t+1}=R_{P_t}\psi_t$ for signed Paulis $P_0,\dots,P_{k-1}$. Every $\psi_t$ is a unit stabilizer state. Write $L_t=L_{\psi_t}$ for its stabilizer group modulo phases, a Lagrangian of $\mathbb F_2^{2n}$; $D(\Lambda,\Lambda')=n-\dim(\Lambda\cap\Lambda')$; $G_{ij}=\langle\psi_i,\psi_j\rangle$; $\omega$ the symplectic form. A segment $[i,j]$ ($i\le j$) is *geodesic* if $D(L_i,L_j)=j-i$.

**Theorem.** Let $\psi_0,\dots,\psi_k$ be a rotation walk on $n$ qubits.
1. For $i\le j$, $D(L_i,L_j)\le j-i$. Equality holds iff no nonempty $S\subseteq\{i,\dots,j-1\}$ has $\sum_{s\in S}p_s\in L_i$, and then $\langle\psi_i,\psi_j\rangle=2^{-(j-i)/2}$.
2. Let $\tau\ge0$, and suppose every segment of length at most $\tau$ is geodesic. Then every eigenvalue of $G$ lies in $[3-2\sqrt2-\varepsilon,\;3+2\sqrt2+\varepsilon]$, where
$$\varepsilon=(4+2\sqrt2)\,2^{-(\tau+1)/2}+\min\Big\{\max_i\sum_{|j-i|>\tau}2^{-D(L_i,L_j)/2},\ \Big(\sum_{|i-j|>\tau}|G_{ij}|^2\Big)^{1/2}\Big\}.$$
3. Let $P_0,\dots,P_{k-1}$ be independent and uniform over the $2\cdot4^n$ signed Paulis, with $\psi_0$ fixed and $k\ge1$.
   - If $n\ge2\lceil\log_2(k+1)\rceil+24$, then with probability at least $\frac{15}{16}$ every eigenvalue of $G$ lies in $[\frac1{10},6]$.
   - For every $n$, with probability at least $\frac{15}{16}$, the list has a frame of at most $2^{25}(k+1)^2$ unit stabilizer states with Gram eigenvalues in $[\frac1{10},6]$.

$3-2\sqrt2\approx0.1716$. A frame of a list $X$ is a list $U$ of unit stabilizer states with $\mathrm{span}\,X\subseteq\mathrm{span}\,U$.

### Lemma 1 (expansion)

For $i\le j$ and $m=j-i$,
$$\psi_j=2^{-m/2}\sum_{S\subseteq\{i,\dots,j-1\}}(-i)^{|S|}P_S\,\psi_i ,$$
where $P_S=P_{s_r}\cdots P_{s_1}$ for $S=\{s_1<\dots<s_r\}$ and $P_\emptyset=I$. This is the expansion of $R_{P_{j-1}}\cdots R_{P_i}=2^{-m/2}\prod_s(I-iP_s)$, taken in that order. $P_S$ is a phase times $W(\sum_{s\in S}p_s)$.

### Lemma 2 (the basis of $\psi_i$)

Fix $i$, and a basis $\ell_1,\dots,\ell_n$ of $L_i$ with signed stabilizers $g_r$ ($g_r\psi_i=\psi_i$, vector $\ell_r$). For a vector $q$ put $\mathrm{syn}(q)=(\omega(q,\ell_r))_r\in\mathbb F_2^n$. This map is linear, with kernel $L_i^\perp=L_i$.
- For a Pauli $Q$ with vector $q$, $g_rQ\psi_i=(-1)^{\omega(q,\ell_r)}Qg_r\psi_i$. So $Q\psi_i$ is a joint eigenvector of the $g_r$ with sign pattern $\mathrm{syn}(q)$.
- The $n$ independent commuting $g_r$ have $2^n$ one-dimensional joint eigenspaces. Let $b_z$ be a unit vector in the one with pattern $z$, with $b_0=\psi_i$; this gives an orthonormal basis of states with Lagrangian $L_i$. Then $Q\psi_i$ is a unit multiple of $b_{\mathrm{syn}(q)}$.
- In particular $\langle\psi_i,Q\psi_i\rangle=0$ when $q\notin L_i$, since then $\mathrm{syn}(q)\ne0$ and $b_0\propto\psi_i$.
- If $\phi$ is a unit stabilizer state with $D(L_\phi,L_i)=d$, then by S44620(1) each $|\langle b_z,\phi\rangle|$ is $0$ or $2^{-d/2}$. By Parseval, exactly $2^d$ of them are nonzero.

### Proof of item 1

Put $y_s=\mathrm{syn}(p_s)$ for $i\le s<j$, and $z(S)=\sum_{s\in S}y_s$. By Lemmas 1 and 2,
$$\psi_j=\sum_z c_zb_z,\qquad c_z=2^{-m/2}\sum_{S:\,z(S)=z}\theta_S,\qquad|\theta_S|=1 .$$
Since $\mathrm{syn}$ has kernel $L_i$, the condition "no nonempty $S$ has $\sum_Sp_s\in L_i$" says that the $y_s$ are linearly independent. That in turn says $S\mapsto z(S)$ is injective.
- *Independent.* Every nonzero $c_z$ has a single term, so $|c_z|=2^{-m/2}$. By the last point of Lemma 2, $2^{-m/2}=2^{-D(L_i,L_j)/2}$, so $D(L_i,L_j)=m$. Also $\langle\psi_i,\psi_j\rangle=\langle b_0,\psi_j\rangle=c_0$. Since $z(S)=0$ only for $S=\emptyset$, whose term is $P_\emptyset\psi_i=b_0$ with $\theta_\emptyset=1$, we get $\langle\psi_i,\psi_j\rangle=2^{-m/2}$.
- *Dependent.* The nonzero $c_z$ have $z$ in $\mathrm{span}\{y_s\}$, a space of dimension $r<m$. By Lemma 2, $2^{D(L_i,L_j)}$ coefficients are nonzero, so $D(L_i,L_j)\le r<m$.

In both cases $D(L_i,L_j)\le m$. $\square$

### Lemma 3 (Kac–Murdock–Szegő)

Let $0<\rho<1$ and $T_{st}=\rho^{|s-t|}$ for $0\le s,t\le k$. Every eigenvalue of $T$ lies in $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$. For $\rho=2^{-1/2}$ this is $[3-2\sqrt2,\,3+2\sqrt2]$.

*Proof.* Put $f(\theta)=\sum_{m\in\mathbb Z}\rho^{|m|}e^{im\theta}=\frac{1-\rho^2}{1-2\rho\cos\theta+\rho^2}$. Its range is $[\frac{1-\rho^2}{(1+\rho)^2},\frac{1-\rho^2}{(1-\rho)^2}]=[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$. For $x\in\mathbb C^{k+1}$ let $\hat x(\theta)=\sum_tx_te^{it\theta}$. Then
$$x^*Tx=\sum_{s,t}\bar x_sx_t\rho^{|s-t|}=\frac1{2\pi}\int_0^{2\pi}|\hat x(\theta)|^2f(\theta)\,d\theta,\qquad\|x\|^2=\frac1{2\pi}\int_0^{2\pi}|\hat x(\theta)|^2d\theta ,$$
so the Rayleigh quotient lies in the range of $f$. With $\rho=2^{-1/2}$, $\frac{1-\rho}{1+\rho}=\frac{\sqrt2-1}{\sqrt2+1}=(\sqrt2-1)^2=3-2\sqrt2$, and the upper end is its inverse, $3+2\sqrt2$. $\square$

### Proof of item 2

Let $T_{ij}=2^{-|i-j|/2}$ and $E=G-T$. Both are Hermitian.
- For $|i-j|\le\tau$ the segment between $i$ and $j$ is geodesic. Item 1 gives $G_{ij}=2^{-|i-j|/2}$ for $i\le j$, and Hermitian symmetry gives the same for $i>j$; the diagonal is $1$. So $E_{ij}=0$ there, and $E=G'-T'$, where $G'$ and $T'$ keep only the entries with $|i-j|>\tau$.
- $\|T'\|$ is at most its largest row sum: $2\sum_{m>\tau}2^{-m/2}=2\cdot2^{-(\tau+1)/2}/(1-2^{-1/2})=(4+2\sqrt2)2^{-(\tau+1)/2}$.
- $\|G'\|$ is at most its largest row sum, and $|G_{ij}|\le2^{-D(L_i,L_j)/2}$ (S44620(1)). It is also at most its Frobenius norm.

So $\|E\|\le\varepsilon$, and by Weyl's inequality each eigenvalue of $G$ is within $\varepsilon$ of one of $T$. Lemma 3 places those in $[3-2\sqrt2,3+2\sqrt2]$. $\square$

### Lemma 4 (one random step)

Let $\phi,\psi$ be unit vectors and $P$ uniform over the $2\cdot4^n$ signed Paulis. Then $\mathbb E\,|\langle\phi,R_P\psi\rangle|^2=\frac12\big(|\langle\phi,\psi\rangle|^2+2^{-n}\big)$.

*Proof.* $|\langle\phi,R_P\psi\rangle|^2=\frac12|\langle\phi,\psi\rangle-i\langle\phi,P\psi\rangle|^2$. The cross term is linear in $P$ and averages to $0$ over the sign of $P$. For the square term, write $Q$ for the $4^n$ unsigned Paulis $W(q)$. Then $4^{-n}\sum_QQAQ=2^{-n}\mathrm{tr}(A)\,I$ for every matrix $A$: for $A=W(q')$, half of the $Q$ commute with it and half anticommute unless $q'=0$, and the $W(q')$ span all matrices. So $\mathbb E|\langle\phi,P\psi\rangle|^2=\langle\phi|\,4^{-n}\sum_QQ|\psi\rangle\langle\psi|Q\,|\phi\rangle=2^{-n}$. $\square$

### Proof of item 3

Put $\lambda=\lceil\log_2(k+1)\rceil\ge1$, so $k+1\le2^\lambda<2(k+1)$, and $\tau=\lambda+15$. Let $n\ge2\lambda+24$. Write $\mathcal F_t$ for the information in $P_0,\dots,P_{t-1}$; $\psi_t$ and $L_t$ are $\mathcal F_t$-measurable, and the vector of a uniform signed Pauli is uniform on $\mathbb F_2^{2n}$.

*Short segments.* Fix $i$ and a nonempty $S\subseteq\{i,\dots,i+\tau-1\}$. The $p_s$, $s\in S$, are independent of $\mathcal F_i$, so $\sum_Sp_s$ is uniform and independent of $L_i$. Hence $\Pr[\sum_Sp_s\in L_i]=2^n/4^n=2^{-n}$. A union bound over at most $(k+1)2^\tau\le2^{2\lambda+15}$ pairs $(i,S)$ shows: with probability at least $1-2^{2\lambda+15-n}\ge1-2^{-9}$, every segment of length at most $\tau$ is geodesic, by item 1.

*Long segments.* Fix $i$ and put $a_m=\mathbb E|G_{i,i+m}|^2$. Conditioning on $\mathcal F_{i+m-1}$, Lemma 4 with $\phi=\psi_i$ and $\psi=\psi_{i+m-1}$ gives $a_m=\frac12(a_{m-1}+2^{-n})$ with $a_0=1$. So $a_m=2^{-m}+(1-2^{-m})2^{-n}\le2^{-m}+2^{-n}$, and
$$\mathbb E\sum_{|i-j|>\tau}|G_{ij}|^2\le2\sum_{i=0}^{k}\Big(\sum_{m>\tau}2^{-m}+k\,2^{-n}\Big)\le2\big((k+1)2^{-\tau}+(k+1)^22^{-n}\big)\le2(2^{-15}+2^{-24}).$$
By Markov's inequality, $\sum_{|i-j|>\tau}|G_{ij}|^2<2^{-9}$ fails with probability at most $2^{9}\cdot2(2^{-15}+2^{-24})<2^{-4.9}$.

*Conclusion.* With probability at least $1-2^{-9}-2^{-4.9}>\frac{15}{16}$, both events hold. Then item 2 applies with
$$\varepsilon\le(4+2\sqrt2)2^{-8}+2^{-4.5}<0.0267+0.0442=0.0709 .$$
Here $\tau+1\ge17$, so $2^{-(\tau+1)/2}\le2^{-8}$. The eigenvalues lie in $[0.1715-0.0709,\,5.8285+0.0709]\subseteq[\frac1{10},6]$, and the list is its own frame, of $k+1$ states.

If $n<2\lambda+24$, the $2^n$ computational basis states form an orthonormal frame of the whole space, with $2^n\le2^{2\lambda+23}<2^{25}(k+1)^2$. $\square$

## Remarks

- **What item 3 gives.** For random rotation walks, the conclusion of HF (S43742) holds with $C=2$: a frame of at most $2^{25}t^2$ states for a list of $t=k+1$ states, with smallest Gram eigenvalue at least $\frac1{10}$. This is stronger than HF_qp (S44101).
- **These walks are the drifting chains.** Consecutive states are at distance at most $1$. So for every $\tau>1$, a rotation walk is $\tau$-cohesive in the sense of S45300:
  - In a partition of its Lagrangians into two or more classes, the walk steps from some class $P$ to another class $P'$, say from $L_i$ to $L_{i+1}$.
  - The pairing rank $a$ does not increase when either space shrinks, and $a(\Lambda,\Lambda')=D(\Lambda,\Lambda')$ for Lagrangians. So $a(K_P,K_{P'})\le a(L_i,L_{i+1})\le1<\tau$.
  - In item 3 the walk may have length up to $2^{n/2-12}$, far beyond the length $n$ of any geodesic. So it is not one geodesic chain. Item 3 needs no locality at all: the Paulis are arbitrary.
- **Mechanism.** The Gram matrix is exactly the Kac–Murdock–Szegő matrix with $\rho=2^{-1/2}$ on every geodesic segment (item 1). The rotation $R_P$ keeps half the weight on the current state and moves half to an orthogonal state $P\psi_t$. Along a geodesic these orthogonal pieces never recombine, so the overlaps decay at the fixed rate $2^{-1/2}$ per step, and Lemma 3 bounds the spectrum. Gershgorin applied to the list itself fails, since consecutive overlaps are $2^{-1/2}$: the gain comes from the exact Toeplitz structure, not from small entries.
- **Not covered.**
  - (a) Walks with Pauli corrections between rotations, $\psi_{t+1}=Q_tR_{P_t}\psi_t$. Every chain with steps of distance $1$ has this form. The corrections change the overlaps on geodesic segments to $2^{-m/2}$ times a phase, or to $0$, and the Toeplitz structure is lost.
  - (b) Coherent walks that are not locally geodesic, or whose far pairs come close, in an adversarial pattern.

  For (a), a heuristic: random corrections make far overlaps vanish with high probability, so random corrected walks should be close to orthonormal. This is not proved here.
