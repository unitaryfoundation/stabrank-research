# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44980

## Referee report on S44980

Card: `ledger/cards/S44980-two-Lagrangian-stabilizer-lists-have-frames-of-size-k-plus-k-squared-and-extent-of-degree-two.md`.
Proof: `attacks/auto-S43110-two-lagrangians/README.md#01-two-lagrangians`.
Referee: fresh-context referee, 2026-12-03. Not the prover.

### Summary

The Statement (items 1-4 and the extent consequence) is true and the proof is complete. Every step was checked independently: the sector facts, the block-diagonal Gram matrix, the light/heavy split with its norm bound, the size count $|U|\le k+4|A||B|\le k+k^2$, the one-Lagrangian case, and the extent bound $\xi(v)\le2|U|\,\|v\|^2$. Small cases ($n=1$ with $|0\rangle,|1\rangle,|+\rangle,|-\rangle$; $n=2$ with a heavy sector, a light sector, and $K\ne0$) behave as claimed.

One remark is wrong as written and should be corrected; it does not touch the Statement. In the $W,W^\perp$ example, the proposed "smaller frame" ($|x\rangle$ for $x\in W$ together with *all* coset states of $W$) is linearly dependent, because the coset state of $W$ itself is $2^{-n/4}\sum_{x\in W}|x\rangle$. Dropping that one coset gives an orthonormal frame of size $k-1$, so the claim that a much smaller frame exists stands. The card's phrase "the size bound is attained" also overstates: the example gives $|U|=k^2/4$ against the bound $k+k^2$, so the degree is attained, not the bound.

### Step-by-step check

**Definitions used.** $L_\phi$ and $D$ as in [[S44620]]; $\xi(v)=\Lambda_S(v)^2$ with $\Lambda_S(v)=\min\|c\|_1$ over decompositions into unit stabilizer states ([[S2301]]), so $\xi(v)\le\|c\|_1^2$ for any such decomposition. $\mathcal B(\Lambda)$ is an orthonormal basis of rays (Notation of S44860): fine.

**Sectors (Lemma 1 of S44860, re-proved).** $\Lambda_1\ne\Lambda_2$ are Lagrangian, so $d=n-\dim K\ge1$. Pick commuting Hermitian Paulis $P_1,\dots,P_{n-d}$ representing a basis of $K$. Products of distinct subsets represent nonzero vectors, so the group they generate meets $\{\pm I,\pm iI\}$ only in $I$; hence each of the $2^{n-d}$ joint eigenspaces has dimension $2^n/2^{n-d}=2^d$.
- Each state of $\mathcal B(\Lambda_j)$ is stabilized up to sign by every Pauli of $\Lambda_j\supseteq K$, so it is a joint $\pm1$ eigenvector of the $P_r$: it lies in exactly one sector.
- States in different sectors have different eigenvalues for some $P_r$, hence are orthogonal.
- Extending to commuting $P_1,\dots,P_{n-d},Q_1,\dots,Q_d$ for a basis of $\Lambda_1$, $\mathcal B(\Lambda_1)$ is the set of $2^n$ joint eigenvectors, one per sign pattern; $2^d$ of them agree with a given sector, are orthonormal, and so span that $2^d$-dimensional sector. Correct.

**Block diagonal Gram.** $U$ is a union of $U_\sigma\subseteq\sigma$ over distinct sectors, so $\langle u|u'\rangle=0$ across sectors. Correct. Unit representatives of rays only change $G$ by a diagonal unitary conjugation, so eigenvalues are well defined.

**One Lagrangian.** Distinct rays of one $\mathcal B(\Lambda)$ are orthonormal; $|U|\le k$, $G=I$. Correct, and $k\le k+k^2$.

