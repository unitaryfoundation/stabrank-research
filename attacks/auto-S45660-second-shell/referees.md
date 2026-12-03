# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 03-referee-s45740

## Referee report: S45740

Card: `ledger/cards/S45740-two-term-Barnes-Wall-vectors-have-norm-0-1-or-at-least-3-2-and-extent-at-most-4.md`
Proof: `attacks/auto-S45660-second-shell/README.md`, section 01 (Lemmas 1.1, 1.2, Theorem 1.3) and Proposition 2.1 of section 02.
Referee: fresh context, 2026-12-03. Not the prover.

### Taken as given

- The card files of S45101, S45661, S42214, S2301 could not be opened by name without a directory listing (no shell, no glob in this session). Their content was taken from `attacks/auto-S45660-bwx-exponent-floor/README.md`, which quotes them:
  - S45101: $L_0=\mathbb Z[i]$, $L_n=\{(a,a+\varphi c)/\sqrt2: a,c\in L_{n-1}\}$, $\varphi=1+i$; $L_n$ is a lattice. By induction the coordinates lie in $2^{-n/2}\mathbb Z[i]$ (checked).
  - S45661 proof, Lemma 1: $L_n$ is a $\mathbb Z[i]$-module and $L_n\otimes L_m\subseteq L_{n+m}$ (the induction there was read and is correct).
  - S42214: the normalised $v_*$ has extent $12/5$, so $\xi(v_*)=\frac{12}{5}\|v_*\|^2=18/5$ (as used in S45661).
  - S2301: $\xi(v)=\min\{(\sum_j|c_j|)^2: v=\sum_j c_js_j\}$, $s_j$ unit stabilizer states.
- Standard facts: overlaps of stabilizer states have squared modulus $0$ or $2^{-k}$, $0\le k\le n$; Dehaene–De Moor form; CNOTs generate $GL_n(\mathbb F_2)$; Clifford, phase and complex-conjugation invariance of $\xi$ (conjugation: $\bar X=X$, $\bar Z=Z$, $\bar Y=-Y$).

### Checks

#### (a) Lemma 1.1

- $z=\sum_x\overline{p_x}q_x$ with $p_x,q_x\in2^{-n/2}\mathbb Z[i]$, so $z\in2^{-n}\mathbb Z[i]$. Correct.
- $a=2^nz$ has norm $|a|^2=2^{2n-k}$. The only Gaussian prime of $2$-power norm is $\varphi$ (up to units), so $a=u'\varphi^{2n-k}$. Since $\varphi^2=2i$ (so $2=-i\varphi^2$, as written), $2^n=\varphi^{2n}i^{-n}$ and $z=u'i^n\varphi^{-k}$. Correct.
- $\varphi^{-1}=(1-i)/2$, $\varphi^{-2}=-i/2$. For $k=2j$: $z$ = unit $\cdot2^{-j}$, $\operatorname{Re}z\in\{0,\pm2^{-j}\}$. For $k=2j+1$: $z$ = unit $\cdot(1-i)2^{-j-1}$, and $\operatorname{Re}(u(1-i))=\pm1$ for every unit $u$, so $\operatorname{Re}z=\pm2^{-j-1}\ne0$. With $j=\lceil k/2\rceil$ resp. $j+1=\lceil k/2\rceil$ this is the stated list. Correct.
- Sanity $n=1$: $\omega|0\rangle$ and $|{+}\rangle$ lie in $L_1$, $z=\bar\omega/\sqrt2=(1-i)/2$, $\operatorname{Re}z=1/2$ ($k=1$). Note $|0\rangle\notin L_1$; with $|0\rangle,|{+}\rangle$ one would get $\operatorname{Re}z=1/\sqrt2$, so the lattice hypothesis is really used. Good.

#### (b) Lemma 1.2

