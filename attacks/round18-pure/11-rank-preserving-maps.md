# Route 11: rank-amplifying maps and non-stabilizer recursions

Round 18, 2026-09-19. Pure math, no computation.

## Plan

1. Define the stabilizer amplification $a(M)=\max_s\chi(Ms)$ and the recursion $\chi(n)\le\sum_ja(M_j)\chi(m_j)$. Find the version that is stable under tensoring, because that is what an iteration uses.
2. Characterise $a(M)=1$. Is it exactly the stabilizer maps, or also rank-one maps and others?
3. Study maps with $a\le2$, starting from $M=I+\tau Z^{\otimes n}$ and $g_n\cong\mathrm{cat}_{n+1}$.
4. Find a winning identity, or prove a structural cap.

## Log

### Entry 1 (2026-09-19): tensor-stable amplification is the Choi rank

Write $J(M)=(M\otimes I_m)\ket{\Phi_m}$ for the Choi vector of $M:(\mathbb C^2)^{\otimes m}\to(\mathbb C^2)^{\otimes n}$, where $\ket{\Phi_m}=\sum_x\ket x\ket x$. Put
$$a(M)=\max_{s\ \text{stab}}\chi(Ms),\qquad a^\infty(M)=\sup_{N\ge0}a(M\otimes I_N).$$

**Why $a^\infty$ is the right quantity.** An identity $T^{\otimes n}=\sum_jM_j(T^{\otimes m_j})$ becomes a recursion only after it is tensored with $T^{\otimes N}$ (README Prop 1.1). The maps are then applied to the terms of an optimal decomposition of $T^{\otimes(m_j+N)}$, and those terms are entangled across the cut. So the recursion is
$$\chi(n+N)\le\sum_ja(M_j\otimes I_N)\,\chi(m_j+N),$$
and the rate is the root of $\sum_ja^\infty(M_j)\lambda^{-d_j}=1$, where $d_j=n-m_j$.

**Theorem 1.1 (Proved).** $a^\infty(M)=a(M\otimes I_m)=\chi(J(M))$.

*Proof.*
- $a(M\otimes I_N)$ does not decrease in $N$: use inputs $s\otimes\ket0$.
- Lower bound: $\ket{\Phi_m}$ is a stabilizer state, so $a(M\otimes I_m)\ge\chi(J(M))$.
- Upper bound: take $J(M)=\sum_{k\le r}c_k\sigma_k$ with $\sigma_k$ stabilizer states and $r=\chi(J(M))$. The Choi correspondence is linear and bijective, so $M=\sum_kc_kF_k$, where $F_k$ is the map with Choi state $\sigma_k$. Each $(F_k\otimes I_N)s$ is a stabilizer-bra contraction ($\bra{\Phi}$) of the stabilizer state $\sigma_k\otimes s$, so it is a stabilizer state or $0$. Hence $\chi((M\otimes I_N)s)\le r$ for every $N$. $\square$

Consequences:

- **$a^\infty(M)=1$ iff $M$ is a stabilizer map.** This is route 07's Lemma 1, restated.
- **The $a$-framework is exactly README Prop 1.1, with multiplicities.** A map with $a^\infty=r$ is a sum of $r$ stabilizer maps, and conversely. So "$T^{\otimes n}=\sum_jM_j(T^{\otimes m_j})$ with rank-amplifying maps" gives nothing beyond heterogeneous stabilizer-map identities: $M_j$ counts as $a^\infty(M_j)$ copies of the pattern entry $d_j$.
- **In map language, QPG** is the single map $M(v)=\langle\mathrm{cat}_2\rvert(v\otimes\mathrm{cat}_6)$ from 1 qubit to 5. Its Choi state is $\mathrm{cat}_6$ up to local Cliffords, so $a^\infty=3$, and $M(T)=T^{\otimes5}$ saves $d=4$. **The general question is: what is the least Choi rank $\rho_m(d)$ of a map $M$ with $M(T^{\otimes m})=T^{\otimes(m+d)}$?** Here $\rho_1(d)=\nu(T^{\otimes(d+1)})$, and QPG is $\rho_1(4)\le3$.

