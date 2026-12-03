# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s44140

## 02-referee-S44140

Fresh-context referee of the theorem S44140. Proof: `README.md#01-frame-renyi`, Theorem A (part 1) and Corollary B (parts 2 and 3). I checked the `## Statement` of the card word by word against the proof, constants included.

### Normalisation

[[S41400]] defines $\Psi_2(f)=2^{-n}\sum_{P}|\langle f|P|f\rangle|^4$ over the $4^n$ Hermitian strings $P_{a,b}=i^{a\cdot b}X^aZ^b$. The proof file uses the same sum and the same factor $2^{-n}$. Check: a stabilizer state has $2^n$ nonzero terms of modulus 1, so $\Psi_2=1$, as S41400(1) says. The stabilizer states are unit vectors (orbit of $|0^n\rangle$, [[S0001]]), which is what $p_i=|\langle s_i|f\rangle|^2$ needs.

### Part 1 (Theorem A)

1. Expansion. The $4^n$ Hermitian strings satisfy $\mathrm{tr}(PQ)=2^n[P=Q]$ (two distinct strings multiply to a phase times a non-identity string, which is traceless). So they are an orthogonal basis of the $2^n\times2^n$ matrices, and $|s\rangle\langle s|=2^{-n}\sum_P\mathrm{tr}(P|s\rangle\langle s|)P=2^{-n}\sum_P\langle s|P|s\rangle P$. For a stabilizer state, $\langle s|P|s\rangle=\pm1$ when $\pm P$ is in the signed stabilizer group and $0$ otherwise, and there are exactly $2^n$ such strings. Correct.
2. $p_i=\langle f|s_i\rangle\langle s_i|f\rangle=2^{-n}\sum_P\epsilon_{s_i}(P)x_P$: apply the expansion between $\langle f|$ and $|f\rangle$. Correct. $x_P$ is real because $P$ is Hermitian, and $y_P$ is an integer.
3. First Hölder: $\sum_Py_Px_P\le\sum_P|y_P||x_P|\le\|x\|_4\|y\|_{4/3}$, with $\frac14+\frac34=1$. And $\|x\|_4^4=\sum_Px_P^4=2^n\Psi_2(f)$. Correct.
4. Support. $y_P\ne0$ forces $\epsilon_{s_i}(P)\ne0$ for some $i$, so $U$ lies in the union of $k$ sets of size $2^n$ and $|U|\le k2^n$. Repeated or overlapping groups only make $U$ smaller. Correct.
5. Second Hölder on $U$ with exponents $\frac32$ and $3$ ($\frac23+\frac13=1$): $\sum_{P\in U}|y_P|^{4/3}\cdot1\le(\sum_P|y_P|^{2})^{2/3}(\sum_{P\in U}1)^{1/3}$. Correct.
6. Overlap identity. $\mathrm{tr}(|s_i\rangle\langle s_i|\,|s_j\rangle\langle s_j|)=|\langle s_i|s_j\rangle|^2$. Expanding both projectors and using $\mathrm{tr}(PQ)=2^n[P=Q]$ gives $2^{-2n}\cdot2^n\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P)$. So $\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P)=2^n|\langle s_i|s_j\rangle|^2$, and summing over $i,j$ gives $\sum_Py_P^2=2^nS$. Correct. Check at $i=j$: the left side counts the $2^n$ stabilizers, the right side is $2^n$.
7. Assembly. $\|y\|_{4/3}=(\sum|y|^{4/3})^{3/4}\le(2^nS)^{1/2}(k2^n)^{1/4}$. Then $\sum_ip_i\le2^{-n}\cdot2^{n/4}\Psi_2^{1/4}\cdot2^{n/2}S^{1/2}\cdot2^{n/4}k^{1/4}=\Psi_2^{1/4}S^{1/2}k^{1/4}$, and the powers of $2^n$ cancel exactly. Both sides are nonnegative, so taking fourth powers gives $(\sum_ip_i)^4\le kS^2\Psi_2$. Since $S\ge k\ge1>0$ we may divide, which is part 1 exactly as stated. Correct.
8. Sanity at $k=1$: $S=1$, and the bound is $\Psi_2\ge|\langle s|f\rangle|^4$. Taking the best $s$ gives $F_S^4\le\Psi_2$, which agrees with S41400(4) at $q=2$.

### Part 2 (Corollary B.1)

