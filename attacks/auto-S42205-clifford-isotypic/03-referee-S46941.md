# Referee report: S46941 (Pauli-charge structure of the fat-point frame)

Referee: independent agent, 2026-12-07.
Proof checked: `attacks/auto-S42205-clifford-isotypic/01-agent-frame.md`, Proposition 1.3 (with 1.2 for the $k=4$ notation). Notation from S43540 and S46940.

## Summary

All three items of the Statement are correct and proved by the argument of Proposition 1.3. I re-derived each step: the central-character argument for odd $k$, the $\mathbb F_2^{2n}$-representation and charge decomposition for $4\mid k$, the Clifford transport $W_a\to W_{Sa}$, and the dimension formulas, which I checked at $(n,k)=(1,4),(1,8),(2,4)$ and in general at $k=4$. The Statement claims no more than the proof gives. The remarks below are expository: two standard facts are used without a citation, and one "or" could be made precise.

## Item 1: odd $k$

*Commutation.* For $g=i^cP_b\in\mathcal P_n$, $g$ maps a stabilizer state to a stabilizer state up to a phase, so it permutes the rays in $S_n$. $\Pi_s$ depends only on the ray of $s$ (it projects onto $s^t\cdot\mathrm{Sym}^{k-t}$), and $g^{\otimes k}\Pi_s g^{\dagger\otimes k}=\Pi_{gs}$. Summing over $s$ gives $[\Sigma_{k,d},g^{\otimes k}]=0$. The map $g\mapsto g^{\otimes k}|_{\mathrm{Sym}^k}$ is a unitary representation, because $g^{\otimes k}$ commutes with $P_k$.

*Central character.* The centre of $\mathcal P_n$ (order $4^{n+1}$) is $Z=\langle iI\rangle\cong\mathbb Z_4$. Since $(iI)^{\otimes k}=i^kI$, $iI$ acts by $i^k$. For odd $k$, $i^k=\pm i$ has order 4, so the character of $Z$ is faithful. Precisely, it is $i$ for $k\equiv1$ and $-i$ for $k\equiv3\pmod 4$.

*Uniqueness.* For a finite group $G$, a central subgroup $Z$ and a character $\chi$ of $Z$, the irreducibles $\rho$ with $\rho|_Z=\chi$ satisfy $\sum d_\rho^2=|G|/|Z|$. Here this sum is $4^{n+1}/4=4^n$. The defining representation is irreducible (the $P_b$ span $M_N(\mathbb C)$) and has central character $i$. Its complex conjugate is irreducible with central character $-i$. Each has dimension $2^n$, so $d^2=4^n$ exhausts the sum, and each is the unique irreducible with its central character. So $\mathrm{Sym}^k$, for odd $k$, is isotypic: it is the defining representation when $k\equiv1\pmod 4$ and its conjugate when $k\equiv3\pmod 4$. Because the representation is unitary, the isomorphism $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ can be taken unitary, and $N\dim M_k=D_k$.

*Schur.* The commutant of $\rho\otimes I_{M_k}$ with $\rho$ irreducible is $I_N\otimes\mathrm{End}(M_k)$. So $\Sigma_{k,d}=I_N\otimes\tilde\Sigma$, and every eigenvalue of $\tilde\Sigma$ appears in $\Sigma_{k,d}$ with its multiplicity multiplied by $N$. This proves the divisibility claim, including for the eigenvalue $0$.

*Check.* At $n=1$, $k=3$: $D_3=4$, so $\dim M_3=2$. At $n=1$, $k=5$: $D_5=6$, so $\dim M_5=3$. Also $N\mid D_k$ for odd $k$ in general, as $\binom{N+k-1}{k}=\frac Nk\binom{N+k-1}{k-1}$ and $\gcd(N,k)=1$. Both are integers, as they must be.

Item 1 is correct.

## Item 2: $4\mid k$

