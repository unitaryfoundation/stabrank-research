# 02. Calibration: constant exponents for $S_{\rm opt}(k)$ and the literature

Task: calibrate the adversary for polynomial rank-extent (card S42120).
$S_{\rm opt}(k)=\sup\{\xi(v)/\|v\|^2:\chi(v)\le k\}$.

## A. Literature

Searched 2026-12-02 (eight web queries, plus reading the pages below). Statements used:

- **[BBCCGH]** Bravyi, Browne, Calpin, Campbell, Gosset, Howard, *Simulation of quantum circuits by low-rank stabilizer decompositions*, arXiv:1808.00128 (Quantum 3, 181, 2019).
  - Prop. 1 (Sec. 2.1, proof Sec. 6.4): if each $\psi_j$ is a state of at most three qubits, then $\xi(\psi_1\otimes\cdots\otimes\psi_L)=\prod_j\xi(\psi_j)$. The paper says it is open whether $\xi$ is multiplicative in general.
  - Prop. 2: for a Clifford magic state, $\xi=F^{-1}$.
  - Eqs. (31), (33): $F(CCZ)=|\langle+^{3}|CCZ\rangle|^2=9/16$ and $\xi(CCZ)=16/9$. Eq. (32): $F(T)=\cos^2(\pi/8)$, so $\xi(T)=4-2\sqrt2\approx1.1716$.
  - Fig. 6: $\chi(T^{\otimes t})=t$ for $2\le t\le4$. The text says the computational search stops at $\chi(T^{\otimes6})=7$, $\chi(T^{\otimes7})\le12$. The visible text gives no stabilizer rank of $CCZ^{\otimes m}$.
- **[HHG]** Heimendahl, Heinrich, Gross, *Stabilizer extent is not multiplicative*, arXiv:2007.04363 (Quantum 5, 400, 2021). This is the source checked. The same authors' *The axiomatic and the operational approaches to resource theories of magic do not coincide* has id arXiv:2011.11651 from memory, not checked, and was not used.
  - Thm. 1: for dictionary sequences whose size grows subexponentially in the dimension, $\Pr[\xi(\psi\otimes\psi^*)<\xi(\psi)\xi(\psi^*)]\ge1-o(1)$ for Haar-random $\psi$ of large $n$. So extent is strictly submultiplicative in high dimension.
  - The dual form they use: $\xi(\psi)=\max\{|\langle y|\psi\rangle|^2:\ |\langle s|y\rangle|\le1\ \forall s\}$. They prove only $\xi\ge1/F$ in general.
- **[SL]** Sinha, Lovitz, *Improved bounds on stabilizer extent and Clifford rank*, arXiv:2610.06819. The abstract states $\chi\le k\Rightarrow\xi\le2^{O(\sqrt{k\log(k+1)})}$, with the constant $12$ in the form $2^{12\sqrt{k\log_2 2k}}$ as recorded in the brief. It also gives the $\Omega(n^2/\log n)$ quadratic-phase rank of $\mathrm{AND}_n$. No lower-bound examples or separations appear in the abstract.
- **[D]** Dutt, *A note on tomography of states with low stabilizer rank*, arXiv:2610.03658. The abstract gives $\xi\le2^{O(k)}$ at rank $k$, improving $k^{O(k)}$. The sharp form $2^k-1$ quoted in the brief is not on the abstract page and I have not checked it.
- **[MT]** Mehraban, Tahmasbi, arXiv:2410.24202: constant stabilizer rank implies constant stabilizer fidelity, existentially. arXiv:2503.04101 (Barnes–Wall lattices) proves the first quantitative fidelity bound from rank.
- **Not found.** I found no lower bound on $S_{\rm opt}(k)$ beyond the ones implied by tensor powers. I found no published rank–extent separation, and no exact extents of $C^{l}Z$ states for $l\ge3$. arXiv:2512.19657 (Erew–Goldstein, extremal magic) and arXiv:2502.17550 (maximal two-qubit magic) treat stabilizer Rényi entropy and fidelity orbits, not rank against extent.

