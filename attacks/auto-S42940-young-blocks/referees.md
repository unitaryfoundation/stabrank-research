# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46300

## Referee report on S46300 (CAP_poly on Young-invariant spans with logarithmic blocks)

Referee: fresh-context agent, 2026-12-04. Proof checked: sections 0-3 of
`attacks/auto-S42940-young-blocks/README.md#01-agent-young`, against the Statement of
`ledger/cards/S46300-...md` and the refereed cards S43700, S43701
(`attacks/auto-S42940-symmetric-capture/README.md`).

### 1. Statement as written

Blocks $L_b\ge\max(300,6\log_2n)$, $H=\prod_bS_{B_b}$, $J_b(s)$ = largest $j$ with a nonzero
spin-$(L_b/2-j)$ component on $B_b$ (= $\max\{j:P^{B_b}_js\ne0\}$ in the proof's notation).
Part 1: $\mathrm{cap}_V(t_n)\le2eF^n\sum_i\prod_b\binom{L_b}{J_b(s_i)}^9\le2eF^n\sum_id_H(s_i)^{352}$.
Part 2: $H$-invariant stabilizer span $W$, $D=\dim W$: $\mathrm{cap}_W(t_n)\le6D^{353}F^n$.
Theorem 3.1 of the proof file adds the hypothesis $n\ge300$; it is implied by the Statement
(every block has at least 300 qubits, so $n\ge L_1\ge300$). So the proof matches the Statement.

### 2. Step-by-step check

**Lemma 0.1 (contraction).** $\Pi_H$ is the orthogonal projector onto $H$-invariant vectors,
$\Pi_Ht_n=t_n$, and $\Pi_HP_Vt_n\in\Pi_HV$ with norm $\le\|P_Vt_n\|$. Cauchy-Schwarz against
$P_{\Pi_HV}t_n$ and division. Correct.

**Lemma 0.2 (Gram floor).** $P_M=EG^{-1}E^*$, $c^*G^{-1}c\le\|c\|^2/\lambda$. Sub-families:
principal submatrices have $\lambda_{\min}\ge\lambda_{\min}(G)$ (Cauchy interlacing). Correct.

**Lemma 0.3 (Schur-Weyl for $H$).** Outer tensor products of irreps of the factors are irreps of
the direct product and pairwise non-isomorphic for distinct $\vec j$; $P_{\vec j}=\prod_bP^{B_b}_{j_b}$
is a product of central idempotents, so it lies in $\mathbb C[H]$. Hence $P_{\vec j}s\in\mathrm{span}(Hs)$,
and $P_{\vec j}\mathrm{span}(Hs)$ is a nonzero invariant subspace of the $\vec j$-isotypic component,
so it contains a copy of $\bigotimes_bS^{(b)}_{j_b}$: $d_H(s)\ge\prod_bf^{(b)}_{j_b}$. Correct. (The cited
"Lemma 3 of S43701's proof file" is Lemma 3 of `attacks/auto-S42940-symmetric-capture/README.md`.)

**Lemma 0.4.** $f_j=\binom Lj\frac{L-2j+1}{L-j+1}$ checked. For $1\le j\le L/3$ the fraction is
$\ge\frac12$ iff $L+1\ge3j$, and $\binom Lj\ge L\ge64$ gives $\binom Lj^{1/6}\ge2$. For
$L/3<j\le L/2$: $j\ge\lceil L/3\rceil$, $\binom Lj\ge\binom L{\lceil L/3\rceil}\ge2^{Lh(1/3)}/(L+1)$
(as $\frac13\le\lceil L/3\rceil/L\le\frac12$), and $0.918L\ge7\log_2(L+1)$ for $L\ge300$
($275.4\ge57.6$). Correct.

**Lemma 1.0.** $S_B^2=\frac{3L}4+\frac{L(L-1)}4-2\Lambda_B=\frac{L(L+2)}4-2\Lambda_B$ and
$(L/2-j)(L/2-j+1)$ give $\Lambda_B=j(L+1-j)/2$ on spin $L/2-j$. Monotone for $j\le(L+1)/2$. Correct.

**Lemma 1.1 (blockwise S43700).** I compared it line by line with Lemma 6 of the README.
Every step uses only (i) $\langle s|\sigma_x\sigma_y|s\rangle\in\{0,\pm1\}$ for the *global* state,
(ii) membership of two-qubit Paulis $\pm\sigma_x\sigma_y$, $x,y\in B$, in the global group $G$,
(iii) commutation of such operators. None of these sees the qubits outside $B$, and the only
input on $s$ is $\langle\Lambda_B\rangle$, an expectation of an operator supported on $B$. The
localisation is valid, for all blocks at once.
- (a) $\langle P_{xy}\rangle=(1-\Sigma_{xy})/4$, $\Sigma\in\{0,1,-1,-3\}$, non-triplet pairs have
  $\langle P\rangle\ge\frac14$, so $N\le4\langle\Lambda_B\rangle\le2J(L+1-J)\le2J(L+1)$. Correct.
  But "$\Sigma=1$ forces *exactly one* $\langle\sigma\sigma\rangle=+1$" is false: the Bell state
  $(|00\rangle+|11\rangle)/\sqrt2$ has $\langle XX\rangle=\langle ZZ\rangle=+1$, $\langle YY\rangle=-1$,
  $\Sigma=1$. With all three correlators nonzero and signs $(\varepsilon_X,\varepsilon_Y,-\varepsilon_X\varepsilon_Y)$,
  $\Sigma=1$ in three of the four sign patterns, each with two $+1$'s. Only "at least one" is
  needed and true (R1). I also checked the converse used in (d): a pair has some $+\sigma\sigma\in G$
  iff it is triplet (the only all-nonzero pattern with no $+1$ is $(-1,-1,-1)$, $\Sigma=-3$).
- (b) Two triplet operators at $y$ with distinct partners overlap only at $y$ and commute, so the
  Paulis at $y$ agree. Applied to *every* $\sigma$ with $+\sigma_y\sigma_c\in G$, this also rules out
  two-coloured pairs at a point with two triplet partners, so the colour is well defined despite R1.
- (c) $|B\setminus H_0|\cdot L/4<2N$ gives $|B\setminus H_0|\le8N/L\le16J(L+1)/L\le(L+1)/4$ (uses
  $J\le L/64$). Common triplet partners of $y,y'\in H_0$ outside $\{y,y'\}$:
  $\ge2(\frac34L-2)-(L-2)=\frac L2-2\ge1$. Colours agree, products of $+$ elements of the form
  $\sigma_u\sigma_v$ (one $\sigma$) carry no phase. $|B'|\ge|H_0|\ge(3L-1)/4$. Correct.
