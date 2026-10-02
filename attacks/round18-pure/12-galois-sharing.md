# Route 12: sharing between the Galois parts ($\mathrm{cat}_n$ and $D_n$)

Round 18, 2026-09-19. Pure hand work, no computation (see `00-brief.md`).

Notation: $C_n=\mathrm{cat}_n$, $D_n$, $T^{\otimes n}=C_n+\omega D_n$, $c_n=\chi(C_n)$, $H_e,H_o$ even/odd-weight subspaces, $\Pi_\pm=\tfrac12(1\pm Z^{\otimes n})$. For a stabilizer-spanned $W\ni T^{\otimes n}$: $W\ni C_n,D_n$ (Lemma 2.1), $e=\dim(W\cap H_e)$, $o=\dim(W\cap H_o)$, $\dim W=\dim\Pi_+W+o=\dim\Pi_-W+e$.

## Plan

1. Reformulate: $\dim W<2c_n$ requires $W$ not $Z^{\otimes n}$-invariant; find the exact bookkeeping of "sharing" for arbitrary (not $J$-real) $W$ via the fibre structure of mixed terms.
2. Even $n$: try to prove $\chi(T^{\otimes n})\ge 2c_n$ at $n=8$ (Conjecture P) or reduce it to a clean statement; locate where the $n=3$ sharing mechanism fails for even $n$.
3. Constructions: glued cat spaces overlapping in stabilizer rays; test at $n=8$ ($\le8$) and $n=9$ ($\le11$).

## Log

- 2026-09-19: file created.

### 2026-09-19, entry 1: the label map and the pencil theorem

**Setup.** Take an optimal decomposition $T^{\otimes n}=\sum_{j\le r}c_js_j$ with the $s_j$ normalised to entries in $\{0,\pm1,\pm i\}$ and linearly independent. Then $c_j=a_j+\omega b_j$ with $a_j,b_j\in\mathbb Q(i)$, and $C_n=\sum_ja_js_j$, $D_n=\sum_jb_js_j$ (route 09). Every term gets a **label**
$$\lambda_j=-a_j/b_j\in\mathbb P^1(\mathbb Q(i))=\mathbb Q(i)\cup\{\infty\}.$$
Label $\infty$ ($b_j=0$) means the term is used only by $C_n$, label $0$ ($a_j=0$) only by $D_n$. Call the other labels *generic*. For $\lambda\in\mathbb Q(i)$ put $p_\lambda=C_n+\lambda D_n$ (the rational points of the pencil), $p_\infty=D_n$, and $m_\lambda=\#\{j:\lambda_j=\lambda\}$.

**Lemma 1.1 (Proved).** $p_\lambda=\sum_j(a_j+\lambda b_j)s_j$, and the coefficient of $s_j$ vanishes iff $\lambda_j=\lambda$. Hence
$$r\ \ge\ m_\lambda+\chi(p_\lambda)\qquad\text{for every }\lambda\in\mathbb P^1(\mathbb Q(i)).$$
*Proof.* $a_j+\lambda b_j=b_j(\lambda-\lambda_j)$ for $b_j\ne0$, and $=a_j\ne0$ for $b_j=0$, $\lambda\ne\infty$. So $p_\lambda$ is a combination of the $r-m_\lambda$ terms with other labels. $\square$

**Theorem 1.2 (pencil bound, Proved).** Let $R^*_n=\min_{\lambda\in\mathbb Q(i)^\times}\chi(C_n+\lambda D_n)$. Then
$$\chi(T^{\otimes n})\ \ge\ \min\big(2c_n,\ 1+R^*_n\big).$$
More precisely, an optimal decomposition with fewer than $2c_n$ terms has a generic label, and for each generic label $\lambda$ the pencil point $p_\lambda$ lies in the span of $r-m_\lambda$ of the terms.
*Proof.* If there is no generic label, every term has $a_j=0$ or $b_j=0$, so $C_n$ and $D_n$ are combinations of disjoint sets of terms, and $r\ge\chi(C_n)+\chi(D_n)=2c_n$ ($D_n=X_1S_1^\dagger C_n$). Otherwise apply Lemma 1.1 with a generic $\lambda$ and $m_\lambda\ge1$. $\square$

