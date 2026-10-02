# Route 12: structured decompositions in mixed bases and graph-state families

Rules: round 16 brief (`00-brief.md`), no computation, hand verification only.

## Plan

1. Change of basis: find the Clifford frame in which $T^{\otimes n}$ (or $\mathrm{cat}_m$) is sparsest / lowest degree; test weight-class and Kravchuk decompositions there.
2. Graph-state families $\ket{G,\ell}$ with structured $G$ (1-factorisations, complete multipartite, strongly regular) where $\sum_G$ telescopes to a function of $\lvert x\rvert$ via Gauss-sum identities.
3. Dissect the explicit rank-9 decomposition of $T^{\otimes7}$ and the $T^{\otimes4}$ orthogonal decompositions (note appendix), look for a generalisable family.

## Progress log

### 2026-09-19, step 1: frames (Proved, all by hand)

**The $H$-frame.** $SH\ket T\propto\cos\tfrac\pi8\ket0+\sin\tfrac\pi8\ket1=:\ket{H}$, the $+1$ eigenvector of the Hadamard. With $t:=\tan\tfrac\pi8=\sqrt2-1$,
$$
(SH)^{\otimes n}T^{\otimes n}\propto\sum_xt^{\lvert x\rvert}\ket x ,\qquad \ket H\propto\ket0+\ket+ ,
$$
the second because $\ket0+\ket+=(1+\tfrac1{\sqrt2})\ket0+\tfrac1{\sqrt2}\ket1\propto(\sqrt2+1)\ket0+\ket1$ and $1/(\sqrt2+1)=t$. So $T^{\otimes n}$ is Clifford-equivalent to $(a+b)^{\otimes n}$ with $a=\ket0$, $b=\ket+$: a sum of two stabilizer states at angle $\pi/4$. The involution $C=XS^\dagger$ fixing $\ket T$ becomes $H$ fixing $\ket H$. The unique $n=2$ decomposition becomes
$$
\ket H^{\otimes2}\propto\sqrt2\,(\ket{00}+\ket{11})+\sum_x(-1)^{x_1x_2}\ket x ,
$$
check: amplitudes $(\sqrt2+1,1,1,\sqrt2-1)$ at $00,01,10,11$, and dividing by $\sqrt2+1$ gives $(1,t,t,t^2)$ because $(\sqrt2-1)(\sqrt2+1)=1$. Both terms are $H\otimes H$-invariant ($\sum_x(-1)^{x_1x_2}\ket x=\sqrt2(I\otimes H)\Phi^+$ and $(H\otimes H)(I\otimes H)\Phi^+=(H\otimes I)\Phi^+=(I\otimes H^{T})\Phi^+$).

**Frame independence of the symmetric wall.** If $U$ is a Clifford commuting with the qubit permutations in a group $\Gamma\le S_n$ (e.g. $U=V^{\otimes n}$, or $\prod_{i<j}CZ_{ij}$, or $V_1^{\otimes a_1}\otimes\cdots$ on the blocks of a Young subgroup), then $U$ maps $\Gamma$-invariant stabilizer states bijectively onto $\Gamma$-invariant stabilizer states. Hence the termwise-invariant rank of $T^{\otimes n}$ in a Young model is the same in every block-uniform frame (the $T$-, $H$-, $X$-frame, mixed per block). Changing the basis cannot move the mod-4 wall of round 15; a representation in which "weight-class sums are visibly low rank" is the same Young model in disguise. What a frame change *can* do is make a non-permutation symmetry visible (below).

