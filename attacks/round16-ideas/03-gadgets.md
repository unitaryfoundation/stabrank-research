# Route 03: phase-gadget algebra of code states (2026-09-19)

No computation: everything below is by hand.

## Plan

1. Put code states in phase-polynomial normal form over $\mathbb Z_8$ (multilinear coefficients $a_S$), identify the "free" relations (spider nests) and the Clifford-trivial part.
2. Explain the halving $\chi(T^{\otimes5})=6\to\chi(\mathrm{cat}_6)=3$ in that language.
3. Hand search: other gadget configurations (blocks, complementary blocks, Fano lines, $(n-1)$-subsets, duals) with explicit decompositions.
4. General $\mathbb Z_8$ coefficients (CS / CCZ-type gadgets), their gluing rule and rate formula.

## Progress log

### 2026-09-19, step 1: normal form, excess, the gluing rule in gadget language

**Setup.** Gadget state $\psi_R=\sum_{y\in\mathbb F_2^n}\omega^{f_R(y)}\ket y$, $f_R(y)=\sum_{r\in R}[r\cdot y]$, $R$ a multiset of $m$ nonzero vectors spanning $\mathbb F_2^n$ ($[\,\cdot\,]\in\{0,1\}$ the integer lift). The map $y\mapsto(r\cdot y)_{r\in R}$ identifies $\psi_R$ with the code state $\sum_{x\in C}\omega^{\lvert x\rvert}\ket x$, $C$ of length $m$, $\dim C=n$, $k=m-n$ ($C=L^\perp$, $\dim L=k$).

**Lemma 1.1 (multilinear expansion; Proved).** Every $f:\mathbb F_2^n\to\mathbb Z_8$ has a unique expansion $f=\sum_S a_Sy^S$ ($y^S=\prod_{i\in S}y_i$, $a_S\in\mathbb Z_8$), and
$$[\textstyle\bigoplus_{i\in S}y_i]=\sum_{\emptyset\ne T\subseteq S}(-2)^{\lvert T\rvert-1}y^T .$$
*Proof.* Induction on $\lvert S\rvert$ with $[a\oplus b]=a+b-2ab$ for $a,b\in\{0,1\}$. Mod 8 only $\lvert T\rvert\le3$ survive. $\square$

Hence $f_R=\sum_ia_iy_i+\sum a_{ij}y_iy_j+\sum a_{ijk}y_iy_jy_k$ with
$$a_i=\#\{r\ni i\},\qquad a_{ij}=-2\,\#\{r\supseteq\{i,j\}\},\qquad a_{ijk}=4\,\#\{r\supseteq\{i,j,k\}\}\pmod 8 .$$
In code language, with $g_1,\dots,g_n$ the rows of a generator matrix of $C$: $a_i\equiv\lvert g_i\rvert$, $a_{ij}\equiv-2\lvert g_i\wedge g_j\rvert$, $a_{ijk}\equiv4\lvert g_i\wedge g_j\wedge g_k\rvert$ (the triorthogonality data).

**Lemma 1.2 (what is free; Proved).** A full-support phase state $\omega^f$ is a stabilizer state iff $a_i$ even, $a_{ij}\equiv0\pmod4$, $a_{ijk}\equiv0$ and $a_S=0$ for $\lvert S\rvert\ge4$ (up to a constant). So, modulo diagonal Cliffords, a gadget state is determined by three $\mathbb F_2$-objects
$$\tau_i=a_i\bmod2\ (\text{"T part"}),\quad \sigma_{ij}=\tfrac{a_{ij}}2\bmod2\ (\text{"CS part"}),\quad \kappa_{ijk}=\tfrac{a_{ijk}}4\bmod 2\ (\text{"CCZ part"}).$$
*Proof.* Rule 4 of the brief: $\omega^f=i^{\ell}(-1)^q$ means $f=2\ell+4q$ with $\ell$ linear (0/1-lift) and $q$ quadratic; expand. $\square$
A gadget with odd coefficient $c$ equals a coefficient-1 gadget times a Clifford ($\omega^{c[p]}=\omega^{[p]}\,i^{\frac{c-1}2[p]}$ and $i^{[p]}=e^{i\pi(1-Z_p)/4}$ is Clifford); even coefficients are Clifford. So "general $\mathbb Z_8$-combinations of parities" (task 3) are, up to Clifford, gadget sets with multiplicities mod 2 — see step 3.1.

