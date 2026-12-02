# A barrier for all linear rank methods

2026-12-02, run 7, written by the coordinating agent right after the referee reports on [[S42000]] and [[S42001]]. Carded in run 8 as [[S42002]] and refereed the same day (`06-referee-S42002.md`: Correct; remark 3 below is superseded by that report, which has a map with ratio tending to $\frac32$). It extends [[S42001]] from orthogonal unitary families to every linear map into matrices. If it survives a referee it says that no flattening of any kind certifies stabilizer rank $3$, exact or approximate. NORM-BASED.

## Statement

**Theorem.** Let $N=2^n$ and let $\Phi:\mathbb C^N\to\mathbb C^{a\times b}$ be linear and nonzero. Put $R=\max_\psi\mathrm{rank}\,\Phi(\psi)$ and $C=\max_s\mathrm{rank}\,\Phi(s)$ over $n$-qubit stabilizer states $s$. Then
$$C\ \ge\ \Big(1+\frac1N\Big)\frac R2,\qquad\text{so}\qquad\frac RC<2 .$$

**Corollary.** The bound $\chi(\psi)\ge\mathrm{rank}\,\Phi(\psi)/C$, valid for every linear $\Phi$ by subadditivity of rank, never gives more than $\chi(\psi)\ge2$. The same holds for its fixed-error forms, [[S42000]] included, and for any set of free states that is a projective 2-design.

## Proof

**Step 1 (compression to a square space with an invertible element).** Take $\psi_0$ with $\mathrm{rank}\,\Phi(\psi_0)=R$ and matrices $P\in\mathbb C^{R\times a}$, $J\in\mathbb C^{b\times R}$ with $P\Phi(\psi_0)J$ invertible. Put $\Phi_1(\varphi)=P\Phi(\varphi)J\in\mathbb C^{R\times R}$. Then $\mathrm{rank}\,\Phi_1(s)\le\mathrm{rank}\,\Phi(s)$ for all $s$, so it suffices to bound $C_1=\max_s\mathrm{rank}\,\Phi_1(s)$ from below.

**Step 2 (scaling).** Let $A_k=\Phi_1(e_k)$ for the computational basis $e_1,\dots,e_N$. The completely positive map $X\mapsto\sum_kA_kXA_k^\dagger$ is rank non-decreasing: for a subspace $U\subseteq\mathbb C^R$, $\dim\sum_kA_kU\ge\dim\Phi_1(\psi_0)U=\dim U$, since $\Phi_1(\psi_0)$ is an invertible combination of the $A_k$. By Gurvits's theorem on operator scaling (L. Gurvits, J. Comput. System Sci. 69 (2004); also Garg, Gurvits, Oliveira, Wigderson, arXiv:1511.03730), for every $\epsilon>0$ there are invertible $L,K$ such that $A_k'=LA_kK$ satisfy
$$\Big\|\sum_kA_k'A_k'^\dagger-I_R\Big\|\le\epsilon,\qquad\Big\|\sum_kA_k'^\dagger A_k'-I_R\Big\|\le\epsilon .$$
Put $\Phi_2(\varphi)=L\Phi_1(\varphi)K$. Ranks are unchanged: $\mathrm{rank}\,\Phi_2(\varphi)=\mathrm{rank}\,\Phi_1(\varphi)$ for every $\varphi$.

