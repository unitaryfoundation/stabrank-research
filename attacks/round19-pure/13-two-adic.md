# Route 13 (round 19): $\pi$-adic structure of decompositions of $T^{\otimes n}$

2026-09-19. Pure math, no computation.

Conventions: $\ket T=\ket0+\omega\ket1$ (unnormalised), $\omega=\zeta_8$, $\pi=1-\omega$, $v=v_\pi$ on $\mathbb Z[\omega]$, $v(1-i)=2$, $v(2)=4$, residue field $\mathbb F_2$. Stabilizer terms are written $\hat s=\mathbf 1_A\,i^{\ell}(-1)^q$ with entries in $\{0,\pm1,\pm i\}$.

## Plan

1. Set up the filtration: reduce $T^{\otimes n}=\sum_jc_j\hat s_j$ modulo $\pi^k$ after normalising, and describe what a stabilizer term looks like mod $\pi^k$ for $k=1,\dots,5$.
2. Define graded ranks $r_k$ and try to prove lower bounds (including superlinear ones).
3. Handle the carry problem (low-valuation coefficients cancelling), which killed the digit route in round 3 (W2) and round 16 (route 09).
4. Test on QPG's $\mathrm{cat}_6$.
5. Hensel-type lifting and obstruction theory.

Prior art: round 3 W2 (no-carry digit lemma, carry depth $\le4\log_2(rH)$), round 16 route 09 (entry 5: leading-valuation parity condition; "no rank constraint", Heuristic), paper Thm `magicoverlap`.

## Entry 1 (2026-09-19): the right definition, and duality

**Local arithmetic (Proved, standard).** $\mathbb Z_2[\omega]$ is a DVR with uniformizer $\pi$, residue field $\mathbb F_2$, and $\pi^4=2\cdot u$ with $u\equiv1\pmod\pi$ (from $(1-\pi)^4=-1$). Hence $\mathbb Z_2[\omega]/(2)=\mathbb F_2[t]/(t^4)$ with $t=\bar\pi$: **modulo $\pi^4$ everything happens in characteristic 2.** In this ring $\omega\equiv1+t$, $i=\omega^2\equiv1+t^2$, $-1\equiv1$. Modulo $\pi^5$: $i\equiv1+\pi^2$, $-1\equiv1+\pi^4$ (since $i=1-2\pi+\pi^2$ exactly and $v(2\pi)=5$).

**Target.** As a function on $\mathbb F_2^n$, $\hat T^{\otimes n}(x)=\omega^{\lvert x\rvert}=\prod_i(1-\pi x_i)=\sum_U(-\pi)^{\lvert U\rvert}x^U$, where $x^U=\mathbf 1_{\{x_U=1\}}$ is an (unnormalised) stabilizer state. So the $\pi$-adic expansion of $T^{\otimes n}$ is the elementary-symmetric expansion $\sum_j(-\pi)^je_j(x)$, $e_j(x)=\binom{\lvert x\rvert}{j}$.

**Stabilizer terms.** $\hat s=\mathbf 1_A\,i^{\ell}(-1)^q$, entries in $\{0\}\cup\mu_4$ (primitive, canonical up to units). Mod $\pi^4$: $\hat s\equiv\mathbf 1_A(1+t^2\lambda)$ with $\lambda=\ell\bmod2$ affine on $A$. Mod $\pi^5$: $\hat s\equiv\mathbf 1_A(1+\pi^2\lambda+\pi^4Q)$ with $Q$ quadratic on $A$.

**Why "reduce the decomposition mod $\pi^k$" must be set up carefully.** Optimal decompositions have coefficients of negative valuation (QPG: $v(\tfrac{-1\pm i}2)=-2$; the rank-9 $T^{\otimes7}$ has $v=-5$, round 16 route 09). So one cannot reduce termwise. The correct object:

**Definition ($\pi$-adic graded rank).** $\Lambda=\mathbb Z_2[\omega]^{2^n}$. For a finite set $S$ of stabilizer states let $V_S$ be their $\mathbb Q_2(\omega)$-span and $L_S=V_S\cap\Lambda$ (saturated lattice). Set
$$r_k(\psi)=\min\{\lvert S\rvert:\ \psi\in V_S+\pi^k\Lambda\}=\min\{\lvert S\rvert:\ \psi\in L_S+\pi^k\Lambda\}\qquad(\psi\in\Lambda).$$
Arbitrary denominators ("carries") are allowed; only the error is measured.