**Spider nests (Proved).** For $R=\mathbb F_2^s\setminus0$ one has $f_R(y)=2^{s-1}[y\ne0]$: $s=2$: $i^{[y\ne0]}$ (3 gadgets); $s=3$: $(-1)^{[y\ne0]}=$ Clifford $\times$ CCZ (7 gadgets, the T-count-7 CCZ); $s\ge4$: trivial (15 gadgets = identity, the 15-to-1 code). (Proof: for $y\ne0$ exactly $2^{s-1}$ of the nonzero $r$ have $r\cdot y=1$.) By Lemma 1.2 the relations "$\sum c_r[r\cdot y]\equiv$ Clifford" are exactly the $c\in\mathbb Z_8^R$ killing $a_i\bmod2$, $a_{ij}\bmod4$, $a_{ijk}\bmod8$ — a linear condition, no further combinatorics needed. The basic cube-type relation is $4y_iy_jy_k=[ijk]-[ij]-[ik]-[jk]+[i]+[j]+[k]$ (check: $[ijk]=e_1-2e_2+4e_3$, pairs sum to $2e_1-2e_2$, singles to $e_1$ in the three variables).

**Gluing in gadget language (Proved).** Contracting qubit $a$ of $\psi_{R_1}$ and qubit $b$ of $\psi_{R_2}$ with $\langle00\rvert-i\langle11\rvert$ ($=\langle\mathrm{cat}_2\rvert$) imposes the linear constraint $r_a\cdot y=r'_b\cdot y'$ and replaces the two gadgets by $\omega^{2[p]}(-i)^{[p]}=1$. So $n\to n_1+n_2-1$, $m\to m_1+m_2-2$. The same contraction on two qubits of *one* state ("self-gluing") gives $n\to n-1$, $m\to m-2$. Define the **excess**
$$d(R)=2n-m=m-2k .$$
It is additive under gluing and invariant under self-gluing, while $\chi$ is submultiplicative / non-increasing. Rederivation of QPG Thm 4: take $j$ copies of a codim-$k$ state, glue along a connected graph with $jk-1$ edges (possible since $2k<m$; each edge uses two fresh qubits whose parities are independent in the current code, otherwise the constraint is void — generic choice, as in QPG), get a codim-1 state ($\mathrm{cat}_M$ up to local Clifford) with $M=jd$ and $\chi\le\chi(\psi_R)^j$, then $\chi(T^{\otimes M})\le2\chi(\mathrm{cat}_M)$. Rate $\log_2\chi(\psi_R)/d(R)$.

**Proposition 1.3 (excess is bounded by the quadratic magic; Proved).** Let $B$ be the symmetric $n\times n$ matrix over $\mathbb F_2$ with $B_{ii}=\tau_i$, $B_{ij}=\sigma_{ij}$, i.e. the Gram matrix $B_{ij}=\lvert g_i\wedge g_j\rvert\bmod2$ of $C$. Then
$$d(R)\le\operatorname{rank}_{\mathbb F_2}B,\qquad\text{with equality iff }C^\perp\subseteq C .$$
*Proof.* $\ker B=C\cap C^\perp$. $d=2n-m=n-\dim C^\perp\le n-\dim(C\cap C^\perp)=\operatorname{rank}B$, equality iff $C^\perp\subseteq C$. $\square$

Consequences. (i) If $\psi_R$ is a stabilizer state then $\tau=\sigma=0$, $B=0$, $d\le0$: stabilizer code states never have positive excess (consistency check of the rate formula). (ii) **The cubic part $\kappa$ contributes nothing to the excess.** The excess is paid for by T and CS content only; CCZ content is "free" in $d$ but may lower the gadget count needed for a given $B$ (see step 2). (iii) Under $y\mapsto Ay$ (CNOT circuits) $B\mapsto A^{\mathsf T}BA$; over $\mathbb F_2$ a symmetric form is congruent to $I_r\oplus0$ (non-alternating) or $H^{\oplus s}\oplus0$ (alternating, $H=\begin{pmatrix}0&1\\1&0\end{pmatrix}$). So **every** code state is Clifford-equivalent to $(-1)^{\kappa'(y)}\big(T^{\otimes r}\otimes\ket+^{\otimes(n-r)}\big)$ or to $(-1)^{\kappa'(y)}\big(\mathrm{CS}^{\otimes s}\ket{+}^{\otimes 2s}\otimes\ket+^{\otimes(n-2s)}\big)$ with $\kappa'$ a cubic, and $d\le r$ resp. $d\le2s$.

### 2026-09-19, step 2: why the parity gadget halves the rank

**(a) Digit identity (Proved).** With $w=\lvert y\rvert=w_0+2w_1+4w_2+\dots$ one has $\omega^w=\omega^{w_0}i^{w_1}(-1)^{w_2}$, and the full-parity gadget is exactly $\omega^{[y_1\oplus\dots\oplus y_n]}=\omega^{w_0}$. Hence
$$\omega^{w+w_0}=i^{w_0+w_1}(-1)^{w_2}=i^{\lceil w/2\rceil}\qquad(\lceil w/2\rceil=w_0+w_1+2w_2\bmod4).$$
The extra gadget replaces the only T-type digit $\omega^{w_0}$ by the S-type digit $i^{w_0}$: all linear coefficients become even ($\tau=0$), the Gram form turns from $B=I_n$ (non-alternating, rank $n$) into $B=J+I$ (alternating, rank $n-1$ for $n$ odd). The state is T-free: only CS and CCZ content remain.