**Light sectors** ($a_\sigma b_\sigma\le2^d/4$). $A_\sigma,B_\sigma$ are orthonormal. Every $a\in A_\sigma$, $b\in B_\sigma$ has $D(L_a,L_b)=D(\Lambda_1,\Lambda_2)=d$, so $|\langle a|b\rangle|\in\{0,2^{-d/2}\}$ by [[S44620]](1). Then $\|M\|\le\|M\|_F\le\sqrt{a_\sigma b_\sigma}\,2^{-d/2}\le\frac12$. The eigenvalues of $\begin{pmatrix}I&M\\M^*&I\end{pmatrix}$ are $1\pm s_j(M)$ and $1$, so they lie in $[\frac12,\frac32]$. Correct; the endpoint is reachable (see test 3 below), which the closed interval allows. Rays in $A_\sigma$ and $B_\sigma$ are distinct since a ray determines its Lagrangian.

**Heavy sectors** ($a_\sigma b_\sigma>2^d/4$). $U_\sigma=\mathcal B(\Lambda_1)\cap\sigma$ is orthonormal, $G_\sigma=I$, it contains $A_\sigma$ and spans $\sigma\ni B_\sigma$; $|U_\sigma|=2^d<4a_\sigma b_\sigma$. Correct.

**Item 1.** Each $s_i$ is in the sector it meets; light: $s_i\in U_\sigma$ up to phase; heavy: $s_i\in\sigma=\mathrm{span}\,U_\sigma$. Correct.

**Item 2.** $|U|=\sum_{\rm light}(a_\sigma+b_\sigma)+\sum_{\rm heavy}2^d\le\sum_\sigma(a_\sigma+b_\sigma)+4\sum_\sigma a_\sigma b_\sigma$. Since $a_\sigma,b_\sigma\ge0$, $\sum_\sigma a_\sigma b_\sigma\le(\sum a_\sigma)(\sum b_\sigma)=|A||B|$, and $\sum_\sigma(a_\sigma+b_\sigma)=|A|+|B|\le k$. Then $4|A||B|\le(|A|+|B|)^2\le k^2$. Correct.

**Item 4.** $U\subseteq A\cup B\cup\mathcal B(\Lambda_1)$, so each $L_u\in\{\Lambda_1,\Lambda_2\}=\{L_{s_i}\}$. Correct.

**Item 3.** Direct sum of the $G_\sigma$, each with spectrum in $[\frac12,\frac32]$. Correct.

**Extent.** $\lambda_{\min}(G)\ge\frac12>0$, so $U$ is independent and $v=\sum c_uu$ uniquely, with $\|v\|^2=c^*Gc\ge\frac12\|c\|^2$. Cauchy-Schwarz gives $\|c\|_1^2\le|U|\,\|c\|^2$, so $\xi(v)\le2|U|\,\|v\|^2\le2(k+k^2)\|v\|^2\le4k^2\|v\|^2$ (using $k\le k^2$). Correct.

**Corollary.** Immediate from the extent consequence. It is correctly restricted to vectors that *have* a length-$k$ two-Lagrangian decomposition; it does not claim S43110. The comparison with the window $[1.263,3.26]$ is context only: the floor $1.263$ is for general vectors, and degree $2$ on a subclass is consistent with it.

**Small cases.**
1. $n=1$, $\{|0\rangle,|1\rangle,|+\rangle,|-\rangle\}$: $\Lambda_1=Z$, $\Lambda_2=X$, $K=0$, $d=1$, one sector, $a=b=2$, $ab=4>\frac12$: heavy, $U=\{|0\rangle,|1\rangle\}$, $G=I$, $|U|=2\le20$.
2. $n=1$, $\{|0\rangle,|+\rangle\}$: heavy ($ab=1>\frac12$), $U=\{|0\rangle,|1\rangle\}$. Without the replacement the Gram eigenvalues would be $1\pm2^{-1/2}$, outside $[\frac12,\frac32]$, so the heavy rule is needed here.
3. $n=2$, $\{|00\rangle,|{+}{+}\rangle\}$: $K=0$, $d=2$, $ab=1=2^d/4$: light. $M=(\frac12)$, eigenvalues exactly $\frac12,\frac32$. The boundary case is attained and allowed.
4. $n=2$, $\Lambda_1=\langle Z_1,Z_2\rangle$, $\Lambda_2=\langle Z_1,X_2\rangle$, $K=\langle Z_1\rangle$, $d=1$. List $\{|00\rangle,|0{+}\rangle,|1{-}\rangle\}$. Sector $Z_1=+1$: $a=b=1$, heavy, $U_+=\{|00\rangle,|01\rangle\}$. Sector $Z_1=-1$: $a=0$, $b=1$, light, $U_-=\{|1{-}\rangle\}$. $U$ is orthonormal, spans the list, $|U|=3\le12$, Lagrangians in $\{\Lambda_1,\Lambda_2\}$.