**Lemma 1.1 (basic properties, Proved).**
1. $r_1\le r_2\le\dots\le\chi(\psi)$.
2. $r_k(\psi)=\chi(\psi)$ for all $k\ge k_0(n)$ (finite).
3. (Duality) $\psi\in L_S+\pi^k\Lambda$ iff $v(\langle w,\psi\rangle)\ge k$ for every $w\in V_S^{\perp}\cap\Lambda$ (bilinear pairing). So $r_k>r$ iff every $r$-set $S$ has an integral annihilator $w$ with $v\langle w,\psi\rangle<k$: these are exactly the $\pi$-adic witnesses of Problem 12.3 / round 2 experiment 20.

*Proof.* (1) $\chi$-decompositions have $\psi\in V_S$. (2) For fixed $n$ there are finitely many $S$; for each with $\psi\notin V_S$, $\psi\notin V_S$ is a closed condition ($V_S$ is a closed subspace, defined over $\mathbb Q(i)$, and membership is field-independent), so $\psi\notin V_S+\pi^k\Lambda$ for $k$ large. Take the max over $S$. (3) $L_S$ is saturated, so $\Lambda=L_S\oplus M$; $\Lambda/L_S\cong M$ is free and dual to $V_S^\perp\cap\Lambda$. $\square$

**Remark 1.2 (stabilizer witnesses are useless, Proved).** Thm `magicoverlap` gives $v\langle\hat w,T^{\otimes n}\rangle=n$ for full-support stabilizer $\hat w$, so if some full-support stabilizer state annihilates $V_S$ then $T^{\otimes n}\notin V_S+\pi^{n+1}\Lambda$. But one point state $\ket{0^n}\in S$ already has $\langle\hat w,0^n\rangle=\hat w(0)\ne0$ for every full-support $\hat w$. So this certificate is never available against sets containing small-support states (matches round 2: rank-1 witnesses die first).

**Lemma 1.3 ($\varpi$-adic Galois span, Proved).** Let $\varpi=1-i$ (so $\pi^2\Lambda=\varpi\Lambda$). Stabilizer spans are defined over $\mathbb Q_2(i)$; write $L^0_S=V^0_S\cap\mathbb Z_2[i]^{2^n}$. Since $\{1,\omega\}$ is a $\mathbb Z_2[i]$-basis of $\mathbb Z_2[\omega]$, $L_S=L^0_S\oplus\omega L^0_S$ and $\pi^{2k}\Lambda=\varpi^k\Lambda_0\oplus\omega\varpi^k\Lambda_0$. With $T^{\otimes n}=\mathrm{cat}_n+\omega D_n$:
$$r_{2k}(T^{\otimes n})=\min\{\lvert S\rvert:\ \mathrm{cat}_n,\,D_n\in L^0_S+\varpi^k\Lambda_0\}.$$
This is the $\pi$-adic version of round 16 route 09 Lemma 1 (simultaneous rank of $\mathrm{cat}_n,D_n$); at $k=\infty$ it is that lemma.

## Entry 2 (2026-09-19): fixed-level graded ranks are small (upper bounds)

**Proposition 2.1 (Proved).** For all $n\ge1$:
1. $r_1(T^{\otimes n})=1$ and $r_2(T^{\otimes n})=2$.
2. $r_k(T^{\otimes n})\le4$ for $k\le4$.
3. $r_k(T^{\otimes n})\le\sum_{j<k}\binom nj$ for every $k$.
4. $r_5(T^{\otimes n})\le4+\rho(g_n)\le\tfrac{17}4n+O(1)$, where $g_n(x)=\mathrm{bit}_2(\lvert x\rvert)$ and $\rho$ is defined below.

*Proof.*
(1) $T\equiv\mathbf 1$ mod $\pi$. Mod $\pi^2$: $T\equiv1+t\,e_1$ with $e_1=\lvert x\rvert\bmod2$, while $c\hat s\equiv c\mathbf 1_A$ (as $i\equiv1$ mod $\pi^2$); all entries of $T$ are units, so a single term needs $A=\mathbb F_2^n$ and $c$ a unit, giving a constant mod $\pi^2$, but $T$ is not constant. Two terms: $\mathbf 1-\pi\mathbf 1_{\mathrm{odd}}$.