**Non-stable $a$ (Proved, by examples).** Without tensoring, $a(M)=1$ is strictly larger than the class of stabilizer maps:
- $M=u\bra v$ with $u$ a stabilizer state and $v$ **arbitrary** has $a(M)=1$. But $a^\infty(M)=\chi(u\otimes\bar v)=\chi(v)$.
- On one qubit, an invertible $M$ with $a(M)=1$ is a Möbius map that permutes the 6 octahedron points, so it is a Clifford (Sketch).

So "$a=1$ iff stabilizer map" is right only for $a^\infty$. The non-stable $a$ is a single-size quantity: $\chi(n)\le\sum a(M_j)\chi(m_j)$ holds at one $n$, but it does not iterate. Families $M_N$ that do not have the form $M\otimes I_N$ are just new identities at each size, and they carry no rate formula.

**Restricted domains (Proved).** Suppose all inputs lie in a stabilizer code space $V$, for example the even-weight space, which is where optimal decompositions of $\mathrm{cat}_m$ can be assumed to live (project termwise with $\Pi_{+Z^{\otimes m}}$). Then $(\Pi_V\otimes I)\ket\Phi$ is a stabilizer state, and the same proof gives $a^\infty_V(M)=\chi(J(M\Pi_V))$. This is again a sum of stabilizer maps. Example: $(I+\tau Z^{\otimes n})\Pi_\pm=(1\pm\tau)\Pi_\pm$ has Choi rank 1, so on cat-type inputs $I+\tau Z^{\otimes n}$ is just a scalar.

### Entry 2 (2026-09-19): the $I+\tau Z^{\otimes n}$ example and the Pauli-dressed cap

**The identity (Proved).** Let $\tau=\frac{1-\omega}{1+\omega}=-i\tan\frac\pi8$. The amplitude of $\frac{1+\omega}2(I+\tau Z^{\otimes n})T^{\otimes n}$ at $x$ is:
- for $\lvert x\rvert$ even: $\frac{1+\omega}2(1+\tau)\omega^{\lvert x\rvert}=\omega^{\lvert x\rvert}$, since $1+\tau=\frac2{1+\omega}$;
- for $\lvert x\rvert$ odd: $\frac{1+\omega}2(1-\tau)\omega^{\lvert x\rvert}=\omega^{\lvert x\rvert+1}$, since $1-\tau=\frac{2\omega}{1+\omega}$.

So the vector is $g_n=\sum_xi^{\lceil\lvert x\rvert/2\rceil}\ket x$. Appending the parity bit gives $y=(x,\lvert x\rvert\bmod2)$ with $\lvert y\rvert=2\lceil\lvert x\rvert/2\rceil$, so $g_n\cong\mathrm{cat}_{n+1}$. Here $a^\infty(I+\tau Z^{\otimes n})=2$ and the "saving" is $d=-1$. This is the even/odd sharing bound $\chi\le2c$ read backwards; it compresses nothing.

**Proposition 2.1 (Pauli-dressed maps save at most one qubit, Proved).** Let $T^{\otimes n}=(\alpha I+\beta P)A$ with $P$ a Pauli and $A\ne0$ fixed by a signed Pauli group $S_A$. Then $\dim S_A\le1$. In particular, $(\alpha I+\beta P)\circ F$ with $F$ a stabilizer map gives savings $d\le1$, for every $\tau=\beta/\alpha$.

*Proof.*
- If $\beta/\alpha=\pm1$, then $\alpha I+\beta P$ is proportional to a projector, so $T^{\otimes n}$ would be a $P$-eigenvector. That is impossible, because no signed Pauli other than $I$ fixes the ray of $T^{\otimes n}$.
- If $\beta/\alpha=\pm i$, it is proportional to a Clifford $C$. Then $CS_AC^\dagger$ fixes $T^{\otimes n}$, which is again impossible unless $S_A$ is trivial.
- Otherwise $G=\alpha I+\beta P$ is invertible. For $Q\in S_A$ commuting with $P$ we get $QT^{\otimes n}=GQA=T^{\otimes n}$, which is impossible. So every non-identity $Q\in S_A$ anticommutes with $P$. If $\dim S_A\ge2$, the product of two independent elements commutes with $P$, a contradiction. $\square$

The bound is sharp: $T^{\otimes n}=(I+\omega X_n)(T^{\otimes(n-1)}\otimes\ket0)$.

