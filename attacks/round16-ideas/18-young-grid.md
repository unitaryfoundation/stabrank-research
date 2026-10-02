# Route 18: the Young grid model $H=S_a^t$, $a=3,4$ (2026-09-19)

Rules: `00-brief.md` (no computation, hand work only).

## Plan

1. Classify $H$-invariant stabilizer states for $t=2$ as grid functions on $\{0..a\}^2$ (structure of the 540 rays).
2. Bulk + boundary interpolation as a recursion in $t$; ranks of $T^{\otimes8}$ in $S_4^2$, $T^{\otimes9}$ in $S_3^3$, $T^{\otimes12}$ in $S_4^3$; asymptotic rate.
3. If the model cannot beat $0.3963$: prove a cap (apolarity / Vandermonde on the grid).

## Progress log

### 2026-09-19, step 1: classification of $H$-invariant stabilizer states (Proved)

Notation. Block size $a\ge3$, $V_a=\mathrm{Sym}^a(\mathbb C^2)$ = functions of the block weight $w\in\{0..a\}$. For $p\in\{Z,X,Y\}$ let $\mathrm{Rep}_p=\mathrm{span}(u_{p+}^{\otimes a},u_{p-}^{\otimes a})\subseteq V_a$ with $u_{Z+}=\ket0$, $u_{Z-}=\ket1$, $u_{X\pm}=\ket0\pm\ket1$, $u_{Y\pm}=\ket0\pm i\ket1$, and $\mathrm{Enc}_p:\mathbb C^2\to V_a$, $\ket0\mapsto u_{p+}^{\otimes a}$, $\ket1\mapsto u_{p-}^{\otimes a}$ (a Clifford encoder up to the scalar $2^{a/2}$ for $X,Y$). As grid functions: $\mathrm{Enc}_Z(z)=z_0\delta_0+z_1\delta_a$, $\mathrm{Enc}_X(x)=x_0+x_1(-1)^w$, $\mathrm{Enc}_Y(y)=y_0i^w+y_1(-i)^w$.

**Lemma 1.1.** For $a\ge3$ each of the 18 symmetric stabilizer rays is a product $u^{\otimes a}$ or a GHZ state $u_{p+}^{\otimes a}+\lambda u_{p-}^{\otimes a}$ ($\lambda\in\mu_4$) of one axis $p$, hence lies in exactly one $\mathrm{Rep}_p$ (six in each); the only 2-dimensional stabilizer codes inside $V_a$ are $\mathrm{Rep}_Z,\mathrm{Rep}_X,\mathrm{Rep}_Y$; there is no 4-dimensional stabilizer code inside $V_a$ for $a=3,4$.

*Proof.* The list: $\delta_0,\delta_a$ and $Z$-GHZ; $E,O$ (even/odd weight) are $\tfrac12(u_{X+}^{\otimes a}\pm u_{X-}^{\otimes a})$; $K^e,K^o$ are the $Y$-analogues; $i^{cw}$ are the four $X/Y$ products; $i^{cw}(-1)^{\binom w2}$ are $X$- or $Y$-GHZ (route 14, step 1). Uniqueness of the code: $\le4$ distinct points $u^{\otimes a}$ are independent for $a\ge3$ (Vandermonde). A Pauli $P=\otimes P_i$ maps $u_{p\pm}^{\otimes a}$ to $\otimes_i(P_iu_{p\pm})$, each factor $\propto u_{p+}$ or $u_{p-}$; the image is $S_a$-invariant only if all factors agree, so symmetric Pauli images of a ray in $\mathrm{Rep}_p$ stay in $\mathrm{Rep}_p$. A 2-dim code spanned by a symmetric stabilizer ray $s$ and a Pauli image $Ps\perp s$ is therefore $\mathrm{Rep}_p$. A 4-dim code would contain four pairwise orthogonal, pairwise Pauli-related symmetric rays (logical $\ket{00},\dots,\ket{11}$), all in one 2-dim $\mathrm{Rep}_p$: impossible. $\square$

