# Line 28: referee of line 14 (pure-case adversary)

Status: DONE. All six cards' Statements check, and no counterexample was found. Fixes are needed outside the Statements: S33250's `uses` lists the open question S32940; the pairing Remark ("worth exactly two product terms") is wrong as worded; the direction of "over-coverage" is reversed in S33255 and in Section 3; the "no repair" paragraph after Proposition 5 is unproved. Corrected pairing statement proved and carded (S33480).

Object: `14-pure-case-adversary.md`, cards `cards-14/` S33250–S33255. Fix cards: S33480–S33499 in `cards-28/`.

## 0 Inputs read

`00-brief.md`, `00-brief-wave2b.md`; `14-pure-case-adversary.md` (all); `cards-14/` S33250–S33255 (all); `01-lambda3-entangled.md` (all: Lemma 1, Lemma 2, Theorem A, Lemma 3/anatomy, Lemma 4); `06-referee-01.md` Sections 1.7–1.11, 2, 3, 5; `cards-06/S32940`; `04-adversary.md` (all); `08-referee-04.md` (verdicts on Props 2, 3, Cor 4, by grep); `10-reduction-and-pure-case.md` Section 2.5 and its open list (overlap check only); ledger cards S0317, S0319, S0321, S0326, S0350, `ledger/README.md` (effective status rules), `ledger/TEMPLATE.md`; `attacks/dicke-program/proofs/separability_3b/REPORT.md` Section 4.3 (by grep, for the $(3,4)$ list).

Notation as in line 14: $L=\{1,2,3\}$, $P=\{e_1,e_2,e_3,h\}$, $h=111$, $\mathcal O=\operatorname{span}P$, $\Omega=\frac12\sum_{x\in P}|x\rangle|x\rangle$, $B=\lceil b/2\rceil$, $e=|T|-B$. A pure term is a term of $\mathcal D(3,b)$ ([[S0326]]) of Schmidt rank $4$ across $L\mid R$. All checks below are by hand; no code.

## 1 S33252: the four-term identity, pi(3)=4, pi(b) bound

### 1.1 The four terms, written out

$R=\{4,5,6\}$, $f_1=100$, $f_2=010$, $f_3=001$, $f_B=111$; $\sigma=(123)$, so $\sigma:1\mapsto2\mapsto3\mapsto1$ and $\sigma^2:1\mapsto3,2\mapsto1,3\mapsto2$. With $t_\varpi=\sum_{x\in P}|x\rangle|\varpi(x)\rangle$:

| term | $e_1$ | $e_2$ | $e_3$ | $h$ |
|---|---|---|---|---|
| $t_{\rm id}$ | $+f_1$ | $+f_2$ | $+f_3$ | $+f_B$ |
| $t_\sigma$ | $+f_2$ | $+f_3$ | $+f_1$ | $+f_B$ |
| $t_{\sigma^2}$ | $+f_3$ | $+f_1$ | $+f_2$ | $+f_B$ |
| $t^-_{\rm id}$ | $+f_1$ | $+f_2$ | $+f_3$ | $-f_B$ |

(entry: the unique $R$-string paired with that $L$-string, with its amplitude). So $t^-_{\rm id}=(CZ_{23}\otimes\mathbb 1)\,t_{\rm id}$: on $P$, $x_2x_3=1$ only at $h$.

**Entry by entry.** The basis vectors that occur are $|e_k\rangle|f_j\rangle$ ($9$) and $|h\rangle|f_B\rangle$.
- $(e_k,f_k)$: only $t_{\rm id}$ and $t^-_{\rm id}$ contain it; $-\frac12\cdot1+\frac32\cdot1=1$.
- $(e_k,f_{\sigma(k)})$: only $t_\sigma$ ($k\ne\sigma(k)\ne\sigma^2(k)$); coefficient $1$.
- $(e_k,f_{\sigma^2(k)})$: only $t_{\sigma^2}$; coefficient $1$.
- $(h,f_B)$: all four; $-\frac12+1+1-\frac32\cdot1=0$.

Since $\{k,\sigma(k),\sigma^2(k)\}=\{1,2,3\}$, every $(e_k,f_j)$ gets exactly $1$, so the sum is $\sum_{k,j}|e_kf_j\rangle=W_3\otimes W_3$. **Correct.**

**Stabilizer.** $P$ and $Q=\{f_1,f_2,f_3,f_B\}$ are affine $2$-flats of $\mathbb F_2^3$ (the odd strings). Every bijection $P\to Q$ is affine: the fourth point of a $2$-flat over $\mathbb F_2$ is the sum of the other three, and a bijection of $4$-point flats sends three points to three points and the fourth to the fourth ($|\mathrm{AGL}(2,2)|=24=4!$). The graph of an affine map on a $2$-flat is a $2$-flat of $\mathbb F_2^6$; uniform amplitude on it is a stabilizer state. Spot check for $t_\sigma$: base point $(100,010)$, differences $(110,011)$, $(101,110)$, $(011,101)$, and the first two sum to the third. $t^-_{\rm id}$ is the Clifford $CZ_{23}$ applied to $t_{\rm id}$. **Correct.**

**$\mathcal D(3,3)$.** All $L$-strings are in $P$ (odd), all $R$-strings in $Q$ (odd): $Z_Ls=-s$, $Z_Rs=-s$. **Correct.**

**Schmidt rank.** As $P\times Q$ matrices the four terms are signed permutation matrices, rank $4$. **Correct.**

