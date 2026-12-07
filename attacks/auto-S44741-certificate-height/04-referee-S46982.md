# Referee report on S46982

Card: `ledger/cards/S46982-lattice-separation-of-a-stabilizer-span-bounds-its-distance-from-T-powers.md`
Proof: `attacks/auto-S44741-certificate-height/01-agent-height.md`, Section 3 (Lemma 3.1, Theorem 3.2, Propositions 3.3, 3.4), with Lemmas 0.1, 0.2.
Uses: S41585 (refereed), S0001. Referee: independent, 2026-12-07. No computation.

## Summary

All four items are proved, and I checked every step independently. The only external input is Banaszczyk's transference theorem, which is applied correctly. There are two wording remarks on the immutable statement. Read literally, "the complex span of functions with values in $\{0,\pm1,\pm i\}$" is all of $\mathbb C^N$; the intended meaning is the span of a given family $s_1,\dots,s_R$, as in the proof. Item 1 also needs $W\ne\mathbb C^N$. Neither remark affects the mathematics.

## Item 1

Conventions: $\langle a,b\rangle_{\mathbb R}=\mathrm{Re}\sum_xa_x\bar b_x$ on $\mathbb C^N=\mathbb R^{2N}$, and $\|\cdot\|_2$ is the same norm in both pictures.

- $U^\perp=\overline W$. We have $\sum_x\lambda_xs_i(x)=\langle\lambda,\bar s_i\rangle_H$, so $U=(\overline W)^{\perp_H}$. For a complex subspace $V$, $V^{\perp_H}=V^{\perp_{\mathbb R}}$, because $\mathrm{Re}\langle\lambda,iv\rangle_H=\mathrm{Im}\langle\lambda,v\rangle_H$. Taking the double complement in finite dimension gives $U^{\perp_{\mathbb R}}=\overline W$. Correct.
- $L$ has full rank in $U$. The matrix $[s_i(x)]$ has entries in $\mathbb Q(i)$, and its rank over $\mathbb Q(i)$ equals its rank over $\mathbb C$. So $U$ has a $\mathbb C$-basis $b_1,\dots,b_{N-D}$ in $\mathbb Q(i)^N$, which we may scale into $L$. Since $U$ is complex and $i\mathbb Z[i]^N=\mathbb Z[i]^N$, we have $iL=L$. The $2(N-D)$ vectors $b_j,ib_j$ are real-independent, so $L$ spans $U$ over $\mathbb R$ and has rank $n=2(N-D)$. Correct.
- $L$ is primitive. $L=U\cap\mathbb Z^{2N}$, so if $kz\in L$ with $z\in\mathbb Z^{2N}$ and $k\ne0$, then $z\in U$. Hence $\mathbb Z^{2N}/L$ is torsion-free, therefore free, and $\mathbb Z^{2N}=L\oplus C$. Correct.
- $L^*=\pi_U(\mathbb Z^{2N})$, with $L^*$ the dual inside $\mathrm{span}_{\mathbb R}L=U$. The inclusion $\supseteq$ holds because $\langle\pi_Uz,\lambda\rangle=\langle z,\lambda\rangle\in\mathbb Z$. For $\subseteq$: extend $\phi$ by $0$ on $C$; every homomorphism $\mathbb Z^{2N}\to\mathbb Z$ is $\langle z,\cdot\rangle$ for some $z\in\mathbb Z^{2N}$ ($\mathbb Z^{2N}$ is unimodular). Then $\pi_Uz$ and $y$ agree on $L$, which spans $U$, so they are equal. Correct.
- $\lambda_1(L^*)=\mathrm{sep}(W)$. $\|\pi_Uz\|=\mathrm{dist}(z,U^\perp)=\mathrm{dist}(z,\overline W)=\mathrm{dist}(\bar z,W)$, and $\pi_Uz\ne0$ if and only if $\bar z\notin W$. Conjugation permutes $\mathbb Z[i]^N$. So the nonzero lengths in $L^*$ are exactly the values $\mathrm{dist}(z,W)$ with $z\in\mathbb Z[i]^N\setminus W$. $L^*$ is discrete because $L$ has full rank in $U$, so the minimum exists and is positive, provided $L^*\ne\{0\}$, that is $W\ne\mathbb C^N$ (remark R2). Correct.

## Item 2

