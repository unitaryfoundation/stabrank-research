# Referee report on S36240 (group moves on W products, nonempty $P$)

2026-11-24. **Verdict: Correct.** Both clauses of the Statement hold as written. One pointer in the Description is loose (remark R1); it does not affect the result.

Independence. I wrote neither the route file `12-past-three-quarters.md` (Proposition 3) nor `14-referee-12.md` (which created this card as a correction of [[S36172]]). I read both, the card, [[S0373]] and [[S0001]]. Every step below is re-derived here, not taken from those files. Pure reasoning, no computation.

## 1 What is claimed

$T$ is a finite set of stabilizer states on $n=a+b$ qubits, blocks $B_1\sqcup B_2$, with $\psi:=W_a\otimes W_b=\sum_{i\in B_1,\,j\in B_2}|e_i+f_j\rangle\in\operatorname{span}T$. $H$ is an abelian group of Hermitian Paulis, $-I\notin H$, $\varepsilon:H\to\{\pm1\}$ a homomorphism, $P\subseteq B_1$ nonempty, and every $Q\in H\setminus\{I\}$ has $X$-part $v_Q$ with $|v_Q\cap P|\ge2$. With $T_{H,\varepsilon}=\{s\in T:\ Qs=-\varepsilon(Q)s\text{ for some }Q\in H\}$:

- (A) $|T|\ge|T_{H,\varepsilon}|+\chi(W_{a-|P|}\otimes W_b)$, with $\chi(W_0\otimes W_b):=0$;
- (B) $H$ is elementary abelian of rank at most $|P|-1$.

## 2 Check of (A)

**2.1 The projector.** A Hermitian Pauli $Q$ is unitary, so $Q^2=QQ^\dagger=I$. Hence $H$ is an abelian group of involutions, i.e. elementary abelian, and $Q\mapsto\varepsilon(Q)Q$ is multiplicative on $H$. Put $\Pi=|H|^{-1}\sum_{Q\in H}\varepsilon(Q)Q$. Substituting $R=QQ'$ gives $\Pi^2=\Pi$, and $\Pi^\dagger=\Pi$. For $Q\in H$, $\Pi Q=|H|^{-1}\sum_{R}\varepsilon(RQ)\,R=\varepsilon(Q)\Pi$. For independent generators $g_1,\dots,g_r$ of $H$, expanding the product gives $\Pi=\prod_i\frac12(I+\varepsilon(g_i)g_i)$, since every element of $H$ is the product of a unique subset of the $g_i$.

**2.2 Wrong-sign eigenvectors die.** If $Qs=-\varepsilon(Q)s$ then $\varepsilon(Q)\Pi s=\Pi Qs=-\varepsilon(Q)\Pi s$, so $\Pi s=0$.

**2.3 The other terms stay stabilizer or vanish.** Needed: for a stabilizer state $s$, a Hermitian Pauli $g$ and a sign $\eta$, the vector $\frac12(I+\eta g)s$ is $0$ or a nonzero multiple of a stabilizer state. Proof. Let $S$ be the stabilizer group of $s$ ($2^n$ commuting Hermitian Paulis, $-I\notin S$, $s$ spans the joint $+1$ eigenspace). If $g$ commutes with all of $S$ then $g=\lambda h$ with $h\in S$, $\lambda=\pm1$, because $S$ is maximal abelian modulo phases and $g,h$ are Hermitian; so $\frac12(I+\eta g)s=\frac12(1+\eta\lambda)s\in\{s,0\}$. Otherwise some $h_0\in S$ anticommutes with $g$. Then $S_0=\{h\in S:hg=gh\}$ has index $2$, and $S'=\langle S_0,\eta g\rangle$ is an abelian group of Hermitian Paulis. Neither $\eta g\in S_0$ nor $-I=h\,\eta g$ with $h\in S_0$ is possible, since either would make $g=\pm h$ commute with $h_0$. So $S'$ has order $2^n$ and does not contain $-I$. The vector $v=\frac12(I+\eta g)s$ is fixed by $S_0$ (which commutes with $g$) and by $\eta g$, so it lies in the line of the stabilizer state of $S'$. It is nonzero: $\langle s|g|s\rangle=\langle s|h_0gh_0|s\rangle=-\langle s|g|s\rangle$, so $\|v\|^2=\frac12\|s\|^2$. $\square$

By 2.1, $\Pi s$ is obtained by $r$ such steps, so it is $0$ or a nonzero multiple of a stabilizer state. Then $\langle0_P|$ takes a slice at each qubit of $P$, and each slice of a stabilizer state is $0$ or a stabilizer state ([[S0373]](1), applied after a permutation of the qubits). So $M:=\langle0_P|\Pi$ sends every $s\in T$ to $0$ or to a nonzero multiple of a stabilizer state on $n-|P|$ qubits, and sends every $s\in T_{H,\varepsilon}$ to $0$.