(2) $\omega^{w+4}=-\omega^w\equiv\omega^w$ mod $2=\pi^4$. So $T\equiv V:=\sum_{b\in\mathbb Z_4}\omega^b\mathbf 1_{\{\lvert x\rvert\equiv b\ (4)\}}$ mod $\pi^4\Lambda$ (the difference has entries $0$ or $-2\omega^b$). And $V=\sum_{\zeta\in\mu_4}a_\zeta(\ket0+\zeta\ket1)^{\otimes n}$ with $a_\zeta=\tfrac14\sum_b\omega^b\zeta^{-b}$ (DFT). Four product stabilizer states, coefficients of valuation $\le-8+\dots$: a pure carry construction.

(3) $T=\sum_U(-\pi)^{\lvert U\rvert}x^U$; drop $\lvert U\rvert\ge k$.

(4) Exactly, $T=V-2\,\omega^{\lvert x\rvert\bmod4}g_n$. Since $\omega^b\equiv1$ mod $\pi$, $T\equiv V-2F$ mod $\pi^5$ for any integral $F\equiv g_n$ mod $\pi$. Define, for a Boolean function $g$, $\rho(g)=\min\{\lvert S\rvert: g\in L_S+\pi\Lambda\}$ (leading-digit rank, carries allowed). Carry tree: for a split of the qubits into blocks $A\sqcup B$, with $w_A=\lvert x_A\rvert$,
$$\mathrm{bit}_2(w_A+w_B)=\mathrm{bit}_2(w_A)\oplus\mathrm{bit}_2(w_B)\oplus[\,(w_A\bmod4)+(w_B\bmod4)\ge4\,].$$
The carry term is an exact $0/1$ function of $(w_A\bmod4,w_B\bmod4)$, hence lies in the span of the 16 product states $(\ket0+\zeta\ket1)^{\otimes A}\otimes(\ket0+\eta\ket1)^{\otimes B}$, $\zeta,\eta\in\mu_4$. XOR equals sum mod 2, so $\rho(g_{A\sqcup B})\le\rho(g_A)+\rho(g_B)+16$. Leaves: blocks of size 4, where $g=x_1x_2x_3x_4$ is one point state. A binary tree over $n/4$ leaves gives $\rho(g_n)\le n/4+16(n/4-1)$. $\square$

**Corollary 2.2 (Proved).** Every fixed level $k$ gives at most a polynomial lower bound: $r_k(T^{\otimes n})=O(n^{k-1})$, and $O(n)$ at $k=5$. Levels $k\le4$ give nothing at all ($\le4$). Since $\chi(T^{\otimes5})=6>4$, $k_0(n)\ge5$ for $n\ge5$. If $\chi(T^{\otimes n})\ge2^{\beta n}$, then $k_0(n)\ge(H^{-1}(\beta)-o(1))n$. So **the stabilizer rank of $T^{\otimes n}$ lives in carries of depth linear in $n$**, and no bounded-depth $\pi$-adic argument can reach exponential lower bounds. This turns the Heuristic of round 16 route 09 ("valuations cannot give rank bounds") into a theorem at every fixed depth.