For pairwise orthogonal unit $s_i$ and $f$ in their span, Parseval gives $\sum_ip_i=\|f\|^2=1$. The Gram matrix is $I$, so $S=k$. Part 1 gives $\Psi_2\ge1/(k\cdot k^2)=k^{-3}$. Correct. Checks: at $k=1$ the bound is $\Psi_2\ge1$, which is sharp for a stabilizer state. At $k=2$, $m=1$, the state of S44141 has $\Psi_2=9/16\ge1/8$ (computed by hand in `referees.md#03-referee-s44141`).

### Part 3 (Corollary B.2)

1. Gershgorin. $G_{ij}=\langle s_i|s_j\rangle$ is Hermitian with unit diagonal, and each row has off-diagonal absolute sum at most $(k-1)\eta\le\frac12$. So every eigenvalue lies in $[\frac12,\frac32]$, $G$ is positive definite, and the $s_i$ are linearly independent. Correct.
2. Frame inequality. Write $f=\sum_jc_js_j$. Then $\|f\|^2=c^*Gc=1$ and $\langle s_i|f\rangle=(Gc)_i$, so $\sum_ip_i=\|Gc\|^2=c^*G^2c$. Also $G^2-\lambda_{\min}G=G^{1/2}(G-\lambda_{\min}I)G^{1/2}\succeq0$. Hence $\sum_ip_i\ge\lambda_{\min}(G)\,c^*Gc\ge\frac12$. Correct.
3. Bound on $S$. $S=k+\sum_{i\ne j}|G_{ij}|^2\le k+k(k-1)\eta^2$. For $k\ge2$ the hypothesis gives $\eta\le\frac1{2(k-1)}\le\frac12$, so $(k-1)\eta^2=((k-1)\eta)\eta\le\frac\eta2\le\frac14$. For $k=1$ the off-diagonal sum is empty and $S=1$. Either way $S\le\frac54k$. Correct.
4. Final algebra: $\Psi_2\ge(\frac12)^4/(k\cdot\frac{25}{16}k^2)=\frac1{16}\cdot\frac{16}{25k^3}=\frac1{25}k^{-3}$. Correct.

### Attempts to break it

- Linearly dependent or repeated $s_i$ in part 1: the proof never uses independence. $S$ counts the repeats, and the bound stays valid.
- $f$ outside the span in part 1: allowed, since only $\sum_ip_i$ enters.
- No hidden constant. Every power of $2^n$ cancels in step 7, and the exponents $\frac14,\frac12,\frac14$ give $kS^2$ after the fourth power.

I found no gap. The statement is proved exactly as worded, constants included.

Verdict: Correct

# 03-referee-s44141

## 03-referee-S44141

Fresh-context referee of the proposition S44141. Proof: `README.md#01-frame-renyi`, Proposition C. $\Psi_2$ is normalised as in [[S41400]]: $2^{-n}\sum_P x_P^4$ over the $4^n$ Hermitian strings, here with $n=r+m$.

### Hypotheses and setup