**2.4 The image of the target.** $M\psi=|H|^{-1}\sum_{Q\in H}\varepsilon(Q)\langle0_P|Q\psi$. For $Q\ne I$, $Q|x\rangle$ is a phase times $|x+v_Q\rangle$, so $Q\psi$ is supported on the strings $e_i+f_j+v_Q$. Since $P\subseteq B_1$, the $P$-part of such a string is $(e_i)_P+(v_Q)_P$, of weight at least $|v_Q\cap P|-1\ge1$. So no string in the support has zero $P$-part and $\langle0_P|Q\psi=0$, whatever the phases. For $Q=I$, $\langle0_P|\psi=\sum_{i\in B_1\setminus P,\,j\in B_2}|e_i+f_j\rangle=W_{a-|P|}\otimes W_b$ on the qubits $(B_1\setminus P)\sqcup B_2$, which is the zero vector when $P=B_1$. Hence
$$M\psi=|H|^{-1}\,W_{a-|P|}\otimes W_b .$$

**2.5 Count.** Write $\psi=\sum_{s\in T}c_ss$. Then $M\psi=\sum_{s\in T\setminus T_{H,\varepsilon}}c_s\,Ms$ lies in the span of at most $|T|-|T_{H,\varepsilon}|$ stabilizer states. If $a>|P|$ the vector $W_{a-|P|}\otimes W_b$ is nonzero and $\chi$ is invariant under nonzero scalars, which gives (A). If $a=|P|$ the claim is $|T|\ge|T_{H,\varepsilon}|$, which is trivial and agrees with the convention $\chi(W_0\otimes W_b)=0$. (A) holds.

Where the hypotheses enter: $P$ inside one block is used in 2.4 (if $P$ met both blocks, $(e_i+f_j)_P$ could have weight $2$ and cancel $(v_Q)_P$); $|v_Q\cap P|\ge2$ is used in 2.4, and the argument needs it (with $(v_Q)_P=e_i$ for some $i\in P$ the string $e_i+f_j+v_Q$ has zero $P$-part and survives). $-I\notin H$ is implied by the hypothesis on $X$-parts, since $-I$ has $X$-part $0$; it is redundant and harmless.

## 3 Check of (B)

$H$ is elementary abelian by 2.1, so it is an $\mathbb F_2$-vector space and rank means dimension. The map $\varphi:H\to\mathbb F_2^P$, $Q\mapsto(v_Q)_P$, is linear, because the $X$-part of a product of Paulis is the sum of the $X$-parts. Its kernel is trivial: a $Q\ne I$ in the kernel would have $|v_Q\cap P|=0<2$. Every nonzero vector of the image has weight at least $2$. A subspace of $\mathbb F_2^P$ of dimension $|P|$ is all of $\mathbb F_2^P$ and, as $P\ne\emptyset$, contains a vector of weight $1$. So $\operatorname{rank}H=\dim\varphi(H)\le|P|-1$. (B) holds, and nonemptiness of $P$ is exactly what the last step needs.

## 4 Tests

1. $H=\{I\}$, $P=\{p\}$: (A) reads $\gamma(a,b)\ge\gamma(a-1,b)$ for optimal $T$, the restriction monotonicity. (B) reads $0\le0$.
2. $|P|=1$ forces $H=\{I\}$ (no vector of $\mathbb F_2^P$ has weight $2$), consistent with (B).
3. $a=3$, $b=1$, $T=\{s_1,s_2\}$ with $s_1=(|10\rangle+|01\rangle)|0\rangle|1\rangle$, $s_2=|001\rangle|1\rangle$, $P=\{1,2\}$, $H=\{I,X_1X_2\}$, $\varepsilon(X_1X_2)=-1$. Then $X_1X_2s_1=s_1$, so $T_{H,\varepsilon}=\{s_1\}$, and $\Pi s_2=\frac12(|001\rangle-|111\rangle)|1\rangle$, $\langle0_P|\Pi s_2=\frac12|1\rangle|1\rangle=|H|^{-1}W_1\otimes W_1$. (A) reads $2\ge1+1$, with equality.
4. $a=b=2$, $T=\{\psi\}$ ($W_2\otimes W_2$ is a stabilizer state), $P=B_1$, $H=\{I,X_1X_2\}$, $\varepsilon(X_1X_2)=-1$: $T_{H,\varepsilon}=\{\psi\}$ and (A) reads $1\ge1+0$, the boundary case $a=|P|$.
5. (B) is sharp: $P=\{1,2,3\}$, $H=\langle X_1X_2,X_1X_3\rangle$ has rank $2=|P|-1$.

## 5 Remarks

- **R1 (pointer).** The Description cites [[S0373]] for "Pauli projections and $\langle0_P|$ keep stabilizer states or kill them". [[S0373]](1) is a statement about computational-basis slices; it covers $\langle0_P|$ but not, as written, a projector $\frac12(I\pm g)$ for a general Pauli $g$. That fact is standard and is proved in 2.3 above. Suggested: say so in the Description, or point at 2.3 of this report.
- **R2.** The card's `proofs` field lists `14-referee-12.md`, written by the card's own author. That file is the source of the correction, not an independent check; this report is the independent one.
- **R3.** The inequality (A) does not need $P\ne\emptyset$ (2.4 and 2.5 go through with $P=\emptyset$, where the hypothesis forces $H=\{I\}$). Only (B) does. This agrees with the Description.

## 6 Verdict

**Correct.** No change to the Statement is needed. Status may be set to `refereed`.
