# Route 09: referee of route 01 (general-k reduction)

**Status:** DONE (2026-10-10, second pass). Referee of `01-general-k.md` and `cards-01/S0620`-`S0634`: every proved result re-derived and Correct, none Wrong. All fifteen card files read (second pass, §11): the eleven proved cards are set to `refereed` with this file as referee; the four conjecture/question cards stay `stated`. No Statement needs changing (S0628 included).

## 0. Sources read

Brief §"coordinator's observation"; `ledger/README.md`; `01-general-k.md` in full; `round24-k5/04-slack.md` §4; cards S0041, S0052, S0100, S0103 (more below as read). **Access limitation:** this session has no Glob/Grep tool and Bash is forbidden, so the folder `cards-01/` could not be listed. Three card files were found by guessing slugs and inspected literally: `S0620-layer-depth-inequality-every-k.md`, `S0629-goal-failure-cheap-at-all-layers.md`, `S0630-dichotomy-goal-or-deep-polynomial-spans.md`. For the other twelve I referee the corresponding statement in `01-general-k.md` (its §8 maps card to result) and say what frontmatter each card must have; the coordinator must compare each card's literal Statement with the route-file statement verified here (§9).

## 1. The closure theorem at general k (04 Thm 4.2, Lemma 4.1, S0052 wording)

**Lemma 4.1 at general $k\ge2$: re-derived, Correct.** On a $d'$-flat in coordinates $y\in\{0,1\}^{d'}$, $\tau(-1)^P$ is the product of factors $1+(i^{\ell_j}-1)y_j$ (non-constant term: $v\ge1$, one variable), $1-2m$ for monomials of $q'$ ($v=2$, at most $2$ variables) and $1-2m$ for monomials of $P$ ($v=2$, at most $k$ variables). Each non-constant term has $v\ge(\#\text{variables})\cdot\min(1,2/k)$; multiplying out with $y_j^2=y_j$, a monomial $y^R$ has $|R|\le$ the total variable count, so its coefficient has $v\ge2|R|/k$ ($k\ge2$). With $v(\sum_yy^R)=2(d'-|R|)$ and $2\ge2/k$, every term has $v\ge2d'/k$. No use of $k=5$.

