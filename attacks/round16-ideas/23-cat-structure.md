# Route 23: structure of $c_m=\chi(\mathrm{cat}_m)$ (pairing and Conjecture G)

Started 2026-09-19. Pure hand work, no computation.

Data: $c_m=1,1,2,2,3,3,6,6$ for $m=1..8$; $c_9\le c_{10}\le9$.

## Plan

1. Pairing $c_{2j-1}=c_{2j}$: parity-picture recursion $g_{n+1}=g_n\otimes\ket0+i\,C g_n\otimes\ket1$, try to prove $c_{2j}\le c_{2j-1}$ or explain why it holds for $j\le4$; consequence for $c_9,c_{10}$.
2. Conjecture G upper side: where could a decomposition of $\mathrm{cat}_{m+4}$ use fewer than $3c_m$ terms; candidate families mixing two splittings.
3. Conjecture G lower side: minimal extra lemma giving $c_9\ge7$ by hand.

## Progress log

### 2026-09-19, entry 1: the parity recursion, and pairing as a real-linear (antiunitary) Pauli lift

Conventions: $\mathrm{cat}_m=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$ (unnormalised, $\mathrm{cat}_1=\ket0$), $\mathrm{cat}^o_m=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert+1)/2}\ket x$, so $\mathrm{cat}_{m+1}=\mathrm{cat}_m\otimes\ket0+\mathrm{cat}^o_m\otimes\ket1$. A *$\mu_4$-stabilizer vector* is a stabilizer state whose nonzero amplitudes lie in $\mu_4=\{\pm1,\pm i\}$; every stabilizer state is a scalar times one.

**1.1 Parity picture (Proved).** $g_n=\sum_{y\in\mathbb F_2^n}i^{\lceil\lvert y\rvert/2\rceil}\ket y$. The map $y\mapsto x=(y,p(y))$ is a CNOT circuit and $\lvert x\rvert=2\lceil\lvert y\rvert/2\rceil$, so $\mathrm{cat}_{n+1}\cong g_n\otimes\ket0$ and $c_{n+1}=\chi(g_n)$. Since $\lceil(w+1)/2\rceil=\lceil w/2\rceil+[w\ \mathrm{even}]$,
$$g_{n+1}=g_n\otimes\ket0+i\,(Dg_n)\otimes\ket1,\qquad D=\mathrm{diag}\big(i^{-p(y)}\big)=e^{-i\pi(1-Z^{\otimes n})/4}=\tfrac{1-i}2I+\tfrac{1+i}2Z^{\otimes n}.$$
$D$ is, up to the global phase $\omega^{-1}$, $e^{i\pi Z^{\otimes n}/4}$, a Clifford (it conjugates each $X_j$ to $iZ^{\otimes n}X_j$ up to sign). Check $n=0\to1$: $g_1=\ket0+i\ket1$. In Waring form (route 14) $g_n=\tfrac{1+\omega}2u_\omega^{\otimes n}+\tfrac{1-\omega}2u_{-\omega}^{\otimes n}$, because $i^{\lceil w/2\rceil}=\omega^{w+[w\ \mathrm{odd}]}$; so $\mathrm{cat}_{n+1}\cong\phi_n(\tau)$ and $\mathrm{cat}_n=\tfrac12\phi_n(1)$ with $\phi_n(r)=u_\omega^{\otimes n}+r\,u_{-\omega}^{\otimes n}$, $\tau=\frac{1-\omega}{1+\omega}=-i\tan\frac\pi8$. The two components are orthogonal, so no Clifford unitary relates $\phi_n(1)$ and $\phi_n(\tau)$ termwise; the relation must come from non-unitary structure.

A *linear* uniform lift of a decomposition $g_n=\sum c_kt_k$ through this recursion needs $Dt_k\propto P_kt_k$. Taking the inner product with $t_k$ shows this happens iff $\pm Z^{\otimes n}$ stabilizes $t_k$ (otherwise $\lvert\langle t_k\vert Dt_k\rangle\rvert=2^{-1/2}\lVert t_k\rVert^2$). Parity-definite terms cost $\chi(g_n^e)+\chi(g_n^o)=2c_n$, so the linear lift gives only the trivial $c_{n+2}\le2c_n$. It is *not* the mechanism.

**1.2 The antiunitary identity (Proved).** For **odd** $m$,
$$\mathrm{cat}^o_m=i^{(m+1)/2}\,X^{\otimes m}\,\overline{\mathrm{cat}_m},\qquad\text{hence}\qquad \mathrm{cat}_{m+1}=\mathrm{cat}_m\otimes\ket0+i^{(m+1)/2}\big(X^{\otimes m}\overline{\mathrm{cat}_m}\big)\otimes\ket1 .$$
*Check.* At odd $z$ the right side has amplitude $i^{(m+1)/2}\,\overline{i^{(m-\lvert z\rvert)/2}}=i^{(m+1)/2-(m-\lvert z\rvert)/2}=i^{(\lvert z\rvert+1)/2}$. For even $m$ there is no such relation with any Pauli $P$ in place of $X^{\otimes m}$: $P=X^aZ^b$ has to flip parity, so $\lvert a\rvert$ is odd, and the amplitude ratio is $\propto i^{-\lvert x_{\bar A}\rvert}(-1)^{b\cdot x}$ on odd $x$. That ratio is constant only if $\bar A=\emptyset$, i.e. $\lvert a\rvert=m$ is odd.

