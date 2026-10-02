# Round 20, angle 07: constructive attack on the four-term wall (2026-09-19)

Pure math, no computation (brief rule). Goal: build by hand an identity with savings $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$, or log precisely why each construction attempt fails.

## Plan
1. Collect the building blocks: QPG $\mathrm{cat}_6$, gluing, unit-pairing lift $L_n$, the 4+2+3 rank-9 $T^{\otimes7}$, the A2 design spec (round 19 route 02).
2. Inverse gadgets: which 4-term identities at $n$ descend to a given 3-term identity at $n-2$?
3. Attempt $\{6,6,6,6\}$ at $n=8$ (four images of $T^{\otimes2}$).
4. Attempt $\{5,5,5,6\}$ and $\{4,5,6,6\}$ at $n=7,8$.
5. Failure log and verdict.

## Entry 1 (2026-09-19): building blocks and a Galois design constraint

Conventions of round 18: $\ket T=\ket0+\omega\ket1$, $T^{\otimes n}=\mathrm{cat}_n+\omega D_n$, $c_m=\chi(\mathrm{cat}_m)=1,1,2,2,3,3,6,6$ for $m=1..8$, $7\le c_9\le9$.

**Blocks re-checked by hand.**
- $\mathrm{cat}_6$ as a function of $k=\lvert x\rvert/2$: $E_6\equiv1$, $K_6=(-1)^k$; $\tfrac{-1+i}2+\tfrac{-1-i}2(-1)^k$ is $-1$ ($k$ even), $i$ ($k$ odd); adding $2\delta_{k0}-2i\delta_{k3}$ gives $1,i,-1,-i=i^k$. Correct.
- Gluing $\langle\mathrm{cat}_2\rvert_{tc}(T\otimes\mathrm{cat}_a)=T^{\otimes(a-1)}$ (round 18, Lemma 3.2 proof). Hence a **cat identity** $\mathrm{cat}_a=\sum_jG_j(T^{\otimes m_j})$ with cat-savings $e_j=a-m_j$ gives a $T$ identity at $a-1$ with savings $e_j-2$ (the input grows by one $T$). QPG: $\mathrm{cat}_6$ = three rays, $e=6$, giving $\{4,4,4\}$ at $n=5$.
- So the three targets are equivalent (up to shifting $n$) to cat identities with cat-savings $\{6,7,8,8\}$, $\{7,7,7,8\}$, $\{8,8,8,8\}$. E.g. $\{6,6,6,6\}$ at $T^{\otimes8}$ follows from $\mathrm{cat}_9=$ four units (four images of $T$), which would give $c_9\le8$.

**Lemma 1.1 (Galois split of an identity, Proved).** Write each map as $\rho_jF'_j$ with $F'_j$ $\mathbb Q(i)$-rational and $\rho_j=x_j+\omega y_j$, $x_j,y_j\in\mathbb Q(i)$. Since $\omega^2=i\in\mathbb Q(i)$, comparing $\mathbb Q(i)$-parts of $T^{\otimes n}=\sum_j\rho_jF'_j(\mathrm{cat}_{m_j}+\omega D_{m_j})$ gives
$$\mathrm{cat}_n=\sum_jF'_j\big(x_j\mathrm{cat}_{m_j}+iy_jD_{m_j}\big),\qquad D_n=\sum_jF'_j\big(y_j\mathrm{cat}_{m_j}+x_jD_{m_j}\big).$$
Call the identity **rational** if all $y_j=0$, up to one common scalar. A rational identity gives a heterogeneous cat identity $\mathrm{cat}_n=\sum_jF'_j(\mathrm{cat}_{m_j})$, hence
$$c_n\le\sum_jc_{m_j}.\qquad(\mathrm{G})$$

**Corollary 1.2 (Proved).** Rational identities of the three target patterns fail (G) at the smallest sizes.
- $\{4,5,6,6\}$ at $n=7$: $c_3+c_2+2c_1=5<6$. At $n=8$: $c_4+c_3+2c_2=6=c_8$, tight.
- $\{5,5,5,6\}$ at $n=7$: $3c_2+c_1=4<6$. At $n=8$: $3c_3+c_2=7\ge6$.
- $\{6,6,6,6\}$ at $n=8$: $4c_2=4<6$. At $n=9$: $4c_3=8$, which needs $c_9\le8$.

So **a construction at $n\le8$ must use labels $\lambda_j=iy_j/x_j$ outside $\{0,\infty\}$** (irrational coefficients), except $\{4,5,6,6\}$ and $\{5,5,5,6\}$ at $n=8$. QPG and its tensor powers are rational. Round 18 route 12 reports that all known label sharing is in $\mu_4$; the rank-9 $T^{\otimes7}$ uses $\sqrt2=\omega(1-i)$, so it is not rational, but its labels are not exotic either. That is design constraint **(D1)**. (Transparency: a shell slip fed a text-substitution line to `python3`, which errored with no output; nothing was computed.)

