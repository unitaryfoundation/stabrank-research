# Route 10: $\mathbb Z_4$ / $\mathbb Z_8$ lifts, Gray map, Gauss sums

Round 18, no computation. Report of route 10.

## Plan

1. Qudit lift: write $T^{\otimes n}$ as the binary restriction / qubit encoding of a $\mathbb Z_4$- or $\mathbb Z_8$-qudit state that is "stabilizer-like" (quadratic phase over $\mathbb Z_{2^k}$). Determine exactly which qudit stabilizer states become cheap sums of qubit stabilizer states under the binary encoding.
2. Gray map: $\mathbb Z_4$-linear codes have nonlinear binary Gray images. Compute the qubit stabilizer rank of Gray images of $\mathbb Z_4$ quadratic-phase states and see whether $T^{\otimes n}$ (or $\mathrm{cat}_n$) is such a state cheaply.
3. $\mathbb Z_8$-valued quadratic forms / Gauss-sum linearisation beyond route 16-11 step 5.
4. Rate accounting; either an identity with rate $<\log_23/4$ or a precise obstruction.

## Progress log

### 2026-09-19, step 1: the $\mathbb Z_4$ dictionary (encoded ququart stabilizer states are exactly code states)

**Encoding.** A ququart $\ket u$, $u=a+2b\in\mathbb Z_4$, is stored as two qubits $\ket a\ket b$ (natural binary). The Gray map $\phi(a+2b)=(b,a\oplus b)$ is a CNOT of this, so everything below holds verbatim in Gray coordinates.

**Encoded ququart Cliffords (Proved, by hand on all inputs).**
- $X_4:\ket u\mapsto\ket{u+1}$ is $(a,b)\mapsto(a\oplus1,b\oplus a)$, i.e. $\mathrm{CNOT}_{a\to b}$ then $X_a$. A qubit Clifford.
- $Z_4=i^{u}=i^{a}(-1)^{b}$. A qubit Clifford.
- Phase gate for $d=4$: $\omega^{u^2}$ with $u^2\equiv a+4b+4ab\pmod 8$, so $\omega^{u^2}=\omega^{a}(-1)^{b+ab}$. **A $T$ on the low bit.**
- $\mathrm{SUM}:\ket{u}\ket{v}\mapsto\ket u\ket{v+u}$ is $a'\mapsto a'\oplus a$, $b'\mapsto b'\oplus b\oplus aa'$: two CNOTs and **a Toffoli** (the carry).

So the ququart Clifford group encodes into Clifford $+\,T+$ Toffoli. In particular $T^{\otimes n}$ is the binary restriction of a ququart product stabilizer state:
$$T^{\otimes n}=\bra{0^n}_b\,\mathrm{enc}\Big(\sum_{u\in\mathbb Z_4}\omega^{u^2}\ket u\Big)^{\otimes n},$$
because on $b=0$ we have $\omega^{u^2}=\omega^{a}$. The restriction $\bra{0}_b$ is a qubit stabilizer bra, so it is free.

**Theorem 1 (Proved, given the standard normal form of qudit stabilizer states for even $d$).** Let $\Phi$ be a $\mathbb Z_4$ stabilizer state on $N$ ququarts. Then there are a qubit Clifford $U$, a stabilizer map $F$ and a nonclassical polynomial $P$ of degree $\le3$ on some $\mathbb F_2^{D}$ with
$$\mathrm{enc}(\Phi)=U\,F(\psi_P),\qquad \psi_P=\sum_ye(P(y))\ket y .$$
Conversely, every $\psi_P$ with $P$ of degree $\le3$ and values in $\frac18\mathbb Z/\mathbb Z$ is the binary restriction $\bra{0}_b\mathrm{enc}(\Phi)$ of a ququart stabilizer state. Since every such $\psi_P$ is Clifford-equivalent to a (gadget) code state (route 16-11, Lemma A and the Waring form), **encoded ququart stabilizer states and QPG code states are the same class up to stabilizer maps.**

