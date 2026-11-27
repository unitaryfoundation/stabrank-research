# Line 13, adversary: few-term approximations of $T^{\otimes m}$ and necessary conditions

2026-11-26. Round 64, wave 2. Card block S41660–S41679. Pure reasoning, no computation, nothing refereed.

## 0. Status

No construction. I found no family of $2^{o(m)}$ stabilizer states that approximates $T^{\otimes m}$ at constant error, no improvement on the sparsification exponent $\log_2\xi\approx0.2284$, and no near miss beyond a factor $2$ in rank. I also proved no lower bound beyond the literature for unrestricted spans. What the adversary's search produced:

- **The right invariant (Theorem 6.1, PROVED).** With $\varrho_m=\min_W\dim W/\mathrm{cap}_W(T^{\otimes m})$ over stabilizer spans $W$: $(1-\delta^2)\varrho_m\le\chi_\delta(T^{\otimes m})\le2\delta^{-2}\varrho_m$ for every $\delta\in(0,1)$, and $\varrho$ is submultiplicative. So approximate rank at constant error has a rate $\alpha^*=\lim\frac1m\log_2\varrho_m\le\log_2\xi$ that does not depend on $\delta$, approximate rank is submultiplicative up to a constant with no accumulation of error, and the goal is equivalent to the capture bound $\mathrm{cap}_W(T^{\otimes m})\le\dim W\cdot m^{-2-\epsilon}$ for **all** stabilizer spans, including those far from $T^{\otimes m}$.
- **The adversary's finite task (Question SA$_T$, OPEN).** A span beats sparsification if and only if its capture is superadditive, $\mathrm{cap}_W(T^{\otimes n})>F^n\dim W$. One such $W$ at one $n$ lowers the exponent. None found; first open case $n=5$, $\dim W=2$.
- **Restricted lower bounds (PROVED).** Capture is subadditive for every sub-family of the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$ with arbitrary coefficients (Theorem 5.5′: at least $(1-\delta^2)\xi^m$ terms, so sparsification is optimal there up to a factor $2$), for spans with an orthonormal stabilizer basis, for pairs of product stabilizer states, and for $n\le4$. It fails for general targets (a 4-qubit example with stabilizer fidelity $\frac38$).
- **Near misses (Proposition 2.1, PROVED).** A stabilizer span containing any $aT^{\otimes m}+b(ZT)^{\otimes m}$ with $a\ne\pm b$ has at least $\frac12\chi(T^{\otimes m})$ generators; the points of the plane other than $T^{\otimes m}$ that can lie in a smaller span are $\mathbb Q(i)$-rational, at distance $|t-\zeta|/\sqrt{2(1+|t|^2)}$. Example at $m=3$: two stabilizer states at distance $0.331$ from $T^{\otimes3}$ (rank $3$).
- **Necessary conditions N1–N5 (PROVED)** on any approximant: $\ell_1$ norm, Gram conditioning with alignment, magic profile with Galois symmetry and cat captures, denominators $D=2^m\det\tilde G$, and spread of the error over the magic basis. They are mutually consistent with $R=m^{O(1)}$ as far as I can see.
- **Conditioning lead (Proposition 5.3, PROVED implication).** With $\Lambda(R)$ the least possible $\lambda_{\min}$ of a Gram matrix of $R$ independent stabilizer states (positive and dimension-free, Remark 5.4): $\Lambda(R)\ge\exp(-R^\gamma)$ with $\gamma<\frac12$ implies the goal, $\Lambda(R)\ge R^{-C}$ implies exponential approximate rank. Best construction: $\Lambda(R)\le\pi^2/2R^2$.

Labels: PROVED means a complete proof is in this file; the only quoted input is the stabilizer fidelity $F^m$ of $T^{\otimes m}$. Novelty checked only against `00-brief.md` and `03`; I did not search the ledger (no brief id for it), so the cards below need a duplicate check, in particular 4.1 and Theorem 6.1.

## 1. Setup

$\zeta=e^{i\pi/4}$, $T=(|0\rangle+\zeta|1\rangle)/\sqrt2$, $\tau_m(x)=\zeta^{|x|}$ (so $T^{\otimes m}=2^{-m/2}\tau_m$), $F=\cos^2(\pi/8)=\frac{2+\sqrt2}4$, $\xi=1/F=4-2\sqrt2$, $\rho=2^{-1/2}$, and
$$\kappa=\frac{1-\rho}{1+\rho}=(\sqrt2-1)^2=3-2\sqrt2\approx0.1716,\qquad 1+\kappa=\xi,\qquad F=\frac{1+\rho}2 .$$
Magic basis $T_S=Z^ST^{\otimes m}$, Clifford symmetries $C^h=\prod_{j\in h}C_j$ with $C^hT_S=(-1)^{\langle h,S\rangle}T_S$, plane $P_m=\mathrm{span}(T_\emptyset,T_{[m]})$, as in note `03`.

**Rational coordinates on the plane.** Put
$$\sigma_0(x)=i^{|x|/2}\,[\,|x|\text{ even}\,],\qquad\sigma_1(x)=i^{(|x|-1)/2}\,[\,|x|\text{ odd}\,],$$
both with values in $\{0,\pm1,\pm i\}$, orthogonal, $\|\sigma_0\|^2=\|\sigma_1\|^2=2^{m-1}$. Then $\tau_m=\sigma_0+\zeta\sigma_1$, $Z^{\otimes m}\tau_m=\sigma_0-\zeta\sigma_1$, and $P_m=\mathrm{span}(\sigma_0,\sigma_1)$. For $t\in\mathbb C\cup\{\infty\}$ put $\phi_t=\sigma_0+t\sigma_1$ ($\phi_\infty=\sigma_1$). So $\tau_m=\phi_\zeta$, its Galois conjugate is $\phi_{-\zeta}$, and $\phi_0,\phi_\infty$ are the two cat vectors (even and odd part of $\tau_m$).

A *stabilizer span* $W$ is the span of $R$ stabilizer functions $s_1,\dots,s_R$ (values in $\{0,\pm1,\pm i\}$, a quadratic phase on an affine subspace); $\hat s_i=s_i/\|s_i\|$; $\tilde G=(\langle s_i,s_j\rangle)$ is the integer Gram matrix (entries in $\mathbb Z[i]$), $G$ the Gram matrix of the $\hat s_i$. $\mathrm{cap}_W(\psi)=\|P_W\psi\|^2$ for a unit vector $\psi$, so $\mathrm{dist}(\psi,W)^2=1-\mathrm{cap}_W(\psi)$.

One external input is used: the stabilizer fidelity of $T^{\otimes m}$ is $F^m$ (Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019; quoted from memory, I did not re-derive it). It enters only N1, N2 and Section 5.1.

## 2. Near misses: task (A)

**Remark 2.0 (what (A) can mean).** A family of $2^{o(m)}$ stabilizer states within $2^{-\omega(m)}$ of $T^{\otimes m}$ is, for every pair $(B,c')$ and large $m$, a witness of $\chi_{2^{-Bm}}(T^{\otimes m})<2^{c'm}$. So the first form of (A) is not weaker than a refutation of TE, it *is* one. I found none. What can be done is to classify the near misses that meet the plane $P_m$ (this section), and to show that all the others must have a specific shape (N5 in Section 3).

**Proposition 2.1 (rational points of the plane; PROVED).** Let $W$ be a stabilizer span on $m$ qubits with $R$ generators.
1. $W\cap P_m$ is $0$, or $P_m$, or a line $\mathbb C\phi_t$ with $t\in\mathbb Q(i)\cup\{\infty\}$.
2. If $\tau_m\in W$ then $P_m\subseteq W$. More generally $\phi_t\in W$ with $t\notin\mathbb Q(i)\cup\{\infty\}$ implies $P_m\subseteq W$. Hence $\chi(\phi_t)=\chi(\tau_m)$ for every irrational $t$, and $\chi(\phi_t)\le\chi(\tau_m)$ for every $t$.
3. If $\phi_t\in W$ for some $t\notin\{0,\infty\}$ then $\chi(T^{\otimes m})\le2R$. Hence $\frac12\chi(\tau_m)\le\chi(\phi_t)\le\chi(\tau_m)$ for $t\in\mathbb Q(i)^\times$.
4. $\mathrm{dist}(T^{\otimes m},\mathbb C\phi_t)=\delta(t):=\dfrac{|t-\zeta|}{\sqrt{2(1+|t|^2)}}$.

*Proof.* (1) Let $N=2^m$. $W$ is spanned by vectors in $\mathbb Z[i]^N$, so $W=\ker M$ for a matrix $M$ with entries in $\mathbb Q(i)$. Then $W\cap P_m=\{a\sigma_0+b\sigma_1:\ aM\sigma_0+bM\sigma_1=0\}$, the kernel of a $\mathbb Q(i)$-matrix with two columns. Such a kernel is $0$, $\mathbb C^2$, or a line spanned by a vector $(a,b)\in\mathbb Q(i)^2$, that is $t=b/a\in\mathbb Q(i)\cup\{\infty\}$.
(2) If $\phi_t\in W$ with $t$ irrational, the kernel in (1) contains an irrational line, so it is $\mathbb C^2$. $\tau_m=\phi_\zeta$ and $\zeta\notin\mathbb Q(i)$.
(3) $Z^{\otimes m}W$ is a stabilizer span with $R$ generators and contains $Z^{\otimes m}\phi_t=\phi_{-t}$. For $t\ne0,\infty$ the vectors $\phi_t,\phi_{-t}$ span $P_m\ni\tau_m$, so $\tau_m\in W+Z^{\otimes m}W$.
(4) In the orthonormal basis $\sigma_0/\|\sigma_0\|,\sigma_1/\|\sigma_1\|$ of $P_m$, $T^{\otimes m}=(1,\zeta)/\sqrt2$ and $\phi_t\propto(1,t)$; the distance from $(1,\zeta)/\sqrt2$ to the line through $(1,t)$ is $|t-\zeta|/\sqrt{2(1+|t|^2)}$. $\square$