- After a Clifford, $p=\theta|0^n\rangle$; $q$ stays a unit multiple of a stabilizer state. Nonzero overlap with $|0^n\rangle$ means $0$ is in the support, so the support is a linear subspace $R\,\mathbb F_2^{k'}$, amplitudes of modulus $2^{-k'/2}$, hence $k'=k$.
- DDM phases $i^{\ell\cdot y}(-1)^{y^{\mathsf T}Qy}$ (if $\ell\cdot y$ is read mod 2, $i^{y_1\oplus y_2}=i^{y_1}i^{y_2}(-1)^{y_1y_2}$, so the same gates suffice).
- A CNOT circuit $A$ with $AR$ = inclusion of the first $k$ coordinates exists (extend $R$ to an invertible matrix); it permutes basis states linearly and fixes $|0^n\rangle$. $S^\dagger$, $Z$, $CZ$ on the first $k$ qubits are diagonal with phase $1$ at $|0^n\rangle$. What remains is $\lambda'|{+}^k\rangle|0^{n-k}\rangle$.
- $\langle Up,Uq\rangle=\langle p,q\rangle=\bar\theta\lambda'2^{-k/2}$ gives $\lambda'=\theta\,2^{k/2}\langle p,q\rangle=\theta\mu$, $|\mu|=1$. Correct.

#### (c) Theorem 1.3

- $N=\|p\|^2+\|q\|^2+2\operatorname{Re}z=2+2\operatorname{Re}z$. Table recomputed:
  - $z=0$: $N=2$.
  - $k=0$: $\operatorname{Re}z\in\{0,\pm1\}$, $N\in\{0,2,4\}$ ($N=0$ iff $q=-p$).
  - $k=1$: $\pm1/2$, $N\in\{1,3\}$; $k=2$: $\{0,\pm1/2\}$, $N\in\{1,2,3\}$.
  - $k=3$: $\pm1/4$, $N\in\{3/2,5/2\}$; $k=4$: $\{0,\pm1/4\}$, $N\in\{3/2,2,5/2\}$.
  - $k\ge5$: $|\operatorname{Re}z|\le1/8$, $N\in[7/4,9/4]$.
  Part 1 follows; $N=1$ iff $k\in\{1,2\}$, $\operatorname{Re}z=-1/2$; $N=3/2$ iff $k\in\{3,4\}$, $\operatorname{Re}z=-1/4$. Correct.
- Part 2, $\operatorname{Re}\mu=2^{k/2}\operatorname{Re}z=-2^{k/2}/2$.
  - $k=1$: $\mu=e^{\pm3\pi i/4}=(-1\pm i)/\sqrt2$. Recomputed: $|0\rangle+\mu|{+}\rangle=\frac{1\pm i}2|0\rangle+\frac{-1\pm i}2|1\rangle=\frac{1\pm i}{2}(|0\rangle\pm i|1\rangle)$ (for the lower sign, $(-1-i)/(1-i)=-i$). Modulus of the prefactor $1/\sqrt2$, so this is a phase times the unit state $(|0\rangle\pm i|1\rangle)/\sqrt2$. Correct.
  - $k=2$: $\mu=-1$; amplitudes of $|00\rangle-|{+}{+}\rangle$ are $(1/2,-1/2,-1/2,-1/2)$, equal to $\frac12(-1)^{x_1+x_2+x_1x_2}$ at $00,01,10,11$. Correct.
  - $b=U^\dagger(\dots)$ is then a phase times a unit stabilizer state, and $b=p+q\in L_n$ since $L_n$ is additive, so $b$ is a stabilizer vector of $L_n$ in the card's sense. $\xi(b)=1$. Correct (the proof leaves $b\in L_n$ implicit; optional fix 1).