Check $m=3$ against $\mathrm{cat}_3=\mathrm{cat}_2\ket0+i\Psi^+\ket1$ ($\mathrm{cat}_2=\ket{00}+i\ket{11}$, $\Psi^+=\ket{01}+\ket{10}$). The identity produces $[\ket{0000}+i\ket{1100}+i\ket{0011}-\ket{1111}]+i[\ket{0110}+\ket{1010}+\ket{1001}+\ket{0101}]$, which is exactly $\mathrm{cat}_4$ (all six weight-2 words get $i$, weight 4 gets $-1$).

**1.3 Lemma P (conjugation lift, Proved).** Call a stabilizer vector $v$ *$\mu_8$-phased* if $v=\rho\zeta t$ with $\rho>0$, $\zeta\in\mu_8$, $t$ a $\mu_4$-stabilizer vector. Let $\chi_8(\psi)$ be the least $r$ with $\psi=\sum_{k\le r}v_k$, all $v_k$ $\mu_8$-phased. Then for odd $m$:
$$c_{m+1}\ \le\ \chi_8(\mathrm{cat}_{m+1})\ \le\ \chi_8(\mathrm{cat}_m).$$
*Proof.* Put $\tilde L\psi=\psi\otimes\ket0+i^{(m+1)/2}(X^{\otimes m}\bar\psi)\otimes\ket1$. This map is $\mathbb R$-linear, and $\tilde L\,\mathrm{cat}_m=\mathrm{cat}_{m+1}$ by 1.2. For a $\mu_4$-stabilizer vector $t$, $\bar t$ has the same unsigned stabilizer group (conjugation only flips signs of $Y$'s), so $\bar t=\lambda Qt$ with $Q$ a Pauli and $\lambda\in\mu_4$ (compare one amplitude). For $v=\rho\omega^at$,
$$\tilde Lv=\rho\omega^a\big[t\otimes\ket0+i^{(m+1)/2}i^{-a}\lambda\,(X^{\otimes m}Q)t\otimes\ket1\big]=\rho\omega^a\,\mathrm{C}\!P\big(t\otimes(\ket0+\nu\ket1)\big),\quad\nu\in\mu_4,$$
with $\mathrm{C}P$ the controlled Pauli: a $\mu_8$-phased stabilizer vector. Apply $\tilde L$ termwise. The first inequality is trivial, and the reverse monotonicity $\chi_8(\mathrm{cat}_m)\le\chi_8(\mathrm{cat}_{m+1})$ holds via $\bra0$. $\square$

**Corollary P1 (Proved).** $c^8_m:=\chi_8(\mathrm{cat}_m)$ satisfies **exact pairing** $c^8_{2j-1}=c^8_{2j}$ for all $j$. It is submultiplicative under $\langle\mathrm{cat}_2\rvert$-gluing ($c^8_{a+b-2}\le c^8_ac^8_b$), because a contraction of two $\mu_4$-vectors with $\bra{00}-i\bra{11}$ has entries in $\{0\}\cup\mu_4\cup(1+i)\mu_4\cup2\mu_4$, and a stabilizer vector with such entries is $\mu_8$-phased. It is non-increasing under $\mu_4$-stabilizer bras. Moreover $c_m\le c^8_m\le2c_m$: split $c=a+bi$ as $a\,t+b\,(it)$. So $c^8$ has the same exponent as $c$.

**Corollary P2 (why pairing holds for $j\le4$; Proved modulo the repo's exact values).** The QPG decomposition $\mathrm{cat}_6=\frac{-1+i}2E_6+\frac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$ has coefficients $\frac{\sqrt2}2\omega^3,\frac{\sqrt2}2\omega^5,2$, so it is $\mu_8$-phased. So are all its gluings and restrictions, and the rank-2 decompositions of $\mathrm{cat}_3,\mathrm{cat}_4$ (coefficients $1,i$). Hence $c^8_m=c_m$ for $m\le8$, and pairing for $j\le4$ is an instance of Corollary P1: $c_{2j}\le c^8_{2j-1}=c_{2j-1}$.

**Contrast with $T^{\otimes n}$ (Proved; shows the $\mu_8$ condition is real).** The same computation gives $T^{\otimes n}=\omega^nX^{\otimes n}\overline{T^{\otimes n}}$, so $T^{\otimes(n+1)}=T^{\otimes n}\ket0+\omega^{n+1}X^{\otimes n}\overline{T^{\otimes n}}\ket1$. For odd $n$ this is again a conjugation lift: $\chi(T^{\otimes(n+1)})\le\chi_8(T^{\otimes n})$. Since $\chi(T^{\otimes4})=4$, **no $\mu_8$-phased 3-term decomposition of $T^{\otimes3}$ exists**, so $\chi_8(T^{\otimes3})=4>3=\chi(T^{\otimes3})$. So $\chi_8\ne\chi$ in general, and pairing for cats is a genuine property of cat decompositions. (For even $n$ the lift wants arguments in $-\pi/8+\frac\pi4\mathbb Z$; e.g. $T=\ket0+\omega\ket1=\frac{1+\omega}2(\ket0+\ket1)+\frac{1-\omega}2(\ket0-\ket1)$ has coefficients $\frac{1\pm\omega}2$, with arguments $\pi/8$ and $-3\pi/8$, giving $\chi(T^{\otimes2})\le2$.) For $T$ the pairs $(\chi(T^{\otimes1}),\chi(T^{\otimes2}))=(2,2)$ and $(\chi(T^{\otimes5}),\chi(T^{\otimes6}))=(6,6)$ pair up, but $(3,4)$ does not.

**Conjecture P (pairing).** $\chi_8(\mathrm{cat}_m)=\chi(\mathrm{cat}_m)$ for odd $m$. This is equivalent (for the pairing consequence) to: every odd cat has an optimal decomposition whose coefficients, relative to $\mu_4$-normalised terms, have arguments in $\frac\pi4\mathbb Z$. By 1.3 it implies $c_{2j}=c_{2j-1}$.

**Consequences for $c_9,c_{10}$ (Proved implications).**
- Unconditionally, $c_{10}\le c^8_9$. So **a $\mu_8$-phased decomposition of $\mathrm{cat}_9$ with $\le8$ terms beats QPG** ($c_{10}\le8$, rate $3/8$). The "harmless" violation of G at $m=5$ ($c_9\in\{7,8\}$) is therefore a breakthrough as soon as the decomposition has $\mu_8$ phases, and every construction built from QPG pieces by gluing, restriction and Clifford maps has them.
- Under Conjecture P, $c_9=c_{10}$: G at $m=5$ and G at $m=6$ are the same question, and $c_{10}\ge9\Rightarrow c_9\ge9$.
- In the $\mu_8$ world the whole sequence is determined by the even terms: $c^8_{2j-1}=c^8_{2j}$.

(Housekeeping: while fixing two typos in entry 1 I accidentally started an empty `python3` heredoc, which did nothing. No computation was done in this route.)

### 2026-09-19, entry 2: lower side. $c_m\ge c_{m-2}+1$ for all $m$, hence $c_9\ge7$ and $c_{10}\ge7$

Route 10 (P1, Consequence 1) observed that the plain projection recursion can certify *at most* $c_m\ge c_{m-2}+1$. Here I show that it always *achieves* this. At $m=9$ that is the missing $c_9\ge7$.

**Block splitting (Proved).** For a partition $[m]=A\sqcup R$,
$$\mathrm{cat}_m=\mathrm{cat}_A\otimes\mathrm{cat}_R-i\,\mathrm{cat}^o_A\otimes\mathrm{cat}^o_R ,$$
because for $x_A,x_R$ both odd, $i^{(\lvert x_A\rvert+\lvert x_R\rvert)/2}=i^{-1}\,i^{(\lvert x_A\rvert+1)/2}\,i^{(\lvert x_R\rvert+1)/2}$. For $\lvert A\rvert=2$: $\mathrm{cat}_A=\ket{00}+i\ket{11}$ and $\mathrm{cat}^o_A=i\Psi^+$.

**Lemma K (non-cheap Pauli classes, Proved).** Let $m\ge3$ and let $Q$ be a Hermitian Pauli. In each of the following cases, $\chi(\Pi_{\pm Q}\mathrm{cat}_m)\ge c_{m-2}$ for both signs:
1. $Q$ anticommutes with $Z^{\otimes m}$;
2. $Q=Z^b$ with $b\notin\{0,1^m\}$;
3. the $X$-part of $Q$ has weight exactly $2$ (arbitrary $Z$-part).

*Proof.* (1) $\Pi_{+Z^{\otimes m}}\Pi_{\pm Q}\mathrm{cat}_m=\frac12\mathrm{cat}_m$, so the rank is $\ge c_m\ge c_{m-2}$.

(2) With $s=\lvert b\rvert$, block splitting gives $\Pi_{+Z^b}\mathrm{cat}_m=\mathrm{cat}_s\otimes\mathrm{cat}_{m-s}$ and $\Pi_{-Z^b}\mathrm{cat}_m=-i\,\mathrm{cat}^o_s\otimes\mathrm{cat}^o_{m-s}$, and $\mathrm{cat}^o_k=S_1X_1\mathrm{cat}_k$ is a Clifford image. Contract one qubit of each factor with $\bra{00}-i\bra{11}$ (gluing) to get $\mathrm{cat}_{m-2}$. This is a stabilizer bra, so the rank is $\ge c_{m-2}$. For $s=1$ the rank is $c_{m-1}\ge c_{m-2}$ directly.

(3) Let the $X$-part be $A=\{1,2\}$ and $R$ the rest. Then $Q=\pm P_A\otimes Z^{b_R}$ with $P_A\in\{XX,XY,YX,YY\}$. Split $\mathrm{cat}_R=\mathrm{cat}_R^{(+)}+\mathrm{cat}_R^{(-)}$ (and likewise $\mathrm{cat}^o_R$) into $Z^{b_R}$-eigenparts. Then
$$\Pi_{\sigma Q}\mathrm{cat}_m=\sum_{\eta=\pm}\Big(\Pi_{\eta\sigma P_A}\mathrm{cat}_A\otimes\mathrm{cat}_R^{(\eta)}-i\,\Pi_{\eta\sigma P_A}\mathrm{cat}^o_A\otimes\mathrm{cat}^{o(\eta)}_R\Big).$$
- $P_A\in\{XX,YY\}$: $\Psi^+$ is an eigenvector, and on $\mathrm{span}(\ket{00},\ket{11})$ $P_A$ is $\pm$ the swap, so $\mathrm{cat}_A=\frac{1+i}2\Phi^++\frac{1-i}2\Phi^-$ splits into its two eigencomponents ($\Phi^\pm=\ket{00}\pm\ket{11}$). Contract $A$ with $\bra{00}$: it kills the odd sector and gives $\frac{1\pm i}2\big(\mathrm{cat}_R^{(+)}\mp i\,\mathrm{cat}_R^{(-)}\big)=\frac{1\pm i}2\,(\Pi_+\mp i\Pi_-)\,\mathrm{cat}_R$. The operator $\Pi_+\mp i\Pi_-=\bar\omega^{\pm1}e^{\pm i\pi Z^{b_R}/4}$ is a Clifford. So the result is a Clifford image of $\mathrm{cat}_{m-2}$.
- $P_A\in\{XY,YX\}$: $\mathrm{cat}_A$ is an eigenvector (for example $XY(\ket{00}+i\ket{11})=i\ket{11}+\ket{00}$), and on the odd sector the eigenvectors are $\ket{01}\pm i\ket{10}$, with $\Psi^+=\frac{1-i}2(\ket{01}+i\ket{10})+\frac{1+i}2(\ket{01}-i\ket{10})$. Contract with $\bra{01}$: it kills the even sector and gives, up to a scalar, $(\Pi_+\pm i\Pi_-)\mathrm{cat}^o_R$, again a Clifford image of $\mathrm{cat}_{m-2}$.

In all cases a stabilizer bra maps $\Pi_{\sigma Q}\mathrm{cat}_m$ to a Clifford image of $\mathrm{cat}_{m-2}$. The edge cases $b_R\in\{0,1^{m-2}\}$ are included: one eigenpart is then $0$. $\square$

**Lemma V (every stabilizer state has a non-cheap stabilizer, Proved).** Every stabilizer state $s$ on $m\ge2$ qubits has, in its signed stabilizer group, an element of type (1), (2) or (3), or $-Z^{\otimes m}$.
*Proof.* Let $L_s\subseteq\mathbb F_2^{2m}$ be its Lagrangian and $\pi:L_s\to\mathbb F_2^m$ the $X$-part. Then $\dim\pi(L_s)+\dim\ker\pi=m$, and $\ker\pi$ consists of the $Z$-type elements. If $\ker\pi\not\subseteq\{0,1^m\}$ we have type (2). Otherwise $\dim\pi(L_s)\ge m-1$. If $\pi(L_s)$ contains an odd vector we have type (1). If not, $\pi(L_s)=E_m$ (the even-weight code) contains $e_1+e_2$, which is type (3). $\square$

**Theorem L ($c_m\ge c_{m-2}+1$, Proved).** For all $m\ge3$, $c_m\ge c_{m-2}+1$.
*Proof.* Take an optimal decomposition $\mathrm{cat}_m=\sum_{k\le r}c_ks_k$, $r=c_m$. No term has $-Z^{\otimes m}$ in its group, since dropping it and projecting with $\Pi_{+Z^{\otimes m}}$ would give $r-1$ terms. By Lemma V, $s_1$ has a signed stabilizer $(Q,\sigma)$ of type (1)–(3). $\Pi_{-\sigma Q}$ kills $s_1$ and maps the other terms to stabilizer states or $0$, so $c_{m-2}\le\chi(\Pi_{-\sigma Q}\mathrm{cat}_m)\le r-1$ by Lemma K. $\square$

Check against the data: $m=3,4,5,6$ give $2,2,3,3$, which are tight. $m=7,8$ give $4,4$ (true value $6$).

**Corollary L1 (Proved, using the note's computer-assisted $c_7=6$).**
$$c_9\ge7,\qquad c_{10}\ge7,\qquad\text{so}\quad 7\le c_9\le c_{10}\le9 .$$
Consequences:
- **The brief's target $\chi(\mathrm{cat}_9)\le6$ is impossible.** The rate of $\mathrm{cat}_9$ is at least $\log_27/7=0.401>0.3963$.
- With route 09 ($\chi(T^{\otimes n})\ge c_n+1$): $\chi(T^{\otimes9})\ge8$ and $\chi(T^{\otimes10})\ge8$.
- With route 03/10 (Theorem C2, $\chi(\hat L)\ge\min(c_{g+2},\chi(T^{\otimes g}))$) and route 09's $\chi(T^{\otimes7})\ge7$: **no code state of gain $7$ beats QPG**, for any $k$ (it would need $c_9\le6$ or $\chi(T^{\otimes7})\le6$). This closes the gain-7 window of route 10's table in the cat and code classes. The pair class at gain 7 ($\nu(T^{\otimes8})\ge7$?) stays open.
- Only $c_{10}\le8$ (rate $0.375$) remains as a cat target at $m\le10$.

**Why this does not go further (Proved remark).** At rank $7$ for $\mathrm{cat}_9$ every class above is already cheap (projected ranks $c_8=6$, $\chi(\mathrm{cat}_s\otimes\mathrm{cat}_{9-s})=6$ for $s\le4$, pair classes $6$). So the vocabulary lemma is empty at rank 7. $c_9\ge8$ needs the two-level (lifting) analysis, in which the killed term's projection must itself be an optimal decomposition of a rank-6 target. By hand that is out of reach, and it is the same kind of argument that gave $c_7=6$ against the recursion's $4$.

### 2026-09-19, entry 3: upper side. 4-blocks already force the factor 3, and the two-splitting family is dead

Throughout, $\mathrm{Rep}_P(B)=\mathrm{span}(\ket{p_+}^{\otimes B},\ket{p_-}^{\otimes B})$ for $P\in\{Z,X,Y\}$ on a block $B$, and the target is $\mathrm{cat}_{m+4}$.

**3.1 Symmetric stabilizer states on a block of size $\ge3$ lie in exactly one repetition code (Proved).** By route 14 (Waring form), a symmetric stabilizer ray is a Waring sum over at most two antipodal octahedron points, so it lies in some $\mathrm{Rep}_P$. For $\lvert B\rvert\ge3$ the four points spanning two different codes are independent in $\mathrm{Sym}^{\lvert B\rvert}$ (Vandermonde), so the codes meet only in $0$. A small correction to route 10, Lemma B: the anticommuting witnesses should be $Z_1Z_2$ vs $X_1X_3$, $Z_1Z_2$ vs $Y_1Y_3$ and $X_1X_3$ vs $Y_1Y_2$. ($X_2X_3$ and $Y_2Y_3$ commute.) The conclusion stands: Pauli-related symmetric slices lie in the same code, so **a term that is termwise $S_B$-symmetric lies in $\mathrm{Rep}_P(B)\otimes\mathbb C^N$ for a single $P$** ("aligned on $B$").

**3.2 The six product states on 4 qubits (Proved).** $\dim\mathrm{Sym}^4=5$, so the six states $\ket{p_\pm}^{\otimes4}$ satisfy exactly one linear relation. In weight-function form it is
$$1+(-1)^w+i^w+(-i)^w-4\delta_0-4\delta_4=0\qquad(w=0,\dots,4),$$
with all six coefficients nonzero (check: $w=0$ and $w=4$ give $4-4$; $w=1,2,3$ are character sums over $\mu_4$). Hence $\mathrm{Rep}_X(4)\oplus\mathrm{Rep}_Y(4)$ is direct (4-dimensional) and meets $\mathrm{Rep}_Z(4)$ in the single line $\mathbb C(\delta_0+\delta_4)$, and cyclically. So the functional on $\mathrm{Sym}^4$ that kills $\mathrm{Rep}_X+\mathrm{Rep}_Y$ is, up to scale, $v\mapsto v(4)-v(0)$. The same computation as route 10's dual basis, with $A(z)=\sum_wa_wz^w$ vanishing on $\mu_4$, forces $A=c(z^4-1)$. This functional is realised on all of $(\mathbb C^2)^{\otimes4}$ by the **stabilizer bra** $F_Z=\bra{1111}-\bra{0000}$. By Clifford covariance ($H^{\otimes4}$, $(SH)^{\otimes4}$ permute the six points) the other two are $F_X=\bra{-}^{\otimes4}-\bra{+}^{\otimes4}$ and $F_Y=\bra{-i}^{\otimes4}-\bra{+i}^{\otimes4}$, up to phases. $F_P$ kills $\mathrm{Rep}_{P'}(4)$ for $P'\ne P$.

**3.3 Theorem Y4 (Proved).** Let $B$ be any 4 of the $m+4$ qubits ($m\ge1$). Every decomposition of $\mathrm{cat}_{m+4}$ into stabilizer states that are termwise $S_B$-symmetric has at least $3c_m$ terms. More generally, for **every** decomposition $\mathrm{cat}_{m+4}=\sum_kc_kw_k$,
$$\sum_k n_B(w_k)\ \ge\ 3c_m,\qquad n_B(w):=\#\{P\in\{Z,X,Y\}:\ (F_P)_Bw\ne0\}.$$
*Proof.* $(F_P)_B$ is a stabilizer bra on $B$, so $(F_P)_B\,\mathrm{cat}_{m+4}=\sum_kc_k(F_P)_Bw_k$ has at most $\#\{k:(F_P)_Bw_k\ne0\}$ terms. Direct evaluation with block splitting: $\bra{0000}\mathrm{cat}_{m+4}=\mathrm{cat}_m$ and $\bra{1111}\mathrm{cat}_{m+4}=-\mathrm{cat}_m$, so $F_Z\,\mathrm{cat}_{m+4}=-2\,\mathrm{cat}_m$. Summing amplitudes over even and odd $x_B$ gives $\bra{+}^{\otimes4}\mathrm{cat}_{m+4}\propto6i\,\mathrm{cat}_m+4(1+i)\mathrm{cat}^o_m$, $\bra{-}^{\otimes4}\mathrm{cat}_{m+4}\propto6i\,\mathrm{cat}_m-4(1+i)\mathrm{cat}^o_m$, so $F_X\,\mathrm{cat}_{m+4}\propto\mathrm{cat}^o_m$. The $Y$ case is the same computation after $(SH)^{\otimes4}$. Each has rank $c_m$. Sum over $P$. For aligned terms $n_B\le1$ by 3.2. $\square$

Sanity checks: $m=1,2,3,4$ give $\ge3,3,6,6$ for $\mathrm{cat}_5,\dots,\mathrm{cat}_8$, all tight. **This strengthens Theorem Y (route 10) from 5-blocks to 4-blocks.** At $m=5,6$ every decomposition of $\mathrm{cat}_9$ or $\mathrm{cat}_{10}$ with a termwise-symmetric 4-block has $\ge9$ terms. So in the Young-subgroup models of round 15, **every Young subgroup with a part of size $\ge4$ gives exactly QPG's 9**. A Young-symmetric rank-8 candidate for $\mathrm{cat}_{10}$ must have all parts $\le3$.

It also explains the halving of $\mathrm{cat}_6$ correctly. $\mathrm{cat}_6=\mathrm{glue}(\mathrm{cat}_5,\mathrm{cat}_3)$ is aligned on the 4-block of $\mathrm{cat}_5$, and the naive count $3\cdot c_3=6$ drops to $3=3c_2$ because the three codes on 4 qubits carry one relation (3.2), which lets the three copies shift by $\rho_P\otimes\xi$. On 5 qubits there is no relation (route 10), and the 4-block lower bound $3c_m$ equals the upper bound. **On 3-blocks the codes carry two relations** ($\mathrm{Rep}_X(3)\oplus\mathrm{Rep}_Y(3)=\mathrm{Sym}^3\supset\mathrm{Rep}_Z(3)$), and no kill functional exists, since every one vanishes identically. So blocks of size $\le3$ are the only symmetric place where copies can share.

**3.4 Theorem M (two splittings cannot share; Proved).** Let $B_1,B_2$ be blocks of size $4$ or $5$ with $B_1\cap B_2\ne\emptyset$. If every term of a decomposition of $\mathrm{cat}_{m+4}$ is termwise symmetric on $B_1$ or on $B_2$, then the decomposition has at least $3c_m$ terms.
*Proof.* Let $X$ be the part of the sum over the terms assigned to $B_1$, and $Y=\mathrm{cat}_{m+4}-X$ the rest. $X$ is $S_{B_1}$-invariant termwise and $\mathrm{cat}$ is fully symmetric, so $Y$ is $S_{B_1}$-invariant. It is also $S_{B_2}$-invariant (termwise). Two symmetric groups on intersecting sets generate $S_{B_1\cup B_2}$, so $X$ and $Y$ are $S_{B_1\cup B_2}$-invariant. Fix 4-sets $B_0\subseteq B_1$ and $B'_0\subseteq B_2$ and $\pi\in S_{B_1\cup B_2}$ with $\pi B'_0=B_0$. Then $\pi Y=Y$, and $\{\pi w\}$ is a decomposition of $Y$ termwise symmetric on $B_0$, with the same number of terms. Together with $X$'s terms this is a decomposition of $\mathrm{cat}_{m+4}$ termwise symmetric on $B_0$, and Y4 applies. $\square$

So the natural candidate family of the prompt, gluing across two splittings of $m+4$ with terms taken from both (e.g. $\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_5)$ on $\{1..5\}$ and on $\{5..9\}$ for $\mathrm{cat}_9$), **cannot go below $3c_m$**, however the terms are mixed and whatever the coefficients. The same holds for mixing a $(4)$-splitting ($\mathrm{glue}(\mathrm{cat}_5,\mathrm{cat}_{m+1})$, 4-block) with a $(5)$-splitting ($\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_m)$, 5-block) whose blocks meet. (For $m$ odd the $(4)$-splitting also costs $3c_{m+1}=3c_m$, by pairing.) The only direct sharing is through terms aligned on both blocks, and those are the 9-qubit repetition-code states (fully symmetric). They cannot carry $\mathrm{cat}_9$, which lies beyond the mod-4 wall.