**(b) cat is a CS path state (Proved, exact integer identity).** Use the basis $g_j=e_j+e_{j+1}$ of the even code of length $m$, i.e. $x=(y_1,y_1\oplus y_2,\dots,y_{m-2}\oplus y_{m-1},y_{m-1})$ ("domain walls" of $0\,y\,0$). Then, as integers,
$$\lvert x\rvert=y_1+\sum_{j=1}^{m-2}(y_j+y_{j+1}-2y_jy_{j+1})+y_{m-1}=2\sum_jy_j-2\sum_jy_jy_{j+1},$$
so $\mathrm{cat}_m\cong\sum_y i^{\sum_jy_j}\,i^{-\sum_jy_jy_{j+1}}\ket y=S^{\otimes(m-1)}\prod_{j}\mathrm{CS}^\dagger_{j,j+1}\ket+^{\otimes(m-1)}$: **the CS graph state of the path $P_{m-1}$, with no cubic part at all.** $\kappa$ is basis dependent; in the "singles + full parity" basis the same state has $\sigma=K_n$, $\kappa=K_n^{(3)}$. $B$ = adjacency of $P_{m-1}$: rank $m-2$ ($m$ even) or $m-1$ ($m$ odd); $d=m-2$ in both cases, equality $d=\operatorname{rank}B$ iff $m$ even (then $C^\perp=\langle1^m\rangle\subseteq C$).

**(c) The $\mathbb Z_4$ splitting lemma (Proved).** For $g\in\mathbb Z_4$:
$$i^g=\tfrac{-1+i}2+\tfrac{-1-i}2(-1)^g+2\,[g=0]-2i\,[g=3]$$
(check: $g=0$: $-1+2=1$; $g=1$: $\tfrac{-1+i+1+i}2=i$; $g=2$: $\tfrac{-1+i-1-i}2=-1$; $g=3$: $i-2i=-i$). Multiplying by $i^{c}$, the two exceptional levels can be any cyclically adjacent pair $\{c,c-1\}$. For an even code $C$ put $g(x)=\lvert x\rvert/2\bmod4$; $g\bmod2$ is an $\mathbb F_2$-quadratic form, so
$$\chi\Big(\sum_{x\in C}\omega^{\lvert x\rvert}\ket x\Big)\le2+\chi\big(D_c\big),\qquad D_c=\sum_{x\in C,\ \lvert x\rvert\equiv2c\text{ or }2c-2\ (8)}\omega^{\lvert x\rvert}\ket x .$$
For $\mathrm{cat}_6$ with $c=0$: $D_0$ lives on weights $0,6$, i.e. $\ket{0^6}-i\ket{1^6}$, one stabilizer state; this is exactly the known decomposition $\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$.

**Reading.** Halving = (T-content removed by one gadget) + ($\mathbb Z_4$ phase fitted by two $\pm1$ stabilizer phases up to two adjacent levels) + (those two levels are single points, which merge into one Pauli pair). The last item is the fragile one.

**(d) How small can the defect be? (Heuristic, with exact identity.)** Level counts: with $S_1=\sum_{x\in C}\omega^{\lvert x\rvert}$, the number of codewords on the two bad levels is at least $2^{n-1}-\tfrac{\sqrt2}2\lvert S_1\rvert$ (Fourier on $\mathbb Z_4$: $N_c+N_{c-1}=\tfrac14\big(2^{n+1}+2\,\mathrm{Re}(i^{-c}(1+i)S_1)\big)$). MacWilliams gives the exact identity
$$S_1=2^{n-m}(1+\omega)^m\sum_{z\in L}t^{\lvert z\rvert},\qquad t=\tfrac{1-\omega}{1+\omega}=-i\tan\tfrac\pi8,$$
so $\lvert S_1\rvert/2^n=\cos^m(\pi/8)\,\lvert A_L(t)\rvert$ with $\cos(\pi/8)=0.924$, $\tan(\pi/8)=0.414$. An $O(1)$ defect needs $\lvert A_L(t)\rvert\approx0.707\cdot1.082^m$; words of $L$ of weight 4 contribute $+0.029$ each, weight 2 contribute $-0.17$. Check: $\mathrm{cat}_6$: $A_L=1-0.005$, $\lvert S_1\rvert/2^5=0.62$, defect $\approx2$. For $m\ge8$ the needed $A_L$ forces $\gtrsim11$ weight-4 words in $L$, hence $\dim L\ge4$ and $d=m-2k\le0$. So the "two full-support terms + tiny defect" mechanism of $\mathrm{cat}_6$ cannot be repeated at larger excess; the defect is a positive fraction of $C$ and must itself be decomposed (this is the gadget-side face of the round-15 mod-4 wall).

### 2026-09-19, step 3: general $\mathbb Z_8$ coefficients, other contractions, graph (cut) states