**Corollary 1.3 (label counting, Proved).** Summing Lemma 1.1 over the $K$ label classes that occur ($\sum m_\lambda=r$): $(K-1)r\ge\sum_{\text{classes}}\chi(p_\lambda)$. With classes $0$ and $\infty$ present ($\chi=c_n$ each) and one generic class, $r\ge c_n+\tfrac12\chi(p_\lambda)\ge\tfrac32c_n$. At $n=8$ this gives $r\ge9$. So **a decomposition of $T^{\otimes8}$ with at most $8$ terms has at least two distinct generic labels**, and each generic class has $m_\lambda\le r-\chi(p_\lambda)\le2$.

**Corollary 1.4 (the target in pencil form, Proved).** $\chi(T^{\otimes8})\le8$ implies that some $\lambda\in\mathbb Q(i)^\times$ has $\chi(C_8+\lambda D_8)\le7$. It also implies that two such points $p_\lambda,p_{\lambda'}$ ($\lambda\ne\lambda'$) lie in 7-dimensional subspaces of $W$ that overlap in $6$ dimensions.

**The pencil is the set of contractions of $\mathrm{cat}_{n+1}$ (Proved).** On a new qubit $0$ we have $\mathrm{cat}_{n+1}=\ket0C_n+i\ket1D_n$. (If the rest has weight $w'$ odd, $i^{(w'+1)/2}=i\cdot i^{(w'-1)/2}$.) So $(\bra0+c\bra1)_0\,\mathrm{cat}_{n+1}=C_n+ic\,D_n$, and in particular $\bra T_0\,\mathrm{cat}_{n+1}=C_n+i\bar\omega D_n=T^{\otimes n}$. The six stabilizer bras give six rational pencil points:
- $\bra0,\bra1$ give $C_n$ and $D_n$ (labels $0,\infty$);
- $\bra\pm$ and $\bra{\pm i}$ give $p_\lambda$ with $\lambda\in\mu_4$; for example $p_i=C_n+iD_n=\sum_xi^{\lceil\lvert x\rvert/2\rceil}\ket x$, which is route 04's "round up" state.

Hence $\chi(p_\lambda)\le c_{n+1}$ for $\lambda\in\mu_4$. The symmetries of the $T$ ray act on labels by $\lambda\mapsto-\lambda$ ($Z^{\otimes n}$), $\lambda\mapsto i/\lambda$ ($G=X_1S_1^\dagger$) and $\lambda\mapsto i\bar\lambda$ ($K$). The orbits include $\{0,\infty\}$ and $\mu_4$ (the $Z$-bras and the $X/Y$-bras), so $\chi(p_\lambda)$ is constant on $\mu_4$.

**The parity phenomenon explained (Proved, given the known values).** Pairing $c_{2j-1}=c_{2j}$ holds for $j\le4$. So for **odd** $n$ all six stabilizer points of the pencil have rank $\le c_{n+1}=c_n$: the pencil has six cheapest points. For **even** $n$ only $C_n,D_n$ are known to be that cheap, because the $\mu_4$ points cost up to $c_{n+1}>c_n$. At $n=3$ the optimal decomposition uses exactly this: its labels (entry 2 below) are in $\mu_4$.

**Reformulation (Proved).** $W\ni C_n,D_n$ iff $\mathrm{cat}_{n+1}\in\mathbb C^2\otimes W$. So
$$\chi(T^{\otimes n})=\min\Big\{r:\ \mathrm{cat}_{n+1}=\sum_{j\le r}\varphi_j\otimes s_j,\ \varphi_j\in\mathbb C^2,\ s_j\ \text{stabilizer}\Big\},$$
the least number of terms that are *product across qubit 0* (with arbitrary one-qubit factor). Here $\varphi_j\propto a_j\ket0+ib_j\ket1$, i.e. $\varphi_j\perp$ the bra that produces $p_{\lambda_j}$. Terms with $\varphi_j$ a stabilizer state (label in $\{0,\infty\}\cup\mu_4$) are stabilizer states; each other term has rank $\le2$. Hence:

**Corollary 1.5 (Proved).** $c_{n+1}\le\chi(T^{\otimes n})+g$, where $g$ is the number of terms with label outside $\{0,\infty\}\cup\mu_4$. In particular a decomposition of $T^{\otimes8}$ with $r$ terms, all labels stabilizer points, gives a decomposition of $\mathrm{cat}_9$ with $r$ terms, all product across one qubit. The target $\chi(T^{\otimes8})\le8$ therefore needs **either an exotic label or $\chi(\mathrm{cat}_9)\le8$ realised by one-qubit-product terms.**

**Also (Proved).** $\chi(T^{\otimes n})\le2\chi(p_\lambda)$ for every $\lambda\in\mathbb Q(i)^\times$, since $p_\lambda$ and $Z^{\otimes n}p_\lambda=p_{-\lambda}$ span the pencil. So $\tfrac12\chi(T^{\otimes n})\le R^*_n\le\chi(T^{\otimes n})-1$ whenever $\chi(T^{\otimes n})<2c_n$.

### 2026-09-19, entry 2: labels of the known sharing decompositions

**$n=3$ (Proved, checked by hand).** For route 21's decomposition $T^{\otimes3}=-\tfrac i2(1+\omega)s_1+\tfrac i2(1-\omega)s_2+(1+i\omega)s_3$:

| term | $a_j$ | $b_j$ | $\lambda_j$ | $\varphi_j\propto a_j\ket0+ib_j\ket1$ |
|---|---|---|---|---|
| $s_1$ | $-\tfrac i2$ | $-\tfrac i2$ | $-1$ | $\ket0+i\ket1$ |
| $s_2$ | $\tfrac i2$ | $-\tfrac i2$ | $1$ | $\ket0-i\ket1$ |
| $s_3$ | $1$ | $i$ | $i$ | $\ket0-\ket1$ |

So the labels are three of the four $\mu_4$ points, and
$$\mathrm{cat}_4=-\tfrac i2(\ket0+i\ket1)\otimes s_1+\tfrac i2(\ket0-i\ket1)\otimes s_2+(\ket0-\ket1)\otimes s_3 .$$
This is a 3-term decomposition of $\mathrm{cat}_4$ into stabilizer states that are all **products across qubit 0**. I checked it at $0000$ ($-\tfrac i2+\tfrac i2+1=1$), at $1000$ ($\tfrac12+\tfrac12-1=0$), at $0110$ ($\tfrac i2+\tfrac i2=i$) and at $1111$ ($-\tfrac i2+\tfrac i2-1=-1$). All other points follow by symmetry of $s_1,s_2,s_3$. The two pencil points $p_{\pm1}=C_3\pm D_3$ and $p_i$ used here all have rank $2=c_3=c_4$.

**$n=7$ (Proved).** The glued decomposition has terms $\mathrm{gl}(s_k\otimes\sigma_j)$ with coefficients $d_k\kappa_j$, where $\kappa_j\in\mathbb Q(i)$ and gluing is $\mathbb Q(i)$-linear and maps $(C_3,D_3)\mapsto(C_7,D_7)$ times the same scalar. So each glued term inherits the label of $s_k$: the labels are again in $\mu_4$, each with multiplicity $3$. **All known sharing is $\mu_4$-labelled**, i.e. it comes from decompositions of $\mathrm{cat}_{n+1}$ into stabilizer states that are products across one qubit, with $X$- or $Y$-basis factors on that qubit.

**Six-bra bound for stabilizer-labelled decompositions (Proved).** Suppose every label is one of the six stabilizer points. Then each term $\varphi_j\otimes s_j$ is killed by exactly one of the six stabilizer bras on qubit 0, namely the one orthogonal to $\varphi_j$. Applying all six bras (Lemma 1.1) and summing, with $c'_n:=\chi(p_\lambda)$ for $\lambda\in\mu_4$:
$$5r\ \ge\ 2c_n+4c'_n,\qquad r\ge c_{n+1}.$$
At $n=8$ ($c_8=6$, $6\le c'_8\le c_9\le9$) this gives $r\ge8,8,9,10$ for $c'_8=6,7,8,9$.

**Corollary 2.1 (Proved).** A decomposition of $T^{\otimes8}$ with $\le8$ terms needs either a label outside the six stabilizer points, or $c'_8=\chi(C_8+iD_8)\le7$ together with $c_9\le8$. In the second case, $r=8$ with $c'_8=7$ forces the label multiplicities to be exactly $m_0=m_\infty=2$ and $m_\lambda=1$ for each $\lambda\in\mu_4$ (from $m_\lambda\le r-\chi(p_\lambda)$).

### 2026-09-19, entry 3: $R^*_4=3$ by hand, hence a hand proof of $\chi(T^{\otimes4})=4$

**Theorem 3.1 (Proved).** For every $\lambda\in\mathbb Q(i)^\times$, $\chi(C_4+\lambda D_4)\ge3$. Hence $R^*_4=3=c_5$, and Theorem 1.2 gives $\chi(T^{\otimes4})\ge\min(2c_4,1+R^*_4)=4$. Previously this was known only by the computer enumeration in the note.

$p_\lambda:=C_4+\lambda D_4$ is symmetric with weight profile $f=(1,\lambda,i,i\lambda,-1)$ for $w=0..4$. Suppose $p_\lambda=As_1+Bs_2$ with stabilizer $s_j$.

*Step 1: no term has a $Z$-type stabilizer of weight $1$, $2$ or $4$.* If $\pm Z_S\in\mathcal G_1$, then one of $\Pi_{Z_S=\pm}$ kills $s_1$. The corresponding projection of $p_\lambda$ is then $B$ times a stabilizer state, or $0$. Both projections are nonzero non-stabilizer vectors:
- $S=[4]$: they are $C_4$ and $\lambda D_4$. $C_4$ is not a stabilizer state, since on the plane $\{0000,1100,1010,0110\}$ of its support $f(a)f(a+u+v)/f(a+u)f(a+v)=1\cdot i/i^2=-i\ne\pm1$. And $D_4=G_1C_4$.
- $S=\{1\}$: $\bra0_1p_\lambda$ has profile $(1,\lambda,i,i\lambda)$ and $\bra1_1p_\lambda$ has profile $(\lambda,i,i\lambda,-1)$. For a full-support stabilizer function $g$, $g(0)g(e_1+e_2)/g(e_1)g(e_2)=\pm1$. Here this ratio is $i/\lambda^2$ for the first vector and $i\lambda\cdot\lambda/i^2=-i\lambda^2$ for the second. Both would need $\lambda^2=\pm i$, which is impossible in $\mathbb Q(i)$.
- $S=\{1,2\}$: from $C_n=C_2\otimes C_{n-2}+i\Psi^+\otimes D_{n-2}$ and $D_n=C_2\otimes D_{n-2}+\Psi^+\otimes C_{n-2}$ (checked on the four values of the first two bits) we get $p^{(n)}_\lambda=C_2\otimes p^{(n-2)}_\lambda+\lambda\Psi^+\otimes p^{(n-2)}_{i/\lambda}$. The two projections are $C_2\otimes p^{(2)}_\lambda$ and $\lambda\Psi^+\otimes p^{(2)}_{i/\lambda}$. Here $p^{(2)}_\mu$ has profile $(1,\mu,i)$, and it is a stabilizer state iff $i/\mu^2=\pm1$, which never holds.

*Step 2: both terms have full support.* The $Z$-part of $\mathcal G_j$ is $\{\pm Z^v:v\in L_j\}$ with every nonzero $v\in L_j$ of weight $3$. Two distinct weight-3 vectors sum to weight $2$, so $\dim L_j\le1$ and $\lvert\mathrm{supp}\,s_j\rvert\in\{8,16\}$. Suppose $\mathrm{supp}\,s_2=\{v\cdot x=c\}$ with $v=1110$ (by symmetry). Then $\Pi_+s_2$ lives on $E\cap\{x_4=c\}$, so $C_4=A\,\Pi_+s_1$ on the plane $P=E\cap\{x_4=1-c\}$, and $C_4\vert_P$ would be stabilizer-type. For $c=1$, $P=\{0000,1100,1010,0110\}$ gives ratio $-i$. For $c=0$, $P=\{1001,0101,0011,1111\}$ gives $i\cdot(-1)/i^2=i$. Both fail. So $s_j=i^{k_j(x)}$ up to scalars (absorbed into $A,B$), with $k_j=\ell_j\cdot x+2q_j(x)+\mathrm{const}$ (0/1 lifts, $q_j$ quadratic).

*Step 3: the ratio is a sign pattern.* Put $d=k_2-k_1$, again a stabilizer phase. On $E$, $\lvert A+Bi^{d}\rvert=\lvert C_4\rvert=1$. Two distinct circles meet in at most 2 points, so $d\vert_E$ takes exactly two values $m_0,m_1$ ($A\ne0$; one value would make $C_4$ stabilizer). Write $v_k=A+Bi^{m_k}$. Then $C_4=i^{k_1}v_{g}$ with $g=[d=m_1]$, and $v_k\in\mu_4$ because $C_4$ and $i^{k_1}$ are $\mu_4$-valued.
- If $m_1-m_0$ is odd, then $g\equiv d-m_0\pmod2$ is affine. Then $(v_1/v_0)^g$ is a stabilizer phase and $C_4$ would be stabilizer.
- So $m_1=m_0+2$, $v_1=\varepsilon iv_0$ with $\varepsilon=\pm1$ ($v_1=-v_0$ forces $A=0$). Hence $A=v_0\tfrac{1+\varepsilon i}2$ and $B':=Bi^{m_0}=v_0\tfrac{1-\varepsilon i}2$.
- On the odd set $O$, $A+B'i^{j}$ equals $v_0$, $\varepsilon iv_0$, $0$ or $\sqrt2$ times a unit, for the four classes of $j=d-m_0$. $\lambda D_4$ has constant nonzero modulus on $O$. A single $\sqrt2$-class value would make $D_4$ a restricted stabilizer function. So $d\vert_O\in\{m_0,m_0+2\}$ as well.

Therefore $i^{d-m_0}=(-1)^{G}$ on all of $\mathbb F_2^4$ with $G$ a Boolean quadratic, and
$$p_\lambda=v_0\,i^{\,k_1+\varepsilon\tilde G},$$
where $\tilde G$ is the 0/1 lift. In particular $\lambda\in\mu_4$, say $\lambda=i^a$.

*Step 4: the quartic obstruction.* Every $F:\mathbb F_2^4\to\mathbb Z_4$ has a unique multilinear expansion (Moebius inversion is integral). The phase of $p_\lambda$ is $\pi(w)=\lfloor w/2\rfloor+a(w\bmod2)$, with values $0,a,1,1+a,2$. Newton's series $\pi=\sum_j\Delta^j\pi(0)\,e_j(x)$ has $x_1x_2x_3x_4$-coefficient $\Delta^4\pi(0)=2-4(1+a)+6-4a=4-8a\equiv0$. A stabilizer phase $k_1$ has no monomials of degree $\ge3$ mod 4. Mod 2, $G\equiv\pi-k_1\equiv e_2+(\text{affine})$, so $G=c\oplus\bigoplus_{i\in S}x_i\oplus\bigoplus_{i<j}x_ix_j$. Using $\bigoplus b_k=\sum b_k-2\sum_{k<l}b_kb_l\pmod4$, the quartic coefficient of $\tilde G$ is $\pm2\times\#\{\text{pairs of disjoint edges of }K_4\}=\pm6\equiv2\pmod4$. So $k_1+\varepsilon\tilde G$ has quartic coefficient $2\ne0$. Contradiction. $\square$

($R^*_4\le3$ because $p_{\pm1},p_{\pm i}$ are contractions of $\mathrm{cat}_5$, which has rank 3.)

**Remarks.**
1. The obstruction is the **quartic** monomial, the same $e_4$ that separates $\omega^{w}$ from stabilizer phases (brief: $w_2=e_4\bmod2$). The rank-2 hypothesis forces the whole phase into "stabilizer $+$ one Boolean quadratic", and a Boolean quadratic that is $e_2$ mod 2 carries a quartic defect $2e_4$ that nothing in the target cancels. At $n=3$ the same computation has no quartic monomial, which is why $p_\lambda^{(3)}$ is cheap.
2. So the even case $n=4$ has **no cheap generic pencil point** ($R^*_4=c_5=3>c_4$), and the pencil theorem is sharp there: $\chi(T^{\otimes4})=\min(4,4)$. This supports the conjecture $c'_{n}=c_{n+1}$ for even $n$ (Conjecture 3.2 below).

**Conjecture 3.2.** For even $n$, $R^*_n=c_{n+1}$. Evidence: $n=2$ ($R^*_2=2=c_3$, since $p^{(2)}_\lambda$ is never stabilizer) and $n=4$ (Theorem 3.1). If it holds at $n=8$, the pencil theorem gives $\chi(T^{\otimes8})\ge1+c_9\ge8$, and the target $8$ survives only if $c_9=7$.

### 2026-09-19, entry 4: what this says about overlapping cat spaces, and about $n=8,9$

**Overlap constructions in label language (Proved).** Let $W=V_1+V_2$ with $V_1\ni p_\lambda$ and $V_2\ni p_{\lambda'}$ decomposition spaces of two rational pencil points. Then $W\supseteq$ pencil, and $\chi(T^{\otimes n})\le\dim V_1+\dim V_2-\dim(V_1\cap V_2)$. With $\lambda,\lambda'=0,\infty$ ($V_C,V_D$ optimal, dimension $c_n$):
- $\Pi_+$ is injective on $V_C$ ($\dim\Pi_+V_C\ge c_n=\dim V_C$), and $\Pi_-$ is injective on $V_D$.
- If $V_C$ is even-supported, then $V_C\cap V_D\subseteq V_D\cap H_e=\ker(\Pi_-\vert_{V_D})=0$.

So overlap needs *mixed* optimal cat spaces, i.e. optimal $\mathrm{cat}_n$ decompositions $C_n=\sum\delta_j(t_j+u_j)$ whose odd parts cancel ($\sum\delta_ju_j=0$). Every glued space built from the known optimal pieces is even-supported, since $E_m,K_m,\ket{0^m}-i\ket{1^m}$ are. So **gluing optimal pieces never produces $C/D$ overlap**, and the only sharing in glued spaces is label inheritance from $n=3$ (entry 2). Gluing multiplies each label's multiplicity by $c_b$ and creates no new labels. That is the label form of route 24's "gluing multiplies the defect".

**Where a sub-QPG $T^{\otimes8}$ would have to come from (summary, all Proved).** A decomposition with $r\le8$ terms needs:
1. at least two distinct generic labels (Cor. 1.3), each of multiplicity $\le2$;
2. a rational pencil point $C_8+\lambda D_8$, $\lambda\in\mathbb Q(i)^\times$, of rank $\le7$ (Cor. 1.4);
3. if all labels are stabilizer points: $c'_8=\chi(C_8+iD_8)\le7$ and $c_9\le8$, and a decomposition of $\mathrm{cat}_9$ into $8$ stabilizer states that are all products across one qubit (Cor. 1.5, 2.1);
4. otherwise, a term whose qubit-0 factor $\varphi_j$ is a non-stabilizer state with rational ratio (an "exotic label"). No known decomposition of anything has this.

Under Conjecture 3.2 ($R^*_8=c_9$), items 2 and 3 become the single condition $c_9=7$. The target $\chi(T^{\otimes8})\le8$ is then **at least as hard as** $\chi(\mathrm{cat}_9)=7$ realised by one-qubit-product terms, one below the glued $9$ in a much more rigid form. Since $\chi(\mathrm{cat}_{10})\le8$ is the standing cat target, the two targets are now of comparable strength. I see no mechanism for either.

**$n=9$ (target $\le11$, Proved bounds).** For odd $n$ the pencil theorem is empty ($1+R^*_9\le1+c_{10}$ is below the target). For $\mu_4$-labelled decompositions the six-bra bound gives $5r\ge2c_9+4c'_9\ge6c_9$, so $r\ge9$, and $r\ge11$ if $c_9=c'_9=9$. So if $c_9=9$ (glued value exact), a $\le11$ decomposition of $T^{\otimes9}$ must use exotic labels or sit exactly on the boundary $r=11$ with multiplicities $m_0=m_\infty=2$, $m_{\mu_4}=\{2,2,2,1\}$ or similar.

**A lower-bound attempt at $n=8$ that fails, for the record.** $\chi(T^{\otimes8})\ge8$ would follow from $R^*_8\ge7$. The equality case $\chi(p_\lambda)=c_8=6$ forces optimal $C_8$ and $D_8$ decompositions with the same coefficients and Pauli-twisted terms. The rank-2 argument of Theorem 3.1 needed full supports and a two-valued ratio $d$, and neither is available at rank 6. Theorem-L-type projections give only $\chi(p^{(8)}_\lambda)\ge1+R^*_6$, and $R^*_6\ge c_6=3$ is all that is known. So I could not prove $\chi(T^{\otimes8})\ge8$.

## Verdict

**Best outcome (Proved, 90%):** a hand proof of $\chi(T^{\otimes4})=4$. It rests on a new general lower bound, the **pencil theorem**:
$$\chi(T^{\otimes n})\ \ge\ \min\Big(2c_n,\ 1+\min_{\lambda\in\mathbb Q(i)^\times}\chi(\mathrm{cat}_n+\lambda D_n)\Big),$$
together with a quartic-monomial obstruction showing $\chi(\mathrm{cat}_4+\lambda D_4)\ge3$ for every rational $\lambda$.

**Mechanism (Proved, 95%):**
- Each term of an optimal decomposition carries a label $\lambda_j=-a_j/b_j\in\mathbb P^1(\mathbb Q(i))$, and $r\ge m_\lambda+\chi(\mathrm{cat}_n+\lambda D_n)$ for every $\lambda$.
- The rational pencil points are exactly the contractions of $\mathrm{cat}_{n+1}$ on one qubit.
- $\chi(T^{\otimes n})$ equals the least number of one-qubit-product terms $\varphi_j\otimes s_j$ summing to $\mathrm{cat}_{n+1}$.
- All known sharing ($n=3$, both routes to $n=7$) is $\mu_4$-labelled. The $n=3$ case is $\mathrm{cat}_4$ as three product stabilizer states.
- The odd/even asymmetry is pairing: at odd $n$ the four $\mu_4$ points cost $c_{n+1}=c_n$; at even $n$ they cost more ($n=2,4$ proved).

**Reductions (Proved):**
- $\chi(T^{\otimes8})\le8$ needs two distinct generic labels and a rational pencil point of rank $\le7$.
- With stabilizer labels it also needs $c_9\le8$ and $c'_8\le7$.
- Under Conjecture 3.2 ($R^*_n=c_{n+1}$ for even $n$) it needs $c_9=7$.
- Conjecture 3.2 would also give $\chi(T^{\otimes n})\ge\min(2c_n,1+c_{n+1})$, which matches $n=2,4,6$ exactly.

**No construction** was found. Conjecture P at $n=8$ is not proved, and this method caps at $\chi(T^{\otimes8})\ge1+R^*_8\le10$. Exponent: unchanged, confidence under 3% that this route beats $0.3963$.

**Small computations that would settle things:**
- (i) $c'_8=\chi(C_8+iD_8)$ at $D=256$ (if $\ge8$, stabilizer-labelled $T^{\otimes8}$ decompositions need $\ge9$ terms);
- (ii) $R^*_6$, i.e. $\chi(C_6+\lambda D_6)$ for $\lambda\in\mu_4$ and a few exotic $\lambda$ (tests Conjecture 3.2: predicted $6$);
- (iii) $c_9$.