**3.5 What a sub-QPG decomposition must look like (Proved necessary conditions).** Suppose $\mathrm{cat}_{m+4}=\sum_{k\le r}c_kw_k$ with $r=3c_m-\delta$, $\delta\ge1$. Then:
1. For **every** 4-set $B$: $\sum_k(n_B(w_k)-1)\ge\delta$. So some term is seen by at least two of the three GHZ-difference bras $\bra{p_-}^{\otimes B}-\bra{p_+}^{\otimes B}$. A term is seen by at most one iff (up to the $P$ that sees it) $\bra{0000}_Bw=\bra{1111}_Bw$ and $\bra{++++}_Bw=\bra{----}_Bw$, and so on. Aligned terms are such. Generic full-support terms have $n_B=3$.
2. No 4-set is termwise-symmetric for all terms (Y4), and there are no two intersecting 4- or 5-sets covering all terms (M).
3. For $\mathrm{cat}_{10}$ at $r=8$ (the target): if $c_9\ge8$, no term has a single-qubit $Z$ stabilizer (its projection is $\mathrm{cat}_9$). Unconditionally, no term has a stabilizer anticommuting with $Z^{\otimes10}$.
4. By Lemma P: a $\mu_8$-phased 8-term decomposition of $\mathrm{cat}_9$ would already give $c_{10}\le8$. So the cleanest constructive target is **$\mathrm{cat}_9$ with 8 terms and $\mu_8$ phases, with no termwise-symmetric 4-block and no two-block cover**. For example, terms symmetric only under a Young subgroup with parts $\le3$, such as $S_3\times S_3\times S_3$ on $9$ qubits.

