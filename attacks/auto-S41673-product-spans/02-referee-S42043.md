# Referee report on S42043

Referee of `ledger/cards/S42043-SA-T-for-product-spans-with-sector-admissible-letters.md`, proof in `attacks/auto-S41673-product-spans/01-product-spans.md` sections 0 to 2. Written by a referee who did not write the proof.

## 1. Statement as read

$S$ is a set of $R$ distinct words (distinct tuples of the six letters, hence distinct rays). $L_j$ is a singleton or one of the five listed pairs, $p_j\in\{0,1,1-\rho\}$ with $\rho=2^{-1/2}$, and the claim is $\mathrm{cap}_{W_S}\le F^m/\mathbb E_U\max(R^{-1},\prod_{j\in U}|L_j|^{-1})\le RF^m$. Theorem 2 of the proof file states the same thing with the same $p_j$. Throughout, $\xi=1/F=4-2\sqrt2$, $\kappa=3-2\sqrt2=\tan^2(\pi/8)$; I checked $1+\kappa=4-2\sqrt2=\xi$.

## 2. Lemma 1: normalisation, kernel formula, Schur complement

Correct.

- $x_a=a/\langle T|a\rangle$ gives $\langle T|x_a\rangle=1$ and $\langle x_a|=\langle a|/\overline{\langle T|a\rangle}=\langle a|/\langle a|T\rangle$, so $\langle x_a|x_b\rangle=\langle a|b\rangle/(\langle a|T\rangle\langle T|b\rangle)$ and $k(a,a)=1/f_a$. All six overlaps are nonzero (computed in §3 below). For words the product structure gives $\langle T^{\otimes m}|x_A\rangle=1$ and $K(A,B)=\prod_jk(A_j,B_j)$.
- $\mathrm{cap}_W=\|P_WT^{\otimes m}\|^2=\max_{0\ne y\in W}|\langle T^{\otimes m}|y\rangle|^2/\|y\|^2$ (unit target). With $y=\sum_A\mu_Ax_A$ the numerator is $|\sum\mu_A|^2$ and the denominator is $\mu^*K\mu$; $W_S=\mathrm{span}\{x_A\}$ because each $x_A$ is a nonzero multiple of $|A\rangle$.
- For $K\succ0$: $|\mathbf 1^*\mu|=|(K^{-1}\mathbf 1)^*K\mu|\le(\mathbf 1^*K^{-1}\mathbf 1)^{1/2}(\mu^*K\mu)^{1/2}$, equality at $\mu=K^{-1}\mathbf 1$. So the sup is $\mathbf 1^*K^{-1}\mathbf 1$.
- Schur complement: for $K\succ0$ and $t>0$, $\begin{pmatrix}K&\mathbf 1\\\mathbf 1^*&t\end{pmatrix}\succeq0$ iff $t-\mathbf 1^*K^{-1}\mathbf 1\ge0$ (complement of $K$) iff $K-t^{-1}\mathbf 1\mathbf 1^*\succeq0$ (complement of $t$). With $t=RF^m$, $t^{-1}=\xi^m/R$. Correct.

## 3. Clifford frame and the six values of c

Correct. Write $\omega=e^{i\pi/4}$, $\theta=\pi/8$.

Overlaps, directly. $\langle T|{+}\rangle=(1+\bar\omega)/2$, $\langle T|{+i}\rangle=(1+\omega)/2$, both of squared modulus $(2+\sqrt2)/4=F$. $\langle T|{-}\rangle=(1-\bar\omega)/2$, $\langle T|{-i}\rangle=(1-\omega)/2$, squared modulus $(2-\sqrt2)/4=1-F$. $\langle T|0\rangle=2^{-1/2}$, $\langle T|1\rangle=\bar\omega/\sqrt2$, $f=\frac12$. So top, middle, bottom are as in §0, and all overlaps are nonzero.

The map $\Gamma=S^\dagger HS^\dagger$. $S^\dagger|T\rangle=(|0\rangle+\bar\omega|1\rangle)/\sqrt2$; $H$ of it is $\frac12[(1+\bar\omega)|0\rangle+(1-\bar\omega)|1\rangle]=e^{-i\theta}(\cos\theta|0\rangle+i\sin\theta|1\rangle)$ using $1\pm e^{-2i\theta}=e^{-i\theta}(2\cos\theta,\ 2i\sin\theta)$; then $S^\dagger$ gives $e^{-i\theta}(\cos\theta|0\rangle+\sin\theta|1\rangle)=e^{-i\pi/8}\hat v$. Confirmed.

