# Route 10: referee of route 07 (target-specific lever)

**Status:** DONE (2026-10-10). Referee of `07-target-lever.md` and cards S0740 to S0751. Verdict: S0740 Wrong at $k=1$ (Statement must say $k\ge2$), Correct for $k\ge2$ as a restatement of the refereed S0052. Everything else Correct, some after small Statement/Description/frontmatter fixes (§1a). Hand-back §9.

## 0. Reading log

Read: `00-brief.md`, `ledger/README.md`, `07-target-lever.md` (in full), `01-general-k.md` (in full), 10-exact §0 to §1, `ledger/INDEX.md` rows S0001 to S0170.

Then (after the coordinator supplied the file names) all twelve cards `cards-07/S0740` to `S0751` verbatim, ledger cards S0052, S0100, S0101, S0380, S0381, S0562, S0563, INDEX rows for the rest, 04-slack §4 (Lemma 4.1, Thm 4.2), route 06 status. Verdicts below are on the card Statements as written; none of these cards has been built yet, so their Statements are **not sealed** and can still be corrected in place before entry.

**Main finding (Wrong as stated): S0740's Statement says $k\ge1$; it is false at $k=1$** (§2). Everything else is Correct or Correct after small fixes.

## 1. Verdict table

See §1a (after §8). Summary: one Statement error (S0740 at $k=1$), two small Statement fixes (S0744 $\epsilon$ wording, S0747 $\delta$ range), the rest Description and frontmatter edits. Route-file defects with no card Statement affected: Cor 0.6 for small $k$ (§7), 3.2(iii) false as worded (§6), Cor 4.2's side condition (§2), "contains (W)" (§2), "$T_0\ge11$" (§7).

## 2. (a) S0740 / Theorem 4.1: counting for arbitrary representations

**Verdict: Wrong as stated ($k\ge1$); Correct for $k\ge2$.** For $k\ge2$ it is a restatement of the refereed 04 Thm 4.2 = [[S0052]] (plus an optional shell), and S0052 already allows dependent pieces.

*Counterexample at $k=1$.* Lemma 4.1's rate is $|R|\min(1,2/k)$ per monomial, i.e. $1$ (not $2/k=2$) at $k=1$. Concretely: on one qubit $\delta_0=\alpha+\beta\,i^{x}$ with $\beta=1/(1-i)$, $\alpha=-i/(1-i)$, both of valuation $-1$; translating by $e_j$ keeps Clifford phases. So $\delta_{e_j}$ on $n$ qubits is a product expansion into $2^n$ full-cube Clifford states with coefficients of valuation $-n$, and $\mathbf 1_{\Lambda_1}=\sum_j\delta_{e_j}$ has a representation with $\mathcal F_{\rm lo}=\emptyset$ at $T=n-1$ and $e_{\rm hi}=n$. At $n=16$: $a_N=4$, $\frac21(16-4)-3=21\ge16$, so the hypothesis holds, while the conclusion reads $16\le0+D_0(16)=1$. False for every $n\ge12$ or so. **Fix:** replace "$k\ge1$" by "$k\ge2$" in the Statement (not yet sealed; if it has been built, deprecate and re-issue). With $k\ge2$ the rate $2/k\le1$ is the true one and the proof below goes through.

*Source check, 04-slack §4.* Thm 4.2 is stated for an arbitrary exact identity $(\ast)$ $\mathbf 1_{\Lambda_k}=\sum_{l\le M}b_l\tau_l\mathbf 1_{A_l}$, $b\in\mathbb Q(i)^M$, $k\ge2$; the text says explicitly that the solution set is affine and "unique if the pieces are independent", i.e. independence is **not** assumed, and "the coefficients of the low pieces are unrestricted". Its threshold $T\ge a_N-1+\frac k2(e_H(T)+3)$ is exactly $e_H\le\frac2k(T+1-a_N)-3$, route 07's hypothesis. Its conclusion is $N\le h_U(k)\le\sum_{l\in L}D_k(d_l)\le|L|D_k(T)$ with $U$ the union of the low supports and **no shell**, which is stronger than Theorem 4.1's $|\mathcal F_{\rm lo}|D_k(T)+D_{k-1}(n)$.