- Part 3: $k=3$ gives $\operatorname{Re}\mu=-2^{3/2}/4=-1/\sqrt2$, $\mu=e^{\pm3\pi i/4}$, i.e. $v_*$ or $\overline{v_*}$ ($|{+}\rangle$ is real). $k=4$ gives $\operatorname{Re}\mu=-1$, $\mu=-1$, i.e. $b_0$. Qubit order ($|{+}^k\rangle$ first, then $|0^{n-k}\rangle$) matches the statement's $v\otimes|0^{n-k}\rangle$. Correct.
- Extent invariances: Clifford, phase and conjugation as above. $\xi(\psi\otimes|0\rangle)=\xi(\psi)$: $\le$ by tensoring a decomposition with $|0\rangle$; $\ge$ because $(I\otimes\langle0|)s$ is $0$ or $\gamma s'$ with $s'$ a unit stabilizer state and $|\gamma|\in\{2^{-1/2},1\}$, so the $\ell_1$ norm does not grow. Correct (terse; optional fix 2).
- $\xi(v_*)=18/5$: from S42214 via S45661. Independent check of the lower half: for $v_*$, $\langle v_*|P|v_*\rangle=[P\in\{I,Z\}^3]+[P\in\{I,X\}^3]+2^{-1/2}\operatorname{Re}(e^{3\pi i/4}(-i)^y)$, and $\operatorname{Re}(e^{i\pi(3/4-y/2)})=\mp2^{-1/2}$ for every $y$, so every non-identity $P$ has $|\langle P\rangle|=(1/2)/(3/2)=1/3$, $F=2^{-3}(1+7/3)=5/12$, attained at $|000\rangle$ ($|1+(-1+i)/4|^2/(3/2)=(10/16)/(3/2)=5/12$). The dual bound gives $\xi(v_*)\ge\frac{9/4}{(5/12)(3/2)}=18/5$, matching. The upper bound is S42214's. Correct.
- Part 4: $\xi(p+q)\le(|1|+|1|)^2=4$ for $p=\theta s$, $q=\theta's'$. Correct.

#### (d) Proposition 2.1

- $L_1$: $a=\varphi$, $c=-1$ gives $(\varphi,0)/\sqrt2=\omega|0\rangle$; $a=1$, $c=0$ gives $|{+}\rangle$. Tensor lemma: $\omega^4|0^4\rangle=-|0^4\rangle\in L_4$ and $|{+}\rangle^{\otimes4}\in L_4$, so $b_0\in L_4$, and $|0^4\rangle,|{+}^4\rangle$ are stabilizer vectors of $L_4$ (so $b_0$ is two-term). $\|b_0\|^2=2-2\cdot\frac14=\frac32$. Correct.
- $\langle0|P_j|{+}\rangle$: $I,X,Z$ give $1/\sqrt2$; $Y|{+}\rangle=i(|1\rangle-|0\rangle)/\sqrt2$ gives $-i/\sqrt2$. So $\langle0^4|P|{+}^4\rangle=(-i)^y/4$ and, $P$ Hermitian, the cross terms give $-2\operatorname{Re}(-i)^y/4$. Formula correct.
- Values: $y$ odd: $0$ (and $P$ lies in neither indicator set). $y$ even, $y>0$: $\mp1/2$. $y=0$, $P\ne I$: $1-\frac12$ if $P\in\{I,Z\}^4$ or $\{I,X\}^4$ (these meet only in $I$), else $-\frac12$. So $|\langle P\rangle|=1/3$ after dividing by $3/2$.
- Count: even part of $(3+t)^4$ is $(4^4+2^4)/2=136$, so $135$ non-identity with $y$ even, $256-136=120$ with $y$ odd. Correct.
- Fidelity: $|\langle s|\hat b_0\rangle|^2=2^{-4}\sum_{g\in G}\langle\hat b_0|g|\hat b_0\rangle\le2^{-4}(1+15/3)=3/8$. Equality at $|0^4\rangle$: $\langle0^4|b_0\rangle=3/4$, $(9/16)/(3/2)=3/8$. Correct.
- Dual bound: from $\|v\|^2=\sum_jc_j\langle v|s_j\rangle\le(\sum_j|c_j|)\max_s|\langle s|v\rangle|$. Here $\|b_0\|^4=9/4$, $\max_s|\langle s|b_0\rangle|^2=\frac38\cdot\frac32=\frac9{16}$, ratio $4$; the two-term decomposition gives $\le4$. $\xi(b_0)=4$. Correct.

#### (e) Statement versus proof