## B. Constant exponents

**Prop. B1 (transfer).** Let $\psi$ be a non-stabilizer state on at most 3 qubits with $\chi(\psi)=k$. Then $S_{\rm opt}(k^m)\ge\xi(\psi)^m$ for every $m$. Hence, with $\beta=\log\xi(\psi)/\log k$, $S_{\rm opt}(K)\ge\xi(\psi)^{-1}K^{\beta}$ for all $K\ge1$.

*Proof.* $\chi(\psi^{\otimes m})\le k^m$ (multiply the decompositions), and $\xi(\psi^{\otimes m})=\xi(\psi)^m$ by [BBCCGH, Prop. 1]. $S_{\rm opt}$ is nondecreasing in $k$. Take $m=\lfloor\log_kK\rfloor$, so that $k^m\le K<k^{m+1}$ and $\xi^m\ge\xi^{-1}K^\beta$. $\square$

**Prop. B2 (lower bound by fidelity, standard).** $\xi(v)\ge1/F(v)$ for unit $v$.

*Proof.* If $v=\sum c_is_i$, then $1=\sum c_i\langle v|s_i\rangle\le\|c\|_1\sqrt F$. $\square$

**Prop. B3 (CCZ: $\beta=\log_2(16/9)\approx0.830$, confirmed).** $|CCZ\rangle=\frac1{\sqrt2}(|0\rangle|{+}{+}\rangle+|1\rangle CZ|{+}{+}\rangle)$ is a sum of two stabilizer states. It is not a stabilizer state, since $F=9/16<1$. So $\chi=2$. With $\xi=16/9$ [BBCCGH, Eq. (31)], Prop. B1 gives $S_{\rm opt}(K)\ge\frac9{16}K^{0.830}$. This beats the ledger's $k^{0.576}$ from $T^{\otimes m}$.

### B.1 Normal form of rank-2 states

**Lemma B4.** Let $s_1,s_2$ be distinct stabilizer states, not equal up to phase. Then a Clifford $U$ and phases $g_1,g_2$ give one of the following.
- (N$_j$) $Us_1=g_1|0^n\rangle$ and $Us_2=g_2|{+}^j0^{n-j}\rangle$ with $1\le j\le n$, when $|\langle s_1|s_2\rangle|=2^{-j/2}\ne0$.
- (O$_j$) $Us_1=g_1|0^n\rangle$ and $Us_2=g_2|1\rangle|{+}^j0^{n-1-j}\rangle$, when $\langle s_1|s_2\rangle=0$.

*Proof.* Map $s_1$ to $|0^n\rangle$. Then $s_2=g\,2^{-j/2}f\,1_A$, where $A=c+L$ is affine with $\dim L=j$ and $f=i^{l}(-1)^{q}$, with $l$ linear and $q$ quadratic (Dehaene–De Moor). CNOT circuits act as $GL(n,2)$ on basis labels, and diagonal Cliffords (products of $S$, $Z$, $CZ$) multiply by an arbitrary $i^{l'}(-1)^{q'}$. Both fix $|0^n\rangle$.
- If $\langle s_1|s_2\rangle\ne0$, then $0\in A$, so $A=L$. Move $L$ to $\mathrm{span}(e_1,\dots,e_j)$ and cancel $f$ by a diagonal Clifford.
- If $0\notin A$, move $c$ to $e_1$ and $L$ into $\mathrm{span}(e_2,\dots,e_{j+1})$. On $e_1+L$ a diagonal Clifford realizes any $i^{l}(-1)^{q}$ in the remaining coordinates, so $f$ cancels up to a constant. $\square$

So every rank-2 state is Clifford-equivalent, up to $|0\rangle$ padding, to $v=a|0^j\rangle+b|{+}^j\rangle$ (type N$_j$, $j$ qubits) or to $v=a|0\rangle|0^j\rangle+b|1\rangle|{+}^j\rangle$ (type O$_j$, $j+1$ qubits).