- Theorem relied on: Banaszczyk (Math. Ann. 296 (1993), 625-635). For a lattice $L$ of rank $n$ and its dual $L^*$ in $\mathrm{span}\,L$, $1\le\lambda_i(L)\lambda_{n-i+1}(L^*)\le n$ for $1\le i\le n$. With $i=n$ this gives $\lambda_n(L)\lambda_1(L^*)\le n$. It is applied in $U\cong\mathbb R^n$, where $L$ has full rank. So $\lambda_n(L)\le n/\mathrm{sep}\le2N/\mathrm{sep}$. Successive minima are attained, so there are $n$ real-independent $\lambda^{(j)}\in L$ with $\|\lambda^{(j)}\|_2\le2N/\mathrm{sep}$. Correct.
- $U_\tau$. The pairing $\lambda\mapsto\langle\lambda,\tau\rangle$ is $\mathbb C$-linear, so $U_\tau$ is the kernel of a complex functional on $U$. It is a complex subspace, hence a real subspace. It is proper: $W^{\perp_{\rm bil}}=U$, the bilinear pairing on $\mathbb C^N$ is nondegenerate, so $U^{\perp_{\rm bil}}=W$, and $\tau\notin W$ gives some $\lambda\in U$ with $\langle\lambda,\tau\rangle\ne0$ (this is Lemma 0.1). The $\lambda^{(j)}$ span $U$ over $\mathbb R$, so they cannot all lie in $U_\tau$. Pick one, $\lambda\in L\setminus L_\tau$. Correct.
- Norms. $\|\lambda\|_1=\sum_x|\lambda_x|\le\sqrt N\|\lambda\|_2$ by Cauchy-Schwarz over the $N$ coordinates, so $\|\lambda\|_1\le2N^{3/2}/\mathrm{sep}$. Correct.
- Applying S41585(1). Its hypotheses are: $s_i$ with values in $\{0,\pm1,\pm i\}$, $g$ in their complex span (that is, $g\in W$), $\lambda\in\mathbb Z[i]^N$ killing every $s_i$ (that is, $\lambda\in L$), and $\langle\lambda,\tau_m\rangle\ne0$. All hold, and $\tau_m$ there is the same $\zeta^{|x|}$. Its conclusion is $\max_{x\in\mathrm{supp}\lambda}|g-\tau|\ge\|\lambda\|_1^{-2}\ge\mathrm{sep}^2/(4N^3)$. I rechecked its proof: $(p+\zeta q)(p-\zeta q)=p^2-iq^2$ is a nonzero element of $\mathbb Z[i]$ and $|p-\zeta q|\le\|\lambda\|_1$. Correct.
- From sup to distance. $\|g-\tau\|_2\ge\|g-\tau\|_\infty$. Also $\mathrm{dist}(T^{\otimes m},W)=2^{-m/2}\min_{g\in W}\|\tau-g\|_2$, since $W$ is closed under scaling. So $\mathrm{dist}\ge2^{-m/2}\mathrm{sep}^2/(4\cdot2^{3m})=\mathrm{sep}^2\,2^{-7m/2-2}$. The factor is right.

## Item 3