- (d) For $y\in B\setminus B'$, $a\in B'$, a triplet pair $(a,y)$ would put $y$ in $B'$ (the
  partner $h\in H_0$ satisfies $h\ne y$ since $h\in B'$). So $D_y\ge|B'|$, $r|B'|\le2N\le4J(L+1)$,
  $r\le16J(L+1)/(3L-1)\le8J$ for $L\ge3$. **The bound $r\le8J$ is correct.**
- (e) $s$ is a $+1$ eigenvector of each $\sigma_a\sigma_{a'}$, $a,a'\in B'$, hence lies in
  $\mathrm{span}\{|0_\sigma\rangle^{\otimes B'},|1_\sigma\rangle^{\otimes B'}\}\otimes\mathcal H_{\rm rest}\subseteq\mathrm{Sym}(B')\otimes\mathcal H_{\rm rest}$;
  coupling spin $|B'|/2$ with $r$ spin-$\frac12$'s gives block spin $\ge(|B'|-r)/2=L/2-r$.
  **$J_B(s)\le r$ is correct.**
The displayed simultaneous form after Lemma 1.1 is correct: all the operators lie in one $G$.

**Lemma 1.2 (mean vs max).** For real $J\in[0,J_0)$, $J_0=\min(J^*/8,L/64)$, the hypothesis of
Lemma 1.1 would give $J^*\le r\le8J<J^*$; so $\langle\Lambda_B\rangle>J(L+1-J)/2$ on $[0,J_0)$ and,
by continuity, $\ge J_0(L+1-J_0)/2$. With $\langle\Lambda_B\rangle\le\frac{L+1}2\mathbb E[j]$ (Lemma 1.0):
$\mathbb E[j]\ge J_0(1-J_0/(L+1))\ge\frac{63}{64}J_0$ since $J_0\le L/64$. $J^*\le L/2$ gives
$L/64\ge J^*/32$, so $\mathbb E[j]\ge\frac{63}{2048}J^*$. Correct.

**Lemma 1.3 (simultaneous defects).** $p(\vec j)=\|P_{\vec j}s\|^2$ is a probability distribution
(commuting orthogonal resolutions of the identity), and its $b$-marginal is $\|P^{B_b}_js\|^2$.
- Concavity: $g_L(j+1)-g_L(j)=\log_2\frac{L-j}{j+1}$ is decreasing in $j$, so $g_L$ is (discretely)
  concave on all of $\{0,\dots,L\}$, in particular on $\{0,\dots,\lfloor L/2\rfloor\}$, with $g_L(0)=0$.
  Hence $g_L(j)/j$ (the mean of the first $j$ increments) is non-increasing and
  $g(j)\ge\frac j{J^*}g(J^*)$ for $1\le j\le J^*$. **Yes, concave with $g(0)=0$.**
- Support: every $j$ with $p_b(j)>0$ satisfies $j\le J_b(s)$, by the definition of $J_b(s)$ as
  the largest such $j$. **Yes.**
- Then $\mathbb Eg(j_b)\ge\frac{g(J^*_b)}{J^*_b}\mathbb E[j_b]\ge\frac{63}{2048}g(J^*_b)$ (trivial for
  $J^*_b=0$). Averaging gives a $\vec j$ with $p(\vec j)>0$, i.e. $P_{\vec j}s\ne0$, and
  $\sum_bg(j_b)\ge\frac{63}{2048}\sum_bg(J_b(s))$.
- Schur-Weyl (Lemma 0.3) at this $\vec j$: $d_H(s)\ge\prod_bf_{j_b}$; Lemma 0.4 applies since
  $j_b\le\lfloor L_b/2\rfloor$ and $L_b\ge300$. So $\log_2d_H\ge\frac56\sum g(j_b)$, and
  $\frac65\cdot\frac{2048}{63}=\frac{12288}{315}=39.0095\le39.1$. Correct.

**Section 2 set-up.** Good: $J_b(s_i)\le L_b/160\le L_b/64$, so Lemma 1.0 supplies the hypothesis
of Lemma 1.1 with $J=J_b(s_i)\le(L+1)/2$; $J_b(s_i)\le r^{(i)}_b\le8J_b(s_i)\le L_b/20$, and
$r=0\iff J=0$. Correct.

**Lemma 2.1 (cover).** In the $\sigma^{(i)}_b$ basis, $s_i$'s support strings are constant on every
good $B'_b$ simultaneously, so their weight on good $B_b$ lies in $S(r^{(i)}_b)$; $\Pi_H=\bigotimes_b\Pi^{(b)}_{\rm sym}$
maps a product string to a tensor product of Dicke states. Correct.

**Lemma 2.2 (Gram floor).**
- Same basis: Dicke states of distinct weights in one basis are orthonormal ($S(r_b)$ has
  $2(r_b+1)$ distinct weights since $r_b\le L_b/20$). Correct.
- Cross basis: product eigenbases of $X,Y,Z$ are mutually unbiased, $|\langle x_\sigma|y_\tau\rangle|=2^{-L/2}$,
  so $|\langle D^\sigma_w|D^\tau_{w'}\rangle|\le2^{-L/2}\sqrt{\binom Lw\binom L{w'}}\le2^{-L/2}\binom L{r_b}$ for
  $w,w'\in S(r_b)$ ($r_b\le L/2$). Correct.
- Row count: the two other bases times $2(r_b+1)$ weights $=4(r_b+1)$. Gershgorin. Correct.
- $\epsilon_b\le2^{-0.18L}$: $h(0.05)=0.2864$, $4(L/20+1)\le2^{0.0336L}$ for $L\ge300$
  ($64\le2^{10.08}$, ratio increasing), $0.5-0.2864-0.0336=0.18$. Correct.
- $G(\mathcal E_b)=G(\mathcal D_b)\oplus I$ (the $\mathcal O_b$ are orthonormal and orthogonal to $\mathcal D_b$),
  $G(\mathcal E)=\bigotimes_bG(\mathcal E_b)$ since inner products of product vectors factor; eigenvalues
  of a Kronecker product of positive definite matrices are products. Correct. A block with no
  good $i$ has $\mathcal E_b$ an orthonormal basis and floor $1$ (set $\epsilon_b=0$; R3).
- Sub-families keep the floor: by Lemma 0.2 (principal submatrix). Correct.

**Theorem 3.1.**
- Cover: $\Pi_HV=\mathrm{span}\{\Pi_Hs_i\}\subseteq\sum_iX^{(i)}$; $\mathcal D^{(i)}_b=\{D^{\sigma^{(i)}_b}_w:w\in S(r^{(i)}_b)\}\subseteq\mathcal D_b$
  because $r^{(i)}_b\le r_b$; so $X^{(i)}=\mathrm{span}\,\mathcal E^{(i)}$ with $\mathcal E^{(i)}$ a product
  sub-family of $\mathcal E$, and $\mathcal K=\bigcup_i\mathcal E^{(i)}$ is a sub-family (union of index
  sets). $\mathrm{cap}_V\le\mathrm{cap}_{\Pi_HV}\le\mathrm{cap}_{\mathrm{span}\mathcal K}$ (nested subspaces). Correct.
- Union bound: the sum over $\mathcal K$ of nonnegative terms is at most the sum over $i$ of the
  sums over $\mathcal E^{(i)}$. Correct. Factorisation over blocks: correct.
- Dicke overlaps: $p\in\{\frac12,F,1-F\}$ for $Z,X,Y$ (checked $|\langle\pm i|T\rangle|^2\in\{F,1-F\}$);
  all weight-$w$ strings have the same amplitude, so $|\langle D^\sigma_w|t_L\rangle|^2=\binom Lwp^{L-w}(1-p)^w\le\binom LwF^L$. Correct.
- *Defect 0.* $\phi=F^{-L}(p^L+(1-p)^L)$: $1+\rho^L$ ($X,Y$; $\rho\approx0.1716$) or $2(2F)^{-L}$
  ($Z$; $(2F)^{-1}\approx0.586$). Both $\le1+2\cdot0.6^L$. Correct.
- *Good, $J^*\ge1$.* $\phi\le2(r+1)\binom Lr$; $r\le8J^*\le L/20$ so $\binom Lr\le\binom L{8J^*}\le(eL/8J^*)^{8J^*}\le(L/J^*)^{8J^*}\le\binom L{J^*}^8$;
  $2(r+1)\le16J^*+2\le18J^*\le\binom L{J^*}$ ($J^*=1$: $18\le L$; $J^*\ge2$: $(L/J^*)^{J^*}\ge160^{J^*}$).
  So $\phi\le\binom L{J^*}^9$. Correct.
- *Bad, $J^*>L/160$.* $\sum_{\mathcal D_b}\le3$ (three orthonormal families), $\|P_{\mathcal O_b}t\|^2\le1$, so
  $\phi\le4F^{-L}$. $k_0=\lceil L/160\rceil\le J^*\le L/2$, $\binom L{J^*}\ge(L/k_0)^{k_0}$,
  $L/k_0\ge160L/(L+160)\ge104.3$, so $\log_2\binom L{J^*}\ge\frac{\log_2104}{160}L=0.041878L$.
  The intermediate arithmetic is off: $\log_2(1/F)=0.228447$, not $0.2284$, and then
  $2+0.228447L\le0.2351L$ needs $L\ge300.7$ (at $L=300$: $70.534>70.53$); also $0.0419$ rounds
  $0.041878$ up. The conclusion survives with room: $6\cdot0.041878L=0.2513L\ge2+0.2285L$ for
  $L\ge88$. So $\phi\le\binom L{J^*}^6\le\binom L{J^*}^9$. Arithmetic fix only (R2).
- Product: every block contributes $\le(1+2\cdot0.6^{L_b})\binom{L_b}{J_b(s_i)}^9$ (factor $\ge1$ and
  $\binom{\cdot}{\cdot}\ge1$ in each case). $0.6^{6\log_2n}=n^{6\log_20.6}=n^{-4.42}$, $m\le n/300$, so
  $\prod_b(1+2\cdot0.6^{L_b})\le\exp(2n^{-3.42})\le e$. Correct for all $n\ge300$ (indeed all $n\ge2$).
- $\lambda$: $\sum_b\epsilon_b\le\frac n{300}\min(2^{-54},n^{-1.08})\le2^{-4}$ in both ranges
  ($n\le2^{50}$; $n>2^{50}\Rightarrow n^{-0.08}<2^{-4}$), and $\prod(1-\epsilon_b)\ge1-\sum\epsilon_b\ge\frac{15}{16}\ge\frac12$.
  Holds for all $n$ (the floor only uses $L_b\ge\max(300,6\log_2n)$). Correct.
- Constants: $\lambda^{-1}\cdot e\le2e$; first inequality proved. Second: Lemma 1.3 gives
  $\prod_b\binom{L_b}{J_b(s_i)}^9\le d_H(s_i)^{351.9}\le d_H(s_i)^{352}$ ($d_H\ge1$). Correct.

**Corollary 3.2.** Choose a basis $s_1,\dots,s_D$ of $W$ among its stabilizer spanning states;
$\mathrm{span}(Hs_i)\subseteq W$ by invariance, so $d_H(s_i)\le D$; part 1 with $k=D$ gives
$2eD\cdot D^{352}F^n=2eD^{353}F^n\le6D^{353}F^n$ ($2e\approx5.44$). Correct.

**Card text outside the Statement.** The Description matches the proof (bad block "at most
$4\le\binom LJ^6F^L$" is the overlap sum before dividing by $F^L$; fine). Proposition 4.1 (Limits)
is not part of the Statement and was only skimmed; nothing in it is used by the proof.

### 3. Required fixes

- **R1 (wording).** Lemma 1.1(a): "$\Sigma=1$ forces exactly one $\langle\sigma\sigma\rangle=+1$" is false
  (Bell state: $XX=ZZ=+1$, $YY=-1$). Replace "exactly one" by "at least one", as in S43700's
  Lemma 6(2). Step (b) already shows the colour is unique at points with two triplet partners,
  so nothing downstream changes.
- **R2 (arithmetic only).** Theorem 3.1, bad block: $\log_2(1/F)=0.22845$; the chain
  "$2+0.2284L\le0.2351L\le5.62\cdot0.0419L$" fails by $0.004$ at $L=300$ with the true constant,
  and $0.0419$ rounds $\log_2(104)/160=0.041878$ upward. Replace by
  $\log_2(4F^{-L})=2+0.22845L\le0.2513L\le6\cdot0.041878L\le6\log_2\binom L{J^*}$ (valid for $L\ge88$).
- **R3 (wording).** Lemma 2.2 / per-block system: say $\epsilon_b:=0$ for a block on which no $s_i$
  is good ($\mathcal D_b=\emptyset$, $\mathcal E_b$ orthonormal). Theorem 3.1's "$n\ge300$" can be
  dropped or noted as implied by $L_b\ge300$, to match the card's Statement.
- **R4 (wording).** Lemma 0.3 cites "Lemma 3 of S43701's proof file": name the file
  (`attacks/auto-S42940-symmetric-capture/README.md`, Lemma 3).

No mathematical gap. Every constant in the Statement ($\max(300,6\log_2n)$, $2e$, $9$, $352$,
$6$, $353$) is justified.

### 4. Summary

The localisation of S43700 to one block of a globally entangled stabilizer state is valid
(all inputs are global correlators and two-qubit elements of the global group supported in the
block), with $r\le8J$ and $J_B(s)\le r$. The mean-versus-maximum Lemma 1.2, the concavity step of
Lemma 1.3 (concave with $g(0)=0$; support bounded by $J_b(s)$), Lemma 0.4 and the Schur-Weyl bound
$d_H(s)\ge\prod_bf_{j_b}$ are correct. The Gram floor (orthonormality, cross-basis bound, row
count $4(r_b+1)$, $\epsilon\le2^{-0.18L}$, Kronecker product, sub-families), the cover, the union
bound, the three block cases, $\prod_b(1+2\cdot0.6^{L_b})\le e$ and $\lambda\ge\frac12$ all check.
Corollary 3.2 follows. Fixes R1-R4 are wording or arithmetic only.

Verdict: Correct