**Remark 2.3 (the level-4 wall = round 15's mod-4 wall).** Mod $\pi^4$ the target is a function of $\lvert x\rvert\bmod4$, which is exactly what symmetric stabilizer states see (round 15). The first level at which $T^{\otimes n}$ carries its full information ($\lvert x\rvert\bmod8$) is $k=5$, where the new digit is the Boolean function $g_n=\mathrm{bit}_2(\lvert x\rvert)=e_4\bmod2$, the level-3 (Clifford hierarchy) datum. The same happens for $\mathrm{cat}_n$: $i^{\lvert x\rvert/2}$ mod 2 depends on $\lvert x\rvert\bmod4$, and the bit-2 information enters at $\pi^4$.

## Entry 3 (2026-09-19): lower bounds, and exactly where carries break them

### 3a. Carry-free decompositions need $\tilde\Omega(n)$ terms

**Lemma 3.1 (affine XOR-rank of quadratics, Proved).** Let $\rho_2(f)$ be the least $r$ with $f=\sum_{k\le r}\mathbf 1_{A_k}$ over $\mathbb F_2$, $A_k$ affine. If $q$ is a quadratic form on $\mathbb F_2^m$ with nondegenerate polar form, then $\rho_2(q)\ge m/\lceil\log_2m\rceil$ (for $m\ge4$).

*Proof.* Let $q=\sum_{k\le r}\mathbf 1_{A_k}$, $c_k=\mathrm{codim}A_k$. Fix $t=\lceil\log_2m\rceil$, let $K=\{k:c_k\le t\}$ and $g=\sum_{k\in K}\mathbf 1_{A_k}$. Then $q$ and $g$ differ on a set of density $\le r2^{-t-1}$. $g$ is invariant under $W=\bigcap_{k\in K}\mathrm{dir}(A_k)$, of codimension $\le t\lvert K\rvert$. If $0\ne w\in W$, then $q(x)\ne q(x+w)$ on exactly half the points (the difference is the nonconstant affine function $B(w,x)+q(w)$), and each such $x$ lies in $E\cup(E+w)$ with $E=\{q\ne g\}$. So $\lvert E\rvert\ge2^{m-2}$, i.e. $r2^{-t-1}\ge1/4$, so $r\ge2^{t-1}\ge m/2$. Otherwise $W=0$, so $t\lvert K\rvert\ge m$ and $r\ge m/t$. $\square$

(Upper bound $\rho_2(q)\le m/2+1$ from the symplectic normal form, so this is sharp up to the log.)

**Theorem 3.2 (carry-free bound, Proved).** Suppose $T^{\otimes n}=\sum_{j\le r}c_j\hat s_j$ with all $v(c_j)\ge0$ (no carries, target normalised to unit entries). Then $2r\ge\rho_2(\bar e_2)\ge(n-1)/\lceil\log_2n\rceil$.

*Proof.* Mod $\pi^3$ we are in $\mathbb F_2[t]/t^3$, where addition is digitwise. $c_j\hat s_j\equiv\mathbf 1_{A_j}\big(c^0_j+c^1_jt+(c^2_j+c^0_j\lambda_j)t^2\big)$ and $T\equiv\prod(1+tx_i)\equiv1+t\bar e_1+t^2\bar e_2$. The $t^2$ digit gives $\bar e_2=\sum_j(c^2_j\mathbf 1_{A_j}+c^0_j\mathbf 1_{A_j\cap\{\lambda_j=1\}})$, a sum of $\le2r$ affine indicators. The polar form of $\bar e_2=\sum_{i<j}x_ix_j$ is $J-I$, with $(J-I)^2=nJ+I$: nondegenerate for $n$ even, radical $\langle\mathbf 1\rangle$ for $n$ odd. Restrict to a complement of the radical (restriction does not increase $\rho_2$) and apply Lemma 3.1. $\square$

So **every decomposition with $o(n/\log n)$ terms has carries**, and the level-2 digit is produced by a carry. This is the $T$-analogue of W2's Lemma 2 (round 3).

### 3b. What one carry buys

**Lemma 3.3 (depth-$d$ carries, Proved).** For stabilizer states on a common support $A$:
- $(\mathbf 1_A-\mathbf 1_Ai^{\ell})/\pi^2\equiv\lambda\mathbf 1_A$ mod $\pi$: a carry of depth 2 gives a sub-affine indicator (nothing new).
- $(\mathbf 1_A-\mathbf 1_A(-1)^q)/2=q\mathbf 1_A$ **exactly**: a carry of depth 4 gives any quadratic, using 2 terms.
- $2^{-k}\sum_{K\subseteq[k]}(-1)^{\lvert K\rvert}(-1)^{\sum_{K}q_\kappa}=\prod_{\kappa\le k}q_\kappa$ exactly: depth $4k$ and $2^k$ terms give a product of $k$ quadratics (degree $2k$).
- $\tfrac14\sum_{\zeta\in\mu_4}\zeta^{-b}(\ket0+\zeta\ket1)^{\otimes n}=\mathbf 1_{\{\lvert x\rvert\equiv b\,(4)\}}$: depth 8 and 4 terms give every function of $\lvert x\rvert\bmod4$ (Boolean degree 3).

So the level-2 obstruction of Theorem 3.2 is killed by a single pair, which is what QPG does (Entry 4).

**Lemma 3.4 (degree is not the right invariant, Proved).** If $f=\sum_{j\le r}c_j(-1)^{u_j\cdot x}$ is integral with $c_j\in\mathbb Q_2(\omega)$ (linear real phases, carries allowed), then $\deg_{\mathbb F_2}(f\bmod\pi)\le\log_2r$.
*Proof.* If $\hat f_U$ (Möbius coefficient, integral) is a unit, restrict to the subcube $x_{U^c}=0$. There $f=\sum_{v\subseteq U}C_v(-1)^{v\cdot x}$ with $C_U=\hat f_U/(-2)^{\lvert U\rvert}$, so $v(C_U)=-4\lvert U\rvert$. But $C_v=2^{-\lvert U\rvert}\sum_xf(x)(-1)^{v\cdot x}$ and every character is $\equiv1$ mod $\pi$, so $\sum_xf(x)(-1)^{v\cdot x}\equiv\sum_xf(x)$ for all $v$. Hence all $2^{\lvert U\rvert}$ coefficients $C_v$ have valuation $-4\lvert U\rvert$, and $r\ge2^{\lvert U\rvert}$. $\square$

For quadratic phases the analogue is $\deg\le2\log_2r$ (sharp by Lemma 3.3). But the only new digit of $T^{\otimes n}$ is $g_n=e_4\bmod2$, of degree 4. So degree-type invariants give $O(1)$.

**Open question 3.5 (the one honest lower-bound question at bounded depth).** Is $\rho(\mathrm{bit}_2(\lvert x\rvert))\to\infty$? By Proposition 2.1(4), $r_5(T^{\otimes n})=\rho(g_n)+O(1)$ and $\rho(g_n)=O(n)$. A proof of $\rho(g_n)=\Omega(n)$ would be a new, purely $2$-adic lower-bound technique that handles carries. It would still only be linear. I could not prove $\rho(g_n)\ge5$ by hand: restrictions of $g_n$ to subspaces have degree $\le4$ and are cheap, and Lemma 3.1's distance argument needs invariance, which carried quadratic phases destroy. **Conjecture** (weak, 60%): $\rho(g_n)=\Theta(n)$.

## Entry 4 (2026-09-19): QPG's $\mathrm{cat}_6$ read $\pi$-adically, and the digit-4 splitting template

**Anatomy (Proved, checked on all four even weights).** $\mathrm{cat}_6=\tfrac{-1+i}2E_6+\tfrac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$, with $E_6=\mathbf 1_{\rm even}$ and $K_6=\sum_{\rm even}(-1)^{\lvert x\rvert/2}\ket x$. By weight: $w=0$: $-1+2=1$; $w=2$: $i$; $w=4$: $-1$; $w=6$: $i-2i=-i$. All correct.
- The first two coefficients are $\tfrac{-1+i}2\cdot(1,i)$, of valuation $-2$. Together they form $\tfrac{i-1}2\cdot(-1)(E_6+iK_6)$, and $E_6+iK_6$ has entries $1\pm i$ (valuation 2) on its support. So **QPG's first two terms are one depth-2 carry pair on a common support.** Their sum is the unit-valued symmetric function $f=(-1,\,i)$ on $\lvert x\rvert\equiv(0,2)\bmod4$, which is exactly the $\mathrm{mod}\ \pi^4$ content of $\mathrm{cat}_6$ (a function of $\lvert x\rvert\bmod4$, Remark 2.3).
- The third term has coefficient $2=\pi^4u$: **a pure level-4 digit correction**, living on the two weights $0,6$ where the bit-2 information of $\mathrm{cat}_6$ disagrees with $f$.

So $r_4(\mathrm{cat}_6)\le2$ and $\chi(\mathrm{cat}_6)=r_4+1$: QPG is "mod-2 part, which costs 2 for every $m$" plus "bit-2 error set, which for $m=6$ is the affine line $\{0^6,1^6\}$ with a $\mu_4$ phase ratio".

**Template 4.1 (digit-4 splitting, Proved as an upper bound).** For even $m$ choose, for each $a\in\{0,2\}$, which residue $a$ or $a+4$ mod 8 the symmetric function $f_R$ (a function of $\lvert x\rvert\bmod4$ on the even coset, span of $E_m,K_m$) matches. Let $\mathrm{Err}_R$ be the other two residues. Since $i^{w/2}$ flips sign between $w$ and $w+4$,
$$\mathrm{cat}_m=f_R+2\,h_R,\qquad h_R=\sum_{\lvert x\rvert\bmod8\in\mathrm{Err}_R}i^{\lvert x\rvert/2}\ket x,\qquad\chi(\mathrm{cat}_m)\le2+\chi(h_R).$$
Similarly, $T^{\otimes n}=V_R-2\,T^{\otimes n}\vert_{\mathrm{Err}_R}$ with $\mathrm{rank}\,V_R\le4$ and $\mathrm{Err}_R$ one residue mod 8 from each pair $\{a,a+4\}$.

Instances (hand-checked):
- $m=6$, $\mathrm{Err}=\{0,6\}$: $h=\ket{0^6}-i\ket{1^6}$, rank 1, so $\chi\le3$. **This is QPG.**
- $m=7$ (odd length, same template on the even coset), $\mathrm{Err}=\{0,6\}$: $h=\ket{0^7}-i\sum_{\lvert x\rvert=6}\ket x$. Pair up $\mathbf 1+e_1$ with $\mathbf 1+e_2$, $\mathbf 1+e_3$ with $\mathbf 1+e_4$, $\mathbf 1+e_5$ with $\mathbf 1+e_6$, and $\mathbf 1+e_7$ with $0^7$. Every pair is an affine line with phase ratio in $\mu_4$, so $\chi(h)\le4$ and $\chi(\mathrm{cat}_7)\le6$, **matching the exact value $c_7=6$**.
- $T^{\otimes5}$ with $\mathrm{Err}=\{0,5\}$ gives $4+\chi(\ket{0^5}-\omega\ket{1^5})=4+2=6$. The ratio $\omega^5\notin\mu_4$ matters here, and the bound matches $\chi(T^{\otimes5})=6$. (I first miscounted this as $5$, which would contradict the exact value. The error vector of $T$ carries $\mu_8$ phases, so 2-point corrections are **not** free for $T$, only for cats. This is one more reason QPG works with cats.)

**Why the template does not iterate (Proved in the following sense).** $h_R$ is supported on weights in two residues mod 8, and its mod-2 content is a function of $\lvert x\rvert\bmod8$, not $\bmod4$. Symmetric stabilizer combinations only reach $\lvert x\rvert\bmod4$ (round 15). The only other route writes $\mathbf 1_{\lvert x\rvert\equiv c\,(8)}=\tfrac12\big(\mathbf 1_{\equiv c\,(4)}\pm(\text{cat-type sign})\big)$, which reintroduces a $\mathrm{cat}$-sized object. So the template is a one-digit phenomenon: it pays 2 for the mod-$\pi^4$ part and then the full price for the bit-2 part. It wins at $m=6,7$ only because the error set is tiny there ($\le1+m$ strings). For large $m$, $\lvert\mathrm{Err}_R\rvert\approx2^m/4$. **2-adic explanation of the QPG exponent:** QPG is the largest cat for which the level-4 digit error set is a single affine line with $\mu_4$ phases. This is consistent with round 15's "cat$_m$ in the symmetric span iff $m\le6$".

## Entry 5 (2026-09-19): Hensel lifting and obstruction theory

**Proposition 5.1 (the obstruction is linear, Proved).** Fix $S$ and suppose $T\in L_S+\pi^k\Lambda$, say $T=\ell+\pi^ke$ with $\ell\in L_S$. The class $o_k(S)=[e]\in\Lambda/(L_S+\pi\Lambda)\cong\mathbb F_2^{\,2^n-\lvert S\rvert}$ is well defined, because $L_S\cap\pi^k\Lambda=\pi^kL_S$ by saturation. Moreover $T\in L_S+\pi^{k+1}\Lambda$ iff $o_k(S)=0$. The first nonzero $o_k$ occurs at $k=d(S):=\min_{w\in V_S^\perp\cap\Lambda}v\langle w,T\rangle$, and $d(S)=\infty$ iff $T\in V_S$.

So there is **no Hensel phenomenon**. The unknowns in a decomposition are a discrete choice ($S$) plus a linear one (coefficients). A mod-$\pi^k$ solution lifts iff it is already exact up to the linear obstruction, and nothing can be deformed.

**Proposition 5.2 ($\pi$-adic lower semicontinuity, Proved).** $\{\psi:\chi(\psi)\le r\}=\bigcup_{\lvert S\rvert=r}V_S$ is a finite union of closed subspaces. So for every $\psi$ there is $k(\psi)$ with $\chi(\psi')\ge\chi(\psi)$ whenever $\psi'\equiv\psi$ mod $\pi^{k(\psi)}$. Application to route 09's gadget equation $\nu(T^{\otimes(b+1)})=\min_U\chi(\{\mathrm{cat}_{b+2}-U,GU\})$: **$\pi$-adically small deformations $U$ never beat the cat.** A beating $U$ must satisfy $v(U)<k(\mathrm{cat}_{b+2})$, which is a genuine deformation and not a perturbative one. No bound on $k(\cdot)$ is available by hand; by Corollary 2.2 it grows at least linearly if ranks are exponential.

**What an obstruction theory for beating QPG would have to look like (Heuristic).** Every cheap approximation below level 5 exists for free (Proposition 2.1(2)). All the rank lives in (i) the level-4 digit $g_n=\mathrm{bit}_2(\lvert x\rvert)$ and its higher analogues, and (ii) carries of depth $\Theta(n)$ that assemble them. The QPG mechanism handles (i) for one block of 6 qubits at a time and handles (ii) by tensoring (gluing), so the depth grows by 2 per glued block. A sub-QPG construction must produce the bit-2 digit of a block of $m$ qubits with fewer than $\chi(\mathrm{cat}_m)-2$ extra terms. By Entry 4 this is exactly the problem of cheaply correcting $f_R$ on $\mathrm{Err}_R$, which for large $m$ is again a cat-sized problem. I found no $\pi$-adic invariant that distinguishes a potential winner from QPG.

**Computation that would test this (not done, per brief):** a "2-adic annealer" that maximises $d(S)$ over $\lvert S\rvert=r$. Each level is $\mathbb F_2$-linear algebra on $\mathrm{Red}(S)=L_S\bmod\pi$. Useful checks: $\rho(g_n)$ for $n\le10$ (Open question 3.5), and $r_5,r_6$ of $T^{\otimes n}$ for $n\le8$, to see whether $r_5$ grows.

## Verdict

- **Exponent: no improvement.** Confidence 95% that no fixed-depth $\pi$-adic argument, upper or lower, affects the exponent.
- **New, Proved.**
  - The correct graded rank $r_k$ (carries allowed), with duality to integral annihilators (Lemma 1.1).
  - The $\varpi$-adic Galois span lemma (1.3).
  - Fixed levels are cheap: $r_k(T^{\otimes n})\le4$ for $k\le4$, $r_5=O(n)$ via a carry tree for $\mathrm{bit}_2(\lvert x\rvert)$, and $r_k=O(n^{k-1})$ in general. Hence, if $\chi(T^{\otimes n})\ge2^{\beta n}$, the rank only becomes visible at level $k_0(n)\ge(H^{-1}(\beta)-o(1))n$ (Corollary 2.2; conditional, since no exponential lower bound is known). This upgrades route 09's Heuristic to a theorem at each fixed depth.
  - **Carry-free decompositions need $\ge(n-1)/(2\lceil\log_2n\rceil)$ terms** (Theorem 3.2, via a new distance lemma for the affine XOR-rank of quadratics). Carries are forced, and one depth-4 pair removes the obstruction.
  - No Hensel lifting: obstructions are linear, and rank is $\pi$-adically lower semicontinuous, so small gadget deformations never help (5.1, 5.2).
- **QPG test case (Proved).** $\mathrm{cat}_6$ is one depth-2 carry pair (the mod-$\pi^4$ part, a function of $\lvert x\rvert\bmod4$) plus a level-4 digit correction on the line $\{0^6,1^6\}$. The digit-4 splitting template reproduces $c_6=3$, $c_7\le6$ (exact) and $\chi(T^{\otimes5})\le6$ (exact). It does not iterate. This gives a 2-adic reading of the mod-4 wall and of why $\mathrm{cat}_6$ is the sweet spot.
- **Open.** Is $\rho(\mathrm{bit}_2(\lvert x\rvert))$ unbounded (Question 3.5)? That would be the first carry-robust 2-adic lower bound, but only a linear one.
- **Confidence.** Proved items 90%. The main risks are the carry-tree count in Proposition 2.1(4), which is a constant-factor issue only, and the log factor in Lemma 3.1.
