# Round 20, angle 03: Galois labels for heterogeneous identities (2026-09-19)

**Plan.** (1) Recall the label theory of stabilizer rays and the pencil theorem (round 18 route 12, round 19 routes 03/04). (2) Extend labels from rays to *images* $F_j(T^{\otimes m})$: split $F_j(T^{\otimes m})=F_j(\mathrm{cat}_m)+\omega F_j(D_m)$ and $\kappa_j=a_j+\omega b_j$, get a 2-dim pencil per term. (3) For each $\lambda$, write the constraint "$\mathrm{cat}_n+\lambda D_n$ in the span of the twisted parts". (4) Count costs at special $\lambda$ against the patterns $\{4,5,6,6\}$, $\{5,5,5,6\}$. (5) Try to combine with descent. (6) Verdict.

No computation (brief rule).

## Entry 1 (2026-09-19): labels of images form a torsor; the twisted identity

**Normalisation.** Every stabilizer map is a scalar times a matrix with entries in $\mathbb Q(i)$ (its Choi state has amplitudes in $\{0,\pm1,\pm i\}$ up to a scalar). Write $F_j=\kappa_jG_j$ with $G_j$ a $\mathbb Q(i)$-matrix and $\kappa_j\in\mathbb Q(\omega)^\times$ (WLOG, Proved: for fixed $G_j$ the admissible $(\kappa_j)$ form an affine space cut out by linear equations over $\mathbb Q(\omega)$, since $G_j(T^{\otimes m_j})$ has entries in $\mathbb Q(\omega)$. It has a $\mathbb C$-point with all $\kappa_j\ne0$, hence is not contained in any hyperplane $\kappa_j=0$, hence has a $\mathbb Q(\omega)$-point off all of them. Same pattern, same maps). The label of term $j$ is the class
$$[\kappa_j]\in\Theta:=\mathbb Q(\omega)^\times/\mathbb Q(i)^\times .$$
Note $\sqrt2=\omega(1-i)$, so Hadamard-type normalisations have class $[\omega]$.

**Lemma 1.1 ($\Theta$ is the pencil, Proved).** Let $\pi_0:\mathbb Q(\omega)\to\mathbb Q(i)$, $x+\omega y\mapsto x$, applied coordinatewise. For $\theta=a+\omega b$,
$$\pi_0(\theta T^{\otimes m})=aC_m+ib\,D_m=a\,p^{(m)}_{ib/a}.$$
The map $\theta\mapsto\lambda(\theta)=ib/a$ is a bijection $\Theta\to\mathbb P^1(\mathbb Q(i))$. *Proof.* $\theta(C+\omega D)=aC+ibD+\omega(bC+aD)$, using $\omega^2=i$. Rescaling $\theta$ by $\mathbb Q(i)^\times$ rescales the vector. $\square$

Dictionary: $\theta=1\mapsto\lambda=0$ ($C_m$); $\theta=\omega\mapsto\infty$ ($D_m$); $\theta=1\pm\omega,1\pm i\omega\mapsto\lambda=\pm i,\mp1$ (the $\mu_4$ points). Route 12's ray label $-a_j/b_j$ corresponds to the point where $\theta\kappa_j\equiv\omega$, i.e. where the ray term drops out ($D_0=0$).

**Key observation.** The six stabilizer points are exactly the classes of the six overlaps $\langle s\vert T\rangle$ for single-qubit stabilizer bras: $\langle0\vert T\rangle=1$, $\langle1\vert T\rangle=\omega$, $\langle\pm\vert T\rangle\propto1\pm\omega$, $\langle\pm i\vert T\rangle\propto1\mp i\omega$. Put $\Sigma_1$ for this 6-set and $\Omega=\{1,[\omega]\}$, a subgroup of order 2 ($\omega^2=i$). Also $(1+\omega)(1-\omega)=1-i$, so $[1-\omega]=[1+\omega]^{-1}$, and $\omega(1+\omega)=i(1-i\omega)$. Hence $\Sigma_1=\Omega\cup\Omega[1+\omega]\cup\Omega[1+\omega]^{-1}$.