Item 2 is the known Galois statement ([[S3601]]); items 1, 3, 4 put it in a form that answers (A) for spans meeting the plane.

**Corollary 2.2 (near misses through the plane cost half the exact rank; PROVED).** If a stabilizer span $W$ with $R$ generators contains a vector $aT^{\otimes m}+b(ZT)^{\otimes m}$ with $a\ne\pm b$, then $R\ge\frac12\chi(T^{\otimes m})$. Such a $W$ misses $\tau_m$ exactly when $W\cap P_m$ is a single line $\mathbb C\phi_t$ with $t\in\mathbb Q(i)^\times$, and then $\mathrm{dist}(T^{\otimes m},W)\le\delta(t)$. For fixed $m$ the set of rational $t$ with $\chi(\phi_t)<\chi(\tau_m)$ is finite.

*Proof.* $aT_\emptyset+bT_{[m]}\propto\phi_t$ with $t=\zeta\frac{a-b}{a+b}$, and $t\in\{0,\infty\}$ iff $a=\pm b$. Apply 2.1. Finiteness: there are finitely many stabilizer spans on $m$ qubits and each contributes at most one rational $t$ unless it contains $P_m$. $\square$

**Example 2.3 ($m=3$, verified by hand; PROVED).** $\chi(T^{\otimes3})=3$. Take $t=1$: $\phi_1(x)=i^{\lfloor|x|/2\rfloor}$, with values $1,1,i,i$ at weights $0,1,2,3$. With $e_2(x)=x_1x_2+x_1x_3+x_2x_3$, which is $0,0,1,3$ at weights $0,1,2,3$,
$$\phi_1=\tfrac{1+i}2\cdot\mathbf 1+\tfrac{1-i}2\,(-1)^{e_2(x)},$$
since $\frac{1+i}2+\frac{1-i}2=1$ and $\frac{1+i}2-\frac{1-i}2=i$. Both terms are stabilizer functions, so $\chi(\phi_1)\le2<3$: the span $W=\mathrm{span}(\mathbf 1,(-1)^{e_2})$ misses $T^{\otimes3}$. Its overlap: $\langle\tau_3,\phi_1\rangle=1+3\zeta^{-1}+3\zeta^{-2}i+\zeta^{-3}i=4(1+\zeta^{-1})$, so $|\langle T^{\otimes3},\phi_1/\|\phi_1\|\rangle|^2=\frac{16(2+\sqrt2)}{64}=F$, in agreement with $\delta(1)^2=\frac{|1-\zeta|^2}4=1-F$. The full capture is larger: $W$ has the orthogonal basis $h_0=[\,|x|\le1\,]$, $h_1=[\,|x|\ge2\,]$ with $\|h_j\|^2=4$, $\langle h_0,\tau_3\rangle=1+3\zeta$, $\langle h_1,\tau_3\rangle=3i+\zeta^3$, both of squared modulus $10+3\sqrt2$, so
$$\mathrm{cap}_W(T^{\otimes3})=\frac{2(10+3\sqrt2)}{4\cdot8}=\frac{10+3\sqrt2}{16}\approx0.890,\qquad\mathrm{dist}\approx0.331 .$$
The Galois conjugate $\frac{10-3\sqrt2}{16}\approx0.360$ is $\mathrm{cap}_W((ZT)^{\otimes3})$, as N3 below requires.

**Example 2.4 ($m=2$, the first Pell point; PROVED).** $t=1+i$: $\phi_{1+i}=(1,1+i,1+i,i)=\frac{1+i}2(1,1,1,1)+\frac{1-i}2(1,i,i,-1)$, two product stabilizer functions. $\langle\tau_2,\phi_{1+i}\rangle=2+2\sqrt2$, $\|\phi_{1+i}\|^2=6$, $\|\tau_2\|^2=4$, fidelity $\frac{(2+2\sqrt2)^2}{24}\approx0.9714$, distance $\approx0.169=\delta(1+i)=\frac{\sqrt2-1}{\sqrt6}$. Here $\chi(\tau_2)=2$, so this is not a near miss; it shows the formula.

**How close can rational points be?** The convergents $t_k=(1+i)b_k/a_k$ with $a_k+b_k\sqrt2=(1+\sqrt2)^k$ satisfy $|t_k-\zeta|=|\sqrt2\,b_k-a_k|/a_k$, so $\delta(t_k)\approx(\sqrt2-1)^{2k}$, and by Liouville no rational $t=\beta/\alpha$, $\alpha,\beta\in\mathbb Z[i]$, does better than $\delta(t)\ge c/(|\alpha|^2+|\beta|^2)$. Whether $\chi(\phi_{t})<\chi(\tau_m)$ can hold for rational $t$ of large height is **OPEN**. By item 3 it would not matter for TE: the saving is at most a factor $2$.

**Plane calculus (PROVED, recorded for later use).** With $n=n_1+n_2$: $\sigma_0^{(n)}=\sigma_0\otimes\sigma_0+i\,\sigma_1\otimes\sigma_1$ and $\sigma_1^{(n)}=\sigma_0\otimes\sigma_1+\sigma_1\otimes\sigma_0$. Hence for $s_1\ne s_2$ and $t=\frac{i+s_1s_2}{s_1+s_2}$ there are $c_1+c_2=1$ with $\phi^{(n)}_t=c_1\phi_{s_1}\otimes\phi_{s_1}+c_2\phi_{s_2}\otimes\phi_{s_2}$ (check the three coefficients $1$, $t$, $i$ of $\sigma_0\sigma_0$, $\sigma_0\sigma_1$, $\sigma_1\sigma_1$). For $s_j=\zeta(1+\epsilon_j)$ this gives $t=\zeta(1+\frac{\epsilon_1\epsilon_2}{2+\epsilon_1+\epsilon_2})$: a Newton step for $\sqrt i$, error squared, at the price $\chi\mapsto2\chi^2$ on twice the qubits. Iterating from one qubit gives rank $2^{m-1}$, so this is no construction; Example 2.4 is its first step ($s_1=1$, $s_2=i$).

## 3. Necessary conditions on an approximant

Throughout: $W$ a stabilizer span with $R$ linearly independent generators $\hat s_i$, $g=\sum_ic_i\hat s_i\in W$ with $\|g-T^{\otimes m}\|\le\delta<1$, $b_i=\langle\hat s_i,T^{\otimes m}\rangle$, and $g=\sum_Se_ST_S$ in the magic basis.

**N1 ($\ell_1$ norm; PROVED given the fidelity input).** $\|c\|_1\ge(1-\delta)\,\xi^{m/2}$.
*Proof.* $|\langle T^{\otimes m},g\rangle|\ge1-|\langle T^{\otimes m},T^{\otimes m}-g\rangle|\ge1-\delta$, and $|\langle T^{\otimes m},g\rangle|\le\sum_i|c_i||b_i|\le\|c\|_1F^{m/2}$. $\square$

**N2 (Gram conditioning; PROVED given the fidelity input).**
(a) $\lambda_{\min}(G)\le\dfrac{(1+\delta)^2}{(1-\delta)^2}\,R\,F^m$.
(b) $\mathrm{cap}_W(T^{\otimes m})=b^*G^{-1}b$ with $\|b\|^2\le RF^m$. If $G=\sum_k\lambda_kv_kv_k^*$ is the spectral decomposition, then $\sum_{k:\lambda_k\le2RF^m}|\langle v_k,b\rangle|^2/\lambda_k\ge\frac12-\delta^2$.
*Proof.* (a) $\|g\|^2=c^*Gc\ge\lambda_{\min}\|c\|_2^2\ge\lambda_{\min}\|c\|_1^2/R$, with $\|g\|\le1+\delta$ and N1. (b) $P_W=AG^{-1}A^*$ for the matrix $A$ with columns $\hat s_i$. Eigenvalues above $2RF^m$ contribute at most $\|b\|^2/(2RF^m)\le\frac12$ to $b^*G^{-1}b\ge1-\delta^2$. $\square$

So for $R=m^{O(1)}$ the Gram matrix is exponentially ill-conditioned **and** the exponentially short vector $b$ is aligned with the bottom of its spectrum. N2(a) alone is far from sufficient: see Example 5.1.