**3.6 The $S_3^3$ model for $\mathrm{cat}_9$ (Sketch, negative).** By 3.1 every termwise $S_3^3$-symmetric term is $(\mathrm{Enc}_{P_1}\otimes\mathrm{Enc}_{P_2}\otimes\mathrm{Enc}_{P_3})t$ with $t$ a 3-qubit stabilizer state and $P_i\in\{Z,X,Y\}$ (27 types). Using $\mathrm{Sym}^3=\mathrm{Rep}_X\oplus\mathrm{Rep}_Y$ and the DFT on $\mathbb Z_4$ ($\omega^w=\sum_{\zeta\in\mu_4}\hat a_\zeta\zeta^w$ on $w=0..3$, all four $\hat a_\zeta\ne0$), $u_{\pm\omega}^{\otimes3}$ has nonzero components in both $\mathrm{Rep}_X$ and $\mathrm{Rep}_Y$. So in the $\{X,Y\}^3$-type representation $\mathrm{cat}_9$ has 8 nonzero type-components, each a two-point Waring sum of product states in $(\mathbb C^2)^{\otimes3}$. The $Z$-types give two relations per block with which to shift. Each type-component that is not killed costs $\ge1$ term, and killing a component by a shift costs a $Z$-type term with the same outer structure. I could not make the shift bookkeeping come out below 9 by hand. I expect the model's value to be $\ge9$ (Heuristic, 60%); a small linear-algebra computation (27 types, $3$-qubit stabilizer states) would settle it.