**Compressed form.** With $e_1,e_2,e_3,h\mapsto00,10,01,11$ on both sides, $t_{\rm id}\mapsto\mathbb 1$, $t^-_{\rm id}\mapsto\operatorname{diag}(1,1,1,-1)=CZ$, $t_\sigma,t_{\sigma^2}\mapsto$ the two $3$-cycles on $\{00,10,01\}$ fixing $11$ (permutation matrices of affine maps, hence Clifford). $\mathbb 1+P_\sigma+P_{\sigma^2}$ is the all-ones block on $\{00,10,01\}$ plus $3$ at $(11,11)$ (all three fix $11$); adding $-\frac32\mathbb 1+\frac32CZ=-3|11\rangle\langle11|$ gives $gg^T$. **Correct.**

Structural cross-check (not in the route file). The identity is the junk form of Proposition 4 (b), $t_\sigma+t_{\sigma^2}+t^-_{\rm id}=\psi_{3,3}+|h\rangle|f_B\rangle$, followed by the rank-1 case of Lemma 1, $|h\rangle|f_B\rangle=\frac12(t_{\rm id}-t^-_{\rm id})$ (this is $J+JR_h$ with $J=\frac12X_{t_{\rm id}}$, $R_h=2\Pi_h-\mathbb 1$, $JR_h\leftrightarrow-\frac12t^-_{\rm id}$), where one of the two new terms coincides with $t^-_{\rm id}$. So $4=3+2-1$.

### 1.2 $\pi(3)=4$

Upper bound: 1.1. Lower bound, case by case.
- $N\le2$: impossible, since $\gamma(3,3)=3$ ([[S0321]]) and the rank over $\mathcal D(3,3)$ equals $\gamma$ ([[S0326]] (1)). Line 01's Lemma 4 ([[S32803]]) also excludes $N=2$, but is not needed (as 06, 1.7 already said).
- $N=3$: three pure terms whose span contains $\psi_{3,3}$ all have nonzero coefficients (else $N\le2$), so they form a three-term, hence optimal, decomposition. By [[S0321]] it is one of the two block forms $\frac12(u\otimes u+w\otimes w)-|h\rangle|f_B\rangle$, $\frac12(u\otimes w+w\otimes u)+|h\rangle|f_B\rangle$, whose terms are all products (Schmidt rank $1$). A pure term is not a product. Contradiction.

So $\pi(3)=4$. **Correct.** Lemma 4 is irrelevant at $b=3$; the exclusion of $3$ is the uniqueness half of [[S0321]]. Caveat for the record: [[S0321]] is a `proved` computation card (exact certificate, no referee file), so the lower bound $\pi(3)\ge4$ inherits that status. I found no hand proof that three two-qubit Cliffords cannot span $gg^T$: Theorem A ($153\ge97$) and Proposition B ($\frac34\le14$) are slack at $t_4=3$, $e=1$.

### 1.3 Subadditivity (Lemma 0) and $\pi(b)\le4\lfloor b/3\rfloor+8$

Lemma 0: a pure term $s$ on $L\cup R_1$ gives $s\otimes|0^{R_2}\rangle$, a stabilizer state, $Z_L$-odd, $Z_R$-odd (its $R$-strings are odd on $R_1$, zero on $R_2$), of the same Schmidt rank across $L\mid R$; and $W_{b+b'}=W_b\otimes|0\rangle+|0\rangle\otimes W_{b'}$. Fekete in the stated form needs $\pi(r)<\infty$ for $m\le r<2m$, true for $m\ge3$. **Correct.**

Corollary 3a. $\pi(3l)\le4l$ by $l$ copies. For $b=3l+1$ ($l\ge1$): $l-1$ triples and a $4$-block; for $b=3l+2$: $l-1$ triples and a $5$-block. Theorem 2 (a) on the product decomposition $W_3\otimes W_c$ (terms $(|e_1\rangle+|e_2\rangle)\otimes r$, $|e_3\rangle\otimes r$, $r$ the $\lceil c/2\rceil$ pair states of $W_c$; all in $\mathcal D(3,c)$, all of Schmidt rank $1$) gives $\pi(c)\le2\cdot2\lceil c/2\rceil$: $\pi(4)\le8$, $\pi(5)\le12$. Totals: $4l$, $4l+4$, $4l+8$, all $\le4\lfloor b/3\rfloor+8$; the cases $b=4,5$ ($l=1$, no triple) included. **Correct.** The product bound $\chi(W_c)\le\lceil c/2\rceil$ is the elementary half of [[S0030]]; S33252's `uses` may add it (optional).