**N3 (magic profile; PROVED).** Put $p_S=\|P_WT_S\|^2$. Then
(a) $\sum_Sp_S=R$ and $p_\emptyset\ge1-\delta^2$;
(b) $p_S=r_S+\sqrt2\,q_S$ with $r_S,q_S\in\frac1D\mathbb Z$, $D=2^m\det\tilde G$, and $p_{S^c}=r_S-\sqrt2\,q_S$;
(c) the profile of $C^hW$ equals that of $W$ for all $h\in\mathbb F_2^m$, and the profile of $Z^{S'}W$ is $p_{S+S'}$;
(d) with $A=\mathrm{cap}_W(\sigma_0/\|\sigma_0\|)$ and $B=\mathrm{cap}_W(\sigma_1/\|\sigma_1\|)$ (rational numbers): $r_\emptyset=\frac{A+B}2$ and $\sqrt A+\sqrt B\ge\sqrt{2(1-\delta^2)}$. In particular both cat states are captured with probability at least $(\sqrt{2(1-\delta^2)}-1)^2$, and $p_{[m]}=A+B-p_\emptyset$.
*Proof.* (a) $\sum_Sp_S=\mathrm{tr}P_W$. (b) Let $A_0$ be the matrix with columns $s_i$, so $P_W=A_0\tilde G^{-1}A_0^*$. $T_S=2^{-m/2}Z^S(\sigma_0+\zeta\sigma_1)$, so $A_0^*T_S=2^{-m/2}(u+\zeta v)$ with $u=A_0^*Z^S\sigma_0$, $v=A_0^*Z^S\sigma_1$ in $\mathbb Z[i]^R$. Then $p_S=2^{-m}[u^*\tilde G^{-1}u+v^*\tilde G^{-1}v+2\mathrm{Re}(\zeta\,u^*\tilde G^{-1}v)]$. With $\tilde G^{-1}=\mathrm{adj}(\tilde G)/\det\tilde G$ the first two terms are in $\frac1{\det\tilde G}\mathbb Z$, and for $\kappa'=u^*\tilde G^{-1}v\in\frac1{\det\tilde G}\mathbb Z[i]$, $2\mathrm{Re}(\zeta\kappa')=\sqrt2(\mathrm{Re}\,\kappa'-\mathrm{Im}\,\kappa')$. For $S^c$ replace $v$ by $-v$. (c) $C^h$ and $Z^{S'}$ are Clifford, $C^hT_S=\pm T_S$, $Z^{S'}T_S=T_{S+S'}$. (d) In the orthonormal basis $\hat\sigma_0,\zeta\hat\sigma_1$ of $P_m$ the compression of $P_W$ is $\begin{pmatrix}A&\mu\\\bar\mu&B\end{pmatrix}\succeq0$, and $T_\emptyset=(1,1)/\sqrt2$, $T_{[m]}=(1,-1)/\sqrt2$, so $p_\emptyset=\frac{A+B}2+\mathrm{Re}\,\mu\le\frac{A+B}2+\sqrt{AB}=\frac12(\sqrt A+\sqrt B)^2$ and $p_\emptyset+p_{[m]}=A+B$. $\square$

**N4 (denominators; PROVED, sharpens the last bullet of `03` §5).** If $T^{\otimes m}\notin W$ then $\mathrm{dist}(T^{\otimes m},W)\ge1/D=2^{-m}/\det\tilde G\ge2^{-m(R+1)}$. Moreover, either $q_\emptyset=0$ and $\mathrm{dist}^2=1-r_\emptyset\ge1/D$, or $q_\emptyset\ne0$ and $(1-r_\emptyset)/q_\emptyset$ is a rational approximation of $\sqrt2$ with error $\mathrm{dist}^2/|q_\emptyset|$.
*Proof.* $\eta=1-p_\emptyset=(1-r_\emptyset)-\sqrt2q_\emptyset$ is a nonzero element of $\frac1D\mathbb Z[\sqrt2]$, its conjugate is $1-p_{[m]}\in(0,1]$, and the norm $\eta\,\sigma(\eta)$ is a nonzero element of $\frac1{D^2}\mathbb Z$. So $\eta\ge D^{-2}$. $\det\tilde G\le\prod_i\|s_i\|^2\le2^{mR}$ by Hadamard. $\square$

**N5 (the error is spread over the magic basis; PROVED).** Let $g=\sum_Se_ST_S\in W$ with $e_\emptyset\ne0$ and let $N=|\{S\ne\emptyset:e_S\ne0\}|$.
(a) If $L\le\mathbb F_2^m$ is a subspace of codimension $d$ with $e_S=0$ for all $S\in L\setminus\{\emptyset\}$, then $\chi(T^{\otimes m})\le2^dR$.
(b) $N\ge\chi(T^{\otimes m})/(2R)$ unless $N=0$ (and then $R\ge\chi(T^{\otimes m})$).
(c) Quantitatively, for every subspace $L$ of codimension $d$: $\big(\sum_{S\in L\setminus\emptyset}|e_S|^2\big)^{1/2}\ge|e_\emptyset|\cdot\delta^*(2^dR)$, where $\delta^*(r)=\min\{\mathrm{dist}(T^{\otimes m},W'):W'\text{ a stabilizer span with }r\text{ generators}\}$.
*Proof.* Let $H=L^\perp$, $|H|=2^d$. $g_H=2^{-d}\sum_{h\in H}C^hg=\sum_{S\in L}e_ST_S$ lies in $\sum_{h\in H}C^hW$, a stabilizer span with $2^dR$ generators. This gives (a), and (c) after dividing by $e_\emptyset$. For (b): a fixed $S\ne\emptyset$ lies in a fraction $\frac{2^{m-d}-1}{2^m-1}<2^{-d}$ of the subspaces of codimension $d$, so if $N<2^d$ some $L$ avoids the whole support; take $d=\lceil\log_2(N+1)\rceil$, for which $2^d\le2N$. $\square$

Corollary 2.2 is the case of support $\{\emptyset,[m]\}$: take $L=h^\perp$ with $|h|$ odd, $d=1$. N5 is the exact form of the "partial symmetrisation" dead end of the brief, read as a constraint: **under $\chi(T^{\otimes m})\ge2^{c_Tm}$, every vector of a polynomial-rank span that has a $T^{\otimes m}$ component has magic support of size at least $2^{c_Tm}/m^{O(1)}$, and its off-target part cannot avoid any subspace of codimension below $c_Tm-O(\log m)$.** Under TE, by (c), it carries mass at least $2^{-Bm}|e_\emptyset|$ on every subspace of codimension at most $c'm-\log_2R$. (In N3(d) the squared bound needs $\delta<1/\sqrt2$.)

**Consistency of N1–N5 with $R=m^{O(1)}$.** I can derive no contradiction (**OPEN**, and I believe none follows from these alone). N1 and N2 are consequences of capture plus the fidelity bound and hold for any exact decomposition restricted to fewer qubits. N3(b) and N4 only ask that $\det\tilde G\ge2^{-m}/\delta$, which is compatible with Hadamard for $R\ge2$. N3(d) holds for every span containing the plane. N5 forbids sparse or subspace-avoiding errors and nothing else; the sparsified approximants of Bravyi et al. satisfy it. None of the five uses that the $s_i$ are quadratic phases on affine subspaces beyond integrality of the values and closure under Cliffords and Paulis. So N1–N5 would also hold in an axiomatic model (line 12), and a proof of TE must use more.

## 4. Symmetric constructions and orbit sums

Write $w=|x|$ and $w=w_0+2w_1+4w_2+\dots$ in binary; by Lucas $w_1\equiv e_2(x)$ and $w_2\equiv e_4(x)\pmod2$ ($e_k$ the elementary symmetric polynomial).

**4.1 What is needed (PROVED).** $\zeta^{w}=\zeta^{w_0}\,i^{w_1}\,(-1)^{w_2}$, and $\zeta^{w_0}i^{w_1}=\big(\frac{1+\zeta}2+\frac{1-\zeta}2(-1)^{|x|}\big)\big(\frac{1+i}2+\frac{1-i}2(-1)^{e_2(x)}\big)$ is a unimodular combination of four stabilizer functions. Multiplication by a unimodular function is unitary and stabilizer functions are closed under pointwise products, so for every $\delta\ge0$
$$\tfrac14\,\chi_\delta\big((-1)^{e_4}\big)\le\chi_\delta(T^{\otimes m})\le4\,\chi_\delta\big((-1)^{e_4}\big),\qquad(-1)^{e_4(x)}=(-1)^{\lfloor|x|/4\rfloor}.$$
So the whole problem is the symmetric quartic sign "bit 2 of the Hamming weight"; bits 0 and 1 are free. (Presumably known in the ledger in some form; I did not search.)

**4.2 Orbit sums are class averages (PROVED).** For a stabilizer function $s$ with $S_m$-orbit $O$, $\sum_{s'\in O}s'=|O|\cdot P_{\mathrm{Sym}}s$, and $(P_{\mathrm{Sym}}s)(x)=\bar s(|x|)$, $\bar s(w)=\binom mw^{-1}\sum_{|y|=w}s(y)$. Explicit cases, for orbits indexed by $j$-subsets $J$ or by perfect matchings $M$:
- subcubes: $\sum_J[x_J=0]=\binom{m-w}j$;
- characters: $\sum_J(-1)^{|x_J|}=K_j(w)=\sum_a(-1)^a\binom wa\binom{m-w}{j-a}$ (Krawtchouk);
- $\mathbb Z_4$-characters: $\sum_Ji^{|x_J|}=\sum_ai^a\binom wa\binom{m-w}{j-a}=[z^j](1+z)^{m-w}(1+iz)^w$;
- matchings: $\sum_M\prod_{\{j,k\}\in M}(-1)^{x_jx_k}=\sum_p(-1)^p\binom w{2p}(2p-1)!!\binom{m-w}{w-2p}(w-2p)!\,(m-2w+2p-1)!!$ (choose the $2p$ support points matched inside the support, match the other $w-2p$ support points to outside points, match the rest; checked at $m=2$: $1,1,-1$ and at $m=4$, $w=2$: $2-1=1$).
The first three are polynomials of degree $j$ in $w$; the fourth has generating function $\sum_xz^{|x|}(-1)^{q_M(x)}=(1+2z-z^2)^{m/2}$.

**4.3 Frequency content of an orbit sum is a fidelity (PROVED).** For any $s$ and real $\theta$: $\sum_w\big(\sum_{|x|=w}s(x)\big)e^{-i\theta w}=2^{m/2}\langle v(\theta),s\rangle$ with $v(\theta)=\big((|0\rangle+e^{i\theta}|1\rangle)/\sqrt2\big)^{\otimes m}$. The component of the class sums at frequency $\theta=\pi/4$, the only one $T^{\otimes m}$ has, is $\langle T^{\otimes m},s\rangle$, of modulus at most $F^{m/2}\|s\|$. At $\theta\in\frac\pi2\mathbb Z$ it can be $\|s\|$. For the matching sign: $|1+2z-z^2|=2\sqrt{1+\sin^2\theta}$ on $|z|=1$, equal to $2\sqrt2$ at $\theta=\pm\frac\pi2$ and $\sqrt6$ at $\theta=\frac\pi4$, so the frequency-$\frac\pi4$ part of its class sums is smaller than the frequency-$\frac\pi2$ part by the factor $(3/4)^{m/4}$ (HEURISTIC reading: period $4$ in $w$ times a slowly varying envelope). In general the period-8 content of a symmetrised stabilizer function is exactly the quantity that N1 bounds by $F^{m/2}$. Symmetrisation produces no new mechanism.

**4.4 Symmetric stabilizer functions (PROVED for the mod-4 space).** The four functions $i^{a|x|}$ span the functions of $|x|$ mod $4$. With the orthogonal basis $1_a=[\,|x|\equiv a\ (4)\,]$: $\langle1_a,\tau_m\rangle=\frac14\sum_{j\in\mathbb Z_4}i^{-ja}(1+i^j\zeta)^m$, $|1+i^j\zeta|\le2\cos\frac\pi8$, and $\|1_a\|^2\ge\frac14(2^m-2^{1+m/2})$. Hence the capture of $T^{\otimes m}$ by this space is at most $16F^m/(1-2^{1-m/2})$. (Round 15 lists the remaining symmetric stabilizer rays as the two endpoint deltas, of capture $2^{-m}$ each.)

**4.5 Levels (PROVED).** Let $\{b,b^\perp\}$ be an orthonormal basis of $\mathbb C^2$ and $\mathcal L_d(b)$ the span of the product basis vectors with at most $d$ factors $b^\perp$. Then
$$\mathrm{cap}_{\mathcal L_d(b)}(T^{\otimes m})=\Pr[\mathrm{Bin}(m,\pi_b)\le d],\qquad\pi_b=1-|\langle b,T\rangle|^2\in\{1-F,\tfrac12,F\}\text{ for stabilizer }b,$$
because $T^{\otimes m}=(\alpha b+\beta b^\perp)^{\otimes m}$ puts mass $\binom mj|\alpha|^{2(m-j)}|\beta|^{2j}$ on level $j$. Every state $\phi_J\otimes b^{\otimes J^c}$ with $|J|\le d$ lies in $\mathcal L_d(b)$. For $b=|+\rangle$ the level is the Walsh degree, so every polynomial of degree $d$ in $x$ (in particular in $|x|$) has $\ell_2$ distance at least $\Pr[\mathrm{Bin}(m,1-F)>d]^{1/2}$ from $T^{\otimes m}$.

*Consequence for raw material (1).* On the window $|w-\frac m2|\le L$, $L=O(\sqrt{m\log(1/\delta)})$, a polynomial of degree $O(L)$ in $w$ approximates $\zeta^w$ uniformly, but any such polynomial is at $\ell_2$ distance $1-o(1)$ from $\tau_m$ unless its degree is at least $(1-F)m-O(\sqrt m)\approx0.146\,m$: it must blow up outside the window. The window can be used only together with a cheap cut-off, and the cut-offs are Dicke projections, whose rank near $w=\frac m2$ is not known to be subexponential.

*Consequence for $S_m$-invariant families.* If a family is a union of full orbits of states $\phi_J\otimes b^{\otimes J^c}$ in which $\phi_J$ has no tensor factor $b$, the orbit of a state with $|J|=j$ has at least $\binom mj$ elements, and capture $1-\delta^2$ forces some $j\ge\pi_bm-O(\sqrt{m\log(1/\delta)})$. So such a family has at least $2^{(H(1-F)-o(1))m}\approx2^{0.60m}$ elements, more than the exact rank.

**4.6 Random sampling is capped at $\xi^m$ (PROVED given the fidelity input).** Let $\psi'=\sum_ic_i\hat s_i$ be any vector with $\|\psi'-T^{\otimes m}\|\le\delta$, draw $i_1,\dots,i_R$ independently with probabilities $|c_i|/\|c\|_1$ and put $g_R=\frac{\|c\|_1}R\sum_k\frac{c_{i_k}}{|c_{i_k}|}\hat s_{i_k}$. Then $\mathbb Eg_R=\psi'$ and
$$\mathbb E\|g_R-\psi'\|^2=\frac{\|c\|_1^2-\|\psi'\|^2}R\ \ge\ \frac{(1-\delta)^2\xi^m-(1+\delta)^2}R$$
by N1. So independent sampling from any decomposition, including sampling of orbit elements, needs $R\ge\Omega(\xi^m/\delta^2)$ for mean-square error $\delta^2$: the sparsification bound is optimal within its own method. Anything better must choose the terms in a correlated way, which by N2 means an ill-conditioned family.

## 5. Ill-conditioned families

Notation: $u_0=|+\rangle$, $u_1=|{+i}\rangle$, $u_A=\bigotimes_ju_{A_j}$ for $A\in\{0,1\}^m$, $d(A,B)$ the Hamming distance. $\langle u_0,u_1\rangle=\rho\zeta$, hence $\langle u_A,u_B\rangle=\rho^{d(A,B)}\zeta^{|B|-|A|}$, and $u'_A=\zeta^{-|A|}u_A$ has the real Gram matrix $K(A,B)=\rho^{d(A,B)}$. On one qubit $T=c\,(u'_0+u'_1)$ with $c=(1+\zeta^{-1})^{-1}$, $|c|^2=\frac1{2(1+\rho)}$ (check: $u'_0+u'_1=\frac1{\sqrt2}(1+\zeta^{-1},1+\zeta)$ and $\frac{1+\zeta}{1+\zeta^{-1}}=\zeta$). So
$$T^{\otimes m}=c^m\sum_{A\in\{0,1\}^m}u'_A,$$
the optimal-extent decomposition ($\|\cdot\|_1=(2|c|)^m=\xi^{m/2}$), which is what sparsification samples.

**Example 5.1 (N2(a) is not sufficient; PROVED).** The family $\{u_A\otimes|+\rangle^{\otimes(m-d)}:A\in\{0,1\}^d\}$ has $R=2^d$ and Gram matrix $\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}^{\otimes d}$, so $\lambda_{\min}=(1-\rho)^d=R^{-\log_2\frac1{1-\rho}}\approx R^{-1.77}$. It satisfies N2(a) as soon as $(\frac{1-\rho}2)^d\le F^m$, that is $d\ge0.083\,m$. Its span is $(\mathbb C^2)^{\otimes d}\otimes|+\rangle^{\otimes(m-d)}$ and its capture of $T^{\otimes m}$ is exactly $F^{m-d}$. The bottom eigenvector is the parity character of the $d$-cube and has nothing to do with $b$. What is needed is N2(b), alignment, and I have no family with small $\lambda_{\min}$ **and** alignment.

**5.2 How ill-conditioned can stabilizer families be?** Best constructions I have (PROVED):
- products as in 5.1: $\lambda_{\min}=R^{-1.77}$;
- paths: distinct basis states $|x_0\rangle,\dots,|x_R\rangle$ and $w_i=(|x_{i-1}\rangle+|x_i\rangle)/\sqrt2$ give the Gram matrix $\mathrm{tridiag}(\frac12,1,\frac12)$ with $\lambda_{\min}=1-\cos\frac\pi{R+1}\approx\frac{\pi^2}{2R^2}$ (the bottom combination $\sum(-1)^i\sin(\tfrac{i\pi}{R+1})w_i$ is a discrete second difference);
- tensor products of these: $\lambda_{\min}$ and $R$ both multiply, so the exponent never exceeds $2$.
Lower bound (PROVED): $\lambda_{\min}(G)\ge e^{-1}\det G\ge e^{-1}2^{-\sum_ik_i}$ with $2^{k_i}=|\mathrm{supp}\,s_i|$, because $\det\tilde G\ge1$ is an integer and the other $R-1$ eigenvalues have product at most $(\frac R{R-1})^{R-1}<e$. So nothing I know excludes $\lambda_{\min}=2^{-mR}$, and nothing I can build goes below $R^{-2}$.

**Question PC$_\gamma$ (OPEN; the lead of this line).** Is there $\gamma<\frac12$ such that every linearly independent family of $R$ stabilizer states has $\lambda_{\min}(G)\ge\exp(-R^\gamma)$? Strong form PC: $\lambda_{\min}(G)\ge R^{-C}$ for an absolute $C$ (the examples above need $C\ge2$).

**Proposition 5.3 (conditioning implies the goal; PROVED implication, given the fidelity input).**
(a) PC implies $\chi_\delta(T^{\otimes m})\ge\big(\frac{(1-\delta)^2}{(1+\delta)^2}\xi^m\big)^{1/(C+1)}$ for all $\delta<1$: exponential approximate rank, in particular TE.
(b) PC$_\gamma$ implies $\chi_\delta(T^{\otimes m})\ge(c_\delta m)^{1/\gamma}$ for large $m$, which is superquadratic for $\gamma<\frac12$.
(c) PC implies that every unit vector in the span of $R$ stabilizer states has stabilizer fidelity at least $R^{-(C+1)}$ and extent at most $R^{C+1}$.
*Proof.* (a), (b): combine with N2(a): $\exp(-R^\gamma)\le\frac{(1+\delta)^2}{(1-\delta)^2}RF^m$ forces $R^\gamma+\ln R\ge m\ln\xi-O_\delta(1)$. (c): for $\psi=\sum c_i\hat s_i$ of norm one, $\|c\|_2^2\le1/\lambda_{\min}$, $\|c\|_1^2\le R/\lambda_{\min}$, and $1=\sum_ic_i\langle\psi,\hat s_i\rangle\le\|c\|_1\max_i|\langle\psi,\hat s_i\rangle|$. $\square$

So a polynomial-rank approximant of $T^{\otimes m}$ at constant error **is** a family of $R$ stabilizer states with $\lambda_{\min}\le\exp(-cR^{1/C'})$, and conversely any proof that such families do not exist proves the goal. PC is a Gram-matrix form of the rank–fidelity and rank–extent conjectures ($\mathrm{FID}_\gamma$, $\mathrm{EXT}_\gamma$) that note `03` §6 points to; (c) shows it implies them. It is stronger than needed, and it concerns arbitrary stabilizer families, with no reference to $T$. I have not found it refuted: a refutation needs a non-product mechanism, since tensor products never improve the exponent. For general $\{0,\pm1,\pm i\}$ matrices the analogue is false (ill-conditioned sign matrices, as recalled in `03` §4), so a proof must use the affine-quadratic structure.

**Remark 5.4 (the conditioning function is dimension-free; PROVED).** Put $\Lambda(R)=\inf\lambda_{\min}(G)$ over all linearly independent families of $R$ stabilizer states on any number of qubits. Then $\Lambda(R)>0$, and $\Lambda(R)\le1-\cos\frac\pi{R+1}$ by 5.2.
*Proof.* For stabilizer states $s,s'$ on $m$ qubits with Lagrangian subspaces $L,L'\subset\mathbb F_2^{2m}$ (stabilizer groups modulo signs), $|\langle s,s'\rangle|\in\{0,2^{-d(s,s')/2}\}$ with $d(s,s')=m-\dim(L\cap L')$, and $d$ satisfies the triangle inequality because $\dim(L_1\cap L_2)\ge\dim(L_1\cap L_3)+\dim(L_3\cap L_2)-m$. Take a sequence of families with $\lambda_{\min}\to\Lambda(R)$ and pass to a subsequence along which each $d_{ij}$ is either constant, with constant entry $G_{ij}$, or tends to infinity. "Constant" is an equivalence relation on $[R]$ by the triangle inequality. The Gram matrices converge to a block-diagonal matrix whose blocks are Gram matrices of linearly independent stabilizer families, hence positive definite. $\square$
So PC$_\gamma$ is a question about one explicit function of $R$: is $\Lambda(R)\ge\exp(-R^{\gamma})$? By N2(a), $\chi_\delta(T^{\otimes m})\ge\min\{R:\Lambda(R)\le\frac{(1+\delta)^2}{(1-\delta)^2}RF^m\}$.