**Lemma 1.2 (twisted identity, Proved).** If $T^{\otimes n}=\sum_j\kappa_jG_j(T^{\otimes m_j})$, then for every $\theta\in\mathbb Q(\omega)^\times$
$$\pi_0(\theta T^{\otimes n})=\sum_jG_j\,\pi_0(\theta\kappa_jT^{\otimes m_j}).$$
*Proof.* Multiply by $\theta$ and apply $\pi_0$, which commutes with the rational $G_j$. $\square$

So in pencil language: **the point $\theta$ of the size-$n$ pencil is a sum of images of the points $\theta\kappa_j$ of the size-$m_j$ pencils.** Term $j$ acts on $\mathbb P^1$ by the Möbius map with matrix $\begin{pmatrix}a_j&ib_j\\b_j&a_j\end{pmatrix}$ (multiplication by $\kappa_j$), determinant $a_j^2-ib_j^2\ne0$ since $i$ is not a square in $\mathbb Q(i)$. It has no fixed point on $\mathbb P^1(\mathbb Q(i))$ unless $b_j=0$ (its eigenvalues are $\kappa_j,\kappa_j^\tau\notin\mathbb Q(i)$). The group $\Theta$ acts simply transitively, so the whole label configuration is a finite subset of a torsor.

**Degenerations (Proved).** Term $j$ contributes only $G_jC_{m_j}$ at $\theta\equiv\kappa_j^{-1}$ and only $G_jD_{m_j}$ at $\theta\equiv\omega\kappa_j^{-1}$. For $m_j\ge1$ it never vanishes identically unless $G_j$ kills $C_{m_j}$ or $D_{m_j}$. A ray term ($m_j=0$) vanishes at exactly one point.

## Entry 2 (2026-09-19): descent moves all labels by a common element of $\Omega$