1. Symplectic spreads exist for every $m$. The proof only asserts this, but it is standard (Wootters-Fields 1989; Bandyopadhyay-Boykin-Roychowdhury-Vatan 2002). An explicit construction:
   - Identify $\mathbb F_2^{2m}$ with $\mathbb F_{2^m}^2$ and use the form $\omega((x,y),(x',y'))=\mathrm{Tr}(xy'+x'y)$. It is alternating and nondegenerate, so it is equivalent to the standard symplectic form.
   - The $2^m+1$ subspaces are $L_a=\{(x,ax)\}$ for $a\in\mathbb F_{2^m}$, plus $L_\infty=\{(0,y)\}$. Each has dimension $m$ and is isotropic, since $\omega=\mathrm{Tr}(2axx')=0$. Distinct ones meet only in $0$.
   - Lagrangian subspaces lift to stabilizer groups, so distinct spread members give stabilizer groups whose unsigned Pauli strings share only $I$.
2. Wording remark (harmless). A maximal abelian subgroup of the full Pauli group contains the centre $\{\pm I,\pm iI\}$, so read literally, "meet only in $\pm I$" can never hold. The intended reading, which the proof uses, is: the $\mathcal G_i$ are stabilizer groups (signed, without $-I$) whose unsigned strings meet only in $I$. Equivalently, their images in $\mathbb F_2^{2m}$ are distinct members of a spread. A stabilizer state of $\mathcal G_i$ means a joint eigenvector, which is a stabilizer state. I read the statement in this sense. If a coordinator wants cleaner wording, the fix belongs in a successor card, not here.
3. $k=2^r\le2^m<2^m+1$ because $m\ge r$, so $k$ distinct members are available. Correct.
4. Orthonormality. The states $|i\rangle|m_i\rangle$ for distinct $i$ are orthogonal through the label register, and each has unit norm. Each is a stabilizer state: a computational basis state tensored with a stabilizer state. So $\|f\|^2=k\cdot\frac1k=1$, and by [[S0001]], $\chi(f)\le k$. Correct.

### The expansion

$\langle i|X^aZ^b|j\rangle=(-1)^{b\cdot j}[i=j+a]$, and $i^{a\cdot b}$ has modulus 1. So $x_{A\otimes B}=\frac1k\sum_i\omega_i\langle m_i|B|m_{i+a}\rangle$ with $|\omega_i|=1$. Correct.

### Case $a\ne0$

1. Same basis. $B$ conjugates $\mathcal G_{i+a}$ to itself up to signs, so $B|m_{i+a}\rangle$ is a joint eigenvector of $\mathcal G_{i+a}$, that is, an element of the same eigenbasis.
2. Overlap. For stabilizer states $u,v$ with signed groups $S_u,S_v$, $|\langle u|v\rangle|^2$ equals $|S_u\cap S_v|/2^m$ when no string occurs with opposite signs, and $0$ otherwise. Here $i\ne i+a$, so the unsigned groups meet only in $I$: no sign conflict is possible, and $|\langle m_i|B|m_{i+a}\rangle|=2^{-m/2}$ exactly. Correct.
3. Hence $|x|\le2^{-m/2}$ and $x^4\le2^{-2m}$. The count is $(k-1)\cdot k\cdot4^m\le k^24^m$. The contribution is at most $2^{-r-m}k^24^m2^{-2m}=k^{-1}2^{-m}k^2=k2^{-m}$. Correct.

### Case $a=0$, $B=I$

$x=\frac1k\sum_i(-1)^{b\cdot i}=[b=0]$. The contribution is $2^{-n}=k^{-1}2^{-m}$. Correct.

### Case $a=0$, $B\ne I$

1. $\langle m_i|B|m_i\rangle=\pm1$ when $\pm B\in\mathcal G_i$, and $0$ otherwise. The groups share no non-identity string, so at most one $i_0$ contributes, and $x=\pm\frac1k$ or $x=0$. Correct.
2. Count. The non-identity strings of the $k$ groups are disjoint, which gives $k(2^m-1)$ choices of $B$ with $x\ne0$, times $k$ choices of $b$. The contribution is $2^{-r-m}\cdot k^2(2^m-1)\cdot k^{-4}=k^{-3}(1-2^{-m})\le k^{-3}$. Correct.

### Total

$\Psi_2\le k^{-3}(1-2^{-m})+k2^{-m}+k^{-1}2^{-m}\le k^{-3}+(k+1)2^{-m}$. Correct, with room to spare (the exact $a\ne0$ count is $(k-1)k$, not $k^2$). The remark "with $2^m\ge(k+1)k^3$, $\Psi_2\le2k^{-3}$" is in the Description, and it also holds.

### Hand checks

- $k=1$ ($r=0$): $f=|m_0\rangle$ is a stabilizer state. The cases give exactly $2^{-m}+(1-2^{-m})=1$, and the bound $1+2\cdot2^{-m}$ holds.
- $k=2$, $m=1$: $\mathcal G_0=\langle Z\rangle$, $\mathcal G_1=\langle X\rangle$, $f=(|0\rangle|0\rangle+|1\rangle|+\rangle)/\sqrt2$. Direct computation:
  - $a=0,B=I$: one Pauli with $x=1$.
  - $a=0$, $B\in\{Z,X\}$: four Paulis with $|x|=\frac12$; $B=Y$ gives $0$.
  - $A=X$: $x=\mathrm{Re}\langle0|B|+\rangle$, which is $2^{-1/2}$ for $B=I,X,Z$ and $0$ for $B=Y$.
  - $A=Y$: $x=\mathrm{Im}\langle0|B|+\rangle$, which is nonzero only for $B=Y$, where $|x|=2^{-1/2}$.

  Parseval check: $\sum x^2=1+1+2=4=2^n$. Then $\Psi_2=\frac14(1+\frac14+1)=\frac9{16}$. The bound is $\frac18+\frac32$, and S44140(2) gives the lower bound $\frac18$. All consistent. The case $a=0,B\ne I$ gives exactly $\frac1{16}=k^{-3}(1-2^{-m})$, as predicted.

I found no gap in the proof. The only issue is the loose phrase "meet only in $\pm I$" (item 2 of the setup), which does not affect the proof under its evident meaning.

Verdict: Correct