**Theorem 5.5 (the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$ needs $2^{\kappa m}$ terms; PROVED).** For every $\mathcal A\subseteq\{0,1\}^m$,
$$\mathrm{dist}\big(T^{\otimes m},\mathrm{span}\{u_A:A\in\mathcal A\}\big)^2\ \ge\ \mathbb E_{j\sim\mathrm{Bin}(m,\kappa)}\big(1-|\mathcal A|\,2^{-j}\big)_+,\qquad\kappa=3-2\sqrt2 .$$
In particular distance at most $\delta<\frac1{\sqrt2}$ forces $|\mathcal A|\ge(1-2\delta^2)\,2^{\lfloor\kappa m\rfloor}\approx2^{0.1716\,m}$.

*Proof.* Let $E=\mathbb Cf\oplus\mathbb Ce_0\oplus\mathbb Ce_1$ with $f,e_0,e_1$ orthonormal and define $\iota:\mathbb C^2\to E$ by $\iota(u'_a)=\sqrt\rho\,f+\sqrt{1-\rho}\,e_a$. The Gram matrix of $\iota(u'_0),\iota(u'_1)$ is $\rho+(1-\rho)[a=b]$, the Gram matrix of $u'_0,u'_1$, so $\iota$ is an isometry, and so is $\iota^{\otimes m}$. Decompose $E^{\otimes m}=\bigoplus_{U\subseteq[m]}E_U$, where $E_U$ has factor $\mathbb Cf$ at the positions outside $U$ and $\mathrm{span}(e_0,e_1)$ at the positions in $U$; $E_U$ has the orthonormal basis $e_{U,y}$, $y\in\{0,1\}^U$. The $E_U$-component of $\iota^{\otimes m}u'_A$ is $\rho^{(m-|U|)/2}(1-\rho)^{|U|/2}\,e_{U,A|_U}$: **one** basis vector. Hence for $g=\sum_{A\in\mathcal A}c_Au'_A$ the $E_U$-component of $\iota^{\otimes m}g$ is supported on at most $|\mathcal A|$ of the $2^{|U|}$ basis vectors, while that of $\iota^{\otimes m}T^{\otimes m}=c^m\sum_A\iota^{\otimes m}u'_A$ is $c^m\rho^{(m-|U|)/2}(1-\rho)^{|U|/2}2^{m-|U|}\sum_ye_{U,y}$, with all $2^{|U|}$ coefficients equal. Therefore
$$\|g-T^{\otimes m}\|^2\ge\sum_U|c|^{2m}\rho^{m-|U|}(1-\rho)^{|U|}4^{m-|U|}\big(2^{|U|}-|\mathcal A|\big)_+=\sum_U\Big(\frac{2\rho}{1+\rho}\Big)^{m-|U|}\Big(\frac{1-\rho}{1+\rho}\Big)^{|U|}\big(1-|\mathcal A|2^{-|U|}\big)_+ ,$$
using $|c|^{2}=\frac1{2(1+\rho)}$; and $\frac{2\rho}{1+\rho}=1-\kappa$. For the last claim use $j\ge j_0=\lfloor\kappa m\rfloor$, which has probability at least $\frac12$ (a median of $\mathrm{Bin}(m,\kappa)$ is at least $\lfloor\kappa m\rfloor$): $\delta^2\ge\frac12(1-|\mathcal A|2^{-j_0})$. $\square$

Checks: $m=1$, $|\mathcal A|=1$ gives $\frac\kappa2\approx0.086\le1-F\approx0.146$ (true distance squared); $|\mathcal A|=0$ gives $1$; $|\mathcal A|=2^m$ gives $0$.

**Theorem 5.5′ (sharp form: capture is subadditive in this dictionary; PROVED).** With $R=|\mathcal A|$ and $W_{\mathcal A}=\mathrm{span}\{u_A:A\in\mathcal A\}$,
$$\mathrm{cap}_{W_{\mathcal A}}(T^{\otimes m})\ \le\ \frac{F^m}{\mathbb E_{j\sim\mathrm{Bin}(m,1-\rho)}\max(R^{-1},2^{-j})}\ \le\ \min(1,\,R\,F^m).$$
Hence distance at most $\delta$ forces $R\ge(1-\delta^2)\,\xi^m$, and more precisely $R\ge\frac{1-\delta^2}{2\delta^2}\,\xi^m\,\Pr[\mathrm{Bin}(m,1-\rho)\ge1+\log_2R]$, which is $(1-o(1))\frac{1-\delta^2}{2\delta^2}\xi^m$. **No combination of the product states $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$, with arbitrary complex coefficients, beats sparsification by more than a constant factor.** This supersedes the exponent $\kappa$ of Theorem 5.5.

*Proof.* $b_A=\langle u'_A,T^{\otimes m}\rangle=c^m\sum_B\rho^{d(A,B)}=c^m(1+\rho)^m$ for every $A$, and $|c|^{2m}(1+\rho)^{2m}=F^m$. So $\mathrm{cap}=b^*K_{\mathcal A}^{-1}b=F^m\,\mathbf 1^TK_{\mathcal A}^{-1}\mathbf 1=F^m\max_\mu|\sum_A\mu(A)|^2/\mu^*K\mu$ over complex $\mu$ supported on $\mathcal A$. Since $K=\bigotimes_j(\rho J+(1-\rho)I)=\sum_U\rho^{m-|U|}(1-\rho)^{|U|}J^{U^c}\otimes I^U$,
$$\mu^*K\mu=\mathbb E_U\|\mu_U\|_2^2,\qquad\mu_U(y)=\sum_{A:\,A|_U=y}\mu(A),$$
where $U$ contains each coordinate independently with probability $1-\rho$ (this is the sector decomposition of the previous proof). The marginal $\mu_U$ has total mass $\sum_A\mu(A)$ and at most $\min(R,2^{|U|})$ nonzero values, so $\|\mu_U\|_2^2\ge|\sum_A\mu(A)|^2\max(R^{-1},2^{-|U|})$ by Cauchy–Schwarz. This gives the first inequality; the second follows from $\max(R^{-1},2^{-j})\ge R^{-1}$ and from $\mathbb E\,2^{-j}=(\rho+\frac{1-\rho}2)^m=F^m$. For the refinement write $\max(R^{-1},2^{-j})=2^{-j}+(R^{-1}-2^{-j})_+\ge2^{-j}+\frac1{2R}[2^j\ge2R]$: capture $\ge1-\delta^2$ needs $\frac1{2R}\Pr[j\ge1+\log_2R]\le\frac{\delta^2}{1-\delta^2}F^m$. $\square$

Checks: $R=1$ gives $F^m$ (equality); $R=2^m$ gives $1$ (equality); $m=1$, $R=2$ gives $F/(\rho+\frac{1-\rho}2)=1$.

**Corollary 5.6 (PROVED).** In the same dictionary, with $g=c^m2^m\sum_A\mu(A)u'_A$ for a complex measure $\mu$ on $\{0,1\}^m$:
$$\|g-T^{\otimes m}\|^2=|1-\hat\mu(\emptyset)|^2+\sum_{S\ne\emptyset}\kappa^{|S|}|\hat\mu(S)|^2,\qquad\hat\mu(S)=\sum_A\mu(A)(-1)^{|A\cap S|}.$$
(a) If $\mu\ge0$ then $|\mathrm{supp}\,\mu|\ge\xi^m\hat\mu(\emptyset)^2/\|g\|^2$: decompositions whose coefficients keep the phases of the exact expansion cannot beat $\xi^m$. (b) If $\mu$ is uniform on a linear code $\mathcal C$ then $\|g\|^2=\xi^m|\mathcal C|^{-1}\sum_{c\in\mathcal C}\rho^{|c|}\ge\xi^m/|\mathcal C|$ (MacWilliams).
*Proof.* $K$ has the characters as eigenvectors with eigenvalues $(1+\rho)^{m-|S|}(1-\rho)^{|S|}$, and $|c|^{2m}2^{2m}\cdot2^{-m}(1+\rho)^m=1$. For (a): $\|g\|^2=\sum_S\kappa^{|S|}|\hat\mu(S)|^2=\xi^m\sum_{A,B}\mu(A)\mu(B)\rho^{d(A,B)}\ge\xi^m\sum_A\mu(A)^2\ge\xi^m\hat\mu(\emptyset)^2/|\mathrm{supp}\,\mu|$, using $\sum_S\kappa^{|S|}(-1)^{|S\cap(A+B)|}=(1+\kappa)^{m-d}(1-\kappa)^d$ and $\frac{1-\kappa}{1+\kappa}=\rho$. (b) is the same computation. $\square$

So within this dictionary the problem is a **quadrature problem on the cube**: find a signed measure on few points with $\hat\mu(\emptyset)=1$ and $\sum_{S\ne\emptyset}\kappa^{|S|}|\hat\mu(S)|^2\le\delta^2$. Positive weights need $\xi^m=2^{0.228m}$ nodes by (a), and by Theorem 5.5′ signed and complex weights need $(1-\delta^2)\xi^m$ nodes as well: cancellation buys nothing here.

**5.7 Why the proof stops at product bases (lead).** The proof needs an isometric model in which each dictionary element has a *single-vector* component in every sector while the target is flat in most sectors. For a basis $\{b_0,b_1\}$ of $\mathbb C^2$ with $|\langle b_0,b_1\rangle|=\rho'$ and $T=c_0b_0+c_1b_1$ the same argument gives the exponent $\pi H(q)$ with $\pi=(1-\rho')(|c_0|^2+|c_1|^2)$, $q=|c_1|^2/(|c_0|^2+|c_1|^2)$: $0.1716$ for $\{+,+i\}$, $0.29$ for $\{0,+\}$, $0.35$ for $\{+,-i\}$, $0.60$ for $\{+,-\}$, $1$ for $\{0,1\}$ (HEURISTIC for the last four: computed, not written out). It fails for an overcomplete local dictionary: the Gram matrix of three or more vectors of $\mathbb C^2$ has rank $2$ and dominates no diagonal matrix of rank above $2$, so there is no "private part" for each vector. Entangled stabilizer states are further away still. A sector decomposition adapted to affine subspaces with quadratic phases is what a proof of TE along this line would need.

