# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s46941

## Referee report: S46941 (Pauli-charge structure of the fat-point frame)

Referee: independent agent, 2026-12-07.
Proof checked: `attacks/auto-S42205-clifford-isotypic/README.md#01-agent-frame`, Proposition 1.3 (with 1.2 for the $k=4$ notation). Notation from S43540 and S46940.

### Summary

All three items of the Statement are correct and proved by the argument of Proposition 1.3. I re-derived each step: the central-character argument for odd $k$, the $\mathbb F_2^{2n}$-representation and charge decomposition for $4\mid k$, the Clifford transport $W_a\to W_{Sa}$, and the dimension formulas, which I checked at $(n,k)=(1,4),(1,8),(2,4)$ and in general at $k=4$. The Statement claims no more than the proof gives. The remarks below are expository: two standard facts are used without a citation, and one "or" could be made precise.

### Item 1: odd $k$

*Commutation.* For $g=i^cP_b\in\mathcal P_n$, $g$ maps a stabilizer state to a stabilizer state up to a phase, so it permutes the rays in $S_n$. $\Pi_s$ depends only on the ray of $s$ (it projects onto $s^t\cdot\mathrm{Sym}^{k-t}$), and $g^{\otimes k}\Pi_s g^{\dagger\otimes k}=\Pi_{gs}$. Summing over $s$ gives $[\Sigma_{k,d},g^{\otimes k}]=0$. The map $g\mapsto g^{\otimes k}|_{\mathrm{Sym}^k}$ is a unitary representation, because $g^{\otimes k}$ commutes with $P_k$.

*Central character.* The centre of $\mathcal P_n$ (order $4^{n+1}$) is $Z=\langle iI\rangle\cong\mathbb Z_4$. Since $(iI)^{\otimes k}=i^kI$, $iI$ acts by $i^k$. For odd $k$, $i^k=\pm i$ has order 4, so the character of $Z$ is faithful. Precisely, it is $i$ for $k\equiv1$ and $-i$ for $k\equiv3\pmod 4$.

*Uniqueness.* For a finite group $G$, a central subgroup $Z$ and a character $\chi$ of $Z$, the irreducibles $\rho$ with $\rho|_Z=\chi$ satisfy $\sum d_\rho^2=|G|/|Z|$. Here this sum is $4^{n+1}/4=4^n$. The defining representation is irreducible (the $P_b$ span $M_N(\mathbb C)$) and has central character $i$. Its complex conjugate is irreducible with central character $-i$. Each has dimension $2^n$, so $d^2=4^n$ exhausts the sum, and each is the unique irreducible with its central character. So $\mathrm{Sym}^k$, for odd $k$, is isotypic: it is the defining representation when $k\equiv1\pmod 4$ and its conjugate when $k\equiv3\pmod 4$. Because the representation is unitary, the isomorphism $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ can be taken unitary, and $N\dim M_k=D_k$.

*Schur.* The commutant of $\rho\otimes I_{M_k}$ with $\rho$ irreducible is $I_N\otimes\mathrm{End}(M_k)$. So $\Sigma_{k,d}=I_N\otimes\tilde\Sigma$, and every eigenvalue of $\tilde\Sigma$ appears in $\Sigma_{k,d}$ with its multiplicity multiplied by $N$. This proves the divisibility claim, including for the eigenvalue $0$.

*Check.* At $n=1$, $k=3$: $D_3=4$, so $\dim M_3=2$. At $n=1$, $k=5$: $D_5=6$, so $\dim M_5=3$. Also $N\mid D_k$ for odd $k$ in general, as $\binom{N+k-1}{k}=\frac Nk\binom{N+k-1}{k-1}$ and $\gcd(N,k)=1$. Both are integers, as they must be.

Item 1 is correct.

### Item 2: $4\mid k$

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

### Item 3: $k=4$

In S46940, $\Pi_4=N^{-2}\sum_{P\in\{I,X,Y,Z\}^{\otimes n}}P^{\otimes4}$. These $P$ are Hermitian and equal $\pm P_b$, and the sign dies in the 4th power, so $\Pi_4=E_0$ on $(\mathbb C^N)^{\otimes4}$. The homomorphism argument of Item 2 holds on the full tensor power, so $E_0$ is the projector onto the joint $+1$ eigenspace. It commutes with $P_4$. Hence $V_+=\mathrm{Sym}^4\cap\mathrm{ran}\,\Pi_4=W_0$. $V_-$ is the orthogonal complement of $V_+$ in $\mathrm{Sym}^4$, which is $\bigoplus_{a\ne0}W_a$ because the $W_a$ are mutually orthogonal and span $\mathrm{Sym}^4$. The dimensions agree with S46940 (computed above). Item 3 is correct.

### Scope

- The Statement claims exactly what Prop. 1.3(a)-(c) proves.
- The case $k\equiv2\pmod4$ is excluded, and the Description says so.
- The card's $d$-range is that of S43540 ($k>d\ge1$). The argument holds for any $1\le t\le k$.
- The Description says the splitting divides the eigenvalue problem only by $N$ or $N^2$, and does not claim any spectral information beyond the symmetry.

