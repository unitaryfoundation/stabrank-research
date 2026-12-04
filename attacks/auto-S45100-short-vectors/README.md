# Claim S45100: Barnes–Wall vectors of squared norm below 2

Agent B, run 81 (2026-12-04). Card attacked: [[S45100]] (BWX). Ids reserved: S45900–S45939.

**Method.** Prove BWX on the class of all vectors $b\in L_n$ with $\|b\|^2<2$, for every $n$, by showing they are two-term (a sum of two stabilizer vectors of $L_n$), so that $\xi(b)\le4$ by [[S45740]]. Cao–Hu–Huang–Yang (arXiv:2610.15288, Thm 1.1) determine the norms in $(1,2)$, namely $2-2^{-k}$, but do not classify the vectors; Nebe (arXiv:2603.23133, Thm 3.3) gives the gap $(1,3/2)$.

**Plan.**
1. Tools: for every Pauli $Q$, $P_\pm b\in\varphi^{-1}L_n$ (from [[S45101]](2)), so $2\|P_\pm b\|^2$ is a norm of $L_n$; two-term criterion via $\|b-p\|^2$.
2. Computation at $n=5$: three-term sums and qubit splits of norm $3/2$ and $7/4$, tested for the two-term property.
3. Induction on $n$ by Pauli splits.

## 01 Tools

Write $\varphi=1+i$, $D=2^n$, $g=2^{n/2}b$ and $M_n=2^{n/2}L_n\subset\mathbb Z[i]^{D}$, so $\|b\|^2=\|g\|^2/D$. Let $v$ be the $\varphi$-adic valuation and $\mathcal N_n$ the set of squared norms of $L_n$.

**1.1 (Möbius form).** $M_n=\{(A,A+\varphi C):A,C\in M_{n-1}\}$ with $M_0=\mathbb Z[i]$. Equivalently, $g\in M_n$ iff the Möbius coefficients $\mu_T$ of $g$, written as a function $\mathbb F_2^n\to\mathbb Z[i]$ with $g(x)=\sum_T\mu_T\prod_{i\in T}x_i$, satisfy $v(\mu_T)\ge|T|$. This is the membership test of `bw_short.py` (round of S45661). The first form is the definition of [[S45101]], scaled by $2^{n/2}$. The second follows by induction from the first: $\mu^{(A,A+\varphi C)}_{T}=\mu^A_T$ and $\mu_{T\cup\{1\}}=\varphi\mu^C_T$.

**1.2 (depth).** Let $0\ne g\in M_n$, $d=\min_xv(g(x))$ and $y=g/\varphi^d$. Then $c=y\bmod\varphi$ lies in $\mathrm{RM}(d,n)$, since the Möbius coefficients of $y$ with $|T|>d$ vanish mod $\varphi$. Odd Gaussian integers have $|y|^2\in\{1,5,9,\dots\}$, and nonzero elements of $\varphi\mathbb Z[i]$ have $|y|^2\ge2$. Hence
$$\|g\|^2=2^d\|y\|^2\ \ge\ 2^d\,\mathrm{wt}(c)\ \ge\ 2^d\,2^{n-d}=D .$$
This is the classical proof that the minimum of $L_n$ is $1$. If $\|b\|^2<2$, then $\mathrm{wt}(c)<2^{n-d+1}$, twice the minimum weight of $\mathrm{RM}(d,n)$, so Kasami–Tokura applies to $c$.