**Theorem 1.2 (classification).** For $H=S_{a_1}\times\cdots\times S_{a_t}$ with all $a_j\in\{3,4\}$ (also $5$), the $H$-invariant stabilizer states are exactly
$$(\mathrm{Enc}_{P_1}\otimes\cdots\otimes\mathrm{Enc}_{P_t})\,\varphi,\qquad P\in\{Z,X,Y\}^t,\ \varphi\text{ a stabilizer state on }t\text{ logical qubits}.$$
*Proof.* For a stabilizer state $\sigma$ and a block $j$, the range of the reduced state on block $j$ is a stabilizer code (Schmidt form of stabilizer states), of dimension $2^r$; it lies in $V_{a_j}$ since $\sigma$ is $S_{a_j}$-invariant. By Lemma 1.1 it is a symmetric ray $s$ (then $\sigma=s\otimes\sigma'$, and $s=\mathrm{Enc}_p(\text{stab})$) or some $\mathrm{Rep}_p$ (then $\sigma=(\mathrm{Enc}_p\otimes I)\sigma''$ with $\sigma''=(\mathrm{Enc}_p^{+}\otimes I)\sigma$ stabilizer, $\mathrm{Enc}_p^+$ = Clifford decoder followed by $\bra{0^{a-1}}$). Induct over blocks. $\square$

**Count check (by hand) against round 15's computer dictionaries.** $t=2$: products $18^2=324$; Schmidt rank 2: $3\cdot3\cdot24=216$ (24 entangled 2-qubit stabilizer rays); total **540** = round 15's count for every two-block type with $a,b\ge3$. $t=3$: $18^3+3\cdot18\cdot(9\cdot24)+27\cdot432=5832+11664+11664=$ **29160** (432 = 3-qubit stabilizer rays with no product cut: $1080-216-432$) = round 15's upper count for three-block types. So the "540 grid functions" are: 324 products of the 18 rays, plus $\mathrm{Enc}_p\otimes\mathrm{Enc}_q$ of the 24 Bell-type states (e.g. term 1 of the $T^{\otimes7}$ decomposition: $\ket+^A\ket{+i}^B+i\ket-^A\ket{-i}^B$ is $\mathrm{Enc}_X\otimes\mathrm{Enc}_Y$ of a Bell state; term 8 is $\mathrm{Enc}_Z\otimes\mathrm{Enc}_Y$ of an entangled state since $\beta_e,\beta_o\in\mathrm{Rep}_Y$).

**Reformulation.** Let $\Phi:\mathbb C^6=\mathbb C^2_Z\oplus\mathbb C^2_X\oplus\mathbb C^2_Y\to V_a$, $\Phi=\mathrm{Enc}_Z+\mathrm{Enc}_X+\mathrm{Enc}_Y$. For $F\in V_a^{\otimes t}$, grouping terms by pattern,
$$\rho_H(F)=\min\Big\{\sum_{P\in\{Z,X,Y\}^t}\chi(\Psi_P)\ :\ \Psi=\oplus_P\Psi_P\in(\mathbb C^6)^{\otimes t},\ \Phi^{\otimes t}\Psi=F\Big\},$$
$\Psi_P\in(\mathbb C^2)^{\otimes t}$ (a $t$-qubit vector, $\chi$ = its ordinary stabilizer rank). $\ker\Phi$ has dimension $6-(a+1)=5-a$: one kernel vector for $a=4$, two for $a=3$, none for $a=5$ (Theorem Y's direct sum).

### 2026-09-19, step 2: the $S_4$ block lemma: every 4-block costs a factor 3 (Proved)

**Kernel for $a=4$.** Divided differences at the finite points $0,\pm1,\pm i$ ($F(z)=z^5-z$, $F'(0)=-1$, $F'(\mu_4)=4$) give the unique relation $\sum_{c\in\mathbb Z_4}u_{i^c}^{\otimes4}=4(\ket{0^4}+\ket{1^4})$; as grid functions $E_4+K_4=2(\delta_0+\delta_4)$, checked at $w=0..4$: $2,0,0,0,2$. So $\ker\Phi=\mathbb C\kappa$, $\kappa=(-4\,e,\ e,\ e)$ with $e=\ket0+\ket1$ (logical $\ket+$) in each of the three codes.

**Three grid functionals.** On $V_4$ (functions $g$ on $w=0..4$) put
$$\lambda_Z(g)=g(0)-g(4),\qquad\lambda_X(g)=g(1)+g(3),\qquad\lambda_Y(g)=g(1)-g(3).$$
Hand check: $\lambda_Z$ kills $\mathrm{Rep}_X+\mathrm{Rep}_Y=\{g(4)=g(0)\}$ ($1^w,(-1)^w,i^w,(-i)^w$ all equal at $0$ and $4$) and gives $(1,-1)$ on $(\delta_0,\delta_4)$; $\lambda_X$ kills $\delta_0,\delta_4$, $i^w$ ($i-i=0$), $(-i)^w$, and gives $(2,-2)$ on $(1^w,(-1)^w)$; $\lambda_Y$ kills $\delta_0,\delta_4,1^w,(-1)^w$ and gives $(2i,-2i)$ on $(i^w,(-i)^w)$. So $\lambda_p\circ\mathrm{Enc}_q=0$ for $q\ne p$ and $\lambda_p\circ\mathrm{Enc}_p\propto\bra0-\bra1\propto\bra-$, a **stabilizer bra** on the logical qubit.

**Lemma 2.1 (block lemma).** Let $\sigma$ be a stabilizer state on (4-block)$\otimes$(rest), $S_4$-invariant on the block. Then at most one of $\lambda_Z\sigma,\lambda_X\sigma,\lambda_Y\sigma$ (functional applied to the block) is nonzero, and it is a stabilizer state of the rest, invariant under whatever symmetry $\sigma$ has on the rest. *Proof.* Theorem 1.2 applied to the single block (the rest treated as $S_1$'s, or directly by the Schmidt argument): $\sigma=(\mathrm{Enc}_q\otimes I)\sigma''$ or $s\otimes\sigma'$ with $s\in\mathrm{Rep}_q$; apply the table above. $\square$

**Theorem 2.2.** For every state $G$ on the rest and every model $H'$ on the rest,
$$\rho_{S_4\times H'}(\psi)\ \ge\ \sum_{p\in\{Z,X,Y\}}\rho_{H'}(\lambda_p\psi);\qquad\text{in particular}\quad\rho_{S_4\times H'}(T^{\otimes4}\otimes G)\ge3\,\rho_{H'}(G),$$
since $\lambda_Z(\omega^w)=1-\omega^4=2$, $\lambda_X(\omega^w)=\omega+\omega^3=i\sqrt2$, $\lambda_Y(\omega^w)=\omega-\omega^3=\sqrt2$ are all nonzero. *Proof.* Split the terms of a decomposition by which $\lambda_p$ does not kill them (Lemma 2.1); the $p$-class, hit by $\lambda_p$, is an $H'$-decomposition of $\lambda_p\psi$. $\square$

This is the $S_4$ analogue of route 10's Theorem Y ($S_5$), but it needs no direct sum: three evaluation functionals on the grid suffice. It is the "apolarity on the grid" asked for in item (3).

**Single block, exactly.** $\rho_{S_4}(T^{\otimes4})=4$ (round 15, also by hand here). Preimages of $f=\omega^w$: $v(\tau)=v_0+\tau\kappa$ with
$$v_0:\ Z=(1,-1),\quad X=\tfrac i4(1+\sqrt2,\,1-\sqrt2),\quad Y=\tfrac i4(-1-\sqrt2,\,\sqrt2-1)$$
(checked at $w=0..4$: $1,\omega,i,\omega^3,-1$). A logical component has cost 1 iff it is $\propto$ a one-qubit stabilizer state. By hand: $Z$ cheap iff $\tau\in\{0,\pm\tfrac14,\pm\tfrac i4\}$; $X$ cheap iff $\tau\in\{-\tfrac{i}4(1\pm\sqrt2),-\tfrac i4,\pm\tfrac{\sqrt2}4-\tfrac i4\}$; $Y$ cheap iff $\tau\in\{\tfrac i4(1\pm\sqrt2),\tfrac i4,\pm\tfrac{\sqrt2}4+\tfrac i4\}$ (equal-modulus condition forces $\mathrm{Im}\,\tau=\mp\tfrac14$). $X$ and $Y$ are never cheap together; $Z\&X$ only at $\tau=-\tfrac i4$, $Z\&Y$ only at $\tau=\tfrac i4$. So cost $3$ is impossible and cost $4$ is attained exactly at $\tau=\pm\tfrac i4$, with the expensive code being $Y$ resp. $X$ (never $Z$).

### 2026-09-19, step 3: consequences for $S_4$ blocks: $T^{\otimes8}$ in $S_4\times S_4$ needs $\ge13$ (Proved)

(i) **Cap.** Iterating Theorem 2.2: $\rho_{S_4^t\times H'}(T^{\otimes4t}\otimes G)\ge3^t\rho_{H'}(G)$. So every Young model all of whose blocks have size $4$ has rate $\ge\log_23/4$, and each $S_4$ block in any Young model costs a factor $\ge3$ for its 4 qubits. The rank-9 decomposition of $T^{\otimes7}$ (route 12) is **exactly optimal** in $S_4\times S_3$: $\rho\ge3\rho_{S_3}(T^{\otimes3})=3\cdot3$ (and $\rho_{S_3}(T^{\otimes3})\ge\chi(T^{\otimes3})=3$). Likewise $\rho_{S_4\times S_4\times S_1}(T^{\otimes9})\ge3\cdot3\cdot\chi(\ket T)=18$ (= the known upper bound, no gain possible there).

(ii) **$T^{\otimes8}$ in $S_4\times S_4$: $\rho\ge13$.** Write the decomposition in pattern form, $\Psi_{pq}$ ($p,q\in\{Z,X,Y\}$) two-qubit logical vectors, cost $\sum_{p,q}\chi(\Psi_{pq})$. (Caution: a generic two-qubit vector has $\chi=4$, not $2$; only the lower bounds below are used.)
- Every $\Psi_{pq}\ne0$: $\lambda_p\otimes\lambda_q$ kills all other patterns and gives $\lambda_p(f)\lambda_q(f)\ne0$.
- Row $p$: applying $\lambda_p$ to block $A$ turns row $p$ into a single-block decomposition of $\lambda_p(f)\,f$, i.e. a preimage $v(\tau_p)$ (step 2), with $\chi(\bra-_A\Psi_{pq})\le\chi(\Psi_{pq})$. So each row sum is $\ge4$, each column sum is $\ge4$ (same with block $B$), and a row with sum exactly $4$ has entries a permutation of $(1,1,2)$ equal entrywise to the contracted costs, so by step 2 its entry $2$ sits in column $Y$ ($\tau_p=-\tfrac i4$) or $X$ ($\tau_p=\tfrac i4$), **never in column $Z$**.
- If the total were $12$: all row and column sums are $4$, the $2$'s form a permutation matrix, so column $Z$ contains a $2$, which lies in some row with sum $4$: contradiction.

Hence $\rho_{S_4\times S_4}(T^{\otimes8})\ge13>12\ge\chi(T^{\otimes8})$: the $S_4\times S_4$ model is strictly worse than the known bound, far from the target $8$. With (i): $\rho_{S_4^3}(T^{\otimes12})\ge3\cdot13=39>36$, and in general $\rho_{S_4^t}(T^{\otimes4t})\ge13\cdot3^{t-2}$.

(iii) **Line structure (for later).** For $t$ blocks the same contraction along any axis-parallel line of the pattern cube $\{Z,X,Y\}^t$ (apply $\lambda_{P_i}$ on all blocks $i\ne j$) shows: every entry is $\ge1$, every line sum is $\ge4$, and a line with sum $4$ has its excess on an $X$ or $Y$ cell. This forbids a "perfect" (one excess per line) configuration, but any such local count stays $\Theta(3^t)$; so the lower bound for the $S_4^t$ model is exactly the QPG rate, and I have no upper bound below $4^t$ (products) except in small cases.

### 2026-09-19, step 4: the $S_3$ block is "one magic qubit + one code qubit restricted to $\{\ket0,\ket1,\ket+\}$" (Proved)

**Kernel for $a=3$.** With $H'=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $S'=\begin{pmatrix}1&i\\1&-i\end{pmatrix}$: $\mathrm{Enc}_X(H'u)+\mathrm{Enc}_Y(S'u)=4\,\mathrm{Enc}_Z(u)$ for all $u\in\mathbb C^2$. Check on $w=0..3$: the $u_0$-coefficient is $1+(-1)^w+i^w+(-i)^w=(4,0,0,0)$, the $u_1$-coefficient is $1-(-1)^w+i^{w+1}+(-i)^{w+1}=(0,0,0,4)$. So $V_3=\mathrm{Rep}_X\oplus\mathrm{Rep}_Y$ (any two codes are complementary) and, in $(X\text{-part},Y\text{-part})$ coordinates, $\mathrm{Rep}_Z=\{(a,Ma)\}$ with
$$M=\tfrac14S'H'=\tfrac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}=\tfrac{1+i}2(I-iX),$$
a Clifford unitary.

**Coordinates $J$.** Define $J:V_3\to\mathbb C^2_{\rm code}\otimes\mathbb C^2_{\rm log}$, $J(\mathrm{Enc}_X a+\mathrm{Enc}_Y b)=\ket0\otimes a+\ket1\otimes M^{-1}b$. Then
$$J\,\mathrm{Enc}_X\varphi=\ket0\otimes\varphi,\qquad J\,\mathrm{Enc}_Y\varphi=\ket1\otimes M^{-1}\varphi,\qquad J\,\mathrm{Enc}_Z\varphi=\ket+\otimes\tfrac{\sqrt2}4H'\varphi ,$$
and $M^{-1}$, $H'/\sqrt2$ are Cliffords. With Theorem 1.2: **the $S_3^t$-invariant stabilizer states are, in $J^{\otimes t}$-coordinates, exactly $\ket{c_1\cdots c_t}_{\rm code}\otimes\varphi$ with $c_j\in\{0,1,+\}$ and $\varphi$ any $t$-qubit stabilizer state.**

**The target.** $\omega^w=\mathrm{Enc}_X(x)+\mathrm{Enc}_Y(y)$ with $x=\tfrac14(1+i+i\sqrt2,\,1+i-i\sqrt2)$, $y=\tfrac14(1-i-i\sqrt2,\,1-i+i\sqrt2)$ (Fourier on $\mathbb Z_4$; checked at $w=0..3$). By hand, $y':=M^{-1}y=\tfrac14(1-\sqrt2-i,\,1+\sqrt2-i)$, and with $t:=\tan\tfrac\pi8=\sqrt2-1$,
$$x=x_0\,(1,\,-it),\qquad y'=x_0\,(-t,\,-i),\qquad x_0=\tfrac14(1+i+i\sqrt2)$$
(using $\tfrac{1-\sqrt2-i}{1+i(1+\sqrt2)}=-t$). So $x\perp y'$, $\lVert x\rVert=\lVert y'\rVert$, both H-type (Clifford images of $\ket T$), and
$$J(\omega^w)=g:=\ket0\otimes x+\ket1\otimes y'\ \propto\ (I\otimes S^\dagger R_{\pi/8})\,(\ket{00}+\ket{11}),\qquad R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix},$$
a maximally entangled state twisted by one non-Clifford $\pi/8$ rotation; $g$ is Clifford-equivalent to $\ket0\otimes\ket T$ (via a CNOT). Also $\bra-_{\rm code}g\propto x-y'\propto(1,it)$, H-type (since $\tfrac{1-t}{1+t}=t$).

**Single block by hand.** $\rho_{S_3}(T^{\otimes3})=3$ via subcube components (below): $H_0=(1+t)x_0\ket0$, $H_1=-i(1-t)x_0\ket1$, $H_\ast=-t\,x_0(\ket0+i\ket1)$; indeed $H_0+H_\ast=x$, $H_1+H_\ast=y'$. In $J$-coordinates the three terms are $\ket0\ket0$, $\ket1\ket1$, $\ket+\ket{+i}$.

**Subcube form of the $S_3^t$ model.** Grouping terms by code pattern $S\in\{0,1,\ast\}^t$ ($\ast$ for $\ket+$) into $t$-qubit logical vectors $H_S$:
$$\rho_{S_3^t}(T^{\otimes3t})=\min\Big\{\sum_S\chi(H_S):\ \sum_{S\ni c}H_S=u_{c_1}\otimes\cdots\otimes u_{c_t}\ \ \forall c\in\{0,1\}^t\Big\},\qquad u_0=x,\ u_1=y'.$$
Per block the solution set is $(H_0,H_1,H_\ast)=(x-h,y'-h,h)$: a two-dimensional kernel $(-k,-k,k)$, exactly $\ker\Phi$.

### 2026-09-19, step 5: code-qubit tests for $S_3$ blocks; $T^{\otimes6}$ and $T^{\otimes9}$ (Proved, modulo the repo's exact $\chi(T^{\otimes4}),\chi(T^{\otimes5}),\chi(T^{\otimes6})$)

**Tests.** For $b\in\{\bra0,\bra1,\bra-\}$ on the code qubit of an $S_3$ block: $\bra0$ kills code $\ket1$, $\bra1$ kills $\ket0$, $\bra-$ kills $\ket+$; every code state $\ket0,\ket1,\ket+$ survives exactly two of the three. The survivors become terms of the model in which that block is replaced by a **plain qubit** (its logical qubit, $S_1$), and the target becomes $u_b\otimes(\cdots)$ with $u_b\in\{x,\ y',\ x-y'\}$, all H-type, i.e. local-Clifford images of $\ket T$ (step 4).

**Proposition 5.1.** For any model $H'$ on the rest and any $G$,
$$\rho_{S_3\times H'}(T^{\otimes3}\otimes G)\ \ge\ \tfrac32\,\rho_{S_1\times H'}(\ket T\otimes G),\qquad\text{hence}\qquad \rho_{S_3^t}(T^{\otimes3t})\ \ge\ (\tfrac32)^{t-s}\,\rho_{S_3^s\times S_1^{t-s}}(T^{\otimes(2s+t)}).$$
*Proof.* Three tests; each needs survivors of total cost $\ge\rho_{S_1\times H'}(\ket T\otimes G)$; each term group survives two tests. Iterate over blocks. $\square$

Taking $s=1$ and $\rho\ge\chi$:
$$\rho_{S_3^t}(T^{\otimes3t})\ \ge\ (\tfrac32)^{t-1}\,\chi(T^{\otimes(t+2)}).$$

| target | model | lower bound | upper bound | beats QPG iff |
|---|---|---|---|---|
| $T^{\otimes6}$ | $S_3^2$ | $\tfrac32\chi(T^{\otimes4})=6$ | **6** (below) | never ($\chi(T^{\otimes6})=6$) |
| $T^{\otimes9}$ | $S_3^3$ | $\lceil\tfrac94\chi(T^{\otimes5})\rceil=\lceil13.5\rceil=$ **14** | 18 | $\le11$: **excluded** |
| $T^{\otimes12}$ | $S_3^4$ | $\lceil\tfrac{27}8\chi(T^{\otimes6})\rceil=21$ | 36 | $\le26$: open |
| $T^{\otimes8}$ | $S_4^2$ | **13** (step 3) | 16 | $\le8$: **excluded** |
| $T^{\otimes12}$ | $S_4^3$ | 39 | 64 | $\le26$: **excluded** |
| $T^{\otimes7}$ | $S_4\times S_3$ | **9** | 9 (route 12) | excluded, exact |
| $T^{\otimes9}$ | $S_4^2\times S_1$ | 18 | 18 | excluded, exact |

(The plain test count $\tfrac{3^t}{2^t}\chi(T^{\otimes t})$ gives only $11$ for $T^{\otimes9}$ in $S_3^3$ — exactly the beating threshold; keeping one block uncontracted is what excludes it.)

**$T^{\otimes6}$ in $S_3\times S_3$ has rank $\le6$ (hand).** $T^{\otimes6}=\mathrm{cat}_6+\omega D_6$ with $D_6=\sum_{w\ \mathrm{odd}}\omega^{w-1}\ket x$. For a block $A$ of size 3, $(X_A^{\otimes3}\mathrm{cat}_6)(x)=[\,3-w_A+w_B\text{ even}\,]\,\omega^{3-w_A+w_B}$, and on odd $w$: $\omega^{w-1}/\omega^{3-w_A+w_B}=\omega^{2w_A-4}=-i^{w_A}$. So $D_6=-S_A^{\otimes3}X_A^{\otimes3}\,\mathrm{cat}_6$, a block-symmetric Clifford image of $\mathrm{cat}_6$, and the rank-3 $S_6$-symmetric decomposition of $\mathrm{cat}_6$ gives $\rho_{S_3^2}(T^{\otimes6})\le3+3$. (General: in any Young model with an odd block, $\rho(T^{\otimes n})\le2\rho(\mathrm{cat}_n)$.)

### 2026-09-19, step 6: bulk + boundary as a recursion, and why it cannot be uniform (Proved for uniform lifts)

**Anatomy in model language.** In $S_4\times S_3$ the rank-9 decomposition of $T^{\otimes7}$ splits by the $S_4$-pattern of block $A$ into three rows of exactly $3=\rho_{S_3}(T^{\otimes3})$ terms (route 12's table): row $Z$ = terms 7, 8, 9 (the "$A$-endpoint rows", supports $w_A\in\{0,4\}$); row $X$ = terms 1, 2, 5; row $Y$ = terms 3, 4, 6. The "bulk" terms are the $X/Y$ patterns (characters of $w\bmod 4$, full support) and the "boundary" terms are the $Z$ patterns (GHZ faces). So "4 bulk + 2 + 3" is the finer split of $3+3+3$, and Theorem 2.2 says this is optimal.

**The row equations.** For $S_4\times H'$ and target $T^{\otimes4}\otimes G$, preimages are $\Psi_p=v_{0,p}\otimes G+k_p\,e\otimes A$ ($A$ free on the rest). In the basis $e=\sqrt2\ket+$, $e^\perp=\sqrt2\ket-$ of the logical $A$-qubit, with $v_{0,p}=\alpha_pe+\beta_pe^\perp$, $(\alpha,\beta,k)_Z=(0,1,-4)$, $(\alpha,\beta,k)_X=(\tfrac i4,\tfrac{i\sqrt2}4,1)$, $(\alpha,\beta,k)_Y=(-\tfrac i4,-\tfrac{i\sqrt2}4,1)$, and $D:=\tfrac{4}{i\sqrt2}A$:
$$\Psi_Z\propto\ket-G+\ket+\big(-i\sqrt2\,D\big),\qquad\Psi_X\propto\ket-G+\ket+\big(\tfrac{G}{\sqrt2}+D\big),\qquad\Psi_Y\propto\ket-G+\ket+\big(\tfrac{G}{\sqrt2}-D\big).$$
Cost $=\sum_p\rho_{S_1\times H'}(\Psi_p)$, each $\ge\rho_{H'}(G)$ ($\bra-$ on the first qubit). A factor-3 recursion $\rho(T^{\otimes4}\otimes G)=3\rho(G)$ needs all three rows to be "free" one-qubit lifts of $G$.

**Proposition 6.1 (no uniform factor-3 lift).** There is no choice $D=CG$ with $C$ an operator such that each row is $\ket-\otimes G+\ket+\otimes\mu_pP_pG$ with $\mu_p\in\mu_4\cup\{0\}$, $P_p$ Pauli (the only stabilizer-preserving one-qubit lifts, note Sec. 6). *Proof.* Adding rows $X,Y$: $\mu_XP_X+\mu_YP_Y=\sqrt2\,I$; Paulis are linearly independent, so $P_X=P_Y=I$ and $\mu_X+\mu_Y=\sqrt2\notin\mathbb Z[i]$. $\square$

The same Gaussian-integer obstruction appears at the level of grid values: with $d_q=\lambda_q(D)/\lambda_q(T^{\otimes4})$ the entry $(p,q)$ is cheap only if $-i\sqrt2d_q$, $\tfrac1{\sqrt2}+d_q$, $\tfrac1{\sqrt2}-d_q$ lie in $\{0,\pm1,\pm i\}$; for each $q$ at most two of the three can (the $X,Y$ pair would need $\gamma_1+\gamma_2=\sqrt2$), and the two cheap ones are $\{Z,X\}$ ($d_q=-\tfrac1{\sqrt2}$) or $\{Z,Y\}$ ($d_q=\tfrac1{\sqrt2}$) — the grid shadow of step 3's "the expensive cell is never $Z$".

So equality $\rho=3\rho(G)$ can only come from $G$-specific accidents (it happens for $G=T^{\otimes3}$ in $S_3$ and $G=\ket T$, where $\rho_{S_4\times S_1}(T^{\otimes5})\le\chi_{\rm sym}(T^{\otimes5})=6$), and it already fails for $G=T^{\otimes4}$ in $S_4$ (13 > 12). The bulk + boundary mechanism is a finite-size saving, not a recursion (confirms route 12's heuristic, now with a proof for the uniform version).

### 2026-09-19, step 7: what remains for $S_3$ blocks (Heuristic)

For $S_3^t$ the problem is the clean covering problem of step 4: write the H-type product basis $R^{\otimes t}\ket c$ ($R$ = real rotation by $\pi/8$, after absorbing $S^\dagger$), $c\in\{0,1\}^t$, as $\sum_{S\ni c}H_S$ over subcubes $S\in\{0,1,\ast\}^t$ with $\sum_S\chi(H_S)$ small. One block: $R\ket0=(1+t)\ket0+t(\ket1-\ket0)$, $R\ket1\propto(1-t)\ket1+t(\ket1-\ket0)$ up to the right scalars, i.e. cost 3 with $H_0\propto\ket0$, $H_1\propto\ket1$, $H_\ast\propto\ket-$. The tests prove only a per-block factor $\tfrac32$ relative to a plain qubit, while a cap at the QPG rate would need $\sqrt3$; and $\tfrac32$ is attained at $t=1$ ($\rho_{S_3}(T^{\otimes3})=3=\tfrac32\chi(\ket T)$), so no per-block argument of this kind can give the cap. The model lower bound is $\beta_{S_3}\ge(\log_2\tfrac32+\alpha)/3$ with $\alpha$ the true exponent: not a cap. Small cases give no hint of a gain: $t=1,2$ are exactly $\chi$ ($3$, $6$), $t=3$ is $\ge14>11$. I expect the $S_3^t$ rate to be above $0.3963$ but cannot prove it.

## Small computations that would settle the next questions (not run)

1. $\rho_{S_4^2}(T^{\otimes8})\in[13,16]$ and $\rho_{S_3^3}(T^{\otimes9})\in[14,18]$ exactly (round 15's dictionaries `dict_4_4`, `dict_3_3_3` and `youngsearch.py`).
2. $\rho_{S_3^4}(T^{\otimes12})\in[21,36]$: the only case in this report still able to beat QPG ($\le26$); in subcube form it is a problem on 4 logical qubits with $81$ components.

## Verdict

- **Proved (Theorem 1.2):** in a Young model with blocks of size $3,4,5$ the invariant stabilizer states are exactly $(\otimes_j\mathrm{Enc}_{P_j})\varphi$, $P_j\in\{Z,X,Y\}$ (repetition codes), $\varphi$ a stabilizer state on one logical qubit per block. Hand counts $540$ ($t=2$) and $29160$ ($t=3$) match round 15's computer dictionaries. 90%.
- **Proved (Theorem 2.2, $S_4$ block lemma):** the grid functionals $g(0)-g(4)$, $g(1)+g(3)$, $g(1)-g(3)$ separate the three codes and act as stabilizer bras, so every $S_4$ block multiplies the model rank by $\ge3$. **Cap:** Young models with $S_4$ blocks have rate $\ge\log_23/4$ on those blocks; the rank-9 $T^{\otimes7}$ in $S_4\times S_3$ is exactly optimal; $\rho_{S_4\times S_4}(T^{\otimes8})\ge13$ (target was $8$), $\rho_{S_4^3}(T^{\otimes12})\ge39$, $\rho_{S_4^2\times S_1}(T^{\otimes9})=18$. 85–90%.
- **Proved:** an $S_3$ block is a magic qubit plus a code qubit restricted to $\{\ket0,\ket1,\ket+\}$; tests give $\rho_{S_3^t}(T^{\otimes3t})\ge(\tfrac32)^{t-1}\chi(T^{\otimes(t+2)})$, so $T^{\otimes9}$ in $S_3^3$ needs $\ge14$ (target $11$ excluded); $\rho_{S_3^2}(T^{\otimes6})=6$ by hand. 85%. The rate of $S_3^t$ remains open: its first open case is $T^{\otimes12}$ in $S_3^4$ (known $\ge21$, would beat QPG at $\le26$).
- **Proved:** there is no uniform factor-3 lift through an $S_4$ block (Gaussian-integer obstruction $\mu_X+\mu_Y=\sqrt2$). So bulk + boundary gives finite-size savings, not a recursion.
- **No construction beating $0.3963$.** Confidence that this route beats the exponent: $<3\%$.
