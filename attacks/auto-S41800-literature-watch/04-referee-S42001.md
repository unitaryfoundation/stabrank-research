# Referee report on S42001 (orthogonal unitary flattenings: rank at least $D(N+1)/(N+D)$ on some stabilizer state)

Card: `ledger/cards/S42001-orthogonal-unitary-flattenings-certify-rank-below-two.md`
Proof: `attacks/auto-S41800-literature-watch/02-flattening-note.md`, Proposition 2.
Referee: independent agent, 2026-12-02. Not the author of the card or of the proof.

**Verdict: Correct.**

The Statement is true as written and the proof proves exactly it. One sentence of the Description and the wording of the title are wrong if read literally: "never certify rank $2$" does not follow, and an explicit family of seven Paulis on three qubits certifies $\chi(\psi)\ge2$ for a non-stabilizer $\psi$ (section "Side claims", item 1). What the Statement gives is "never certify rank $3$". The Statement itself is not affected.

## What I read

- The card S42001 in full.
- `attacks/auto-S41800-literature-watch/02-flattening-note.md` in full (Proposition 2, the counting proof, "General unitaries", Reading points 1 to 3).
- The Statement of `S0001`; the card S42000 (for the Description's reference to it).
- `ledger/README.md`, sections "A card" and "Statuses".

I did not read arXiv:1510.02767 or arXiv:2610.02172 during this review, nor S4512 and S39690.

## The proof, step by step

Notation: $N=2^n$, $M=M(\varphi)$ the $N\times D$ matrix with columns $A_i\varphi$, $\Gamma(\varphi)=M^\dagger M$ its Gram matrix, $\Gamma_{ij}=\langle\varphi|A_i^\dagger A_j|\varphi\rangle$.

**Step 1 (two traces).** For a unit vector $\varphi$ and unitary $A_i$: $\mathrm{tr}\,\Gamma=\sum_i\|A_i\varphi\|^2=D$. Since $\Gamma$ is Hermitian, $Y(\varphi)=\mathrm{tr}(\Gamma^2)=\sum_{i,j}|\Gamma_{ij}|^2=\sum_{i,j}|\langle\varphi|A_i^\dagger A_j|\varphi\rangle|^2$. Checked.

**Step 2 (second-moment formula).** A projective 2-design in dimension $N$ satisfies $\mathbb E\,(|\varphi\rangle\langle\varphi|)^{\otimes2}=(I+F)/(N(N+1))$, $F$ the swap (the normalised projector onto the symmetric square, of dimension $N(N+1)/2$). For any operator $B$, $|\langle\varphi|B|\varphi\rangle|^2=\langle\varphi|B|\varphi\rangle\langle\varphi|B^\dagger|\varphi\rangle=\mathrm{tr}\big[(B\otimes B^\dagger)(|\varphi\rangle\langle\varphi|)^{\otimes2}\big]$. With $\mathrm{tr}(B\otimes B^\dagger)=|\mathrm{tr}\,B|^2$ and $\mathrm{tr}\big((B\otimes B^\dagger)F\big)=\mathrm{tr}(BB^\dagger)$,
$$\mathbb E\,|\langle\varphi|B|\varphi\rangle|^2=\frac{|\mathrm{tr}\,B|^2+\mathrm{tr}(B^\dagger B)}{N(N+1)} .$$
This is the formula of the card. Sanity check: $B=I$ gives $(N^2+N)/(N(N+1))=1$. Checked.

**Step 3 (stabilizer states are a 2-design under the uniform distribution).** I am sure of this. It follows from the cited theorem of Kueng and Gross (3-design, which implies 2-design), and it was known earlier (the stabilizer states are the union of the stabilizer bases, and the Clifford group is a unitary 2-design). I also verified it directly, as follows. A stabilizer state with stabilizer group $G$ is $|s\rangle\langle s|=\frac1N\sum_{g\in G}g$. Let $S\subset\mathbb F_2^{2n}$ be the Lagrangian subspace of $G$ and $P_v$ a Hermitian Pauli for each $v$; then $g=\pm P_v$, and the $N$ states with the same $S$ have sign patterns that differ by the $N$ characters of $S$. Averaging over the characters kills the cross terms $P_v\otimes P_w$, $v\ne w$, so the average of $(|s\rangle\langle s|)^{\otimes2}$ over these $N$ states is $N^{-2}\sum_{v\in S}P_v\otimes P_v$. Each Lagrangian carries exactly $N$ states, so the uniform stabilizer state has a uniform $S$. The symplectic group is transitive on nonzero vectors, so $\Pr[v\in S]=p$ for all $v\ne0$, and counting gives $p(N^2-1)=N-1$, $p=1/(N+1)$. Hence
$$\mathbb E_s(|s\rangle\langle s|)^{\otimes2}=\frac1{N^2}\Big(I+\frac1{N+1}\sum_{v\ne0}P_v\otimes P_v\Big).$$
On the other side $F=\frac1N\sum_vP_v\otimes P_v$ (tensor power of $F=\frac12(II+XX+YY+ZZ)$), so $(I+F)/(N(N+1))=\frac1{N^2}I+\frac1{N^2(N+1)}\sum_{v\ne0}P_v\otimes P_v$. The two agree. Checked for all $n$.

**Step 4 (the average of $Y$).** $B=A_i^\dagger A_j$ is unitary, so $\mathrm{tr}(B^\dagger B)=N$; $\mathrm{tr}\,B=N$ for $i=j$ and $0$ for $i\ne j$ by hypothesis. So $\mathbb E_s|\Gamma_{ij}|^2=(N^2\delta_{ij}+N)/(N(N+1))$: each diagonal term is $1$ (as it must be), each off-diagonal term is $1/(N+1)$. Summing, $\mathbb E_sY(s)=D+D(D-1)/(N+1)=D(N+D)/(N+1)$, which equals the card's $(DN^2+D^2N)/(N(N+1))$. Checked.

**Step 5 (a good state).** The stabilizer states are finitely many with uniform weights, so some $s_0$ has $Y(s_0)\le D(N+D)/(N+1)$. Checked.

**Step 6 (rank inequality).** For a nonzero positive semidefinite matrix with nonzero eigenvalues $\lambda_1,\dots,\lambda_k$, Cauchy–Schwarz gives $(\sum\lambda_a)^2\le k\sum\lambda_a^2$, so $\mathrm{rank}\ge(\mathrm{tr})^2/\mathrm{tr}(\cdot^2)$. It is applied to $\Gamma(s_0)=M(s_0)^\dagger M(s_0)$, a $D\times D$ positive semidefinite matrix whose rank is $\mathrm{rank}\,M(s_0)$ and whose trace is $D$. So $\mathrm{rank}\,M(s_0)\ge D^2/Y(s_0)\ge D(N+1)/(N+D)$. Checked. Since the rank is an integer, in fact $\mathrm{rank}\,M(s_0)\ge\lceil D(N+1)/(N+D)\rceil$.

**Step 7 (the factor $2$).** $M(\psi)$ is $N\times D$, so $\mathrm{rank}\,M(\psi)\le\min(D,N)$. If $D\le N$: $D(N+D)\le2DN<2D(N+1)$. If $D>N$: $N(N+D)<2ND<2D(N+1)$. So $\min(D,N)<2D(N+1)/(N+D)\le2\max_s\mathrm{rank}\,M(s)$, strictly, in both cases. Checked. (Orthogonality forces $D\le N^2$; this is not needed.)

## Small cases

All by hand. For a Pauli family and a stabilizer state $s$ with Lagrangian $S$, two images $Ps,Qs$ are parallel if $P^\dagger Q$ is, up to a phase, in the stabilizer group of $s$ (its class in $\mathbb F_2^{2n}$ lies in $S$) and orthogonal otherwise, so $\mathrm{rank}\,M(s)$ is the number of cosets of $S$ met by the family, and $Y(s)=\sum_c d_c^2$ with $d_c$ the number of family members in coset $c$.

**$n=1$, $N=2$, bound $3D/(2+D)$, six stabilizer states.**

| family | $D$ | bound | $\mathrm{rank}\,M(s)$ on $\vert0\rangle,\vert1\rangle$; $\vert\pm\rangle$; $\vert{\pm i}\rangle$ | $Y(s)$, same order | mean $Y$ | $D(N+D)/(N+1)$ |
|---|---|---|---|---|---|---|
| $\{I\}$ | 1 | 1 | 1; 1; 1 | 1; 1; 1 | 1 | 1 |
| $\{I,Z\}$ | 2 | 3/2 | 1; 2; 2 | 4; 2; 2 | 8/3 | 8/3 |
| $\{X,Z\}$ | 2 | 3/2 | 2; 2; 1 | 2; 2; 4 | 8/3 | 8/3 |
| $\{I,X,Y,Z\}$ | 4 | 2 | 2; 2; 2 | 8; 8; 8 | 8 | 8 |

Details: for $\{X,Z\}$, $X|{+i}\rangle=i|{-i}\rangle$ and $Z|{+i}\rangle=|{-i}\rangle$ are parallel ($XZ\propto Y$). For $\{I,X,Y,Z\}$ every state has two cosets of size $2$. In every row some stabilizer state has rank at least the bound, the mean of $Y$ equals the formula, and $\mathrm{rank}\,M(\psi)\le2<2C$. The first and last rows attain the bound with equality; in general the full Pauli family $D=N^2$ gives $N^2(N+1)/(N+N^2)=N$, attained.

**$n=1$, a non-Pauli check of Step 2.** $B=H$ (Hadamard, trace $0$): $\langle s|H|s\rangle=\pm1/\sqrt2$ on $|0\rangle,|1\rangle,|\pm\rangle$ and $0$ on $|{\pm i}\rangle$; mean of squares $=(4\cdot\frac12)/6=1/3=(0+2)/(2\cdot3)$. The family $\{I,H\}$ is orthogonal, the bound is $3/2$, and $M(|0\rangle)=[\,|0\rangle,|+\rangle\,]$ has rank $2$.

**$n=2$, $N=4$, 15 Lagrangians, each nonzero Pauli in 3 of them.**

- $\{II,XI,ZI,YX\}$, $D=4$, bound $20/8=2.5$. With $a=XI$, $b=ZI$, $c=YX$ pairwise anticommuting, the six differences $a,b,c,a{+}b,a{+}c,b{+}c$ have exactly three commuting pairs, $(a,b{+}c),(b,a{+}c),(c,a{+}b)$. So 3 Lagrangians contain two differences (cosets $2,2$: rank $2$, $Y=8$) and the other 12 contain exactly one (cosets $2,1,1$: rank $3$, $Y=6$). Mean $Y=(12\cdot6+3\cdot8)/15=6.4=4\cdot8/5$. $C=3\ge2.5$.
- $\{II,XI,ZI,YX,YZ\}$, $D=5$, bound $25/9\approx2.78$. Every Lagrangian contains exactly two of the ten differences (cosets $2,2,1$), so $\mathrm{rank}\,M(s)=3$ and $Y(s)=9=5\cdot9/5$ for all $s$. $C=3=\lceil25/9\rceil$: the bound is attained after rounding.

In both $n=2$ families $\mathrm{rank}\,M(\psi)\le3$ for every $\psi$ (write $\psi$ as a $2\times2$ matrix $\Psi$; for invertible $\Psi$ the images times $\Psi^{-1}$ are $I,X,Z,Y\Psi X\Psi^{-1},Y\Psi Z\Psi^{-1}$, and $YW$ is symmetric when $\mathrm{tr}\,W=0$, so all lie in the 3-dimensional space of symmetric matrices). So here the ratio is $1$.

**$n=3$, $N=8$: $\{I,Z_1,Z_2,Z_1Z_2,X_1,X_2,X_1X_2\}$, $D=7$, bound $63/15=4.2$.** See item 1 of "Side claims": $C=6$ and $\mathrm{rank}\,M(\psi)=7$ for an explicit $\psi$. Consistent with the Statement ($6\ge4.2$, $7<12$).

No small case contradicts the Statement.

## Statement versus proof

- First claim: "some stabilizer state $s$ has $\mathrm{rank}\,M(s)\ge D(N+1)/(N+D)$". This is Steps 1 to 6. Exactly what is proved.
- Second claim: "$\mathrm{rank}\,M(\psi)<2\max_s\mathrm{rank}\,M(s)$ for every vector $\psi$". Step 7. The rank of $M(\psi)$ is defined for every vector, unit or not. For $\psi=0$ it is $0<2\max_s$, since $\max_s\ge1$. For non-unit $\psi\ne0$ the rank is that of $M(\psi/\|\psi\|)$. So "every vector" is right and needs no normalisation.
- Normalisation of stabilizer states: the proof uses unit stabilizer states (for $\mathrm{tr}\,\Gamma=D$ and for the design average). The Statement only speaks of $\mathrm{rank}\,M(s)$, which does not depend on the scale of $s$. No issue.
- Hypotheses used: unitarity of each $A_i$ (for $\mathrm{tr}\,\Gamma=D$ and $\mathrm{tr}(B^\dagger B)=N$) and $\mathrm{tr}(A_i^\dagger A_j)=0$ for $i\ne j$. Both are in the Statement. No operator-norm or other hypothesis is hidden.
- The max in the second claim is over finitely many states, so it exists.
- The Statement does not mention $\chi$. The link to stabilizer rank (the title, "certifies stabilizer rank below 2") is interpretation and lives in the Description; see item 1 below.

## Side claims (Description and proof file)

None of these is part of the Statement.

**1. Description, "the bound $\chi(\psi)\ge\mathrm{rank}\,M(\psi)/C$ ... and its fixed-error form never certify rank $2$"; title, "it certifies stabilizer rank below 2". Incorrect as worded.** The Statement gives $\mathrm{rank}\,M(\psi)/C<2$. A real lower bound strictly between $1$ and $2$ certifies $\chi(\psi)\ge2$, because $\chi$ is an integer. So what follows is "never certifies $\chi\ge3$", not "never certifies $\chi\ge2$". And the ratio can exceed $1$:

*Example ($n=3$).* Family $V=\{I,Z_1,Z_2,Z_1Z_2,X_1,X_2,X_1X_2\}$ (seven distinct Paulis, so orthogonal unitaries), $\psi=(|{+}{+}0\rangle+|001\rangle)/\sqrt2$.

- $C\le6$. Let $s$ be a 3-qubit stabilizer state with Lagrangian $S\subset\mathbb F_2^6$, $\dim S=3$. The Paulis supported on qubits $1,2$ form a subspace $U$ of dimension $4$, and $3+4>6$, so some non-identity Pauli $P$ on qubits $1,2$ has $Ps=\pm s$. Write $P=\theta Z^aX^b$ with $a,b\in\mathbb F_2^2$, $(a,b)\ne0$. Both $Z^a$ and $X^b$ belong to $V$, they are different members, and $X^bs=\pm\theta^{-1}Z^as$. Two columns of $M(s)$ are parallel, so $\mathrm{rank}\,M(s)\le6$.
- $C=6$: for $S=\langle Y_1,X_2X_3,Z_2Z_3\rangle$ the only non-identity element of $S$ on qubits $1,2$ is $Y_1$, and the only pair of $V$ with product $\propto Y_1$ is $\{Z_1,X_1\}$; six cosets are met.
- $\mathrm{rank}\,M(\psi)=7$. A combination of the columns is $(B\otimes I)\psi$ with $B=\mathrm{diag}(d)+\alpha X_1+\beta X_2+\gamma X_1X_2$ on qubits $1,2$. It vanishes iff $B|00\rangle=0$ and $B|{+}{+}\rangle=0$. $B|00\rangle=d_{00}|00\rangle+\alpha|10\rangle+\beta|01\rangle+\gamma|11\rangle$ forces $\alpha=\beta=\gamma=d_{00}=0$; then $B|{+}{+}\rangle=\frac12\sum_xd_x|x\rangle$ forces $d=0$.

So the exact flattening bound gives $\chi(\psi)\ge7/6$, hence $\chi(\psi)\ge2$: this orthogonal unitary family certifies that $\psi$ is not a stabilizer state. (It is not: its amplitudes have two different nonzero moduli.) The barrier stands as "at most rank $2$", that is, such flattenings can detect non-stabilizerness and nothing more. I recommend changing the Description sentence to "never certify rank $3$" (or "never certify more than $\chi\ge2$"); the Description is not sealed. The title cannot mislead if read as "the certified number is below $2$". S42000's Description says "never give $D/C\ge2$", which is right.

I do not know whether the ratio can exceed $1$ under the extra hypothesis of S42000 (orthonormal images). In the example the images of $\psi$ are independent but not orthonormal.

**2. Description, "Scope", $\mathrm{rank}\,M(s)\ge D^2(N+1)/(N\|G\|_F^2+D^2)$ for some $s$, $G_{ij}=\mathrm{tr}(A_i^\dagger A_j)/N$. Correct.** For unitaries without orthogonality Step 4 becomes $\mathbb E_s|\Gamma_{ij}|^2=(N^2|G_{ij}|^2+N)/(N(N+1))$, so $\mathbb E_sY=(N\|G\|_F^2+D^2)/(N+1)$, and Steps 5, 6 give the formula. For orthogonal families $\|G\|_F^2=D$ and it reduces to $D(N+1)/(N+D)$. "Weak when $\|G\|_F^2\gg D$" is a fair reading: the bound is at least $1$ always (as $\|G\|_F^2\le D^2$) and is of order $D^2/\|G\|_F^2$ for $D\ll N$.

**3. Description and proof file, "distinct Pauli operators are such a family". Correct with the usual convention.** $\mathrm{tr}(P^\dagger Q)=0$ for Paulis that differ by more than a phase. "Distinct" must mean distinct modulo phase: $X$ and $-X$ are distinct operators and not orthogonal.

**4. Proof file, counting proof for Pauli families. Correct, sketchy.** For a uniform Lagrangian $S$ and distinct (modulo phase) Paulis $P,Q$, $\Pr[PQ\in S]=1/(N+1)$ exactly (Step 3), which is "at most $1/N$". $\mathrm{rank}\,M(s)$ is the number $k$ of cosets met, $D^2\le k\sum_cd_c^2$, and $\mathbb E\sum_cd_c^2=D+D(D-1)\Pr$. With the exact probability this is Proposition 2 word for word ($|\Gamma_{ij}|^2\in\{0,1\}$). With "at most $1/N$" it gives the slightly weaker $C\ge DN/(N+D-1)$, which still yields the strict factor $2$. The sketch omits these two lines.

**5. Proof file, "General unitaries", last sentence. Correct, with a scope note.** If $u\in U(2)$ and $\langle T|u|T\rangle=0$, then $u$ maps $T$ to a multiple of $T^\perp$ and $T^\perp$ to a multiple of $T$, so $\mathrm{tr}\,u=0$ (true for any one-qubit state in place of $T$). For $A_i=\bigotimes_ku_{i,k}$: $\langle T^{\otimes n}|A_i^\dagger A_j|T^{\otimes n}\rangle=\prod_k\langle T|u_{i,k}^\dagger u_{j,k}|T\rangle=0$ forces a factor with $\mathrm{tr}(u_{i,k}^\dagger u_{j,k})=0$, so $\mathrm{tr}(A_i^\dagger A_j)=0$. So orthonormal images of a product state under local unitaries force Hilbert–Schmidt orthogonality, and Proposition 2 applies. This concerns the orthonormal-image setting of S42000 only; the exact bound needs only independent images, and then nothing is forced.

**6. Proof file, Reading point 2 (local Clifford invariant operator spaces). Correct.** The argument left out: under conjugation by the local Clifford group, $M_2^{\otimes n}=\bigoplus_SW_S$ with $W_S=\bigotimes_{k\in S}\mathfrak{sl}_2\otimes\bigotimes_{k\notin S}\mathbb CI$. The one-qubit Clifford group acts on $\mathfrak{sl}_2=\mathrm{span}(X,Y,Z)$ through the rotation group of the octahedron, irreducibly; a tensor product of irreducibles of the factors is irreducible for the product group; and $W_S\not\cong W_{S'}$ for $S\ne S'$ (trivial versus 3-dimensional on some factor). So the decomposition is multiplicity-free and every invariant subspace is a sum of some $W_S$. Each $W_S$ is invariant under all local unitaries. For $U$ local, $L\,U|0^n\rangle=U\,(U^\dagger LU)|0^n\rangle=U\,L|0^n\rangle$, so $\dim L\psi$ is the same on $T^{\otimes n}=U_T^{\otimes n}|0^n\rangle$ and on $|0^n\rangle$. Such a family gives ratio at most $1$ on $T^{\otimes n}$.

**7. Description, "Any 2-design in place of the stabilizer states gives the same bound". Correct** (weighted designs included; Step 5 needs only a probability measure).

**8. Proof file, Reading point 1, and Description, "Why the fermionic proof does not meet this". Not checked.** They describe arXiv:2610.02172, which I did not read. That Proposition 2 "answers the literal form of open problem (2)" depends on what that problem says.

## Frontmatter

- `uses: [S0001]`. The proof invokes only the notion of $n$-qubit stabilizer state. $\chi$ and $\chi_\delta$ do not occur in the Statement or in the proof, so S0040 and S42000 are rightly absent from `uses` (S42000 is in `related`). Correct.
- `proofs`: the proof file, which exists and contains the proof, and a `literature:` pointer to Kueng and Gross for the design property. The format is the one `ledger/README.md` allows. The citation is right as far as I know it (title "Qubit stabilizer states are complex projective 3-designs", arXiv:1510.02767); I did not open the paper. The design property is also proved in Step 3 above, so the card does not depend on my memory of the citation.
- `status: proved`, `referees: []`: consistent until the coordinator attaches this report.
- `title`: "so it certifies stabilizer rank below 2" should be read as "the certified number is below $2$"; see item 1. The title is not sealed, and "certifies at most stabilizer rank 2" would be exact.
- `tags`: `barrier`, `2-design`, `NORM-BASED` fit.

## Remarks

1. **Integrality.** The first claim is $\max_s\mathrm{rank}\,M(s)\ge\lceil D(N+1)/(N+D)\rceil$. In the $n=2$ family with $D=5$ this is attained ($C=3$).
2. **What the barrier is.** Stated precisely: for orthogonal unitary families the exact flattening bound and S42000 certify at most $\chi\ge2$, respectively $\chi_\delta\ge2$. The $n=3$ example shows that $\chi\ge2$ is reached for the exact bound. For the purpose of the card (no growing lower bound from such families) nothing changes.
3. **Where the ratio is exactly $1$.** At $n=1$ every operator family, unitary or not, has $\max_\psi\mathrm{rank}\,M(\psi)=\max_s\mathrm{rank}\,M(s)$: a $2\times2$ minor of $M(\varphi)$ is a binary quadratic form in $\varphi$, and six projective zeros force it to vanish. The two $n=2$ Pauli families above also have ratio $1$. A hand case analysis suggests that no Pauli family at $n=2$ has ratio above $1$ (up to Clifford equivalence, only translates of subfamilies of $\{II,XI,ZI,YX,YZ,YY\}$ with $D\ge4$ have $C<\min(D,4)$, and they have $\mathrm{rank}\,M(\psi)\le3$); I did this once and did not recheck it, so treat it as unverified.
4. **Non-unitary operators.** The computation of Steps 1 to 6 runs for arbitrary operators with $\mathrm{tr}\,\Gamma(s)$ no longer constant; the card rightly lists this as not covered. No claim is made, none checked.
5. **The proof does not use that the $A_i$ act on qubits** beyond the existence of a 2-design of free states; the Description says so.

## Not done

- I did not open arXiv:1510.02767; I rely on my knowledge of its main theorem and on the direct verification in Step 3. That verification uses two standard facts I did not reprove: the $N$ stabilizer states of one stabilizer group modulo signs correspond to the characters of the group, and $\mathrm{Sp}(2n,2)$ is transitive on nonzero vectors.
- I did not read arXiv:2610.02172, so every sentence about that paper (its method, its open problem, Gaussian states not being a 2-design) is unchecked.
- I did not read S4512 and S39690, so the "Connections" paragraph is unchecked, and I did not check whether S42001 duplicates an existing card.
- No computation was run. All small cases are by hand; the $n=3$ example was checked twice by hand.
- The claim in Remark 3 about all $n=2$ Pauli families is unverified.
- Whether an orthogonal unitary family with orthonormal images of some $\psi$ can have $D/C>1$ (the S42000 setting) is open to me.