**Thm 4.2 at general $k\ge2$: re-derived, Correct, threshold $T\ge a_N-1+\frac k2(e_H(T)+3)$.** The high term is $\frac12(\sum_{A'}\tau-\sum_{A'}\tau(-1)^{p_1})$, of valuation $\ge\lceil2d'/k\rceil-2$, $d'\ge T+1-a$, $a=\lceil\log_2|\Lambda\setminus U|\rceil\le a_N$. The contradiction needs $\frac2k(T+1-a)-2\ge e+1$, i.e. $T\ge a-1+\frac k2(e+3)$, implied by $T\ge a_N-1+\frac k2(e+3)$. Low terms vanish since $p_1|_U=0$; the left side is exactly $\varpi^e$. The count $N\le h_U(k)\le\sum_{l\in L}D_k(d_l)$ is $k$-generic (S0047). Degenerate cases ($\Lambda\subseteq U$, $A'_l=\emptyset$) are harmless.

**Comparison with S0052's wording.** The card states $T\ge\log_2N+\frac k2(e+3)$. Since $a_N-1<\log_2N$, the card's hypothesis implies the 04-text hypothesis: the 04 text is the sharper theorem, and S0620's Statement (threshold $a_N-1+\lceil\frac k2(e+3)\rceil$) rests on it, not on the card's sentence. This is legitimate (the card's `proofs:` is that text, refereed by `round24-k5/07-referee-04.md`, and I re-derived it), but the citation should be explicit. **Fix (History only):** add to S0052 the line route 01 proposes ("the proof in 04 §4 gives $T\ge a_N-1+\frac k2(e_H+3)$ at every $k\ge2$; used in S0620"). Had S0620 used the card's wording, its threshold would be $\lceil\log_2N+\frac k2(e+3)\rceil$, one larger at most; nothing downstream changes.

## 2. Cor 10.2 at general k (Lemma 10.0, Thm 10.1)

Source: `round24-k5/10-exact.md` §1 (Def 10.0, Lemma 10.0, Thm 10.1, Cor 10.2). The card S0054 states only the $k=5$ consequence, so any general-$k$ use rests on the proof text, which I re-derived.

- **Lemma 10.0** has no $k$. In (b), $\varpi^{e^\ast_T}g$ has entries in $R$; multiplying by an odd integer (a unit of $R$) clears odd denominators and lands in $\mathbb Z[i]^H$, value $u\varpi^{e^\ast_T}$ ($u$ a unit) at each $y\in\Lambda\setminus U$, and $0$ off $U\cup\Lambda$. So $\nu_T(y)\le e^\ast_T\le e_H(T)$. Correct.
- **Thm 10.1(1) at general $k$.** $G\in\mathcal W_T$ vanishes off $U\cup\Lambda$, so $\sum_xG(x)p_1(x)p_2(x)=G(y)$ ($p_1|_U=0$, $p_2$ kills $(\Lambda\setminus U)\setminus y$). Each high term is $g_h\in\mathbb Z[i]$ times a Lemma-4.1 sum: $v\ge\lceil2d'/k\rceil-2\ge\frac2k(T+1-a)-2$. If $v(G(y))\le\frac2k(T+1-a)-3$ the right side has strictly larger valuation: contradiction. Correct at every $k\ge2$.
- **Cor 10.2 at general $k$.** Since $a\le a_N$, $\nu_T(y)\le\frac2k(T+1-a_N)-3$ implies the hypothesis of Thm 10.1(1), so $\Lambda\setminus(U\cup\mathrm{Deep}_T)\subseteq\mathrm{cl}_k(U)$, and $N\le|\mathrm{Deep}_T|+h_U(k)$ with $h_U(k)\le\sum_{\rm low}D_k(d_l)\le MD_k(T)$ (S0047). The shell is optional. Only the last sentence of Cor 10.2 is $k=5$. Correct.

**Consequence for frontmatter.** S0621 and S0625 use the general-$k$ Thm 10.1/Cor 10.2; the card S0054 is the ledger citation of that text, so they must list S0054 (and S0047, S0052) in `uses:`, and their Description must say that the general-$k$ form is the proof text of `10-exact.md` §1 re-derived in `01-general-k.md` §1 and here. S0620 does not need S0054.

## 3. S0620: a basis attaining e_min with all coefficients of valuation >= -e

By S0100, $e(B,t)=\max(0,-\min_{s\in B}v(c_s))$ runs over **all** coefficients of $t$ in $B$, low and high alike, and $e^{\min}(V,t)=\min_Be(B,t)$ over stabilizer bases $B\subseteq\Sigma(V)$. $\Sigma(V)$ is finite, so the minimum is attained; every coefficient of $\mathbf 1_{\Lambda_k}$ in that $B$ has $v\ge-e$ (S0101 not needed). Pieces are $\tau\mathbf 1_A$ with $\mu_4$-valued $\tau$ and coefficients in $\mathbb Q(i)$ (as $V\subseteq\mathbb Q(i)^{2^n}$): the setting $(\ast)$ of 04 §4. So $e_H(T)\le e$ for every $T$, and at the integer $T_e=a_N-1+\lceil\frac k2(e+3)\rceil$ Thm 4.2 gives $N\le|L|D_k(T_e)\le MD_k(T_e)$.

Second display: $D_k(T)\le(T+1)^k$ (a $j$-subset of $\{1,\dots,T\}$, $j\le k$, maps injectively to its increasing list padded with $0$'s, a word in $\{0,\dots,T\}^k$); $N\ge(n/k)^k$; $a_N\le\log_2N+1\le k\log_2n+1$. So $(n/k)^k/M\le(T_e+1)^k$, $T_e+1\le k\log_2n+2+\frac k2(e+3)$, whence $e\ge\frac2k(\frac n{kM^{1/k}}-k\log_2n-2)-3$. $\mathbf 1_{\Lambda_k}$ is $0/1$, so $\mathbf 1_{\Lambda_k}\in L_V$ and S0103 gives $e^{\min}\le a_{\max}$. Frontmatter: `uses: [S0004, S0041, S0052, S0100, S0103]`, all definitions or refereed; kind theorem, status proved, ASCII title, Statement in `$...$`. **S0620: Correct.**

## 4. Elementary bounds (D_k(T), binomials, M D_k(T), shell cost)

- $D_k(T)\le(T+1)^k$ for integers $T\ge0$: §3 (padding injection). Correct.
- $\binom nk\ge(n/k)^k$ for $1\le k\le n$: $\binom nk=\prod_{j<k}\frac{n-j}{k-j}$ and $\frac{n-j}{k-j}\ge\frac nk$. Correct.
- **Cor 2.2 / S0621 count.** Assume $M\le n^{2+\epsilon}$, $0\le\epsilon$, $\epsilon/k<\epsilon'<1-\frac2k$, $\beta:=1-\frac2k-\epsilon'>0$, integer $0\le T\le n^\beta$. If $T\ge1$ then $T+1\le2T\le2n^\beta$ and
$\frac{MD_k(T)}N\le n^{2+\epsilon}2^kn^{k\beta}\frac{k^k}{n^k}=(2k)^kn^{2+\epsilon+k-2-k\epsilon'-k}=(2k)^kn^{\epsilon-k\epsilon'}$. If $T=0$: $\frac MN\le k^kn^{2+\epsilon-k}\le(2k)^kn^{\epsilon-k\epsilon'}$ because $k\epsilon'\le k-2$. So the bound holds on the whole range, uniformly in $T$, and tends to $0$ since $\epsilon<k\epsilon'$. Correct. (The constraints force $\epsilon<k-2$, so $k\ge3$; at $k=2$ the range is empty. Correct.)
- **Depth clause of Cor 2.2.** If $e\le\frac2k(T+1-a_N)-3$ then $\frac k2(e+3)\le T+1-a_N\in\mathbb Z$, so $\lceil\frac k2(e+3)\rceil\le T+1-a_N$, i.e. $T_e\le T$, and S0620 gives $N\le MD_k(T_e)\le MD_k(T)$, contradicting the count once $(2k)^kn^{\epsilon-k\epsilon'}<1$. (Negative $T$ make the claim vacuous since then the bound is $<0\le e$.) Last line: at $T=\lfloor n^\beta\rfloor$, $\frac2k(T+1-a_N)-3\ge\frac2kn^\beta-\frac2k(k\log_2n+1)-3\ge\frac2kn^\beta-2\log_2n-5\ge\frac1kn^\beta$ for $n\ge n_1(k,\epsilon')$. Correct. Note: the depth clause is a consequence of S0620 alone; the deep-points clause needs Cor 10.2 (§2).
- **Shell cost.** $D_{k-1}(n)\le(n+1)^{k-1}\le(2n)^{k-1}$ and $N\ge(n/k)^k$ give $D_{k-1}(n)/N\le2^{k-1}k^k/n\le(2k)^k/n$, i.e. $D_{k-1}(n)\le(2k)^kN/n$. Correct.
- **$T_e+1\le\max(10k\log_2n,\ kCM^\theta)$ (Thm 3.1).** $T_e+1\le a+b$ with $a=k\log_2n+2+\frac{3k}2$, $b=\frac k2CM^\theta$, and $a+b\le2\max(a,b)$. For $n\ge2$, $k\ge2$: $2a=2k\log_2n+4+3k\le2k\log_2n+2k\log_2n+3k\log_2n\le10k\log_2n$, and $2b=kCM^\theta$. Correct (route 01's intermediate inequality "$k\log_2n+4k\le5k\log_2n$" is a different grouping; the conclusion stands).

## 5. Explicit exponents (S0626, S0628, S0633, S0634), and S0623, S0625

**S0626 (Thm 3.1).** $M=\chi(D^n_k)=\chi(\mathbf 1_{\Lambda_k})$ (positive multiple). Some rank-attaining $V$ attains $e:=e^{\min}(\mathbf 1_{\Lambda_k})$ (finitely many spans); $\mathbf 1_{\Lambda_k}\in\{0,1\}^{2^n}$ with $\chi=M$, so $e\le A_{01}(M)\le CM^\theta$ (S0585). S0620 with §4's bound: if $10k\log_2n$ is the max, $(n/k)^k\le M(10k\log_2n)^k$, so $M\ge(n/(10k^2\log_2n))^k$; otherwise $(n/k)^k\le M(kCM^\theta)^k$, so $M^{1+k\theta}\ge(n/(k^2C))^k$. The displayed minimum is right for all $n\ge\max(k,2)$. Exponent: $\frac k{1+k\theta}>2\iff\theta<\frac12-\frac1k$; $\frac k{1+k\theta}-2=\frac{k-2-2k\theta}{1+k\theta}=\epsilon_k(\theta)$; for $\epsilon<\epsilon_k(\theta)$ both terms of the min exceed $n^{2+\epsilon}$ eventually ($\epsilon_k(\theta)\le k-2$, so the log term is fine). At $k=5$: $\theta<3/10$, $\epsilon_5=\frac{3-10\theta}{1+5\theta}$, consistent with S0587/S0111. Transfer: S0303 with $\alpha=k/(1+k\theta)$ (S0302 holds at every $k\le n$). "Hypothesis only for large $M$": $A_{01}(M)\le A(M)\le M\log_2M$ (S0585, S0392, S0103), so $C'=\max(C,M_0\log_2M_0)$ works. **Correct.** If the card claims $\chi(T^{\otimes m})=\Omega(m^{k/(1+k\theta)})$ only for $\theta>0$ and treats $\theta=0$ via S0633, that is right; at $\theta=0$ the min gives $\Omega((n/\log n)^k)$, which transfers either through S0303 with any $\alpha<k$ or, without loss, through S0302 and monotonicity as in S0633.

**S0628 (Cor 4.1).** For $\theta\in(0,\frac12)$ and $\alpha<1/\theta$ pick $k$ with $k/(1+k\theta)>\alpha$ and $k>2/(1-2\theta)$ (possible: $k/(1+k\theta)\uparrow1/\theta$). Then S0626 and S0303 give $\chi(T^{\otimes m})=\Omega(m^{k/(1+k\theta)})$, hence $\ge m^\alpha$ for large $m$. $\theta=0$: every $\alpha$ by S0626 at $k>\alpha$. The condition $k>2/(1-2\theta)$ is exactly $\theta<\frac12-\frac1k$ and forces $k\ge3$; it gives the goal, while $\alpha$ near $1/\theta$ needs larger $k$. **Correct**, provided the card's Statement does not attribute "$\alpha<1/\theta$" to a single $k>2/(1-2\theta)$ (the route file states it correctly: "any $k>2/(1-2\theta)$" for the goal, "$k\to\infty$" for the exponent). Cor 4.2 (subpolynomial law gives $m^{\omega(1)}$): Correct.

**S0633 (Thm 6.1).** $M\le N\le n^k$ and $A_{01}(1)=0$ (a rank-1 $0/1$ vector is $\mathbf 1_A$, coefficient $1$), so $e\le Ck\log_2n+C'$ (also when $M=1$). $T_e+1\le k\log_2n+2+\frac k2(Ck\log_2n+C'+3)$; bounding $2$, $k$, $\frac k2(C'+3)$ by their multiples of $\log_2n\ge1$ gives $\le[2+\frac k2(2+Ck+C'+3)]\log_2n=c_k\log_2n$ with $c_k=2+\frac k2(Ck+C'+5)$. Then $(n/k)^k\le M(c_k\log_2n)^k$. Transfer: $n=\lfloor m/4\rfloor+1$, $4n-4\le m$, S0302 and monotonicity give $\chi(T^{\otimes m})\ge\chi(D^n_k)\ge(m/(4kc_k\log_2(m/4+1)))^k$. **Correct.** Reduction fields: S0157 ($e^{\min}(t)\le C(1+\log_2\chi(t))$ for integral $t$) implies the hypothesis with $C'=C$; concluding S0045 ($k=5$), S0622 and S0023 is right.

**S0634 (Cor 7.2).** With $e\le Cn^aM^b$ in place of $CM^\theta$: second case $(n/k)^k\le M(kCn^aM^b)^k$, so $M^{1+kb}\ge(n^{1-a}/(k^2C))^k$. Exponent $k(1-a)/(1+kb)\uparrow(1-a)/b$; $(1-a)/b>2\iff a+2b<1$ (which also forces $a<1$, so the first term is positive). "For large $n$" is needed because the hypothesis is only for large $n$. **Correct.** Remarks 7.3: correct (see §8 for the $V_4$ citation); the "linear bound gives nothing" remark is right: with $f=Cn$ the bracket of Thm 7.1 is $\ge\frac k2Cn\ge\frac nk$ as soon as $C\ge2/k^2$, so the inequality already follows from $M\ge1$. It is a remark, not a card claim.

**S0623** ($\exists k\ge3$ fixed with $\chi(D^n_k)\ge n^{2+\epsilon}$ for large $n$ $\Rightarrow$ S0023): S0303 with $\alpha=2+\epsilon$, then $\Omega(m^{2+\epsilon})\ge m^{2+\epsilon/2}$ eventually. **Correct.**

**S0625 (Prop 3.2).** If $M=\chi<n^{2+\epsilon}$, $\epsilon<k\epsilon'$, then §4's count gives $MD_k(T)<N$ for large $n$ uniformly in $T\le n^\beta$, so Cor 10.2 (general $k$, §2) gives $\mathrm{Deep}_T\neq\emptyset$, while Lemma 10.0(b) gives $\nu_T\le e^\ast_T(B)\le\frac2k(T+1-a_N)-3$ on $\Lambda\setminus U$: contradiction. Sufficient form: $e^{\min}(\mathbf 1_{\Lambda_k})\le\frac1kn^\beta$ with $B$ an $e^{\min}$-attaining basis, $e^\ast_T\le e_H\le e$, and §4's last line at $T=\lfloor n^\beta\rfloor$. **Correct.** For the reduction S0624 $\Rightarrow$ S0622: if S0624 reads "$e^{\min}(\mathbf 1_{\Lambda_k})\le n^{1-2/k-\delta}$ for large $n$", take $\epsilon'=\delta/2$ (needs $\delta/2<1-2/k$, automatic if $\delta<1-2/k$); then $n^{1-2/k-\delta}\le\frac1kn^{1-2/k-\delta/2}$ eventually and $\chi\ge n^{2+\epsilon}$ for $\epsilon<k\delta/2$. If the card's S0624 has no "for large $n$" or a constant, the same argument works with $C$ absorbed. (S0620 alone gives the better $\epsilon<k\delta$; not needed.)

## 6. Dichotomy cards (S0629, S0630): quantifiers, monotonicity of chi(T^m)

**Negation of the goal.** S0023 reads "there is $\epsilon>0$ with $\chi(T^{\otimes n})\ge n^{2+\epsilon}$ for all large $n$". Its negation is exactly route 01's §0: for every $\epsilon>0$ there are infinitely many $m$ with $\chi(T^{\otimes m})<m^{2+\epsilon}$. Correct.

**Monotonicity of $\chi(T^{\otimes j})$ in $j$.** Re-derived: from $T^{\otimes(j+1)}=\sum_lc_ls_l$ apply $\langle0|$ to the last qubit. $\langle0|T\rangle\neq0$, and $(\langle0|\otimes I)\tau\mathbf 1_A$ is $\tau|_{A'}\mathbf 1_{A'}$ with $A'=A\cap\{x_{j+1}=0\}$ a flat or empty and $\tau|_{A'}$ a Clifford phase, i.e. a stabilizer state or $0$. So $\chi(T^{\otimes j})\le\chi(T^{\otimes(j+1)})$. Correct and complete in two lines; it is also the Lean lemma behind S0302's `dicke_transfer_linear` (`stabRankP_powVecP_mono`, per S0302's Description). No ledger card states it; the cards using it (S0629, S0633) must carry the two-line proof in their Description (route 01 Lemma 5.0 has it). Not an open dependency.

**S0629 (Lemma 5.0).** For such $m$, $n=\lfloor m/4\rfloor+1$ gives $4n-4\le m<4n$; S0302 (all $0\le k\le n$) and monotonicity give $\chi(D^n_k)\le\chi(T^{\otimes(4n-4)})\le\chi(T^{\otimes m})<m^{2+\epsilon}<(4n)^{2+\epsilon}$ for **every** $k\le n$ at the same $n$. At most four $m$ share an $n$, so infinitely many $m$ give infinitely many $n$. **Correct.**

**S0630 (Thm 5.1, Cor 5.2, Cor 5.3).**
- Thm 5.1: at those $n$, every stabilizer-spanned $V\ni\mathbf 1_{\Lambda_k}$ with $\dim V<(4n)^{2+\epsilon}$ ($0<\epsilon\le1$, $k\ge3$, so $(2+\epsilon)/k\le1$ and $4^{(2+\epsilon)/k}\le4$) has $M^{1/k}<4n^{(2+\epsilon)/k}$, and S0620 gives the displayed strict bound. Rank-attaining spans qualify since $\chi(D^n_k)<(4n)^{2+\epsilon}$ there. Correct.
- Cor 5.2: the bound equals $\frac{x}{2k^2}-2\log_2n-\frac4k-3$, $x=n^{1-(2+\epsilon)/k}$; replacing $\epsilon$ by $\epsilon_0=\min(\epsilon,\frac12)$ keeps $\dim V<(4n)^{2+\epsilon_0}\le(4n)^{2+\epsilon}$ and makes $1-(2+\epsilon_0)/k>0$ for every $k\ge3$; $k>(2+\epsilon)/\delta\ge(2+\epsilon_0)/\delta$ gives $1-(2+\epsilon_0)/k>1-\delta$, so the bound is $\ge n^{1-\delta}$ for $n\ge n_0(\delta,\epsilon,k)$; the infinitely many $n$ of S0629 (which depend on $\epsilon_0$ only, not on $k$) contain infinitely many above $n_0$. Quantifier order "for every $\delta,\epsilon$, for every admissible $k$, infinitely many $n$" is exactly justified. $V$ is rank-attaining for the $0/1$ vector $t=\mathbf 1_{\Lambda_k}$ and $t\in L_V$, so $a_{\max}(V)\ge e^{\min}(V,t)$ (S0103). Correct.
- Cor 5.3: diagonalisation with $\delta=\epsilon=1/j$, $n_j>n_{j-1}$, $n_j\ge4^{2j+1}$ (so $(4n_j)^{2+1/j}\le n_j^{2+2/j}$) and $n_j$ above the Cor 5.2 threshold. Second clause: Thm 5.1 bounds **every** rank-attaining span, hence $e^{\min}(t)$, so $A_{01}(M_j)\ge n_j^{1-1/j}$ with $M_j\le n_j^{2+2/j}$; $M_j\to\infty$ because $A_{01}(M)\le M\log_2M$ is finite for each $M$. $\limsup\log A_{01}(M)/\log M\ge\frac12$ follows. Correct.
- One-way: branch 2 does not imply failure of the goal. Correctly stated in the route file.

**The card files S0629, S0630 (inspected).** Their Statements are "if S0023 fails then ..." (S0629) and the disjunction (S0630). The negation of an open card is not a ledger card, so `assumes: []`, `concludes: []` and S0023 in `related:`, not `uses:`: both cards do exactly this (S0629's Description even says why). `uses:` S0629 `[S0001, S0004, S0302]`; S0630 `[S0004, S0041, S0100, S0103, S0585, S0620, S0629]`: complete (S0585 for the $A_{01}$ clause, S0103 for $a_{\max}\ge e^{\min}$), all definitions, refereed, or proposed-proved cards of this batch.
- S0629 Statement: matches Lemma 5.0 verbatim in content; the negation of S0023 is spelled out correctly. **Correct.**
- S0630 Statement, branch 2: "for every $\delta>0$, every $\epsilon\in(0,\frac12]$, every integer $k\ge3$ with $k>(2+\epsilon)/\delta$, infinitely many $n$ such that every rank-attaining span $V$ of $\mathbf 1_{\Lambda_k}$ has $\dim V<(4n)^{2+\epsilon}$ and $a_{\max}(V)\ge e^{\min}(V,t)\ge n^{1-\delta}$; hence $e^{\min}(t)\ge n^{1-\delta}$ and $A_{01}(\chi(t))\ge n^{1-\delta}$". Restricting $\epsilon\le\frac12$ in the Statement removes the need for the $\min(\epsilon,\frac12)$ step; "every rank-attaining span" (not "some") is what Thm 5.1 proves. The "In particular" clause (limsup and the diagonal sequence) is Cor 5.3, derived above. Every quantifier is exactly justified. **Correct.** Minor (optional): README rule 6 prefers one claim per card; the "In particular" sentence is a corollary of branch 2 and may stay. Add [[S0311]] (cited in the Description) to `related:`.

## 7. Frontmatter check per card

Inspected: S0620, S0629, S0630 (all pass, §3, §6). For the others, the frontmatter the card **must** have for the verdict to stand (coordinator to compare; any extra open card in `uses:` makes the card conditional and must be moved to `assumes:` or `related:`):

| card | kind / status | `uses:` must contain (and no open card) | `assumes:` / `concludes:` |
|---|---|---|---|
| S0621 | theorem / proved | S0004, S0041, S0047, S0052, S0054, S0100, S0620 | none |
| S0622 | conjecture / stated (never proved) | S0001, S0004 | none |
| S0623 | theorem / proved | S0001, S0004, S0302, S0303 | S0622 / S0023 |
| S0624 | conjecture / stated | S0004, S0041, S0100 | none |
| S0625 | theorem / proved | S0041, S0047, S0052, S0054, S0100, S0302, S0303, S0620, S0621 | S0624 / S0622 |
| S0626 | theorem / proved | S0004, S0041, S0100, S0103, S0302, S0303, S0392, S0585, S0620 | S0386 / S0045 (the $k=5$, $\theta<3/10$ instance; Description must say "first clause of S0386", as S0587 does) |
| S0627 | conjecture / stated | S0585 | none |
| S0628 | theorem / proved | S0303, S0585, S0626 | S0627 / S0622, S0023 |
| S0631 | question / stated | S0001, S0100 | none |
| S0632 | theorem / proved | S0004, S0100, S0103, S0302, S0303, S0620 | S0631 / S0622, S0023 |
| S0633 | theorem / proved | S0004, S0041, S0100, S0302, S0585, S0620 | S0157 / S0045, S0622, S0023 |
| S0634 | theorem / proved | S0004, S0041, S0100, S0103, S0302, S0303, S0620 | none (no card for the hypothesis) |

Notes. (i) S0303 is `proved`, not refereed: cards using it are effectively at most `proved` until S0303 is refereed; fine for `uses:`. (ii) S0633 and S0629 rely on monotonicity of $\chi(T^{\otimes j})$, which has no card: the two-line proof must be in the Description (S0629's is). (iii) S0633's `assumes: [S0157]` is legitimate: S0157 for integral $t$ implies the card's hypothesis $A_{01}(M)\le C\log_2M+C$ in one line ($0/1$ vectors are integral); the Description must say so. S0426 ($A(M)\le2\log_2M$) also implies it; that would be a second reduction card or a `related:` entry, not a second id in `assumes:` (README: two alternative hypotheses are two cards). (iv) S0634: if its Statement also asserts that the $b=0$ form is false for $a_{\max}$ (Remark 7.3), it then needs S0124, S0125, S0546 in `uses:` and effective status drops to `proved` via S0546; better keep that remark in the Description. (v) S0632: the proof does not need S0629/S0630 (direct from S0620, §6 above); if they are listed, harmless. (vi) Titles ASCII, Statements in `$...$`: checked for S0620, S0629, S0630 only.

**Derivation for S0632 (re-done directly).** Hypothesis: $\delta,\epsilon>0$ and for all large $n$ every stabilizer span on $n$ qubits with $\dim\le(4n)^{2+\epsilon}$ has $a_{\max}<n^{1-\delta}$ (or the $e^{\min}$-of-$0/1$-targets form). Take $k\ge3$ with $k\delta>2+\epsilon$. If $M=\chi(D^n_k)\le(4n)^{2+\epsilon}$ at a large $n$, a rank-attaining $V$ has $e<n^{1-\delta}$, and S0620 gives $(n/k)^k\le M(k\log_2n+2+\frac k2(n^{1-\delta}+3))^k\le M(kn^{1-\delta})^k$ for large $n$ (if $\delta\ge1$ then $e=0$ and the bracket is $O(\log n)$, better), so $M\ge n^{k\delta}/k^{2k}>(4n)^{2+\epsilon}$ for large $n$: contradiction. So $\chi(D^n_k)>n^{2+\epsilon}$ for all large $n$ (S0622 at this $k$), and S0623 gives S0023. Any polynomial dimension bound $n^c$, $c>2$, in place of $(4n)^{2+\epsilon}$ works with $k>c/\delta$. **Correct.**

## 8. The V_4 citation (S0546, S0124)

- S0546 (computation, status **proved**, not refereed) records in its Statement that $V_4$ is rigid ($\Sigma(V_4)$ is the basis, $|\Sigma|=4$ computed exactly), $a_{\max}(V_4)=4$, and "consequently $V_4^{\otimes m}$ is rigid with $a_{\max}=4m$ at dimension $4^m$ on $4m$ qubits", with S0124 in its `uses:`.
- Pauli-pair-freeness of $V_4$: S0124's Statement includes "(in particular if it is rigid, S0120)", and S0136 (refereed) states that rigid spans and their sub-spans contain no Pauli pair. So rigidity, which S0546 records from an exact ray count, gives Pauli-pair-freeness; it is recorded through S0124's parenthesis and S0136, not separately for $V_4$.
- Induction: $a_{\max}(V_4^{\otimes m})=a_{\max}(V_4^{\otimes(m-1)})+a_{\max}(V_4)$ by S0124 with the Pauli-pair-free factor $V_4$ (only one factor needs it); rigidity of the power is S0123. So $a_{\max}=4m=n$ on $n=4m$ qubits at $M=4^m$. **The value is justified.**
- Fix for route 01 (Remark 7.3) and any card Description repeating it: cite "S0546 with S0124 (and S0123)", not "S0104/S0124": S0104 is sub-additivity ($\le$) and cannot give the lower bound $4m$. Note the chain is only `proved` (S0546 unrefereed). The brief's §"Where round 28 left us" line "$V_4^{\otimes m}$ ($4m$ at $M=4^m$ on $4m$ qubits, S0546)" is correct with this reading.
- The sieve-tower value ($a_{\max}=2m$ at $M=2^m$ on $5m$ qubits) is S0125, refereed.

## 9. Verdict table

"Inspected" means the card file was read; otherwise the verdict is on the route-file result the card carries (01 §8 table), and holds for the card **provided** its Statement says no more than that result and its frontmatter is as in §7.

| card | route-file result | verdict | what to fix / check |
|---|---|---|---|
| S0620 (inspected) | Prop 2.1 | **Correct** | none. Optional History line on S0052 (sharper threshold of the 04 text, §1). |
| S0621 | Cor 2.2 | **Correct** | `uses:` must include S0054, S0047, S0052, S0620; Description: general-$k$ Thm 10.1/Cor 10.2 is the 10-exact §1 proof text (S0054's card states only $k=5$), re-derived in §2 here. Statement must carry $\epsilon/k<\epsilon'<1-\frac2k$ and "$n\ge n_0(k,\epsilon,\epsilon')$". |
| S0622 | conjecture | n/a (stays `stated`) | kind conjecture, no `proofs:`. |
| S0623 | S0622 $\Rightarrow$ S0023 | **Correct** | reduction fields as in §7. |
| S0624 | conjecture | n/a (stays `stated`) | if it lacks "for large $n$", S0625's derivation still works (constant absorbed). |
| S0625 | Prop 3.2 | **Correct** | `uses:` include S0054, S0621; `assumes: [S0624]`, `concludes: [S0622]`. S0111 in `related:` as the $k=5$ instance. |
| S0626 | Thm 3.1 | **Correct** | Description: "$\theta=0$ transfers through S0302 + monotonicity (or S0303 with any $\alpha<k$)"; "assumes S0386 = its first clause, $k=5$". |
| S0627 | conjecture | n/a (stays `stated`) | |
| S0628 | Cor 4.1 (+4.2) | **Correct** | Statement must not tie $\alpha<1/\theta$ to a single $k>2/(1-2\theta)$; that $k$ gives the goal, larger $k$ give $\alpha\to1/\theta$. |
| S0629 (inspected) | Lemma 5.0 | **Correct** | none. |
| S0630 (inspected) | Thm 5.1, Cor 5.2, 5.3 | **Correct** | optional: add S0311 to `related:`. |
| S0631 | question | n/a (stays `stated`) | |
| S0632 | Cor 5.4 | **Correct** | direct proof in §7 (needs only S0620, S0623/S0303). |
| S0633 | Thm 6.1 | **Correct** | Description: one line "S0157 implies $A_{01}(M)\le C\log_2M+C$". Monotonicity proof in Description. |
| S0634 | Cor 7.2 | **Correct** | keep Remarks 7.3 (falsity of the $b=0$ $a_{\max}$ form) in the Description, citing S0546 with S0124, S0123, not S0104. |

No card is Wrong. No Statement needs to be changed on mathematical grounds.

## 10. Hand-back (first pass; superseded by §11)

**Status: DONE (referee of route 01).** Pure reasoning; no Bash, no ledger edits, no new cards (S0780 to S0799 unused).

Re-derived independently: 04 Lemma 4.1 and Thm 4.2 at every $k\ge2$ with threshold $T\ge a_N-1+\frac k2(e_H+3)$ (S0052's card wording $\log_2N+\frac k2(e+3)$ is a stronger hypothesis, so implied); the $e^{\min}$-attaining basis has **all** coefficients of valuation $\ge-e$ (S0100 takes the min over all coefficients; $\Sigma(V)$ finite); Lemma 10.0, Thm 10.1(1), Cor 10.2 at general $k$; $D_k(T)\le(T+1)^k$, $\binom nk\ge(n/k)^k$, $MD_k(T)\le(2k)^kn^{\epsilon-k\epsilon'}N$ on the whole range including $T=0$, shell $D_{k-1}(n)\le(2k)^kN/n$, $T_e+1\le\max(10k\log_2n,kCM^\theta)$; the exponents of S0626 ($\min\{(n/(10k^2\log_2n))^k,(n/(k^2C))^{k/(1+k\theta)}\}$, superquadratic iff $\theta<\frac12-\frac1k$), S0628 ($\alpha<1/\theta$), S0633 ($c_k=2+\frac k2(Ck+C'+5)$), S0634 ($a+2b<1$); the dichotomy quantifiers, including the negation of S0023 and the monotonicity of $\chi(T^{\otimes j})$ (one-qubit $\langle0|$ projection; no card, proof belongs in Descriptions).

**Can enter as `refereed` now** (`referees: [attacks/round29-depth/09-referee-01.md]`): S0620, S0629, S0630 (card files read and checked).

**Can enter as `refereed` once the coordinator confirms the card matches §9's row and §7's frontmatter** (card files not locatable without a listing tool): S0621, S0623, S0625, S0626, S0628, S0632, S0633, S0634. Description fixes listed in §9 (none touches a Statement).

**Stay `stated`** (conjecture/question; nothing to referee): S0622, S0624, S0627, S0631.

**$V_4$ citation:** $a_{\max}(V_4^{\otimes m})=4m$ is justified by S0546 (rigidity recorded, computed; status proved, unrefereed) plus S0124 (rigid $\Rightarrow$ Pauli-pair-free, additivity) and S0123; cite those, not S0104. Only a Remark depends on it.

**History lines suggested for the coordinator:** S0052 (sharper 04 threshold, general $k$; used in S0620); S0054 (Thm 10.1/Cor 10.2 proof text valid at every $k$; used in S0621, S0625); S0111, S0587 (general-$k$ forms S0625, S0626).

## 11. Second pass: all fifteen card files read (2026-10-10)

The coordinator supplied the filenames. Each card was read and compared with §9 and §7. Results (all Statements left untouched):

| card | Statement vs route file | frontmatter | action taken | final |
|---|---|---|---|---|
| S0620 | = Prop 2.1 | complete | status, referees, History | **refereed** |
| S0621 | = Cor 2.2 (both clauses; $|\mathrm{Deep}_T|\ge(1-(2k)^kn^{\epsilon-k\epsilon'})N$ follows from $N\le|\mathrm{Deep}_T|+MD_k(T)$) | uses S0041, S0047, S0052, S0054, S0100, S0620: complete | referee notes in Description ($0\le T$; general-$k$ Cor 10.2 is the 10-exact proof text; depth clause from S0620 alone); status, referees, History | **refereed** |
| S0622 | conjecture | kind conjecture, stated, no proofs | none | stated |
| S0623 | = S0303 at layer $k$, explicit transfer in Description | complete; assumes S0622, concludes S0023 | status, referees, History | **refereed** |
| S0624 | conjecture ("for all large $n$") | stated, uses S0041, S0100 | none | stated |
| S0625 | = Prop 3.2; $\epsilon'=\frac12\min(\delta,1-\frac2k)$ valid | uses S0041, S0054, S0100, S0101, S0621 (S0047, S0052 enter through S0054, S0621); assumes S0624, concludes S0622 | status, referees, History | **refereed** |
| S0626 | = Thm 3.1, with the $k=5$/S0386 instance | complete; assumes S0386 (first clause, said in Description), concludes S0045 | status, referees, History | **refereed** |
| S0627 | conjecture | stated, uses S0585 | none (Description's "negation iff $\limsup\ge\frac12$" checked: true) | stated |
| S0628 | = Cor 4.1, quantifiers separated correctly | complete; assumes S0627, concludes S0622, S0023 | status, referees, History | **refereed** |
| S0629 | = Lemma 5.0 | complete | status, referees, History | **refereed** |
| S0630 | = Thm 5.1 + Cor 5.2, 5.3 | complete | S0311 to `related`; status, referees, History | **refereed** |
| S0631 | question | question, stated, uses S0100 | referee note ($V_4$ citation) | stated |
| S0632 | = Cor 5.4 with explicit $\min\{(4n)^{2+\epsilon},k^{-2k}n^{k\delta}\}$, $\delta\in(0,1)$ | complete; assumes S0631, concludes S0622, S0023 | status, referees, History | **refereed** |
| S0633 | = Thm 6.1; "implied by S0157, S0426, S0132" checked | complete; assumes S0157 only (S0426, S0132 imply S0157) | status, referees, History | **refereed** |
| S0634 | = Thm 7.1/Cor 7.2 plus the $a\ge1$ clause (true: second term $<1$) | added S0302, S0303 to `uses`, S0124, S0123 to `related` | referee note ($V_4$ citation via S0546 + S0124 + S0123); status, referees, History | **refereed** |

**On S0628.** The first pass did not say S0628's Statement is wrong: it said the card is Correct *provided* the Statement does not tie $\alpha<1/\theta$ to a single $k>2/(1-2\theta)$. The actual Statement says "for every integer $k>\frac2{1-2\theta}$ ... $\chi(D^n_k)\ge n^{2+\epsilon}$ ...; and $\chi(T^{\otimes m})\ge m^\alpha$ for every $\alpha<1/\theta$", which separates the two correctly. **No corrected Statement is needed and the card need not be recreated.**

Final count: 11 cards refereed (S0620, S0621, S0623, S0625, S0626, S0628, S0629, S0630, S0632, S0633, S0634); 4 stay stated (S0622, S0624, S0627, S0631); 0 Wrong.