*Representation.* $P_bP_c=i^{e}P_{b+c}$ with $e=e(b,c)\in\mathbb Z_4$. On $(\mathbb C^N)^{\otimes k}$, $P_b^{\otimes k}P_c^{\otimes k}=(P_bP_c)^{\otimes k}=i^{ek}P_{b+c}^{\otimes k}=P_{b+c}^{\otimes k}$, since $4\mid k$. So $b\mapsto P_b^{\otimes k}$ is a homomorphism from $\mathbb F_2^{2n}$, and $P_0=I$. The image is abelian, so the operators commute. They are Hermitian, unitary and commute with $P_k$, so they restrict to $\mathrm{Sym}^k$. The sign convention for the "unsigned" $P_b$ is irrelevant, because $(\pm1)^k=1$.

*Charge spaces.* Every character of $\mathbb F_2^{2n}$ is $b\mapsto(-1)^{a\cdot b}$. Because the symplectic form is nondegenerate, every character is also $b\mapsto(-1)^{[a,b]}$ for a unique $a$. So $\mathrm{Sym}^k=\bigoplus_aW_a$ orthogonally, with the projector onto $W_a$ equal to $E_a=N^{-2}\sum_b(-1)^{[a,b]}P_b^{\otimes k}$. $\Sigma$ commutes with every $P_b^{\otimes k}$ (the commutation argument of Item 1 with $g=P_b$, which holds for every $k$), so $\Sigma$ commutes with each $E_a$ and preserves $W_a$.

*Clifford transport.* For a Clifford $U$, $UP_cU^\dagger$ is a Hermitian Pauli, so $UP_cU^\dagger=\pm P_{Sc}$ with $S\in\mathrm{Sp}(2n,2)$. The sign dies in the even power $k$. For $v\in W_a$:
$$P_b^{\otimes k}U^{\otimes k}v=U^{\otimes k}(U^\dagger P_bU)^{\otimes k}v=U^{\otimes k}P_{S^{-1}b}^{\otimes k}v=(-1)^{[a,S^{-1}b]}U^{\otimes k}v=(-1)^{[Sa,b]}U^{\otimes k}v.$$
So $U^{\otimes k}W_a\subseteq W_{Sa}$, with equality by the same argument applied to $U^\dagger$. $\Sigma$ commutes with $U^{\otimes k}$ because $U$ permutes $S_n$ (same argument as in Item 1). Hence $\Sigma|_{W_{Sa}}=U^{\otimes k}\Sigma|_{W_a}U^{\dagger\otimes k}$.

Two standard facts close the argument.
- Every $S\in\mathrm{Sp}(2n,2)$ is the symplectic image of some Clifford, since $\mathcal C_n/\mathcal P_nU(1)\cong\mathrm{Sp}(2n,2)$.
- $\mathrm{Sp}(2n,2)$ is transitive on $\mathbb F_2^{2n}\setminus0$: every nonzero vector extends to a symplectic basis (Witt), and any two symplectic bases are related by a symplectic map.

So the restrictions $\Sigma|_{W_a}$, $a\ne0$, are pairwise unitarily equivalent. Both facts are true. The proof uses them without a citation (Remark 1).

*Dimensions.* $\dim W_a=\mathrm{tr}E_a=N^{-2}\sum_b(-1)^{[a,b]}\mathrm{tr}(P_kP_b^{\otimes k})$.
- At $b=0$: $\mathrm{tr}P_k=D_k$.
- At $b\ne0$: $P_b$ is a traceless Hermitian involution, so it has eigenvalues $\pm1$, each $N/2$ times. By (E3), $\mathrm{tr}(P_kP_b^{\otimes k})=h_k(1^{N/2},(-1)^{N/2})=[x^k](1-x)^{-N/2}(1+x)^{-N/2}=[x^k](1-x^2)^{-N/2}$. For even $k$ this is $\binom{N/2+k/2-1}{k/2}=h$, which is the claimed value.
- For $a=0$: $\dim W_0=(D_k+(N^2-1)h)/N^2$.
- For $a\ne0$: $\sum_{b\ne0}(-1)^{[a,b]}=0-1=-1$, so $\dim W_a=(D_k-h)/N^2$.

Both formulas are confirmed.