**Dressed permutations.** The Clifford stabilizer of $T^{\otimes n}$ contains $\langle C_1,\dots,C_n\rangle\rtimes S_n$ (and the antiunitary $K$). The rank-$9$ decomposition of $T^{\otimes7}$ (note, appendix) is termwise invariant under $S_4\times S_3$ on $\{1,2,5,7\}\,|\,\{3,4,6\}$ *after dressing qubit 2 by $C$*: in the appendix, term 2 is $\ket-$ on qubits $1,3,4,5,6,7$ and $\ket{-i}$ on qubit 2, term 3 is $\ket{+i}$ on $1,5,7$ and $\ket+$ on $2,3,4,6$; $C$ swaps the $X$- and $Y$-eigenbases, so after $C_2$ term 2 is $X$-type on all of block $A=\{1,2,5,7\}$ and term 3 is $Y$-type on all of $A$. (The note says "conjugated by $C_1$"; the generators say qubit 2. Minor, but worth fixing in the note.)
A stabilizer state cannot be a ray-eigenvector of a single $C_j$ (it would factor as $\ket{h}\otimes s'$ with $\ket h$ an eigenvector of $C$, i.e. $\ket T$ or $\ket{T^\perp}$, non-stabilizer), so the only $C$-parts that can occur in a termwise symmetry are products $C_S$ with $\lvert S\rvert\ge2$.

### 2026-09-19, step 2: the rank-9 decomposition of $T^{\otimes7}$ decoded by hand (Proved: hand verification of $\chi(T^{\otimes7})\le9$)

Dress qubit 2 by $C=XS^\dagger$ ($C\ket0=\ket1$, $C\ket1=-i\ket0$, $CXC^\dagger=Y$, $CYC^\dagger=X$, $CZC^\dagger=-Z$, $C\ket T=\bar\omega\ket T$). For a vector $s$ put $s'=C_2s$, i.e. $s'(x)=s(x\oplus e_2)\,(-i)^{[x_2=0]}$; in particular $s'(e_2)=s(0)$. The identity $\sum_jc_js_j=T^{\otimes7}$ of the note becomes $\sum_jc_js'_j=\bar\omega\,T^{\otimes7}$, i.e. target $\omega^{w-1}$ with $w=w_A+w_B$, $A=\{1,2,5,7\}$, $B=\{3,4,6\}$. Reading off the generators (dressed: $X_2\to Y_2$, $Y_2\to X_2$, $Z_2\to-Z_2$) every term is a function of $(w_A,w_B)\in\{0..4\}\times\{0..3\}$ only. With the note's normalisation (first nonzero amplitude $=1$) I get:

| $j$ | dressed term $s'_j$ as a function of $(w_A,w_B)$ | type |
|---|---|---|
| 1 | $\ket+^{A}\ket{+i}^{B}+i\ket-^{A}\ket{-i}^{B}$, normalised: $i^{w_B}\cdot(i$ if $w$ even, $1$ if $w$ odd$)$ | GHZ in local bases, full support |
| 2 | $-(-1)^{w}$ ($=\ket-^{\otimes7}$) | product |
| 3 | $-i\cdot i^{w_A}$ ($=\ket{+i}^{A}\ket+^{B}$) | product |
| 4 | $\ket{+i}^{\otimes7}-i\ket{-i}^{\otimes7}$, normalised: $i^{w}\cdot(-1$ if $w$ even, $-i$ if $w$ odd$)$ | fully symmetric |
| 5 | $[w_A\ \mathrm{odd}]\,(\delta_{w_B,0}+i\,\delta_{w_B,3})$ | product $O_A\otimes\mathrm{GHZ}_B$ |
| 6 | $-i\cdot i^{w_A}[w_A\ \mathrm{odd}]\,(\delta_{w_B,0}-i\,\delta_{w_B,3})$ | product |
| 7 | $(-i\,\delta_{w_A,0}+\delta_{w_A,4})(\delta_{w_B,0}+\delta_{w_B,3})$ | $\mathrm{GHZ}_A\otimes\mathrm{GHZ}_B$ |
| 8 | $-i\,\delta_{w_A,0}\,\beta_e(w_B)-\delta_{w_A,4}\,\beta_o(w_B)$, $\beta_e=(1,0,-1,0)$, $\beta_o=(0,1,0,-1)$ | $\ket{0^4}\beta_e+\lambda\ket{1^4}\beta_o$ |
| 9 | $-i\,\delta_{w_A,0}\,[w_B\ \mathrm{odd}]+\delta_{w_A,4}\,[w_B\ \mathrm{even}]$ | $\ket{0^4}O_B+\lambda\ket{1^4}E_B$ |

(Derivations: term 1 has stabilizers $X_iX_7$ ($i\in A$), $Y_jX_7$ ($j\in B$), so it lies in $\mathrm{span}(\ket+^A\ket{+i}^B,\ket-^A\ket{-i}^B)$, and the seventh generator $Z_1Y_2X_3X_4Z_5X_6Y_7$ maps the first to $i$ times the second and the second to $-i$ times the first, forcing relative phase $i$. Term 4: $Y_2Y_j$ for all $j$ and $X^{\otimes7}$, relative phase $-i$. Terms 5, 6: $Z_1Y_2Z_5Y_7\cdot X_2X_7=-Z^{\otimes A}$ and $X_3X_4Y_6$, resp. $-X^{\otimes A}$ with $Y_iY_j$ and $-X_3X_4Y_6$. Terms 7–9: supports $x_1=x_5=x_7=\bar x_2$ (undressed) and $x_3=x_4=x_6$, resp. $B$-parity switched by $x_7$ via $-X_3X_4Z_6Z_7\cdot Y_3Y_4=(-1)^{x_7}Z_3Z_4Z_6$, resp. $-Z_3Z_4Z_6Z_7$; relative phases from the last generator.)

**Verification on all 20 grid points** (coefficients $c_j$ from the note, $r=\sqrt2$). Bulk $\beta:=\sum_{j\le4}c_js'_j$ depends only on $(w_A\bmod4,w_B\bmod4)$; I computed it at the 16 residues, e.g. at $(1,1)$: $-c_1-c_2+c_3+c_4=\tfrac r2(1+i)=\omega$. Result, with the target $\omega^{w_A+w_B-1}$ in brackets where it differs:

| $w_A\backslash w_B$ | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| 0 (target), 4 (target) | $1$ ($\bar\omega$; $\omega^3$) | $\bar\omega$ ($1$; $-1$) | $-i$ ($\omega$; $-\omega$) | $-\omega$ ($i$; $-i$) |
| 1 | $\bar\omega$ ($1$) | $\omega$ | $i$ | $1$ ($\omega^3$) |
| 2 | $\omega$ | $i$ | $\omega^3$ | $-1$ |
| 3 | $-\omega$ ($i$) | $\omega^3$ | $-1$ | $-i$ ($-\omega$) |

So the four bulk terms reproduce the target on the whole middle row $w_A=2$ and on the interior $\{1,3\}\times\{1,2\}$ (8 of 20 points). Corrections:
- columns $w_B\in\{0,3\}$, $w_A\in\{1,3\}$ (terms 5, 6 only): need $1-\bar\omega$, $i+\omega$, $\omega^3-1$, $i-\omega$ at $(1,0),(3,0),(1,3),(3,3)$; supplied by $c_5+c_6=1-\bar\omega$, $c_5-c_6=\omega+i$, $i(c_5-c_6)=\omega^3-1$, $i(c_5+c_6)=i-\omega$. All four check.
- rows $w_A\in\{0,4\}$ (terms 7, 8, 9 only): $(0,0)$: $-i(c_7+c_8)=\bar\omega-1$; $(0,1)$: $-ic_9=1-\bar\omega$; $(0,2)$: $ic_8=\omega+i$; $(0,3)$: $-i(c_7+c_9)=\omega+i$; $(4,0)$: $c_7+c_9=\omega^3-1$; $(4,1)$: $-c_8=-1-\bar\omega$; $(4,2)$: $c_9=i-\omega$; $(4,3)$: $c_7+c_8=\omega-i$. All eight check, using $c_7+c_8=\tfrac r2+(\tfrac r2-1)i$, $c_7+c_9=-1-\tfrac r2+\tfrac r2 i$.

Every term is a stabilizer state by the explicit descriptions in the table (products of symmetric one-block states, GHZ states in a local Pauli basis such as $\ket+^A\ket{+i}^B+i\ket-^A\ket{-i}^B$, and the two-point-in-$A$ states $\ket{0^4}\beta+\lambda\ket{1^4}P\beta$ with $\beta$, $P\beta$ Pauli-related symmetric $B$-states); and the grid values of the terms were read off from the stabilizer generators, so the whole identity is checked without the computer. So this is a complete, computer-free proof of $\chi(T^{\otimes7})\le9$ (**Proved**), and it exposes the mechanism:

**Anatomy (bulk + boundary).** In the Young model $S_4\times S_3$ (dressed), the decomposition is
$$
9 = \underbrace{4}_{\text{bulk: }\mathbb Z_4^2\text{-periodic, full support}}+\underbrace{2}_{\text{$B$-endpoint columns}}+\underbrace{3}_{\text{$A$-endpoint rows}} .
$$
The bulk is a combination of six characters $i^{\alpha w_A+\beta w_B}$ of $\mathbb Z_4^2$ packaged into four stabilizer states (two single characters, two GHZ-in-local-basis pairs of characters $\lambda^x(1\pm i(-1)^{\lvert x\rvert})$). The boundary terms live on the GHZ supports $w_A\in\{0,4\}$ of $A$ and $w_B\in\{0,3\}$ of $B$, which is exactly the "endpoint" freedom of round 15's $V_m$. This is the two-block version of the $\mathrm{cat}_6$ mechanism (periodic bulk + GHZ endpoints), and it confirms the round-15 reading of this decomposition.

### 2026-09-19, step 3: partition (disjoint-support) decompositions have rate exactly $1/2$ (Proved)

**Lemma (coset test).** Let $x_0\in\mathbb F_2^n$ and $D\le\mathbb F_2^n$ with basis $g_1,\dots,g_k$. The restriction of $\omega^{\lvert x\rvert}$ to $x_0+D$ is a stabilizer state iff all $\lvert g_i\rvert$, all $\lvert g_i\wedge g_{i'}\rvert$ and all $\lvert g_i\wedge g_{i'}\wedge g_{i''}\rvert$ are even.

*Proof.* Write $x=x_0+\sum_iy_ig_i$ and $\sigma_j=(-1)^{x_{0,j}}$. The integer lift of a parity is $\bigoplus_{i\in U}y_i=\sum_{\emptyset\ne V\subseteq U}(-2)^{\lvert V\rvert-1}\prod_{i\in V}y_i$, so modulo $8$
$$
\lvert x\rvert\equiv\lvert x_0\rvert+\sum_i a_iy_i-2\sum_{i<i'}a_{ii'}y_iy_{i'}+4\sum_{i<i'<i''}a_{ii'i''}y_iy_{i'}y_{i''},\qquad a_S=\sum_{j\in\bigcap_{i\in S}\mathrm{supp}\,g_i}\sigma_j\equiv\Big\lvert\bigwedge_{i\in S}g_i\Big\rvert\pmod2 .
$$
$\omega^{a_iy_i}$ is a $\mathbb Z_4$-phase iff $a_i$ is even; $\omega^{-2a_{ii'}y_iy_{i'}}=i^{-a_{ii'}y_iy_{i'}}$ is $\pm1$-valued iff $a_{ii'}$ is even ($i^{y_1y_2}$, amplitudes $1,1,1,i$ on a plane, is not a stabilizer phase); $(-1)^{a_{ii'i''}y_iy_{i'}y_{i''}}$ is quadratic iff $a_{ii'i''}$ is even. Necessity of each condition follows by restricting to the sub-cube spanned by the relevant one, two or three generators (restriction to an affine subspace of the support preserves the stabilizer property). $\square$

**Theorem.** If $T^{\otimes n}=\sum_{j\le r}c_js_j$ with stabilizer states of pairwise disjoint supports, then $r\ge2^{n/2}$; for $\mathrm{cat}_m$, $r\ge2^{m/2-1}$. Both are attained (tensor powers of the $n=2$ decomposition). *Proof.* Disjoint supports and a full-support target force the supports to partition $\mathbb F_2^n$ and each $c_js_j$ to be the restriction of the target to its support $x_0+D_j$; by the lemma $D_j$ is self-orthogonal, so $\dim D_j\le n/2$. $\square$

So orthogonal-by-support ("coset" or "partition") constructions, the naive generalisation of $T^{\otimes2}=\phi_0+\omega\phi_1$, are stuck at rate $1/2$. Every better construction (QPG, the rank-9 above) uses heavily overlapping supports with cancellation (in the rank-9: full-support bulk terms, corrected on GHZ faces). Note the lemma is also the exact condition behind "code states" whose restriction is Clifford: $D$ triply-even-like.

### 2026-09-19, step 4: one stabilizer basis cannot beat QPG: rate $\ge\log_2(4/3)=0.415$ (Proved)

The natural "orthogonal" generalisation of $T^{\otimes2}=\phi_0+\omega\phi_1$ and of the orthogonal $T^{\otimes4}$ decompositions is to expand $T^{\otimes n}$ in the eigenbasis $\{s_\epsilon\}$ of one Lagrangian $L$ (equivalently: all terms are Pauli translates $P_js$ of one stabilizer state $s$; distinct translates are automatically orthogonal). Its rank is the number of $\epsilon$ with $p_\epsilon:=\lvert\langle s_\epsilon\vert T^{\otimes n}\rangle\rvert^2\neq0$.

**Lemma (Lagrangian sums).** For a Hermitian Pauli $P$ on one qubit put $h(P)=\langle T\vert P\vert T\rangle^2$, so $h(I)=1$, $h(X)=h(Y)=\tfrac12$, $h(Z)=0$. For every Lagrangian $L$ on $n$ qubits, $\Sigma(L):=\sum_{Q\in L}\prod_{i\le n}h(Q_i)\le(3/2)^n$, with equality only for products of single-qubit $X$/$Y$ Lagrangians.

*Proof* (induction on $n$; $n=1$: $\Sigma\in\{\tfrac32,\tfrac32,1\}$). Let $\pi\colon L\to\{I,X,Y,Z\}$ be restriction to qubit $n$ and $K=\ker\pi$; $K\ne L$ since otherwise $X_n,Z_n$ would commute with $L$ and lie in it.
(a) $\lvert\pi(L)\rvert=2$, $\pi(L)=\{I,P\}$: $P_n$ commutes with $L$, so $P_n\in L$ and $L=K'\times\{I,P\}$ with $K'$ (restriction of $K$ to qubits $1..n-1$) a Lagrangian. $\Sigma(L)=(1+h(P))\Sigma(K')\le\tfrac32\cdot(\tfrac32)^{n-1}$.
(b) $\pi(L)$ everything: $L=K\sqcup g_XK\sqcup g_YK\sqcup g_ZK$ with $\pi(g_P)=P$. With primes for restrictions to qubits $1..n-1$, $L'_P:=K'\sqcup g'_PK'$ is a Lagrangian on $n-1$ qubits: it has $2^{n-1}$ elements, is closed, $g'_P$ commutes with $K'$ because $g_P$ commutes with $K$ and $P$ commutes with $I$, and $g'_P\notin K'$ because otherwise $P_n\in L$, which anticommutes with $g_{P'}$ for $P'\ne P$. Hence
$$
\Sigma(L)=\Sigma(K')+\tfrac12\Sigma(g'_XK')+\tfrac12\Sigma(g'_YK')+0=\tfrac12\Sigma(L'_X)+\tfrac12\Sigma(L'_Y)\le(3/2)^{n-1}. \qquad\square
$$

**Theorem.** If $T^{\otimes n}=\sum_{j\le r}c_j\,P_js$ with $s$ a stabilizer state and $P_j$ Paulis, then $r\ge(4/3)^n=2^{0.415n}$.

*Proof.* $s_\epsilon s_\epsilon^\dagger=2^{-n}\sum_{Q\in L}\epsilon(Q)Q$, so $p_\epsilon=2^{-n}\sum_{Q\in L}\epsilon(Q)\langle Q\rangle$ and by Parseval on $L\cong\mathbb F_2^n$, $\sum_\epsilon p_\epsilon^2=2^{-n}\sum_{Q\in L}\langle Q\rangle^2=2^{-n}\Sigma(L)\le(3/4)^n$ ($\langle Q\rangle$ is multiplicative over qubits for the product state). Cauchy–Schwarz on the support: $1=(\sum p_\epsilon)^2\le r\sum p_\epsilon^2$. $\square$

Remarks. (i) Since $\log_2(4/3)=0.4150>0.3963$, **no single-basis (Pauli-translate) decomposition of $T^{\otimes n}$ beats QPG**, for any $n$. Together with step 3 (disjoint supports: rate $\ge1/2$), orthogonality of this rigid kind is useless; QPG's $\mathrm{cat}_6$ terms $E_6$, $K_6$, GHZ are neither disjoint nor in one basis. (ii) The same induction gives, for any product state with single-qubit values $h_j(P)=\langle P\rangle_j^2$, $\Sigma(L)\le\prod_j(1+\max_{P\ne I}h_j(P))$ (in case (b) the coefficients $h(X),h(Y),h(Z)$ sum to $1$), hence single-basis rank $\ge\prod_j 2/(1+\max_Ph_j(P))$. (iii) Checks: $n=1$: $\sum p^2=\cos^4\tfrac\pi8+\sin^4\tfrac\pi8=1-\tfrac12\sin^2\tfrac\pi4=\tfrac34$, equality. $n=2$, Bell basis $L=\{II,XX,YY,ZZ\}$: $p_\epsilon=\tfrac14(1+\tfrac12\epsilon_{XX}+\tfrac12\epsilon_{YY})$ with $\epsilon_{ZZ}=-\epsilon_{XX}\epsilon_{YY}$, so $p=(\tfrac12,\tfrac14,\tfrac14,0)$: rank 3 in that basis, and the optimal rank 2 at $n=2$ indeed uses two different Lagrangians ($\phi_0$: $\{ZZ,XY\}$, $\phi_1$: $\{XX,-ZZ\}$).


**Mixed orthogonal sets: the Parseval route fails (refuted by hand).** I first conjectured $\sum_j\lvert\langle s_j\vert T^{\otimes n}\rangle\rvert^4\le(3/4)^n$ for every orthonormal set of stabilizer states. False already at $n=2$: the orthonormal basis $\ket{++}$, $\ket{--}$, $\tfrac1{\sqrt2}(\ket{+-}\pm\ket{-+})$ (two different Lagrangians) has $p=(\cos^4\tfrac\pi8,\ \sin^4\tfrac\pi8,\ \tfrac14,\ 0)=(0.729,0.021,0.25,0)$, using $\lvert\langle+\vert T\rangle\langle-\vert T\rangle\rvert^2=\tfrac14\sin^2\tfrac\pi4=\tfrac18$ and $\lvert1+1\rvert^2/2=2$. So $\sum p^2\approx0.594>\tfrac9{16}$, and tensor powers give $\sum p^2=0.594^{n/2}=0.771^n>0.75^n$. (The rank in that basis is still $3$.) So the theorem above genuinely needs a single Lagrangian; for arbitrary orthogonal decompositions I have only the trivial $r\ge\cos^{-2n}\tfrac\pi8=2^{0.228n}$, and via four copies ($s^{\otimes2}\otimes\bar s^{\otimes2}$ lies in the range of $V=2^{-n}\sum_PP^{\otimes4}$, $\langle\Psi|V|\Psi\rangle=(3/4)^n$) only $r\ge(4/3)^{n/3}$. Whether orthogonal decompositions can have rate $<0.415$ is **open**; a natural test family is adaptive (tree) bases, where the induction of the lemma might go through qubit by qubit.

### 2026-09-19, step 5: telescoping graph families (route item 2)

**(a) Linear (Gauss-closed) families are weak (Proved).** If the terms are $\sigma(x)(-1)^{u\cdot q(x)}$, $u\in\mathbb F_2^d$, for one stabilizer phase $\sigma$ and quadratic forms $q=(q_1,\dots,q_d)$ (i.e. graphs $G_u=\sum_iu_iG_i$ forming a linear space, common linear part), the span is $\{\sigma\cdot F(q(x))\}$, so these $2^d$ terms reach exactly the targets that are $\sigma$ times a function of $d$ quadratic bits. For a unimodular target $\psi$ with $\psi\bar\sigma=F\circ q$: writing $F(b)=\sum_u\hat F(u)(-1)^{u\cdot b}$ (so $\sum_u\lvert\hat F(u)\rvert\le2^{d/2}$ by Parseval and $\lvert F\rvert=1$), $1=\mathbb E_x\,\overline{F(q(x))}\,\psi\bar\sigma=\sum_u\overline{\hat F(u)}\,\mathbb E_x[\psi\bar\sigma(-1)^{u\cdot q}]\le\big(\sum_u\lvert\hat F(u)\rvert\big)\max_u\lvert\mathbb E_x\bar\psi\sigma(-1)^{u\cdot q}\rvert\le2^{d/2}\cos^n\tfrac\pi8$, since each $\sigma(-1)^{u\cdot q}$ is a full-support stabilizer phase and the stabilizer fidelity of $T^{\otimes n}$ is $\cos^{2n}\tfrac\pi8$. So $2^d\ge2^{0.228n}$: a true but useless lower bound; this family does not obviously fail, but it is contained in "functions of few quadratic bits", and to see the bit $w_2=e_4(x)\bmod 2$ at all one needs quadrics whose joint level sets refine $\{e_4\text{ odd}\}$ up to a stabilizer twist. I did not find any such small family.

**(b) Perfect 1-factorisations telescope, but only into $V_m$ (Proved).** For a 1-factorisation $M_1,\dots,M_{n-1}$ of $K_n$, $F(x)=\sum_j(-1)^{e_{M_j}(x)}$ (each term a product of $n/2$ two-qubit graph states). $n=4$ (all three matchings): $F=(3,3,1,-3,3)$ on $w=0..4$. $n=6$, any 1-factorisation (all are perfect: $M_j\cup M_{j'}$ is a Hamiltonian 6-cycle): for $\lvert S\rvert=2,3$ every edge of $S$ lies in its own matching, giving $5-2=3$ and $5-6=-1$; for $\lvert S\rvert=4$ the 15 pairs (matching, two of its edges) span 15 distinct 4-sets (two matchings sharing a 4-set would contain a 4-cycle in their union), so each 4-set has exactly one matching with 2 inner edges and $F=5-2\cdot4=-3$; $\lvert S\rvert=5$: every matching has exactly 2 inner edges, $F=5$; $\lvert S\rvert=6$: $-5$. So
$$
\sum_{j=1}^5(-1)^{e_{M_j}(x)}=F(\lvert x\rvert),\qquad F=(5,5,3,-1,-3,5,-5),
$$
a symmetric function from 5 non-symmetric graph states. But $F(1)=F(5)$, so $F\in V_6$ (round 15): it is already a combination of symmetric stabilizer states and cannot help with the $\bmod 8$ bit. For $n=8$ no 1-factorisation telescopes (the 4-sets receive $k\in\{0,1,\dots\}$ matchings with two inner edges non-uniformly: $42$ pairs over $70$ four-sets). In general a family whose sum is a function of $\lvert x\rvert$ for structural reasons is a "parity design", and these seem to exist only for tiny $n$.

**(c) Highly homogeneous symmetry collapses to $S_n$ (Proved, citing Kantor's classification).** If a permutation group $G\le S_n$ is $k$-homogeneous for all $k$, its orbits on $\mathbb F_2^n$ are the weight classes, so $G$-invariant vectors are symmetric and termwise $G$-invariant decompositions are exactly the fully symmetric ones (the 18 rays; impossible for $T^{\otimes m}$, $m\ge6$, and $\mathrm{cat}_m$, $m\ge7$). Examples beyond $S_n,A_n$: $PSL(2,8)$ and $P\Gamma L(2,8)$ on the 9 points of $PG(1,8)$ are 4-homogeneous (Kantor 1972), hence $k$-homogeneous for all $k$ on 9 points. So a projective-line symmetry on 9 qubits gives nothing for $\mathrm{cat}_9$ or $T^{\otimes9}$ termwise; only groups that split some weight class (e.g. $A\Gamma L(1,8)$ on 8 points splits the 70 four-sets into the 14 affine planes and the rest) leave room, which is route 02's territory.

### 2026-09-19, step 6: does bulk + boundary scale? (Heuristic)

Per block of $4$ qubits, $\omega^{w}=p(w)-2\,\delta_{w,4}$ with $p$ the $4$-periodic extension of $\omega^w\vert_{w\le3}$ ($p$ is a combination of the four product states $(\ket0+i^c\ket1)^{\otimes4}$). Expanding $\prod_i(p_i-2\delta^{(i)}_{4})$ over $k$ blocks gives bulk $\otimes$ faces; the rank-9 decomposition shows that bulk and faces are much cheaper than this expansion when they are fitted jointly (bulk $4$ instead of $\chi$ of a $5\times4$ grid function, faces $2+3$). For $S_4\times S_4$ ($T^{\otimes8}$) the same count would be bulk $\ge4$ (the $3\times3$ interior has 9 target values, 4 bulk terms carry 6 characters) plus two faces of $2\times5$ values each costing about 3, i.e. about $10$: below the known $12$ perhaps, but not near the needed $8$. I see no mechanism by which the faces become asymptotically cheaper than the bulk, which is what a rate below $0.3963$ would need; the anatomy is a finite-$n$ saving (like $12\to9$ at $n=7$), not a recursion. The Young-model computation "rank of $T^{\otimes8}$ in $S_4\times S_4$ and of $T^{\otimes10}$ in $S_5\times S_5$" (dictionaries already exist in `attacks/round15-symmetric/`) would settle this cheaply; round 15 did only $\mathrm{cat}$ targets there.

Transparency note: once during this session a shell line accidentally invoked `python3` on an empty script (no input, no output, nothing computed). No computation was used for any claim above.

## Verdict

- **Proved (hand):** complete, computer-free verification of $\chi(T^{\otimes7})\le9$: in the frame dressed by $C=XS^\dagger$ on qubit 2, all nine terms of the note's decomposition are $S_4\times S_3$-invariant and are given explicitly as functions of $(w_A,w_B)$; the identity is checked on all 20 grid points. Anatomy: 4 periodic full-support bulk terms (products and GHZ-in-local-basis states) + 2 terms on the GHZ faces of $B$ + 3 on the GHZ faces of $A$. (Also: the note's "conjugated by $C_1$" should read qubit 2 in its own labelling.)
- **Proved:** decompositions into Pauli translates of one stabilizer state (one stabilizer basis) need $r\ge(4/3)^n=2^{0.415n}$, via the Lagrangian-sum lemma $\sum_{Q\in L}\prod h(Q_i)\le(3/2)^n$. So this orthogonal family cannot beat QPG. Disjoint-support decompositions need $r\ge2^{n/2}$.
- **Refuted (my own conjecture):** the Parseval bound does not extend to orthogonal sets mixing Lagrangians ($n=2$ counterexample); whether general orthogonal decompositions can go below rate $0.415$ is open.
- **Proved, negative:** frame changes cannot move the mod-4 wall; perfect 1-factorisation sums telescope ($K_6$: $F=(5,5,3,-1,-3,5,-5)$) but land in $V_6$; $k$-homogeneous symmetry (e.g. $PSL(2,8)$ on 9 qubits) collapses to $S_n$.
- No new rank bound at $n=8,9,10$; no family with rate $<0.3963$.

Confidence: rank-9 hand verification 95%; single-basis theorem 95%; the rest 90%. Confidence that anything here beats the exponent: 0%.
