# Route 28: referee of route 26 (per-piece closure, second-layer depth energy)

Status: done (2026-10-10). S1120 Correct; S1121, S1122, S1123 Correct after fixes (Descriptions and frontmatter, applied); S1124, S1125 statements Correct as open cards, Descriptions fixed (sign-chain claim outdated; universal energy laws are false by S0663); S1125 is not a duplicate of S0338. Prop 3.2 Correct; drafted as card S1160 (`cards-28/`).

Referee of `26-second-layer-exact.md` and `cards-26/S1120` to `S1125`. Notation as there: $N=\binom n2$ (or $\binom nk$), $a=\lceil\log_2N\rceil$, $\varpi=1+i$, $v=v_\varpi$ (integer valued, $v(2)=2$), $D_k(T)=\sum_{j\le k}\binom Tj$, unnormalised pieces $b_l\tau_l\mathbf 1_{A_l}$, $d_l=\dim A_l$, $\delta_l=\max(0,-v(b_l))$.

## Verdict table

| card | kind | verdict | fixes applied |
|---|---|---|---|
| S1120 | theorem | **Correct** | none to Statement; Description sentence on the sharpening at $k\ge3$ (Remark 1.2) not added (optional) |
| S1121 | theorem | **Correct after fixes** | Description: "$\approx n^2$" made quantitative ($\ge(1/9-o(1))n^2$, or $(1-o(1))n^2$ when $M=o(n^2/\log^2n)$); "equality up to constants" -> equality; the $d_l\ge\delta_l$ sentence rephrased |
| S1122 | theorem | **Correct after fixes** | Description: why the real clause is legitimate (optimal = independent, unique rational $b$); relation to S0346 and S0341; related += S0346, S0341 |
| S1123 | reduction | **Correct after fixes** | Description: target-specific scope (universal energy laws false by S0663, S0664); one optimal decomposition per $n$ suffices; related += S0663, S0664 |
| S1124 | question | Statement Correct (target-specific); **Description fixed** | sign-chain bullet replaced (two-strand chains: energy $\ge(M+2)^2/4$ in every decomposition, $\sim M^3/12$ presented); S0726 bullet corrected; related: S0631 (deprecated) -> S0630, += S0663, S0664 |
| S1125 | conjecture | Statement Correct, **not a duplicate** | coordinator line removed (INDEX searched); sentence on S0338; S0346 added for the depth-$\ge2$ bullet |
| Prop 3.2 | (uncarded) | **Correct**; deserves a card | drafted as S1160 in `cards-28/` |

## 1. S1120 per-piece closure (re-derivation)

Let $\mathbf 1_{\Lambda_k}=\sum_lb_l\tau_l\mathbf 1_{A_l}$, $b_l\in\mathbb Q(i)\setminus0$, $X=\{l:d_l+\frac k2v(b_l)<a+\frac{3k}2\}$, $U=\bigcup_{l\in X}A_l$.

*Step 1 (no rescaling).* Thm 4.2 multiplies by $\varpi^e$ so that all high coefficients are integral and then needs every high term to have valuation $\ge e+1$. Without rescaling the left side $\sum_\Lambda p=1$ has valuation $0$ and one needs each non-exempt term to have valuation $\ge1$. The two are the same inequality for a piece with $v(b_l)=-e$, and for a piece with $v(b_l)>-e$ the unscaled requirement is weaker. So $e$ cancels exactly as route 26 says.

*Step 2 (test function).* $y\in\Lambda_k\setminus U$, $y\notin\mathrm{cl}_k(U)$ gives $p_1$ (degree $\le k$, $p_1|_U=0$, $p_1(y)=1$). $p_2$ = product of $a'=\lceil\log_2|\Lambda_k\setminus U|\rceil\le a$ affine forms isolating $y$ in $\Lambda_k\setminus U$ (02 Lemma 2.1, inside S0047). $p=p_1p_2$ as a $0/1$ function. Left: $\Lambda_k\cap U$ killed by $p_1$, $\Lambda_k\setminus(U\cup\{y\})$ by $p_2$, so $\sum_\Lambda p=1$. Checked.