- Lemma 0.2 (circuits), applied with $X$ the whole cube to $z\in\mathbb Z[i]^N\setminus W$. $\mathrm{Rel}(X')$ is the kernel of $\lambda\mapsto(\langle\lambda,s_i|_{X'}\rangle)_i$, of dimension $|X'|-D_{X'}$, and $W|_{X'}=\mathrm{Rel}(X')^{\perp_{\rm bil}}$. Minimality of $X'$ forces $\phi(\nu)=0$ for every relation $\nu$ with a zero coordinate. In a 2-dimensional $S\ni\lambda$, each $e_x|_S$ is nonzero, since otherwise $\lambda_x=0$ and $\phi(\lambda)=0$. So $\ker e_x|_S=\ker\phi|_S$ as lines, every $e_x$ vanishes on a nonzero $\nu\in S\cap\ker\phi$, and $\nu=0$, a contradiction. Hence $|X'|=D_{X'}+1\le D+1$. Correct.
- Contraction. $\|z-w\|\ge\|(z-w)|_X\|$ for every $w$, so $\mathrm{dist}(z,W)\ge\mathrm{dist}(z|_X,W|_X)$. Correct.
- Projector. $B$ has full row rank $D_X$, and its rows are $\bar s_{i_j}|_X$. Then $B^*(BB^*)^{-1}B$ is the orthogonal projector onto $\mathrm{range}(B^*)=\mathrm{span}\{s_{i_j}|_X\}=W|_X$; this is why the rows are conjugated. Correct.
- Integrality. $(BB^*)_{jk}=\sum_x\bar s_{i_j}(x)s_{i_k}(x)\in\mathbb Z[i]$, and $BB^*$ is Hermitian positive definite. So $\Delta=\det BB^*\in\mathbb Z[i]\cap\mathbb R_{>0}=\mathbb Z_{\ge1}$. The adjugate has entries in $\mathbb Z[i]$ and $Bz\in\mathbb Z[i]^{D_X}$. Therefore $\Delta\,\mathrm{dist}^2=\Delta\|z\|^2-(Bz)^*\mathrm{adj}(BB^*)(Bz)$ is a real Gaussian integer, that is an integer, and it is $\ge0$. It is nonzero because $z|_X\notin W|_X$. So $\mathrm{dist}^2\ge1/\Delta$. Correct.
- Hadamard. $\Delta$ is the Gram determinant of the rows of $B$, so $\Delta\le\prod_j\|\text{row}_j\|^2\le|X|^{D_X}=(D_X+1)^{D_X}\le(D+1)^D$. This uses that the values have modulus $\le1$. Correct.
- Edge case $D=0$: $\mathrm{sep}=1=(0+1)^0$. Correct.

## Item 4

- Upper bound. Here $z\notin W$, so $\langle\cdot,z\rangle$ is a nonzero complex functional on $U$, by the same argument as Lemma 0.1. One of the $n$ short independent vectors of Item 2 does not lie in its kernel. So $h(z)\le n/\mathrm{sep}\le2N/\mathrm{sep}$. The minimum defining $h$ exists because $L$ is discrete and the set is nonempty. Correct.
- Lower bound. For $\lambda\in L$ with $\langle\lambda,z^*\rangle\ne0$, this value is a nonzero Gaussian integer, so its modulus is $\ge1$. With $w\in W$ nearest to $z^*$: $1\le|\langle\lambda,z^*-w\rangle|\le\sum_x|\lambda_x||(z^*-w)_x|\le\|\lambda\|_2\,\mathrm{sep}$. So $h(z^*)\ge1/\mathrm{sep}$. Correct. In fact $h(z)\ge1/\mathrm{dist}(z,W)$ for every $z$. The statement claims less, which is fine.

## Hand check $m=1$

$W=\mathrm{span}\{(1,1)\}$ and $U=\mathbb C(1,-1)$. As a real lattice, $L=\mathbb Z(1,-1)\oplus\mathbb Z(i,-i)$; the two generators are orthogonal ($\mathrm{Re}(-2i)=0$) and both have norm $\sqrt2$. So $L^*$ is generated by $(1,-1)/2$ and $(i,-i)/2$, and $\lambda_1(L^*)=2^{-1/2}$.

Directly, $\mathrm{dist}(z,W)=|z_0-z_1|/\sqrt2$, whose least nonzero value is $2^{-1/2}$. So $\mathrm{sep}=2^{-1/2}$ and Item 1 is confirmed.

- Item 3 gives $(1+1)^{-1/2}=2^{-1/2}$, with equality.
- Banaszczyk: $\lambda_2(L)\lambda_1(L^*)=\sqrt2\cdot2^{-1/2}=1\le2$.
- Item 2 gives $2^{-1}2^{-11/2}=2^{-13/2}\approx0.011$. The true distance is $\sqrt{1-(2+\sqrt2)/4}=\sin(\pi/8)\approx0.383$.
- Item 4 with $z^*=(1,0)$: $h(z^*)=\|(1,-1)\|=\sqrt2=1/\mathrm{sep}$ (equality), and $\sqrt2\le2N/\mathrm{sep}=4\sqrt2$.

## Issues

- R1 (minor, wording of the immutable statement). "$W$ the complex span of functions on $\mathbb F_2^m$ with values in $\{0,\pm1,\pm i\}$" literally means the span of all such functions, which is $\mathbb C^N$ (delta functions qualify). The intended meaning is the span of a given family $s_1,\dots,s_R$ of such functions, as in the proof (Section 0) and as $D=\dim W$ suggests. Every item holds for any such family; nothing uses the stabilizer structure beyond Gaussian-integer values of modulus $\le1$. If a precise restatement is wanted, supersede the card with the wording "the span of a family".
- R2 (minor). Item 1 needs $W\ne\mathbb C^N$; otherwise $\mathrm{sep}$ is a minimum over the empty set and $L^*=\{0\}$. Items 2 and 4 imply this through their hypotheses ($T^{\otimes m}\notin W$, $z\notin W$). Item 3 holds trivially with the convention $\min\emptyset=+\infty$.
- R3 (remark). Banaszczyk's theorem is an external, published result and is cited correctly, as the Description says. The constant can be sharpened from $2N$ to $n=2(N-D)$; the card's $2N$ is valid.
- No serious issue found. The statement claims no more than is proved.

Verdict: Correct with minor remarks