**Step 3 (two second moments).** For a unit vector $\varphi=\sum_k\varphi_ke_k$ put $G(\varphi)=\Phi_2(\varphi)^\dagger\Phi_2(\varphi)$, $X(\varphi)=\mathrm{tr}\,G$ and $Y(\varphi)=\mathrm{tr}\,G^2$. Write $Q_a=\sum_kA_k'A_k'^\dagger$, $Q_b=\sum_kA_k'^\dagger A_k'$, $\tau=\mathrm{tr}\,Q_a=\mathrm{tr}\,Q_b$, and $Q_N$ for the $N\times N$ matrix with entries $\mathrm{tr}(A_k'^\dagger A_l')$, so $X(\varphi)=\langle\varphi|Q_N|\varphi\rangle$ and $\mathrm{tr}\,Q_N=\tau$. Over a projective 2-design, $\mathbb E[\bar\varphi_i\varphi_j\bar\varphi_k\varphi_l]=(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{jk})/(N(N+1))$. Hence
$$\mathbb E\,X^2=\frac{\tau^2+\mathrm{tr}\,Q_N^2}{N(N+1)}\ \ge\ \frac{\tau^2(1+1/N)}{N(N+1)},\qquad\mathbb E\,Y=\frac{\mathrm{tr}\,Q_b^2+\mathrm{tr}\,Q_a^2}{N(N+1)},$$
using $\mathrm{tr}\,Q_N^2\ge\tau^2/N$ for the first and $Y=\sum\bar\varphi_i\varphi_j\bar\varphi_k\varphi_l\,\mathrm{tr}(A_i'^\dagger A_j'A_k'^\dagger A_l')$ for the second.

**Step 4 (a good stabilizer state).** Let $\lambda=\mathbb E X^2/\mathbb E Y$, the averages taken over the uniform stabilizer state, which is a 2-design. Then $\mathbb E[X^2-\lambda Y]=0$. If $\Phi_2(s)=0$ the term is $0$; the stabilizer states span, so $\Phi_2(s)\ne0$ for some $s$; hence some $s$ with $\Phi_2(s)\ne0$ has $X(s)^2\ge\lambda Y(s)$. For that $s$, $\mathrm{rank}\,\Phi_2(s)=\mathrm{rank}\,G(s)\ge X(s)^2/Y(s)\ge\lambda$.

**Step 5 (the value of $\lambda$).** By Step 2 the eigenvalues of $Q_a$ and $Q_b$ lie in $[1-\epsilon,1+\epsilon]$, so $\tau\ge R(1-\epsilon)$ and $\mathrm{tr}\,Q_a^2,\mathrm{tr}\,Q_b^2\le R(1+\epsilon)^2$. Therefore
$$C\ \ge\ C_1\ \ge\ \lambda\ \ge\ \Big(1+\frac1N\Big)\frac{R^2(1-\epsilon)^2}{2R(1+\epsilon)^2}=\Big(1+\frac1N\Big)\frac R2\cdot\frac{(1-\epsilon)^2}{(1+\epsilon)^2}$$
for every $\epsilon>0$. Let $\epsilon\to0$. $\square$

## Checks and remarks

1. $C=1$ forces $R=1$, and $C=2$ forces $R\le3$. These agree with the direct argument that $2\times2$ and $3\times3$ minors are forms of degree $2$ and $3$ vanishing on a 3-design.
2. [[S42001]] is the case of Step 3 where no scaling is needed: for orthogonal unitaries with $D\le N$ the map is already balanced.
3. The Schmidt flattening across a cut and the diagonal embedding have $R=C$; the referee's seven Paulis on three qubits have $R/C=7/6$. Whether $R/C$ can approach $2$ is not known to me.
4. The only property of stabilizer states used is the 2-design property. The theorem therefore explains why the known lower bounds on stabilizer rank (subset sums, extent, spectral points) are not rank arguments, and it is the analogue for stabilizer rank of the barriers for rank methods in arithmetic complexity (Efremenko, Garg, Oliveira, Wigderson, 2018).
5. Not covered: methods that are not linear in $\psi$ (flattenings of $\psi^{\otimes k}$, spectral points), and rank bounds that use more than subadditivity.

## To do

- Card it (next free id S42002) and send it to a fresh-context referee, who should attack Step 2 (the exact statement of Gurvits's theorem and its hypothesis) and Step 4, and look for a counterexample at $n=2$.
- Literature check: is this in the literature for stabilizer rank? Search before the word "new".
- Duplicate check against [[S4512]], [[S4511]], [[S4514]] and the certificate barriers [[S4455]], [[S39981]].