### 2026-09-19, entry 4: lower side beyond $c_9\ge7$; the precise missing lemmas

Known now: $7\le c_9\le c_{10}\le9$ (Theorem L), G predicts $9,9$.

**4.1 Why $c_9\ge8$ is not a vocabulary statement (Proved).** At rank $7$ every Pauli class of Lemma K is cheap: $\Pi_{Z_1}\mathrm{cat}_9=\ket0\mathrm{cat}_8$ has rank 6; $\chi(\mathrm{cat}_s\otimes\mathrm{cat}_{9-s})=6$ for $s=2,3,4$ (between $c_7$ and $c_sc_{9-s}\le6$); the pair classes have rank 6. And $\ket{0^9}$ has *only* $Z$-type stabilizers, all of projected rank exactly 6. So a rank-7 decomposition containing $\ket{0^9}$ passes every single-kill test. What remains is the lifting condition over $\Pi_{-Z_1}$. The other six terms restricted to $x_1=1$ must be an **optimal** decomposition of $\mathrm{cat}^o_8\cong\mathrm{cat}_8$. Their $x_1=0$ slices (Pauli partners $\lambda_kP_ka_k$, or nothing) must add up to $\mathrm{cat}_8-c\ket{0^8}$. That needs knowledge of all optimal decompositions of $\mathrm{cat}_8$. This is exactly the step that took $c_7$ from the recursion's 4 to the true 6, and it was done by computer.

