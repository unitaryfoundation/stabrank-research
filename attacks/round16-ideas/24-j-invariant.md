# Route 24: $J$-invariant cat spaces and the odd-$n$ joint rank

Started 2026-09-19. Pure hand work, no computation (see `00-brief.md`).

Notation as in route 21: $C_n=\mathrm{cat}_n=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$, $D_n=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert-1)/2}\ket x$, $T^{\otimes n}=C_n+\omega D_n$, $J=X^{\otimes n}\circ\mathrm{conj}$, $c_n=\chi(\mathrm{cat}_n)$, $\chi_J(v)$ = least dimension of a $J$-invariant stabilizer-spanned space containing $v$.

## Plan

1. Anatomy of the recursion decomposition of $T^{\otimes7}$ ($T^{\otimes3}$ glued to $\mathrm{cat}_6$) as a $J$-invariant space: the 6-dim cat space $A$, the 3 extra dimensions, Lemma R bookkeeping.
2. General mechanism: $J$-defect of glued cat spaces $\bra{\mathrm{cat}_2}(A_a\otimes A_b)$; compute for $\mathrm{cat}_9$ ($A_6\otimes A_5$) and $\mathrm{cat}_{11}$.
3. Construct, or prove the defect too large for the target $\chi(T^{\otimes9})\le11$.

## Log

- 2026-09-19: file created.

### 2026-09-19, entry 1: the twisted-conjugate criterion (Proved)

**Proposition 1.** Let $n$ be odd. A *$J$-real term* is $s=t+\lambda Jt$ where $t$ is a $\mu_4$-normalised stabilizer vector with even support and $\lambda\in\mu_4$. Every such $s$ is a stabilizer state, and (route 21, Lemma J2) every $J$-real stabilizer state has this form. For $J$-real terms $s_j=t_j+\bar\varepsilon_jJt_j$ ($\varepsilon_j\in\mu_4$) and $\delta\in\mathbb C^r$,
$$\sum_j\delta_js_j=\Big(\sum_j\delta_jt_j\Big)+J\Big(\sum_j\varepsilon_j\bar\delta_jt_j\Big).$$
Hence $\mathrm{span}(s_j)\ni T^{\otimes n}$ **iff** there is $\delta$ with
$$(\ast)\qquad \sum_j\delta_jt_j=C_n,\qquad \sum_j\varepsilon_j\bar\delta_jt_j=0 .$$
*Proof.* $J$ is antilinear, so $J(\delta\bar\varepsilon Jt)=\bar\delta\varepsilon t$. That gives the displayed identity. Under $(\ast)$, $C_n\in W$. $W$ is $J$-invariant, so $JC_n\propto D_n\in W$ and $T^{\otimes n}=C_n+\omega D_n\in W$. Conversely, $T^{\otimes n}\in W$ gives $C_n\in W$ by rationality (route 09, Lemma 1). Write $C_n=\sum\delta_js_j$; then the odd part is $J(\sum\varepsilon_j\bar\delta_jt_j)=0$.
*Stabilizer property.* $Jt=X^{\otimes n}\bar t$ and $\bar t=\mu Z^bt$ ($i^{-\ell}=i^{\ell}(-1)^{\ell}$), so $Jt=Qt$ with $Q=\mu X^{\otimes n}Z^b$ and $Q^2=\pm1$. Then $1+\lambda Q$ is proportional to a Pauli projector ($Q^2=1$, $\lambda=\pm1$) or to a Clifford $e^{\pm i\pi Q'/4}$ ($Q'=Q$ or $iQ$ Hermitian). Also $t,Qt$ have disjoint supports (even and odd), so $s\neq0$. $\lambda\notin\mu_4$ is impossible, because stabilizer amplitudes are unimodular multiples of $\mu_4$. $\square$

