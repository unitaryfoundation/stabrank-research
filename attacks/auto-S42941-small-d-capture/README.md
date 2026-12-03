# auto-S42941-small-d-capture

## Claim

[[S42941]] (Conj CAP_16: a $d$-dimensional stabilizer span captures at most $Ad^{16}F^n$ of $T^{\otimes n}$), priority normal, no attempts recorded. Agent C, run 27, 2026-12-02. Reserved ids: S43900-S43939, given up after PR 125 used S43900-S43901 on main; now S44060-S44099.

Goal mechanism: CAP_16 $\Rightarrow$ CAP_poly ([[S42945]], refereed) $\Rightarrow$ TE ([[S42943]], refereed) $\Rightarrow$ [[S41800]] ([[S41584]], refereed). CAP_poly also gives exponential approximate rank $\chi_\delta(T^{\otimes m})\ge(1-\delta^2)^{1/a^*}2^{\beta m/a^*}$.

## Method

Two capture bounds are available, and each fails on a different kind of span.

- **Code capture.** If $W$ lies in a stabilizer code of dimension $2^D$, then $\|P_WT^{\otimes n}\|^2\le F^{n-D}$ ([[S4550]]; the deprecated [[S42040]] stated the same bound). This gives CAP_16 on $W$ when $D\le16\log_\xi d\approx70\log_2d$, where $\xi=1/F$.
- **Far-cluster bound.** For clusters whose codes are pairwise far, capture is at most the sum of the cluster captures divided by $\lambda_{\min}$ of the code-overlap matrix ([[S42860]], [[S42861]]).

The plan is to cluster the terms of $W$ hierarchically at geometrically growing distance scales, and to find what obstructs a polynomial bound.

Expected obstruction: *chains*, where consecutive states are close but the whole list spans a large code. The compressed chain [[S40641]] is one. Test whether chains always admit a well-conditioned stabilizer basis inside their span, as [[S40641]] does through the basis $\psi_k$ of `attacks/auto-S39565-dual-witness`.

## Log

- 2026-12-02 run 27: claimed; draft PR 127 opened (the `gh` call reported a connection reset, but the PR exists).
- 2026-12-03 run 28: merged main. PR 123 is now on main, so IN-SPAN [[S43822]] and [[S43823]] can be cited. Plan changed after reading the merge-bound attempt on [[S41673]]: hierarchical clustering at distance scales is the merge bound, which stalled at $2^{O(d\log d)}$. New route: the *syndrome split* (section 01).
  - Projecting a span onto the syndrome spaces of an abelian Pauli group loses no capture: $\mathrm{cap}_W\le\sum_\sigma\mathrm{cap}_{P_\sigma W}$.
  - A polynomial bound therefore follows as soon as every span has either a cheap certificate (a frame or a small code hull) or a split with $\sum_\sigma(\dim P_\sigma W)^C\le d^C$.
  - For one Pauli, the split condition says both eigenspaces meet $W$ in dimension at least $(1-2^{-1/C})d$, which is $0.0424\,d$ at $C=16$.
  - This gives Conjecture SYN_16 ([[S44060]], named THP while being drafted) and the reduction SYN_C $\Rightarrow f^*(d)\le d^C$ ([[S44061]]). IN-SPAN implies SYN.
  - The first build marked the reduction tainted, because the code bound [[S42040]] is deprecated. It now cites [[S4550]].
  - A fresh-context referee found the reduction Correct (02, written when its id was S43901); its optional fixes are applied.
  - Merging main brought an id collision: PR 125 used S43900-S43901. The two cards were renumbered S44060 (SYN_16) and S44061 (reduction), with no other change. Section 03 records which spans have certificates. Next: mark the PR ready. Further work on SYN_16 should be a new claim.

# 01-syndrome-split

## 01 Syndrome splits and capture certificates

### Notation

- $v=|T\rangle^{\otimes n}$, $F=\cos^2\frac\pi8$, $\xi=1/F$.
- $f^*(d)$ is as in [[S42940]]. It is finite and nondecreasing ([[S42942]](1),(2)).
- A *stabilizer span* is a subspace spanned by stabilizer states.
- For a signed abelian Pauli group $A$ of rank $r$ with $-I\notin A$ and generators $a_1,\dots,a_r$, and for $\sigma\in\{\pm1\}^r$, let $P_\sigma=\prod_j\frac{I+\sigma_ja_j}2$. The $2^r$ projectors $P_\sigma$ are orthogonal and sum to $I$. Since $-I\notin A$, every element of $A$ is Hermitian (a Pauli with phase $\pm i$ squares to $-I$), so each factor is a projector. Dependent generators are allowed; some $P_\sigma$ then vanish, at no cost.

