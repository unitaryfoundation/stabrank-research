# auto-S45620: flat Barnes–Wall vectors

Agent B, run 56, 2026-12-03. Ids S45620-S45659 (above PR 170's block S45580-S45619).

## Claim

**Card.** S45620 (new, exploratory): Conj BWX_flat. It restricts BWX ([[S45100]]) to *flat* vectors of the Barnes–Wall lattice $L_n$ ([[S45101]]): nonzero $r\in L_n$ whose overlap with every unit stabilizer state is below $\sqrt2$ in modulus.

**Why not S45100 itself.** S45100 is claimed by PR 164 (my run 52, ready, unmerged). This run works on a new card that reduces to it and edits neither S45100 nor PR 164's cards.

**Link to the goals (hypothesis).** S45102 and S45103 (refereed) turn BWX into EXT_gamma (S39565) and polynomial rank-extent (S42120), and from there into S41800. If BWX_flat implies BWX with the same exponent (up to $\max(C,2)$), every attack on BWX may assume the vector is flat.

**Method.** Greedy subtraction of lattice stabilizer states.
- If some unit stabilizer $s$ has $|\langle s,b\rangle|\ge\sqrt2$, a lattice multiple $\lambda\omega s$ with $\lambda$ a unit of $\mathbb Z[i]$ lowers $\|b\|^2$ by at least $1$ at extent cost $1$.
- After at most $\|b\|^2$ steps the remainder is flat.
- So $\sqrt{\xi(b)}\le\|b\|^2+\sqrt{\xi(r)}$, and BWX_flat$(A,C)$ gives BWX$((1+\sqrt A)^2,\max(C,2))$.

Expected side results: flat vectors have $\|r\|^2<2^{n+1}$ and $\xi(r)>\|r\|^4/2$; by S42214 and S45103 the exponent $C\ge1+\log_2(12/5)$ is already forced on flat vectors.

## 01-greedy

Conventions. $\langle u,v\rangle=u^\dagger v$. $\Lambda_S(v)=\inf\{\sum_j|c_j|:v=\sum_jc_js_j\}$ over unit stabilizer states $s_j$, and $\xi=\Lambda_S^2$ ([[S2301]]). $\Lambda_S$ is a norm, and $\Lambda_S(\omega s)\le1$ for a unit stabilizer state $s$ and $|\omega|=1$. $L_n$ is the lattice of [[S45101]]. It is a $\mathbb Z[i]$-module, by induction on the definition of $L_n$ in [[S45101]]: $iL_0=L_0$, and $i(a,a+\varphi c)/\sqrt2=(ia,ia+\varphi(ic))/\sqrt2$. For $n=0$ the only unit stabilizer states are unimodular scalars, $L_0=\mathbb Z[i]$, flat means $|r|<\sqrt2$, that is $r$ a unit, and $\xi(r)=|r|^2$; every statement below holds trivially there. A nonzero $r\in L_n$ is *flat* if $|\langle s,r\rangle|<\sqrt2$ for every unit stabilizer state $s$.

**Theorem 1 (S45621).** Let $n\ge0$ and $b\in L_n$.
1. There are $m\ge0$, vectors $t_1,\dots,t_m\in L_n$ and $r\in L_n$ such that each $t_j$ is a unit stabilizer state times a unimodular scalar, $b=t_1+\dots+t_m+r$, $m\le\|b\|^2-\|r\|^2$, and $r$ is $0$ or flat.
2. Hence $\sqrt{\xi(b)}\le\|b\|^2+\sqrt{\xi(r)}$.
3. Every flat $r\in L_n$ has $\|r\|^2<2^{n+1}$ and $\|r\|^4/2<\xi(r)\le2^n\|r\|^2$. So for $K>0$, a flat $r$ with $\|r\|^2\ge2^{n/K}$ has $\xi(r)\le\|r\|^{2(K+1)}$.

*Proof.* (1) Put $r_0=b$. Suppose $r_j\ne0$ is not flat. Then some unit stabilizer state $s$ has $|\langle s,r_j\rangle|\ge\sqrt2$. By [[S45101]](3) there is $|\omega|=1$ with $t=\omega s\in L_n$. Put $z=\langle t,r_j\rangle$, so $|z|\ge\sqrt2$. Among $\lambda\in\{1,i,-1,-i\}$ one has $|\arg(\bar\lambda z)|\le\pi/4$, so $\mathrm{Re}(\bar\lambda z)\ge|z|/\sqrt2\ge1$. Put $r_{j+1}=r_j-\lambda t$; it lies in $L_n$ because $L_n$ is a $\mathbb Z[i]$-module. Then
$$\|r_{j+1}\|^2=\|r_j\|^2-2\,\mathrm{Re}(\bar\lambda z)+|\lambda|^2\|t\|^2\le\|r_j\|^2-1 .$$
The norms decrease by at least $1$ per step and stay nonnegative, so the process stops, after some $m\le\|b\|^2-\|r_m\|^2$ steps, at $r:=r_m$, which is $0$ or flat. Each subtracted vector $\lambda t=(\lambda\omega)s$ is a unit stabilizer state times a unimodular scalar.

(2) The triangle inequality for $\Lambda_S$ gives $\Lambda_S(b)\le m+\Lambda_S(r)\le\|b\|^2+\Lambda_S(r)$.

(3) The computational basis states are unit stabilizer states, so $\|r\|^2=\sum_x|\langle x,r\rangle|^2<2\cdot2^n$. Next, $\Lambda_S(r)\le\sum_x|r_x|\le2^{n/2}\|r\|$ by Cauchy–Schwarz, so $\xi(r)\le2^n\|r\|^2$. For the lower bound let $M=\max_s|\langle s,r\rangle|$ over unit stabilizer states. Up to phase there are finitely many, so the maximum is attained and $M<\sqrt2$. For any decomposition $r=\sum_jc_js_j$, $\|r\|^2=\sum_jc_j\langle r,s_j\rangle\le M\sum_j|c_j|$. Hence $\Lambda_S(r)\ge\|r\|^2/M$ and $\xi(r)\ge\|r\|^4/M^2>\|r\|^4/2$. Finally, if $\|r\|^2\ge2^{n/K}$ then $2^n\le\|r\|^{2K}$, so $\xi(r)\le\|r\|^{2K+2}$. $\square$

## 02-reduction

BWX$(A,C)$ ([[S45100]]): $\xi(b)\le A\|b\|^{2C}$ for all $n$ and all nonzero $b\in L_n$, with $A\ge1$, $C\ge1$. BWX_flat$(A,C)$ (S45620): the same for flat $b$ only.

**Proposition 2 (S45622).** BWX_flat$(A,C)$ implies BWX$((1+\sqrt A)^2,\max(C,2))$.

*Proof.* Let $b\in L_n$ be nonzero and $N=\|b\|^2$. Then $N\ge1$ by [[S45101]](1). Take $r$ from Theorem 1. If $r=0$, then $\sqrt{\xi(b)}\le N$. Otherwise $r$ is flat and $\|r\|^2\le\|b\|^2-m\le N$, so $\sqrt{\xi(r)}\le\sqrt A\,N^{C/2}$. Either way, with $C'=\max(C,2)$ and $N\ge1$,
$$\sqrt{\xi(b)}\le N+\sqrt A\,N^{C/2}\le(1+\sqrt A)\,N^{C'/2}.$$
Squaring gives $\xi(b)\le(1+\sqrt A)^2\|b\|^{2C'}$. $\square$

**Proposition 3 (S45623).** BWX$(A,C)$ implies BWX_flat$(A,C)$. This is immediate, since flat vectors are nonzero lattice vectors. So BWX and BWX_flat are the same conjecture, up to the constants of Proposition 2.

**Theorem 4 (S45624).** For every $A\ge1$ and every $C$ with $1\le C<1+\log_2(12/5)=2.2630\ldots$, BWX_flat$(A,C)$ fails: there are $n$ and a flat $r\in L_n$ with $\xi(r)>A\|r\|^{2C}$.

*Proof.* Suppose BWX_flat$(A,C)$ holds. By Proposition 2, BWX$(A',C')$ holds with $A'=(1+\sqrt A)^2$ and $C'=\max(C,2)<1+\log_2(12/5)$. By [[S45103]], every $v$ with $\chi(v)\le k$ has $\xi(v)\le A'9^{C'}(k/2)^{C'-1}\|v\|^2$, so $\mathcal S_{\rm opt}(k)\le A'9^{C'}(k/2)^{C'-1}$. By [[S42214]], $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$. Since $\log_2(12/5)>C'-1$, these contradict each other for large $k$. $\square$

**Remarks.**
- Every attack on BWX may assume flatness. By Theorem 1(3) it may also assume $\|r\|^2<2^{n/K}$, at the cost of $C\ge K+1$. So the hard vectors are flat and of subexponential norm. They have fidelity $F(r/\|r\|)<2/\|r\|^2$, so BWX on them asks for fidelity and extent both polynomial in the norm.
- Theorem 4 places the whole exponent window $[2.263,\infty)$ of BWX on flat vectors. Flat vectors with $\xi(r)/\|r\|^4$ unbounded therefore exist, although no explicit one is known here.
- The same greedy argument gives the analogous reductions for BWX_qp and BWX_poly of PR 170 (S45580, S45581, not yet on `main`), since $\|r\|\le\|b\|$ and the $n$ dependence passes through unchanged. Not carded here.

## Log

- Run 56: claim opened.
- Run 56: Theorem 1 (S45621), Propositions 2-3 (S45622, S45623) and Theorem 4 (S45624) proved; cards written. Referee next.
- Run 56: one fresh-context referee, reports 03-06: all four Correct, no required fixes. Optional fixes applied: Z[i]-module property and n = 0 case spelled out in 01-greedy; S45101 added to the uses of S45624. Status refereed.
- Next (new claim): find an explicit flat vector with $\xi(r)>\|r\|^4$, or structure for flat vectors of subexponential norm.