**1.3 (Pauli halves).** For every Hermitian Pauli $Q$, $P_\pm=(I\pm Q)/2$ maps $L_n$ into $\varphi^{-1}L_n$, because $(Q\mp I)L_n\subseteq\varphi L_n$ ([[S45101]](2); $2=-i\varphi^2$). So $t_\pm=2\|P_\pm b\|^2\in\mathcal N_n$ and $t_++t_-=2\|b\|^2$. The Clifford group maps $L_n$ into $\bigcup_j e^{ij\pi/4}L_n$, which preserves norms and extent, so every $Q$ may be taken to be $Z_1$. Then $b=(a,a')/\sqrt2$ with $a,a'\in L_{n-1}$, $a'-a\in\varphi L_{n-1}$ and $t_+=\|a\|^2$, $t_-=\|a'\|^2$.

**1.4 (two-term test).** Call $p\in L_n$ a stabilizer vector if $\|p\|=1$. Then $b$ is two-term iff $\|b-p\|^2=1$ for some stabilizer vector $p$. For a lattice phase of a stabilizer state $s$ and $z=\langle s,b\rangle$, the four vectors $b-i^js$ have squared norms $N+1\mp2\,\mathrm{Re}\,z$ and $N+1\mp2\,\mathrm{Im}\,z$, all in $\mathcal N_n$. So $b$ is two-term iff $\max(|\mathrm{Re}\,z|,|\mathrm{Im}\,z|)=N/2$ for some $s$. With Nebe's gap, otherwise every $s$ has $\max(|\mathrm{Re}\,z|,|\mathrm{Im}\,z|)\le N/2-1/4$.
In particular a vector with $N=3/2$ that is not two-term has $|z|^2\le1/2$ for every $s$. Its stabilizer fidelity is then at most $1/3$, so $\xi\ge9/2$.

## 02 Pauli descent

Fix $b\in L_n$ and a Hermitian Pauli $Q$, with eigenspaces $V_\pm$ and projections $P_\pm=(I\pm Q)/2$. Let $R$ be a Hermitian Pauli that anticommutes with $Q$, so $RV_\pm=V_\mp$.

**Lemma 2.1.** (a) $\varphi P_\pm b\in L_n$, so $t_\pm:=2\|P_\pm b\|^2=\|\varphi P_\pm b\|^2$ is $0$ or a norm of $L_n$.
(b) For every $\eta\in\{\pm1,\pm i\}$, $p=(I+\eta R)P_-b\in L_n$ and $\|p\|^2=t_-$.
(c) $\|b-p\|^2=N-2\,\mathrm{Re}(\eta\,w_R)$ with $w_R=\langle P_+b,RP_-b\rangle$ (inner product linear in the second slot).
(d) If $P_+b\ne0\ne P_-b$, some $R$ has $w_R\ne0$, and for a suitable $\eta$, $\|b-p\|^2\le N-\sqrt2\,|w_R|<N$.

*Proof.* (a) $2=-i\varphi^2$, so $\varphi P_-b=\varphi(I-Q)b/2=-(i/\varphi)(Q-I)b$. By [[S45101]](2), $(Q-I)b\in\varphi L_n$, and $L_n$ is a $\mathbb Z[i]$-module (induction on the recursion: $iL_0=L_0$ and $i(a,a+\varphi c)=(ia,ia+\varphi\,ic)$), so $\varphi P_-b\in L_n$. Replacing $Q$ by $-Q$ gives $P_+$.
(b) Put $s=\varphi P_-b\in L_n$. Then $\varphi p=(I+\eta R)s=(1+\eta)s+\eta(R-I)s$. Here $1+\eta\in\{2,0,\varphi,-i\varphi\}\subset\varphi\mathbb Z[i]$ and $(R-I)s\in\varphi L_n$ by [[S45101]](2). So $\varphi p\in\varphi L_n$, i.e. $p\in L_n$. Since $P_-b\in V_-$ and $RP_-b\in V_+$ are orthogonal and $R$ is unitary, $\|p\|^2=2\|P_-b\|^2=t_-$.
(c) $b-p=P_+b-\eta RP_-b$, with $\|RP_-b\|=\|P_-b\|$ ($R$ unitary) and $\|P_+b\|^2+\|P_-b\|^2=N$, so $\|b-p\|^2=\|P_+b\|^2+\|P_-b\|^2-2\mathrm{Re}(\eta\langle P_+b,RP_-b\rangle)$.
(d) Fix one anticommuting $R_0$. The anticommuting Paulis are $R_0C$ up to phase, where $C$ runs over the Paulis commuting with $Q$. These $C$ act on $V_-$ as the full Pauli group of $n-1$ qubits (Clifford-conjugate $Q$ to $Z_1$). The Paulis span all operators on $V_-$, so the vectors $CP_-b$ span $V_-$ whenever $P_-b\ne0$. Hence the $RP_-b$ span $R_0V_-=V_+$, and some $w_R\ne0$ because $0\ne P_+b\in V_+$. Choose $\eta$ with $\arg(\eta w_R)\in[-\pi/4,\pi/4]$; then $\mathrm{Re}(\eta w_R)\ge|w_R|/\sqrt2$. $\square$

Write $q_Q=\langle b,Qb\rangle=(t_+-t_-)/2$, a real number. **Parseval:** summing over the $4^n$ Hermitian Paulis up to sign, $\sum_Q q_Q^2=2^n\,\mathrm{tr}((bb^*)^2)=2^nN^2$, so $\sum_{Q\ne I}q_Q^2=(2^n-1)N^2$.

**Lemma 2.2 (eigenvector count).** If $|q_Q|=N$ for $2^n-1$ distinct $Q\ne I$, then $b=\lambda\sigma$ with $\sigma$ a unit stabilizer state, and $\lambda\theta^{-1}\in\mathbb Z[i]$ for the lattice phase $\theta\sigma\in L_n$ of [[S45101]](3). In particular $N=|\lambda|^2$ is a sum of two squares.
*Proof.* $|\langle b,Qb\rangle|=\|b\|^2$ forces $Qb=\pm b$. Two such $Q,Q'$ commute (else $QQ'b=-Q'Qb$ gives $b=-b$), and their product fixes $b$ up to sign. (Here $Q$ is counted up to sign, as in the Parseval sum.) Let $G$ be the group of signed Paulis $\pm Q$ with $(\pm Q)b=b$. It is abelian, does not contain $-I$, and the projector onto its common fixed space has trace $2^n/|G|\ge1$. So $|G|\le2^n$; as $G$ contains the $2^n$ given elements (with $I$), it is exactly these, and its fixed space is one-dimensional: $G$ is the stabilizer group of some $\sigma$. Write $b=c\,s$ with $s=\theta\sigma\in L_n$. Let $m\in\mathbb Z[i]$ be nearest to $c$, so $|c-m|^2\le1/2$. Then $(c-m)s\in L_n$ has norm below $1$, so it is $0$ by [[S45101]](1). $\square$

## 03 Short shells

**Input (Nebe, arXiv:2603.23133, Thm 3.3).** $L_n$ has no squared norms in $(1,3/2)$. Together with [[S45101]](1), every nonzero $b\in L_n$ has $\|b\|^2\in\{1\}\cup[3/2,\infty)$.

**Theorem 3.1.** Let $0\ne b\in L_n$ and $N=\|b\|^2$.
1. If $N=1$, $b$ is a stabilizer vector ($b=\theta\sigma$, $|\theta|=1$). This part does not use Nebe's gap.
2. If $N=3/2$, $b=p+r$ with $p,r\in L_n$ of norm $1$, so $b$ is a two-term vector in the sense of [[S45740]].

*Proof of 1.* By [[S45101]](1), $t_\pm\in\{0\}\cup[1,\infty)$ and $t_++t_-=2$. So $(t_+,t_-)\in\{(0,2),(1,1),(2,0)\}$, and $q_Q\in\{0,\pm1\}$. Parseval gives $\#\{Q\ne I:|q_Q|=1\}=2^n-1$, and Lemma 2.2 gives $b=\lambda\sigma$ with $|\lambda|=1$. $\square$

*Proof of 2.* Here $t_++t_-=3$ with each $t_\pm\in\{0,1\}\cup[3/2,\infty)$. If $t_+\in(3/2,2)$ then $t_-\in(1,3/2)$, which is excluded; likewise for $t_+\in(1,3/2)$ and for $t_+\in(2,3)$ (then $0<t_-<1$). So
$$(t_+,t_-)\in\{(0,3),(1,2),(3/2,3/2),(2,1),(3,0)\},\qquad q_Q\in\{\mp3/2,\mp1/2,0\}.$$
Suppose no $Q$ has $|q_Q|=1/2$. Then $q_Q^2\in\{0,N^2\}$, and Parseval gives exactly $2^n-1$ Paulis with $|q_Q|=N$. Lemma 2.2 makes $3/2$ a norm of a Gaussian integer, which it is not. So some $Q$ has $|q_Q|=1/2$; replacing $Q$ by $-Q$, $(t_+,t_-)=(2,1)$, and both halves are nonzero. Lemma 2.1(b,d) gives $p\in L_n$ with $\|p\|^2=t_-=1$ and $\|b-p\|^2<3/2$. Also $b-p\ne0$, since $\|b\|^2\ne1$. By Nebe's gap $\|b-p\|^2=1$. Put $r=b-p$. By part 1, $p$ and $r$ are stabilizer vectors. $\square$

**Corollary 3.2.** For every $n$ and every $b\in L_n$ with $\|b\|^2=3/2$:
- there are a Clifford $U$, $|\theta|=1$ and $k\in\{3,4\}$ with $Ub=\theta v\otimes|0^{n-k}\rangle$, $v\in\{v_*,\overline{v_*},b_0\}$ ([[S45740]](3));
- $\xi(b)\in\{18/5,4\}$, with stabilizer fidelity $5/12$ or $3/8$ ([[S45740]](4) and its Evidence; extent and fidelity are invariant under Cliffords and under $v\mapsto v\otimes|0\rangle$, because $I\otimes\langle0|$ maps stabilizer states to stabilizer states times scalars of modulus at most $1$).

So every nonzero $b\in L_n$ with $\|b\|^2\le3/2$ is a stabilizer vector or a two-term vector, and [[S45741]] gives
$$\xi(b_1\otimes\cdots\otimes b_m)\le\|b_1\otimes\cdots\otimes b_m\|^{2C_2},\qquad C_2=\log4/\log(3/2),$$
for all nonzero $b_j\in L_{n_j}$ with $\|b_j\|^2\le3/2$. This is BWX ([[S45100]]) with $A=1$ on the class of products of lattice vectors of norm at most $3/2$. It is sharp on this class: [[S45743]] attains $C_2$ with tensor powers of $b_0$.

**Remark.** Part 1 recovers the known fact that the minimal vectors of $L_n$ are the stabilizer states up to phase (Nebe–Rains–Sloane; Kliuchnikov–Schönnenbeck, arXiv:2404.17677), here by a Parseval count.

## 04 Computation at n=5 and the shell 7/4

**Computation** (`bw5_three_term.py`, exact Gaussian-integer vectors, peak 7.3 GiB). Every three-term sum $p+q+r$ of stabilizer vectors of $L_5$ with norm in $(1,2)$ was formed, with $(p,q)$ in the normal form of [[S45740]] and $r$ running over all $4\cdot2423520$ lattice stabilizer vectors. This gives $8805993$ distinct vectors: $2027409$ of norm $3/2$ and $6778584$ of norm $7/4$ (no other norm occurs). They fall into $3$ classes of the Clifford invariant $\{|\langle b,Qb\rangle|^2\}_Q$: two at norm $3/2$ (fidelity $3/8$ and $5/12$, as in Corollary 3.2) and one at norm $7/4$ (fidelity $25/56$). Three representatives per class were tested against all stabilizer vectors, and all are two-term. This tests representatives only; it is evidence, not a proof, that three-term vectors of norm $7/4$ in $L_5$ are two-term.

**The shell 7/4.** Here $t_++t_-=7/2$. By Cao–Hu–Huang–Yang (arXiv:2610.15288, Thm 1.1) the norms in $(1,2)$ are $2-2^{-k}$, so the splits are $(1,5/2)$, $(3/2,2)$, $(7/4,7/4)$, $(0,7/2)$ and their reverses, with $|q_Q|\in\{3/4,1/4,0,7/4\}$. When some $Q$ has a half with $t_-=1$, Lemma 2.1 gives $b=p+r$ with $\|p\|^2=1$ and $\|r\|^2\in\{1,3/2\}$, so $b$ is at most three-term by Theorem 3.1. Without such a $Q$, $q_Q^2\le1/16$ except on the Paulis with $|q_Q|=7/4$. By Lemma 2.2 these, with $I$, form a group of order at most $2^{n-1}$, so Parseval needs $4^n-2^{n-1}\ge49\cdot2^{n-1}$, i.e. $2^n\ge25$. So for $n\le4$ every vector of norm $7/4$ is at most three-term. For $n\ge5$, and for two-term-ness itself, the method gives nothing more.

## Log

- run 81: claim opened.
- run 81: Pauli descent (02) and Theorem 3.1 (03): every vector of norm $3/2$ in every $L_n$ is two-term, so BWX holds with $A=1$, $C=C_2$ on products of vectors of norm at most $3/2$. The $n=5$ computation (04) agrees. Cards S45900 (Lemmas 2.1-2.2), S45901 (Theorem 3.1 and Corollary 3.2).