## Entry 2 (2026-09-19): QPG's $T^{\otimes5}$ is three GHZ codes; the merge criterion

**Lemma 2.1 (QPG units, Proved by hand).** With $\langle\mathrm{cat}_2\rvert=\bra{00}-i\bra{11}$ (sesquilinear), gluing $T$ to $\mathrm{cat}_6=\sum_js_j$ on site $c$ gives the units $u_j(y)=s_j(0y)-i\omega\,s_j(1y)$ on 5 qubits:
$$T^{\otimes5}=\tfrac{-1+i}2\big(E_5-i\omega O_5\big)+\tfrac{-1-i}2\big(K_5-i\omega K'_5\big)+2\big(\ket{0^5}-\omega\ket{1^5}\big),$$
with $O_5=[\lvert y\rvert\text{ odd}]$, $K_5=(-1)^{\lvert y\rvert/2}[\text{even}]$, $K'_5=(-1)^{(\lvert y\rvert+1)/2}[\text{odd}]$. Check: at $y=0$, $\tfrac{-1+i}2+\tfrac{-1-i}2+2=1$; at $\lvert y\rvert=1$, $-i\omega\big(\tfrac{-1+i}2-\tfrac{-1-i}2\big)=\omega$.
- $\mathrm{span}(E_5,O_5)=\mathrm{span}(\ket+^{\otimes5},\ket-^{\otimes5})$ is the $X$-GHZ code.
- $\mathrm{span}(K_5,K'_5)=\mathrm{span}(\ket{+i}^{\otimes5},\ket{-i}^{\otimes5})$ is the $Y$-GHZ code: $K_5=\mathrm{Re}(i^{w})$, $K'_5=-\mathrm{Im}(i^w)$ on weight $w$.
- The third unit is in the $Z$-GHZ code.

So **QPG is $T^{\otimes5}=\sum_{P\in\{X,Y,Z\}}\mathrm{Enc}_P(\ell_P)$, one encoded logical qubit per GHZ code**. The six octahedral product vectors span $\mathrm{Sym}_5$ exactly (Vandermonde), which is why $5$ is the last size. This is round 15's wall seen from the unit side.

**Lemma 2.2 (merge criterion, Proved).** Two images of $T$, $v_a=F_a(T)$ and $v_b=F_b(T)$, sum to one image $G(T^{\otimes2})$ iff, after relabelling, $F_a=G(\ket0\otimes\cdot)$ and $F_b=\omega\,G(\ket1\otimes\cdot)$. This happens iff $\mathrm{Choi}(F_b)=\omega\mu R\,\mathrm{Choi}(F_a)$ with $\mu\in\mu_4$ and $R$ Pauli, i.e.
$$v_b=\omega\mu\,R_{\rm out}F_a(R_{\rm in}^{T}\ket T),\qquad R_{\rm in}\in\{I,X,Y,Z\}.$$
*Proof.* $G(T^{\otimes2})=G(\ket0\ket T)+\omega G(\ket1\ket T)$; a vector $\ket0\alpha+\ket1\beta$ is stabilizer iff $\beta=\mu R\alpha$ or one part is $0$. $\square$

**Why merging would pay.** At $\lambda_0=3^{1/4}$, merging two savings-$d$ terms into one savings-$(d-1)$ term changes the weight from $2\lambda_0^{-d}$ to $1.316\,\lambda_0^{-d}$. In QPG$^2$ ($T^{\otimes9}$ as 9 images of $T$), one merge gives $\{7,8^7\}$ with $W=3^{-7/4}+7/9\approx0.924<1$. This pattern survives the descent criterion ($d_{(5)}=8<9$) and $\nu$ counting.

**Lemma 2.3 (QPG$^k$ never merges, Proved).** In $T^{\otimes9}=\sum_{j,k}u_{jk}$ with $u_{jk}=(I_{1..4}\otimes\mathrm{Enc}_k)(u'_j)$ (QPG at both levels, site 5 re-encoded), the support code of $u_{jk}$ is the concatenation (GHZ$_j$ on sites $1..5$, site 5 re-encoded by GHZ$_k$ on $5..9$). A Pauli $R$ maps a code to a code with the **same unsigned stabilizer group**. For $(j,k)\ne(j',k')$ these groups differ: they differ on the block $1..4$ if $j\ne j'$, and on $5..9$ if $k\ne k'$. So Lemma 2.2's condition fails for every pair. The same argument covers any tensor or concatenation of QPG blocks. $\square$

So a merge needs two terms with **equal unsigned stabilizer groups and different signs**. This is the exact opposite of Prop 2.4 (route 09: no two terms of a 4-term winner share a *signed* check), and it is compatible with it. Design constraint **(D2)**: winning identities obtained by merging come from pairs of terms that are Pauli translates of each other, with coefficient ratio in $\omega\mu_4$.

## Entry 3 (2026-09-19): attempt 1, block-GHZ codes (the direct generalisation of QPG). Killed

**Ansatz.** Split the $n$ sites into blocks of size $4$ or $5$. Each term lives in a product code $\bigotimes_{\text{blocks }B}\mathcal C_{P_B}(B)$, where $\mathcal C_P(B)=\mathrm{span}(\ket{s}^{\otimes B},\ket{-s}^{\otimes B})$ is the GHZ code in basis $P\in\{X,Y,Z\}$. A *cell* is the choice $(P_B)_B$. This contains QPG (one block of size 5), and the $S_4\times S_4$ picture of $T^{\otimes8}$ with four terms is exactly the $\{6,6,6,6\}$ target inside it.

**One block (Proved).** Write $\ket{c}^{4}=(\ket0+c\ket1)^{\otimes4}$ for $c\in\{\pm1,\pm i\}$, plus $\ket0^{4},\ket1^{4}$. Expanding $(x+\omega y)^4$ and inverting the DFT over $\mu_4$ gives all expansions
$$T^{\otimes4}=\sum_{c\in\mu_4}\alpha_c(t)\ket c^{4}+(1-t)\ket0^{4}+(-1-t)\ket1^{4},\qquad \alpha_c(t)=\tfrac14\big(t+\omega c^{-1}+ic^{-2}+\omega^3c^{-3}\big),$$
with a free $t$. Explicitly $\alpha_{\pm1}=\tfrac14(t+i(1\pm\sqrt2))$ and $\alpha_{\pm i}=\tfrac14(t-i(1\pm\sqrt2))$. The unique relation is $r=\partial_t\alpha=(\tfrac14,\tfrac14,\tfrac14,\tfrac14,-1,-1)$, i.e. $\sum_{c}\ket c^4=4(\ket0^4+\ket1^4)$. In each code the logical vectors $\alpha_P=(\alpha_s,\alpha_{-s})$ and $r_P\propto(1,1)$ are **linearly independent for every $t$**: $\alpha_Z=(1-t,-1-t)$, and $\alpha_{X},\alpha_Y$ have components differing by $\pm\tfrac{i\sqrt2}2$. For a size-5 block the six vectors are independent (Vandermonde), so the expansion is unique.

**Lemma 3.1 (no empty cell, Proved).** In any expansion of $T^{\otimes n}$ over the block-GHZ product vectors, **every one of the $3^k$ cells carries a nonzero component** ($k$ = number of blocks).

*Proof.* The kernel of $\bigotimes_B\mathbb C^6\to\bigotimes_B\mathrm{Sym}(B)$ is $\sum_B r_B\otimes(\text{anything})$ (size-4 blocks only). So a general coefficient tensor is $N=\bigotimes_B\alpha_B+\sum_Br_B\otimes X_B$. Fix a cell $(P_B)$. On block $B$ choose a functional $f_B$ on the 2-dim cell space with $f_B(r_{B,P_B})=0$ and $f_B(\alpha_{B,P_B})=1$; this is possible by independence (take any $f_B$ with $f_B(\alpha)=1$ for size-5 blocks). Then $(\bigotimes_Bf_B)(N_{\rm cell})=\prod_Bf_B(\alpha_{B,P_B})=1\ne0$. $\square$

**Theorem 3.2 (block-GHZ family cannot beat QPG, Proved).** Suppose an identity has every term inside one cell, with $a$ blocks of size 4 and $b$ of size 5, so $n=4a+5b$ and there are at least $3^{a+b}$ terms. Then its weight is $W\ge1$.

*Proof.*
- By Lemma 3.1 at least $3^{a+b}$ terms are nonzero.
- On size-5 blocks the expansion is unique, so each cell content is $\big(\bigotimes_{\text{5-blocks}}\ell_{P_B}\big)\otimes N'_{\rm cell}$ with $\ell_P$ a **non-stabilizer** logical qubit. The logical state $\ell_P\propto(\alpha_s,\alpha_{-s})$ has $\lvert$ratio$\rvert\ne1$ or ratio $\notin\mu_4$; e.g. $\ell_Z\propto\ket0-\omega\ket1$.
- A product of $b$ non-stabilizer qubits has trivial Pauli stabilizer, so its nullity is $b$. Stabilizer maps do not raise nullity (round 18 route 04), so the cell content is an image of $T^{\otimes m}$ only if $m\ge b$. Hence $d\le n-b$ and each term weighs $\ge3^{-(n-b)/4}=3^{-(a+b)}$.
- Summing over $\ge3^{a+b}$ terms gives $W\ge1$. $\square$

So the literal reverse of QPG, i.e. four $T^{\otimes2}$-images in $S_4\times S_4$ GHZ-product codes for $T^{\otimes8}$, **fails**: all 9 cells are forced. **Failure reason:** the unique linear relation $\sum_c\ket c^4=4(\ket0^4+\ket1^4)$ is "diagonal" ($\propto(1,1)$ in each code), and never parallel to the logical content of $T^{\otimes4}$.

**Side fact (Proved, consistent with $\chi(T^{\otimes4})=4$).** No $t$ makes all three logical states $\ell_X,\ell_Y,\ell_Z$ stabilizer states. $\ell_Z$ is stabilizer iff $t\in\{0,\pm1,\pm i\}$; at those $t$, $\ell_X$ or $\ell_Y$ has ratio $-(1+\sqrt2)^2$, $3\pm2\sqrt2$ or similar, except that $t=-i$ makes $\ell_X\propto\ket0-\ket1$. Even then $\ell_Y$ has ratio $3+2\sqrt2$. At $t=-i$, $\ell_Z\propto(1+i,-1+i)$ has ratio $i$ (a ray) and $\ell_X$ is a ray. $\ell_Y$ has real ratio $3-2\sqrt2=\tan^2\frac\pi8$, whose Bloch vector is $(\tfrac13,0,\tfrac{2\sqrt2}3)$, so it is not $T$-type (not a unit). After $H$ its ratio is $1/\sqrt2$, so it is Clifford-equivalent to $\varphi\propto\ket0+\sqrt2\ket1=\Pi_{+XX}T^{\otimes2}$, an image of $T^{\otimes2}$. Hence $T^{\otimes4}=$ ray + ray + $F(T^{\otimes2})$, a rank-4 decomposition with pattern $\{2,4,4\}$ at $n=4$. This is consistent with $\chi=4$ and lies below $\{4,4,4\}$.

## Entry 4 (2026-09-19): attempt 2, regroup the rank-9 $T^{\otimes7}$ (the $4+2+3$ anatomy) as A2. Killed

A2 at $n=7$ has rank budget $\chi(T^{\otimes3})+\chi(T^{\otimes2})+2+2=3+2+2+2=9$, exactly the known $\chi(T^{\otimes7})\le9$. So the natural question: are the 9 rays of the rank-9 decomposition (round 16 route 12) grouped as $F(T^{\otimes3})+F'(T^{\otimes2})+u_1+u_2$?

**Coefficients (derived by hand from route 12's grid table).** The row/column corrections give
- $c_9=i-\omega$, $c_8=1+\bar\omega$, $c_7=-1-i+i\sqrt2$;
- $c_5=\tfrac12(1+i+i\sqrt2)$, $c_6=\tfrac12(1-i-\sqrt2)$.

The bulk values at $(0,0),(1,0),(0,1),(1,1),(2,0)$ give
- $c_1=\tfrac{\sqrt2}4(\bar\omega-i)$, $c_3=\tfrac{\sqrt2}4(1+\omega)$;
- $c_2=\tfrac14(-1+i(1-\sqrt2))$, $c_4=\tfrac14(\sqrt2-1-i)$.

Consistency checks: the five bulk equations are consistent, $c_7+c_8=\tfrac{r}2+(\tfrac r2-1)i$ and $c_7+c_9=\omega^3-1$.

**Labels.** Use $\sqrt2=\omega(1-i)$ and write $c=x+\omega y$ with $\lambda=-x/y$. For example $c_1=\tfrac{1-i}4-\tfrac{1+i}4\omega$, so $\lambda_1=-i$. The full list is
- $\lambda=-i$: rays $1,3,8$;
- $\lambda=i$: rays $2,4,9$;
- $\lambda=-1$: ray $5$;
- $\lambda=1$: rays $6,7$.

All labels lie in $\mu_4$, consistent with round 18 route 12. The pencil bound is tight: $m_i=3$ gives $c_8\le9-3=6$.

**Lemma 4.1 (partner labels, Proved).** In a unit $c(s+\omega\mu Rs)$, and likewise in an image of $T^{\otimes2}$, $\rho G(\mathrm{cat}_2)+\omega\rho G(\Psi^+)$, the two rays have labels $\lambda$ and $i/\lambda$.

*Proof.* If $c=x+\omega y$, then $\omega\mu c=iy\mu+\omega\mu x$, so $\lambda'=-iy/x=i/\lambda$. $\square$

By labels alone, the admissible partners are $(i,1)$ from $\{2,4,9\}\times\{6,7\}$ and $(-i,-1)$ from $\{1,3,8\}\times\{5\}$. That gives at most 3 pairs, exactly what A2 needs (two units plus the two rays of $F'(T^{\otimes2})$). So **labels do not kill the regrouping.**

**Cells kill it (Proved).** In the dressed $S_4\times S_3$ frame, every ray lies in one cell of the block-GHZ grid (entry 3), and **the 9 rays occupy the 9 cells exactly once**:

| ray | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| cell $(P_A,P_B)$ | $(X,Y)$ | $(X,X)$ | $(Y,X)$ | $(Y,Y)$ | $(X,Z)$ | $(Y,Z)$ | $(Z,Z)$ | $(Z,Y)$ | $(Z,X)$ |

A ray in cell $(P,Q)$ is fixed, up to sign, by all $P_aP_{a'}$ ($a,a'\in A$) and $Q_bQ_{b'}$ ($b,b'\in B$). A Pauli partner has the same unsigned group, and hence the same cell. So **no two of the 9 rays are Pauli partners**. A2 needs two units, i.e. two partner pairs, so **the rank-9 decomposition is not an A2 identity**. (Whether two rays could form an image of $T^{\otimes2}$, which needs 5 shared signed checks but not a Pauli relation, I did not settle in general. It is irrelevant here, since the units already fail.)

Remark: "one stabilizer ray per cell" is a clean description of the rank-9 $T^{\otimes7}$. The size-3 block has a 2-dimensional relation space ($\dim\mathrm{Sym}_3=4<6$), which is what lets every cell content collapse to a ray. For $S_4\times S_4$ (size-3 slack gone) Lemma 3.1 still forces all 9 cells, so the analogous $T^{\otimes8}$ would need $\ge9$ terms: at best $\chi(T^{\otimes8})\le9$, consistent with round 16 route 12's estimate of about 10.


*Scope of the Entry 4 kill.* It is **Proved** for groupings that match the rank budget $3+2+2+2$, with each unit a Pauli pair of two of the nine rays. For arbitrary groupings (a unit written as a sum of two rays that are *not* its code basis) I only have a **Sketch**. The needed claim is that every 2-ray decomposition of a unit uses two logical stabilizer states of its own 2-dimensional code; these are always Pauli partners.

## Entry 5 (2026-09-19): design spec for $\{6,6,6,6\}$ at $n=8$. The label budget is exactly full

The identity is $T^{\otimes8}=\sum_{j\le4}\rho_jG_j(T^{\otimes2})$, with $G_j$ $\mathbb Q(i)$-rational stabilizer maps with 6 ancilla checks (encoders of $[[8,2]]$ codes, composed with logical Cliffords). This form is fully general for the pattern. Expanding $T^{\otimes2}=\mathrm{cat}_2+\omega\Psi^+$ gives an 8-ray decomposition, so $\chi(T^{\otimes8})\le8$.

**Lemma 5.1 (pencil symmetries at $n=8$, Proved).** $F_8(\lambda):=\chi(\mathrm{cat}_8+\lambda D_8)$ satisfies $F_8(\lambda)=F_8(-\lambda)=F_8(i\bar\lambda)$. Hence
$$F_8(\pm1)=F_8(\pm i)=F_8(i)=c_9 .$$
*Proof.*
- $Z^{\otimes8}$ fixes $\mathrm{cat}_8$ and negates $D_8$.
- Conjugation: $X^{\otimes8}\overline{T^{\otimes8}}=\omega^{-8}T^{\otimes8}=T^{\otimes8}$ (round 19 route 01, Lemma 1.1). $X^{\otimes8}$ keeps parity, and $\bar\omega=-i\omega$. Comparing Galois parts gives $X^{\otimes8}\overline{\mathrm{cat}_8}=\mathrm{cat}_8$ and $X^{\otimes8}\overline{D_8}=iD_8$. So $X^{\otimes8}\overline{(\mathrm{cat}_8+\lambda D_8)}=\mathrm{cat}_8+i\bar\lambda D_8$. Rank is invariant under Paulis and under conjugation.
- $F_8(i)=c_9$ is round 19 route 04. $\square$

**Theorem 5.2 (label budget, Proved; uses $c_9\ge7$ from round 16 and $c_8=6$).** In a $\{6,6,6,6\}$ identity at $n=8$, each term contributes two rays with labels $\{\lambda_j,i/\lambda_j\}$ (Lemma 4.1). The pencil count $m_\lambda\le8-F_8(\lambda)$ gives $m_0,m_\infty\le2$ and $m_{\pm1},m_{\pm i}\le1$. The $\mu_4\cup\{0,\infty\}$ label pairs are $\{0,\infty\}$, $\{1,i\}$ and $\{-1,-i\}$. So:
- at most **2** terms are rational ($\rho_j\in\mathbb Q(i)$ or $\omega\mathbb Q(i)$, labels $\{0,\infty\}$);
- at most **1** term has labels $\{1,i\}$, and at most **1** has $\{-1,-i\}$;
- every other term has an **exotic** label pair $\{\lambda,i/\lambda\}$, $\lambda\notin\mu_4\cup\{0,\infty\}$, and then $F_8(\lambda)\le8-m_\lambda\le7$.

If all four terms have non-exotic labels, the budget is used **exactly**: two rational terms, one $\{1,i\}$ term and one $\{-1,-i\}$ term. Then $c_9=7$ and $F_8(0)=c_8=6$ are both attained with equality, i.e. all pencil bounds are tight at once. Otherwise some exotic point has $F_8(\lambda)\le7$. Under round 19's Conjecture X ($F_8=\chi(T^{\otimes8})$ at exotic points), that forces $\chi(T^{\otimes8})=7=c_9$.

**Reading.** Either way, $\{6,6,6,6\}$ at $n=8$ forces an **extremal** configuration: $c_9=7$ realised inside the same 8 rays that realise $c_8=6$ twice (at $\lambda=0,\infty$), or $\chi(T^{\otimes8})=7$. Round 17 (workstream A, computer, heuristic) found no rank-8 $\mathrm{cat}_9$ in the $\mu_8$ model. So this target is at least as hard as $c_9=7$, which is itself unknown. **I stop pursuing $\{6,6,6,6\}$ at $n=8$** (Heuristic judgement). At larger $n$ the budget loosens, since $F_n(\mu_4)=c_{n+1}$ grows while the term count stays 8.

**Design spec (D3) for a constructor.** Two rational $[[8,2]]$ images, one image with $\rho\propto1+\omega\cdot(\text{unit})$ giving labels $\{1,i\}$, one with labels $\{-1,-i\}$. The rays at label 0 (resp. $\infty$) are dropped from $\mathrm{cat}_8$ (resp. $D_8$), and the remaining six must be an optimal $\mathrm{cat}_8$ (resp. $D_8$). So the 8 rays minus the two label-0 rays (the $G_j(\Psi^+)$ of the two rational terms) must form an optimal 6-ray $\mathrm{cat}_8$ decomposition, and symmetrically for $D_8$, and the known $\mathrm{cat}_8$ spaces are few (cat pairing $c_7=c_8$). **This is a finite lookup** (optimal $\mathrm{cat}_8$ decompositions × pairing), not done here.

## Entry 6 (2026-09-19): inverse gadgets. The lifting problem, made exact

Take a 4-term identity whose term $A$ has a **local** check $+Z_aZ_b$. Round 19 route 02 says A2's $S_A,S_B$ are $Z$-, $X$- or GHZ-type, and a group of type (Z) or (X) of dimension $\ge4$ contains a weight-2 or weight-6 word; after local $K$'s, take $Z_aZ_b$. Contract sites $a,b$ with the four computational bras (all stabilizer bras). Since $\langle xy\vert T^{\otimes2}\rangle=1,\omega,\omega,i$:

**Lemma 6.1 (slice equations, Proved).** $T^{\otimes n}=A+\sum_{i\le3}F_i(T^{\otimes m_i})$ with $Z_aZ_bA=A$ holds iff
$$(I_{01})\ \ \omega T^{\otimes(n-2)}=\sum_iF_i^{01},\qquad(I_{10})\ \ \omega T^{\otimes(n-2)}=\sum_iF_i^{10},$$
$$(I_{00})\ \ T^{\otimes(n-2)}=A^{00}+\sum_iF_i^{00},\qquad(I_{11})\ \ iT^{\otimes(n-2)}=A^{11}+\sum_iF_i^{11},$$
where $F^{xy}=\langle xy\rvert_{ab}F(T^{\otimes m})$. $(I_{01})$ and $(I_{10})$ are 3-term identities at $n-2$ with savings $d_i-2$ (descents). $(I_{00})$ and $(I_{11})$ are 4-term identities at $n-2$ with savings $d_j-2$.

For $\{4,5,6,6\}$ with the check on the $d=4$ term, $(I_{01})$ and $(I_{10})$ have pattern $\{3,4,4\}$, and $(I_{00})$, $(I_{11})$ have pattern $\{2,3,4,4\}$. **All exist** (below $\{4,4,4\}$ plus one more term). So the content is entirely in the *coupling*: the four slices of one $F_i$ are not independent.

**Lemma 6.2 (slices are Pauli–Galois twists, Proved).** The nonzero slices of a stabilizer map are related by Paulis on the Choi state: $F^{xy}=\mu\,R_{\rm out}F^{x_0y_0}\circ R_{\rm in}^T$ with $\mu\in\mu_4$ and $R=R_{\rm out}\otimes R_{\rm in}$ Pauli (post-measurement states of a stabilizer state differ by a Pauli). On the input, $Z\ket T=\ket0-\omega\ket1$ is the Galois conjugate $\sigma:\omega\mapsto-\omega$, and $X\ket T=\omega(\ket0+\bar\omega\ket1)$ is $\tau:\omega\mapsto\omega^{-1}$ up to scalar. So
$$F_i^{xy}=\mu_{xy}R^{\rm out}_{xy}\,\big(\gamma_{xy}F_i^{00}\big),\qquad\gamma_{xy}\in\{1,\sigma,\tau,\sigma\tau\}\ \text{applied to the input }T.$$

**Consequences for lifts.**
1. *Schmidt rank 1 across $(ab\mid\text{rest})$*, i.e. product lifts $F_i=\beta_i\otimes H_i$. All slices are multiples of one vector, and $(I_{01})=(I_{10})$ is one descent. Base independence (a 2-term identity with savings $\ge2$ is dead, route 09 Thm 3.1) forces $\beta_i$ symmetric. The logical remainder is $A^{00}=\sum_ia_iH_i$ with **every** $a_i\ne0$: $a_i=0$ would need $\beta_i(00)=(\beta_i(01)+\beta_i(10))/(2\omega)$, impossible for $\mu_4$-normalised $\beta_i$ because the right side is $\bar\omega\mu_4$ or $\mu_4/\sqrt2$. So $A^{00}$ is a full 3-term combination of the base terms. Eliminating one base term from $(I_{01})$ and $A^{00}$ just re-derives a descent of the 4-term identity. **Product lifts carry no information beyond descent** (Proved); they neither construct nor kill.
2. *Schmidt rank $\ge2$*. $(I_{01})$ and $(I_{10})$ become **two base identities coupled termwise by Pauli–Galois twists**: $\omega T^{\otimes(n-2)}=\sum_iG_i=\sum_i\mu_iR_i\gamma_i(G_i)$. So the lift needs a 3-term identity at $n-2$ whose termwise twist is again an identity.

**Attempt with the QPG base (Sketch).** Base: $T^{\otimes5}=\sum_Pu_P$ (entry 2), twists $\gamma_P=1$. The twisted sum $\sum_P\mu_PR_Pu_P$ must equal $T^{\otimes5}$, which is symmetric.
- If every $R_P$ normalises its GHZ code, $R_P$ acts as a logical Pauli. Uniqueness of the expansion in $\mathrm{Sym}_5$ forces $\mu_PL_P\ell_P=\ell_P$, so $L_P=I$ and $\mu_P=1$: the twist is trivial, and we are back to product lifts.
- If some $R_P$ leaves the symmetric code, the twisted term leaves $\mathrm{Sym}_5$. Then it must cancel against other twisted terms outside $\mathrm{Sym}_5$, which lie in different sign-twisted GHZ codes. I could not rule this out by hand, but it would need two sign-twisted GHZ codes of different bases to have a common non-symmetric component. For $X$- vs $Z$-codes on $\ge2$ sites (supports $\{\ket\pm\}^{\otimes5}$ vs $\{0^5,1^5\}$) this looks impossible.

**Failure reason:** with the QPG base, the only coupled pair of base identities is the trivial one, and trivial coupling is a product lift, which gives nothing (item 1). A lift needs a *second*, genuinely different $\{3,4,4\}$ or $\{4,4,4\}$ identity that is a termwise Pauli–Galois twist of the first. No such pair is known.

## Entry 7 (2026-09-19): the unit-pairing lift sandwiches $\{6,6,6,6\}$ at $n=8$

**Proposition 7.1 (Proved; round 19 route 01, Thm 3.1).** $L_n$ turns a $\mu_8$ identity at $n$ into a linear one at $n+1$ with savings $2\lceil d_j/2\rceil$. Contracting one output with $\bra0$ lowers every saving by 1 (monotonicity (M)). Hence
$$\mu_8\text{-phased }T^{\otimes7}=\textstyle\sum_{j\le4}F_j(T^{\otimes2})\ \Longrightarrow\ \{6,6,6,6\}\text{ at }n=8\ \Longrightarrow\ T^{\otimes7}=\textstyle\sum_{j\le4}F_j(T^{\otimes2}).$$
In particular $\{6,6,6,6\}$ at $n=8$ implies $\chi(T^{\otimes7})\le8$, which is open (round 19 route 03).

$L_n$ only produces even savings. The odd-containing targets $\{4,5,6,6\}$ and $\{5,5,5,6\}$ have no $L$-preimage. The even ones it can produce at $n=8$ are $\{4,6,6,6\}$ (A1, dead by $\nu$) and $\{6,6,6,6\}$. So **the lift route to the wall is exactly: find a $\mu_8$-phased rank-8 $T^{\otimes7}$ made of four $T^{\otimes2}$-images.** The rank-9 $T^{\otimes7}$ is not such a thing (entry 4: no partner pairs at all). Its natural 8-ray improvement would have to create four label pairs $\{\lambda,i/\lambda\}$ that are simultaneously $[[7,2]]$-code pairs.

## Failed-attempt log

| # | construction | target | outcome | reason |
|---|---|---|---|---|
| 1 | rational identity (all $\rho_j\in\mathbb Q(i)$) | all three, $n\le8$ | killed at $n=7$ ($\{4,5,6,6\}$, $\{5,5,5,6\}$) and $n=8$ ($\{6,6,6,6\}$) | Galois count $c_n\le\sum c_{m_j}$ fails (Cor 1.2) |
| 2 | merge two terms of QPG$^k$ | $\{7,8^7\}$ at $n=9$ | impossible | partners need equal unsigned groups; concatenated GHZ codes all differ (Lemma 2.3) |
| 3 | block-GHZ product codes (blocks of size 4, 5), incl. $S_4\times S_4$ | $\{6,6,6,6\}$ at $n=8$ | impossible; $W\ge1$ in the whole family | no empty cell (Lemma 3.1) + nullity (Thm 3.2) |
| 4 | regroup rank-9 $T^{\otimes7}$ | A2 $\{4,5,6,6\}$ at $n=7$ | impossible (for rank-matched groupings) | one ray per cell, so no Pauli partners (Entry 4) |
| 5 | four $[[8,2]]$ images, general | $\{6,6,6,6\}$ at $n=8$ | not killed | forces an extremal label configuration and $c_9=7$ (or exotic rank $\le7$) (Thm 5.2) |
| 6 | inverse gadget, product lifts | any, via local $ZZ$ check | no information | reproduces descent (Entry 6, item 1) |
| 7 | inverse gadget, QPG base with Pauli–Galois twist | $\{d,6,6,6\}$ | not found | only the trivial twist is available in $\mathrm{Sym}_5$ (Sketch) |

## Verdict

**No construction.** None of $\{4,5,6,6\}$, $\{5,5,5,6\}$, $\{6,6,6,6\}$ was built. Every natural "reverse-descent" ansatz fails for an identifiable reason (log above). Nothing here kills the patterns in general.

**New results.**
- **Proved:**
  - Cor 1.2: rational (Galois-split) identities of the three targets fail at $n=7$, and $\{6,6,6,6\}$ also fails at $n=8$. A construction at small $n$ needs non-rational coefficients.
  - Lemma 2.1: QPG's $T^{\otimes5}$ is one encoded logical qubit in each of the $X$-, $Y$- and $Z$-GHZ codes.
  - Lemma 2.2: merge criterion. Two $T$-images merge into one $T^{\otimes2}$-image iff they are Pauli–Galois partners with ratio in $\omega\mu_4$.
  - Lemma 2.3: QPG$^k$ never merges.
  - Lemma 3.1 and Thm 3.2: in any block-GHZ product-code family (blocks of size 4, 5) every cell is occupied and $W\ge1$. So the literal reverse of QPG, including $S_4\times S_4$ for $T^{\otimes8}$, cannot beat QPG.
  - Entry 4: the rank-9 $T^{\otimes7}$ is "one ray per cell" of the $(4,3)$ GHZ grid, with labels $-i$ (three rays), $i$ (three), $-1$ (one) and $1$ (two). It has no Pauli-partner pairs, so it is not A2 (for rank-matched groupings; general groupings only Sketch).
  - Lemma 5.1: $F_8(\pm1)=F_8(\pm i)=c_9$.
  - Thm 5.2: in $\{6,6,6,6\}$ at $n=8$ the label budget is exactly full. At most 2 rational terms, one $\{1,i\}$ term, one $\{-1,-i\}$ term, all pencil bounds tight, $c_9=7$, or else an exotic pencil point of rank $\le7$.
  - Lemma 6.1 and 6.2: the inverse-gadget problem made exact as coupled slice identities. Product lifts reproduce descent and carry no information.
  - Prop 7.1: $\mu_8$ rank-8 $T^{\otimes7}$ as four $T^{\otimes2}$-images $\Rightarrow\{6,6,6,6\}$ at $n=8\Rightarrow\chi(T^{\otimes7})\le8$.
- **Sketch:**
  - The QPG base admits only the trivial Pauli–Galois twist (entry 6), so lifting QPG through a local check gives nothing.
- **Heuristic:**
  - $\{6,6,6,6\}$ at $n=8$ is at least as hard as $c_9=7$. Round 17's computer search found no rank-8 $\mathrm{cat}_9$.

**Design spec left for a constructor** (the only non-dead routes I see):
- (a) Two base identities at $n-2$ coupled termwise by Pauli–Galois twists (entry 6, item 2).
- (b) The extremal label configuration (D3) for $\{6,6,6,6\}$ at $n=8$. This is a finite lookup against optimal $\mathrm{cat}_8$ decompositions.
- (c) A $\mu_8$ rank-8 $T^{\otimes7}$ built from four $[[7,2]]$ pairs.

All three require structure no known decomposition has: exotic or tightly budgeted labels, or partner pairs. Known identities have $\mu_4$ labels and no partners.

**Confidence.**
- Proved items: 85–90%. The main risks are the entry-4 coefficient bookkeeping (derived from route 12's table) and the cited $c_9\ge7$.
- That a 4-term winner exists at some $n$: under 5% (unchanged).
- That one exists at $n\le8$: under 2%.