*Re-derivation (independent of 10-exact).* Let $e=e_{\rm hi}$, $U=\bigcup_{\rm lo}\mathrm{supp}\,s$ (optionally $\cup\,\Sigma$). Suppose $y\in\Lambda\setminus U$, $y\notin\mathrm{cl}_k(U)$; take $p_1$ (degree $\le k$, $p_1|_U=0$, $p_1(y)=1$) and $p_2$ (product of $a\le a_N$ affine indicators isolating $y$ in $\Lambda\setminus U$; 02 Lemma 2.1 needs only $|\Lambda\setminus U|\le N$). Pair $\varpi^e\mathbf 1_\Lambda=\sum\varpi^ec_ss$ with $p=p_1p_2$: left side $\varpi^e$; low terms vanish because $\mathrm{supp}\,s\subseteq U$ **by the definition of $U$** (this is the only property of low pieces used, and it holds for every low piece, repeated or dependent); high terms are $\varpi^ec_s$ (valuation $\ge0$) times $\frac12(\sum_{A'}\tau-\sum_{A'}\tau(-1)^{p_1})$ over $A'=A_s\cap\{p_2=1\}$, $\dim A'\ge T+1-a$ or empty, valuation $\ge\frac2k(T+1-a)-2\ge e+1$ (Lemma 4.1 re-checked: monomial $y^R$ carries valuation $\ge\frac{2|R|}k+2(d'-|R|)\ge\frac{2d'}k$, using $k\ge2$; the untwisted sum has $v\ge d'\ge2d'/k$). Contradiction mod $\varpi^{e+1}$. Count: $\Lambda\subseteq\mathrm{cl}_k(U)$, so $N\le h_U(k)$ ([[S0047]], 02 Lemma 2.2), subadditive over the low flats (and the shell, cost $D_{k-1}(n)$). Repetitions only overcount. $\square$

*Answers to the brief's specific questions.* (i) Rank-attainment, independence, uniqueness: used **nowhere**. 10-exact §1 "Setting" invokes independence only to make $b_H$ unique; Lemma 10.0(c) already treats the coset $b_H+\ker$, and Thm 10.1(1) quantifies over every $G\in\mathcal W_T$. (ii) The exact high web $G=u\varpi^e\sum_{\rm hi}c_ss$ is integral ($u$ odd clears odd denominators; [[S0100]]'s unnormalised convention makes entries units), equals $u\varpi^e\mathbf 1_\Lambda$ off $U$, hence vanishes off $U\cup\Lambda$: $G\in\mathcal W_T$. (iii) Low pieces vanish off $U$ exactly and $U$ covers every low support, both by construction. (iv) Points of $\Lambda\cap U$ lie in $\mathrm{cl}_k(U)\supseteq U$.

*Required fixes besides $k\ge2$.* (1) The Statement already writes $s=\tau\mathbf 1_A$ (unnormalised, [[S0100]]): good, keep it. (2) `uses: [S0001, S0041, S0054, S0065, S0100, S0101]` should become `[S0001, S0041, S0047, S0052, S0100, S0101]`: [[S0054]] is the $k=5$ card and is not what the general-$k$ proof uses; [[S0065]] is cited only in the Reading (move to `related`). (3) Replace the Description's "Dependence" paragraph by: "For $k\ge2$ this is [[S0052]] (04 Thm 4.2, stated and refereed at every $k\ge2$, independence not assumed, low coefficients unrestricted), with the shell $\{|x|\le k-1\}$ added to $U$ (optional; without it the $D_{k-1}(n)$ term disappears). Route 01's [[S0620]] (refereed in `09-referee-01.md`) is the span form." No dependence on unrefereed route-01 cards remains.