**Definition (certificate).** Let $W$ be a stabilizer span of dimension $d$ and $C\ge1$. A *$C$-certificate* for $W$ is one of the following.
- (a) *Frame.* A list $B$ of unit stabilizer states, each in $W$, spanning $W$, with $|B|/\lambda^+(G_B)\le d^C$. Here $\lambda^+$ is the least nonzero eigenvalue of the Gram matrix $G_B$.
- (b) *Hull.* A stabilizer code of dimension $2^D$ containing $W$, with $\xi^D\le d^C$.
- (c) *Split.* A group $A$ as above such that $\dim P_\sigma W<d$ for every $\sigma$, and $\sum_\sigma(\dim P_\sigma W)^C\le d^C$.

**Conjecture SYN_C ([[S44060]] at $C=16$).** There is $d_0$ such that every stabilizer span of dimension $d\ge d_0$, on any number of qubits, has a $C$-certificate.

### Lemma 1 (syndrome images)

Let $W$ be a stabilizer span and $A$ a group as above. Then:
1. each $P_\sigma W$ is a stabilizer span;
2. $W\subseteq\bigoplus_\sigma P_\sigma W$, and the sum is orthogonal;
3. for every vector $u$, $\|P_Wu\|^2\le\sum_\sigma\|P_{P_\sigma W}u\|^2$.

*Proof.*
1. $P_\sigma=P_{H_\sigma}$ is the code projector of the signed group $H_\sigma=\langle\sigma_1a_1,\dots,\sigma_ra_r\rangle$. If $-I\in H_\sigma$, then $P_\sigma=0$. For a stabilizer state $s$, $P_\sigma s$ is $0$ or a nonzero multiple of a stabilizer state, because a product of Pauli projections is a Clifford times one code projector ([[S4554]](1)). Equivalently, apply the one-Pauli measurement rule once per generator. So if $W$ is spanned by stabilizer states $s_i$, then $P_\sigma W$ is spanned by the nonzero vectors $P_\sigma s_i$.
2. The ranges of the $P_\sigma$ are pairwise orthogonal, $P_\sigma W\subseteq\mathrm{range}\,P_\sigma$, and $w=\sum_\sigma P_\sigma w$ for every $w$.
3. Write $U=\bigoplus_\sigma P_\sigma W$. Then $W\subseteq U$ gives $P_W\preceq P_U=\sum_\sigma P_{P_\sigma W}$. $\square$

### Lemma 2 (frame and hull bounds; NORM-BASED)

Let $W$ be a stabilizer span of dimension $d$ with a $C$-certificate of type (a) or (b). Then $\|P_Wv\|^2\le d^CF^n$.

*Proof.*
- (a) Let $S:\mathbb C^B\to W$ be the synthesis map. Then $SS^*$ and $G_B=S^*S$ have the same nonzero eigenvalues, and $\mathrm{range}\,SS^*=W$, so $\|S^*w\|^2\ge\lambda^+\|w\|^2$ for $w\in W$. Take $w=P_Wv$. Since $b\in W$, $\langle b,w\rangle=\langle b,v\rangle$ for every $b\in B$. Hence $\lambda^+\|P_Wv\|^2\le\sum_{b\in B}|\langle b,v\rangle|^2\le|B|F^n$. The last step uses $|\langle b,v\rangle|^2=\|P_{H_b}v\|^2\le F^n$, which is [[S4550]] for the stabilizer group $H_b$ of $b$, of rank $n$.
- (b) The code $\mathcal C$ is the code space of a signed group of rank $\ell=n-D$, so $\|P_Wv\|^2\le\|P_{\mathcal C}v\|^2\le F^{n-D}=\xi^DF^n$ by [[S4550]]. (The deprecated [[S42040]] stated the same bound.) $\square$

### Theorem 3 ([[S44061]], drafted as S43901)

1. If SYN_C holds, then $f^*(d)\le d^C$ for every $d\ge1$.
2. If IN-SPAN ([[S43822]]) holds with constants $A,C'$, then SYN_C holds for every $C>C'+1$.
3. Hence SYN_16 implies CAP_16 ([[S42941]]), and IN-SPAN with $C'<15$ implies CAP_16.

*Proof of (1).* Let $A_0=\max(1,\max_{d<d_0}f^*(d))$, which is finite by [[S42942]](1). We show $f^*(d)\le A_0d^C$ by strong induction on $d$.
- For $d<d_0$ this holds by the choice of $A_0$.
- Let $d\ge d_0$, let $W$ be a $d$-dimensional stabilizer span on $n$ qubits, and take a $C$-certificate.
  - Types (a) and (b) give $\|P_Wv\|^2\le d^CF^n\le A_0d^CF^n$ by Lemma 2.
  - For type (c), put $x_\sigma=\dim P_\sigma W<d$. By Lemma 1, $\|P_Wv\|^2\le\sum_\sigma\|P_{P_\sigma W}v\|^2$. Each $P_\sigma W$ is a stabilizer span of dimension $x_\sigma$, so its term is $0$ if $x_\sigma=0$, and otherwise at most $f^*(x_\sigma)F^n\le A_0x_\sigma^CF^n$. For $1\le x_\sigma<d_0$ this follows from $f^*(x_\sigma)\le A_0\le A_0x_\sigma^C$; for $d_0\le x_\sigma<d$ it is the induction hypothesis. The sum is at most $A_0F^n\sum_\sigma x_\sigma^C\le A_0d^CF^n$.