- Part 1: Theorem 1.3(1). Fully proved.
- Part 2: Theorem 1.3(2). Fully proved ($b\in L_n$ by additivity).
- Part 3: Theorem 1.3(3) with Lemma 1.2; $k=3$ for $v_*,\overline{v_*}$ and $k=4$ for $b_0$, consistent with "$k\in\{3,4\}$" since $v$ is a $k$-qubit vector. Fully proved. The statement claims no converse and no lattice-preserving $U$, correctly.
- Part 4: $\xi(b)\le4$ (Theorem 1.3(4)); $b_0\in L_4$, $\|b_0\|^2=3/2$, $F=3/8$, $\xi(b_0)=4$ (Proposition 2.1); $\xi(v_*)=\xi(\overline{v_*})=18/5$ (S45661/S42214 plus conjugation invariance). Fully proved.
- Nothing in the Statement is stronger than what is proved. The Evidence section (sampled shell of $L_4$) is not part of the Statement and was not checked.

### Required fixes

None.

### Optional fixes

1. Theorem 1.3, part 2: add "and $b\in L_n$ because $L_n$ is closed under addition", so that $b$ is a stabilizer vector of $L_n$ in the defined sense, not only a phase times a stabilizer state.
2. Theorem 1.3, part 3: expand "apply $I\otimes\langle0|$ to a decomposition": each $(I\otimes\langle0|)s_j$ is $0$ or a scalar of modulus at most $1$ times a unit stabilizer state.
3. Lemma 1.2: say that CNOTs generate $GL_n(\mathbb F_2)$ (so $R$ can be sent to the inclusion), and that if the DDM linear term is read mod 2 the extra $(-1)^{y_iy_j}$ is absorbed by $CZ$.
4. Theorem 1.3, part 3: say which $k$ goes with which $v$ ($3$ for $v_*,\overline{v_*}$, $4$ for $b_0$).
5. Card front matter: `proofs` points only to `#01-two-term-vectors`, while the $b_0$ claims of part 4 are proved in `#02-...` (Proposition 2.1). The Description names both anchors; add the second to `proofs`.
6. Optionally record the one-line independent check that $F(\hat v_*)=5/12$ (the README's last line of section 02 already says this), which reproduces the lower half of $\xi(v_*)=18/5$ without S42214; only the upper half rests on S42214.
7. The used card files (S45101, S42214, S2301) were not opened here; their content was taken from the quotations in `attacks/auto-S45660-bwx-exponent-floor/README.md`. A coordinator with a file listing may want to confirm that S42214's Statement gives extent $12/5$ for the normalised $v_*$ (it is the only external value the proof imports).

### Verdict

All four parts of the Statement are proved by section 01 and Proposition 2.1; every computation was redone by hand and agrees.

Correct

# 04-referee-s45741

## Referee report: S45741

Fresh-context referee, 2026-12-03. Not the prover.

- Card: `ledger/cards/S45741-BWX-holds-with-A-1-and-C-log4-over-log1.5-on-tensor-products-of-two-term-Barnes-Wall-vectors.md`.
- Proof: `attacks/auto-S45660-second-shell/README.md`, section 02, Theorem 2.2 and the paragraph "Consequence for S45660".

### Taken as given

- The Statement of [[S45740]] (two-term vectors): parts 1, 2 and 4 are used, i.e. $N=\|b\|^2\in\{0,1\}\cup[3/2,\infty)$, $N=1$ forces a stabilizer vector, and $\xi(b)\le4$.
- The definition of extent in [[S2301]]: $\xi(v)=\Lambda_S(v)^2$, the squared least $\ell_1$ norm of coefficients over decompositions of $v$ into unit stabilizer states, applied to unnormalised $v$.
- For [[S45660]] (Q BWX_exp: $C^*$ the infimum of exponents $C$ for which BWX [[S45100]] holds with some $A$; is $C^*\le4$) and [[S45661]] ($b_*\in L_3$, $\|b_*^{\otimes m}\|^2=(3/2)^m$, $\xi(b_*^{\otimes m})=(18/5)^m$, so $C^*\ge3.1591$), I read the statements as written in `attacks/auto-S45660-bwx-exponent-floor/README.md` (Claim and Theorem 4) and in the Claim paragraph of the second-shell README. I could not locate the card files themselves without a directory listing (the generated `INDEX.md` in this worktree predates them, and no shell was used). The link to the goals I take from those READMEs: by [[S45103]], BWX with $C\le4$ gives EXT_3 [[S43110]] and $C\le4.2635$ gives S43105.

### Checks

**(a) Submultiplicativity for unnormalised vectors.** If $v=\sum_jc_js_j$ and $w=\sum_kd_kt_k$ with unit stabilizer states $s_j,t_k$, then $v\otimes w=\sum_{j,k}c_jd_k\,s_j\otimes t_k$, each $s_j\otimes t_k$ is a unit stabilizer state, and $\sum_{j,k}|c_jd_k|=(\sum_j|c_j|)(\sum_k|d_k|)$. Squaring and taking the infimum over both decompositions gives $\xi(v\otimes w)\le\xi(v)\xi(w)$; nothing needs normalisation, and it does not matter whether the minimum is attained. Induction gives $\xi(b)\le\prod_j\xi(b_j)$. Correct.

**(b) Each factor.** $b\ne0$ forces every $b_j\ne0$. Write $N_j=\|b_j\|^2$, so $\|b_j\|^{2C_2}=N_j^{C_2}$.
- Stabilizer vector $\theta s$: $N_j=1$ and $\xi(b_j)\le|\theta|^2=1=N_j^{C_2}$ (in fact $=1$ by the dual bound, but only $\le$ is needed).
- Two-term vector: by S45740(1), $N_j\in\{0,1\}\cup[3/2,\infty)$; $N_j=0$ is excluded. If $N_j=1$, S45740(2) makes $b_j$ a stabilizer vector, the previous case. If $N_j\ge3/2$, S45740(4) gives $\xi(b_j)\le4$, and $(3/2)^{C_2}=\exp(C_2\log(3/2))=\exp(\log4)=4$ exactly. Since $C_2>0$, $t\mapsto t^{C_2}$ is increasing, so $4=(3/2)^{C_2}\le N_j^{C_2}$; norms above $3/2$ only help.
Correct. (S45740(4) is itself immediate: $\xi(p+q)\le(|\theta_p|+|\theta_q|)^2=4$.)

**(c) Multiplying.** $\|b_1\otimes\dots\otimes b_m\|=\prod_j\|b_j\|$, so $\prod_jN_j^{C_2}=\|b\|^{2C_2}$, and with (a), (b): $\xi(b)\le\prod_j\xi(b_j)\le\prod_jN_j^{C_2}=\|b\|^{2C_2}$. All quantities are nonnegative, so multiplying the factor inequalities is valid. The argument never uses $b\in L_{\sum n_j}$, the order of the qubits, or anything about the lattice beyond S45740(1); it is also invariant under Clifford unitaries, which preserve $\xi$ and norms. Correct.

**(d) The number.** $\log4=1.3862944$, $\log1.5=0.4054651$, ratio $3.41902\ldots$. The value $3.4190\ldots$ is right.

**(e) The consequence paragraph (card Description; README "Consequence for S45660").**
- "On two-term vectors [the floor method of S45661] cannot give more than $C^*\ge3.419$": correct. Any family in the class satisfies BWX with $(A,C)=(1,C_2)$, so it cannot witness $C^*>C_2$. The same holds for the card title's "tensor powers of such vectors cannot show $C^*>3.419$".
- "needs lattice vectors that are not products of two-term vectors": correct as a necessary condition (a witness of $C^*>C_2$ needs $\xi(b)>\|b\|^{2C_2}$, which no vector of the class has). The class also contains stabilizer factors and Clifford images; "products of stabilizer and two-term vectors" would match the Statement exactly.
- "Showing $C^*>4$, which would close the Barnes–Wall route to EXT_3 and to the goal S43105": overstated for S43105. By the READMEs (and S45103 as cited there), $C\le4.2635$ already gives S43105, so $C^*>4$ closes only the S45103 route to EXT_3; closing the S45103 route to S43105 needs $C^*>4.2635$. The README sentence ("To approach $C^*>4$ (which would close the Barnes–Wall route to EXT_3 and S43105)") has the same slip. Also, any finite $C$ still gives S41800 via [[S45102]], so "the Barnes–Wall route" should be read as the S45103 reduction only.
- "The value $3.419$ itself is attained only if [[S45742]] holds": overstated as a logical claim. By the README (section 04), S45742 asks for exact multiplicativity of the stabilizer fidelity, $F(\hat b_0^{\otimes m})=(3/8)^m$. That is sufficient for $\xi(b_0^{\otimes m})=4^m$ and hence $C^*\ge C_2$, but not necessary: (i) the floor needs only $\xi(b_0^{\otimes m})\ge4^{m-o(m)}$, and extent is the full dual maximum, not $1/F$, so extent can be (near-)multiplicative without fidelity being multiplicative; (ii) $C^*\ge3.419$ could also come from vectors outside the class. What the theorem does show is the converse direction of sharpness: within products of two-term vectors, reaching $C_2$ requires the $b_0$-type factors (norm $3/2$, extent $4$; $v_*$ factors have $18/5<4$ and norms above $3/2$ lose strictly) to have asymptotically multiplicative extent.

### Required fixes

These concern the Description of the card and the README paragraph only; the Statement and its proof need no change.

1. Card Description and README "Consequence for S45660": replace "Showing $C^*>4$, which would close the Barnes–Wall route to EXT_3 and to the goal S43105" by a version that separates the two thresholds, e.g. "Showing $C^*>4$ would close the S45103 route to EXT_3 (and $C^*>4.2635$ the S45103 route to S43105)". As written it claims $C^*>4$ closes the route to S43105, which contradicts the $4.2635$ threshold stated in the same README.
2. Card Description: replace "The value $3.419$ itself is attained only if [[S45742]] holds" by "[[S45742]] would give $C^*\ge3.419$, so the cap is then sharp for two-term products" (or state the actual necessary condition: within this class, attaining $C_2$ needs $\xi(b_0^{\otimes m})=4^{m-o(m)}$, a weaker, extent-level form of S45742). The "only if" is not proved and is false as a logical implication from S45742's fidelity form.

### Optional fixes

1. In the proof of Theorem 2.2, say explicitly that $b\ne0$ excludes $N_j=0$, and that the $N_j=1$ two-term case is the stabilizer case by S45740(2).
2. In the consequence sentence, write "products of stabilizer and two-term vectors (up to Clifford unitaries)" to match the Statement; Clifford images are covered since $\xi$ and norms are invariant.
3. Note that the lattice hypothesis enters only through the norm gap S45740(1); the theorem does not need $b$ itself to lie in a lattice.
4. "Close the Barnes–Wall route" could say "the S45103 route", since [[S45102]] still turns any finite $C$ into S41800.

### Verdict

The Statement of S45741 is correctly proved: (a) submultiplicativity of unnormalised extent, (b) the per-factor bound with $(3/2)^{C_2}=4$ exactly and monotonicity in the norm, (c) multiplicativity of the norm, and (d) $C_2=3.41902\ldots$ all check. The Description overstates two consequences (required fixes 1 and 2), which are text in mutable sections and do not affect the theorem.

Correct

# 05-referee-s45743

## Referee report on S45743

Referee: fresh-context agent, 2026-12-03. Card: `ledger/cards/S45743-tensor-powers-of-0000-minus-plus-plus-plus-plus-force-BWX-exponent-at-least-log4-over-log1.5.md`. Proof: `README.md` of this directory, section 05 (Theorem 5.1), with Proposition 2.1 of section 02.

### Taken as given

- The Statements of [[S45740]] (in particular part 4: $b_0\in L_4$, $\|b_0\|^2=3/2$, $\xi(b_0)=4$), [[S43191]] (parts 1 and 2), [[S45661]] (with the tensor closure $L_n\otimes L_m\subseteq L_{n+m}$ from its proof), [[S45101]] (the recursive definition of $L_n$) and [[S2301]] ($\xi=\Lambda_S^2$).
- For (f): the Statements of [[S45741]] and [[S45103]], and the Statement of [[S43110]] (EXT_3).
- I also read the proof of S43191 (`attacks/auto-S43021-rank-two-fidelity/README.md`, sections 01 and 02) for its normalisation, and section 2 of `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md` for the use of $\Lambda_S$ on unnormalised vectors. Neither was re-refereed.

### Checks

**(a) $b_0$ is the $w$ of S43191, and the normalisations agree.** S43191 part 2 sets $w=|0^4\rangle-|{+}^4\rangle$, the same vector as $b_0$ in S45743, with the same sign and no scalar. In the S43191 proof, $F(f)=\max_\phi|\langle\phi|f\rangle|^2/\|f\|^2$ (section 01, Notation), so $F$ is scale invariant. Its Proposition 1.6 gives $\max_\phi|\langle\phi|w\rangle|^2=9/16$, and $(9/16)/(3/2)=3/8$. That matches $F=3/8$ only under this normalisation, so the convention is confirmed. The extent bound of part 2 is $\xi(w^{\otimes L})\ge(8/3)^L\|w\|^{2L}$. Recomputed: $\|w\|^2=2-2\operatorname{Re}\langle0^4|{+}^4\rangle=2-2\cdot2^{-2}=3/2$, so the bound is $(8/3\cdot3/2)^m=4^m$. In the alternative route of the proof, S43191 part 1 gives $F(\hat b_0^{\otimes m})=(3/8)^m$. Here $b_0$ has rank exactly 2, which the hypothesis $\chi\le2$ allows. The dual bound then gives the same value. Its derivation: write $v=\sum c_js_j$ with unit stabilizer states $s_j$. Then $\|v\|^2=\sum c_j\langle v|s_j\rangle\le\|c\|_1\max_s|\langle s|v\rangle|$, so $\xi(v)\ge\|v\|^4/(F(\hat v)\|v\|^2)=\|v\|^2/F(\hat v)$. This is the form in line 98 of the README. It gives $(3/2)^m/(3/8)^m=4^m$. **Confirmed.**

**(b) Upper bound.** $b_0=1\cdot|0^4\rangle+(-1)\cdot|{+}^4\rangle$ is a decomposition with $\ell_1$ norm 2, so $\xi(b_0)\le4$. A tensor product of stabilizer states is a stabilizer state, so tensoring decompositions gives submultiplicativity. Concretely, $b_0^{\otimes m}$ is a sum of $2^m$ product stabilizer states with coefficients $\pm1$, so $\xi(b_0^{\otimes m})\le(2^m)^2=4^m$. With (a), $\xi(b_0^{\otimes m})=4^m$ exactly. **Confirmed.** The floor in (d) uses only the lower bound; the upper bound is needed only for the equality in the Statement.

**(c) Membership and norm.** I redid both rather than rely only on S45740.
- In $L_1=\{(a,a+\varphi c)/\sqrt2\}$, the choice $a=\varphi$, $c=-1$ gives $(\varphi,0)/\sqrt2=\omega|0\rangle$ with $\omega=e^{i\pi/4}$. The choice $a=1$, $c=0$ gives $|{+}\rangle$.
- Tensor closure, by induction on $n$. For $x=(a,a+\varphi c)/\sqrt2\in L_n$ and $y\in L_m$, we get $x\otimes y=(a\otimes y,\ a\otimes y+\varphi\,c\otimes y)/\sqrt2$, with the first qubit of $x$ leading. Here $a\otimes y,c\otimes y\in L_{n-1+m}$, so $x\otimes y\in L_{n+m}$. The base case is $L_0\otimes L_m=\mathbb Z[i]L_m\subseteq L_m$, since each $L_m$ is a $\mathbb Z[i]$-module (by induction, as $i(a,a+\varphi c)=(ia,ia+\varphi(ic))$). This agrees with S45661.
- So $\omega^4|0^4\rangle=-|0^4\rangle\in L_4$ and $|{+}^4\rangle\in L_4$, hence $b_0\in L_4$ and $b_0^{\otimes m}\in L_{4m}$.
- Norms multiply under $\otimes$, so $\|b_0^{\otimes m}\|^2=(3/2)^m$.

**Confirmed.**

**(d) Limiting argument.** Apply BWX with $(A,C)$ to the nonzero vector $b_0^{\otimes m}\in L_{4m}$. This gives $4^m\le A(3/2)^{Cm}$, so $C\ge\frac{\log4}{\log(3/2)}-\frac{\log A}{m\log(3/2)}$ for every $m$. Since $A$ is fixed, $m\to\infty$ gives $C\ge\log4/\log(3/2)$. The numbers are $\ln4=1.386294$ and $\ln1.5=0.405465$, with ratio $3.41902$; check: $1.5^{3.41902}=e^{1.38629}=4.0000$. The old floor is $\ln3.6/\ln1.5=1.280934/0.405465=3.15917$. The hypotheses $A\ge1$, $C\ge1$ play no role. **Confirmed.**

**(e) Extent convention.** S2301 sets $\xi(v)=\Lambda_S(v)^2$, and its bounds take the form $\xi(v)\le c\,\|v\|^2$ for arbitrary, unnormalised $v$. The proof file of S2301 (Lemma 1.1 there) evaluates $\Lambda_S$ on unnormalised $v$ as the least $\ell_1$ norm of a coefficient vector over unit stabilizer states. Hence $\xi$ is homogeneous of degree 2, which is how the README (section 02, opening line) and S43191 part 2 use it. S43191 also takes $\xi$ from S2301. Its proof shows $\xi(\psi)\ge1/F(\psi)$ for unit $\psi$, and homogeneity turns this into the stated bound $(8/3)^L\|w\|^{2L}$. The BWX of S45100 likewise compares $\xi(b)$ with $\|b\|^{2C}$ for unnormalised lattice vectors. All conventions agree. **Confirmed.**

**(f) The Meaning paragraph.**
- *Floor raised from 3.159 to 3.419.* This is correct ((d) and S45661).
- *Sharpness via S45741.* S45741 says that every nonzero product $b=b_1\otimes\cdots\otimes b_m$ with each $b_j\in L_{n_j}$ a stabilizer vector or a two-term vector satisfies $\xi(b)\le\|b\|^{2C_2}$. So BWX holds on that class with $(A,C)=(1,C_2)$. No family drawn from the class can therefore force $C>C_2$, and $b_0^{\otimes m}$ attains $C_2$. The card's sentence is correct, given S45740's convention that two-term vectors are lattice vectors (sums of two stabilizer vectors of $L_n$). The cap does not cover lattice vectors that factor into pieces that are not themselves in $L_{n_j}$. The card's wording does not claim them, but line 104 of the README does (optional fix 1).
- *Windows.* By S45103, BWX with $(A,C)$ gives rank-extent of degree $C-1$, and EXT_3 (S43110) when $C\le4$. So the route to EXT_3 needs some admissible $C\in[3.419,4]$, as stated. For S43105 the upper end $4.2635$ is $1+3.2635$. The value $3.2635$ is the extent-degree threshold for $c_T\ge0.07$ in `attacks/auto-S43105-degree-thresholds/README.md#01-thresholds` (recorded as an attempt in the dossier of S43105). I did not re-check that threshold. The ledger cards it only at the integer degree 3, as EXT_3, S43110. The same window already appears in the refereed Descriptions of S45661 and S45741, so the card is consistent with the ledger (optional fix 2).

**Confirmed**, with the remarks above.

### Required fixes

None.

### Optional fixes

1. README section 05, Meaning, third bullet: "lattice vectors that are not products of two-term vectors" should read "lattice vectors that are not products of stabilizer and two-term vectors of the lattices $L_{n_j}$". A lattice vector whose tensor factors lie outside the lattices is not covered by S45741.
2. Card Meaning, third bullet: add that the upper end $4.2635$ comes from the extent-degree threshold $3.2635$ (`attacks/auto-S43105-degree-thresholds`) through S45103 (degree $C-1$). Only the integer case is carded, as EXT_3, S43110.
3. README section 05, Consequence: note that only the lower bound $\xi(b_0^{\otimes m})\ge4^m$ is used for the floor.
4. Check that the `proofs` anchor `#05-the-floor-c3419-run-59` resolves when `build.py` runs. The heading contains `$C^*\ge3.419$`, and I could not run the build to see its slug.

### Verdict

The card's Statement is proved by section 05. Membership, norm and the exact extent $4^m$ were recomputed by hand, and so was the limit $C\ge\log4/\log(3/2)=3.41902$. The normalisations of S43191 and S2301 match how they are used. The Meaning paragraph is accurate.

Correct