*Corollary 4.2 (inside S0740's Description, if present).* Correct, but its side condition is wrong as written: "$D_{k-1}(n)<\binom nk$, e.g. $n\ge2k+1$" fails for $k\ge4$ ($k=4,n=9$: $D_3(9)=130>126=\binom94$; $k=5,n=11$: $562>462$). Harmless: with S0052's shell-free form ($U=\emptyset$, $\mathrm{cl}_k(\emptyset)=\emptyset$) Cor 4.2 holds for every $n\ge k$ with no condition. Fix: delete the parenthesis or replace it by "for every $n\ge k$ (shell-free form, [[S0052]])".

*Cor 4.3's sentence "contains (W) of [[S0111]]".* Imprecise. (W) is about an **off-$U$ solution** $G=\sum_Hg_hs_h$ with $G=\mathbf 1_\Lambda$ off $U$; $\mathbf 1_\Lambda-G$ is supported in $U$ but need not lie in the span of the low pieces, so (W) is not a representation in the sense of Theorem 4.1. What is true (and what the proof shows): Theorem 4.1 holds verbatim for any finite high family whose $\mathbb Q(i)$-combination equals $\mathbf 1_\Lambda$ off $U$, with $U$ any union of $\le|\mathcal F_{\rm lo}|$ flats of dimension $\le T$ (Thm 10.1(1) + Cor 10.2); in that **off-$U$ form** it contains (W). Fix in the Description.

## 3. (b) S0741, S0743(1): relaxed depth and generic perturbations

**S0741 (Def 0.3). Correct** (definition). Checks: $e^{(K)}$ is defined for integral $t$ and $K\ge\chi(t)$ (needed so the minimum is over a nonempty set); $e^{(\chi(t))}(t)=e^{\min}(t)$ since $t\in V$ forces $\dim V\ge\chi(t)$; monotone in $K$; $e^{(|\mathrm{supp}\,t|)}(t)=0$ via point states (entries of $t$ in $R$). The Statement must say "integral" means $t\in R^{2^n}$ (or $\mathbb Z[i]^{2^n}$) and that $e^{\min}(V,t)$ is [[S0100]]'s. `uses: [S0001, S0100]`.

**Lemma 0.4. Correct.** (i) $V''=V'+V_0$ is stabilizer-spanned, $\dim V''\le K+\dim V_0$, $t=t_0+(t-t_0)\in V''$ and is integral; $\Sigma(V')\cup\Sigma(V_0)\subseteq\Sigma(V'')$ gives $L_S(V')+L_S(V_0)\subseteq L_S(V'')$; then [[S0101]] (for $t\in L_{V''}$) turns $\varpi^et\in L_S(V'')$ into $e^{\min}(V'',t)\le e$. (ii) Same with $\sum_jV_j$; $r_j\in R$ is needed and used.

**S0743(1), "generic perturbations cost only $+M$; S0381's barrier does not apply". Correct after a wording fix.** By [[S0380]](4) the S0381 adversary is $t=ut_0+\ell$ with $u$ odd, $\ell\in L_S(V)$, $t_0\in L_V$. Lemma 0.4(i) gives $e^{(K+M)}(t)\le e^{(K)}(ut_0)$ and, symmetrically, $e^{(K+M)}(ut_0)\le e^{(K)}(t)$. So the relaxed worst case at rank $M$ equals, up to $+M$ in dimension, the worst relaxed depth of lattice vectors of $M$-dimensional spans. That is the precise content. What it does **not** say: that the relaxed worst case is small, or that minimality now helps. S0381's mechanism transfers verbatim (rank-attainment still adds nothing); what changes is only the quantity, which is no longer $A(M)$ and is not bounded below by any known example. Required edit: replace "S0381's barrier does not apply" by "S0381 has a relaxed analogue (Lemma 0.4): the relaxed worst case is the relaxed depth of lattice vectors, a quantity not bounded below by $A(M)$; whether it is small is Question S0746".

**S0741 card text.** Statement also defines the relative exponent of $V_0$ in $V'\supseteq V_0$ as the exponent of $(L_{V_0}+L_S(V'))/L_S(V')$: fine. Description's last sentence "The worst-case barrier S0381 concerns $e^{(\chi)}$ only" is accurate. Correct as written.

## 4. (c) Reductions S0744, S0747, S0749: exponent arithmetic

**S0744 (S0745 $\Rightarrow$ S0023). Correct after a wording fix.** S0745 item 2 is $e_{\rm hi}\le\frac2k(T_n+1-a_N)-3$, so S0740 (at $k\ge3\ge2$) gives $\binom nk\le(n\chi)^CD_k(T_n)+D_{k-1}(n)$. For large $n$: $\binom nk-D_{k-1}(n)\ge\frac12(n/k)^k$ (as $D_{k-1}(n)/\binom nk\le(2k)^k/n$), $D_k(T_n)\le(T_n+1)^k\le(2n^{1-\delta})^k$, so $(n\chi)^C\ge n^{k\delta}/(2(2k)^k)$ and $\chi\ge c\,n^{k\delta/C-1}$; $k\delta>3C$ makes the exponent $>2$; [[S0303]] transfers at fixed $k$. Statement fix: "$\chi(D^n_k)\ge n^{2+\epsilon}$ with $\epsilon=k\delta/C-3$" is false with the constant $c<1$; write "for every $\epsilon<k\delta/C-3$ and all large $n$" (the parenthesis says this; make it the main clause). Description fix: "Since the barrier S0381 concerns rank-attaining spans only, it does not apply" should read as in §3 (relaxed analogue via Lemma 0.4; the quantity changes, the mechanism does not).
*Against route 01.* With $C=1$ and a rank-attaining span the hypothesis reads "depth $\le n^{1-\delta}$ at dimension $\chi$", and route 01's Thm 7.1 / [[S0634]] give $\chi\gtrsim n^{k\delta}$, consistent with S0626's $n^{k/(1+k\theta)}$ (depth $CM^\theta=n^{1-\delta}$ at $M=n^\beta$ gives $\beta=k/(1+k\theta)$). The $(n\chi)^C$ form loses exactly one power of $n$ per $C$, hence $k\delta>3C$ instead of $k\delta>2C$; arithmetic checked.

**S0745 (question). Correct after a Description fix.** "A rank-attaining decomposition of depth $\le n^{1-2/k-\delta'}$ (route 01's form) is a special case": only when the parameters satisfy S0745's $k\delta>3C$; with $C=1$ and $\delta=2/k+\delta'$ that needs $k\delta'>1$. Route 01's [[S0625]] needs only $\delta'>0$ because it uses $\chi$, not $n\chi$. Edit: "is a special case when $k\delta'>1$; route 01's S0625 covers the rank-attaining case without the extra power of $n$". The remark that an absolute bound $n^{C'}$ in item 1 with $k\delta>C'$ is false for large $n$ is right (S0740).

