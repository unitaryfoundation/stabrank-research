# Referee report: S46942 (chain transfer for the fat-point frame)

Referee: fresh and independent, 2026-12-07. Checked: the `## Statement` of
`ledger/cards/S46942-chain-transfer-for-the-fat-point-frame.md` against
`attacks/auto-S42205-clifford-isotypic/01-agent-frame.md`, Lemma 0.1 and section 3 (Prop. 3.1,
Cor. 3.2, Rem. 3.3, 3.4), with the background cards S43540, S43542, S42205 and S42200.

## Summary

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

## Item-by-item checks

### (1) Operator inequality, compression, ranges, $\lambda_{k,d}\ge\lambda_{k',d}\kappa(k'\to k)$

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

### (2) Supermultiplicativity of $\kappa$

By (1) with $(k',k)=(k_1,k_2)$, the operator $P_{k_2}(P_{J_{k_1}}\otimes I)P_{k_2}$ has range
$J_{k_2,d}$ and least nonzero eigenvalue $\kappa_{12}$, so it is $\ge\kappa_{12}P_{J_{k_2}}$.
Tensor with $I^{\otimes(k_3-k_2)}$ and compress by $P_{k_3}$, using
$P_{k_3}(P_{k_2}\otimes I)=P_{k_3}$. This gives
$P_{k_3}(P_{J_{k_1}}\otimes I)P_{k_3}\ge\kappa_{12}P_{k_3}(P_{J_{k_2}}\otimes I)P_{k_3}$.
By (1), both sides have range $J_{k_3,d}$. Minimising over unit $u\in J_{k_3,d}$ gives
$\kappa_{13}\ge\kappa_{12}\kappa_{23}$. Correct.

### (3) Full $J$ propagates upward; monotonicity

If $J_{k',d}=\mathrm{Sym}^{k'}$, then $P_{J_{k',d}}=P_{k'}$ as an operator on
$(\mathbb C^N)^{\otimes k'}$. So $C'=P_k(P_{k'}\otimes I)P_k=P_k$. Its range is $\mathrm{Sym}^k$,
which equals $J_{k,d}$ by (1), and its only nonzero eigenvalue is $1$, so $\kappa=1$. Then (1)
gives $\lambda_{k,d}\ge\lambda_{k',d}$. Correct. The contrapositive (a proper $J_{k,d}$ forces
every $J_{k',d}$ with $t\le k'\le k$ to be proper) is what item 4 uses.

### (4) Least eigenvalue versus mean; $D_{k-t}/D_k$; asymptotic barrier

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

## Issues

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