- Taking the supremum over $n$ and $W$ gives $f^*(d)\le A_0d^C$.

Then [[S42942]](4) removes the constant: $f^*(d)\le d^C$.

*Proof of (2).* $W$ is spanned by $k=d$ stabilizer states, since a basis can be extracted from any spanning set. IN-SPAN with $k=d$ gives a basis $B\subseteq W$ of $d$ unit stabilizer states with $\lambda_{\min}(G_B)\ge A^{-1}d^{-C'}$. Then $|B|/\lambda^+\le Ad^{C'+1}\le d^C$ once $d\ge d_0:=\lceil A^{1/(C-C'-1)}\rceil$, which is certificate (a).

*Proof of (3).* At $C=16$, (1) gives $f^*(d)\le d^{16}$, which is [[S42941]] with $A=1$. For the second claim, apply (2) with $C=16>C'+1$. $\square$

### Remarks

1. **One Pauli.** For $A=\langle g\rangle$, put $x_\pm=\dim P_\pm W=d-\dim(W\cap E_\mp(g))$, where $E_\pm(g)$ are the eigenspaces of $g$. If $\dim(W\cap E_\pm(g))\ge\alpha d$ for both signs, with $\alpha=1-2^{-1/C}$, then $x_\pm\le2^{-1/C}d$ and $x_+^C+x_-^C\le d^C$. At $C=16$, $\alpha=0.0424$: a *two-sided heavy Pauli* is a split certificate.
2. **Invariant spans.** If $gW=W$, then $W=(W\cap E_+)\oplus(W\cap E_-)$ and the split costs nothing: $x_++x_-=d$. If the span is not invariant, the terms that are not eigenstates of $g$ are counted in both halves. This duplication is the only loss.
3. **SYN_C against IN-SPAN.** SYN_C is weaker than IN-SPAN at matching degree (Theorem 3(2)). It also admits spans with no good frame, provided they have a hull of dimension $2^{O(\log d)}$ or a balanced split.

# 03-which-spans-certify

## 03 Which spans have certificates

Notes from run 28. Nothing here is carded.

**Spans covered by the ledger.**
- *Pairwise far lists.* If every non-orthogonal pair is at distance at least $2\log_2(d-1)+3.35$, Gershgorin gives $\lambda_{\min}\ge1-\theta$, hence a frame certificate ([[S42863]]).
  - Random phases help further. A Gram matrix whose off-diagonal entries have modulus $d^{-c/2}$ and random signs has spectral norm about $d^{(1-c)/2}$ off the diagonal. So a frame certificate is likely for $c>1$, not only for $c>2$.
- *Small hull.* Lists in a code of dimension $2^D$ with $D\le16\log_\xi d\approx70\log_2d$ are certified by (b).
- *Compressed chain* [[S40641]] and the $\Phi^+$ list [[S43740]]: well-conditioned frames inside the span ([[S42820]], and the bases recorded with [[S43740]]).
- *Block-product spans:* orthonormal Pauli-split frames ([[S43860]]).
- *Spans of permutation orbits:* CAP holds with exponent 9 ([[S43701]]). That proof does not go through a certificate.

**Pauli-invariant spans.** If $W$ is invariant under a group of Paulis, the syndrome split costs nothing. In particular, if $W=\mathbb C^2_j\otimes W'$, then
$$\mathrm{cap}_W(T^{\otimes n})=\mathrm{cap}_{W'}(T^{\otimes(n-1)})\le f^*(d/2)\,\xi F^n,$$
and $\xi<2$. Whenever $W$ contains a stabilizer pair at distance 1, it contains both eigenstates of the distinguishing Pauli. That is a two-sided split, but of weight 1 only, not $\alpha d$.

**Where SYN_16 is untested.** Spans whose given lists are exponentially ill-conditioned and have no small hull. To fail SYN_16, a span must have no well-conditioned frame inside it, *and* no Pauli $g$ with $\dim(W\cap E_\pm(g))\ge0.0424\,d$ for both signs, and no abelian refinement of such a split.

No such span is known. The ill-conditioned spans in the ledger are all certified by frames. A counterexample to SYN_16 would in particular be a counterexample to IN-SPAN ([[S43822]]) at degree below 15.

**Next.** Look for a proof of the two-sided split for spans that fail the frame test. If a near-dependency $\sum_iz_is_i\approx0$ is spread over many terms, does it force a Pauli that is two-sided heavy on $W$? The crossing near-null vectors of [[S43820]] are the natural starting point.