*Step 3 (exempt pieces).* $l\in X\Rightarrow A_l\subseteq U\Rightarrow p|_{A_l}=0$: the term is $0$ for any $b_l$. This is the only property of $X$ used, so the exemption is **per piece and simultaneous**; no uniform $T$ is needed anywhere. $U$, $p_1$, $p_2$ are all defined from $X$ before any valuation is estimated, so there is no circularity.

*Step 4 (non-exempt pieces).* $A'_l=A_l\cap\{p_2=1\}$ is empty or a flat of dimension $d'\ge d_l-a'\ge d_l-a$. On $A'_l$, $p=\frac12(1-(-1)^{p_1})$, so $\sum_{A_l}\tau_lp=\frac12(S_1-S_2)$ with $S_1=\sum_{A'_l}\tau_l$, $v(S_1)\ge d'$, and $S_2=\sum_{A'_l}\tau_l(-1)^{p_1}$, $v(S_2)\ge2d'/k$ (04 Lemma 4.1; I re-read its proof: each monomial $y^R$ of the expanded product has coefficient valuation $\ge2|R|/k$ for $k\ge2$, and $\sum_yy^R=2^{d'-|R|}$). Since $k\ge2$, $\min(d',2d'/k)=2d'/k$, and the term has valuation $\ge v(b_l)-2+\frac2k(d_l-a)$. This is $\ge1$ iff $d_l+\frac k2v(b_l)\ge a+\frac{3k}2$, i.e. iff $l\notin X$. Checked: the threshold arithmetic is exactly the complement of $X$, and agrees with Thm 4.2's $T\ge a-1+\frac k2(e+3)$ when $v(b_l)=-e$ (then $d_l\ge T+1$ gives $d_l-\frac k2e\ge a+\frac{3k}2$).

*Step 5 (contradiction and count).* Right side $\equiv0\bmod\varpi$, left side a unit; so $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$. Count: $N=h_{\Lambda_k}(k)\le h_{U\cup\Lambda_k}(k)=h_U(k)\le\sum_{l\in X}D_k(d_l)$ (02 Lemma 2.2, 49 Lemmas 5.1, 5.2, via S0047, S0052). If $X=\emptyset$ the argument is a contradiction for every $y\in\Lambda_k$, i.e. no such decomposition exists, and the statement is vacuous; fine.

*Step 6 (the explicit cap).* $l\in X$, $v(b_l)=-\delta_l\le0$: $d_l<a+\frac k2(3+\delta_l)$, and since $a,d_l$ are integers, $d_l\le a-1+\lceil\frac k2(3+\delta_l)\rceil=T_l$. $v(b_l)>0$: $d_l<a+\frac{3k}2$, so $d_l\le T_l$ with $\delta_l=0$. Then $\sum_{l\in X}D_k(d_l)=\sum_{l\in X}D_k(\min(d_l,T_l))\le\sum_{\text{all }l}D_k(\min(d_l,T_l))$. Checked by brute force over exact fractions for $k=2..8$, $a\le40$, $\delta\le20$ (§7 (i): $0$ mismatches).

**Verdict S1120: Correct.** `uses` (S0004, S0041, S0047, S0052) complete for the Statement ($\mathrm{cl}_k$ is S0047's).

**Remark 1.2 (an optional sharpening at $k\ge3$; not applied).** Valuations are integers, so $v(S_2)\ge\lceil2d'/k\rceil$ and a non-exempt term has valuation $\ge v(b_l)-2+\lceil\frac2k(d_l-a)\rceil$. This is $\ge1$ already when $\frac2k(d_l-a)>2-v(b_l)$, i.e. the exempt set can be taken as $X'=\{l:d_l+\frac k2v(b_l)\le a+k\}$, with cap $T'_l=a+k+\lfloor\frac k2\delta_l\rfloor$ instead of $T_l=a-1+\lceil\frac k2(3+\delta_l)\rceil$. At $k=2$ the two coincide ($T'_l=T_l=a+2+\delta_l$), so S1121 to S1123 are unaffected; at $k=5$ it gains about $\frac k2-1$ in the threshold. The same rounding applies to Thm 4.2 and S0620. A one-line improvement, recorded here only.

## 2. S1121 depth-energy inequality ($k=2$)

$T_l=a-1+\lceil3+\delta_l\rceil=a+2+\delta_l$. $D_2(T)=1+T+\binom T2=(T^2+T+2)/2$, so $2D_2(T)=(T+1)^2+1-T\le(T+1)^2+1$ for $T\ge0$ (checked $T<2000$, §7 (ii)). Doubling S1120: $n(n-1)=2N\le\sum_l\big((\min(d_l,a+2+\delta_l)+1)^2+1\big)$. Then $\min(\cdot)\le a+2+\delta_l$ and $(a+3+\delta_l)^2+1=(a+3)^2+1+\delta_l(\delta_l+2a+6)$ give the second form with $M$ the number of pieces. **Statement Correct.** Constants checked; point masses ($d_l=\delta_l=0$, $M=N$) give exact equality $2N=n(n-1)$.

*Description fix.* "If $M\le n^2/(3\log_2n)^2$ a decomposition must carry squared depth $\approx n^2$." Quantified: put $E=\sum\delta_l^2$, $S=\sum\delta_l\le\sqrt{ME}$. With $a\le2\log_2n$, $M((a+3)^2+1)\le(\frac49+o(1))n^2$ and $(2a+6)\sqrt M\le(\frac43+o(1))n$, so $E+(\frac43+o(1))n\sqrt E\ge(\frac59-o(1))n^2$, i.e. $\sqrt E\ge(\frac13-o(1))n$: $E\ge(\frac19-o(1))n^2$. If $M=o(n^2/\log^2n)$ the same computation gives $E\ge(1-o(1))n^2$. (The route file's Reading says "$\ge n^2(1-o(1))$ whenever $M\le n^2/(3\log_2n)^2$": an overstatement of the constant, harmless; only the card text is fixed.) The clause "the pieces that count also have $d_l\ge\delta_l$" is replaced by the exact fact: piece $l$ contributes at most $(d_l+1)^2+1$, so depth counts only on pieces that are also large.

**Verdict S1121: Correct after fixes** (Description only).

## 3. S1122 shallow decompositions ($n\ge466$; depth $0$ from $n\ge384$)

With all $\delta_l\le e$, S1120 gives $M\ge N/D_2(a+2+e)$. Route 26's script (re-run, §7) and my own independent script (different $a(N)$ routine, exact rationals, strict test $N/D_2>n$) agree: the last $n\le10^4$ where depth $\le e$ does not force $M>n$ is $383,465,603,759$ for $e=0,2,4,6$. At $n=1000$: $a=19$, $N/D_2(a+12)=1005.03>1000$, $N/D_2(a+13)=944.2$, so $M\le1000$ forces $\max\delta_l\ge11$. Checked.

Tail $n>10^4$: $N\le n^2/2$ gives $a\le\lceil2\log_2n-1\rceil\le2\log_2n$; $D_2(a+4)\le(a+5)^2/2\le(2\log_2n+5)^2/2$; and $(2\log_2n+5)^2<n-1$ for $n\ge10^4$ (value $997$ at $n=10^4$; derivative $\frac{4(2\log_2n+5)}{n\ln2}<1$). Grid check §7 (iv): no violation. Then $M\ge N/D_2(a+4)\ge n(n-1)/(2\log_2n+5)^2>n$. Checked.

Consequence clauses. An optimal decomposition has linearly independent pieces (otherwise drop one), so $b$ is the unique solution of a linear system over $\mathbb Q(i)$, hence in $\mathbb Q(i)$ and S1120 applies; with $\chi\le n$ and all $\delta_l\le2$ one gets $M>n$, contradiction. Real case: if all $\tau_l\in\{\pm1\}$, the system is over $\mathbb Q$, so $b\in\mathbb Q$ and $v(b_l)=2v_2(b_l)$ is even ([[S0763]](c), refereed by route 21; the elementary argument is the one just given). So $\delta_l\le3$ means $\delta_l\le2$. Checked.

*Comparison with the ledger (added to Description).* [[S0346]](4) says the $\pi$-adic level-counting inequalities at depth $2$ or $3$ are met by $r=n/2+O(\log n)$; S1122 is a different (closure) argument and does force more than $n$ terms at depth $\le2$ for $n\ge466$, so there is no conflict, and at depth $\le2$ the closure is strictly stronger than level counting for large $n$. [[S0341]](1) gives a depth-$2$ decomposition with $(3/32)n^2$ terms, consistent with the forced $M\ge N/D_2(a+4)=\Theta(n^2/\log^2n)$.

**Verdict S1122: Correct after fixes** (Description, `related`).

## 4. S1123 reduction from the energy law

Quantifiers. Hypothesis: for all large $n$, for every optimal decomposition, its span $V$ ($\dim V=M=\chi(D^n_2)$) contains a decomposition of $\mathbf 1_{\Lambda_2}$ into $M'\le M$ stabilizer states with $E=\sum_l\delta_l^2\le Cn^\alpha M^{1+\theta}$. The proof uses only **one** such decomposition with $M'\le\chi(D^n_2)$ terms per $n$ (neither "every optimal decomposition" nor "inside $V$" is used), so the hypothesis could be weakened; the card as stated is correct and stronger hypotheses are harmless. Noted in the Description.

Arithmetic. S1121 for the $M'$-term decomposition, $(\min(\cdot)+1)^2+1\le(a+3+\delta_l)^2+1$ and $(x+y)^2\le2x^2+2y^2$: $(a+3+\delta)^2+1\le2(a+3)^2+2\delta^2+1\le2((a+3)^2+1)+2\delta^2$ (checked §7 (ii)). So $n(n-1)\le2M'((a+3)^2+1)+2E\le2M((a+3)^2+1)+2Cn^\alpha M^{1+\theta}$. One summand is $\ge n(n-1)/2\ge n^2/4$ ($n\ge2$). First: $M\ge n(n-1)/(4((a+3)^2+1))$. Second: $M^{1+\theta}\ge n^2/(8Cn^\alpha)$. This is the displayed minimum. The second term is $n^{(2-\alpha)/(1+\theta)}$ up to a constant, superlinear iff $\alpha+\theta<1$; the first is $\Theta(n^2/\log^2n)$; and $\epsilon<\frac{2-\alpha}{1+\theta}-1\le1$, so both terms exceed $n^{1+\epsilon}$ for large $n$. Statement Correct, including "for every $\epsilon<\frac{2-\alpha}{1+\theta}-1$".

Comparison with [[S0634]]. At $k=2$, S0620 gives $M\,D_2(a+2+e)\ge N$, i.e. $M(e+O(\log n))^2\gtrsim n^2$; with $e\le Cn^aM^b$ this is superlinear iff $2-2a>1+2b$, iff $a+b<\frac12$. In an $e^{\min}$-attaining basis every $\delta_l\le e$, so $E\le Me^2\le C^2n^{2a}M^{1+2b}$: S1123 with $(\alpha,\theta)=(2a,2b)$ and constant $C^2$ gives the same condition. So "never weaker at $k=2$" is right (S0634 is a universal statement concluding at every $k$, S1123 a target-specific one at $k=2$; the comparison is of the $k=2$ content). The few-deep-pieces remark: $E\le M(C\log n)^2+CM^{\theta_1}C^2M^{2\theta_2}$, i.e. $1+\theta=\max(1,\theta_1+2\theta_2)$ with $\alpha>0$ arbitrary (absorbing $\log^2n$); $\theta<1$ iff $\theta_1+2\theta_2<2$. Checked. S0103: $E\le M(M\log_2M)^2$, $\theta=2$, $n^{2/3-o(1)}$; log law: $\Omega(n^2/\log^2n)$. Checked.

**Scope (the IMPORTANT CHECK).** The Statement is already target-specific (spans of optimal decompositions of $\mathbf 1_{\Lambda_2}$), and must stay so: the universal analogue is false. For a non-degenerate two-strand chain ([[S0663]], refereed), $M=4L+2$, target $t_L$: (i) **every** decomposition of $t_L$ into rays of $V$ has a piece with $\delta\ge2L+2$ (otherwise $\varpi^{2L+1}t_L\in L_S(V)$, contradicting $e^{\min}(V,t_L)=2L+2$), so $E\ge(2L+2)^2=(M+2)^2/4$, which already beats $CM^{1+\theta}$ for every $\theta<1$; (ii) in the presented basis, Step 2 of 03 §3.1 gives the coefficients $x_{u'^k_a}=\pm2^{-(L-k+1)}$, $x_{B^k_a}=\pm2^{-(L-k)}$, $x_{u^0}=x_{u'^0}=\pm2^{-(L+1)}$, i.e. per-strand depths $2,4,\dots,2L$ twice and $2L+2$ on the two level-$0$ pieces, so $E=16\sum_{j\le L}j^2+8(L+1)^2=\frac{8}{3}L(L+1)(2L+1)+8(L+1)^2\sim\frac{16}{3}L^3\sim M^3/12$ ($\theta=2$, $\alpha=0$). Whether some other decomposition of $t_L$ in $V$ has energy $o(M^3)$ is not settled here; (i) suffices to kill every universal law with $\theta<1$. These spans are not rank-attaining for $t_L$ and contain no layer, so S1123, S1124 are untouched. Route 26's hand-back sentence "sign chains are capped at depth $6$ in the data" (and §4.2 "no example with energy $\ge M^{1+\gamma}$ is known") is outdated by S0663, S0664; the card Descriptions are fixed accordingly.

**Verdict S1123: Correct after fixes** (Description: scope sentence, one-decomposition remark; `related` += S0663, S0664).

## 5. S1124 and S1125

**S1124 (question).** The Statement is the hypothesis of S1123 with $\exists C,\alpha,\theta$, $\alpha+\theta<1$, and is target-specific (optimal spans of $\mathbf 1_{\Lambda_2}$). Correct as a question; status stays `stated`. Description defects fixed:
- "Sign chains have $a_{\max}\le6$ in all computed cases": outdated (two-strand chains, [[S0663]]: $a_{\max}=(M+2)/2$; [[S0664]]: $A(M)\ge M/2-1$). Replaced by §4 (i), (ii): energy $\ge(M+2)^2/4$ in every decomposition of the chain target, $\sim M^3/12$ in the presented basis; so the universal energy law is false and the question is meaningful only target-specifically.
- "Every known witness at $n\le10$ has at most two pieces of depth $2$ ([[S0726]])": S0726 records exponent profiles $[0^{M-1},2]$ ($n\le8$) and $[0^{M-2},2,2]$ at $(9,2),(10,2)$, each exponent $2$ carried by a sieve pair with coefficients $\pm\frac12$ (at $(10,2)$ only one of the two). So $(9,2)$ plausibly has four pieces of depth $2$; replaced by the exponent-profile statement.
- `related`: S0631 is deprecated; replaced by S0630 (its live dichotomy card); added S0663, S0664.
- The sieve-tower and $V_4^{\otimes m}$ energy $\Theta(M\log^2M)$ refers to their deep targets in the presented basis; wording kept with that qualifier.

**S1125 (conjecture) vs S0338.** S0338: $\chi(D^n_2)=\Omega(n^2)$ ($c^*_2>0$). S1125: $\chi(D^n_2)\ge n^{1+\epsilon}$ for some $\epsilon>0$. S0338 implies S1125, not conversely (e.g. $n^{3/2}$ satisfies S1125 only). INDEX searched (`scripts/r29_28_find.py` with "superlinear", "chi(d^n_2)", "second layer", "lambda_2"): no card states superlinearity of $\chi(D^n_2)$; the only "superlinear" card is S0069 ($E(h)$, unrelated). **Not a duplicate; a strictly weaker new statement. Keep**, `stated`. Fixes: coordinator line removed; sentence "implied by S0338, strictly weaker; it is the target of S1123 and of S0634 at $k=2$, and the first open step above S0311" added; the bullet "the $\mathbb F_2$ obstruction ... so depth $\ge2$" now cites [[S0346]](1) (depth $\le1$ forces $r\ge\rho_2$) together with [[S0060]]; `related` += S0346. Note: S1125 alone does not reach the goal S0023 (neither does S0338).

## 6. Prop 3.2 (the mod-4 sieve identity)

Claim: $E=\{|x|\text{ even}\}$, $\sigma_2=\sum_{i<j}x_ix_j$, $Q=\{|x|\equiv2\bmod4\}$; $\mathbf 1_Q=\frac12(\mathbf 1_E-(-1)^{\sigma_2}\mathbf 1_E)$ and $\mathbf 1_{\Lambda_2}=\mathbf 1_Q-\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+2}}$.

Proof check. $\sigma_2(x)=\binom{|x|}2\bmod2$; for $|x|=2m$, $\binom{2m}2=m(2m-1)\equiv m$, so on $E$, $\sigma_2=1$ iff $|x|\equiv2\bmod4$, and $\frac12(1-(-1)^{\sigma_2})=\mathbf 1_{\sigma_2=1}$. $Q=\bigsqcup_{j\ge0}\Lambda_{4j+2}$. $\sigma_2$ is a quadratic form, so $(-1)^{\sigma_2}\mathbf 1_E$ is a stabilizer state on the hyperplane $E$; coefficients $\pm\frac12$, $\delta=2$. Exact check for $n\le12$ (§7 (v)): no violation; correction supports $0,0,0,0,1,7,28,84,211,473,990$ at $n=2..12$. Small cases: $n\le5$ the correction is $0$ ($\chi(D^5_2)=2$; the unique optimum of [[S0371]] must be this pair, since the pair is optimal). $n=6$: one point, $3=\chi(D^6_2)$, and by S0371's uniqueness this is **the** optimum ("hence" in the route file is valid only with S0371's uniqueness as input). $n=7$: $\mathbf 1_{\Lambda_6}=X^{\otimes7}\mathbf 1_{\Lambda_1}$, rank $\chi(W_7)=4$ ([[S0030]]), so $\chi(D^7_2)\le6$; with [[S0328]] ($\ge5$), $\{5,6\}$ as in S0371. Rank comparison: $R_n:=\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+2}}=\mathbf 1_Q-\mathbf 1_{\Lambda_2}$ gives $|\chi(D^n_2)-\chi(R_n)|\le2$ (both directions). The crediting remark ($2D_2(a+4)$ for the pair, since $\min(n-1,a+4)=a+4$ for large $n$) is right.