**Prop. B5 (types other than N$_3$ have $\xi\le2$).** Let $v$ be a unit vector of type O$_j$ (any $j$), N$_1$ or N$_2$. Then $\xi(v)\le2$.

*Proof.*
- O$_j$: $s_1\perp s_2$ and $|a|^2+|b|^2=1$, so $(|a|+|b|)^2\le2$.
- N$_1$: a one-qubit state, and $\xi\le2$ from the computational basis.
- N$_2$: $\mathrm{span}\{|00\rangle,|{+}{+}\rangle\}$ also contains the stabilizer state $|00\rangle-|{+}{+}\rangle=\frac12(1,-1,-1,-1)$, with phase $(-1)^{x_1+x_2+x_1x_2}$. So $e_1=|00\rangle$, $e_2=-|{+}{+}\rangle$, $e_3=|{+}{+}\rangle-|00\rangle$ are unit vectors with pairwise inner products $-\frac12$ and $e_1+e_2+e_3=0$: a real Mercedes frame. In the complexified plane it is a tight frame with $\sum_i|e_i\rangle\langle e_i|=\frac32 I$. The coefficients $c_i=\frac23\langle e_i|v\rangle$ satisfy $\|c\|_1^2\le3\|c\|_2^2=3\cdot\frac23=2$. $\square$

**Lemma B6 (Gauss sums of stabilizer phases).** Let $\phi$ be a stabilizer state whose support $A\ni0$ is a linear space of dimension $d$. Normalize $\phi=2^{-d/2}f\,1_A$ with $f(0)=1$, and put $G=\sum_{x\in A}f(x)$. In coordinates, $f=i^{Q}$ with $Q(x+y)=Q(x)+Q(y)+2B(x,y)\bmod4$ for a symmetric $\mathbb F_2$-bilinear $B$. Then $|G|^2=2^d\sum_{h\in\mathrm{Rad}B}i^{Q(h)}$, which is $0$ or $2^{2d-r}$ with $r=\mathrm{rk}\,B$. Moreover:
- $r=0$: $G=2^d$;
- $r=1$: $G\in2^{d-1}\{1+i,\,1-i\}$;
- $r=2$: $G\in2^{d-1}\{\pm1,\pm i\}$;
- $r\ge3$: $|G|\le2^{d-3/2}$.

*Proof.* Write $Q=l+2q$ with $l=\sum c_ix_i$ computed in $\mathbb Z_4$ and $q$ quadratic over $\mathbb F_2$. From $x\oplus y=x+y-2xy$ coordinatewise, $Q(x+y)-Q(x)-Q(y)=2B(x,y)$ with $B=\sum_{c_i\,\rm odd}x_iy_i+b_q$.
- Then $|G|^2=\sum_h\sum_y i^{Q(y+h)-Q(y)}=2^d\sum_{h\in\mathrm{Rad}}i^{Q(h)}$. On $\mathrm{Rad}$, $i^Q$ is a homomorphism into $\{\pm1\}$, so the sum is $|\mathrm{Rad}|$ or $0$.
- If $G\ne0$, then $Q|_{\mathrm{Rad}}\equiv0$. For $r=0$ this gives $G=2^d$.
- For $r=1$, write $B=\lambda\otimes\lambda$ and choose $e_1$ with $\lambda(e_1)=1$. Then $Q(x_1e_1+h)=Q(x_1e_1)$ for $h\in\ker\lambda=\mathrm{Rad}$, and $Q(e_1)\equiv B(e_1,e_1)=1\pmod2$. So $G=2^{d-1}(1+i^{Q(e_1)})$.
- For $r\ge2$, $G\in\mathbb Z[i]$ with $|G|^2=2^{2d-r}$ (or $G=0$). In $\mathbb Z[i]$ the prime $2$ is $-i(1+i)^2$ and factorization is unique, so every element of norm $2^k$ is a unit times $(1+i)^k$. For $r=2$, $k=2d-2$ is even and $(1+i)^{2d-2}=(2i)^{d-1}$, so $G\in2^{d-1}\{\pm1,\pm i\}$; for $r=3$, $d=3$, $G$ is a unit times $(1+i)^3$, of modulus $2\sqrt2$ and argument an odd multiple of $\pi/4$ (used in Prop. B8). (Correction after referee `04-referee-S42214.md`, issue 1.) $\square$