**4.2 The minimal extra lemmas (precise statements).**
- **(K2) Two-kill lemma for $\mathrm{cat}_9$ (Conjecture).** In every 7-term decomposition of $\mathrm{cat}_9$ some signed Pauli of type (2) or (3) stabilizes two terms. This implies $c_9\ge8$, since the projection kills two terms and still has rank $\ge c_7=6$. Equivalently: the "private" type-(2)/(3) stabilizers of seven terms cannot all be distinct *and* be compatible with optimal decompositions of $\mathrm{cat}_8$ in the lift of 4.1.
- **(R8) Rigidity of $\mathrm{cat}_8$ (Conjecture).** Every optimal (6-term) decomposition of $\mathrm{cat}_8$ is termwise symmetric on some 4-block, i.e. it is QPG's $\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_4)$ up to the $\rho_P\otimes\xi$ shifts. (R8) would make the lift in 4.1 a finite hand computation: the six terms are then of known shape, and the $x_1=0$ residual can be tested against Y4's bras. I expect (R8)+Y4 to give $c_9\ge8$ by hand, but I have not carried it out.
- **(F) Fibonacci recursion (Conjecture).** $c_m\ge c_{m-2}+c_{m-4}$ for $m\ge5$. It holds on all data ($3\ge3$, $3\ge3$, $6\ge5$, $6\ge5$). It is **consistent with G, with equality exactly at $m\equiv1,2\pmod4$** ($2\cdot3^{\ell-1}+3^{\ell-1}=3^\ell$), and at $m=9,10$ it gives $c_9,c_{10}\ge6+3=9$, i.e. G at $m=5,6$. The general form implies $c_m\ge\varphi^{m/2-O(1)}$, i.e. $\alpha\ge\frac12\log_2\varphi\approx0.347$, an exponential lower bound. So (F) in general is as hard as the main lower-bound problem (route 10, Theorem U). Only its $m=9$ instance is a finite question. Mechanistically (F) says: some Pauli projection that leaves rank $\ge c_{m-2}$ kills $c_{m-4}$ terms at once. In the QPG decomposition of $\mathrm{cat}_6$, $\Pi_{-X_1X_2}$ kills exactly $E_6$ ($=c_2$ terms) and leaves $K_6$ and the GHZ term ($=c_4$).