For a general Clifford $U$ in place of $P$ the argument only gives $d\le\operatorname{codim}$ of the $U$-fixed Pauli subgroup. That is useless for, say, $U=V^{\otimes n}$ with $V$ the order-3 Clifford. So the general Choi-rank-2 case needs a different argument, which is Entry 3.

### Entry 3 (2026-09-19): main result. Choi rank 2 saves at most 2 qubits, so every two-term recursion is dead

Notation (as in route 07): $\Xi(P)=\langle T^{\otimes n}\rvert P\lvert T^{\otimes n}\rangle$ for normalised $T^{\otimes n}$. This equals $\sigma2^{-w/2}$ if $P=\sigma\cdot$(X/Y-only, weight $w$), and $0$ if $P$ has a $Z$ factor, because $\langle X\rangle=\langle Y\rangle=2^{-1/2}$ and $\langle Z\rangle=0$ for $\ket T$.

**Lemma 3.1 (orthogonality, Proved).** Let $T^{\otimes n}=A_1+A_2$, and let $Q\in\mathrm{Stab}(A_1)$ and $R\in\mathrm{Stab}(A_2)$ be commuting signed Paulis. Then $\Pi_{-Q}\Pi_{-R}T^{\otimes n}=0$, that is,
$$\Xi(Q)+\Xi(R)-\Xi(QR)=1 .$$

*Proof.* $\Pi_{-Q}A_1=0$, $\Pi_{-R}A_2=0$, and the projectors commute. Then $\lVert\Pi_{-Q}\Pi_{-R}T\rVert^2=\tfrac14(1-\Xi(Q)-\Xi(R)+\Xi(QR))$. $\square$