**Lemma 2.1 (Proved; heterogeneous version of round 19 route 03, Lemma 3.2).** Apply one step of uniform descent (round 19 route 09, Lemma 1.1) to an identity $T^{\otimes n}=\sum_j\kappa_jG_j(T^{\otimes m_j})$. The surviving terms form an identity $T^{\otimes n'}=\sum_{j\ne k}\kappa'_jG'_j(T^{\otimes m'_j})$ with $G'_j$ rational and
$$[\kappa'_j]=\epsilon\,[\kappa_j]\quad\text{for one }\epsilon\in\Omega\text{ common to all }j .$$
*Proof.* Two cases.
- $Q\ne Z^{\otimes n}$: the step is $s^{-1}R\,\Pi_{-\sigma Q}$ with $R$ rational (singlet or $\langle00\rvert$ bra, then a Clifford $\frac12(I\pm iQ_r)$ or $Q_r$, all rational; the local $K=(X+Y)/\sqrt2$ is $[\omega]$ times rational). The scalar $s$ is in $\mathbb Q(i)$ or $\omega\mathbb Q(i)$ by route 03's determinant table ($1\mp i$, $-1-i$, $-2\omega$, $2i\omega$), or $s=1$. $\Pi_{-\sigma Q}$ is rational. So $G'_j=R\Pi G_j$ is rational and $\kappa'_j=\kappa_j/s$.
- $Q=Z^{\otimes n}$: the rest equals $C_n$ or $\omega D_n=\omega VC_n$ with $V=X_1S_1^\dagger$ rational. Gluing $X\mapsto\langle\mathrm{cat}_2\rvert(T\otimes X)$ sends $C_n\mapsto T^{\otimes(n-1)}$ and a term $\kappa_jG_j(T^{\otimes m_j})$ to $\kappa_jG''_j(T^{\otimes(m_j+1)})$ with $G''_j$ rational. So $\epsilon\in\{1,[\omega]^{-1}\}=\Omega$. $\square$

**Lemma 2.2 (terminal lemma, Proved).** If $T^{\otimes N}=\kappa\,G(T^{\otimes N})$ with $G$ a rational stabilizer map, then $[\kappa]\in\Omega$.

*Proof.* In normal form $G=C_{\rm out}\big((\langle0^k\rvert C_{\rm in}\,\cdot)\otimes\ket{0^k}\big)$. If $k\ge1$ the image is fixed by a Pauli, but $T^{\otimes N}$ is fixed by none (round 19 route 05). So $G=tU$ with $U$ Clifford and $M:=G$ rational, and $MT^{\otimes N}=\mu T^{\otimes N}$ with $\mu=\kappa^{-1}\in\mathbb Q(\omega)$. The Clifford group mod phases is finite, so $M^r=qI$ with $q\in\mathbb Q(i)$ for some $r\ge1$. Apply the Galois automorphism $\tau:\omega\mapsto-\omega$ entrywise: $M(Z^{\otimes N}T^{\otimes N})=\mu^\tau Z^{\otimes N}T^{\otimes N}$. So $\mu^r=q=(\mu^\tau)^r$ and $\zeta:=\mu/\mu^\tau\in\mu_8$. Write $\mu=x+\omega y$. Then $x(1-\zeta)=-\omega y(1+\zeta)$.
- $\zeta=1$: $y=0$. $\zeta=-1$: $x=0$. Both give $[\mu]\in\Omega$.
- $\zeta=\pm i$: $x=\mp i\omega y$, forcing $x=y=0$.
- $\zeta=e^{i\phi}$, $\phi=k\pi/4$, $k$ odd: $x=-\omega y\cdot i\cot(\phi/2)$ with $\cot(\pi/8)=1+\sqrt2$, $\cot(3\pi/8)=\sqrt2-1$ (up to sign). Since $\sqrt2=\omega(1-i)$, $\omega\cot(\phi/2)=\pm\omega+(\text{element of }\mathbb Q(i))$, which has nonzero $\omega$-component. So $x\in\mathbb Q(i)$ forces $y=0$, then $x=0$. $\square$

**Corollary 2.3 (terminal labels of the wall patterns, Proved).**
- In any $\{4,5,6,6\}$ identity, **both saving-6 terms have label in $\Omega$**.
- In any $\{5,5,5,6\}$ identity, **the saving-6 term has label in $\Omega$**.

*Proof.* Delete the other three terms in increasing order of saving (each has saving $\ge1$ when deleted: $4$, $5-2$, $6-4$ resp. $5,3,1$). The chosen term ends with saving $6-6=0$. No survivor vanishes early: at each intermediate stage every proper sub-pattern is dead by the criterion ($\{3,4\},\{4,4\},\{3\},\{4\}$; then $\{2\}$; resp. $\{3,3\},\{3\}$; $\{1\}$... see below), and the last survivor equals $T^{\otimes N}\ne0$. By Lemma 2.1 its final label is $\epsilon[\kappa_j]$ with $\epsilon\in\Omega$; by Lemma 2.2 it lies in $\Omega$. $\square$

(For $\{5,5,5,6\}$ with the 6-term $E$ kept: after deleting one 5-term, $\{3,3,4\}$; its sub-patterns $\{3,3\},\{3,4\},\{3\},\{4\}$ are dead. After the second, $\{1,2\}$: the sub-pattern $\{1\}$ and $\{2\}$ are dead. So nothing vanishes.)

## Entry 3 (2026-09-19): the other terms, and the $\Omega$-barrier

**Negative terminal savings.** Let $\Sigma_k\subset\Theta$ be the set of classes $[\mu]$ such that some rational stabilizer map $G$ from $N+k$ to $N$ qubits has $G(T^{\otimes(N+k)})=\mu T^{\otimes N}$. Then $\Sigma_0=\Omega$ (Lemma 2.2), $\Sigma_k\supseteq\{[\langle S\vert T^{\otimes k}\rangle]\}$ for stabilizer bras $S$ (in particular $\Sigma_1\supseteq$ the six stabilizer points), $\Sigma_{k}\subseteq\Sigma_{k+1}$ (discard with $\langle0\vert$) and $\Sigma_a\Sigma_b\subseteq\Sigma_{a+b}$. A term that ends descent alone with saving $-k$ has label in $\Omega\cdot\Sigma_k^{-1}$ (Lemma 2.1 plus definition). Parity of the number of deletions fixes the end saving:
- $\{4,5,6,6\}$: the 5-term ends at $-1$ (label in $\Sigma_1^{-1}$), the 4-term at $-2$ (in $\Sigma_2^{-1}$), or at $0$ if a 6-term vanishes on the way (then in $\Omega$).
- $\{5,5,5,6\}$: each 5-term ends at $-1$ (label in $\Sigma_1^{-1}$).

**Conjecture S.** $\Sigma_1$ is exactly the six stabilizer points (a one-qubit contraction of $T^{\otimes(N+1)}$ onto $T^{\otimes N}$ is, up to Cliffords fixing $T^{\otimes N}$, a product bra $\langle s\vert$). I could not prove it: an entangling $C_{\rm in}$ before $\langle0\vert$ is not excluded by the Galois argument of Lemma 2.2 because $G$ is no longer invertible, so there is no finite-order trick. Under S, every label of a $\{5,5,5,6\}$ identity lies in the 6-set $\Sigma_1$, and a $\Sigma_1\setminus\Omega$ label can be absorbed: $(1\pm\omega)G(T^{\otimes m})=(G\otimes\langle\pm\rvert)(T^{\otimes(m+1)})$ up to $\mathbb Q(i)$, which lowers that saving by 1.

**Proposition 3.1 (the $\Omega$-barrier, Proved).** Every constraint that Lemmas 2.1–2.2 and the $\Sigma_k$ can impose along any descent tree is satisfied by the assignment "all labels in $\Omega$". All realized descendants of the wall patterns (below $\{4,4,4\}$) have realizations with all labels in $\Omega$: QPG's gluing has rational coefficients and a rational glue, and $T^{\otimes2}=C_2+\omega\Psi^+$ has labels $1,\omega$.

*Proof.* Descent multiplies by $\Omega$, and $\Omega\subseteq\Sigma_k$ for all $k\ge0$ (bras $\langle0^k\rvert$ and $\langle10^{k-1}\rvert$). $\square$

So **labels plus descent cannot kill $\{4,5,6,6\}$ or $\{5,5,5,6\}$.** What they give is a normal form, which the next proposition makes concrete.

**Proposition 3.2 ($\Omega$-labelled identities are cat identities, Proved).** Suppose all labels are in $\Omega$: $\kappa_j=q_j$ for $j\in J_0$ and $\kappa_j=\omega q_j$ for $j\in J_1$, with $q_j\in\mathbb Q(i)$. Then:
1. $C_n=\sum_{J_0}q_jG_jC_{m_j}+\sum_{J_1}iq_jG_jD_{m_j}$ and $D_n=\sum_{J_0}q_jG_jD_{m_j}+\sum_{J_1}q_jG_jC_{m_j}$ (Galois parts).
2. For every $\lambda\in\mathbb P^1(\mathbb Q(i))$, $p^{(n)}_\lambda=\sum_jH_j^{(\lambda)}(p^{(m_j)}_\lambda)$ with rational stabilizer maps $H_j^{(\lambda)}$ (same pattern). For $J_1$ terms use $p_{i/\lambda}=(-i\lambda)^{-1}X_1S_1^\dagger p_\lambda$. This follows from $X_1S_1^\dagger D=-iC$, since $(X_1S_1^\dagger)^2=-iI$.
3. At $\lambda=i$: $p^{(m)}_i=g_m$, and $g_m\leftrightarrow\mathrm{cat}_{m+1}$ by a CNOT and a $\ket0$ (route 04). So **$\mathrm{cat}_{n+1}=\sum_jH'_j(\mathrm{cat}_{m_j+1})$ is a cat identity with the same savings.**

*Proof.* Items 1–2 follow from Lemma 1.2 with $\theta=1,\omega$ and general $\theta$. Here $[\theta\omega]$ corresponds to $i/\lambda$, and $p_1\mapsto p_i$ by the rational Clifford $\Pi_++i\Pi_-$. $\square$

Conversely, items 1–2 at two distinct $\lambda$ with the same maps give back the $T$-identity. So an $\Omega$-labelled wall identity is exactly a **pair of cat-type identities with shared maps**. The single cat identity in item 3 is too weak on its own: $\mathrm{cat}_N$ is Pauli-fixed, so the cat base case fails ($\mathrm{cat}_2$ is a ray), and route 08 of round 18 lists cat patterns that survive at $m=9$.

## Entry 4 (2026-09-19): pencil counting at special points, and why it is circular

Write $F_m(\theta)=\chi(\pi_0(\theta T^{\otimes m}))$ on $\Theta$. Lemma 1.2 gives the **pencil counting test** (Proved):
$$F_n(\theta)\ \le\ \sum_jF_{m_j}(\theta\kappa_j)\qquad\text{for all }\theta\in\Theta .$$
Known values: $F_m=c_m$ on $\Omega$, $F_m=c_{m+1}$ on $\Sigma_1\setminus\Omega$ (route 04), and $c_m\le F_m\le\chi(m)$ everywhere. Small cases: $F_1(\theta)=1$ iff $\theta\in\Sigma_1$, else $2$; $F_2(\theta)=1$ iff $\theta\in\Omega$, else $2$; $F_3(\theta)=2$ iff $\theta\in\Sigma_1$, else $3$ (round 19 route 03, Cor 3.5).

**4.1 In the $\Omega$ normal form the test is the old tests (Proved).** If all labels are in $\Omega$, then $\theta\kappa_j$ lies in the same $\Omega$-coset as $\theta$. So the test at $\theta\in\Omega$ is $c_n\le\sum c_{m_j}$, at $\theta\in\Sigma_1\setminus\Omega$ it is $c_{n+1}\le\sum c_{m_j+1}$, and at exotic $\theta$ it is at most the plain counting test $\chi(n)\le\sum\chi(m_j)$ (assuming Conjecture X). Each is a fixed-$n$ counting test. At every $n$, each is implied by a growth bound for $c$ or $\chi$ at the pattern's own rate. So **to kill a pattern at all $n$ this way you need an exponential lower bound on $c_n$ at a rate above the pattern's**. That is round 16's Theorem U wall again, now for cats.

**4.2 What it does give at a fixed small $n$ (Proved; uses the computer value $c_7=6$).** Take $\{4,5,6,6\}$ at $n=7$, with inputs $m=(3,2,1,1)$ for terms $A,B,C,D$. By Cor 2.3, $[\kappa_C],[\kappa_D]\in\Omega$.
- $\theta=1$: $6=c_7\le F_3(\kappa_A)+F_2(\kappa_B)+1+1$. So $F_3(\kappa_A)+F_2(\kappa_B)\ge4$. Hence $[\kappa_A]\notin\Sigma_1$ or $[\kappa_B]\notin\Omega$.
- $\theta=\kappa_A^{-1}$: $6\le2+F_2(\kappa_B/\kappa_A)+2F_1(\kappa_A^{-1})$ (the two $F_1$ agree since $\kappa_C,\kappa_D\in\Omega$). So if $[\kappa_A]\in\Sigma_1$ then $\kappa_B/\kappa_A\notin\Omega$.
- $\theta=\kappa_B^{-1}$: $6\le F_3(\kappa_A/\kappa_B)+1+2F_1(\kappa_B^{-1})$. So if $[\kappa_B]\in\Sigma_1$ (which Conjecture S would force, Entry 3) then $F_3(\kappa_A/\kappa_B)=3$, i.e. $\kappa_A/\kappa_B\notin\Sigma_1$.

These are **label exclusions, not a kill**: an exotic $[\kappa_A]$ with exotic ratio $\kappa_A/\kappa_B$ passes every line, because $F_3\le3$ and $F_2,F_1\le2$ leave slack exactly $0$ to $2$. (An earlier draft of this entry claimed a contradiction at $\theta=\kappa_B^{-1}$. That was an arithmetic slip: the line gives $F_3\ge3$, not $F_3\ge4$.) The hoped-for fixed-$n$ kill needs a lower bound $F_7(\theta)\ge7$ at some $\theta$ where the right side is cheap. Only $F_7\ge c_7=6$ is known off the stabilizer points; $F_7(\text{exotic})\ge7$ is round 19's Conjecture X, which is open.

**4.3 $\{5,5,5,6\}$ at $n=7$ (Proved, uses $c_7=6$).** Inputs $(2,2,2,1)$, and $[\kappa_E]\in\Omega$. At $\theta=1$: $6\le\sum_iF_2(\kappa_{B_i})+1$, so **at least two of the three pair-type terms have label outside $\Omega$**. The other points give nothing better, because every $F_2,F_1\le2$ and $\sum\le8$ exceeds $c_8=6$. No kill. This pattern needs $\chi(7)\le8$ (B6), and labels do not decide that.

**4.4 (Proved) Conjecture X at $n=7$ does not help either.** At exotic $\theta$ the left side is $\ge\chi(7)\ge7$. But $\theta\notin\Sigma_1$ makes $F_1(\theta\kappa_C)=F_1(\theta\kappa_D)=2$, so the right side is $\ge F_3+F_2+4\ge7$. The test passes.

## Open questions this route leaves

1. **Conjecture S** ($\Sigma_1$ = the six stabilizer points), and more generally whether $\Sigma_k$ is the set of classes $[\langle S\vert T^{\otimes k}\rangle]$. If so, every label of a $\{5,5,5,6\}$ identity lies in $\Sigma_1$, and absorbing the non-$\Omega$ labels into $\langle\pm\rvert$, $\langle\pm i\rvert$ contractions puts the identity in $\Omega$ normal form with savings lowered by 1 on those terms.
2. **$\{2,2\}$ label split.** In $T^{\otimes2}=C_2+\omega\Psi^+$ the two labels are $1$ and $\omega$. Is that forced in every $\{2,2\}$ identity (ratio $\equiv\omega$)? Both labels are in $\Omega$ by Lemmas 2.1–2.2 (delete either term), so the only question is "equal or not". If "not equal" is forced, then in $\{4,5,6,6\}$ the two 6-terms have **different** $\Omega$-labels. That is a parity invariant, but still no kill (Prop. 3.1 has a realized model with split labels).
3. The shared-map cat pair of Prop. 3.2 is the natural object for a non-counting argument: two cat identities, one at $\lambda=i$ ($\mathrm{cat}_{n+1}$) and one at $\lambda=1$ or $0$, with the **same** stabilizer maps. I found no invariant of such pairs beyond ranks.

## Verdict

**Proved (about 88%):**
- **Label torsor.** Labels of image terms live in $\Theta=\mathbb Q(\omega)^\times/\mathbb Q(i)^\times\cong\mathbb P^1(\mathbb Q(i))$. The twisted identity $\pi_0(\theta T^{\otimes n})=\sum_jG_j\pi_0(\theta\kappa_jT^{\otimes m_j})$ says that each pencil point is a sum of images of translated pencil points. The six stabilizer points are the classes of $\langle s\vert T\rangle$. The exotic point $1+i$ is $[(1+\omega)^2]$.
- **Descent acts on labels by a common element of $\Omega=\{1,[\omega]\}$** (Lemma 2.1).
- **Terminal lemma:** a Clifford eigenvalue on $T^{\otimes N}$ is in $\mathbb Q(i)\cup\omega\mathbb Q(i)$ (Lemma 2.2, via Galois conjugation and finite order).
- Hence **the saving-6 terms of $\{4,5,6,6\}$ and of $\{5,5,5,6\}$ have labels in $\Omega$** (Cor 2.3). Labels of the other terms lie in $\Sigma_1^{-1}$ or $\Sigma_2^{-1}$.
- An $\Omega$-labelled identity is a shared-map pair of cat identities with the same pattern. In particular it gives a $\mathrm{cat}_{n+1}$ identity (Prop 3.2).
- At $n=7$ (using $c_7=6$): label exclusions for both wall patterns. For $\{5,5,5,6\}$, at least two of the 5-terms have non-$\Omega$ labels. None of this is a kill.

**Barriers (Proved):**
- The $\Omega$-assignment satisfies every label constraint coming from descent (Prop 3.1).
- Pencil counting in the $\Omega$ normal form reduces to counting tests for $\chi$, $c_n$ and $c_{n+1}$. Killing a pattern at all $n$ by counting needs an exponential lower bound on $c_n$ (4.1), which is the Theorem U wall.

**Not achieved:** no kill of $\{4,5,6,6\}$, $\{5,5,5,6\}$ or $\{6,6,6,6\}$, at all $n$ or even at $n=7$. The route adds a rigid normal form, not a new obstruction.

**Confidence:** Lemmas 1.1, 1.2, 2.1, 2.2 and Cor 2.3: 88%. The barrier: 90%. That Galois labels, even combined with descent, can kill the wall: under 5%. Exponent: unchanged.