*Checks.*
- $n=1$, $k=4$: $D_4=5$ and $h=\binom22=1$. Then $\dim W_0=(5+3)/4=2$ and $\dim W_a=(5-1)/4=1$, with total $2+3\cdot1=5$. These are the dimensions of $E\oplus T_2$ of Prop. 1.2.
- $n=1$, $k=8$: $D_8=9$ and $h=\binom44=1$. Then $\dim W_0=12/4=3$ and $\dim W_a=8/4=2$, with total $3+6=9$.
- Independent check of the $n=1$ cases: $X=i\,e^{-i\pi X/2}$, so $X^{\otimes k}=i^kR_x(\pi)=R_x(\pi)$ on spin $j=k/2$, and similarly for $Y,Z$. So the $W_a$ are the isotypic parts of the Klein four-group $D_2\subset SO(3)$ acting on spin $j$. A $\pi$-rotation has character $\sum_{m=-j}^j(-1)^m=(-1)^j=1$ for even $j$. So the multiplicities are $(2j+1+3)/4$ (trivial) and $(2j+1-1)/4$ (each nontrivial). At $j=2$ this gives $2,1$ and at $j=4$ it gives $3,2$, matching the formulas.
- $n=2$, $k=4$: $D_4=35$ and $h=\binom32=3$. Then $\dim W_0=80/16=5=\frac{(N+1)(N+2)}6$ and $\dim W_a=32/16=2=\frac{(N+2)(N+4)}{24}$.
- General $k=4$: $h=\binom{N/2+1}2=\frac{N(N+2)}8$, so $D_4-h=\frac{N(N+2)}{24}\big((N+1)(N+3)-3\big)=\frac{N^2(N+2)(N+4)}{24}$. This gives $\dim W_a=\frac{(N+2)(N+4)}{24}$, and $(N^2-1)\dim W_a=D_-$ of S46940. Likewise $D_4+(N^2-1)h=\frac{N(N+2)}{24}\big((N+1)(N+3)+3(N^2-1)\big)=\frac{N^2(N+1)(N+2)}{6}$, so $\dim W_0=D_+$.

Item 2 is correct.

## Item 3: $k=4$

In S46940, $\Pi_4=N^{-2}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}P^{\otimes4}$. These $P$ are Hermitian and equal $\pm P_b$, and the sign dies in the 4th power, so $\Pi_4=E_0$ on $(\mathbb C^N)^{\otimes4}$. The homomorphism argument of Item 2 holds on the full tensor power, so $E_0$ is the projector onto the joint $+1$ eigenspace. It commutes with $P_4$. Hence $V_+=\mathrm{Sym}^4\cap\mathrm{ran}\,\Pi_4=W_0$. $V_-$ is the orthogonal complement of $V_+$ in $\mathrm{Sym}^4$, which is $\bigoplus_{a\ne0}W_a$ because the $W_a$ are mutually orthogonal and span $\mathrm{Sym}^4$. The dimensions agree with S46940 (computed above). Item 3 is correct.

## Scope

- The Statement claims exactly what Prop. 1.3(a)-(c) proves.
- The case $k\equiv2\pmod4$ is excluded, and the Description says so.
- The card's $d$-range is that of S43540 ($k>d\ge1$). The argument holds for any $1\le t\le k$.
- The Description says the splitting divides the eigenvalue problem only by $N$ or $N^2$, and does not claim any spectral information beyond the symmetry.

## Issues

No serious issues.

Minor remarks:
1. The proof of (b) uses two standard facts without a citation: every symplectic $S$ is realised by a Clifford, and $\mathrm{Sp}(2n,2)$ acts transitively on nonzero vectors. A one-line citation, or the Witt-extension argument above, would make the proof self-contained.
2. In Item 1, "the defining representation or its conjugate" can be made precise: it is the defining representation for $k\equiv1\pmod4$ and its conjugate for $k\equiv3\pmod4$.
3. The isomorphism $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ should be stated to be unitary, which it can be since the representation is unitary. Only then does $\Sigma=I_N\otimes\tilde\Sigma$ carry the spectral conclusion.

None of these affects the Statement.

Verdict: Correct with minor remarks