**Lemma 3.2 (solutions, Proved; this is equivalent to route 07's Lemma 7, $D_1=2$, derived independently).** Take $Q,R\ne I$ with $R\ne\pm Q$. Then Lemma 3.1 holds only if $Q$ and $R$ are supported on one common pair $\{i,j\}$, with $\{Q,R\}$ equal to $\{+XX,+YY\}$, $\{+XY,+YX\}$, or $\{+q_iq_j,\ \pm Z_iZ_j\}$ with $q\in\{X,Y\}$ (sign fixed).

*Proof.*
1. **Rationality.** Irrational values ($w$ odd) lie in $\sqrt2\,\mathbb Q$ and must cancel in pairs. Then the one remaining rational term would have to equal $\pm1$, which is impossible. So all three values are $0$ or $\pm2^{-k}$ with $k\ge1$.
2. **Enumeration.** Put $x=\tfrac12-\Xi(Q)$, $y=\tfrac12-\Xi(R)$, $z=\tfrac12+\Xi(QR)$. Then $x+y+z=\tfrac12$ with each of $x,y,z$ in $\{0,\tfrac14,\tfrac38,\dots,\tfrac12\}$. The only solutions are one entry $\tfrac12$ with the others $0$, or two entries $\tfrac14$ with the third $0$. That gives six triples: $(\tfrac12,\tfrac12,0)$, $(\tfrac12,0,-\tfrac12)$, $(0,\tfrac12,-\tfrac12)$, $(\tfrac14,\tfrac14,-\tfrac12)$, $(\tfrac12,\tfrac14,-\tfrac14)$, $(\tfrac14,\tfrac12,-\tfrac14)$.
3. **Sign kill.** In the last three triples, $Q$ and $R$ are X/Y-only with sign $+$, and $QR$ is X/Y-only. On every site the letters then agree or one of them is $I$, so no phase arises and $\Xi(QR)>0$. Contradiction.
4. **Triple 1.** $Q$ and $R$ are X/Y-weight-2 and commute, and $QR$ has a $Z$. The sites where the letters differ are even in number and at least one, so there are exactly 2 of them: same pair, both letters different.
5. **Triples 2 and 3.** Say $\Xi(Q)=\tfrac12$ and $QR=-P'$ with $P'$ X/Y-weight-2. Then $R=-QP'$ contains a $Z$. The same parity count puts $P'$ on the pair of $Q$ with both letters swapped, and $R=\pm Z_iZ_j$. $\square$

**Corollary 3.3 ($D_1=2$).** $\mathrm{Stab}(\Pi_{-Q}T^{\otimes n})$ has dimension at most 2, with equality iff $Q$ is a "pair check": $+XX$, $+YY$, $+XY$, $+YX$ or $\pm ZZ$ on some pair.

*Proof.* Every stabilizer $R$ of $\Pi_{-Q}T$ commutes with $Q$ (otherwise it moves the vector to the $+Q$ eigenspace), and $\Pi_{-R}\Pi_{-Q}T=0$. By Lemma 3.2, either $R=-Q$ or $R$ lives on $\mathrm{supp}\,Q$, which is a pair. An abelian group of signed Paulis on 2 qubits that does not contain $-I$ has dimension at most 2. $\square$

(The case $R=-Q$ is excluded from 3.2 but is harmless. Route 07 writes $\Pi_g$ with $g=-Q$.)

**Theorem 3.4 (stabilizer-dimension complement bound, Proved).** Let $T^{\otimes n}=A+B$ with $A\ne0$ fixed by some signed Pauli $Q\ne I$. Then $\dim\mathrm{Stab}(B)\le2$. No structure is assumed on $B$.

*Proof.* Put $S_B=\mathrm{Stab}(B)$. For $R\in S_B\cap C(Q)$ we have $R\,\Pi_{-Q}T=\Pi_{-Q}RB=\Pi_{-Q}B=\Pi_{-Q}T$. So $S_B\cap C(Q)\subseteq\mathrm{Stab}(\Pi_{-Q}T)$, which has dimension at most 2 by Corollary 3.3. Hence $\dim S_B\le3$.

Suppose $\dim S_B=3$. Then $S_B\cap C(Q)$ has dimension 2 and equals $\mathrm{Stab}(\Pi_{-Q}T)$, which contains $-Q$. So $-Q\in S_B$, and $B=\Pi_{-Q}B=\Pi_{-Q}T$. But then $S_B=\mathrm{Stab}(\Pi_{-Q}T)$ has dimension 2, a contradiction. $\square$

The bound is sharp: $T^{\otimes n}=\mathrm{cat}_2\otimes T^{\otimes(n-2)}+\omega\,\Psi^+\otimes T^{\otimes(n-2)}$ has stabilizer dimensions $2$ and $2$.

**Corollary 3.5 (two-term identities, Proved).** Let $T^{\otimes n}=F_1(T^{\otimes m_1})+F_2(T^{\otimes m_2})$ with $F_j$ stabilizer maps and $d_1,d_2\ge1$. Each term has at least $d_j$ ancilla checks, so $d_1,d_2\le2$. The best two-term rate is $\{2,2\}$: $\lambda=\sqrt2$, $\alpha=\tfrac12$, attained trivially by the example above.

Equivalently: **a map with $a^\infty(M)=2$ satisfies $M(T^{\otimes m})=T^{\otimes(m+d)}\Rightarrow d\le2$**, so $\rho_m(3)\ge3$ for every $m$. The same holds for any size-dependent family $M_n=F_1+F_2$. This is the structural cap the route asked for.

Consequences:
- **This closes a gap in README Cor 3.4.** The complement bound $\chi(n-3)\ge\chi(n-2)$ does not kill $\{3,3\}$ at plateaus, where $\chi(n-3)=\chi(n-2)$. The first plateau is $n=8$, since $\chi(5)=\chi(6)=6$. There, $\{3,3\}$ would have given $\alpha=\tfrac13$ ("$T^{\otimes8}$ as two Clifford-encoded $T^{\otimes5}$'s"). Corollary 3.5 kills it at every $n$. It also kills $\{1,d\}$ for all $d\ge3$ at every $n$, including $\{1,6\}$ beyond $n=6$.
- **Pair rank by hand.** Units have at least $n-1$ checks, so $\nu(T^{\otimes n})\ge3$ for $n\ge4$. This re-proves $\nu(T^{\otimes4})=3$ (the note's Theorem nopairs, previously computer-checked).
- **No Pauli symmetry after removing one term.** For $n\ge3$, $T^{\otimes n}-cs$ has no Pauli symmetry for any stabilizer state $s$.
- **Overlap with route 07.** Its Theorem 8 is the uniform ($w$-unit) version of Corollary 3.5. The new parts here are:
  - the heterogeneous form;
  - the version with arbitrary $B$ (Theorem 3.4, with the equality step that improves $\le3$ to $\le2$);
  - the application to the README pattern table.

### Entry 4 (2026-09-19): three terms (Choi rank 3) reduce to $D_2$

**Descent (Proved; route 07's Lemma 5, heterogeneous form).** Let $T^{\otimes n}=A_1+A_2+A_3$ with every $A_j$ an image of $T^{\otimes m_j}$ with $d_j\ge1$. Pauli projections map images to images or $0$.
- Pick $-g_1$ with $g_1\in\mathrm{Stab}(A_1)$. Then $\Pi_{-g_1}T=\Pi_{-g_1}(A_2+A_3)$.
- If the projected $A_2$ has a stabilizer $g_2$ that does not fix $\Pi_{-g_1}T$, project again. The result is $\Pi_{-g_2}\Pi_{-g_1}T=\Pi\Pi A_3\ne0$, which has at least $d_3$ checks.
- Otherwise the descent stops at depth 1, and we get $d_j\le2$ by Corollary 3.3.

Either way $d_j\le D_2:=\max\dim\mathrm{Stab}(\Pi_{g}\Pi_{h}T^{\otimes n})$ for every $j$, by choosing which term survives.

**Proposition 4.1 (conditional).** If $D_2\le4$ (route 07's Conjecture 9 at $j=2$), then **no three-term heterogeneous identity, equivalently no map with $a^\infty=3$, beats QPG**.

*Reason.* With all $d_j\le4$, $\sum3^{-d_j/4}\ge3\cdot\tfrac13=1$. QPG $\{4,4,4\}$ saturates both inequalities, since disjoint pair checks give $D_2\ge4$. So **QPG is exactly the extremal Choi-rank-3 map iff $D_2=4$.**

**Limit (Proved from $D_j\ge2j$).** At $r=4$ the dimension method permits $d_j\le6$, and $\{6,6,6,6\}$ would give $\alpha=\tfrac13$. So stabilizer-dimension arguments cannot cap Choi rank $\ge4$. This matches route 07's $\lceil b/2\rceil+1$ limit.

**Orthogonality form for $r$ terms (Proved, not exploited).** For pairwise commuting $Q_j\in\mathrm{Stab}(A_j)$, $j=1,\dots,r$,
$$\sum_{U\subseteq[r]}(-1)^{\lvert U\rvert}\,\Xi\Big(\prod_{j\in U}Q_j\Big)=0 .$$
For $r=2$ this is Lemma 3.1. For $r=3$ it has many more solutions, QPG's among them. A classification of the $r=3$ solutions in $\mathbb Q(\sqrt2)$, like Lemma 3.2, would prove $D_2\le4$ in the generic case that route 07 could not finish. I tried the rationality split. The rational part must satisfy an 8-term signed identity among values $\pm2^{-k}$, and I could not close the case analysis by hand. Open.

## Verdict

- **Best outcome: a structural cap (Proved, 90%).** Tensor-stable amplification equals Choi rank (Theorem 1.1), so rank-amplifying maps add nothing beyond heterogeneous stabilizer-map identities. A map with $a^\infty=2$ saves at most 2 qubits (Theorem 3.4 and Corollary 3.5), so every two-term recursion has rate $\ge\tfrac12$.
- **Proposition 2.1 (Proved, 95%).** $I+\tau P$-type maps save at most 1 qubit.
- **Gap closed (Proved, 90%).** README's $\{3,3\}$ at plateau $n$ ($n=8$ first, which would have given $\alpha=\tfrac13$) and $\{1,d\ge3\}$ are dead at every $n$.
- **By hand.** $\nu(T^{\otimes4})=3$.
- **Non-stable $a(M)$.** It is strictly larger (rank-one maps), but it does not iterate.
- **No winning identity.** Confidence that a map with $a^\infty\le3$ beats QPG is below 5%. $a^\infty=3$ reduces to $D_2\le4$ (conditional Proposition 4.1). $a^\infty\ge4$ is beyond dimension arguments.
- **Small computation that would settle $r=3$:** check $\dim\mathrm{Stab}(\Pi_g\Pi_hT^{\otimes s})\le4$ for commuting signed pairs on supports $s\le8$, modulo $S_s$ and local $K$ (route 07's item).