**Verdict: Correct.** Deserves a small card: the identity is general-$n$, it is the explicit mechanism behind every depth-$2$ witness in S0726 (each exponent $2$ is a sieve pair), and $|\chi(D^n_2)-\chi(R_n)|\le2$ moves the second-layer problem to a sum of higher mod-$4$ layers, which the closure (S1120) cannot see through the pair. INDEX has the mod-$4$ sieve only for $\mathbf 1_{|x|\equiv1\bmod4}$ (S0109 deprecated, S0182, S0403), not this identity. Drafted as **S1160** in `attacks/round29-depth/cards-28/` (status `proved`, proof pointer route 26 §3; this file §6 is its check; coordinator decides on `refereed`).

## 7. Commands and outputs (all from the repo root, each under 10 s)

- `uv run --with numpy python scripts/r29_26_thresholds.py 10000` (route 26's script, re-run): table rows `100 13 50 [41, 33, 26, 22]`, `1000 19 500 [2154, 1804, 1533, 1318]`, `5000 24 2500 [35505, 30707, 26819, 23625]`; last fails `{'S0311': 138, 'n': 383}`, `{'S0311': 192, 'n': 465}`, `{'S0311': 232, 'n': 603}`, `{'S0311': 302, 'n': 759}` for $e=0,2,4,6$; at $M=n$: `476 3 (3168, 352, 3)`, `1000 11 (109021, 901, 11)`, `10000 72 (51269760, 9890, 72)`. Identical to route 26 §5.
- `uv run --with numpy python scripts/r29_28_check.py 10000` (mine; own $a(N)$ by doubling, exact `Fraction` comparison):
  - `(i) T_l mismatches: 0` ($k=2..8$, $a\le40$, $\delta\le20$, brute force of $\max\{d:d-\frac k2\delta<a+\frac{3k}2\}$);
  - `(ii) violations: 0 0` ($2D_2(T)\le(T+1)^2+1$, $T<2000$; $(a+3+\delta)^2+1\le2((a+3)^2+1)+2\delta^2$);
  - `(iii)` last $n\le10^4$ with $N/D_2(a+2+e)\le n$: $383,465,603,759,1059,1125$ for $e=0,2,4,6,10,11$; `n=1000: a = 19  N/D2(a+12) = 1005.03...  N/D2(a+13) = 944.23...`;
  - `(iv) tail violations: 0` ($a\le2\log_2n$ and $(2\log_2n+5)^2<n-1$ on $10^4\le n<2\cdot10^5$ step $7$ and $n=10^5,\dots,10^{29}$).
- `uv run --with numpy python scripts/r29_28_sieve.py 12`: `identity violations: 0` for $n=2..12$; correction support sizes `0 0 0 0 1 7 28 84 211 473 990`.
- `uv run --with numpy python scripts/r29_28_find.py ...` (INDEX keyword search, read-only) for the duplicate check of §5 and the id lookups.

## 8. Frontmatter hygiene (applied to `cards-26/`)

- All six: `referees: [attacks/round29-depth/28-referee-26.md]`; History line added. S1120 to S1123 `status: refereed`; S1124, S1125 stay `stated`.
- S1122: `related` += S0346, S0341. `proofs` keeps the script (a repository file).
- S1123: `kind: reduction` -> `kind: theorem` (README's kinds have no `reduction`; existing reduction cards S0623, S0628, S0355 are `theorem` with `assumes`/`concludes`). `related` += S0663, S0664; `assumes: [S1124]`, `concludes: [S1125]` kept out of `uses` (template rule).
- S1124: `related`: S0631 (deprecated) -> S0630; += S0663, S0664.
- S1125: `related` += S0346.
- No Statement changed. Titles ASCII. Dates, `round` correct.

## Hand-back

Verdicts (route 26, cards S1120 to S1125):
- **S1120 Correct.** I re-derived the proof of 04 Thm 4.2 without rescaling. The global depth $e$ cancels. The exemption $A_l\subseteq U$ is the only property of $X$ that is used, so it applies piece by piece, all pieces at once, with no uniform $T$. The threshold $d_l+\frac k2v(b_l)\ge a+\frac{3k}2$ is exactly the complement of $X$, and the cap $T_l$ matches a brute-force check. Optional sharpening at $k\ge3$ from integrality of valuations: cap $a+k+\lfloor k\delta_l/2\rfloor$ (Remark 1.2). It is equal to $T_l$ at $k=2$, so nothing downstream changes.
- **S1121 Correct after fixes.** The constants check out, and point masses give equality. The Description now says $\sum\delta_l^2\ge(\frac19-o(1))n^2$ when $M\le n^2/(3\log_2n)^2$. The route file's $(1-o(1))$ only holds for $M=o(n^2/\log^2n)$.
- **S1122 Correct after fixes.** Thresholds $383/465/603/759$ reproduced by an independent exact script. The tail $n>10^4$ checks out. The real clause needs optimal pieces to be independent, so that $b$ is rational (now spelled out). It is consistent with S0346 (level counting, $n/2$ at depth $2$) and S0341 ($(3/32)n^2$ at depth $2$).
- **S1123 Correct after fixes.** The arithmetic and the minimum are correct, and so is "superlinear iff $\alpha+\theta<1$". At $k=2$ it is equal to S0634 in the worst case. Only one decomposition with $\le\chi$ terms per $n$ is used. Its scope must stay target-specific. Two-strand chains (S0663) have energy $\ge(M+2)^2/4$ in every decomposition of their target, and $\sim M^3/12$ in the presented basis. So every universal energy law with $\theta<1$ is false. Descriptions fixed.
- **S1124** (question): the Statement is fine (target-specific). The outdated "sign chains $\le6$" bullet is replaced, and the S0726 bullet is corrected (profiles $[0^{M-2},2,2]$ at $n=9,10$). S0631 (deprecated) is replaced by S0630.
- **S1125** (conjecture): **not a duplicate**. It is strictly weaker than S0338 and implied by it, and INDEX has no superlinear-$\chi(D^n_2)$ card. Kept, with the coordinator line removed.
- **Prop 3.2 Correct**, checked exactly for $n\le12$. It deserves a card, drafted as **S1160** (`cards-28/`): the general-$n$ identity and $|\chi(D^n_2)-\chi(\sum_{j\ge1}\mathbf 1_{\Lambda_{4j+2}})|\le2$. The "hence unique" at $n=6$ needs S0371 as input.
- Route 26's hand-back sentence "sign chains are capped at depth $6$" and its §4.2 "no example with energy $\ge M^{1+\gamma}$" are outdated by S0663 and S0664. I did not edit the route file.
Scripts: `scripts/r29_28_check.py`, `scripts/r29_28_sieve.py`, `scripts/r29_28_find.py`.