### Issues

No serious issues.

Minor remarks:
1. The proof of (b) uses two standard facts without a citation: every symplectic $S$ is realised by a Clifford, and $\mathrm{Sp}(2n,2)$ acts transitively on nonzero vectors. A one-line citation, or the Witt-extension argument above, would make the proof self-contained.
2. In Item 1, "the defining representation or its conjugate" can be made precise: it is the defining representation for $k\equiv1\pmod4$ and its conjugate for $k\equiv3\pmod4$.
3. The isomorphism $\mathrm{Sym}^k\cong\mathbb C^N\otimes M_k$ should be stated to be unitary, which it can be since the representation is unitary. Only then does $\Sigma=I_N\otimes\tilde\Sigma$ carry the spectral conclusion.

None of these affects the Statement.

Verdict: Correct with minor remarks

# 04-referee-s46942

## Referee report: S46942 (chain transfer for the fat-point frame)

Referee: fresh and independent, 2026-12-07. Checked: the `## Statement` of
`ledger/cards/S46942-chain-transfer-for-the-fat-point-frame.md` against
`attacks/auto-S42205-clifford-isotypic/README.md#01-agent-frame`, Lemma 0.1 and section 3 (Prop. 3.1,
Cor. 3.2, Rem. 3.3, 3.4), with the background cards S43540, S43542, S42205 and S42200.

### Summary

All four items are proved by the cited argument, and I rederived each step myself. The
operator inequality is an entrywise inequality between diagonal operators in a product basis.
Compressing it by $P_k$ is legitimate. The range argument is the right one for a least
**nonzero** eigenvalue: from $A\ge B\ge C\ge0$ the kernels are nested, the outer two
operators both have range $J_{k,d}$, so all three have that range, and the variational bound
can be taken over unit vectors of $J_{k,d}$. Supermultiplicativity, the full-range case and
the trace bound all follow. The asymptotic in item 4 is right with room to spare:
$\log_2|S_n|=n^2/2+O(n)$ is $o(nt)$ because $t\ge n^{C-2-\epsilon}$ and $C-2-\epsilon>1$. The
issues are all presentational: a $\lceil n^C\rceil$ versus $n^C$ slip in one display,
conventions about zero-extension and normalisation that the proof leaves implicit, and an
uncited count of $|S_n|$. The statement claims nothing beyond what is proved.

### Item-by-item checks

#### (1) Operator inequality, compression, ranges, $\lambda_{k,d}\ge\lambda_{k',d}\kappa(k'\to k)$

*Pointwise inequality.* Fix $s$ and an orthonormal basis $e_1=s,e_2,\dots,e_N$. In the
product basis $e_{i_1}\otimes\cdots\otimes e_{i_k}$:
- $\hat n$ is diagonal, with value $m=\#\{j\le k:i_j=1\}$;
- $\hat n'$ is diagonal, with value $m'=\#\{j\le k':i_j=1\}\le m$.