*Proof.* Normal form (Hostens–Dehaene–De Moor, even $d$): $\Phi\propto\sum_{y\in\mathbb Z_4^k}\omega^{f(y)}\ket{t+Gy}$ with $f(y)=y^TAy+2c^Ty$, $A$ integer symmetric. Put $y=\alpha+2\beta$, $\alpha,\beta\in\{0,1\}^k$. Mod 8,
$$f(\alpha+2\beta)\equiv\alpha^TA\alpha+2c^T\alpha+4\beta^T(A\alpha+c+\mathrm{diag}A),$$
because $4\beta^TA\beta\equiv4\sum_iA_{ii}\beta_i$. So $\omega^{f}=\omega^{\ell(\alpha)}i^{q(\alpha)}(-1)^{\beta\cdot L(\alpha)}$ with $\ell$ integer-linear, $q$ quadratic, $L$ affine. The ket: low bits $a=t_0\oplus\bar G\alpha$ (affine), high bits $b=N(\alpha)\oplus\bar G\beta$, where $N$ is quadratic in $\alpha$ (the carries: the high bit of a sum of bits $s_1,\dots,s_r$ picks up $e_2(s)\bmod2$). Apply $H$ to every high-bit qubit and sum over $\beta$:
$$\sum_\beta(-1)^{\beta\cdot L(\alpha)}H^{\otimes N}\ket{N(\alpha)\oplus\bar G\beta}\ \propto\ \sum_{z:\ \bar G^Tz=L(\alpha)}(-1)^{z\cdot N(\alpha)}\ket z .$$
Hence $(I\otimes H^{\otimes N})\,\mathrm{enc}(\Phi)\propto\sum_{(\alpha,z)\in A}\omega^{\ell(\alpha)}i^{q(\alpha)}(-1)^{z\cdot N(\alpha)}\ket{t_0\oplus\bar G\alpha}\ket z$ with $A$ affine. The phase is a nonclassical cubic ($z\cdot N(\alpha)$ is a classical cubic, $i^{q}$ is CS-type, $\omega^{\ell}$ is a $T$-layer). The map $(\alpha,z)\mapsto(t_0\oplus\bar G\alpha,z)$ is affine, so it is a stabilizer map $F$. Converse: $\psi_P$ with $P=\sum_jc_jx_j/8+\sum_{j<k}d_{jk}x_jx_k/4+(\text{classical cubic})/2+\dots$; the $T$ and CS parts are the binary restriction of $\omega^{x^TAx}$ with $A_{jj}=c_j$, $A_{jk}=d_{jk}$, and each classical cubic $x_1x_2x_3/2$ is, up to degree $\le2$, $\frac18\sum_{\emptyset\ne S\subseteq\{1,2,3\}}(\oplus_Sx)$ (from $4xyz=\sum_S(-1)^{\lvert S\rvert+1}(\oplus_Sx)$ and $-p/8=p/8-p/4$), again a sum of $T$-gadgets on parities, which is the binary restriction of a ququart phase after a CNOT circuit. $\square$

**Example (carries = CCZ).** $C=\langle(1,1,0),(0,1,1)\rangle\subseteq\mathbb Z_4^3$, uniform superposition. Encoded it is $\sum_{\alpha,\beta}\ket{\alpha_1\beta_1}\ket{\alpha_1\oplus\alpha_2,\ \beta_1\oplus\beta_2\oplus\alpha_1\alpha_2}\ket{\alpha_2\beta_2}$. After CNOTs this is $\mathrm{Toffoli}\ket{++++0}$, and a Hadamard on the target gives $\mathrm{CCZ}\ket{+++}\cong\mathrm{cat}_4$ (route 16-05). So the "nonlinearity" of $\mathbb Z_4$-linear codes is Toffoli magic, which is code-state magic.

**Corollary 1 (Proved).** Every bound obtained by lifting to ququarts, i.e. $T^{\otimes n}=F(\mathrm{enc}\,\Phi)$ with $\Phi$ a $\mathbb Z_4$ stabilizer state, followed by a qubit decomposition of $\mathrm{enc}\,\Phi$, is a code-state bound. By route 16-03 Thm 5.1, a code state of excess $d$ has $\chi\ge\min(\chi(\mathrm{cat}_{d+2}),\chi(T^{\otimes d}))$. So the $\mathbb Z_4$ lift cannot beat QPG unless cats or $T$-powers already do. **The $\mathbb Z_4$ lift is a relabelling of QPG's code-state class, not an extension.**