**3.1 Mixed coefficients give nothing new (Proved).** $f=\sum_rc_r[r\cdot y]$, $c_r\in\mathbb Z_8$: by Lemma 1.2's remark $\omega^f$ is Clifford-equivalent to the gadget state of the set $R_{\rm odd}=\{r:c_r\text{ odd}\}$. Coefficients $\pm2$ (CS-type "$i$-gadgets" on a parity) and $4$ are Clifford. A CS gate is itself three gadgets ($2y_1y_2=[y_1]+[y_2]-[y_1\oplus y_2]$), a CCZ seven. More generally $T^{\otimes m}\phi$ for *any* stabilizer $\phi$ is a (coset) code state: $\phi=$ diagonal Clifford $\cdot$ uniform state on an affine $A$, $T^{\otimes m}$ commutes with the diagonal part, and a coset $s+C$ differs from $C$ by $\omega^{\lvert s\rvert}\prod_{i\in s}S^\dagger_i$. So the class "level-3 diagonal magic applied to stabilizer states" = code states, with the excess $d=2n-m$ computed from any odd-coefficient realisation (fewer gadgets = larger $d$; $d$ of a state is $2n-t(f)$ with $t$ the T-count of the phase polynomial, the Amy–Mosca quantity).

**3.2 Other contractions are worse (Proved).** Contracting $s$ qubits (whose parities become identified) with a stabilizer bra $\langle0^s\rvert+\lambda\langle1^s\rvert$, $\lambda\in\mu_4$: the $s$ gadgets merge into $\omega^{s[p]}\lambda^{[p]}$, Clifford iff $s$ even. $n\to n-(s-1)$, $m\to m-s$ ($s$ even) or $m-(s-1)$ ($s$ odd, one gadget survives): $\Delta d=-2(s-1)+s=2-s$ resp. $-2(s-1)+(s-1)=1-s$. Only $s=2$ (Bell / $\langle\mathrm{cat}_2\rvert$) preserves $d$; $\langle0\rvert$ on one qubit costs 1. So the $\langle\mathrm{cat}_2\rvert$ gluing is the unique $d$-preserving identification, and QPG's formula is the natural rate for code states *within Z-type (phase-polynomial) operations*.

**3.3 A monotone for the phase-polynomial world (Proved).** Let $\rho(\psi)=\operatorname{rank}_{\mathbb F_2}B$. It is invariant under CNOT circuits (congruence) and diagonal Cliffords (they change $a_i$ by even, $a_{ij}$ by multiples of 4), additive under $\otimes$, and non-increasing under Z-type postselection (restriction to an affine subspace: $B\mapsto P^{\mathsf T}BP$) and under adding $\ket+$/$\ket0$ ancillas. $\rho(T^{\otimes N})=N$. Hence **from $\psi^{\otimes j}$ one cannot obtain $T^{\otimes N}$ with $N>j\rho(\psi)$ by CNOT + diagonal Clifford + Z-postselection**, and QPG's gluing achieves $jd$ with $d\le\rho$, equality for dual-containing codes. Examples: $\rho(\mathrm{cat}_5)=4>d=3$, $\rho(\mathrm{cat}_{2l+1})=2l$. Even if $\rho$ were achievable, $\log_2\chi/\rho$ is $\log_23/4$ for $\mathrm{cat}_5$ and $\mathrm{cat}_6$, $\log_26/6$ for $\mathrm{cat}_7,\mathrm{cat}_8$, $\le\log_29/8$ (a tie) for $\mathrm{cat}_9$: no cat gains. Caveat: $\rho$ is *not* a monotone for general stabilizer operations (Hadamard-basis postselection converts CCZ, $\rho=0$, into $T$'s catalytically — route 05 territory).