## 6. Moving small examples: the capture-normalised rank

For a stabilizer span $W$ on $n$ qubits put $\varrho(W)=\dim W/\mathrm{cap}_W(T^{\otimes n})$ and $\varrho_n=\min_W\varrho(W)$.

**Theorem 6.1 (approximate rank at constant error is the capture-normalised rank; PROVED).** For all $m$ and $0<\delta<1$:
$$(1-\delta^2)\,\varrho_m\ \le\ \chi_\delta(T^{\otimes m})\ \le\ \max(1,2\delta^{-2})\,\varrho_m .$$
Moreover $\varrho_{n+n'}\le\varrho_n\varrho_{n'}$, $1<\varrho_n\le\min(\xi^n,\chi(T^{\otimes n}))$, and $\varrho(W)\ge\max(\dim W,\ \lambda_{\min}(G)\,\xi^n)$.

*Proof.* Lower bound: a span with $R=\chi_\delta$ generators at distance at most $\delta$ has capture at least $1-\delta^2$. Upper bound: let $W$ have $R$ generators and capture $c>0$ (possibly tiny), $g=P_WT^{\otimes m}=\sum_Se_ST_S$. Then $e_\emptyset=\langle T^{\otimes m},g\rangle=c$ and $\sum_{S\ne\emptyset}|e_S|^2=\|g\|^2-c^2=c-c^2$. For a subspace $L$ of codimension $d$ and $H=L^\perp$, $g_H=2^{-d}\sum_{h\in H}C^hg=\sum_{S\in L}e_ST_S$ lies in a stabilizer span with $2^dR$ generators (proof of N5), and $\|g_H/c-T^{\otimes m}\|^2=c^{-2}\sum_{S\in L\setminus\emptyset}|e_S|^2$. A uniformly random $L$ contains a fixed $S\ne\emptyset$ with probability below $2^{-d}$, so some $L$ gives squared distance below $2^{-d}\frac{1-c}c$. Take the least $d\ge0$ with $2^d\ge\frac{1-c}{c\delta^2}$; then $2^dR\le\max(1,\frac{2}{\delta^2})\frac Rc$. Submultiplicativity: $W\otimes W'$ has dimension $\dim W\dim W'$ and capture $\mathrm{cap}_W\mathrm{cap}_{W'}$, since $P_{W\otimes W'}=P_W\otimes P_{W'}$. $\varrho_n\le\xi^n$: one product state. $\varrho(W)\ge\lambda_{\min}\xi^n$: N2(b), $\mathrm{cap}\le\|b\|^2/\lambda_{\min}\le RF^n/\lambda_{\min}$. $\square$

The upper bound is sparsification in a general form: the case $W=\mathbb C|+\rangle^{\otimes m}$ is the bound $O(\xi^m/\delta^2)$ of Bravyi et al., derandomised by the Clifford symmetries of $T^{\otimes m}$. It is the "partial symmetrisation" trade-off of the brief, applied where the brief did not apply it: to spans of **small** capture. I have not seen the two-sided statement; I checked it only against notes `00` and `03`.

**Corollary 6.2 (PROVED).**
(a) *No error accumulation.* $\chi_\delta(T^{\otimes(m+m')})\le C_\delta\,\chi_\delta(T^{\otimes m})\,\chi_\delta(T^{\otimes m'})$ with $C_\delta=\max(1,2\delta^{-2})(1-\delta^2)^{-2}$, and $\chi_\delta(T^{\otimes kn})\le\frac2{\delta^2}\big(\frac{\chi_\delta(T^{\otimes n})}{1-\delta^2}\big)^k$. This replaces $\chi_{k\delta}(T^{\otimes kn})\le\chi_\delta(T^{\otimes n})^k$ (whose sharp form, from $\mathrm{cap}_{W^{\otimes k}}=\mathrm{cap}_W^k$, is $\chi_{\sqrt k\delta}$).
(b) *The rate exists and does not depend on $\delta$.* $\alpha^*=\lim_m\frac1m\log_2\varrho_m=\inf_m\frac1m\log_2\varrho_m\in[0,\log_2\xi]$ (Fekete), and $(1-\delta^2)2^{\alpha^*m}\le\chi_\delta(T^{\otimes m})\le2^{\alpha^*m+o(m)}$ for every fixed $\delta\in(0,1)$.
(c) *Any single example moves the rate.* A stabilizer span $W$ on $n_0$ qubits gives $\chi_\delta(T^{\otimes kn_0})\le\frac2{\delta^2}\varrho(W)^k$, so $\alpha^*\le\frac1{n_0}\log_2\varrho(W)$.
(d) *The goal in capture form.* For fixed $\delta\in(0,1)$ and $\beta>0$: $\chi_\delta(T^{\otimes m})=\Omega(m^\beta)$ if and only if every stabilizer span $W$ on $m$ qubits has $\mathrm{cap}_W(T^{\otimes m})=O(\dim W\cdot m^{-\beta})$. In particular the published robust bound gives $\mathrm{cap}_W(T^{\otimes m})=O(\dim W\cdot\log m/m^2)$, and the goal of this round is $\mathrm{cap}_W(T^{\otimes m})\le\dim W\cdot m^{-2-\epsilon}$.

(d) is a statement about spans that are **far** from $T^{\otimes m}$: the regime opposite to TE. Error reduction (`03`) moved the problem to error $2^{-Bm}$; Theorem 6.1 moves it to capture $m^{-O(1)}$ or $2^{-\alpha m}$. Both are equivalent to the constant-error problem.

**Question SA$_T$ (subadditive capture; OPEN, the sharpest form of the adversary's task).** Is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span $W$? Equivalently $\varrho_n=\xi^n$ for all $n$, equivalently $\alpha^*=\log_2\xi$: sparsification is optimal. A single $W$ with $\mathrm{cap}_W(T^{\otimes n})>F^n\dim W$ ("superadditive capture") refutes it and lowers the exponent $0.2284$ of the best known approximation; that is the finite object the adversary should look for. SA$_T$ would give $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)\xi^m$ and $\chi(T^{\otimes m})\ge\xi^m$, far beyond the goal, so I do not claim it is true; any bound $\mathrm{cap}_W\le F_1^n\dim W$ with $F_1<1$ gives TE at constant error.

What is known about SA$_T$ (all PROVED):
1. It holds when $W$ has an orthonormal basis of stabilizer states (capture is the sum of the fidelities), in particular for stabilizer code spaces and for two states with overlap $2^{-1/2}$.
2. It holds for every sub-family of the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ (Theorem 5.5′), although those Gram matrices are exponentially ill-conditioned.
3. It holds trivially when $F^n\dim W\ge1$: all $W$ for $n\le4$, so $\varrho_n=\xi^n$ for $n\le4$. The first open case is $(n,\dim W)=(5,2)$: two stabilizer states capturing more than $2F^5\approx0.906$ of $T^{\otimes5}$.
4. For two states with fidelities $f_1,f_2$ and overlap $\gamma$: $\mathrm{cap}=\frac{f_1+f_2-2\mathrm{Re}(\bar b_1\gamma b_2)}{1-|\gamma|^2}$. Superadditivity needs $\mathrm{Re}(\bar b_1\gamma b_2)<0$ or nearly so ("anti-aligned" overlaps). **No pair of product stabilizer states is superadditive.** Proof: common tensor factors multiply the capture by at most $F$ each, so let the two states differ at all $k$ positions; $k\le4$ is item 3 and an orthogonal position gives $\gamma=0$, so let $k\ge5$ and $|\gamma|=\rho^k$. If every position is of type $\{|+\rangle,|{+i}\rangle\}$ use item 2. Otherwise one state has a factor outside $\{|+\rangle,|{+i}\rangle\}$, of fidelity at most $\frac12=0.586F$, so $f_1+f_2+2|\gamma|\sqrt{f_1f_2}\le F^k(1.586+1.531\rho^k)\le1.857F^k<2F^k(1-2^{-k})$. One-qubit phases: $\bar b_1\gamma b_2$ has argument $0$ for $\{+,+i\}$, $\pm\frac\pi8$ for $\{0\text{ or }1,\ +\text{ or }{+i}\}$, $\pm\frac{3\pi}8$ for $\{0\text{ or }1,\ -\text{ or }{-i}\}$, and $\pi$ for $\{-,-i\}$: anti-alignment exists, but only between states of low fidelity. The pairs $\{|{+}{+}\rangle,\hat\sigma_0\}$ and $\{|{+}{+}\rangle,\hat\sigma_1\}$ with the two-qubit cat states are aligned (argument $0$). Example 2.3 has $\varrho=2/0.890=2.25>\xi^3=1.61$; exact decompositions have $\varrho=\chi(T^{\otimes n})$, which is $2,2,3,4,6,6$ for $n\le6$ against $\xi^n\le2.59$, and the best known exact rate $3^{1/4}\approx1.316$ is above $\xi\approx1.172$; the cat span of $\mathrm{cat}_6$ has $\varrho\ge3>\xi^6=2.59$.
5. The analogue for general targets is **false**: for $\psi=(|0000\rangle-|{+}{+}{+}{+}\rangle)/\sqrt{3/2}$ and $W=\mathrm{span}(|0000\rangle,|{+}{+}{+}{+}\rangle)$, $\mathrm{cap}_W(\psi)=1$ while the stabilizer fidelity of $\psi$ is $\frac38$ (amplitudes $\frac34$ at $0$ and $-\frac14$ elsewhere, norm squared $\frac32$; best stabilizer states: the sign $(+,-,-,-)$ on a plane through $0$, or a quadratic sign with twelve minus signs on the full space, both with overlap squared $\frac{9/4}{6}=\frac{9}{24}=\frac38$; affine subspaces missing $0$ give at most $\frac13$, complex phases at most $\frac13$). So $1>2\cdot\frac38$. SA$_T$, if true, is a property of $T^{\otimes n}$ and not of stabilizer spans.

## 7. Candidates and what kills them

By Theorem 6.1 a candidate is useful exactly when its capture-normalised rank $\varrho(W)=\dim W/\mathrm{cap}_W$ is below the value $\xi^n$ of a single product state; it refutes TE only if $\frac1n\log_2\varrho\to0$ along a sequence, and it refutes the goal only if $\varrho_n=n^{O(1)}$ with exponent at most $2$.

| candidate | $\varrho$ or outcome | what kills it |
|---|---|---|
| one product state $u_A$ | $\xi^n$ | baseline (sparsification) |
| independent sampling from any decomposition, orbit sampling | $\ge\xi^n$ | N1 and the variance identity 4.6 |
| any sub-family of $\{\lvert+\rangle,\lvert{+i}\rangle\}^{\otimes n}$, any coefficients | $\ge\xi^n$ | Theorem 5.5′: one private vector per sector, target flat |
| all of $d$ qubits tensor $\lvert+\rangle^{\otimes(n-d)}$ (ill-conditioned, $\lambda_{\min}=(1-\rho)^d$) | $\chi(T^{\otimes d})\,\xi^{n-d}$ | N2(b): bottom eigenvector not aligned with $b$ |
| orthonormal stabilizer families, stabilizer code spaces | $\ge\xi^n$ | capture is a sum of fidelities |
| pairs of product stabilizer states | $\ge\xi^n$ | Section 6, item 4: anti-aligned pairs have low fidelity |
| functions of $\lvert x\rvert$ mod $4$ (symmetric stabilizer states) | $\approx2\xi^n$ | 4.4; sharper: the space is spanned by $\lvert{\pm}\rangle^{\otimes n},\lvert{\pm i}\rangle^{\otimes n}$ with $\lVert b\rVert^2=2F^n+2(1-F)^n$ and, by Gershgorin, $\lambda_{\min}\ge1-2^{1-n/2}$ |
| full $S_n$-orbits of juntas, polynomials of degree $d$ in $x$ or $\lvert x\rvert$ | $\ge2^{0.60n}$ terms | level concentration 4.5 |
| polynomial fit of $\zeta^w$ on the window $\lvert w-\frac n2\rvert\le L$ | distance $1-o(1)$ | 4.5: degree $0.146\,n$ needed in $\ell_2$; cut-offs are Dicke projections |
| rational plane vectors $\phi_t$ (near misses through the plane) | $\ge\frac12\chi(T^{\otimes n})$ | Proposition 2.1 |
| approximants with sparse or subspace-avoiding magic error | $\ge\chi(T^{\otimes n})/2N$ | N5 |
| Newton step in the plane, entrywise Newton | rank $2^{n-1}$, or rank$^{O(K)}$ for error$^K$ | rank squares when the error squares |
| exact decompositions (QPG recursion, $\mathrm{cat}_6$) | $3^{n/4}>\xi^n$ | exact rank is above the extent |
| tensor powers of Example 2.3 | $2.25^{n/3}\approx1.31^n$ | $\dim W=2>\xi^3\approx1.61$ |

**No candidate survives.** Every construction I could analyse has $\varrho\ge\xi^n$: none improves on sparsification, let alone reaches $2^{o(n)}$. I found no superadditive span, and I could not prove that none exists.

**The common cause.** In the rows that end in $\varrho\ge\xi^n$ the capture is bounded by a sum of fidelities, either because the family is (after a Clifford) orthogonal, or because the overlaps $\bar b_i\,G_{ij}\,b_j$ of the high-fidelity members are positive ("aligned"), so that non-orthogonality **reduces** capture. A span beats sparsification only if high-fidelity stabilizer states of $T^{\otimes n}$ have anti-aligned overlaps. On one qubit the anti-aligned pair is $\{|-\rangle,|{-i}\rangle\}$, the two states of **lowest** fidelity; this is the Galois conjugate of the aligned pair $\{|+\rangle,|{+i}\rangle\}$ and the same phenomenon as N3(b): what helps $T^{\otimes n}$ hurts $(ZT)^{\otimes n}$ and conversely. A proof of SA$_T$, or of any bound $\mathrm{cap}_W\le F_1^n\dim W$, would have to show that this alignment persists for entangled stabilizer states. That is the lead: **an alignment (positivity) statement for the matrix $\big(\bar b_iG_{ij}b_j\big)$ on the stabilizer states of large fidelity**, in place of a conditioning statement for $G$ alone.

**Three formulations of what is missing, in decreasing strength.**
1. SA$_T$: $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ (true in all rows above; first open case $n=5$, $\dim W=2$).
2. PC$_\gamma$, $\gamma<\frac12$: $\Lambda(R)\ge\exp(-R^\gamma)$ (best construction $R^{-2}$). Implies the goal by Proposition 5.3. Independent of $T$.
3. The goal itself in capture form: $\mathrm{cap}_W(T^{\otimes n})\le\dim W\cdot n^{-2-\epsilon}$ (Corollary 6.2(d)).
The relation between them: $\varrho(W)\ge\max(\dim W,\lambda_{\min}(G)\xi^n)$, so $\varrho_n\ge\min_R\max(R,\Lambda(R)\xi^n)$.

## Hand-back

### PROVED (complete proofs above; the fidelity $F^m$ of $T^{\otimes m}$ is the only quoted input)

1. Theorem 6.1 and Corollary 6.2: $(1-\delta^2)\varrho_m\le\chi_\delta(T^{\otimes m})\le2\delta^{-2}\varrho_m$; $\varrho$ submultiplicative; rate $\alpha^*$ exists and is $\delta$-independent; $\chi_\delta$ submultiplicative up to $C_\delta$; goal $\Leftrightarrow$ $\mathrm{cap}_W\le\dim W\cdot m^{-2-\epsilon}$.
2. Theorem 5.5′ (and 5.5, 5.6): subadditive capture and the bound $(1-\delta^2)\xi^m$ for the product dictionary $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$ with arbitrary coefficients.
3. Proposition 2.1, Corollary 2.2, Examples 2.3, 2.4: rational points of the plane, factor $2$, distance formula, the $m=3$ near miss.
4. N1–N5 of Section 3.
5. Section 4: equivalence with the quartic sign $(-1)^{e_4}$ up to a factor $4$; orbit-sum formulas; level concentration; random sampling capped at $\xi^m$.
6. Proposition 5.3 (PC$_\gamma\Rightarrow$ goal, PC $\Rightarrow$ exponential) and Remark 5.4 ($\Lambda(R)>0$, $\Lambda(R)\le1-\cos\frac\pi{R+1}$).
7. Section 6 items 1–5: SA$_T$ for orthonormal-basis spans, product pairs, $n\le4$; failure of the analogue for general targets.

### HEURISTIC
- The exponents listed in 5.7 for product bases other than $\{+,+i\}$; the "period $4$ times envelope" reading in 4.3.

### OPEN
- SA$_T$: is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for all stabilizer spans? First case $(n,\dim W)=(5,2)$. Any weaker exponential form gives TE at constant error.
- PC$_\gamma$: is $\Lambda(R)\ge\exp(-R^\gamma)$ for some $\gamma<\frac12$? Is $\Lambda(R)\ge R^{-C}$? Can $\Lambda(R)$ be made smaller than $R^{-2}$?
- Whether rational plane points of large height can have rank below $\chi(T^{\otimes m})$.
- Whether N1–N5 are jointly consistent with $R=m^{O(1)}$ (I believe yes; no model given here).

### Proposed cards (one claim each; none added to the ledger)

- **S41660** (theorem) Plane rational points: for a stabilizer span $W$, $W\cap P_m$ is $0$, $P_m$ or a $\mathbb Q(i)$-rational line; $\chi(\phi_t)=\chi(\tau_m)$ for irrational $t$ and $\ge\frac12\chi(\tau_m)$ for $t\in\mathbb Q(i)^\times$. uses: S3601.
- **S41661** (example) $\mathrm{span}(\mathbf 1,(-1)^{e_2})$ on $3$ qubits has capture $\frac{10+3\sqrt2}{16}$ of $T^{\otimes3}$ and contains $\phi_1=i^{\lfloor|x|/2\rfloor}$. uses: S41660.
- **S41662** (theorem) Magic profile: $p_S=r_S+\sqrt2q_S$, $p_{S^c}=r_S-\sqrt2q_S$, $r,q\in\frac1D\mathbb Z$ with $D=2^m\det\tilde G$; $\mathrm{dist}\ge1/D$ for a near miss; both cat captures at least $(\sqrt{2(1-\delta^2)}-1)^2$. uses: S41585.
- **S41663** (theorem) Magic-support bound N5: a vector of a stabilizer span with $R$ generators and $e_\emptyset\ne0$ has at least $\chi(T^{\otimes m})/2R$ further nonzero magic coefficients; subspace form N5(a),(c).
- **S41664** (theorem) $\frac14\chi_\delta((-1)^{e_4})\le\chi_\delta(T^{\otimes m})\le4\chi_\delta((-1)^{e_4})$. Duplicate check needed.
- **S41665** (theorem) Level concentration: $\mathrm{cap}_{\mathcal L_d(b)}(T^{\otimes m})=\Pr[\mathrm{Bin}(m,\pi_b)\le d]$; consequences for degree-$d$ polynomials and $S_m$-invariant junta families.
- **S41666** (theorem) Independent sampling from any decomposition of any $\delta$-approximant has mean-square error at least $((1-\delta)^2\xi^m-(1+\delta)^2)/R$.
- **S41667** (theorem) $\Lambda(R)>0$ is dimension-free and $\Lambda(R)\le1-\cos\frac\pi{R+1}$.
- **S41668** (stated, open) PC$_\gamma$: $\Lambda(R)\ge\exp(-R^\gamma)$.
- **S41669** (reduction) assumes S41668 with $\gamma<\frac12$; concludes the approximate form of S0023 ($\chi_\delta(T^{\otimes m})\ge(cm)^{1/\gamma}$). Proof: Proposition 5.3. uses: N2.
- **S41670** (theorem) Product dictionary: $\mathrm{cap}\le F^m/\mathbb E_{j\sim\mathrm{Bin}(m,1-\rho)}\max(R^{-1},2^{-j})\le\min(1,RF^m)$ for $R$ states of $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$; hence $R\ge(1-\delta^2)\xi^m$.
- **S41671** (theorem) $(1-\delta^2)\varrho_m\le\chi_\delta(T^{\otimes m})\le\max(1,2\delta^{-2})\varrho_m$ and $\varrho_{n+n'}\le\varrho_n\varrho_{n'}$. Duplicate check needed.
- **S41672** (theorem) Corollary 6.2: the rate $\alpha^*$; $\chi_\delta(T^{\otimes(m+m')})\le C_\delta\chi_\delta(T^{\otimes m})\chi_\delta(T^{\otimes m'})$; capture form of the goal. uses: S41671.
- **S41673** (stated, open) SA$_T$: $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every stabilizer span; equivalently $\alpha^*=\log_2\xi$.
- **S41674** (theorem) SA$_T$ holds for spans with an orthonormal stabilizer basis, for pairs of product stabilizer states, and for $n\le4$. uses: S41670.
- **S41675** (example) For $\psi\propto|0000\rangle-|{+}{+}{+}{+}\rangle$ the stabilizer fidelity is $\frac38$, so capture is superadditive for general targets.

### Attempts

- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **reduced**: adversary search for few-term approximants of $T^{\otimes m}$; approximate rank at constant error equals the capture-normalised rank $\varrho_m$ up to $2\delta^{-2}$ (Theorem 6.1), so the task is superadditive capture SA$_T$; no superadditive span found.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **barrier**: combinations of the product states $\{|+\rangle,|{+i}\rangle\}^{\otimes m}$ (signed kernel quadrature on the cube): capture at most $RF^m$ by the sector decomposition, so at least $(1-\delta^2)\xi^m$ terms; the argument needs a local basis and fails for overcomplete or entangled dictionaries.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **barrier**: near misses through the plane $P_m$ via rational points and Pell convergents: any span containing a plane vector off the cat axes has at least $\chi/2$ generators; the Newton step for $\sqrt i$ squares the rank.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **barrier**: symmetric constructions (orbit sums, Krawtchouk and matching sums, window polynomials, functions of the weight mod $4$): class averages carry period-8 content only at the level of the fidelity; degree $0.146m$ needed; full orbits cost $2^{0.60m}$.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **barrier**: independent sampling of any decomposition: mean-square error $(\|c\|_1^2-1)/R$ with $\|c\|_1\ge(1-\delta)\xi^{m/2}$.
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **stalled**: ill-conditioned families: best constructions have $\lambda_{\min}\approx R^{-2}$ (paths) and $R^{-1.77}$ (products), with bottom eigenvectors not aligned with the overlap vector; whether $\Lambda(R)$ decays faster than polynomially is open (PC$_\gamma$ would give the goal).
- 2026-11-26 `attacks/round64-spectral-point/13-adversary.md` **partial**: necessary conditions N1–N5 (norm, conditioning, Galois profile, denominators, magic spread) derived; no contradiction with polynomial rank obtained from them.

### What I would try next

1. Decide the first open case of SA$_T$ by a finite search (two stabilizer states on $5$ qubits, then $\varrho_n$ for $n\le7$); this needs computation, which this round excludes. Either outcome is a result: a superadditive span improves the exponent $0.2284$, and its absence up to $n=7$ supports $\alpha^*=\log_2\xi$.
2. Prove alignment beyond product states: for stabilizer states $s_i$ of fidelity at least $\theta F^n$, show that the Hermitian matrix $(\bar b_iG_{ij}b_j)$ dominates a positive multiple of its diagonal. Theorem 5.5′ does this for $\{|+\rangle,|{+i}\rangle\}^{\otimes n}$ through the sector model; the next dictionary to try is products of the six one-qubit states, then Clifford orbits of them under the $C^h$.
3. Bound $\Lambda(R)$ from below using the metric structure of stabilizer overlaps ($|G_{ij}|\in\{0,2^{-d_{ij}/2}\}$ with $d$ a metric, Remark 5.4): a polynomial bound would settle TE.
