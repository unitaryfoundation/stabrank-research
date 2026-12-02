# Referee report: S41579

## Card and statement

S41579 (proposition, Liouville transfer). If $\chi(T^{\otimes n})>r$, every span $W$ of $r$ stabilizer states has $\mathrm{dist}(T^{\otimes n},W)\ge2^{-n(r+1)}$ (unit vector $T^{\otimes n}$); consequently $\chi_\delta(T^{\otimes n})\ge\min\big(\chi(T^{\otimes n}),\lceil\log_2(1/\delta)/n\rceil-1\big)$ for $0<\delta<1$.

## What I read

- The card (Statement, Description proof).
- `uses`: S0001 ($\chi$, $|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2$, stabilizer states up to scalar are $i^{q(x)}(-1)^{\ell(x)}$ on an affine subspace), S0040 ($\chi_\delta(\psi)=\min\{M:\mathrm{cap}_M(\psi)\ge1-\delta^2\}$, $\mathrm{cap}_M=\max_S\|P_S\psi\|^2$).
- `attacks/round64-spectral-point/02-approximate-rank.md`, Sections 0 and 5 (Proposition 5.1 and proof).

## Step-by-step check

1. **Scaling.** By S0001 each stabilizer state is a nonzero multiple of a vector $s$ with entries in $\{0,\pm1,\pm i\}$, support an affine subspace of size $2^k$, so $\|s\|^2=2^k\le2^n$. Spans are unchanged by rescaling. $t=\sum_x\zeta^{|x|}|x\rangle=2^{n/2}T^{\otimes n}$, $\|t\|^2=2^n$. Correct.
2. **Basis and Gram formula.** Choose a basis $s_1,\dots,s_{r'}$ of $W$ among the $r$ states, $r'\le r$ (if $r'=0$ the distance is $1$). $\mathrm{dist}(t,W)^2=\det G/\det G'$ is the standard Gram identity, the distance being the Euclidean ($\ell^2$) distance to the subspace. $\det G'>0$ (basis) and $\det G'\le\prod\|s_i\|^2\le2^{nr'}$ by Hadamard for positive semidefinite matrices. Correct.
3. **$\det G>0$.** $t\notin W$ because $W$ is spanned by $r'\le r<\chi(T^{\otimes n})$ stabilizer states. Correct.
4. **Integrality.** Entries of $G$ are sums of products of elements of $\mathbb Z[i]\subset\mathbb Z[\zeta]$ and powers of $\zeta$, so lie in $\mathbb Z[\zeta]$; $\det G$ is real (Hermitian $G$). With $\mathbb Z$-basis $1,\zeta,\zeta^2,\zeta^3$, the real elements of $\mathbb Z[\zeta]$ are $a+b(\zeta-\zeta^3)=a+b\sqrt2$, so $\det G\in\mathbb Z[\sqrt2]$. Correct.
5. **Conjugate.** $\sigma:\zeta\mapsto\zeta^3$ is in $\mathrm{Gal}(\mathbb Q(\zeta_8)/\mathbb Q)$; $\sigma(\sqrt2)=\zeta^3+\zeta^{-3}=-\sqrt2$; the group is abelian, so $\sigma$ commutes with complex conjugation ($\zeta\mapsto\zeta^{-1}$). Hence $\sigma(\overline ab)=\overline{\sigma(a)}\sigma(b)$ and $\sigma(G)$ is the Gram matrix of $\sigma(s_1),\dots,\sigma(s_{r'}),\sigma(t)$. $\sigma(i)=-i$, so $\sigma(s_i)$ has entries in $\{0,\pm1,\pm i\}$ with the same support, and $\sigma(t)$ has unimodular entries. Thus $\sigma(\det G)=\det\sigma(G)\ge0$ (PSD) and $\le2^{nr'}\cdot2^n$ by Hadamard. Correct.
6. **Norm.** Write $\det G=a+b\sqrt2$; then $\det G\cdot\sigma(\det G)=a^2-2b^2\in\mathbb Z$, nonzero since $\det G\ne0$ and $\sqrt2\notin\mathbb Q$. Both factors are $\ge0$, so the product is $\ge1$ and $\sigma(\det G)>0$; hence $\det G\ge2^{-n(r'+1)}$. Correct.
7. **Distance.** $\mathrm{dist}(t,W)^2\ge2^{-n(r'+1)}/2^{nr'}=2^{-n(2r'+1)}$; dividing by $\|t\|^2=2^n$: $\mathrm{dist}(T^{\otimes n},W)^2\ge2^{-2n(r'+1)}$, i.e. $\mathrm{dist}\ge2^{-n(r'+1)}\ge2^{-n(r+1)}$. Correct.
8. **Consequence under S0040.** For unit $\psi$, $1-\|P_S\psi\|^2=\mathrm{dist}(\psi,\mathrm{span}S)^2$, so $\chi_\delta(\psi)\le M$ iff some span of $M$ stabilizer states is at distance $\le\delta$ (non-strict). Let $L=\log_2(1/\delta)$, $m=\min(\chi,\lceil L/n\rceil-1)$. If $m\le1$ the bound is trivial ($\chi_\delta\ge1$). Otherwise suppose $\chi_\delta=r<m$. Then $r<\chi$, and $r+1\le m\le\lceil L/n\rceil-1<L/n$, so $\mathrm{dist}\ge2^{-n(r+1)}>2^{-L}=\delta$ for every span of $r$ states: contradiction. The strict inequality $\lceil x\rceil-1<x$ is exactly what the non-strict convention needs. Correct.

## Issues

- Minor (exposition): the proof does not spell out why real elements of $\mathbb Z[\zeta]$ lie in $\mathbb Z[\sqrt2]$ or why the norm is nonzero; both are one line (steps 4 and 6 above).
- Minor: the hypothesis $\chi(T^{\otimes n})>r$ in the Statement belongs only to the first sentence; the display is a separate claim proved for all $r$ below the minimum. No effect on correctness.
- The side remark in the Description ($\chi_\delta\ge\lfloor n^a\rfloor$ at $\delta=2^{-n^{a+1}-n}$ under $c_T>0$) also checks: $\lceil n^a+1\rceil-1\ge\lfloor n^a\rfloor$. It is not part of the Statement.

No essential issue.

Verdict: Correct