Images of the six states (up to phase): $\Gamma|{+}\rangle\propto|{+}\rangle$, $\Gamma|{-}\rangle\propto|{-}\rangle$, $\Gamma|0\rangle=|{-i}\rangle$, $\Gamma|1\rangle=|{+i}\rangle$, $\Gamma|{+i}\rangle=|0\rangle$, $\Gamma|{-i}\rangle\propto|1\rangle$. Since $\langle\Gamma T|\Gamma x_a\rangle=1$, $\Gamma x_a=e^{-i\pi/8}(\hat v+c_a\hat v^\perp)$ with $c_a=\langle\hat v^\perp|\Gamma a\rangle/\langle\hat v|\Gamma a\rangle$ (phase-free ratio). My values:

| letter | image | $c$ |
|---|---|---|
| $+$ | $\lvert+\rangle$ | $\sin\theta/\cos\theta=\sqrt\kappa$ |
| $+i$ | $\lvert0\rangle$ | $-\sqrt\kappa$ |
| $0$ | $\lvert{-i}\rangle$ | $-i$ |
| $1$ | $\lvert{+i}\rangle$ | $+i$ |
| $-$ | $\lvert-\rangle$ | $-\cot\theta=-1/\sqrt\kappa$ |
| $-i$ | $\lvert1\rangle$ | $\cot\theta=1/\sqrt\kappa$ |

So $c\in\{\pm\sqrt\kappa,\pm i,\pm1/\sqrt\kappa\}$ as claimed, and $k(a,b)=1+\bar c_ac_b$ (unitary invariance). Products: top pair $(\sqrt\kappa)(-\sqrt\kappa)=-\kappa$; bottom pair $(-1/\sqrt\kappa)(1/\sqrt\kappa)=-1/\kappa$; $\{+,-\}$: $-1$; $\{+i,-i\}$: $-1$; $\{0,1\}$: $\bar c_0c_1=(i)(i)=-1$. Top-middle $\pm i\sqrt\kappa$, middle-bottom $\pm i/\sqrt\kappa$, $\{+,-i\}$ and $\{+i,-\}$ give $+1$. All as stated.

Independent check without $\Gamma$ (the only entries the proof needs):
- $k({+},{+i})=\frac{(1+i)/2}{((1+\omega)/2)^2}=\frac{2\sqrt2e^{i\pi/4}}{4\cos^2\theta\,e^{i\pi/4}}=\rho\xi=2\sqrt2-2=1-\kappa$.
- $k({-},{-i})=\frac{(1+i)/2}{((1-\omega)/2)^2}$, and $(1-\omega)^2=-4\sin^2\theta\,e^{i\pi/4}$, so $k=-\rho/(1-F)=-(2+2\sqrt2)=1-1/\kappa$ (since $1/\kappa=3+2\sqrt2$).
- Orthogonal pairs: $\langle a|b\rangle=0$, so $k=0=1+(-1)$.
- Diagonal: $1/F=\xi=1+\kappa$, $1/\tfrac12=2=1+1$, $1/(1-F)=1/\sin^2\theta=1+\cot^2\theta=1+1/\kappa$.

## 4. The five two-letter sets and the pairs used in the proof