**Remark: comparison with S44860.** At $L=2$, $(2L)^{3^{L-1}-1}k^{3^{L-1}}=16k^3$ and the Gram interval is $(\frac34,\frac54)$. Correct as stated.

**Remark: the $W,W^\perp$ example.** $\Lambda_1$ is the $Z$-type and $\Lambda_2$ the $X$-type Lagrangian, so $K=0$, $d=n$, one sector. $a=b=2^{n/2}$, $ab=2^n>2^n/4$: heavy, $U$ is the computational basis, $|U|=2^n$, $k=2^{n/2+1}$, $k^2/4=2^n$. Correct. So the construction reaches degree $2$ with constant $\frac14$, against the bound $k+k^2$.

The "much smaller frame": $\mathrm{span}\,B$ is the set of states constant on cosets of $(W^\perp)^\perp=W$, i.e. the span of the $2^{n/2}$ coset states $|W+z\rangle$. $\mathrm{span}\,A\cap\mathrm{span}\,B=\mathbb C|W\rangle$, so $\dim\mathrm{span}(A\cup B)=2^{n/2+1}-1=k-1$. The set "$|x\rangle$, $x\in W$, together with the coset states of $W$" has $k$ elements spanning a space of dimension $k-1$: it is dependent, and its Gram matrix has eigenvalue $0$. With the trivial coset removed, the $|x\rangle$ ($x\in W$) and $|W+z\rangle$ ($z\notin W$) have disjoint supports and form an orthonormal frame of size $k-1$. So the claim is true after this correction. (That frame does not satisfy item 4, which the remark does not claim.)

**Remark: phases.** Not carded and depends on pull request 154; not checked.

### Issues

#### Required fixes

None affecting the Statement or its proof. One correction to a remark (presentation, not truth of the card):

1. README Remarks, "The construction is tight for itself": replace "together with the coset states of $W$" by "together with the coset states $|W+z\rangle$ for $z\notin W$", and say this is an orthonormal frame of size $k-1$. As written the set includes $|W\rangle=2^{-n/4}\sum_{x\in W}|x\rangle$ and is linearly dependent, so it is not a frame in the sense of item 3.

#### Optional fixes

1. Card Description, "What it does not say": "The size bound is attained by the construction" overstates. The example gives $|U|=k^2/4$, not $k+k^2$. Suggest "The degree $2$ of the size bound is attained (with $|U|=k^2/4$) by the construction on ...". The README already phrases it as "tight for itself"; it could add "up to a constant factor".
2. Card Description, same bullet: "That span has a much smaller frame" could add "an orthonormal one of size $k-1$", matching fix 1.
3. Item 3, light sectors: one line noting that the bound $\frac12$ is attained (test 3, $\{|00\rangle,|{+}{+}\rangle\}$) would explain why the interval is closed.
4. Item 2: state explicitly $\sum_\sigma a_\sigma b_\sigma\le|A||B|$ (nonnegative terms), which is the step between the two displayed sums.

### Verdict

The Statement is true and the proof is complete; items 1-4, the extent bound and the Corollary are correct. The only error is in a remark (a dependent set called a frame), which is fixed by removing one element and does not affect the card.

Verdict: Correct with minor fixes