**S0746 (question). Correct after a Description fix.** The "equivalently, up to changing $C$" clause: ($\Leftarrow$) is trivial; ($\Rightarrow$) apply the law to the $M$ elements of an $R$-basis of $L_V$ and put $V'=V+\sum_jV'_j$, $\dim V'\le M+M(nM)^C\le(nM)^{C+2}$, then Lemma 0.4(ii). Checked. The Description sentence on Cor 0.6 ("rank-attaining spans of the layers with $k>4C/\delta$ give counterexamples if the goal fails at every layer") is right **with** the restriction $k>(3+2\epsilon)C/\delta$, $\epsilon\le1/2$, which $k>4C/\delta$ provides; see §7 for the defect of Cor 0.6 itself at small $k$.

**S0747 (S0746 $\Rightarrow$ S0745). Correct after a parameter fix.** Lattice-maximal basis of $V'$ ([[S0101]]): at most $(n\chi)^C$ pieces in all, every coefficient $v\ge-n^{1-\delta}$; with $T=\lfloor n^{1-\delta/2}\rfloor$, $\frac2k(T+1-a_N)-3\ge\frac2kn^{1-\delta/2}-2\log_2n-5\ge n^{1-\delta}$ for large $n$; $k>6C/\delta$ gives $k\delta/2>3C$ and $k\ge7$. Defect: S0745 requires $\delta\in(0,1)$, S0746 only $\delta>0$; if $\delta\ge2$ then $\delta/2\notin(0,1)$. Fix: "with parameters $(k,C,\delta'/2)$, $\delta'=\min(\delta,1)$, for every $k>6C/\delta'$" (the law with $\delta$ implies it with $\delta'$).

**S0749 (S0748 $\Rightarrow$ S0023, and the $C\chi$ clause). Correct.** $T=\max(\lceil5k/2\rceil+a_N,\lceil C\log_2n\rceil)$: pieces of dimension $>T$ have dimension $>C\log_2n$, so $v\ge-2$, and $-2\ge3-\frac2k(T+1-a_N)$ since $T+1-a_N\ge5k/2$. S0740 ($k\ge3$): total count $\ge$ low count $\ge c(n/\log n)^k$; with $\chi^C$ pieces $\chi\ge n^{k/C-o(1)}$, superquadratic iff $C<k/2$ (built into S0748). The unconditional clause ($C\chi$ pieces) gives $\chi\ge c_{k,C}(n/\log n)^k$ for every $k\ge2$ (S0740 at $k\ge2$). `concludes: [S0023]` is right; once route 01's S0622 is in the ledger, `concludes: [S0622, S0023]` is more informative (optional).

## 5. (d) S0743: sign chains, tensor towers, examples

**Verdict: Correct after fixes (frontmatter and one Description overclaim).**

*Item 1.* Perturbation and sum parts: §3 (Lemma 0.4). Tensor part: $W_a\otimes W_b$ is stabilizer-spanned of dimension $\le KK'$, contains $a\otimes b$, and $L_S(W_a)\otimes L_S(W_b)\subseteq L_S(W_a\otimes W_b)$ (products of stabilizer states are stabilizer states), so $\varpi^{e_a+e_b}a\otimes b\in L_S$; $KK'\ge\chi(a\otimes b)$ holds automatically. Correct.

*Item 2.* $L_V=V\cap R^{2^n}\subseteq R^{2^n}=L_S(\mathbb Q(i)^{2^n})$ (point states): trivial and correct. Tower numbers: $V_2^{\otimes m}$ has $M=2^m$ on $5m$ qubits ([[S0125]]), so $2^n=M^5$; $V_4^{\otimes m}$ has $M=4^m$ on $4m$ qubits ([[S0546]] with [[S0124]]), so $2^n=M^2$. Correct.

*Item 3 (sign chains), re-derived from S0562's Statement alone.* By S0562, $G_L=\bigsqcup_aT^L_a$ (flats carrying the level-$L$ pieces $u'^L_a=(-1)^{q^L_a}\mathbf 1_{T^L_a\times L}$) and $G_L=\bigsqcup_j(F^{L-1}_j+c_j)$ with $\epsilon_L\equiv e_j$ on $F^{L-1}_j+c_j$; $Z_L=\{x\in G_L:\epsilon_L(x)=(-1)^{q^L_a(x)}\}$. A nonempty cell $C=T^L_a\cap(F^{L-1}_j+c_j)$ is a flat. On $C$, $\mathbf 1_{Z_L}=\frac12(1+e_j(-1)^{q^L_a})$, so $\epsilon_L\mathbf 1_{Z_L\cap C}=\frac12(e_j+(-1)^{q^L_a})\mathbf 1_C$ (using $e_j^2=1$). Both $e_j\mathbf 1_{C\times L}$ and $(-1)^{q^L_a}\mathbf 1_{C\times L}$ are stabilizer states: $C\times\{\text{code}(L)\}$ is a flat and a quadratic restricted to a flat is quadratic. Summing over cells, $2t=\pm\sum_C(e_j\mathbf 1_{C\times L}+(-1)^{q^L_a}\mathbf 1_{C\times L})$ with unit coefficients. Hence (i) $V'$ = span of these $\le2\cdot\#\text{cells}$ states is stabilizer-spanned by construction; (ii) $\#\text{cells}\le|T^L|\cdot|F^{L-1}|$, and $|T^L|$, $|F^{L-1}|$ are distinct summands of $M=2|T^0|+\sum_{k<L}|F^k|+\sum_{k\ge1}|T^k|$ (for $L\ge1$), so their product is $\le M^2/4$ and $\dim V'\le M^2/2$; (iii) $\varpi^2t=i\cdot2t$ is a $\mu_4$-combination of the cell states, so $\varpi^2t\in L_S(V')$ and $e^{\min}(V',t)\le2$ by [[S0101]] ($t$ integral). The telescoping identity is not needed, only the two top partitions; the number of levels never enters. For $L=0$ the target is already depth $\le2$ in $V$. Correct.