For $v=|0^j\rangle+z|{+}^j\rangle$ and $t=2^{-j/2}$ this gives
$$\langle\phi|v\rangle=2^{-d/2}(1+zt\bar G)\quad(0\in A),\qquad |\langle\phi|v\rangle|\le 2^{d/2}t|z|\quad(0\notin A).\qquad(\ast)$$

**Prop. B7 ($T$ on one leg of $CCZ$: $\xi=2$).** Let $w=\frac1{\sqrt2}(|000\rangle+e^{i\pi/4}|1{+}{+}\rangle)$. It is Clifford-equivalent to $(T\otimes I\otimes I)|CCZ\rangle$ by the map of Lemma B4. Then $\chi(w)=2$, $F(w)=\frac12$ and $\xi(w)=2$, so Prop. B1 gives $\beta=1$.

*Proof.* Write a stabilizer $\phi=|0\rangle\phi_0+|1\rangle\phi_1$.
- If one branch vanishes, $|\langle\phi|w\rangle|^2\le\frac12$, with equality at $|000\rangle$.
- Otherwise $\phi_b=\psi_b/\sqrt2$ with $\psi_1=i^kP\psi_0$ for a Pauli $P$. Then $\langle\phi|w\rangle=\frac12(\alpha+\omega'\beta)$ with $\alpha=\langle\psi_0|00\rangle$, $\beta=\langle\psi_0|{+}{+}\rangle$ after absorbing $Z$'s, and $\omega'\in e^{i\pi/4}\{\pm1,\pm i\}$.
- By ($\ast$) with $j=2$, $z=\omega'$ and Lemma B6, the largest value of $\frac14|\alpha+\omega'\beta|^2$ is $\frac14(\frac54+\frac1{\sqrt2})\approx0.489$, at $\psi_0=|00\rangle$. The other cases give $0.427$, $0.364$ and $0.213$.
- So $F=\frac12$, hence $\xi\ge2$ by Prop. B2. The defining decomposition gives $\xi\le2$. $\square$

### B.2 The main example: $\beta=\log_2(12/5)\approx1.263$

**Prop. B8.** Let $z=e^{3\pi i/4}$ and $v=|000\rangle+z|{+}{+}{+}\rangle$, so $\|v\|^2=2+2t\cos\frac{3\pi}4=\frac32$ with $t=2^{-3/2}$. Then $\chi(v)=2$, $F(v/\|v\|)=\frac5{12}$, and $\xi(v/\|v\|)=\frac{12}5$. Hence
$$S_{\rm opt}(2^m)\ge(12/5)^m,\qquad S_{\rm opt}(K)\ge\tfrac5{12}K^{\log_2(12/5)}=\tfrac5{12}K^{1.2630\ldots}.$$
So $S_{\rm opt}(k)$ grows faster than linearly in $k$ along this family.

*Proof of $F$.* Note $zt=(-1+i)/4$. By ($\ast$) we need $\max|\langle\phi|v\rangle|^2$; the cases are $d=\dim A\le3$ and $r\le d$.
- $r=0$:
  - $d=0$ ($\phi=|000\rangle$): $|1+zt|^2=\frac58$.
  - $d=3$ ($|{+}{+}{+}\rangle$): $|t+z|^2=\frac58$.
  - $d=1,2$: $\frac12|1+2zt|^2=\frac14|1+4zt|^2=\frac14$.
- $r=1$, $\bar G=2^{d-1}(1\mp i)$:
  - $d=1$: $\frac12(\frac54+\cos(\frac{3\pi}4\pm\frac\pi4))\le\frac58$.
  - $d=2$: $\frac14(2+2\cos)\le\frac12$.
  - $d=3$: $\frac18(5+4\cos)\le\frac58$, since the cosines are $\cos\pi$ and $\cos\frac\pi2$.
- $r=2$, $\bar G=2^{d-1}u$ with $u^4=1$:
  - $d=2$: $\frac14(\frac32+\sqrt2\cos(\frac{3\pi}4+\arg u))\le\frac58$.
  - $d=3$: $\frac18(3+2\sqrt2\cos(\cdot))\le\frac58$.
- $r=3$ ($d=3$, $|G|=2\sqrt2$, phase an odd multiple of $\pi/4$, because $G\in\mathbb Z[i]$ and $|G|^2=8$): $\frac18|1+e^{i\theta}|^2\le\frac12$.
- $G=0$: $2^{-d}\le\frac12$. $0\notin A$: $\le2^dt^2\le\frac12$ since $d\le2$.

So $\max|\langle\phi|v\rangle|^2=\frac58$, and $F=\frac58/\frac32=\frac5{12}$. Prop. B2 gives $\xi\ge\frac{12}5$.

*Proof of $\xi\le12/5$ (a certificate).* The permutations $|x\rangle\mapsto|Mx\rangle$, $M\in GL(3,2)$, are Cliffords fixing $v$. Their fixed space is $V=\mathrm{span}\{|000\rangle,|{+}{+}{+}\rangle\}$. Averaging over the group, $\mathbb E_g\,g\phi=P_V\phi$, and $\langle g\phi|v\rangle=\langle\phi|v\rangle$. Take three maximizers:
- $\phi_A=|000\rangle$;
- $\phi_E=\frac12(-1)^{x_1+x_2+x_1x_2}$ on $\mathrm{span}(e_1,e_2)$, with $G=-2$;
- $\phi_F=2^{-3/2}i^{x_1+x_2}$, with $G=4i$.

In the basis $(|000\rangle,|{+}{+}{+}\rangle)$, the vectors $w_X=\langle\phi_X|v\rangle P_V\phi_X$ are
$$w_A=\tfrac{3+i}4(1,0),\quad w_E=\tfrac{3-i}4\left(\tfrac57,-\tfrac{3\sqrt2}7\right),\quad w_F=\left(\tfrac5{14},\tfrac{-6+7i}{14\sqrt2}\right).$$
Here $P_V\phi=(a-b)|000\rangle+2\sqrt2\,b|{+}{+}{+}\rangle$ with $a=\phi(0)$ and $b=a(G-1)/7$. Solving gives exactly
$$w_A+\tfrac75w_E+\tfrac{42}5w_F=\tfrac92\,v .$$
Expanding each $P_V\phi_X$ as a group average writes $v$ as a combination of maximizers $s$ with coefficients $\mu_s\langle s|v\rangle$, $\mu_s\ge0$, $\sum\mu_s=\frac29(1+\frac75+\frac{42}5)=\frac{12}5$. Then
$$\|c\|_1=\tfrac{12}5\sqrt{5/8},\qquad \|c\|_1^2/\|v\|^2=\tfrac{144}{25}\cdot\tfrac58\cdot\tfrac23=\tfrac{12}5 .$$

*Rank.* $v$ is a sum of two stabilizer states, and $F<1$, so $\chi=2$. The scaling then follows from Prop. B1. $\square$

Checks done by hand: (i) the three linear equations (imaginary part of the first coordinate, both parts of the second) give $\mu_E=\frac75\mu_A$ and $\mu_F=\frac{42}5\mu_A$, with $\lambda=\frac92\mu_A$ consistent across all four real equations; (ii) $|\langle\phi_X|v\rangle|^2=\frac58$ for $X=A,E,F$.

Remark. Within the N$_3$ family $|000\rangle+re^{i\psi}|{+}{+}{+}\rangle$, the point $r=1$, $\psi=3\pi/4$ is a local minimum of $F$. At it the active constraints are $|000\rangle$, $|{+}{+}{+}\rangle$ and the $r\in\{1,2\}$ states, and first-order variation of $r$ or $\psi$ raises one of them. This is a local check only, not a global optimum.

**Prop. B9 (largest extent of a rank-2 state on at most 3 qubits).** Let $M_2=\sup\{\xi(v):\chi(v)\le2,\ v\text{ unit on}\le3\text{ qubits}\}$. Then
$$\tfrac{12}5\le M_2\le\frac{2}{1-2^{-3/2}}\approx3.094.$$
Every rank-2 state of type O$_j$, N$_1$ or N$_2$ has $\xi\le2$, so only type N$_3$ can exceed $2$. If the bound $\xi\le2^k-1$ quoted in the brief holds, then $M_2\le3$.

*Proof.* The lower bound is Prop. B8 and the type split is Prop. B5. For N$_3$, write $v=a|000\rangle+b|{+}{+}{+}\rangle$ with $\|v\|^2=|a|^2+|b|^2+2t\,\mathrm{Re}(\bar ab)\ge|a|^2+|b|^2-2t|a||b|$. The ratio $(|a|+|b|)^2/\|v\|^2$ is largest at $|a|=|b|$, where it equals $2/(1-t)$ with $t=2^{-3/2}$. $\square$

The exact value of $M_2$ is open here. The candidate points are N$_3$ states where $\xi>1/F$ might hold. One LP over the 1080 three-qubit stabilizer states per point would settle it; I did not run one (no shell).

**Prop. B10 (a 4-qubit rank-2 state with $\xi=8/3$, multiplicativity not known).** Let $v_4=(|0^4\rangle-|{+}^4\rangle)/\sqrt{3/2}$. Then $\chi(v_4)=2$, $F(v_4)=\frac38$ and $\xi(v_4)=\frac83$.

More generally, for $j\ge4$ the state $v_j\propto|0^j\rangle-|{+}^j\rangle$ has $\xi(v_j)=2/(1-2^{-j/2})$, which decreases in $j$.

*Proof.* By ($\ast$) with $z=-1$ and $t=2^{-j/2}\le\frac14$, together with Lemma B6:
- $r=0$: $2^{-d}(1-2^dt)^2\le(1-t)^2$ (convex in $2^d$; equality at $d=0$ and $d=j$).
- $r=1$: $2^{-d}-t+t^22^{d-1}\le\frac12$.
- $r=2$: $\le(2^{-d/2}+t2^{d/2-1})^2\le(\frac12+t)^2$.
- $r\ge3$: $\le(2^{-3/2}+t)^2$.
- $G=0$ or $0\notin A$: $\le\frac12$.

For $t\le\frac14$ all of these are at most $(1-t)^2$. So $F=(1-t)^2/(2-2t)=(1-t)/2$, and the defining decomposition gives $\xi\le4/(2-2t)$. $\square$

If $\xi(v_4^{\otimes m})=(8/3)^m$, then $\beta\ge\log_2(8/3)\approx1.415$. [BBCCGH, Prop. 1] does not cover 4 qubits, and [HHG] shows multiplicativity can fail in high dimension. Proving it needs $\max_s|\langle s|y^{\otimes m}\rangle|=(1-t)^m$ for $y=|0^4\rangle-|{+}^4\rangle$, which is stabilizer alignment of $y$. That is open. Note that the triangle inequality gives only $(1+t)^m$; the sign cancellation is what matters.

### B.3 Caps on what tensor powers can give

**Prop. B11.**
(a) With the naive rank bound $\chi(\psi^{\otimes m})\le\chi(\psi)^m$ and a rank-2 seed on at most 3 qubits, $\beta\le\log_2M_2\le\log_2 3.094\approx1.63$, or $\le\log_23\approx1.585$ under $\xi\le2^k-1$.
(b) For a rank-$k$ seed on $n$ qubits, $\beta\le\log_2\xi(\psi)/\log_2k\le n/\log_2k$, since $\xi\le(\sum_x|\psi_x|)^2\le2^n$.
(c) Products of different seeds never beat the best single seed, because $\beta$ is a ratio of additive quantities.
(d) There is no unconditional constant cap. If $\psi$ has at most 3 qubits and $\chi(\psi^{\otimes m})=2^{o(m)}$, then $S_{\rm opt}$ is superpolynomial by Prop. B1. Conversely [SL] forces $\chi(\psi^{\otimes m})=\Omega((m\log\xi(\psi))^2/\log m)$, which is the source of the $n^2/\log n$ bound.
So any constant cap on $\beta$ over all tensor-power families is equivalent in strength to exponential lower bounds $\chi(\psi^{\otimes m})\ge2^{cm}$. With $c_\psi$ the true rate, $\beta(\psi)=\log_2\xi(\psi)/c_\psi$.

*Proof.* (a) and (b) are immediate. (d): with $\xi$ multiplicative, $\xi(\psi)^m\le S_{\rm opt}(\chi(\psi^{\otimes m}))\le2^{12\sqrt{\chi\log_2 2\chi}}$. $\square$

Routes to a larger $\beta$ (not done):
1. Rank savings: $\chi(v^{\otimes2})\le3$ for the state of Prop. B8 would give $\beta\ge\log_3(144/25)\approx1.59$. The $T$-type trick fails, because $|0^6\rangle-i|{+}^6\rangle$ and $|0^3{+}^3\rangle+|{+}^30^3\rangle$ are not stabilizer states.
2. Rank-3 seeds on 3 qubits with $\xi>4.0$.
3. Stabilizer alignment of $v_4$.

## C. Restricted dictionaries

**Prop. C1 (the delta in full-support phases).** Let $\mathcal P_{\rm fs}$ be the dictionary of full-support stabilizer states on $\ell$ qubits. Let $\chi_{\rm fs}$ and $\xi_{\rm fs}$ be rank and extent with respect to it, so $\chi_{\rm fs}(|0^\ell\rangle)=\mathrm{fs}(|0^\ell\rangle)=\mathrm{ph}_{\mathbb F_2^\ell}(\delta_0)$ ([[S39400]]). Then:
- $\xi_{\rm fs}(|0^\ell\rangle)=2^\ell$;
- $\Omega(\ell^2/\log\ell)\le\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$.

Consequently $S^{\rm fs}_{\rm opt}(k)\ge2^{A(k)}$ with $A$ as in [[S39400]]. This gives at least $S^{\rm fs}_{\rm opt}(k)\ge k^2/4$.

*Proof.*
- Extent lower bound: every full-support stabilizer $\phi$ has $|\langle\phi|0^\ell\rangle|^2=2^{-\ell}$, so $F_{\rm fs}=2^{-\ell}$, and Prop. B2 holds for any dictionary.
- Extent upper bound: $|0^\ell\rangle=\sum_a2^{-\ell/2}\phi_a$ with $\phi_a=2^{-\ell/2}(-1)^{a\cdot x}$, so $\|c\|_1^2=2^\ell$.
- Rank upper bound: on each pair of bits, $[x_1=x_2=0]=\frac12(1+(-1)^{x_1+x_2+x_1x_2})$. Multiplying over pairs (and using $\frac12(1+(-1)^{x})$ for an odd leftover bit) gives $2^{\lceil\ell/2\rceil}$ quadratic phases.
- Rank lower bound: [SL] AND bound, ledger [[S2303]]. $\square$

**Paragraph (task C).** I found no superpolynomial lower bound on $S_{\rm opt}$ for any natural restricted dictionary, either in the literature searched or in the ledger.
- Full-support phases. The delta gives exactly $S^{\rm fs}_{\rm opt}(k)\ge2^{A(k)}$, with $A(k)\ge2\log_2k-O(1)$ by pairing and $A(k)=O(\sqrt{k\log k})$ by the AND bound. A superpolynomial restricted separation along this family is therefore equivalent to $\mathrm{fs}(|0^\ell\rangle)=2^{o(\ell)}$, and it is polynomial if $\mathrm{fs}(|0^\ell\rangle)=2^{\Theta(\ell)}$.
- [[S39404]] ($\mathrm{QUP}_\gamma$, $\gamma<\frac12$) conjectures only $\mathrm{fs}(|0^\ell\rangle)\ge(\ell/C')^{1/\gamma}$, a superquadratic but still polynomial lower bound. Even if true it would leave $A(k)=O(k^\gamma)$, and so would not decide whether $S^{\rm fs}_{\rm opt}$ is polynomial.
- The ledger's barriers on S39404 cap code-valued uncertainty certificates at $\gamma=\frac12$ (S40761, S41000). Its round 39 found full-support ranks of Dicke states near $2^{n/2}$ (S4481).
- Nothing better than the pairing bound $2^{\lceil\ell/2\rceil}$ is recorded for $\delta_0$. Whether $\mathrm{fs}(|0^\ell\rangle)$ is $2^{\Omega(\ell)}$ is open. A subexponential upper bound would give a superpolynomial restricted rank–extent gap.
- Product-state dictionary: nothing found.

## Summary

1. CCZ is confirmed: $\chi=2$ and $\xi=16/9$ ([BBCCGH] Eq. 31, multiplicativity by Prop. 1 for $\le3$-qubit factors), giving $S_{\rm opt}(K)\ge\frac9{16}K^{0.830}$.
2. New (Prop. B8): $v=|000\rangle+e^{3\pi i/4}|{+}{+}{+}\rangle$ has $\chi=2$ and $\xi=1/F=12/5$, proved exactly by a fidelity case analysis plus a $GL(3,2)$-symmetric decomposition certificate. So $S_{\rm opt}(K)\ge\frac5{12}K^{\log_2(12/5)}=\frac5{12}K^{1.263}$: superlinear.
3. $T$ on one leg of CCZ: $\xi=2$ exactly, giving $\beta=1$ (Prop. B7). Every rank-2 state except type $|0^3\rangle+z|{+}^3\rangle$ has $\xi\le2$ (normal form, Lemma B4).
4. The largest extent of a rank-2 state on at most 3 qubits lies in $[12/5,\ 2/(1-2^{-3/2})\approx3.09]$ (Prop. B9). One LP would settle it.
5. On 4 qubits, $|0^4\rangle-|{+}^4\rangle$ has $\xi=8/3$ exactly at rank 2. Stabilizer alignment (open) would give $\beta=\log_2(8/3)\approx1.415$.
6. Caps: rank-2 seeds with the naive rank bound give $\beta\le\log_23.09$ (or $\log_23$ under $\xi\le2^k-1$). No unconditional cap exists: a constant cap is as strong as exponential tensor-power rank lower bounds.
7. Literature: no superpolynomial or even superlinear rank–extent separation found. [HHG] (arXiv:2007.04363): extent is not multiplicative in high dimension. [SL] (arXiv:2610.06819): $2^{O(\sqrt{k\log k})}$. [D] (arXiv:2610.03658): $2^{O(k)}$.
8. Restricted dictionary: in full-support phases $\xi_{\rm fs}(|0^\ell\rangle)=2^\ell$ and $\Omega(\ell^2/\log\ell)\le\mathrm{fs}(|0^\ell\rangle)\le2^{\lceil\ell/2\rceil}$. This gives $S^{\rm fs}_{\rm opt}(k)\ge k^2/4$. Along this family the bound would be superpolynomial if and only if $\mathrm{fs}(|0^\ell\rangle)=2^{o(\ell)}$. S39404 conjectures only a superquadratic lower bound.