**3.4 Cut states: the $\kappa$-free code states are graph Laplacian states (Proved).** Let $\Gamma$ be a connected graph on $N$ vertices, one of them the ground $0$. Its cut space $C_\Gamma=\{\delta(S)\}\subseteq\mathbb F_2^{E}$ has $\dim N-1$, and $\lvert\delta(S)\rvert=\mathbf 1_S^{\mathsf T}L_\Gamma\mathbf 1_S=\sum_v\deg(v)y_v-2\sum_{uv\in E}y_uy_v$ (integer identity, $y_0=0$). So
$$\Psi_\Gamma:=\sum_{x\in C_\Gamma}\omega^{\lvert x\rvert}\ket x\cong\sum_{y\in\mathbb F_2^{N-1}}\omega^{\,y^{\mathsf T}L_\Gamma y}\ket y=\prod_vT_v^{\deg v}\prod_{uv\in E}\mathrm{CS}^\dagger_{uv}\ket+^{\otimes (N-1)},$$
$$d(\Gamma)=2(N-1)-\lvert E\rvert,\qquad \text{rate }\log_2\chi(\Psi_\Gamma)/d(\Gamma).$$
$\Psi_\Gamma$ depends only on the cycle matroid of $\Gamma$ (independent of the ground). Dictionary: star $K_{1,n}\mapsto T^{\otimes n}$ (cuts of a tree = everything); cycle $C_m\mapsto\mathrm{cat}_m$ ($L$ = cycle space $=\langle1^m\rangle$); theta graph $\theta(a,b,c)\mapsto$ the round-12 code $(a,b,c)$; parallel bond $B_p\mapsto\ket{0^p}+\omega^p\ket{1^p}$ ($d=2-p$). Conversely every code whose generator matrix has columns of weight $\le2$ is a cut space (columns $e_v$ = edges to the ground). $\langle\mathrm{cat}_2\rvert$-gluing of $\Psi_{\Gamma_1},\Psi_{\Gamma_2}$ along edges $e_1,e_2$ is $\Psi$ of the **2-sum** $\Gamma_1\oplus_2\Gamma_2$; disjoint union / 1-sum is $\otimes$. Per-vertex accounting (for $\Gamma$ with $o$ odd-degree vertices, when every vertex carries its own $T^{\deg}$): $d=\sum_v(2-\tfrac12\deg v)-2$, i.e. degree-2 vertices are worth $+1$, degree 3 worth $+\tfrac12$, degree 4 worth $0$, degree $\ge5$ negative. By Tutte's 2-sum decomposition every 2-connected $\Gamma$ is a tree of 2-sums of cycles, bonds and 3-connected graphs, and $d$ adds up; a 3-connected graph has $\lvert E\rvert\ge\tfrac32N$, so $d\le\tfrac N2-2$ ($K_4$: $0$; prism: $1$; cube $Q_3$: $2$; Petersen: $3$; Heawood: $5$).

So within cut states the only way to beat QPG is **non-multiplicativity of $\chi$ across 2-sums** (the rank of a 2-sum tree being much smaller than the product of the pieces' ranks), since cycles are the prime pieces with the best $d$ per qubit and their own rates are those of $\mathrm{cat}_m$. (Correction to a first draft: $\theta(6,2,2)$, SA rank 6, is *not* evidence of non-multiplicativity: $\theta(a,b,c)=\mathrm{cat}_a\otimes\mathrm{cat}_b\otimes\mathrm{cat}_c+\mathrm{cat}'_a\otimes\mathrm{cat}'_b\otimes\mathrm{cat}'_c$ and $\mathrm{cat}_2,\mathrm{cat}_2'$ are stabilizer, so $\chi\le3+3$ trivially.) Step 5 shows that in fact no code state, graphic or not, can beat the cats and $T$-powers.

### 2026-09-19, step 4: small rank forces small excess (warm-up, superseded by step 5 for $d$)

**Proposition 4.1 (Proved).** If a level-3 phase state $\omega^f$ on $\mathbb F_2^n$ has $\chi\le2$, then $\rho=\operatorname{rank}B\le2$; in particular every code state with $\chi=2$ has $d\le2$.
*Proof.* $\omega^f=c_1\phi_1+c_2\phi_2$. (A) If $\operatorname{supp}\phi_2$ is proper it lies in an affine hyperplane $H'$; on the complementary coset $\omega^f=c_1\phi_1$ is a stabilizer phase, so $B$ vanishes on the linear hyperplane ($B$ is translation invariant: $q(y+v)=q(y)+q(v)+2\beta(y,v)$), and a form vanishing on a hyperplane has rank $\le2$. (B) Both full support: divide by $\phi_1$ (Clifford), $\omega^{f'}=c_1+c_2\phi$, $\phi=i^h$, $h=\ell+2q$. The admissible values $u\in\mu_4$ with $\lvert c_1+c_2u\rvert=1$ lie on the intersection of two distinct circles, so $\phi$ takes $\le2$ values. If they differ by $\pm i$, the level set is $\{h\bmod2=\text{const}\}$, an affine hyperplane, so $f'=p+\delta[L]$ (one gadget, $\rho\le1$). If they differ by $-1$, $h\bmod2$ is constant, all $\ell$-coefficients are even and $f'=p+\delta[Q]$ with $Q$ an $\mathbb F_2$-quadratic. Level-3 forces: $\delta$ odd $\Rightarrow$ ($a_{ij}=\delta q_{ij}+$even must be even) $Q$ affine linear; $\delta\equiv2\ (4)$ $\Rightarrow$ since $[Q]\equiv\sum_{\text{mon}}\mu-2\sum_{\text{pairs}}\mu\mu'\pmod4$, the coefficient of $y_iy_jy_ky_l$ in $2[Q]$ is $-4\cdot\#\{\text{perfect matchings of }G_Q[ijkl]\}$, which must vanish mod 8; so the graph $G_Q$ has no induced $2K_2$, $P_4$, paw or $K_4$. By Olariu's theorem (paw-free $\Rightarrow$ every component triangle-free or complete multipartite), $2K_2$-freeness (one nontrivial component) and $P_4$-freeness (triangle-free connected cograph = complete bipartite), $G_Q$ is complete multipartite with $\le3$ parts plus isolated vertices; its adjacency has $\le3$ distinct rows and is alternating, so $\rho\le2$. $\delta\equiv0\ (4)$ is Clifford. $\square$