### 2026-09-19, step 2: $\mathbb Z_8$ / $\mathbb Z_{2^k}$ lifts and Gauss-sum linearisations

**$\mathbb Z_{2^k}$ binary restrictions (Proved).** For $d=2^k$ the qudit stabilizer phases are $\zeta^{f}$ with $\zeta=e(1/2^{k+1})$ and $f(u)=u^TAu+2c^Tu$. On binary $u=x$ this is
$$e\Big(\frac{\sum_j(A_{jj}+2c_j)x_j}{2^{k+1}}+\frac{\sum_{j<l}A_{jl}x_jx_l}{2^{k}}\Big).$$
For $k=3$ ($\mathbb Z_8$): $e(x_j/16)$ is $\sqrt T$ and $e(x_jx_l/8)$ is controlled-$T$. Both are level 4. The binary restrictions that stay at level 3 are exactly those with $A_{jj}+2c_j$ even and $A_{jl}$ even, and after dividing by 2 they are the $\mathbb Z_4$ restrictions of step 1. Carries into bit 2 of a $\mathbb Z_8$ sum are quartic in the low bits ($e_4$), which is level 4 again. So **a $\mathbb Z_8$ lift either stays inside the code-state class or passes through strictly more magic objects** ($\sqrt T$, controlled-$T$, degree-4 carries). Every such object contains $T^{\otimes n}$ as a stabilizer projection, so its rank is at least $\chi(T^{\otimes n})$ and it can only help through a gluing yield larger than its $T$-content. I found no mechanism for that (Heuristic).

**Gauss-sum identity (Proved, checked on $w=0,1,2,3$).** Over $\mathbb Z_8$, $\sum_{s\in\mathbb Z_8}e(s^2/8)=2+4\omega-2=4\omega$, and completing the square gives
$$\omega^{-w^2}=\frac1{2\omega}\sum_{t\in\mathbb Z_4}\omega^{t^2}\,i^{tw}\qquad(w\in\mathbb Z).$$
Check: $w=0$ gives $\frac{1+\omega-1+\omega}{2\omega}=1$; $w=1$ gives $\frac{1+i\omega+1-i\omega}{2\omega}=\bar\omega$. With $w=\lvert x\rvert$ the kernel $i^{t\lvert x\rvert}=(S^t)^{\otimes n}$ applied to $\ket{+}^{\otimes n}$ is a stabilizer product state. So one auxiliary ququart with the Gauss weight $\omega^{t^2}$ (one $T$) produces $\omega^{-\lvert x\rvert^2}$ on any number of qubits. But $\omega^{-w^2}$ depends only on $w\bmod4$, and it equals $[w\ \mathrm{even}](-1)^{w/2}+\bar\omega[w\ \mathrm{odd}]$, which has rank 2. That is the mod-4 wall again.

**Proposition 2 (Gauss/HS linearisation of the weight is blind mod 4, Proved).** Suppose $\omega^{\lvert x\rvert}=\sum_sg(s)K_s(x)$ on $\mathbb F_2^n$, where every kernel $K_s$ is a full-support qubit stabilizer amplitude that depends on $x$ only through $w=\lvert x\rvert$ (for example $e(Q(s,w)/8)$ with $Q$ a $\mathbb Z_8$-quadratic in $(s,w)$). Then $n\le3$.
*Proof.* A full-support symmetric stabilizer amplitude is $i^{cw}(-1)^{d\binom w2}$ (round 15). It is periodic in $w$ with period 4. So the right-hand side has period 4 in $w$, while $\omega^{w+4}=-\omega^{w}$. The points $w=0$ and $w=4$ both occur once $n\ge4$. $\square$
In the $\mathbb Z_8$ language, $e(Q(s,w)/8)$ with $Q=\gamma w^2+\beta(s)w+\dots$ has period 4 in $w$ iff $\beta(s)$ is even. An odd $\beta(s)$ makes the kernel a $T$-power, i.e. not free. The kernels that are not symmetric are qubit stabilizer states in $(x,s)$, and that is QPG gluing (route 16-11, step 5). **Gauss sums over any $\mathbb Z_{2^k}$ add nothing: the only freedom is the auxiliary weight $g$, whose rank is the whole cost.**

