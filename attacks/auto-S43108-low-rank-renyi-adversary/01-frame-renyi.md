# 01 Frame Renyi inequality

## Notation

$n$ qubits. $\mathcal P_n$ is the set of $4^n$ Hermitian Pauli strings $P\in\{I,X,Y,Z\}^{\otimes n}$. For a unit vector $f$ put $x_P=\langle f|P|f\rangle\in\mathbb R$ and $\Psi_2(f)=2^{-n}\sum_Px_P^4$, as in [[S41400]].

For a stabilizer state $s$ put $\epsilon_s(P)=\langle s|P|s\rangle\in\{0,\pm1\}$. It is nonzero exactly on the $2^n$ Paulis that stabilize $s$ up to sign. Then $|s\rangle\langle s|=2^{-n}\sum_P\epsilon_s(P)P$.

## Theorem A

Let $s_1,\dots,s_k$ be stabilizer states on $n$ qubits and $f$ a unit vector. Put $p_i=|\langle s_i|f\rangle|^2$ and $S=\sum_{i,j}|\langle s_i|s_j\rangle|^2$. Then
$$\Psi_2(f)\ \ge\ \frac{(\sum_ip_i)^4}{k\,S^2}.$$

*Proof.*

*Step 1.* Put $y_P=\sum_i\epsilon_{s_i}(P)$. Since $p_i=\langle f|s_i\rangle\langle s_i|f\rangle=2^{-n}\sum_P\epsilon_{s_i}(P)x_P$,
$$\textstyle\sum_ip_i=2^{-n}\sum_Py_Px_P\le2^{-n}\|x\|_4\|y\|_{4/3}$$
by Hölder. Here $\|x\|_4^4=2^n\Psi_2(f)$.

*Step 2.* Let $U=\{P:y_P\ne0\}$. It is contained in the union of the $k$ stabilizer groups, so $|U|\le k2^n$. Hölder with exponents $\frac32$ and $3$ gives
$$\textstyle\sum_P|y_P|^{4/3}\le(\sum_Py_P^2)^{2/3}|U|^{1/3}.$$

*Step 3.* Expanding both projectors,
$$\mathrm{tr}(|s_i\rangle\langle s_i|s_j\rangle\langle s_j|)=2^{-2n}\sum_{P,Q}\epsilon_{s_i}(P)\epsilon_{s_j}(Q)\,\mathrm{tr}(PQ)=2^{-n}\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P).$$
So $\sum_P\epsilon_{s_i}(P)\epsilon_{s_j}(P)=2^n|\langle s_i|s_j\rangle|^2$, and $\sum_Py_P^2=2^nS$.

*Step 4.* Hence $\|y\|_{4/3}\le(2^nS)^{1/2}(k2^n)^{1/4}$, and
$$\textstyle\sum_ip_i\le2^{-n}(2^n\Psi_2)^{1/4}(2^nS)^{1/2}(k2^n)^{1/4}=\Psi_2^{1/4}S^{1/2}k^{1/4}.$$
Raising to the fourth power gives the claim. $\square$

For $k=1$ it is $\Psi_2\ge F(f)^4$, the bound of [[S41400]](4).

## Corollary B (orthogonal and near-orthogonal spans)

Let $f$ be a unit vector in the span of stabilizer states $s_1,\dots,s_k$.
1. If the $s_i$ are pairwise orthogonal, then $\Psi_2(f)\ge k^{-3}$.
2. If $|\langle s_i|s_j\rangle|\le\eta$ for all $i\ne j$, with $(k-1)\eta\le\frac12$, then $\Psi_2(f)\ge\frac1{25}k^{-3}$.

So every vector with a stabilizer decomposition of $k$ near-orthogonal terms has $\Psi_2\ge\frac1{25}k^{-3}$: Renyi degree 3 on this class.

*Proof.*