Independent check that the slope $\frac43$ is reached inside the permutation class for every residue (the route file's remainder blocks leave that class). PROVED here: with $S_m=\{m+1,m+2,m+3\}\subseteq\mathbb Z_4$ and $\varpi_m(e_k)=f_{m+k}$, $\varpi_m(h)=f_{S_m}$ (a bijection onto the $2$-flat $\{f_{m+1},f_{m+2},f_{m+3},f_{S_m}\}$, so affine),
$$\psi_{3,4}=\sum_{m\in\mathbb Z_4}\tfrac12\bigl(t_{\varpi_m}+t^-_{\varpi_m}\bigr),$$
because $\frac12(t_\varpi+t^-_\varpi)=t_\varpi-|h\rangle|\varpi(h)\rangle$ and $(k,m)\mapsto m+k$ covers each $(e_k,f_j)$ once. So $\psi_{3,4}$ is spanned by $8$ permutation terms, and tiling gives $\pi_{\rm perm}(b)\le4\lfloor b/3\rfloor+O(1)$ for all $b\ge3$ other than $b=5$ ($3l+1=3(l-1)+4$, $3l+2=3(l-2)+4+4$ with $l\ge2$). This matches $\pi(4)\le8$ and supports the S33254 Description ("in this class the slope lies in $[\frac{16}{15},\frac43]$").

### 1.4 Proposition 4 (block-local schemes)

(a) Restricting the identity to basis vectors whose $R$-string is nonzero and supported in $B_j$ keeps exactly the block-$j$ terms (other blocks' strings are nonzero and supported elsewhere; blocks are disjoint), and the target becomes $W_3\otimes W_{B_j}$. So $N\ge\sum_j\pi(|B_j|)$, and $4l$ for triples. **Correct.** (b) Junk identities: $(h,f_B)$ entries $1+1-1=1$ and $1+1+1=3$, layer entries as in 1.1. **Correct.** The cost "$2\lceil l/2\rceil$, again $4l$ in all" is $4l$ for $l$ even and $4l+1$ for $l$ odd (wording).

Verdict S33252: **Correct** (identity, stabilizer/Schmidt-rank/dictionary checks, $\pi(3)=4$, $\pi(b)\le4\lfloor b/3\rfloor+8$, block-local bound). No fix card needed.

## 2 S33250: low Schmidt rank terms are two pure terms

**Dictionary.** $(\mathbb 1\otimes X)\Omega=\sum_x|x\rangle\otimes\frac12X|x\rangle$; $\langle\bar\theta|x\rangle=\theta(x)$, so $(\mathbb 1\otimes2|v\rangle\langle\bar\theta|)\Omega=\theta\otimes v$; $X_s\xi=2\sum_xs_x\xi(x)=2(\langle\bar\xi|\otimes\mathbb 1)s$. Rechecked.

**Codes ($b\ge3$).** The signed stabilizer group of a $1$- or $2$-dimensional code $V_2$ in the odd sector contains $-Z_R$ (it is the full group of signed Paulis fixing $V_2$) and has $b-\log_2\dim V_2\ge b-1$ independent generators; choose a generating set containing $-Z_R$ and drop $2-\log_2\dim V_2$ others. This needs $b-2\ge1$. The result is a $4$-dimensional code $V_4\supseteq V_2$ with $-Z_R$ in its group. For $b\le2$ the odd sector has dimension $\le2$. So "exists iff $b\ge3$" holds. **Correct.**

**(R).** $\operatorname{diag}(1,-1,-1,-1)$: conjugating $CZ=\operatorname{diag}(1,1,1,-1)$ by $X\otimes X$ ($00\leftrightarrow11$, $01\leftrightarrow10$) gives $\operatorname{diag}(-1,1,1,1)$; its negative is the claim. So $R_\theta=-C(X\otimes X)CZ(X\otimes X)C^\dagger$ is Clifford up to the phase $-1$. **Correct.**

**(F).** Used only in two forms: transitivity of the two-qubit Clifford group on stabilizer states (up to phase) and on $2$-dimensional stabilizer codes. Both standard and true. As worded ("ordered stabilizer basis ..., phases included") it is false: no Clifford fixes $|00\rangle$ and sends $|01\rangle$ to $e^{i\pi/4}|01\rangle$, even up to a global phase (that is a $T$ gate up to phase). **Wording fix**: "up to phases"; nothing in the proof uses more.

**Rank 1.** $s=\theta\otimes v$ (line 01, Lemma 1, $k=3$; a product stabilizer state factors into stabilizer states), $\theta\in\mathcal O$ and $Z_Rv=-v$. Normalise $\|\theta\|=\|v\|=1$. $X_s=2\sum_x\theta(x)v\langle x|=2|v\rangle\langle\bar\theta|$. Take $V_4\ni v$, an encoder $J_0$ onto $V_4$. $J_0^{-1}v$ is a stabilizer state of $\mathcal O$: the stabilizer group of $v$ is that of $V_4$ plus two commuting logical Paulis, which $J_0$ pulls back to Paulis of $\mathcal O$. A Clifford $C$ of $\mathcal O$ with $C\bar\theta\propto J_0^{-1}v$ and a global phase give $J$ with $J\bar\theta=v$. Then $J+JR_{\bar\theta}=2J|\bar\theta\rangle\langle\bar\theta|=2|v\rangle\langle\bar\theta|=X_s$. Hand test: $s=|h\rangle|f_B\rangle$, $b=3$, gives $|h\rangle|f_B\rangle=\frac12(t_{\rm id}-t^-_{\rm id})$ (1.1). **Correct.**

**Rank 2.** Each step rechecked.
1. $(X_s^\dagger X_s)_{x,x'}=4\langle s_x|s_{x'}\rangle=4\overline{(\rho_L)_{x,x'}}$, so $X_s^\dagger X_s=4\bar\rho_L=2\Pi_{\bar V_L}$ ($\rho_L=\frac12\Pi_{V_L}$ by line 01, Lemma 1, $k=2$). With $C=\bar V_L$, polar decomposition gives $X_s=\sqrt2\,W\Pi_C$, $W:C\to V_2=\operatorname{ran}_R(s)$ an isometry.
2. $S^L_s=\langle Z_L,\eta\bar P'\rangle$, and $\bar P'=\pm P'^T$ has the same symplectic vector as $P'$. The $L$-projection of the Lagrangian of $s$ is $(S^L_s)^{\perp}$. So every Pauli $Q$ of $L$ commuting with $Z_L$ and $P'$ has a partner $Q'$ on $R$.
3. $(Q\otimes\mathbb 1)\Omega=(\mathbb 1\otimes Q^T)\Omega$ for $Q$ preserving $\mathcal O$, and injectivity of the dictionary, give $Q'X_s=\epsilon X_sQ^T$.
4. $Q^T$ preserves $C$ (it commutes with $P'^T=\pm P'$). The commutant of $\{Z_L,P'\}$ modulo $\langle Z_L,P'\rangle$ and phases has $4$ classes, acting on $C$ as the logical Paulis of a qubit. $Q'$ preserves $V_2=\operatorname{ran}X_s$, so it is a logical Pauli of $V_2$. The class map is injective, because $Q'|_{V_2}\propto\mathbb 1$ forces $Q^T|_C\propto\mathbb 1$. So $W$ is a Clifford isometry of qubits.
5. $J_{00}^{-1}(V_2)$ is the eigenspace of the pull-back of a logical Pauli of $V_4$, hence a $2$-dimensional code of $\mathcal O$; a Clifford of $\mathcal O$ maps $C$ onto it. So $J_0$ with $J_0(C)=V_2$ exists. $J_0|_C$ is a Clifford isometry $C\to V_2$, since Paulis of $\mathcal O$ commuting with $P'$ go to logical Paulis of $V_4$ commuting with the logical whose eigenspace is $V_2$. Hence $\kappa_0=W(J_0|_C)^{-1}$ is a one-qubit logical Clifford of $V_2$, up to phase.
6. In logical coordinates with $V_2=|0\rangle\otimes\mathbb C^2$, the logical Paulis of $V_4$ that preserve $V_2$ are $Z^a\otimes P$ and act there as $\pm P$. So $\mathbb 1\otimes\kappa_0$ is a logical Clifford of $V_4$ extending $\kappa_0$, and $J=(\mathbb 1\otimes\kappa_0)J_0$ satisfies $J|_C=\omega W$.
7. $X_s=\sqrt2\bar\omega J\Pi_C=\frac{\bar\omega}{\sqrt2}(J+\eta JP')$, and $\eta(\mathbb 1\otimes JP')\Omega$ is $\pm$ a pure term.

**Correct.** The consequence $\pi(b)\le|T|+|T\setminus T_4|=2|T|-t_4$ follows (an upper bound; coincidences only help).

### 2.1 The Remark after Lemma 1 (pairing): wrong as worded

The computation $J+JP'=2J\Pi_{P'=+1}=\sum_{i=1,2}2|J\theta_i\rangle\langle\theta_i|\leftrightarrow\bar\theta_1\otimes J\theta_1+\bar\theta_2\otimes J\theta_2$ is right. The conclusion "a pair of pure terms that share an encoder up to a Pauli of $\mathcal O$ is worth exactly two product terms" is not. In a decomposition the pair carries arbitrary coefficients, and with $\Pi_\pm=\frac12(\mathbb 1\pm P')$:
$$c_1J+c_2JP'=(c_1+c_2)\,J\Pi_++(c_1-c_2)\,J\Pi_-.$$
Each $J\Pi_\pm$ is one stabilizer term of Schmidt rank $2$: it is $(\Pi_\pm^T\otimes\mathbb 1)$ applied to $(\mathbb 1\otimes J)\Omega$, a Pauli projection. It is a combination of two product terms, and no fewer. So the pair is worth two Schmidt-rank-$2$ terms, which is four product terms, and only one Schmidt-rank-$2$ term (two products) when $c_2=\pm c_1$. Example: $J=\frac12X_{t_{\rm id}}$ at $b=3$ and $P'=Z_2$ on $\mathcal O$: $c_1t_{\rm id}+c_2(Z_2\otimes\mathbb 1)t_{\rm id}$ with $c_1\ne\pm c_2$ has Schmidt rank $4$, so it is not a combination of two product terms.

The correct and useful form is PROVED below and carded as **S33480**. Pairs cost nothing to un-pair, and Theorem A then charges them.

Lemma P (PROVED; card S33480). Let $T$ be a decomposition of $W_3\otimes\phi$ by $Z_L$-odd stabilizer states. Suppose $T_4$ contains $p$ pairwise disjoint pairs $\{s,s'\}$ with $s'\propto(Q\otimes\mathbb 1)s$, where $Q$ is a Hermitian Pauli on $L$ commuting with $Z_L$ and not proportional to $\mathbb 1$ or $Z_L$. Then
$$5\,(|T|-t_4+2p)\ \le\ 56\,(|T|-\chi(\phi)).$$
In particular a pure decomposition of $\psi_{3,b}$ with $N$ terms has at most $\frac{28}5(N-\lceil b/2\rceil)$ such pairs.

Proof. $Q$ preserves $\mathcal O$ and acts on it as a non-scalar Pauli, so $\Pi^Q_\pm=\frac12(\mathbb 1\pm Q)$ have $2$-dimensional ranges on $\mathcal O$. $(\Pi^Q_\pm\otimes\mathbb 1)s$ is a Pauli projection of a stabilizer state, and it is $Z_L$-odd because $Q$ commutes with $Z_L$. Its $L$-range is $\Pi^Q_\pm\mathcal O$, since $\operatorname{ran}_L(s)=\mathcal O$, so it is nonzero of Schmidt rank $2$. Since $Q^2=\mathbb 1$, $\operatorname{span}\{s,Qs\}=\operatorname{span}\{\Pi^Q_+s,\Pi^Q_-s\}$. Replace each pair by these two vectors. The result is a multiset $T'$ of $|T|$ $Z_L$-odd stabilizer states spanning $W_3\otimes\phi$, with $|T'|-t_4(T')=|T|-t_4+2p$. Theorem A's double count ([[S32800]]) holds for multisets: each bra still gives a family of nonzero vectors spanning a space that contains $\phi$, counted with multiplicity. $\square$

Consequences for line 14's text.
- Section 2.1, Remark, and the S33250 Description: replace "worth exactly two product terms" by "spans the same plane as two Schmidt-rank-$2$ terms $J\Pi_\pm$ (two product terms only if the coefficients agree up to sign)".
- Section 3: "unpaired terms ..., since paired pure terms are product terms counted twice" is listed as PROVED for a family below $\frac43$. It is not proved. An all-paired pure family becomes, at equal size, a decomposition with $t_4=0$, and for those only $|T|\ge\frac{56}{51}B$ (A2), or $\frac{14}{11}B$ for products ([[S32941]]), is known, far below $\frac43$. What is proved is Lemma P: a pure family with $N\le(\frac12+\delta)b$ has at most $\frac{28}5\delta b+O(1)$ pairs.
- Section 2.4, last sentence ("a pure pair whose $\mathcal O$-rows cancel is one point term counted twice"): right for $J-JCZ_{\mathcal O}$ with equal coefficients, which is the case meant; it is a heuristic, not a lower bound.

### 2.2 Card S33250: `uses` points at an open question

S33250 is a proved lemma, but its `uses` lists [[S32940]], a `stated` question. By `ledger/README.md` (effective status = weakest link) the lemma would then show as conditional on S32940, and S33251 and S33252 would inherit that through it. The lemma uses only the term-to-encoder dictionary, which is proved in `06-referee-01.md` Section 5 (the pointer of S32940) and in [[S32803]]'s proof. **Fix (frontmatter, not sealed):** move S32940 from `uses` to `related`, and add `attacks/round52-first-rungs/06-referee-01.md` (Section 5) to Evidence. The dictionary steps 4–6 are [[S32803]], already in `uses`.

Verdict S33250: **Correct with fixes**. The Statement is correct. Fixes: (i) the `uses` field as above; (ii) the Description's pairing sentence as in 2.1; (iii) route-file wording of (F).

## 3 S33251: the reduction and the constants

**Theorem A in the form used.** [[S32800]]: $51|T|\ge56\chi(\phi)-5t_4$ for every decomposition by $Z_L$-odd stabilizer states. Rearranged: $5t_4\ge56\chi-51|T|$, so $5|T|-5t_4\le56|T|-56\chi$, i.e. $|T|-t_4\le\frac{56}5(|T|-\chi)$. With $\phi=W_b$, $\chi=B$ ([[S0030]]). Matches the route file.

**(a)** is Lemma 1, applied termwise. **Correct.**

**(b)** Take $T$ optimal over $\mathcal D(3,b)$. It exists and has $|T|=\gamma(3,b)$ by [[S0326]] (1); Theorem A needs no optimality. Then $\pi(b)\le|T|+(|T|-t_4)\le\gamma+\frac{56}5(\gamma-B)$. **Correct.** Sanity check at $b=3$: $3+\frac{56}5=14.2\ge4$.

**(c)** Divide by $b$. $\gamma(3,b)/b\to\lambda(3)$ ([[S0350]]), $B/b\to\frac12$, and $\lambda_{\rm pure}$ exists by Lemma 0. So $\lambda_{\rm pure}\le\lambda+\frac{56}5(\lambda-\frac12)=\frac{61}5\lambda-\frac{28}5$, since $\frac{56}{10}=\frac{28}5$. Also $\pi(b)\ge\gamma(3,b)$ gives $\lambda\le\lambda_{\rm pure}$. At $\lambda=\frac12$: $\frac{61}{10}-\frac{56}{10}=\frac12$. **Correct.**

**(d)** $(\frac12+\varepsilon)b-C\le\pi(b)\le\frac{61}5\gamma-\frac{56}5B\le\frac{61}5\gamma-\frac{28}5b$, using $B\ge\frac b2$. So $\frac{61}5\gamma\ge(\frac12+\frac{28}5+\varepsilon)b-C=(\frac{61}{10}+\varepsilon)b-C$, and $\gamma\ge(\frac12+\frac{5\varepsilon}{61})b-\frac{5C}{61}$. **Correct**, constants as carded. If S32940 holds only for $b\ge b_0$, the conclusion holds for $b\ge b_0$, which is all R1 needs.

**Equivalences.**
- R1 implies S32940: if $\lambda(3)>\frac12$, then every pure decomposition has $N\ge\gamma(3,b)\ge\lambda(3)b$, because $\lambda=\inf\gamma/b$ ([[S0350]]).
- S32940 implies R1: this is (d).
- The unrestricted first form of S32807 (arbitrary stabilizer terms with a rank-$4$ reduced state on $L$) quantifies over a larger class than S32940, so it implies S32940. R1 implies it, as in the first item.

So all three are equivalent. **Correct.** This settles the "converse is unknown" sentence in the Description of [[S32940]]; at adoption that sentence should be replaced by a pointer to S33251. Novelty: line 10 (Section 2.5 and its open list) proves WS $\Rightarrow$ R1 $\Rightarrow$ S32940 and calls its (O2) an equivalent localisation, but nowhere proves S32940 $\Rightarrow$ R1. So S33251 is new in this round.

**Card format.** `assumes: [S32940]`, `concludes: [S32804]`, and S32940 is kept out of `uses`, as the README requires. The Statement contains the unconditional bound (b) and the implication. Through S33250's `uses` the card would currently inherit `stated` from S32940; fixing S33250 (2.2) fixes this too.

Verdict S33251: **Correct** (after the S33250 frontmatter fix, which is not in this card).

## 4 S33253: twisted target

**(a)** Line 04's identity $\psi^{\mathsf B^\star}=\frac12\sum_j(a_j+a'_j)-|h\rangle\otimes F$ is [[S32890]] (refereed Correct in `08-referee-04.md`, 1.2). Its $2l$ terms $a_j,a'_j$ have Schmidt rank $4$ and lie in $\mathcal D(3,b)$, since $D_{\mathsf B}$ commutes with $Z_L,Z_R$. $|h\rangle\otimes F$ is the sum of $\lceil l/2\rceil$ products $|h\rangle\otimes(|f_{B_{2m-1}}\rangle+|f_{B_{2m}}\rangle)$, plus $|h\rangle|f_{B_l}\rangle$ if $l$ is odd. These lie in $\mathcal D(3,b)$: $h$ is odd, and $f_{B_j}$ has weight $3$. By Lemma 1 (rank 1, $b\ge3$) each is two pure terms. Total $2l+2\lceil l/2\rceil$, which is $3l=b$ for $l$ even and $3l+1$ for $l$ odd. **Correct.**

**(b)** The slices of $D_{\mathsf B}(u\otimes u_B)$ are $Z^{\mathsf B^\top x}u_B$, restricted to $B$, where $u_B=f_1+f_2+f_3+f_B$ on the triple, as in the line 04 table. For $d\in\mathbb F_2^B$, $\langle u_B|Z^du_B\rangle=(-1)^{d_1}+(-1)^{d_2}+(-1)^{d_3}+(-1)^{d_1+d_2+d_3}$. This is $4$ at $d=000$, $-4$ at $d=111$, and $0$ otherwise: weight one, e.g. $-1+1+1-1$; weight two, e.g. $-1-1+1+1$. The same holds for $w_B$, whose entries are $\pm1$. The differences of the slices are $d=(\mathsf B_{k\cdot}+\mathsf B_{k'\cdot})|_B$ over the three pairs of rows. So pairwise orthogonality, i.e. Schmidt rank $4$ (line 04, Lemma 1 (ii), (iii)), holds iff the three rows lie in distinct classes mod $\langle\mathbf 1_B\rangle$. **Correct.**

Local $Z^a\otimes Z^c$ changes the sign exponent at $(e_k,f_j)$ to $\mathsf B_{kj}+a_k+c_j$. Row classes and row differences are invariant, so "three distinct classes" is preserved. $\pm\psi$ has all rows equal to $000$ or all equal to $111$, which is one class. At most one of three distinct classes is $\{000,111\}$, so at least two rows on each triple are non-constant. Each of them has an entry of sign $-1$, and an entry of sign $+1$, which also rules out $-\psi$. **Correct**, slightly stronger than stated. Check on $\mathsf B^\star$: the rows on $B_j$ are $000,100,010$, in the classes $\{000,111\},\{100,011\},\{010,101\}$, and $\psi-\psi^{\mathsf B^\star}=2(|e_2\rangle\otimes W_{C_2}+|e_3\rangle\otimes W_{C_3})$ with $|C_2|=|C_3|=l$.

**"No signed-to-unsigned repair."** Proposition 5 (b) proves exactly the statement above: no local $Z$-Pauli maps $\psi^{\mathsf B}$ to $\pm\psi$, and the sign patterns differ in at least two rows per triple. The paragraph after it in the route file goes further and is not proved:
- "the repair costs at least a correction ... on disjoint column sets of size $\ge l$ in total per row pair" does not follow from (b) for general $\mathsf B$, since the differing rows may change from triple to triple;
- "pure pairs cannot repair more cheaply" has no precise statement ("pure pair" and "mutually Pauli-related two-point states" are undefined), and no proof;
- "$5l$" is the cost of one construction, as the card's Description already says ("by the constructions known").

The card does not claim these. **Fix (route file):** label that paragraph SKETCH, or reduce it to "the correction for $\mathsf B^\star$ is $2(|e_2\rangle\otimes W_{C_2}+|e_3\rangle\otimes W_{C_3})$; adding it with $l$ product terms, i.e. $2l$ pure terms, gives $5l$".

Verdict S33253: (a) **Correct**; (b) **Correct**. The "no repair" interpretation is proved only in the sense of (b): Unchecked beyond it, and unproved as worded in the route file.

## 5 S33254: permutation class

Definition check. A pure term of class (X) has $\ker\bar a=0$, so its columns are basis states ([[S32801]]). $R$-dimension $\tilde d=d_s+\operatorname{rank}\bar a=2$ forces $d_s=0$ (single-point slices) and $\operatorname{rank}\bar a=2$. That is the card's $\sum_{x\in P}\mu(x)|x\rangle|\varpi(x)\rangle$ with $\varpi$ injective affine. Conversely such a stabilizer state has $\ker\bar a=0$ and $d_s=0$. The two descriptions agree. Drop zero-coefficient terms first (this lowers $N$).

Step by step.
1. *Amplitudes.* A stabilizer state on a $4$-point flat has amplitudes $\alpha\,i^{\ell}(-1)^q$ of constant modulus. So $c_\nu\mu_\nu(x)=\alpha_\nu\omega_\nu(x)$ with $\omega_\nu(x)\in\{\pm1,\pm i\}$. Correct.
2. $\varpi(h)=\varpi(e_1)+\varpi(e_2)+\varpi(e_3)$: $h=e_1+e_2+e_3$ is an affine combination with three coefficients. Correct.
3. *Coverage.* Each term meets each row in exactly one string. Each layer entry needs a term with nonzero value there. So $\tau_j+\sigma_j\ge3$, $\sum_j\tau_j=3n_f$, and $\sum_j\sigma_j\le2n_n$ (a non-full term has at most $2$ unit strings among its $e$-images). Correct. Summing also gives $3N\ge3b$.
4. *Tight columns.* $\tau_j=3$, $\sigma_j=0$ and three entries each needing a term: each entry is met by exactly one term, a full one, with value $1$. So $\alpha_\nu\in\{\pm1,\pm i\}$ for those terms. Every full term with $j\in S_\nu$ meets column $j$. Since $\sum_{S\ni j}n_S=3$ is odd, some $S\ni j$ has $n_S$ odd, and all $n_S$ terms of that $S$ have unit-modulus fourth-root values. Their sum at $(h,f_S)$ has an odd real or an odd imaginary part (the counts of real and imaginary values add up to the odd $n_S$), so it is nonzero. Full terms with $S'\ne S$ have $\varpi(h)=f_{S'}\ne f_S$. So a non-full term with $\varpi(h)=f_S$ exists. Correct.
5. *Witness count.* A non-full term has one $\varpi(h)$, so it witnesses at most one $S$. Each $S$ serves at most $3$ tight columns. So $n_n\ge x/3$. Correct.
6. *Inequality.* The columns split into tight ($x$; $\tau=3$), $\sigma\ge1$ ($y$; $\tau\ge3-\sigma$) and the rest ($\sigma=0$, not tight, so $\tau\ge4$). This gives $3n_f\ge3x+4(b-x-y)+3y-\sum\sigma_j\ge4b-x-y-2n_n$, hence $N\ge\frac13(4b-x-y+n_n)$. Correct.
7. *Optimisation.* $g=4b-x-y+\max(\frac x3,\frac y2)$ drops by at least $\frac23$ (resp. $\frac12$) per unit of $x$ (resp. $y$), so its minimum is on $x+y=b$. There $g=3b+\max(\frac x3,\frac{b-x}2)\ge3b+\frac b5$, with equality at $x=\frac{3b}5$. So $N\ge\frac{16}{15}b$. Correct.

Hand test: the four terms of 1.1 at $b=3$ have $\tau_j=4$, $x=y=0$, and the bound $4b/3=4$ is attained. The $8$-term decomposition of $\psi_{3,4}$ in 1.3 has $\tau_j=6$, $x=y=0$, bound $\frac{16}3\le8$. Consistent.

**Description wording (fix).** The bound $N\ge\frac13(4b-x-y+n_n)$ shows that a permutation family below $\frac43$ needs $x+y>n_n>0$: non-full terms, and more tight columns or columns met by non-full terms than there are non-full terms. Over-covered columns ($\tau_j\ge4$) are what push $N$ up to $\frac43$. So the route file, Section 3 ("permutation families with many over-covered columns"), and S33255's Description ("heavy over-coverage") have the direction reversed. Replace both by "permutation families with non-full terms and $x+y>n_n$ (proof of S33254)".

Verdict S33254: **Correct** (Statement and proof). Fix: Description wording in S33255 and in route-file Section 3, as above.

## 6 Other claims (Lemma 0, Proposition 4, S33255, Section 3)

- Lemma 0 and Proposition 4: see 1.3 and 1.4. **Correct.**
- S33255 (question). $\lambda_{\rm pure}<\frac43$ iff some $b$ has $\pi(b)<\frac43b$, because $\lambda_{\rm pure}=\inf\pi(b)/b$. The cells: $\frac54,\frac65,\frac76<\frac43$. Correct.
  - $\pi(4)\ge5$: $\gamma(3,4)=4$ ([[S0372]]). A four-term pure decomposition would be optimal with $t_4=4$, so $|T_E|\ge4$, which contradicts the complete $(3,4)$ list (REPORT 4.3: $|T_E|\le2$ on all $11{,}208$ optimal decompositions, [[S0325]]). Correct, conditional on that computation.
  - The threshold $\lambda(3)<0.568$: $\frac{61}5\lambda-\frac{28}5<\frac43$ iff $\lambda<\frac{104}{183}=0.5683$. Correct.
  - Fix in the Description: "heavy over-coverage" should read as in Section 5 above. "A yes needs terms straddling blocks" should say "straddling the triples of every partition of $R$ into triples" (Proposition 4 (a)). For a general partition the condition is circular: it asks for a block size $c$ with $\pi(c)<\frac43c$, which is the question itself.
  - Add [[S0325]] to `uses` or Evidence for $\pi(4)\ge5$.
- Section 3 (obstruction list) of the route file. Three of the four "PROVED above" items need fixes:
  - straddling: only for partitions into triples;
  - permutation families: reversed, see Section 5;
  - unpaired terms: not proved below $\frac43$; the proved form is Lemma P, near slope $\frac12$.
  
  The fourth item, growing $R$-dimension in every stabilizer basis, cites line 01 (S32802) and line 10 (Corollary C2), which I did not re-referee.
- Status line, "(2) ... block-local schemes cannot do better": correct for partitions into triples (Proposition 4 (a)).

## 7 Cards written (`cards-28/`)

- **S33480** (lemma, proved here): Lemma P of 2.1. If $T_4$ contains $p$ disjoint pairs related by an $L$-local Pauli, then $5(|T|-t_4+2p)\le56(|T|-\chi(\phi))$. It is the corrected form of line 14's pairing Remark. It needs its own referee.

No Statement in `cards-14/` is wrong, so no superseding card is needed. Ids S33481–S33499 are unused. Nothing in `ledger/` was edited.

## Hand-back

Referee of line 14 (`14-pure-case-adversary.md`, `cards-14/` S33250–S33255). Every check was done by hand; no Statement is wrong.
- **S33252: Correct.** I checked $\psi_{3,3}=-\frac12t_{\rm id}+t_\sigma+t_{\sigma^2}+\frac32t^-_{\rm id}$ entry by entry: the diagonal $-\frac12+\frac32$, the two $3$-cycles $1$ each, the junk $-\frac12+1+1-\frac32=0$. Each term is the graph of an affine bijection $P\to\{f_1,f_2,f_3,f_B\}$, and $t^-=CZ_{23}t_{\rm id}$. All four are stabilizer states in $\mathcal D(3,3)$ of Schmidt rank $4$ (signed permutation matrices). I also checked the compressed form $gg^T$.
- $\pi(3)=4$: $N\le2$ fails because $\gamma(3,3)=3$; Lemma 4 is not needed. $N=3$ would be optimal, hence a block form of S0321, which consists of products. The lower bound therefore rests on S0321, an unrefereed computation card.
- $\pi(b)\le4\lfloor b/3\rfloor+8$ checks, and so do Lemma 0 and Proposition 4. New check: $\psi_{3,4}=\sum_{m\in\mathbb Z_4}\frac12(t_{\varpi_m}+t^-_{\varpi_m})$ with $8$ permutation terms, so slope $\frac43$ is reached inside the permutation class.
- **S33250: Correct with fixes.** I checked the rank-1 reflection $J+JR_{\bar\theta}$ ($R$ Clifford up to $-1$), the rank-2 polar form $X_s=\sqrt2W\Pi_C$ with $W$ a Clifford isometry, and the code extension (exists iff $b\ge3$).
- Fixes to S33250: (i) `uses` lists the open S32940, so the lemma, S33251 and S33252 would show as conditional; move it to `related` and cite 06 Section 5. (ii) "a pair $J,JP'$ is worth exactly two product terms" is false for unequal coefficients: $c_1J+c_2JP'$ is two Schmidt-rank-2 terms, as $c_1t_{\rm id}+c_2Z_2t_{\rm id}$ shows. (iii) The "(F) phases included" wording should say "up to phases".
- **S33251: Correct.** $51|T|\ge56B-5t_4$ is equivalent to $|T|-t_4\le\frac{56}5e$, so $\pi(b)\le\gamma+\frac{56}5(\gamma-B)$, $\lambda_{\rm pure}\le\frac{61}5\lambda-\frac{28}5$, and S32940 with $\varepsilon$ gives $\lambda(3)\ge\frac12+\frac{5\varepsilon}{61}$, constant $\frac{5C}{61}$. S32940 $\Leftrightarrow$ R1 $\Leftrightarrow$ the unrestricted S32807. This is new: line 10 never proved S32940 $\Rightarrow$ R1. The reduction format is right.
- **S33253: Correct**, (a) $2l+2\lceil l/2\rceil$ and (b) $\ge2$ differing rows per triple under local $Z^a\otimes Z^c$ (slightly stronger: this also rules out $-\psi$). "No signed-to-unsigned repair" is proved only in the sense of (b). The paragraph after Proposition 5 (pure pairs cannot repair; disjoint column sets) is unproved; label it SKETCH.
- **S33254: Correct** (every step of the $\frac{16}{15}$ count, including the odd-sum-of-fourth-roots witness). Fix the wording in S33255's Description and in route-file Section 3: a permutation family below $\frac43$ needs $x+y>n_n>0$ (tight or under-covered columns), not "heavy over-coverage". The direction is reversed there.
- **S33255**: the question is fine. $\pi(4)\ge5$ rests on S0372 and S0325. "Straddling blocks" should say "straddling triples".
- Route-file Section 3: "a family below $\frac43$ must contain unpaired terms" is not proved. The proved form is near slope $\frac12$ (S33480).

Card written, `cards-28/`: **S33480** (lemma, proved here, needs its own referee): disjoint $L$-local-Pauli pairs in $T_4$ satisfy $5(|T|-t_4+2p)\le56(|T|-\chi(\phi))$, so pure families with $N$ terms have $\le\frac{28}5(N-B)$ pairs. Ids S33481–S33499 are unused; nothing in `ledger/` was edited.