**4.3 What Theorem L already buys against G.** Combined with Lemma P and Theorem Y4:
$$c_{10}\le8\ \Longrightarrow\ 7\le c_9\le8,$$
and conversely a $\mu_8$-phased $c_9\le8$ implies $c_{10}\le8$. So the only way to beat QPG through cats at $m\le10$ is a decomposition of $\mathrm{cat}_9$ with 7 or 8 terms, no termwise-symmetric 4-block, and (for the easy transfer) $\mu_8$ phases.

## Summary of claims

| # | claim | status |
|---|---|---|
| 1.1 | $g_{n+1}=g_n\otimes\ket0+i\,(Dg_n)\otimes\ket1$ with $D=e^{-i\pi(1-Z^{\otimes n})/4}$ (Clifford; the sign in the exponent is $-$) | Proved |
| 1.2 | For odd $m$: $\mathrm{cat}^o_m=i^{(m+1)/2}X^{\otimes m}\overline{\mathrm{cat}_m}$; no Pauli relation for even $m$ | Proved |
| P | $c_{m+1}\le\chi_8(\mathrm{cat}_m)$ for odd $m$ (conjugation lift); $\chi_8$ has exact pairing, is gluing-submultiplicative, and $c\le c^8\le2c$ | Proved |
| P2 | Pairing for $j\le4$ is an instance of P (QPG coefficients are $\mu_8$-phased) | Proved |
| P' | $\chi_8(T^{\otimes3})=4>3$: the $\mu_8$ condition is not automatic | Proved (uses $\chi(T^{\otimes4})=4$) |
| ConjP | $\chi_8(\mathrm{cat}_m)=c_m$ for odd $m$, which gives pairing for all $j$ | Conjecture |
| K, V, L | Pauli classes (anticommuting, $Z$-type, $X$-weight 2) project $\mathrm{cat}_m$ to rank $\ge c_{m-2}$; every stabilizer state has one; hence $c_m\ge c_{m-2}+1$ | Proved |
| L1 | $c_9\ge7$, $c_{10}\ge7$; $\chi(\mathrm{cat}_9)\le6$ impossible; $\chi(T^{\otimes9}),\chi(T^{\otimes10})\ge8$; no code state of gain 7 beats QPG | Proved (uses the note's computer-assisted $c_7=6$) |
| Y4 | Termwise-symmetric 4-block $\Rightarrow r\ge3c_m$; for all decompositions $\sum_kn_B(w_k)\ge3c_m$ with explicit GHZ-difference bras | Proved |
| M | Two intersecting 4/5-blocks covering all terms $\Rightarrow r\ge3c_m$: two-splitting families cannot beat QPG | Proved |
| 3.6 | $S_3^3$-model for $\mathrm{cat}_9$ likely $\ge9$ | Heuristic |
| K2, R8, F | minimal extra lemmas for $c_9\ge8$ / $c_9\ge9$ | Conjecture |

## Small computations that would settle the next questions (not run)

1. $\chi_8(\mathrm{cat}_9)\le8$? That is a search over $\mu_8$-phased decompositions of $\mathrm{cat}_9$ with no termwise-symmetric 4-block. It is equivalent in effect to $c_{10}\le8$.
2. (R8): classify optimal decompositions of $\mathrm{cat}_8$ (6 terms, 7-qubit picture), then run the single lift of 4.1 for $c_9\ge8$.
3. The $S_3^3$ model of 3.6 (27 types, 3-qubit stabilizer cores): tiny linear algebra.

## Verdict

- **Best concrete outcomes (all Proved, by hand):**
  1. **$c_m\ge c_{m-2}+1$ for all $m$, hence $c_9\ge7$ and $c_{10}\ge7$** (given the note's $c_7=6$). This kills the brief's target $\chi(\mathrm{cat}_9)\le6$, closes gain 7 for code states, and gives $\chi(T^{\otimes9}),\chi(T^{\otimes10})\ge8$. Mechanism: every stabilizer state has a $Z$-type, an anticommuting or an $X$-weight-2 stabilizer, and all three classes project $\mathrm{cat}_m$ onto a Clifford image of something containing $\mathrm{cat}_{m-2}$.
  2. **Pairing is a conjugation lift.** For odd $m$, $\mathrm{cat}_{m+1}=\mathrm{cat}_m\ket0+i^{(m+1)/2}X^{\otimes m}\overline{\mathrm{cat}_m}\ket1$, so $c_{m+1}\le\chi_8(\mathrm{cat}_m)$. Pairing holds exactly for $\mu_8$-phased ranks, and for $j\le4$. In general it reduces to Conjecture P. A $\mu_8$-phased 8-term decomposition of $\mathrm{cat}_9$ would beat QPG.
  3. **Theorem Y4 / M.** A termwise-symmetric 4-block, or two intersecting symmetric blocks covering all terms, forces $\ge3c_m$. The "mixed splittings" family cannot beat QPG. Symmetric sharing can only live on blocks of size $\le3$.
- **No construction beating QPG.** No hand candidate below $3c_m$ survived.
- **Confidence:** Theorem L and $c_9\ge7$: 90% (short, every case checked; the only external input is $c_7=6$). Lemma P and its corollaries: 92%. Y4/M: 85%. That anything here beats $0.3963$: 0%. That G holds at $m=5,6$ ($c_9=c_{10}=9$): 65% (up from route 10's 60%; the natural cheap families are now all excluded).