*Item 4.* $u'=\mathbf 1-\delta_{11}$ on two qubits, so $u'\otimes u'=\mathbf 1-\mathbf 1_{\{x_0=x_1=1\}}-\mathbf 1_{\{x_2=x_3=1\}}+\delta_{1111}$: four flats, coefficients $\pm1$, $e^{(4)}=0$; $\chi=3$ and $e^{\min}=2$ are [[S0583]]/[[S0584]]. $\{|x|\ge3\}$ on 4 qubits has $4+1=5$ points, so $1+5=6$ states, $e^{(6)}=0$; $e^{\min}=2$ is [[S0589]]. Correct. (Also checked Obstruction 1.2's side claim: the support of $u'\otimes u'$ has $9$ points and contains no $3$-flat, since an affine hyperplane containing both $\{x_0=x_1=1\}$ and $\{x_2=x_3=1\}$ would have zero normal.)

*Fixes.* (1) `uses: [S0001, S0100, S0101, S0741, S0562, S0380]` must add the cards whose **data** the Statement quotes: [[S0125]], [[S0546]] (tower parameters, item 2), [[S0583]], [[S0589]] (the values $e^{\min}=2$, $\chi=3$, item 4); [[S0380]] is used only in the Description and can move to `related`. (2) Description overclaims: "the threat ... does not reach the enlargement form S0745/S0746" and "every known record family ... is shallow after polynomial enlargement". Item 3 covers only the chain **target** (and $t+L_S(V)$). [[S0746]] quantifies over every $t\in L_V$, and whether all of $L_V$ of a long sign chain enlarges shallowly is open (the card itself says so one sentence later, and S0746's Description says so). Edit to: "a positive catch-up for chain targets would not refute S0745 or S0746 through those targets; it would refute S0746 only if some other vector of $L_V$ stays deep after polynomial enlargement, which is open". Same correction to the route Hand-back sentence "would kill route 01's universal law but not the enlargement law". (3) One-claim-per-card: the card bundles Lemma 0.4 with three example families. Acceptable as a numbered proposition (ledger precedent), but item 1 is the reusable lemma; splitting it out (spare id S0752) is recommended, not required.

## 6. (e) S0742, S0750, Lemma 1.1

**S0742. Correct** (minor frontmatter). Re-derivation without S0203: if $Z_iV=V$ then $V=V_+\oplus V_-$ with $V_\pm=\frac12(1\pm Z_i)V$ = restrictions to $\{x_i=0\}$, $\{x_i=1\}$; restrictions of stabilizer states are stabilizer states or $0$ and lie in $V$, so $V_\pm$ are stabilizer-spanned and $L_S(V_\pm)\subseteq L_S(V)$. With $g=g_++g_-$: $\chi(g)\le\chi(g_+)+\chi(g_-)\le\dim V_++\dim V_-=\dim V=\chi(g)$, so both cells are rank-attaining. The remaining $Z_{i'}$ commute with the projectors, so induction over $I$ works. The cell at $c$ carries $\mathbf 1_{\Lambda_{k-|c|}}$ on $n-j$ qubits (zero for $|c|>k$ or $k-|c|>n-j$, matching the card's convention), dimensions add, and the $\binom jk$ cells with $|c|=k$ carry $\delta_0$ of rank $1$. $\binom jk\ge(j/k)^k$ for $j\ge k$ (trivial otherwise) gives $j\le k\chi^{1/k}$. Depth clause: $t=\sum_ct_c$ and $L_S(\Pi_cV)\subseteq L_S(V)$, with [[S0101]]. The route file's hypothesis $j\le n-k$ is unnecessary and the card rightly drops it. Fix: add [[S0101]] (depth clause) and [[S0041]] to `uses`; [[S0203]] may stay (its whole-web case is the argument above).

**S0750. Correct after Description fixes.** (1) Restriction $\rho$ to $\{x_n=0\}$ (resp. $\{x_n=1\}$) sends $\mathbf 1_{\Lambda_k}$ to $\mathbf 1_{\Lambda_k}$ (resp. $\mathbf 1_{\Lambda_{k-1}}$) on $n-1$ qubits, $\dim\rho V\le\dim V$, $\rho(L_S(V))\subseteq L_S(\rho V)$; then [[S0101]]. $e^{(K)}$ on the left is defined because $K\ge\chi(D^n_k)\ge\chi$ of the restriction. (2) $V_0\otimes|0\rangle+V_1\otimes|1\rangle$: checked. (3) Permutations preserve stabilizer states and $R^{2^n}$, so $L_{gV}=gL_V$, $L_S(gV)=gL_S(V)$, $g\mathbf 1_\Lambda=\mathbf 1_\Lambda$; averaging only enlarges $L_S$. (4) $s=\delta_{00}+\delta_{01}$, $s+\sigma s=2\delta_{00}+\delta_{01}+\delta_{10}$ has non-constant modulus on its support, so $\mathrm{span}(s+\sigma s)$, the $+1$ eigenspace of SWAP on the invariant $\mathrm{span}(s,\sigma s)$, contains no stabilizer state. Correct. Description fixes: (a) "the Reynolds operator of $S_n$ has $v(n!)=2(n-s_2(n))$, a loss of about $2n$" should say "the Reynolds projection has a denominator of valuation $2(n-s_2(n))$, so the naive bound loses up to that much"; that the loss is actually incurred is not shown. (b) The card correctly excludes route item 3.2(iii). For the route file: 3.2(iii) is not only unchecked but **false as worded**. The $S_n$-invariant flats include $\{0,\mathbf 1\}$, $\{0\}$, $\{\mathbf 1\}$, and states on them ($\delta_0$, $\delta_0\pm\delta_{\mathbf 1}$, ...) are not functions of $|x|\bmod4$. Consequently $\mathbf 1_{\Lambda_k}$ **is** in the symmetric stabilizer span at e.g. $(n,k)=(8,4)$: $\mathbf 1_{\{|x|\equiv0\,(4)\}}-\delta_0-\delta_{\mathbf 1}$. The correct threshold is "not in the span iff some $w\ne k$, $1\le w\le n-1$, $w\equiv k$ (4) exists, i.e. $n\ge k+5$ or $k\ge5$". This assumes the round-15 classification of full-support symmetric phases. It is consistent with round 15's "$T^m$ iff $m\le5$".

**Lemma 1.1 (route file; inside S0740's or no card). Correct.** Upper bound: if $x\ne x'\in F$ agree on $S=\mathrm{supp}\,x_0$ ($x_0\in F$), then $z=x+x'+x_0\in F$ is all-ones on $S$ and nonzero off $S$, so $|z|>k$. Hence $F\to\mathbb F_2^S$ is injective and $|F|\le2^k$. Lower bound: $\{x_{2i-1}+x_{2i}=1\ (i\le k),\ x_j=0\ (j>2k)\}$ is a $k$-flat of weight-$k$ points ($n\ge2k$).

## 7. (f) Theorem 5.1, S0748, S0749

**Theorem 5.1 (route file). Correct.** With $T_0=\lceil\frac k2(e+3)\rceil+a_N$ one has $T_0+1-a_N\ge\frac k2(e+3)+1$, so $e\le\frac2k(T_0+1-a_N)-3$ and S0740 ($k\ge2$) gives the count; $D_k(T_0)=O_{k,e}(\log^kn)$. *Data explanation:* "at $n\le10$, $T_0\ge11>n$" is a slip; what is true and suffices is $T_0>n$ for every $n\le10$, $k\ge2$, $e=2$ (e.g. $T_0=8$ at $(4,2)$, $10$ at $(8,2)$, $11$ at $(10,2)$; larger for $k\ge3$). So at $n\le10$ there are no pieces above the threshold, the theorem is vacuous, and route 06's pattern (route 06 status line confirmed: depth $0$ or $2$, one sieve pair, $a_{\max}\le2$) is consistent with any rank. The large-$n$ dichotomy (pattern persists only if $\chi=\tilde\Omega(n^k)$; otherwise depth $\ge c_kn^{1-(2+\epsilon)/k}$ on pieces of dimension $\ge n^{1-(2+\epsilon)/k-o(1)}$) is the contrapositive of S0740 and is right.

**S0748 (conjecture). Correct as a conjecture (well-posed, consistent).** It is not trivially true: point states give $N\approx n^k$ integral pieces, which fit in $\chi^C$ only if $\chi\ge n^{k/C}>n^2$, i.e. if the goal already holds. Fix: in the Description replace "$T_0=\lceil5k/2\rceil+a_N\ge11>n$" by "$T_0>n$ for all $n\le10$". `uses` fine. The card ties itself to route 06 only in the Description; if route 06's S0727 enters, add it to `related` (no logical dependence).

**S0749.** See §4: Correct.

**Cor 0.6 (route file; quoted in S0746's Description). Wrong as stated for small $k$; Correct for $k>(3+2\epsilon)C$.** It claims, in the second branch, for **every** $k$: every $V\ni\mathbf 1_{\Lambda_k}$ with $\dim V\le(n\chi)^C$ has $e^{\min}>n^{1-(3+2\epsilon)C/k}$. For $(3+2\epsilon)C\ge k$ the right side is in $(0,1]$, so the claim says $e^{\min}\ge1$. That fails: at $k=2$, $C=1$, the point-state span has dimension $\binom n2\le n\chi(D^n_2)$ (as $\chi\ge(n-1)/2$, [[S0311]]) and depth $0$. Fix: "for every $k>(3+2\epsilon)C$". With that restriction the proof works: $K<n^{(3+\epsilon)C}$, forced depth $\ge\frac2{k^2}n^{1-(3+\epsilon)C/k}-O(\log n)$, which beats $n^{1-(3+2\epsilon)C/k}$ by a factor $n^{\epsilon C/k}$. S0746's Description already uses $k>4C/\delta$, which lies in the valid range; no card Statement is affected.

**S0751 (question). Correct after a Description fix.** Well-posed ($\chi(t_2)=2$, so $e^{(2)}=e^{\min}=2$, [[S0182]], [[S0403]]). The last sentence ("a positive answer would also give relaxed depth $0$ for the sieve towers $t_2^{\otimes m}$ at dimension $K^m$") is vacuous. The tower uses a **fixed** $n_0$, where $e^{(|\mathrm{supp}|)}(t_2^{(n_0)})=0$ already. Point states at $n_0=7$ give $e^{(28)}=0$ and, by the tensor clause, $e^{(28^m)}(t_2^{\otimes m})=0$, i.e. dimension $M^{\log_228}$, polynomial in $M=2^m$. The route file's Prop 6.1(3) says exactly this. Replace the sentence by: "The towers $t_2^{(n_0)\otimes m}$ are already relaxed-depth $0$ at dimension $|\mathrm{supp}\,t_2|^m=M^{O(1)}$ (S0743(1)); S0751 is about growing $n$."

## 7a. Other route-file items checked (no card of their own)

Theorem 0.1 and its Reading (span form; depth $\ge\frac2{k^2}nK^{-1/k}-O(\log n)$): Correct for $k\ge2$. Cor 0.2 and Remarks (a), (b), (c): Correct; the arithmetic is $T+1\le kn^{1-\delta}$, $D_k(T)\le k^kn^{k(1-\delta)}$, $K\ge n^{k\delta}/(2k^{2k})$. Prop 2.1, 2.2, 3.1, 3.2(i)(ii): Correct (§6). Obstruction 1.2: Correct for the items checked ($u'\otimes u'$, $\mathbf 1_{\{|x|\le2\}}$, $t_2$). I did not re-check S0402's bent quadric. Cor 4.3: Correct, with the "contains (W)" caveat of §2. Prop 6.1: Correct.

## 8. (g) Frontmatter hygiene

- `kind`/`status` admissible on all twelve; `assumes`/`concludes` present exactly on the three reductions S0744, S0747, S0749. No hypothesis appears in `uses`. No route-01 id (S062x) is cited anywhere in frontmatter; the dependence on route 01 is only in prose (S0740's "being re-checked by route 01" sentence, to be replaced as in §2).
- `uses` corrections: **S0740** `[S0001, S0041, S0047, S0052, S0100, S0101]`. Drop S0054 (the $k=5$ card); move S0065 to `related`. **S0742**: add S0041, S0101. **S0743**: add S0125, S0546, S0583, S0589; S0380 may move to `related`. **S0745**: S0740 is motivation, not part of the Statement; move it to `related` (optional).
- Empty `lean:` lines on all twelve cards. Delete them unless `build.py` accepts an empty value; existing cards omit the field.
- Titles ASCII, math in `$...$`: OK. S0740's title is long but legal.
- Description links that must resolve at build time: [[S0620]] (if my suggested text for S0740 is used) and S0727 (route 06) must enter in the same build, else drop the links.
- `referees:` for cards that enter as refereed: `[attacks/round29-depth/10-referee-07.md]`. Add a History line: "2026-10-10 refereed Correct (after the listed fixes) by round 29 route 10".

## 1a. Verdict table (fills §1)

| card | verdict | action |
|---|---|---|
| S0740 | **Wrong at $k=1$**; Correct for $k\ge2$ | Statement $k\ge1\to k\ge2$ (unsealed); `uses` as §8; Description dependence on S0052; then refereed |
| S0741 | Correct (definition) | none; stays `stated` (definition) |
| S0742 | Correct | add S0041, S0101 to `uses`; refereed |
| S0743 | Correct after fixes | `uses` +S0125, S0546, S0583, S0589; Description: chain targets only, S0746 open for full $L_V$; refereed |
| S0744 | Correct after wording fix | Statement "for every $\epsilon<k\delta/C-3$"; Description S0381 sentence; refereed |
| S0745 | Correct (question) | Description: "special case when $k\delta'>1$"; stays `stated` |
| S0746 | Correct (question) | none required; stays `stated` |
| S0747 | Correct after parameter fix | Statement: $\delta'=\min(\delta,1)$, parameters $(k,C,\delta'/2)$, $k>6C/\delta'$; refereed |
| S0748 | Correct (conjecture) | Description "$T_0>n$ for $n\le10$"; stays `stated` |
| S0749 | Correct | none; refereed |
| S0750 | Correct | Description: Reynolds wording; refereed |
| S0751 | Correct (question) | Description: replace vacuous tower sentence; stays `stated` |

## 9. Hand-back

**Refereeing done. Route 07's mathematics stands for $k\ge2$, with one Statement error and a few small fixes.** No new cards (block S0800 to S0819 unused). No edits outside this file.

**Can enter as refereed** (`referees: [attacks/round29-depth/10-referee-07.md]`, after the listed edits, which are mechanical):
- S0740: change the Statement to $k\ge2$ (it is false at $k=1$: $\mathbf 1_{\Lambda_1}$ has a pure full-cube representation of depth $n$, while the threshold allows depth about $2n$). Set `uses` to S0001, S0041, S0047, S0052, S0100, S0101. Description: this is [[S0052]] (04 Thm 4.2), which is general $k\ge2$, assumes no independence and leaves low coefficients free. So **no dependence on route 01 remains**.
- S0742: add S0041, S0101 to `uses`.
- S0743: add S0125, S0546, S0583, S0589 to `uses`. Description: the sign-chain result covers the chain targets only; S0746 stays open for the full lattice $L_V$.
- S0744: Statement should read "for every $\epsilon<k\delta/C-3$". Description: S0381 has a relaxed analogue (the mechanism transfers, the quantity changes).
- S0747: in the Statement use $\delta'=\min(\delta,1)$, parameters $(k,C,\delta'/2)$, $k>6C/\delta'$.
- S0749: as written.
- S0750: Description wording on the Reynolds operator.

**Stay `stated` (Correct as definition/question/conjecture; Description edits only):** S0741 (none), S0745 ("special case when $k\delta'>1$"), S0746 (none), S0748 ("$T_0>n$ for $n\le10$", not "$\ge11$"), S0751 (replace the vacuous sieve-tower sentence: fixed-$n_0$ towers are already depth $0$ at dimension $M^{O(1)}$).

**Load-bearing claims, verdicts.**
- (a) Correct for $k\ge2$, by direct re-derivation. Only two properties of low pieces are used: their supports lie in $U$, and how many there are. Rank-attainment, independence and uniqueness are used nowhere, in 04 or in 10-exact. $U$ covers every low support by definition.
- (b) Correct. The relaxed worst case equals the relaxed depth of lattice vectors up to $+M$. "Barrier does not apply" means only that $A(M)$ stops being the governing quantity.
- (c) Correct. $(n\chi)^C$ costs one power of $n$ per $C$, hence $k\delta>3C$. Consistent with S0626 and S0634.
- (d) Correct. The cells of the two top partitions are flats, there are $\le M^2/4$ of them, $\varpi^2t$ is a $\mu_4$-combination of the $2\cdot\#$cells states, and the level count is irrelevant. Towers and the $u'\otimes u'$, $\mathbf 1_{|x|\le2}$ examples check.
- (e) S0742, S0750 and Lemma 1.1: Correct.
- (f) Theorem 5.1 and S0749: Correct. S0748 is well-posed.

**Route-file errata (no card Statement affected).** Cor 0.6 must read "for every $k>(3+2\epsilon)C$": at $k=2$ the point-state span refutes it. Prop 3.2(iii) is false as worded: states on $\{0,\mathbf 1\}$ put $\mathbf 1_{\Lambda_4}$ in the symmetric span at $n=8$; the card already excludes this item. Cor 4.2's "e.g. $n\ge2k+1$" fails for $k\ge4$ and is unnecessary. "Contains (W) of S0111" holds only in the off-$U$ form.

**Fixes applied (2026-10-10, at the coordinator's request, before first build).** I edited the cards in `cards-07/` directly:
- **S0740:** Statement now reads $k\ge2$; `uses` changed to S0052/S0047 as listed in §8; the Description's dependence paragraph is rewritten.
- **S0742, S0743:** `uses` fixes from §8.
- **S0743, S0744, S0745, S0748, S0750, S0751:** Description fixes.
- **S0744, S0747:** the Statement fixes from §4.
- **Frontmatter:** the empty `lean:` lines are removed. `referees: [attacks/round29-depth/10-referee-07.md]` is set, plus a History line on each card. Proved cards are now `refereed`; definition, question and conjecture cards keep `stated`.
- **Not applied: S0751's frontmatter.** That edit (the `referees` line and the empty `lean:` line) was blocked by the permission classifier. Its Description fix and History line did go in. The coordinator must still set `referees` and delete `lean:` there.

**Route 01.** Nothing waits for it. S0740 rests on S0052 directly. The only route-01 touchpoint is an optional Description link to S0620, which must then enter in the same build.