Correct. In the original frame (the Statement's letters, not the $\Gamma$ images): $\{|+\rangle,|{+i}\rangle\}$ is the top pair ($f=F$ for both), $\{|-\rangle,|{-i}\rangle\}$ the bottom pair ($f=1-F$), and $\{|0\rangle,|1\rangle\}$, $\{|+\rangle,|-\rangle\}$, $\{|{+i}\rangle,|{-i}\rangle\}$ are the three orthogonal pairs. $\{|+\rangle,|-\rangle\}$ and $\{|{+i}\rangle,|{-i}\rangle\}$ are each one top and one bottom letter, $\{|0\rangle,|1\rangle\}$ is the middle pair. The Statement assigns $p=1$ exactly to the two top/bottom orthogonal pairs and $p=1-\rho$ to the top pair, the bottom pair and $\{|0\rangle,|1\rangle\}$, which is the assignment of Theorem 2 and Lemma 2.1.

## 5. Lemma 2.1, case by case

Correct. With $q=\xi(1-p)$, $d=\xi p$, so $q+d=\xi$. The matrix $k|_L-qJ-dI$ has diagonal $1/f_a-\xi\in\{0,\ 1-\kappa,\ 1/\kappa-\kappa\}$ (top, middle, bottom; all $\ge0$) and off-diagonal $k(a,b)-q$ (the other entry is its conjugate, $q$ real).

Constants: $\xi(1-\rho)=(4-2\sqrt2)(1-1/\sqrt2)=4-2\sqrt2-2\sqrt2+2=6-4\sqrt2=2\kappa$, so for $p=1-\rho$: $d=2\kappa$, $q=\xi-2\kappa=1-\kappa$. Also $2\kappa F=\kappa(1+\rho)=(3-2\sqrt2)(1+\tfrac1{\sqrt2})=1-\tfrac{\sqrt2}2=1-\rho$, as the file says.

- Singleton, $p=0$: $q=\xi$, $d=0$, need $1/f_a\ge\xi$, true since $f_a\le F$. (In fact any $p$ works for a singleton, since $q+d=\xi$.)
- Top pair, $p=1-\rho$: diagonal $0,0$; off-diagonal $(1-\kappa)-(1-\kappa)=0$. Zero matrix.
- Bottom pair, $p=1-\rho$: diagonal $1/\kappa-\kappa$ twice; off-diagonal $(1-1/\kappa)-(1-\kappa)=-(1/\kappa-\kappa)$. Equals $(1/\kappa-\kappa)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0$ (note $1/\kappa-\kappa=4\sqrt2>0$).
- $\{|0\rangle,|1\rangle\}$, $p=1-\rho$: diagonal $1-\kappa$ twice; off-diagonal $0-(1-\kappa)$. Equals $(1-\kappa)\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\succeq0$.
- $\{|+\rangle,|-\rangle\}$, $\{|{+i}\rangle,|{-i}\rangle\}$, $p=1$: $q=0$, $d=\xi$; diagonal $0$ (top letter) and $1/\kappa-\kappa$ (bottom letter); off-diagonal $k=0$. Diagonal PSD.

Also $qJ+dI\succeq0$ in every case ($q,d\ge0$), needed in §6. I also checked that $p=1-\rho$ is impossible for $\{|+\rangle,|-\rangle\}$ (top diagonal entry $0$ with off-diagonal $-(1-\kappa)\ne0$), so the Statement's $p=1$ there is the right choice; for $\{|0\rangle,|1\rangle\}$ the choice $p=1$ would also be valid but weaker (see §10), so the Statement uses the better one.

## 6. Tensor products and principal submatrices

Correct. $A\otimes C-B\otimes D=(A-B)\otimes C+B\otimes(C-D)$, each term a tensor product of PSD matrices, so PSD; induct over $j$ (each $k|_{L_j}$ is a Gram matrix, so PSD, and each $q_jJ+d_jI\succeq0$). The full product $\bigotimes_jk|_{L_j}$ is indexed by $L_1\times\dots\times L_m$; since the words of $S$ are distinct elements of this product, $K$ is its principal submatrix on $S$, and $v^*Mv\ge0$ for $v$ supported on $S$ gives the restriction.

## 7. Expansion into J and I sectors

Correct. $q_jJ+d_jI=\xi[(1-p_j)J+p_jI]$, so $\bigotimes_j(q_jJ+d_jI)=\xi^m\sum_{U}\prod_{j\in U}p_j\prod_{j\notin U}(1-p_j)\,J_{U^c}\otimes I_U=\xi^m\,\mathbb E_UJ_{U^c}\otimes I_U$ with $\Pr[j\in U]=p_j=d_j/\xi$ independently. On a singleton $J=I=[1]$, consistent with $p_j=0$. The entry of $J_{U^c}\otimes I_U$ at $(A,B)$ is $1$ iff $A_U=B_U$.

## 8. Cauchy-Schwarz on marginals

Correct. $\mu^*(J_{U^c}\otimes I_U)|_{S\times S}\,\mu=\sum_{A,B:\,A_U=B_U}\bar\mu_A\mu_B=\sum_a|\mu_U(a)|^2$, $\mu_U(a)=\sum_{A\in S:A_U=a}\mu_A$. The number of $a$ with a nonempty fibre is at most $\min(R,\prod_{j\in U}|L_j|)$, and $\sum_a\mu_U(a)=\sum_A\mu_A$. Cauchy-Schwarz: $|\sum\mu|^2\le N\sum_a|\mu_U(a)|^2$ with $N\le\min(R,|L^U|)$, i.e. $\sum_a|\mu_U(a)|^2\ge|\sum\mu|^2\max(R^{-1},|L^U|^{-1})$. Averaging over $U$: $\mu^*K\mu\ge\xi^m|\sum\mu|^2\,\mathbb E_U\max(R^{-1},|L^U|^{-1})$ for every $\mu\in\mathbb C^S$.

## 9. Linearly dependent words

Correct. Lemma 1's formula $\mathbf 1^*K^{-1}\mathbf 1$ needs independence, but the proof only uses the sup form: $\mathrm{cap}_{W_S}=\sup\{|\sum\mu|^2/\mu^*K\mu:\ \sum_A\mu_Ax_A\ne0\}$, valid for any $S$ since $W_S=\mathrm{span}\{x_A\}$ and $\|\sum\mu_Ax_A\|^2=\mu^*K\mu>0$ exactly when the vector is nonzero. The inequality of §8 holds for all $\mu$, so it bounds this sup. (It also shows $\sum\mu=0$ whenever $\mu\in\ker K$, consistent with $\langle T^{\otimes m}|y\rangle=0$ for $y=0$.) The Statement uses $R=|S|$, not $\dim W_S$, so no reduction to an independent subset is needed for the card; the file's remark that one may drop words to get $R=\dim W_S$ is also right (a subset of a sector-admissible set is a singleton or the same set).

## 10. Final inequality

Correct. $\mathrm{cap}_{W_S}\le1/(\xi^m\,\mathbb E_U\max(\cdot))=F^m/\mathbb E_U\max(R^{-1},|L^U|^{-1})$, and $\max(\cdot)\ge R^{-1}$ gives $\le RF^m$. The expectation is positive, so the bound is well defined.

Sanity checks (my own). $m=1$, $S=\{|+\rangle,|{+i}\rangle\}$: $W$ is all of $\mathbb C^2$, cap $=1$; $\mathbb E\max=\rho\cdot1+(1-\rho)\cdot\frac12=F$, bound $1$: tight. Same for the bottom pair and $\{0,1\}$. $S=\{|+\rangle,|-\rangle\}$: $U=\{1\}$ always, bound $2F\ge1$. $m=2$, $S=\{|{+}{+}\rangle,|{-}{-}\rangle\}$: orthogonal, true cap $F^2+(1-F)^2$; bound: $U=\{1,2\}$, $\max(\frac12,\frac14)=\frac12$, bound $2F^2\ge F^2+(1-F)^2$. Consistent.

Containment of S41670: with the top pair at every qubit the bound is S41670's first bound ($|U|\sim\mathrm{Bin}(m,1-\rho)$). If some qubit of an S41670 family carries a single letter, S42043 uses $p_j=0$ there, which gives a bound at least as strong, because $\max(R^{-1},|L^U|^{-1})$ is non-increasing in $U$ and $U$ can be coupled to shrink; alternatively Lemma 2.1 holds for a singleton with any $p$. So S42043 contains S41670.

## Remarks

1. The Clifford frame is not needed for Theorem 2: the only kernel values used (diagonals, top pair, bottom pair, orthogonal pairs) follow from direct overlaps, which I recomputed in §3. The frame is needed for Proposition 3 (another card), and its values are right.
2. The proof file's parenthetical "(if the words are dependent, $K$ is singular ...)" is correct but terse; §9 above spells it out. The argument never uses the Schur-complement form of Lemma 1, only the sup form.
3. For $\{|0\rangle,|1\rangle\}$ the choice $p=1$ would also give a valid one-qubit minorant; $p=1-\rho$ is the better (smaller) choice and is what the Statement uses.
4. Unrelated to this card: the Description of S0040 says "$\mathrm{cap}_M\le MF$ holds iff the $M$ states are orthonormal", which is not right as an "iff" (S42043 itself gives non-orthonormal families with $\mathrm{cap}\le RF^m$). It does not affect S42043, which uses S0040 only for the definition of capture.

Verdict: Correct