### 2026-09-19, step 3: Gray images, the "Lee support states", and why nonlinearity only buys sharing

**Set-up.** In Gray coordinates $T^{\otimes2N}=\sum_{u\in\mathbb Z_4^N}\omega^{\mathrm{Lee}(u)}\ket{\phi(u)}$, because $\lvert\phi(u)\rvert=\mathrm{Lee}(u)$. Per ququart this is $\tau=(1,\omega,i,\omega)$. **$\tau$ is not a $\mathbb Z_4$ stabilizer state (Proved):** $(0,1,2,1)\equiv Au^2+2cu\pmod8$ would need $4A+4c\equiv2$ at $u=2$. Also $\omega^{\mathrm{Lee}(u)}=\omega^{u^2}(-i)^{[u=2]}$ and $\omega^{\mathrm{Lee}(u)}=\omega^{a}i^{(1-a)b}$ for $u=a+2b$. For a $\mathbb Z_4$-linear code $C$ define the **Lee support state**
$$\psi^{G}_C=\sum_{u\in C}\omega^{\mathrm{Lee}(u)}\ket{\phi(u)}=T^{\otimes2N}\ \text{restricted to the nonlinear binary code}\ \phi(C).$$
Type: $\lvert C\rvert=4^{\delta}2^{\gamma}$, $C_1=C\bmod2$ of dimension $\delta$, torsion $B=\{b:2b\in C\}$ of dimension $\delta+\gamma$, and $r=N-\delta-\gamma=\operatorname{codim}B$. In natural coordinates $\phi(C)\cong\{(a,b):a\in C_1,\ b\in N'(a)+B\}$ with $N'$ quadratic (carries). So $\phi(C)$ is the common fibre of $r$ quadrics inside the linear space $W'=C_1\times\mathbb F_2^N$.

**Lemma 3.1 ($\mathbb Z_4$ translations are qubit Cliffords on Lee phases, Proved on all 4 residues).**
$$\omega^{\mathrm{Lee}(u+1)}=\omega\,i^{-b}\,\omega^{\mathrm{Lee}(u)},\qquad\omega^{\mathrm{Lee}(u+2)}=i^{1-a}(-1)^{b(1-a)}\,\omega^{\mathrm{Lee}(u)} .$$
(The differences are $1,1,-1,-1$ and $2,0,-2,0$ for $u=0,1,2,3$.) Hence all $\mathbb Z_4$-cosets $\psi^G_{v+C}$ are Clifford-equivalent to $\psi^G_C$, and so are the $2^r$ quadric fibres of $W'$.

**Proposition 3.2 (nonlinear coset splitting is dominated, Proved).** Splitting $T^{\otimes2N}$ over the $\mathbb Z_4$-cosets of $C$ gives $\chi(T^{\otimes2N})\le[\mathbb Z_4^N:C]\,\chi(\psi^G_C)=2^{r}[\,\mathbb F_2^{2N}:W']\,\chi(\psi^G_C)$. Splitting over the linear hull $W'$ instead gives $[\mathbb F_2^{2N}:W']\,\chi(\psi_{W'})$, and $\chi(\psi_{W'})\le2^r\chi(\psi^G_C)$ because $\psi_{W'}$ is the sum of its $2^r$ Clifford-equivalent quadric fibres. So linear splitting is always at least as good, and linear splitting is itself capped (route 16-11, Props C and D). *Refining a partition never helps when the bound is (number of pieces) $\times$ (piece rank).*

**Proposition 3.3 (fibre bound, Proved).** $\chi(\psi^G_C)\le2^{\delta}$. For fixed low bits $a$ the fibre is $\{a\}\times(b_0+B)$ (affine), with phase $\omega^{\lvert a\rvert}i^{\sum_k(1-a_k)b_k}$, i.e. an $S$-layer on an affine set, so a stabilizer state. The "excess" is $e:=2\log_2\lvert C\rvert-2N=2\delta-2r\le2\delta$. So the trivial rate is $\delta/e\ge\frac12$, with equality only when $r=0$, i.e. when $C\supseteq2\mathbb Z_4^N$ and $\phi(C)$ is linear. This is the exact analogue of Prop C: **a Lee support state goes below rate $\frac12$ only by sharing among its $2^{\delta}$ fibre stabilizer states**, exactly the $\mathrm{cat}_6$-type phenomenon, now across carry fibres.

**Gluing (Sketch).** The family $\psi_S=\sum_{v\in S}\omega^{\lvert v\rvert}\ket v$ (arbitrary support $S$) is closed under $\otimes$ and $\langle\mathrm{cat}_2\rvert$ contraction. On $v_i=v_j$ the phase $\omega^{2v_i}(-i)^{v_i}=1$ cancels, so the contraction gives $\psi_{S_{ij}}$ with $S_{ij}=\{v\in S:v_i=v_j\}$ minus the two coordinates. For $\mathbb Z_4$-linear $S$ every coordinate projection is equidistributed (it is a group image), so $2\log_2\lvert S\rvert-m$ is additive under balanced contractions, as for codes. So Lee support states are a legitimate generalisation of QPG code states, with **rate formula $\log_2\chi(\psi^G_C)/e$**, $e=2\delta-2r$ (Heuristic: I have not written out the final completion step from a glued nonlinear support to the full cube, which for codes is QPG's Thm 4).

**Lower bound through linear subcodes (Proved).** For any linear $W\subseteq\phi(C)$ the projector onto $\mathrm{span}\{\ket v:v\in W\}$ is a stabilizer projector, so $\chi(\psi^G_C)\ge\chi(\psi_W)\ge\min(\chi(\mathrm{cat}_{e_W+2}),\chi(T^{\otimes e_W}))$ with $e_W=2\dim W-2N$ (route 16-03 Thm 5.1). If $\phi(C)$ is a union of $2^{s}$ cosets of its kernel $W$, then $e_W=e-2s$. So a Lee support state beats the code-state exponent $\alpha_*$ by at most the factor $(e-2s)/e$. **The possible gain is controlled by the nonlinearity $s$ relative to the excess $e$.**

**Worked example: Nordstrom–Robinson (Proved).** The octacode $O$ (type $4^4$, $N=8$, Type II, so $\sum u_k^2\equiv0\pmod8$ on $O$) has Gray image $\mathrm{NR}$, of length 16 with 256 words and weights $0,6,8,10,16$. Here $\delta=4$, $r=4$, $e=0$. On $\mathrm{NR}$, $\omega^{\lvert v\rvert}=i^{\lvert v\rvert/2}$ takes the values $1,-i,1,i,1$. $\mathrm{NR}$ is the union of $\mathrm{RM}(1,4)$ and 7 bent cosets $f+\mathrm{RM}(1,4)$ (a Kerdock set).
- On $\mathrm{RM}(1,4)$ every weight is $0$, $8$ or $16$, so the amplitude is constantly 1, a stabilizer state.
- On a bent coset, $\lvert f+\ell_u+\varepsilon\rvert=8-2(-1)^{\varepsilon+\tilde f(u)}$ with $\tilde f$ the (quadratic) dual bent function. So the amplitude is $-i(-1)^{\varepsilon+\tilde f(u)}$, which is quadratic in the affine coordinates $(u,\varepsilon)$: a stabilizer state.

Hence $\chi(\psi_{\mathrm{NR}})\le8<2^{\delta}=16$. So a different affine cover beats the fibre cover: 8 stabilizer pieces instead of 16. But $e=0$, so this yields no $T$. For Kerdock codes of length $2^{m+1}$, $e=4m+4-2^{m+1}\le0$ for $m\ge3$. For Preparata-type $\mathbb Z_4$ codes $e$ is large. Their Gray images have kernel codimension $s=O(m)$ (recalled from the literature on kernels of $\mathbb Z_4$-linear codes, not rechecked; Heuristic). If so, $(e-2s)/e\to1$, and there is no asymptotic gain over the linear kernel code.

### 2026-09-19, step 4: what a winning Lee support state would need

Rate target $\log_2\chi/e<\log_23/4$. The first thresholds are $e=6$ with $\chi\le5$, $e=8$ with $\chi\le8$, and $e=10$ with $\chi\le11$.
- By the linear-subcode bound, we need $\min(\chi(\mathrm{cat}_{e-2s+2}),\chi(T^{\otimes(e-2s)}))\le\chi$. For example, at $e=8$ and $\chi\le8$ this needs $s\ge0$ only when $\chi(\mathrm{cat}_{10})\le8$, which is itself a known open target. With $s\ge1$ it needs $e_W\le6$, which is allowed ($\chi(\mathrm{cat}_8)=6$).
- By the fibre structure, we need a cover of $\phi(C)$ by $\chi$ affine pieces that carry quadratic phases, with $\chi<2^{\delta}$ and $\delta=r+e/2$. The NR example shows such covers exist (Kerdock sets), but in NR they come with $e=0$.
- Structural tension (Heuristic): large sharing seems to need Kerdock-type configurations (sets of alternating forms with bent differences). These have $\lvert C\rvert\approx(\text{length})^2$, i.e. very negative $e$. Large $e$ forces $C$ close to $C_1\times2\mathbb Z_4^N$ (small $r$), where $\phi(C)$ is nearly linear and Prop 3.2/3.3 reduce to the linear case.

## Verdict

**No identity with rate below $\log_23/4$.** The precise obstructions, by sub-route:

| lift / mechanism | outcome | status |
|---|---|---|
| $\mathbb Z_4$ qudit lift (phase gate $\omega^{u^2}$ = $T$ on the low bit, SUM = CNOTs + Toffoli carry) | encoded ququart stabilizer states = code states up to stabilizer maps (Thm 1); hence capped by route 16-03 Thm 5.1, a relabelling of QPG's class | **Proved** (modulo the standard even-$d$ normal form) |
| $\mathbb Z_8$ / $\mathbb Z_{2^k}$ lifts | the level-3 part is again code states; the rest passes through $\sqrt T$, controlled-$T$, quartic carries, which are strictly more magic | **Proved** (class statement); no-gain is **Heuristic** |
| Gauss sums / HS over $\mathbb Z_{2^k}$ with weight-symmetric stabilizer kernels | kernels are period 4 in $w$, and $\omega^{w+4}=-\omega^w$; impossible for $n\ge4$ (Prop 2). Nonsymmetric kernels = gluing | **Proved** |
| Gray map: splitting over $\mathbb Z_4$-cosets | dominated by linear splitting over the hull (Prop 3.2) | **Proved** |
| Gray map: Lee support states $\psi^G_C$ as glued nodes | new node class with rate $\log_2\chi/e$, $e=2\delta-2r$; fibre bound gives exactly $\frac12$; any gain = sharing among $2^\delta$ carry-fibre stabilizer states; gain factor $\le$ nonlinearity $2s/e$; NR has $\chi\le8<16$ (sharing exists) but $e=0$ | fibre bound, subcode bound, NR: **Proved**; gluing rate formula: **Sketch** |

**New items.**
1. The dictionary "$\mathbb Z_4$ stabilizer = QPG code state", with Toffoli = carry. This explains why every $\mathbb Z_4$ idea collapses to code states.
2. The mod-4 blindness of Gauss-sum linearisations (Prop 2).
3. Lee support states: a genuine non-code generalisation (degree-4 phases after carry removal), closed under gluing. There is one explicit sharing instance ($\chi(\psi_{\mathrm{NR}})\le8$ on 16 qubits via the Kerdock set), but with zero excess.

**Confidence.**
- Thm 1 and Prop 2: 90%.
- Props 3.2 and 3.3 and the NR computation: 90%.
- That no $\mathbb Z_4$/$\mathbb Z_8$ lift beats QPG: 85%.
- That Lee support states beat QPG: under 5%.

**Small computation that would settle the Gray route (not run):** enumerate $\mathbb Z_4$-linear codes with $N\le6$ and $e=2\delta-2r\in\{6,8\}$, $r\ge1$, and compute $\chi(\psi^G_C)$. Winning needs $\chi\le5$ at $e=6$ or $\chi\le8$ at $e=8$.