Equivalent forms: $C_n\in\tau_\varepsilon(\Gamma)$ with $\Gamma=\{\gamma:\sum\gamma_jt_j=0\}$ and $\tau_\varepsilon(\gamma)=\sum\varepsilon_j\bar\gamma_jt_j$ (substitute $\gamma_j=\varepsilon_j\bar\delta_j$). So $\dim(W\cap H_e)=\dim\tau_\varepsilon(\Gamma)\le\dim\Gamma$. Counting gives $r=a+\rho+d$ (route 21 Lemma R), where $a=\dim\mathrm{span}(t_j)$ and $\rho+d=\dim\Gamma$ (a ray used twice counts as a relation). This yields **$r\ge a+1$, with equality iff a single relation $\gamma$ has twist $\tau_\varepsilon(\gamma)\propto C_n$.**

*Check, $n=3$.* $t=(K_3,E_3,\ket{000})$ in weight coordinates $(f(0),f(2))$: $(1,-1),(1,1),(1,0)$. $\varepsilon=(i,-i,1)$, $\delta=(-\tfrac i2,\tfrac i2,1)$. First equation: $(-\tfrac i2+\tfrac i2+1,\ \tfrac i2+\tfrac i2)=(1,i)=C_3$. Second: $\varepsilon_j\bar\delta_j=(i\cdot\tfrac i2,\ -i\cdot(-\tfrac i2),\ 1)=(-\tfrac12,-\tfrac12,1)$, and $-\tfrac12K_3-\tfrac12E_3+\ket{000}$ has coordinates $(-\tfrac12-\tfrac12+1,\ \tfrac12-\tfrac12)=0$. Also $\lambda_1=\bar\varepsilon_1=-i$ agrees with $s_1=(1,i,-1,-i)$: its odd part is $(0,i,0,-i)=-i\,JK_3$, where $JK_3=(0,-1,0,1)$.

### 2026-09-19, entry 2: anatomy of the recursion decomposition of $T^{\otimes7}$ (Proved)