**Lemma 4.2 (peeling; Proved).** If $\omega^f=\sum_{j\le r}c_j\phi_j$ and some $\phi_j$ has proper support, then $\rho(\omega^f)\le2+\rho(\text{a phase state with an }(r-1)\text{-term decomposition})$. (Restrict to the coset of a hyperplane avoiding $\operatorname{supp}\phi_j$.) Hence the $\mathrm{cat}_6$-shaped decompositions (two full-support terms + one GHZ) have $\rho\le4$, matching $d(\mathrm{cat}_6)=4$. The all-full-support case for $r\ge3$ is not handled by this argument (restricting to $\ker L_2\cap\ker L_3$ costs 4).

### 2026-09-19, step 5: MAIN RESULT — every code state is dominated by a cat or a $T$-power

**Theorem 5.1 (Proved).** Let $C\subseteq\mathbb F_2^m$ be any linear code, $\dim C=n$, $L=C^\perp$, $k=m-n$, excess $d=2n-m=m-2k\ge1$, and $\psi_C=\sum_{x\in C}\omega^{\lvert x\rvert}\ket x$. Then
$$\chi(\psi_C)\ \ge\ \min\big(\chi(\mathrm{cat}_{d+2}),\ \chi(T^{\otimes d})\big).$$
More precisely, stabilizer operations that never increase $\chi$ turn $\psi_C$ into $\mathrm{cat}_M$ with $M\ge d+2$, or into $T^{\otimes M'}$ with $M'\ge d$.

*Proof.* Three moves, each maps a code state to a code state (up to Clifford and stabilizer tensor factors), does not increase $\chi$, and does not decrease $d$.

- (M0) *Zero column* ($e_i\in L$, i.e. $x_i\equiv0$ on $C$): $\psi_C=\psi_{C'}\otimes\ket0$, $C'$ the puncture; $m\to m-1$, $n$ fixed, $d\to d+1$.
- (M1) *Repeated column* ($e_i+e_j\in L$, $x_i=x_j$ on $C$): the pair contributes $\omega^{2x_i}=i^{x_i}$; apply $S_i^\dagger$ and $\mathrm{CNOT}_{i\to j}$, so qubit $j$ becomes $\ket0$ and qubit $i$ carries no phase. If $x_i$ is a linear function of the coordinates other than $i,j$ on $C$, CNOTs from those coordinates reset qubit $i$ to $\ket0$: $m\to m-2$, $n$ fixed, $d\to d+2$. Otherwise there are $x,x'\in C$ agreeing off $\{i,j\}$ with $x_i\ne x'_i$, so $e_i+e_j\in C$ and $C=C_1\oplus\langle e_i+e_j\rangle$ with disjoint supports, $\psi_C=\psi_{C_1}\otimes(\ket{00}+i\ket{11})$: $m\to m-2$, $n\to n-1$, $d$ fixed.
- (M2) *Valid self-gluing*: for $i\ne j$ with $e_i+e_j\notin L$ and $e_i+e_j\notin C$, contract qubits $i,j$ with $\langle00\rvert-i\langle11\rvert$. For $x_i=x_j=1$ the amplitude is $(-i)\,\omega^{2}\,\omega^{\lvert x_{\rm rest}\rvert}=\omega^{\lvert x_{\rm rest}\rvert}$, so the result is $\sum_{x\in C'}\omega^{\lvert x_{\rm rest}\rvert}\ket{x_{\rm rest}}$ with $C'=\{x\in C:x_i=x_j\}$. $\dim C'=n-1$ because $x_i+x_j\not\equiv0$ on $C$ ($e_i+e_j\notin L$); the puncture at $\{i,j\}$ is injective on $C'$ because the only nonzero candidate kernel element is $e_i+e_j\notin C$. So the result is the code state of a code of length $m-2$, dimension $n-1$: $d$ fixed, $k\to k-1$. Contraction with a stabilizer bra does not increase $\chi$.

Algorithm: apply M0/M1 while possible (then $C$ is *projective*: $L$ has no words of weight $\le2$). If $k\ge2$, a valid pair for M2 exists: otherwise $e_i+e_j\in C$ for all $i\ne j$, so $C$ contains the even-weight code and $k\le1$. Each move lowers $m$, so the process stops at a projective code with $k\le1$ and excess $d'\ge d$.
- $k=0$: the state is $T^{\otimes d'}$, so $\chi(T^{\otimes d})\le\chi(T^{\otimes d'})\le\chi(\psi_C)$ (monotone: $\langle0\rvert T\rangle=1$).
- $k=1$, $L=\langle l\rangle$, $\lvert l\rvert\ge3$, length $M=d'+2$. If $\lvert l\rvert=M$ the state is $\mathrm{cat}_M$ and $\chi(\mathrm{cat}_{d+2})\le\chi(\mathrm{cat}_M)\le\chi(\psi_C)$ (monotone: $\mathrm{cat}_{M-1}=\langle0\rvert_M\mathrm{cat}_M$). If $\lvert l\rvert<M$, take $i\in\operatorname{supp}l$, $j\notin\operatorname{supp}l$: $l\cdot(e_i+e_j)=1$, so $e_i+e_j\notin C$, and $e_i+e_j\notin L$; M2 gives $T^{\otimes(M-2)}=T^{\otimes d'}$. $\square$

**Corollary 5.2 (Proved, using the exact values $\chi(T^{\otimes5})=\chi(\mathrm{cat}_7)=6$, $\chi(\mathrm{cat}_8)=\chi(T^{\otimes6})=6$ from the brief).**
1. Every code state with $\chi\le5$ has $d\le4$ (if $d\ge5$ then $\chi\ge\min(\chi(\mathrm{cat}_7),\chi(T^{\otimes5}))=6$). So $\mathrm{cat}_6$ is optimal among all code states of rank $\le5$, and the targets "$d=5,\chi\le3$" and "$d=6,\chi\le5$" are impossible for every $k$.
2. **If a code state beats $\log_23/4$, then $\mathrm{cat}_{d+2}$ or $T^{\otimes d}$ already beats it by itself**: $\log_2\chi(\mathrm{cat}_{d+2})/d$ is exactly the QPG rate of $\mathrm{cat}_{d+2}$, and $\log_2\chi(T^{\otimes d})/d$ is a valid exponent bound. So QPG's open question (codes with $k\ge2$ beating $\mathrm{cat}_6$) is *equivalent* to the cat/T-power question; the brief's row "code state, $\dim L=k$" adds no new target beyond $\chi(\mathrm{cat}_m)$, $\chi(T^{\otimes n})$. E.g. $d=7$ needs $\chi(\mathrm{cat}_9)\le6$ or $\chi(T^{\otimes7})\le6$; $d=8$ needs $\chi(\mathrm{cat}_{10})\le8$ or $\chi(T^{\otimes8})\le8$.
3. Round 12 by hand: every $k=2$, $m=10$ code has $d=6$, hence $\chi\ge\min(\chi(\mathrm{cat}_8),\chi(T^{\otimes6}))=6$. This includes $\mathrm{cat}_6\otimes\mathrm{cat}_4$ and $\mathrm{cat}_5\otimes\mathrm{cat}_5$, which round 12 had only by SA search (explicitly: gluing one qubit of each factor gives $\mathrm{cat}_8$).
4. Since $T^{\otimes m}\ket\phi$ for any stabilizer $\phi$ is a code state (step 3.1), the same holds for "T-gates applied to any stabilizer state", i.e. for all $\mathbb Z_8$-gadget configurations of task 3.

*Sanity checks.* $\mathrm{cat}_6$: $d=4$, bound $\min(3,4)=3$, tight. $T^{\otimes n}$: $k=0$, tight. $(3,3,1)$ (round 12, $\chi=6$ by computer): $d=3$, bound $\min(\chi(\mathrm{cat}_5),\chi(T^{\otimes3}))=3$, consistent. $\theta(6,2,2)$: $d=6$, bound 6, SA value 6: tight. Projective hypothesis is necessary for M2: in $T\otimes T$ contracting the two qubits gives a scalar ($e_i+e_j\in C$), and $d$ would drop by 2 — this is why the rule excludes $e_i+e_j\in C$.

### 2026-09-19, step 6: the task-2 configurations, now settled by Theorem 5.1

All of these are code states, so Theorem 5.1 applies. Parameters $(n,m,d)$ in the gadget picture ($n$ variables, $m$ gadgets):

| configuration | what it is | $d$ | status |
|---|---|---|---|
| gadgets on the 7 Fano lines (7 variables) | $C$ = Hamming $[7,4]$ (incidence rank 4) | $1$ | $\chi\ge2$; rate $\ge1$ |
| all $(n-1)$-subset parities, no singles | $y\mapsto y+p(y)\mathbf 1$: $T^{\otimes n}$ ($n$ even) or $\mathrm{cat}_n$ ($n$ odd) | $n$ / $n-2$ | nothing new |
| singles + all $(n-1)$-subsets | | $0$ | useless |
| singles + parities of blocks $A_1..A_b$ | $\bigotimes_j\mathrm{cat}_{a_j+1}$ | $\sum(a_j-1)$ | product |
| singles + parities of $A$, $B$, $A\cup B$ | $[p_A]+[p_B]+[p_A\oplus p_B]=2(p_A+p_B-p_Ap_B)$ (spider nest $s=2$): $T^{\otimes a}\otimes T^{\otimes b}$ then $\mathrm{CS}^\dagger(p_A,p_B)$; $\chi\le2\chi(\mathrm{cat}_a)\chi(T^{\otimes b})$ | $a+b-3$ | e.g. $a=6,b=5$: $\log_236/8=0.65$ |
| $b$ blocks all with equal parity (generalised theta $=B_b\oplus_2$ cycles) | $\bigotimes\mathrm{cat}_{a_j}+\bigotimes\mathrm{cat}'_{a_j}$, $\chi\le2\prod\chi(\mathrm{cat}_{a_j})$ | $\sum a_j-2b+2$ | $a_j=6$: $(1+b\log_23)/(4b+2)>\log_23/4$ for all $b$ |
| dual code $C^\perp$ | | $-d$ | useless when $d>0$ |
| any of the above | | | $\chi\ge\min(\chi(\mathrm{cat}_{d+2}),\chi(T^{\otimes d}))$: cannot beat unless a cat or $T$-power does |

The generalised theta row is the only one within a constant of the line; beating it would need $\chi\big(\bigotimes\mathrm{cat}_6+\bigotimes\mathrm{cat}_6'\big)\le2^{0.79}\,3^b\approx1.73\cdot3^b$, i.e. sharing between the decompositions of the two terms ($\mathrm{cat}_6'=U\,\mathrm{cat}_6$, $U=\omega XS^\dagger=(X+Y)/\sqrt2$ on one qubit, a Hermitian Clifford whose $\pm1$ eigenvectors are magic, so $\tfrac12(I+U^{\otimes b})$ is not a stabilizer projector). By Theorem 5.1 even such sharing could not beat $\mathrm{cat}_{4b+4}$, whose rate is the thing to beat anyway.

## What is left open, and what small computation would settle it

- The theorem is about the QPG accounting $\log_2\chi/d$. A different extraction protocol could in principle get more than $d$ $T$'s per copy; within CNOT + diagonal Clifford + Z-postselection the ceiling is $\rho=\operatorname{rank}B$ (step 3.3), and $\rho>d$ only for non-dual-containing codes (odd cats etc.), none of which has $\log_2\chi/\rho<\log_23/4$ among known values. Outside the phase-polynomial world (Hadamard-basis postselection, catalysis) $\rho$ is not monotone — route 05.
- Uniform lifts / Pauli pairs (rounds 13–14) are not code states and are untouched by Theorem 5.1.
- A computation that would settle the only remaining code-state question: nothing new — it is exactly $\chi(\mathrm{cat}_9)\le6$? / $\chi(\mathrm{cat}_{10})\le8$? / $\chi(T^{\otimes7})\le6$? / $\chi(T^{\otimes8})\le8$?, already in the brief's table.

## Verdict

**Best outcome: Theorem 5.1 (Proved, full argument in step 5).** For every linear code, $\chi(\psi_C)\ge\min(\chi(\mathrm{cat}_{d+2}),\chi(T^{\otimes d}))$ with $d=m-2k$, via $\chi$-non-increasing stabilizer moves (zero/repeated-column removal and $\langle\mathrm{cat}_2\rvert$ self-gluing of a pair with $e_i+e_j\notin C\cup C^\perp$). Consequences: (i) QPG's code-state family (any $k$, and any "$T$-gates on a stabilizer state" / $\mathbb Z_8$-gadget configuration) can beat $\log_23/4$ only if some $\mathrm{cat}_m$ or $T^{\otimes n}$ beats it on its own — code states add no new target; (ii) every code state with $\chi\le5$ has $d\le4$, so $\mathrm{cat}_6$ is optimal among them; (iii) round 12's $k=2$, $m=10$ exclusions (including $\mathrm{cat}_6\otimes\mathrm{cat}_4$, $\mathrm{cat}_5\otimes\mathrm{cat}_5$) follow by hand. This is a "natural class cannot beat unless the core objects do" result, not a breakthrough.

Also proved: normal form $(\tau,\sigma,\kappa)$ and $d\le\operatorname{rank}B$ (cubic content is free in $d$); $\mathrm{cat}_m$ is the CS-path state on $P_{m-1}$; the $\mathbb Z_4$ splitting lemma explaining the halving; $\langle\mathrm{cat}_2\rvert$ is the unique $d$-preserving identification; $\kappa$-free code states = graph-Laplacian (cut) states with $d=2(N-1)-\lvert E\rvert$ and 2-sum = gluing; $\chi=2\Rightarrow\operatorname{rank}B\le2$.

Confidence: Theorem 5.1 correct 90% (short, each step checked by hand; the one delicate point is injectivity of the puncture in M2, handled by $e_i+e_j\notin C$). That it bounds the code-state route (in QPG's accounting): 90%. That anything here beats $0.3963$: 0%.