So $\mathbf 1[\hat n\ge t]-\mathbf 1[\hat n'\ge t]$ is diagonal with entries
$\mathbf 1[m\ge t]-\mathbf 1[m'\ge t]\in\{0,1\}$, hence PSD. Correct.

*Compression.* $\hat n$ is permutation-invariant, so it commutes with $P_k$, and its restriction
to $\mathrm{Sym}^k$ is $n_s$. Then $P_k\mathbf 1[\hat n\ge t]P_k=\mathbf 1[n_s\ge t]=\Pi_s^{(k)}$
by S43540, item 1. Next, $\hat n'=\hat n'_{k'}\otimes I$, where $X=\mathbf 1[\hat n'_{k'}\ge t]$
commutes with $P_{k'}$. Since $P_k=P_k(P_{k'}\otimes I)=(P_{k'}\otimes I)P_k$ (averaging over
$S_k$ absorbs averaging over the subgroup $S_{k'}$), we get
$P_k(X\otimes I)P_k=P_k(P_{k'}XP_{k'}\otimes I)P_k=P_k(\Pi^{(k')}_s\otimes I)P_k$. Here
$\Pi_s^{(k')}$ is extended by $0$ off $\mathrm{Sym}^{k'}$. Compression $Y\mapsto P_kYP_k$
preserves the order, and so does summing over $s$. This gives the first inequality.

The second inequality: $\Sigma_{k',d}\ge\lambda_{k',d}P_{J_{k',d}}$ holds on all of
$(\mathbb C^N)^{\otimes k'}$, because both sides vanish off $\mathrm{Sym}^{k'}$ and
$\lambda_{k',d}$ is the least eigenvalue on the range. Tensoring with $I$ and compressing
preserve the order. Correct.

*Ranges.* Let $E=P_{J_{k',d}}\otimes I^{\otimes(k-k')}$. Then
$C'=P_kEP_k=(EP_k)^\dagger(EP_k)$, so
$\mathrm{ran}\,C'=\mathrm{ran}(P_kE)=P_k\big(J_{k',d}\otimes(\mathbb C^N)^{\otimes(k-k')}\big)$.
The space $J_{k',d}$ is spanned by the vectors $P_{k'}(s^{\otimes t}\otimes y)$ with $y$
arbitrary. Moreover
$P_k\big(P_{k'}(s^{\otimes t}\otimes y)\otimes w\big)=P_k(s^{\otimes t}\otimes y\otimes w)$,
and as $y,w$ vary these vectors span $s^t\cdot\mathrm{Sym}^{k-t}$. Summing over $s$ gives
$J_{k,d}$. The proof writes this vector as $s^t\cdot P_{k-t}(y\otimes w)$, which is correct up
to a nonzero normalisation constant; the constant does not affect the span.

With $A=\Sigma_{k,d}\ge B\ge C=\lambda_{k',d}C'\ge0$: if $Au=0$ then $0\le\langle u,Bu\rangle\le0$,
so $Bu=0$ because $B$ is PSD. Likewise $Bu=0$ implies $Cu=0$. So
$\ker A\subseteq\ker B\subseteq\ker C$. All three operators are Hermitian, so
$\mathrm{ran}A\supseteq\mathrm{ran}B\supseteq\mathrm{ran}C$. We have $\mathrm{ran}A=J_{k,d}$ by
definition, and $\mathrm{ran}C=\mathrm{ran}C'=J_{k,d}$ because $\lambda_{k',d}>0$. So all three
ranges are equal.

*Nonzero-eigenvalue point.* $\lambda_{k,d}=\min\{\langle u,Au\rangle:u\in\mathrm{ran}A,\|u\|=1\}$
and $\kappa(k'\to k)=\min\{\langle u,C'u\rangle:u\in\mathrm{ran}C',\|u\|=1\}$. The two minima run
over the same set $J_{k,d}$, so $\langle u,Au\rangle\ge\lambda_{k',d}\langle u,C'u\rangle\ge\lambda_{k',d}\kappa(k'\to k)$
for every unit $u\in J_{k,d}$. The equality of ranges is exactly what makes this valid. Without
it, a vector of $J_{k,d}$ in $\ker C'$ would break the bound. Correct.

*Consistency with S43542.* $J_{t,d}=\mathrm{span}\{s^{\otimes t}\}=V_t$, so
$\kappa(t\to k)=\kappa_{k,t}$ as defined there. That definition needs no hypothesis on $t$; the
hypothesis $t\ge2n+10$ of S43542 enters only its inequalities. Correct. The edge case $k'=k$
gives $\kappa=1$.

#### (2) Supermultiplicativity of $\kappa$

By (1) with $(k',k)=(k_1,k_2)$, the operator $P_{k_2}(P_{J_{k_1}}\otimes I)P_{k_2}$ has range
$J_{k_2,d}$ and least nonzero eigenvalue $\kappa_{12}$, so it is $\ge\kappa_{12}P_{J_{k_2}}$.
Tensor with $I^{\otimes(k_3-k_2)}$ and compress by $P_{k_3}$, using
$P_{k_3}(P_{k_2}\otimes I)=P_{k_3}$. This gives
$P_{k_3}(P_{J_{k_1}}\otimes I)P_{k_3}\ge\kappa_{12}P_{k_3}(P_{J_{k_2}}\otimes I)P_{k_3}$.
By (1), both sides have range $J_{k_3,d}$. Minimising over unit $u\in J_{k_3,d}$ gives
$\kappa_{13}\ge\kappa_{12}\kappa_{23}$. Correct.

#### (3) Full $J$ propagates upward; monotonicity

If $J_{k',d}=\mathrm{Sym}^{k'}$, then $P_{J_{k',d}}=P_{k'}$ as an operator on
$(\mathbb C^N)^{\otimes k'}$. So $C'=P_k(P_{k'}\otimes I)P_k=P_k$. Its range is $\mathrm{Sym}^k$,
which equals $J_{k,d}$ by (1), and its only nonzero eigenvalue is $1$, so $\kappa=1$. Then (1)
gives $\lambda_{k,d}\ge\lambda_{k',d}$. Correct. The contrapositive (a proper $J_{k,d}$ forces
every $J_{k',d}$ with $t\le k'\le k$ to be proper) is what item 4 uses.

#### (4) Least eigenvalue versus mean; $D_{k-t}/D_k$; asymptotic barrier

*Mean.* If $J_{k,d}=\mathrm{Sym}^k$, all $D_k$ eigenvalues are positive. The least nonzero one is
then the least one, and it is at most the mean $\mathrm{tr}\,\Sigma_{k,d}/D_k$. Lemma 0.1
gives $\mathrm{tr}\,\Pi_s=\dim(s^t\cdot\mathrm{Sym}^{k-t})=D_{k-t}$, via the bijection
$\alpha\mapsto\alpha-t\epsilon_1$ on occupation vectors with $\alpha_1\ge t$, which is right. So
$\lambda_{k,d}\le|S_n|D_{k-t}/D_k$. Correct.

*Ratio.* $D_{k-t}/D_k=\frac{(N+k-t-1)!\,k!}{(k-t)!\,(N+k-1)!}=\prod_{i=0}^{t-1}\frac{k-i}{N+k-1-i}$.
Each factor is $\le k/N$: the inequality $N(k-i)\le k(N+k-1-i)$ is equivalent to
$-Ni\le k(k-1-i)$, which holds because $i\le t-1\le k-1$. So $D_{k-t}/D_k\le(k/N)^t$. Correct.

*Asymptotic.* Take $t=d+1\ge k/n^{2+\epsilon}\ge n^{C-2-\epsilon}=n^{1+\delta}$ with
$\delta=C-3-\epsilon>0$; then $d\ge1$ for large $n$, so the setting of S43540 applies.
- From $|S_n|=2^n\prod_{i=1}^n(2^i+1)$ we get $\log_2|S_n|=n+\binom{n+1}2+\sum_i\log_2(1+2^{-i})=n^2/2+3n/2+O(1)$.
  This count is the standard one (Aaronson-Gottesman), but the file quotes it without a citation.
- Then $\log_2\big(|S_n|(k/N)^t\big)=n^2/2+O(n)-t(n-\log_2k)$, with
  $\log_2k=\log_2\lceil n^C\rceil\le C\log_2n+\log_2(1+n^{-C})$.
- We have $n^2=o(nt)$ because $nt\ge n^{2+\delta}$. Also $t\log_2k=O(t\log n)=o(nt)$.
- So the bound is $2^{-nt(1-o(1))}$. If $\lambda_{k,d}\ge2^{-cnt}$ with $c<1$, then
  $1-o(1)\le c$, which is false once $n\ge n_0(C,\epsilon,c)$. Hence $J_{k,d}$ is proper, and by
  (3) so is every $J_{k',d}$ with $d+1\le k'\le k$. Correct.

On the specific question asked: $(k/N)^t=2^{-t(n-\log_2k)}$. This equals
$2^{-t(n-C\log_2n)}$ only when $n^C$ is an integer. In general there is an extra factor
$2^{t\log_2(1+n^{-C})}\le2^{t/(n^C\ln2)}=2^{O(n^{-2-\epsilon})}$, since $t\le k/n^{2+\epsilon}+1$.
This factor is $2^{o(1)}$, so it is absorbed in the $O(1)$ of Rem. 3.3's display, but that
display is not literally exact (minor remark 1). The card's statement uses only
$|S_n|(k/N)^t$ and the qualitative conclusion, both of which are right.

Rem. 3.3 states the conclusion for $c<\theta<1$. The card states it for any $c<1$, which is
stronger, and the same computation proves it. The phrase "for large $n$" should be read as
$n\ge n_0(C,\epsilon,c)$. As a sanity check, at $k'=t$ the space $J_{t,d}=V_t$ has dimension at
most $|S_n|=2^{O(n^2)}$, far below $D_t\ge(N/t)^t$, so it is proper for an independent reason.

### Issues

Minor (none affects the statement):
1. **The $\lceil n^C\rceil$ slip.** In Rem. 3.3, "$2^{-t(n-C\log_2n)}$" should read
   $2^{-t(n-\log_2\lceil n^C\rceil)}$, or carry a factor $2^{o(1)}$. See the check of item 4.
2. **Implicit conventions.** $\Sigma_{k',d}$, $\Pi^{(k')}_s$ and $P_{J_{k',d}}$ are used as
   operators on $(\mathbb C^N)^{\otimes k'}$, extended by $0$ off $\mathrm{Sym}^{k'}$. The proof
   uses this convention but does not state it, and the card's item 1 inherits it.
3. **Normalisation of the symmetric product.** In 3.1(b), $P_k(s^{\otimes t}\otimes y\otimes w)$
   equals $s^t\cdot P_{k-t}(y\otimes w)$ only up to a nonzero constant that depends on the
   normalisation convention. Only the span matters, so nothing breaks.
4. **Uncited count.** The count of $|S_n|$ is an external fact used without a citation. It
   should be listed with (E1)-(E3) or cited in the card's proof sketch.
5. **Missing `uses` entries.** The card's `uses` omits S42200, where $J_{k,d}$ and the spanning
   family are defined; it reaches S42200 only through S43540. Item 4 also depends on S42205 for
   its regime. Listing S42205 under `related` is acceptable because item 4 restates the
   parameters explicitly.

Serious: none.

The Description's single-mode one-step constant $\frac{j+1-t}{j+1}$ (3.4) is not part of the
statement. I checked it anyway. In the single-mode model the compressed operator is diagonal in
occupation vectors (it commutes with the diagonal torus). Its values are $1$ for $\alpha_1\ge t+1$,
$1-\frac t{j+1}$ for $\alpha_1=t$, and $0$ otherwise. The product over $j$ telescopes to
$\binom kt^{-1}$. Correct.

Verdict: Correct with minor remarks

# 05-referee-s46943

## Referee report: S46943 (fat-point frame gap is not monotone in k)

Referee: independent, 2026-12-07. Proof checked: `README.md#01-agent-frame`, section 3, Proposition 3.5 and the
numerical cross-check after it; numbers from `attacks/auto-S42205-bosonic-frame/README.md#04-numerics`.
Notation of S43540 at $n=1$, $t=d+1$.

### Summary

The statement is proved as written. The spin-$j$ model of $\mathrm{Sym}^k(\mathbb C^2)$, the Gershgorin bound at
$k=t$, the twelve-vector Gram matrix at $k=t+1$ with the Wigner values at $\beta=\pi/2$, the invertibility for
$j\ge6$ (exactly $t\ge11$), the $2\times2$ block and Cauchy interlacing, and the middle inequality all check
by hand. The README numbers ($\lambda_{13,11}=0.8125$, $\lambda_{17,15}=0.875$) are consistent with both sides of
the proof. Remarks below are presentation only.

### Item-by-item checks

**0. Model.** In an orthonormal basis $(s,s^\perp)$ of $\mathbb C^2$ the occupation vector $(k-a,a)$ of
S43540 Lemma 1.1 is the Schwinger state $|j,j-a\rangle_s$, $j=k/2$, up to a phase fixed by the phase of $s^\perp$.
$\Pi_s=\mathbf 1[n_s\ge t]$ is therefore the span of $|j,j-a\rangle_s$, $0\le a\le k-t$. For the six stabilizer
states $|\langle s|s'\rangle|^2=\frac12$ for the four non-antipodal $s'$ and $0$ for the antipode. Correct.

**1. Right inequality ($k=t$).** $\Pi_s=|s^t\rangle\langle s^t|$ ($a=0$ only), so $\Sigma_{t,t-1}=BB^\dagger$ with
$Be_s=s^{\otimes t}$ and $G=B^\dagger B$, $G_{ss'}=\langle s|s'\rangle^t$: unit diagonal, $|G_{ss'}|=2^{-t/2}$ for 4
neighbours, $0$ for the antipode. Gershgorin: every eigenvalue of $G$ is $\ge1-4\cdot2^{-t/2}$, positive for
$t\ge5$. So $G$ is invertible, the nonzero spectrum of $BB^\dagger$ is all of $\mathrm{spec}(G)$, and
$\lambda_{t,t-1}=\lambda_{\min}(G)\ge1-4\cdot2^{-t/2}$. At $t=12$: $\ge0.9375$. Correct.

**2. Left inequality, structure ($k=t+1$, $j=(t+1)/2$).** $k-t=1$, so $\Pi_s$ has orthonormal basis
$|j,j\rangle_s,|j,j-1\rangle_s$. With $B$ the $(t+2)\times12$ matrix of the 12 vectors, $\Sigma=BB^\dagger$ (sum of
the six rank-2 projectors) and $G=B^\dagger B$ is Hermitian with $2\times2$ identity diagonal blocks.
- Same axis: $|j,j\rangle_s\perp|j,j-1\rangle_s$. Correct.
- Antipodal: $s^\perp$ is $-s$ up to phase, so $|j,m\rangle_{-s}\propto|j,-m\rangle_s$, and $\Pi_{-s}$ is spanned by
  $|j,-j\rangle_s,|j,1-j\rangle_s$. Disjoint from $\{j-1,j\}$ iff $1-j<j-1$, i.e. $j>1$; so for $j\ge2$ (indeed
  $j\ge\frac32$) the antipodal blocks vanish. Correct.
- Dimension: $12\le t+2$ iff $t\ge10$, so invertibility of $G$ is not excluded by counting for $t\ge11$.

**3. Neighbour blocks, Wigner values.** Put the $z$-axis along $s$. Any $U\in SU(2)$ with $Us\propto s'$,
$s'$ perpendicular, has Euler form $R_z(\alpha)R_y(\beta)R_z(\gamma)$ with $\beta=\pi/2$ (the image of $\hat z$ has
polar angle $\beta$), and $U^{\otimes k}|j,m\rangle_s\propto|j,m\rangle_{s'}$. Hence
$|\langle j,m|_s\,|j,m'\rangle_{s'}|=|D^j_{mm'}(\alpha,\tfrac\pi2,\gamma)|=|d^j_{mm'}(\tfrac\pi2)|$: the $z$-rotations, and
the phase freedom in $|j,m\rangle_{s'}$, only contribute phases. My own values, with $c=\cos\frac\beta2$, $\sigma=\sin\frac\beta2$:
- $d^j_{jj}=c^{2j}$, at $\pi/2$: $2^{-j}$.
- $d^j_{j,j-1}=-\sqrt{2j}\,c^{2j-1}\sigma$, modulus $\sqrt{2j}\,2^{-(2j-1)/2}2^{-1/2}=\sqrt{2j}\,2^{-j}$; same for $d^j_{j-1,j}$.
- $d^j_{j-1,j-1}=(j\cos\beta-j+1)\,c^{2j-2}=(2jc^2-(2j-1))c^{2j-2}$; checks: $j=1$ gives $\cos\beta$, $j=\frac12$
  gives $c$. At $\pi/2$: $(1-j)2^{1-j}$, modulus $(j-1)2^{1-j}$.
- Cross-check against Section 2 of the same file ($j=2$): squares $\frac1{16},\frac14,\frac14$. Agree.
All three values in the proof are correct.

**4. Gershgorin row sums at $k=t+1$.** Off-diagonal entries of a row come only from the 4 neighbour
axes, 2 basis vectors each (same-axis and antipodal entries are $0$). Row of $|j,j\rangle_s$:
$4(2^{-j}+\sqrt{2j}\,2^{-j})=4(1+\sqrt{2j})2^{-j}$. Row of $|j,j-1\rangle_s$: $4(\sqrt{2j}+2j-2)2^{-j}$. Since
$2j-2\ge1$ for $j\ge\frac32$, the second is the maximum, so the bound $f(j)=4(\sqrt{2j}+2j-2)2^{-j}$ of the proof is
the true maximal row sum. Values: $f(5.5)=49.27/45.25=1.089$ (fails, $t=10$), $f(6)=53.856/64=0.8415$
($t=11$), $f(6.5)=58.42/90.51=0.6455$ ($t=12$). Monotonicity for all real $j\ge6$ (needed for half-integer $j$, i.e.
even $t$): $\frac{d}{dj}\ln f=\frac{2+(2j)^{-1/2}}{\sqrt{2j}+2j-2}-\ln2\le\frac{2.29}{13.46}-0.69<0$. So $t\ge11$ is exactly $j\ge6$,
$\lambda_{\min}(G)\ge1-f(j)>0$, $G$ is invertible, the nonzero spectrum of $\Sigma=BB^\dagger$ is $\mathrm{spec}(G)$ with
multiplicities, and $\lambda_{t+1,t-1}=\lambda_{\min}(G)$. Correct. (Invertibility is genuinely needed: without it
$\lambda_{\min}(G)=0$ and interlacing would not bound the least nonzero eigenvalue.)

**5. The $2\times2$ block and interlacing.** $z$ and $x$ are neighbouring axes, so the principal block of $G$ on
$|j,j-1\rangle_z,|j,j-1\rangle_x$ is $\begin{pmatrix}1&w\\\bar w&1\end{pmatrix}$ with $|w|=|d^j_{j-1,j-1}(\frac\pi2)|=(j-1)2^{1-j}$; yes,
the off-diagonal modulus is exactly this value, whatever phases the bases carry. Eigenvalues $1\pm|w|$.
Cauchy interlacing for the Hermitian $G$: $\lambda_{\min}(G)\le1-(j-1)2^{1-j}$. With $j=(t+1)/2$:
$j-1=\frac{t-1}2$, $2^{1-j}=2^{-(t-1)/2}$, giving $\lambda_{t+1,t-1}\le1-\frac{t-1}2\,2^{-(t-1)/2}$. Correct.

**6. Middle inequality.** $\frac{t-1}22^{-(t-1)/2}>4\cdot2^{-t/2}$ iff $\frac{t-1}2\sqrt2>4$ iff $t-1>4\sqrt2\approx5.657$, i.e.
$t\ge7$. Holds for $t\ge11$. Correct. The chain gives $\lambda_{t+1,t-1}<\lambda_{t,t-1}$ at $d=t-1\ge10$, so the
"in particular" (not non-decreasing in $k$ at fixed $d$) follows. The hypotheses $k>d\ge1$ of S43540 hold
at both $k=t$ and $k=t+1$.

**7. Numbers.** README table row $(n,t,k)=(1,12,13)$: $\lambda_{13,11}=0.8125$. My bounds at $t=12$:
upper $1-5.5\cdot2^{-5.5}=1-0.1215=0.8785$; Gershgorin lower $1-f(6.5)=0.354$; $0.354\le0.8125\le0.8785$.
$\lambda_{12,11}\ge1-4\cdot2^{-6}=0.9375$ is the proved bound of item 1 (the README has no $k=12$ row; the
card says "$\ge$", which is accurate). Row $(1,16,17)$: $\lambda_{17,15}=0.875$ against upper bound
$1-7.5\cdot2^{-7.5}=0.9586$ and lower bound $1-f(8.5)>0$. Further sanity check at $t=12$: $\mathrm{tr}\,G=12=\mathrm{tr}\,\Sigma$
($6\cdot D_1$, Lemma 0.1), and $\mathrm{tr}\,G^2=12+24(1+26+121)2^{-13}=12.434$, so the 12 eigenvalues have mean 1 and
standard deviation $0.19$; an eigenvalue at $1-0.1875$ (multiplicity even, Prop. 1.3(a)) is consistent.

**8. Scope.** The statement claims exactly the three inequalities for $n=1$, every integer $t\ge11$, and the
non-monotonicity consequence. Nothing beyond what is proved; no claim about $n\ge2$ or other $k$.

### Issues

All minor; none affects the statement.
1. "Distinct non-antipodal axes are related by a rotation of angle $\pi/2$": what is used, and true, is that
   any rotation taking one axis to a perpendicular one has Euler angle $\beta=\pi/2$ relative to the source axis,
   so only phases separate its matrix elements from $d^j(\frac\pi2)$; also the $|j,m\rangle_{s'}$ are defined only up
   to phase. Both are harmless because only moduli enter Gershgorin and the $2\times2$ block. Worth one sentence.
2. The proof states the row-sum bound without saying which row attains it; the $|j,j\rangle_s$ row is
   $4(1+\sqrt{2j})2^{-j}$, smaller because $2j-2\ge1$ (item 4).
3. "Decreasing after" $j=6$ should cover half-integer $j$ (even $t$); the derivative bound of item 4 does.
4. Bookkeeping: the card has `uses: [S43540]`; the proposed-card list in `README.md#01-agent-frame` Section 4 says
   "Uses S43541 (Gershgorin form), S42200". The proof does its own Gershgorin, so S43541 is not needed;
   S42200 (definition of $J$, $\Sigma$) could be added to `uses` for consistency with sibling cards, optional.
5. In the numerical cross-check, "$\lambda_{12,11}\ge0.9375$" is the proved Gershgorin bound, not a computed value;
   the card's wording ("$\ge$") already reflects this.

Verdict: Correct with minor remarks

# 06-referee-s46944

## Referee report: S46944 (Clifford isotypic multiplicity barrier for the fat-point frame)

Referee: independent agent, 2026-12-07. Proof checked: `README.md#01-agent-frame`, section 3, Proposition 3.6 and the paragraph after it. Background: S43540.

### Summary

The statement is a counting consequence of the order of the Clifford group, and every step checks. The scalar subgroup is $\mu_8$. The fixed-central-character sum of squared dimensions equals $|G|/|Z_0|$ exactly. The two inequalities are strict for the reason the proof gives. Also $\log_2D_k\ge k(n-\log_2k)$, and the asymptotic lower bound holds for any $C>1$, so a fortiori for $C>2$. The statement claims only lower bounds, all of them proved. The remarks below concern unproved but standard facts in the proof and loose wording in the Description and in the agent file, not the Statement.

### Item-by-item checks

**(1) Scalars in $\mathcal C_n$.** $\mathcal C_n$ is finite (standard). $(HS)^3=e^{i\pi/4}I$ on one qubit, and tensoring with $I$ gives $\omega I_N\in\mathcal C_n$, $\omega=e^{i\pi/4}$, for every $n\ge1$. Conversely, every entry of $H$, $S$ and CNOT lies in $\mathbb Q(\zeta_8)$ because $1/\sqrt2=(\omega+\bar\omega)/2$, so every element of $\mathcal C_n$ has entries in $\mathbb Q(\zeta_8)$. A scalar $\lambda I$ in a finite group has $\lambda$ a root of unity, and the roots of unity in $\mathbb Q(\zeta_8)$ are $\mu_8$. Hence $Z_0=\mathcal C_n\cap U(1)I=\langle\omega I\rangle$, of order exactly 8. It is also the whole centre: $X=HS^2H$ and $Z=S^2$ lie in $\mathcal C_n$, the Paulis span $M_N(\mathbb C)$, so a central element is scalar. The proof asserts $Z_0=\langle\omega I\rangle$ without this argument; it is standard (remark (a)).

**(2) Order.** $\mathcal C_n/Z_0$ is the full projective Clifford group, which is $\mathbb F_2^{2n}$ extended by $\mathrm{Sp}(2n,2)$, so its order is $4^n|\mathrm{Sp}(2n,2)|=4^n\cdot2^{n^2}\prod_{j=1}^n(4^j-1)=2^{n^2+2n}\prod_j(4^j-1)$. Check at $n=1$: $|\langle H,S\rangle|=192=8\cdot24$, and the formula gives $2^3\cdot3=24$. Since $\prod_j(4^j-1)<\prod_j4^j=2^{n^2+n}$, the order is $<2^{2n^2+3n}$, strictly. Correct.

**(3) Fixed central character.** Let $\chi$ be a character of the central subgroup $Z_0$. In $\mathbb C[G]$, $e_\chi=|Z_0|^{-1}\sum_{z}\overline{\chi(z)}z$ is a central idempotent. $\mathbb C[G]e_\chi\cong\mathrm{Ind}_{Z_0}^G\chi$ has dimension $|G|/|Z_0|$. By Schur, each irreducible $\tau$ restricts to $Z_0$ as $d_\tau$ copies of one character $\chi_\tau$, so $\mathbb C[G]e_\chi=\bigoplus_{\chi_\tau=\chi}\tau^{\oplus d_\tau}$ and $\sum_{\chi_\tau=\chi}d_\tau^2=|G|/|Z_0|$, with equality. $\omega I$ acts on $\mathrm{Sym}^k$ by $\omega^k$, so every $\tau$ occurring there has $\chi_\tau(\omega)=\omega^k$. The sum over the $\tau$ that occur is therefore $\le|G|/|Z_0|$, as the card's sketch writes it. Correct.

**(4) Multiplicity bound.** Over the $\tau$ that occur ($m_\tau\ge1$): $D_k=\sum m_\tau d_\tau\le(\max m_\tau)\sum d_\tau\le(\max m_\tau)\sum d_\tau^2\le(\max m_\tau)|G/Z_0|<(\max m_\tau)2^{2n^2+3n}$. The step $d_\tau\le d_\tau^2$ uses only $d_\tau\ge1$. The last inequality is strict because $\max m_\tau\ge1>0$ and the order bound in (2) is strict. Hence $\max m_\tau>D_k2^{-2n^2-3n}$. Correct.

**(5) Commutant.** $U\mapsto U^{\otimes k}|_{\mathrm{Sym}^k}$ is a homomorphism, so $\mathrm{Sym}^k$ is a $\mathcal C_n$-module. Over $\mathbb C$, $\mathrm{End}_G(\bigoplus\tau^{\oplus m_\tau})\cong\bigoplus_\tau M_{m_\tau}(\mathbb C)$ (Schur, $\tau$ pairwise inequivalent), of dimension $\sum m_\tau^2$. Cauchy-Schwarz gives $D_k^2=(\sum m_\tau d_\tau)^2\le\sum m_\tau^2\sum d_\tau^2<\sum m_\tau^2\cdot2^{2n^2+3n}$, strict for the same reason. Correct.

**(6) Size of $D_k$.** $D_k=\binom{N+k-1}k=\frac{N(N+1)\cdots(N+k-1)}{k!}\ge N^k/k!\ge(N/k)^k$, since $k!\le k^k$. So $\log_2D_k\ge k(n-\log_2k)$ for all $k\ge1$; a negative right side is harmless. Correct.

**(7) Asymptotics.** Take $k=\lceil n^C\rceil$, so $\log_2k=C\log_2n+o(1)$. Then $\log_2D_k\ge n^C(n-C\log_2n-o(1))=n^{C+1}(1-o(1))$. So $\log_2\max m_\tau>n^{C+1}(1-o(1))-2n^2-3n=n^{C+1}(1-o(1))$ (this needs only $C>1$), and $\log_2\sum m_\tau^2>2n^{C+1}(1-o(1))-2n^2-3n\ge n^{C+1}(1-o(1))$. The claimed "at least $2^{n^{C+1}(1-o(1))}$" holds, with $o(1)$ depending on $C$. Correct.

**(8) Does the statement claim more than is proved?** No. The Statement has two strict inequalities and a lower bound at $k=\lceil n^C\rceil$, all proved above. The title's "Schur's lemma reduces the fat-point frame only to matrices of size ..." means the largest Schur block $X_\tau$ is $m_\tau\times m_\tau$ with $\max m_\tau$ that large. That follows from the first inequality together with the commutation of $\Sigma_{k,d}$ with $\mathcal C_n$ (Section 1 of the agent file; $U^{\otimes k}\Pi_sU^{\dagger\otimes k}=\Pi_{Us}$, and $\mathcal C_n$ permutes the stabilizer rays). It is an interpretation, not an extra mathematical claim.

### Issues

All minor; none affects the Statement.

(a) The proof asserts $Z_0=\langle e^{i\pi/4}I\rangle$ and $|\mathcal C_n/Z_0|=4^n|\mathrm{Sp}(2n,2)|$ without argument or citation. Both are standard; item (1) gives a short proof of the first. Only $|Z_0|\ge8$ and the projective order are used, and a larger $Z_0$ would only improve the bound.

(b) The order of magnitude is understated, not overstated. $\dim\mathrm{End}$ is in fact $2^{2n^{C+1}(1\pm o(1))}$, using $\sum m_\tau^2\le D_k^2\le2^{2k(n+1)}$. The card says "at least $2^{n^{C+1}(1-o(1))}$", which is true. The agent file's list item 7 says "both are $2^{n^{C+1}(1-o(1))}$". Read as an equality, that is wrong for the commutant, but the card does not repeat it.

(c) The Description says "once $k$ exceeds about $3n$ the blocks $X_\tau$ have exponential size". Only the largest block is shown to be large, and the bound $k(n-\log_2k)-2n^2-3n>0$ already becomes positive for $k\ge(2+\epsilon)n$ with $n$ large. This is wording in the Description, not in the Statement.

(d) The proof's final line uses $D_k\ge N^k/k!\ge(N/k)^k$; the middle step is $k!\le k^k$, which is fine but not stated.

Verdict: Correct with minor remarks