1. The $s_i$ are orthonormal and $f$ lies in their span, so $\sum_ip_i=\|f\|^2=1$ and $S=k$.
2. Let $G$ be the Gram matrix of the $s_i$. By Gershgorin its eigenvalues lie in $[1-(k-1)\eta,\,1+(k-1)\eta]\subseteq[\frac12,\frac32]$, so $G$ is invertible.
   - Write $f=\sum_ic_is_i$. Then $1=\|f\|^2=c^*Gc$ and $\sum_ip_i=\|Gc\|^2=c^*G^2c\ge\lambda_{\min}(G)\,c^*Gc\ge\frac12$.
   - Also $S\le k+k(k-1)\eta^2\le k+\frac k4$, because $(k-1)\eta^2\le\frac\eta2\le\frac14$.
   - So $\Psi_2\ge(\frac12)^4/(k\cdot\frac{25}{16}k^2)=\frac1{25}k^{-3}$. $\square$

## Proposition C (degree 3 is sharp on orthogonal spans)

Let $k=2^r$ and $m\ge r$, and $n=r+m$.
- Take $k$ distinct stabilizer groups $\mathcal G_i$, $i\in\mathbb F_2^r$, on $m$ qubits from a symplectic spread. Such a spread is a set of $2^m+1$ maximal abelian subgroups of the Pauli group that pairwise meet only in $\pm I$; it exists for every $m$ and gives the complete set of mutually unbiased stabilizer bases.
- Let $|m_i\rangle$ be a stabilizer state of $\mathcal G_i$, and put $f=k^{-1/2}\sum_i|i\rangle|m_i\rangle$.

The $k$ terms $|i\rangle|m_i\rangle$ are orthonormal stabilizer states, so $\chi(f)\le k$. Moreover
$$\Psi_2(f)\le k^{-3}+(k+1)2^{-m}.$$
In particular $\Psi_2(f)\le2k^{-3}$ once $2^m\ge(k+1)k^3$.

*Proof.* Write the Paulis as $A\otimes B$, with $A=i^{a\cdot b}X^aZ^b$ on the $r$ label qubits and $B$ on the $m$ qubits. Then
$$x_{A\otimes B}=\tfrac1k\sum_{i,j}\langle i|A|j\rangle\langle m_i|B|m_j\rangle,$$
and $\langle i|A|j\rangle\ne0$ only for $j=i+a$, where it has modulus 1.

- **Case $a\ne0$.** Here $|m_j\rangle$ and $B|m_j\rangle$ belong to the same basis of the spread, and $|m_i\rangle$ to a different, mutually unbiased one. So $|\langle m_i|B|m_{i+a}\rangle|=2^{-m/2}$ and $|x|\le2^{-m/2}$. There are at most $k^2\,4^m$ such Paulis ($k-1$ values of $a$, $k$ of $b$, $4^m$ of $B$). So these Paulis contribute $2^{-n}\sum x^4\le2^{-n}k^24^m2^{-2m}=k2^{-m}$.
- **Case $a=0$, $B=I$.** Here $x=\frac1k\sum_i(-1)^{b\cdot i}=[b=0]$. These Paulis contribute $2^{-n}=k^{-1}2^{-m}$.
- **Case $a=0$, $B\ne I$.** $B$ lies, up to sign, in at most one group $\mathcal G_{i_0}$. Then $x=\pm\frac1k(-1)^{b\cdot i_0}$ if it lies in one, and $x=0$ otherwise. There are $k(2^m-1)$ choices of $B$ in the union of the groups and $k$ choices of $b$. They contribute $2^{-n}k^2(2^m-1)k^{-4}\le k^{-3}$.

Summing the three cases gives $\Psi_2\le k^{-3}+k2^{-m}+k^{-1}2^{-m}\le k^{-3}+(k+1)2^{-m}$. $\square$

So on spans of $k$ orthogonal stabilizer states the Renyi degree is exactly 3: Corollary B gives at least 3, and Proposition C gives at most 3. A counterexample to Renyi degree $D>3$, such as a refutation of [[S43108]], must therefore use decompositions whose terms are far from orthogonal: clusters, with $S\gg k$ or $\sum_ip_i\ll1$. The rank-2 floor $3.40$ of [[S41480]] comes from exactly such a pair, at overlap $2^{-3}$.