Notation: $\mathrm{gl}(u\otimes v)=\bra{\mathrm{cat}_2}_{(3,1')}(u\otimes v)$ contracts the last qubit of a 3-qubit $u$ with the first qubit of a 6-qubit $v$. Put $A_3=\mathrm{span}(E_3,K_3)$ (three rays $E_3,K_3,\ket{000}$), $W_3=\mathrm{span}(s_1,s_2,s_3)$ (entry 1) and $A_6=\mathrm{span}(E_6,K_6,G_6)$ with $G_6=\ket{0^6}-i\ket{1^6}$.

**(a) Gluing a $T$ qubit into a cat.** $\mathrm{gl}(T\otimes\mathrm{cat}_k)$: the contracted bit $a$ contributes $\omega^a(-i)^a=\bar\omega^a$, and the remaining $y$ has parity $a$. So the amplitude is $i^{\lvert y\rvert/2}=\omega^{\lvert y\rvert}$ for $a=0$ and $\bar\omega\,i^{(\lvert y\rvert+1)/2}=\omega^{\lvert y\rvert}$ for $a=1$: the result is $T^{\otimes(k-1)}$. Hence $\mathrm{gl}(T^{\otimes3}\otimes\mathrm{cat}_6)=T^{\otimes7}$ and $\mathrm{gl}(C_3\otimes\mathrm{cat}_6)=C_7$ (the even $\mathrm{cat}_6$ preserves parity).

**(b) Injectivity.** Write $v=\ket0v_0+\ket1v_1$. Then $\mathrm{gl}(u\otimes v)=u_0\otimes v_0-iu_1\otimes v_1$, where $u_0,u_1$ are the slices of $u$ on its last qubit. On $A_6$ the maps $v\mapsto v_0$ (images $E_5,K_5,\ket{0^5}$) and $v\mapsto v_1$ (images $O_5$, the odd $K$-type vector, $-i\ket{1^5}$) are injective, and their images lie in $H_e$ and $H_o$ respectively. So $\mathrm{gl}$ is injective on $U\otimes A_6$ for every $U$. Consequences:
- $A_7:=\mathrm{gl}(A_3\otimes A_6)$ has dimension $6$ (so it is an optimal $\mathrm{cat}_7$ space, since $c_7=6$).
- $W_7:=\mathrm{gl}(W_3\otimes A_6)$ has dimension exactly $9$.

**(c) Rays, relations, defect.** The 9 rays $t_{kj}=\mathrm{gl}(t_k\otimes\sigma_j)$ with $t_k\in\{K_3,E_3,\ket{000}\}$ and $\sigma_j\in\{E_6,K_6,G_6\}$ span $A_7$ and satisfy exactly the $\rho=3$ relations $\mathrm{gl}\big((K_3+E_3-2\ket{000})\otimes\sigma_j\big)=0$. So the 6-dimensional cat space is spanned by the rays with $t_k\in\{E_3,K_3\}$. The **three extra states** are the rays with $t_k=\ket{000}$:
$$\mathrm{gl}(\ket{000}\otimes\sigma_j)=\ket{00}\otimes(\sigma_j)_0\in\{\ket{00}E_5,\ \ket{00}K_5,\ \ket{0^7}\}.$$
Each of them closes the $n=3$ relation in one $\sigma_j$-channel. Gluing is $J$-covariant (route 21), so $W_7$ is $J$-invariant, with $W_7\cap H_e=\mathrm{gl}(\langle C_3\rangle\otimes A_6)$ of dimension $e=3$. The count is $9=a+e=6+3$ and $\rho=3$, $d=0$ in Lemma R. The twisted-relation map $\tau$ of entry 1 sends the 3-dimensional $\Gamma=\langle\gamma_3\rangle\otimes A_6$ onto $\mathrm{gl}(C_3\otimes A_6)\ni C_7$. Only the line $\mathrm{gl}(C_3\otimes\mathrm{cat}_6)$ is used; **the other 2 dimensions of $e$ are waste imposed by the tensor structure**. A rank-7 $T^{\otimes7}$ would need $e=1$: a single relation in the $\mathrm{cat}_6$ direction only (route 09 Prop. 5).

**(d) Why $9$ is forced for this space.** Every vector of $A_7$ is invariant under $S_5$ on the five free $\mathrm{cat}_6$ qubits, and so are the $J$-real terms built on it ($J$ commutes with permutations). By Theorem 4 below, every such decomposition has $\ge3\chi(T^{\otimes3})=9$ terms. So the $J$-defect of $A_7$ is exactly $3$.

### 2026-09-19, entry 3: the 4-block theorem for $T^{\otimes n}$ (Proved)

This is route 23's Theorem Y4 with $T$ as the target instead of $\mathrm{cat}$.

**Theorem 4.** Let $n\ge5$ and let $B$ be a set of $4$ qubits. Take the GHZ-difference bras on $B$: $F_Z=\bra{1111}-\bra{0000}$, $F_X=\bra{-}^{\otimes4}-\bra{+}^{\otimes4}$, $F_Y=\bra{-i}^{\otimes4}-\bra{+i}^{\otimes4}$. Then for every decomposition $T^{\otimes n}=\sum_kc_kw_k$ into stabilizer states,
$$\sum_k n_B(w_k)\ \ge\ 3\,\chi(T^{\otimes(n-4)}),\qquad n_B(w)=\#\{P:(F_P)_Bw\ne0\}.$$
If every term is $S_B$-symmetric (possibly after applying to the whole decomposition a local Clifford $U$ with $UT^{\otimes n}\propto T^{\otimes n}$), then $r\ge3\chi(T^{\otimes(n-4)})$.

*Proof.* Each $F_P$ is a stabilizer bra, so $\chi\big((F_P)_BT^{\otimes n}\big)\le\#\{k:(F_P)_Bw_k\ne0\}$. The three values of $(F_P)_BT^{\otimes n}$:
- $\bra{0000}T^{\otimes4}=1$ and $\bra{1111}T^{\otimes4}=\omega^4=-1$, so $F_ZT^{\otimes n}=-2\,T^{\otimes(n-4)}$.
- $\langle\pm\vert T\rangle\propto1\pm\omega$, and $(1-\omega)^4-(1+\omega)^4=-8(\omega+\omega^3)=-8i\sqrt2\ne0$.
- $\langle\pm i\vert T\rangle\propto1\mp i\omega$, and $(1+i\omega)^4-(1-i\omega)^4=8i(\omega-\omega^3)=8i\sqrt2\ne0$.

So each image is a nonzero multiple of $T^{\otimes(n-4)}$, and summing over $P$ gives the inequality.
Symmetric case: an $S_B$-symmetric stabilizer state lies in $\mathrm{Rep}_P(B)\otimes\mathbb C^{2^{n-4}}$ for a single $P$ (route 23, 3.1). Also $F_{P'}$ kills $\mathrm{Rep}_P(4)$ for $P'\ne P$ (route 23, 3.2). I re-checked this by hand. $F_Z$ on $\ket{\pm}^{\otimes4}$ gives $\tfrac14-\tfrac14=0$, and on $\ket{\pm i}^{\otimes4}$ it gives $\tfrac{(\pm i)^4-1}{4}=0$. $F_X$ on $\ket{0^4}$ and $\ket{1^4}$ gives $0$, and on $\ket{+i}^{\otimes4}$ it gives $\big(\tfrac{1-i}2\big)^4-\big(\tfrac{1+i}2\big)^4=-\tfrac14+\tfrac14=0$. So $n_B\le1$ for every term. A $T$-fixing $U$ (products of $G_q=X_qS_q^\dagger$) maps the decomposition to one of $T^{\otimes n}$ with the same number of terms. $\square$

**Corollary 4.1 (T-version of route 23 Thm M, Proved).** The same bound $r\ge3\chi(T^{\otimes(n-4)})$ holds if every term is symmetric on $B_1$ or on $B_2$, for intersecting blocks $B_1,B_2$ of size $\ge4$. The proof is route 23's verbatim. The only input is that $T^{\otimes n}$ is fully symmetric.

**Corollary 4.2 (4-block symmetry never produces the first sub-QPG value; Proved).** Let $n_0$ be the least $n$ with $\chi(T^{\otimes n})<3^{n/4}$, if one exists. Then no decomposition of $T^{\otimes n_0}$ with fewer than $3^{n_0/4}$ terms is termwise 4-block-symmetric, even after $T$-fixing dressing. Reason: such a decomposition has $\ge3\chi(T^{\otimes(n_0-4)})\ge3\cdot3^{(n_0-4)/4}=3^{n_0/4}$ terms. Also, **for every** 4-set $B$ it must satisfy $\sum_k(n_B(w_k)-1)\ge3^{n_0/4}-r>0$.

**Checks against the data (all consistent, and they explain the known values).**
- $n=7$: $3\chi(T^{\otimes3})=9$. Both known rank-9 decompositions are 4-block symmetric: the recursion one on 5 free $\mathrm{cat}_6$ qubits, and the annealer one ($S_4\times S_3$ after dressing qubit 2, route 12). So **both are optimal within their symmetry class**, and a rank-8 $T^{\otimes7}$ must have no 4-block symmetry.
- $n=8$: $3\chi(T^{\otimes4})=12$, which is QPG.
- $n=9$: $3\chi(T^{\otimes5})=18$, which is QPG.
- $n=6$: $3\chi(T^{\otimes2})=6$, which is exact.
- $n=5$: $3\chi(T)=6$, which is exact.

### 2026-09-19, entry 4: $J$-defects of glued spaces; $\mathrm{cat}_9$ and $\mathrm{cat}_{11}$

**Proposition 5 (gluing multiplies the defect; Proved).** Let $a$ be odd and $W_a\ni T^{\otimes a}$ be $J$-invariant with $\Pi_+W_a=A_a$ and $e_a=\dim(W_a\cap H_e)$. Let $b$ be even and $B\ni\mathrm{cat}_b$ an even-supported, stabilizer-spanned, $J_b$-invariant space. Then $W=\mathrm{gl}(W_a\otimes B)$ is $J$-invariant (gluing is $J$-covariant) and contains $T^{\otimes(a+b-2)}$ (entry 2a). Its even part is $\mathrm{gl}(A_a\otimes B)$ and $W\cap H_e\supseteq\mathrm{gl}((W_a\cap H_e)\otimes B)$. When $\mathrm{gl}$ is injective (true whenever $B$'s two slices are injective, as for $A_6$ and $A_4$),
$$\dim W=(\dim A_a+e_a)\dim B,\qquad\text{defect }e=e_a\dim B .$$
So the relative saving $\dim W/(2\dim\Pi_+W)=(a'+e_a)/(2a')$ is inherited unchanged: gluing never increases the saving. Among odd bases only $n=3$ has a saving ($3/4$). Along the recursion this is exactly the $4\ell+3$ gain of the note. Every $n$ obtainable this way has $\dim W\ge\chi(T^{\otimes a})\,c_b$. At $n=9$ all splittings give $18$: $(a,b)=(3,8)$: $3\cdot6$; $(5,6)$: $6\cdot3$; $(7,4)$: $9\cdot2$; $(1,10)$: $2\cdot9$. At $n=11$ they give $\ge27$ ($3\cdot9$, $6\cdot6$, $9\cdot3$, $\dots$).

**Proposition 6 ($J$-defect of the glued $\mathrm{cat}_9$ space; Proved).** Let $A_9=\mathrm{gl}(A_6\otimes A_5)$ with $A_5=\mathrm{span}(E_5,K_5,\ket{0^5})$, the unique optimal $\mathrm{cat}_5$ space. It is 9-dimensional (injective by entry 2b). Every $J$-invariant stabilizer-spanned $W$ with $\Pi_+W=A_9$ has $\dim W\ge18$, and $A_9\oplus JA_9$ attains this, so **the $J$-defect of $A_9$ is exactly $9$**.
*Proof.* Every vector of $A_9$ is $S_5\times S_4$-invariant (5 free $\mathrm{cat}_6$ qubits, 4 free $\mathrm{cat}_5$ qubits). So the even parts $t_j$ of all terms are symmetric. $J$ commutes with permutations, so the terms $t_j+\lambda_jJt_j$ are symmetric too. Theorem 4 gives $\ge3\chi(T^{\otimes5})=18$. (For general $W$, not termwise $J$-real, with $\Pi_+W=A_9$: $\dim W\ge\dim A_9+1$ only. I use the termwise form, which is the $J$ class.) $\square$
(Check of $\mathrm{cat}_5=\tfrac{-1+i}2E_5+\tfrac{-1-i}2K_5+2\ket{0^5}$ on weights $0,2,4$: $-1+2=1$, $\tfrac{(-1+i)-(-1-i)}2=i$, $-1$. Correct.)

**Glued $\mathrm{cat}_{11}$ spaces (Proved).** A glued space from optimal nodes is a tree of nodes $\mathrm{cat}_{m_i}$, and every leaf has $m_i-1$ free symmetric qubits. The optimal $\mathrm{cat}_{11}$-type gluings ($\{6,7\}$, $\{5,8\}$, $\{4,9\}$, $\{3,10\}$, $\{6,6,3\}$, $\{6,5,4\}$) all have dimension $18$. Each has a leaf $\mathrm{cat}_5$ or $\mathrm{cat}_6$, i.e. a 4-block, so Theorem 4 gives $\ge3\chi(T^{\otimes7})\ge21>17$. Their dimension $18$ already exceeds the target $17$ anyway.

**Which glued spaces escape Theorem 4 (Proved count).** A tree avoids 4-blocks iff every leaf is $\mathrm{cat}_3$ or $\mathrm{cat}_4$, every degree-2 node has $m\le5$, every degree-3 node has $m\le6$, and so on. Here is the best such family. Internal $\mathrm{cat}_6$ nodes have degree 3 ($3$ free qubits each) and the leaves are $\mathrm{cat}_4$. With $N$ internal nodes there are $N+2$ leaves, $n=6N+6$ and $\dim=3^N2^{N+2}$, a rate $\to\log_26/6=0.431>0.3963$. Mixing in $\mathrm{cat}_5$ (degree 2, $3$ free) gives rate $\log_23/3=0.528$ per node. So **every glued cat space without a 4-block has rate $\ge0.43$**. The saving of symmetric gluing lives exactly on the 4-blocks, and there Theorem 4 caps it at QPG. A $J$-construction beating QPG must use a cat space that is not a glued space of symmetric optimal nodes.

**Reduction for the target $\chi(T^{\otimes9})\le11$ (Proved).** A termwise $J$-real decomposition with $r\le11$ needs:
1. a $\mathrm{cat}_9$ space $A=\mathrm{span}(t_j)$ with $7\le c_9\le a\le10$;
2. at least $\rho+d=r-a\ge1$ relations, one of whose twists is $\propto C_9$ (entry 1);
3. no 4-block on which all $t_j$ are symmetric, even after $T$-fixing dressing (Theorem 4, since $18>11$), and not two intersecting ones covering all terms (Cor. 4.1);
4. for every 4-set $B$: $\sum_k(n_B(s_k)-1)\ge18-r\ge7$ (Theorem 4).

Every known cat space of dimension $\le10$ at $n=9$ is glued and violates 3.

### 2026-09-19, entry 5: 3-blocks (where the $n=3$ relation lives) and the remaining window

**Why 3-blocks are the only symmetric source of relations.** On $\mathrm{Sym}^3$ the three repetition planes $R_Z=\mathrm{span}(\delta_0,\delta_3)$, $R_X=\mathrm{span}(1,(-1)^w)$ and $R_Y=\mathrm{span}(i^w,(-i)^w)$ are pairwise complementary in $\mathbb C^4$. Their six points satisfy two relations, which by hand are $\sum_{\zeta\in\mu_4}\zeta^{w}=4\delta_0$ and $\sum_\zeta\zeta^{w-3}=4\delta_3$. One consequence is the 3-qubit form of the $\mathrm{cat}_6$ identity,
$$i^w=\tfrac{-1+i}2\cdot1+\tfrac{-1-i}2(-1)^w+2\delta_0-2i\,\delta_3\qquad(w=0..3),$$
which I checked at all four $w$. The $n=3$ relation $E_3+K_3=2\ket{000}$ is the even part of the first relation. The $T^{\otimes3}$ decomposition uses one ray from each plane: $s_1\in R_Y$, $s_2=(1,i,1,i)=\tfrac{1+i}2+\tfrac{1-i}2(-1)^w\in R_X$, $s_3\in R_Z$. On 4-blocks there is only one relation, and it yields the kill functionals of Theorem 4. On 3-blocks no pattern-killing functional exists (the complement of any one plane-pattern spans everything). The weaker bound is:

**Proposition 7 (3-block bound; Proved).** If every term is $S_B$-symmetric on a 3-set $B$, then $r\ge\tfrac32\chi(T^{\otimes(n-3)})$.
*Proof.* $f_X=\bra{++-}$ kills $R_X=\mathrm{span}(\ket{+++},\ket{---})$. Likewise $f_Z=\bra{001}$ kills $R_Z$ and $f_Y=\bra{+i,+i,-i}$ kills $R_Y$. Each $f_P$ is a stabilizer bra with $f_PT^{\otimes n}\propto T^{\otimes(n-3)}\ne0$. Each aligned term is killed by the $f_P$ of its own plane, so $r-n_P\ge\chi(T^{\otimes(n-3)})$ for each $P$, where $n_X+n_Y+n_Z=r$. Sum over $P$. $\square$
At $n=9$ this gives $\ge9$ for 3-block-symmetric decompositions, and for $S_3^3$ as well ($\chi(T^{\otimes6})=6$). The window $9\le r\le11$ stays open there. In the $J$ class, route 23's heuristic $\chi_{S_3^3}(\mathrm{cat}_9)\ge9$ would make it $10\le r\le11$.

**Summary of the landscape at $n=9$ for termwise $J$-real decompositions:**
- 4-block-symmetric (all glued spaces from optimal nodes, both $n=7$ mechanisms transplanted): $\ge18$. Proved.
- $S_3^a$-type (3-blocks only): $\ge9$. Open in $[9,11]$, heuristically $[10,11]$.
- Asymmetric: $\ge c_9+1\ge8$. Open.

No explicit $J$-invariant space of dimension $\le17$ at $n=9$ was found. I found no candidate $\mathrm{cat}_9$ space of dimension $\le10$ that is not glued.

## Small computations that would settle the open window (not run)

1. The rank of $\mathrm{cat}_9$ in the $S_3^3$ model (27 plane patterns, 3-qubit encoded stabilizer cores), and then criterion $(\ast)$ on its rays: a rank-10 or rank-11 $J$-real $T^{\otimes9}$ there?
2. The $J$-class value at $n=7$: an optimal $\mathrm{cat}_7$ space with a 7th ray whose single relation twists to $C_7$ (route 09 Prop. 5). This would give $\chi(T^{\otimes7})=7$. Theorem 4 says such a space must have no 4-block symmetry.

## Verdict

- **Anatomy of $n=7$ (Proved).** $W_7=\mathrm{gl}(W_3\otimes A_6)$ has dimension exactly $9$. The cat space $A_7=\mathrm{gl}(A_3\otimes A_6)$ is 6-dimensional and optimal. The 3 extra rays are $\ket{00}E_5$, $\ket{00}K_5$, $\ket{0^7}$, which close the $n=3$ relation $E_3+K_3=2\ket{000}$ in each $\mathrm{cat}_6$ channel. That gives $\rho=3$ and defect $e=3$, of which only one line $\mathrm{gl}(C_3\otimes\mathrm{cat}_6)$ is needed.
- **Criterion (Proved).** Termwise $J$-real terms $t_j+\bar\varepsilon_jJt_j$ span $T^{\otimes n}$ iff $C_n=\sum\delta_jt_j$ with $\sum\varepsilon_j\bar\delta_jt_j=0$.
- **Gluing multiplies the defect (Proved).** Only $n=3$ has a saving, and glued constructions at $n=9$ all give $18$, at $n=11$ $\ge27$.
- **Theorem 4 (Proved, 95%).** For every 4-set $B$, $\sum_kn_B(w_k)\ge3\chi(T^{\otimes(n-4)})$. Termwise 4-block-symmetric decompositions (even after $T$-fixing dressing) have $\ge3\chi(T^{\otimes(n-4)})$ terms. Consequences:
  - Both known rank-9 $T^{\otimes7}$ decompositions are optimal in their class.
  - The glued $\mathrm{cat}_9$ space has $J$-defect exactly $9$.
  - Every glued $\mathrm{cat}_{11}$ space needs $\ge21$ terms.
  - 4-block symmetry can never produce the first sub-QPG value.
  - Glued spaces without 4-blocks have rate $\ge0.431$.
- **Open:** 3-block ($S_3^3$) or asymmetric $\mathrm{cat}_9$ spaces of dimension $\le10$. The 3-block bound gives only $\ge9$.
- **Target $\chi(T^{\otimes9})\le11$:** not achieved. Confidence that the $J$ mechanism reaches it: about 5%. Correctness of the Proved items: 90–95%.
