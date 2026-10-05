# Referee report 05 (round 26) on round 25 route 03 (compression), cards S0141--S0158

**Status (2026-10-05): DONE.** Core holds: S0151, S0152 Correct; S0155 Correct after fixes ($f\ge0$; its `uses:` wrongly listed the goal S0045 and the conjecture cards S0056, S0112, now moved to `related:`; both consequences also follow from S0052 alone). S0153 Wrong in items (4) (unit test vector; counterexample $\varpi\mathbf 1_{S_5}$, $S_5=\{x_1x_2+x_3x_4+x_5=1\}\subset\mathbb F_2^5$) and (6) (ratio flip absorbed by the target), deprecated $\to$ S0440. S0145 $\to$ S0441, S0146 $\to$ S0442, S0148 $\to$ S0443 deprecated for false clauses; S0141, S0142, S0144 Correct; S0143 Correct after fixes; S0158 Gap. With route 02's S0381, (E$^\ast_f$) is equivalent to $A(M)\le f(M)$: the cards' Descriptions overstate the role of minimality (§13). Verdict table §14, hand-back §15.

Notation as in `attacks/round25-exchange/03-compression.md` (route 03) and [[S0100]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$, $v(2)=2$, $R/\varpi=\mathbb F_2$; pieces $s_l=\tau_l\mathbf 1_{A_l}$; depth $e(b)=\max(0,-\min_lv(b_l))$; $L_V=V\cap R^{2^n}$, $L_S(V)=\sum_{s\in\Sigma(V)}Rs$, $L_B=\sum_{s\in B}Rs$.

Verdict scale: **Correct** / **Correct after fixes** (listed; statement unchanged in substance) / **Gap** / **Wrong**.

Script: `scripts/r26_05_counterexamples.py` (exact $\mathbb Z[i]$ arithmetic, $v(z)=v_2(N(z))$). Command `python3 scripts/r26_05_counterexamples.py`; its output is quoted where used (§3, §8, §9, §11). All runs take under a second locally.

## 1. S0151 (Thm 3.2): exchange-stable decompositions exist and attain every $e^{\min}$. Correct

*Setting.* $t\in\mathbb Q(i)^{2^n}$ with $\chi(t)=M$. (Valuations need $b_l\in\mathbb Q(i)$; this is automatic: the $M$ pieces of a rank-attaining decomposition are independent, by [[S0141]], their entries lie in $\mu_4\cup\{0\}$, so the unique coefficients solve a linear system over $\mathbb Q(i)$.) A decomposition is a set of $M$ distinct stabilizer rays with representatives $\tau\mathbf 1_A$, $\tau$ $\mu_4$-valued; changing the representative multiplies $b_l$ by an element of $\mu_4$, so $\vec e(B)$ is well defined.

*Existence.* There are finitely many stabilizer rays on $n$ qubits, hence finitely many rank-attaining decompositions of $t$, hence a lex-minimal $\vec e(B)$ (sequences of the same length $M$, sorted descending, compared lexicographically). The route's appeal to the $M\log_2M$ Cramer bound is unnecessary and in fact only applies to integral $t$ (for non-integral sub-sums $w_W$, which S0150 also covers, depths are bounded by finiteness alone). Cosmetic.

*Lex-minimal implies exchange-stable.* Suppose a sub-web $W$ with $e_W:=e(b|_W)$ and a rank-attaining decomposition $w_W=\sum_{j\le|W|}\beta_jr_j$ of depth $e'<e_W$; then $e_W\ge1$. By [[S0141]] the family $\{s_l\}_{l\notin W}\cup\{r_j\}$ is a rank-attaining decomposition $B'$ of $t$ (in particular no $r_j$ coincides with an outside piece, else $t$ would have fewer than $M$ terms), with coefficients $b|_{[M]\setminus W}$ and $\beta$. Compare the multisets: entries $>e_W$ come only from outside $W$ and are identical in $B$ and $B'$; the number of entries equal to $e_W$ is $\#\{l\notin W:\text{entry}=e_W\}+\#\{l\in W:\text{entry}=e_W\}$ in $B$ (second summand $\ge1$) and only the first summand in $B'$ (all new entries are $\le e'<e_W$). Both vectors have length $M$, so $\vec e(B')<_{\rm lex}\vec e(B)$. Contradiction.

*Consequences for an exchange-stable $B$ with span $V$.*
- $e(b)=e^{\min}(t)$: $B$ is a rank-attaining decomposition, so $e^{\min}(t)\le e(b)$; stability at $W=[M]$ gives $\ge$.
- $e(b|_W)=e^{\min}(w_W)$: by [[S0141]] (heredity) $b|_W$ is a rank-attaining decomposition of $w_W$, so $\le$; stability at $W$ gives $\ge$.
- Sub-webs: a sub-web $W'\subseteq W$ is a sub-web of $B$ with the same sum $w_{W'}$, so stability of $B$ at $W'$ is stability of $b|_W$ at $W'$; rank-attainment by [[S0141]].
- $e(b)=e^{\min}(V,t)$: every stabilizer basis $B'\subseteq\Sigma(V)$ of $V$ is a rank-attaining decomposition of $t$ ($\dim V=M=\chi(t)$, $t\in V$, and no coefficient vanishes, else fewer than $M$ terms), so $e^{\min}(V,t)=\min_{B'}e(B',t)\ge e^{\min}(t)=e(b)$, and $B$ itself is such a basis.

No integrality and no lattice theory is needed; [[S0101]], [[S0103]] are not used (they may stay in `uses:` harmlessly). **Verdict: Correct** (cosmetic: existence by finiteness; $t\in\mathbb Q(i)^{2^n}$ implicit).

*Adversaries.* (i) Rigid 2-qubit span ([[S0105]]): the basis $\{\mathbf 1,i^u\}$ of $V_1$ represents $t_1$ at depth $1$, but $t_1=(i-1)\mathbf 1_{\{x_2=1\}}+i(-1)^{x_2}\mathbf 1_{\{x_1=1\}}$ at depth $0$, so the lex-minimal decomposition is the latter and $V_1$'s basis is not exchange-stable, consistent with $e^{\min}(V_1,t_1)=1\ne0=e^{\min}(t_1)$; the theorem's last clause holds for the span of the depth-$0$ decomposition. (ii) Deep chain: not rank-attaining ($\chi(\mathbf 1_{H_0})=1$); the theorem returns the one-piece decomposition. (iii) Sieve pair: see §3, Lemma 3.1: the pair $\frac12(\mathbf 1_A\mp(-1)^q\mathbf 1_A)$ is exchange-stable whenever its target has $e^{\min}=2$.

*Unrefereed dependencies.* S0141 (refereed Correct in §10 below); S0100, S0140, S0150 are definitions.

## 2. S0152 (Thm 3.3): reduction to totally deep webs. Correct

Let $t$ be integral, $e=e^{\min}(t)>0$, $B$ exchange-stable (§1), $W=\{l:v(b_l)<0\}$. $W\ne\emptyset$ since $e(b)=e>0$. For $l\notin W$, $v(b_l)\ge0$ means $b_l\in R$, and $s_l\in R^{2^n}$, so $t^\ast:=t-\sum_{l\notin W}b_ls_l=\sum_{l\in W}b_ls_l\in R^{2^n}$; take $\{r_j\}=\{s_l\}_{l\notin W}$, $c_j=b_l$, $m=|W|$. By §1 (sub-web clause) $b|_W$ is an exchange-stable rank-attaining decomposition of $t^\ast$, so $\chi(t^\ast)=m$; it is totally deep by the choice of $W$; its depth is $e(b|_W)=e(b)=e$ (the maximum is attained inside $W$, outside entries are $0$); $e^{\min}(t^\ast)=e(b|_W)=e$ and $e^{\min}(V_W,t^\ast)=e$ by §1 applied to $b|_W$. **Verdict: Correct.**

*Remark on "integral".* $t^\ast$ is $R$-integral, not necessarily $\mathbb Z[i]$-integral ($c_j\in R$ may have odd denominators). This is harmless everywhere the card is used: for an odd $d\in\mathbb Z[i]$ with $dt^\ast\in\mathbb Z[i]^{2^n}$, multiplication by the $R$-unit $d$ preserves rank-attainment, exchange-stability, total depth and every valuation. So (E$^\ast$) in [[S0155]] may be read for either notion of integrality, and S0156/S0157 (stated for $\mathbb Z[i]$-integral $t$) are equivalent to their $R$-integral forms.

*Adversaries.* Sieve pair: $W$ is the whole decomposition, $t^\ast=t$. Deep chain and rigid tower: theorem vacuous resp. conditional on [[S0154]].

*Unrefereed dependencies.* S0151 (this report: Correct), S0141 (Correct, §10).

## 3. S0153 (Cor 3.4): profile of a totally deep exchange-stable web. Wrong in items (4) and (6); (1), (2), (3), (5) Correct

Setting: $t^\ast=\sum_{l\in W}b_ls_l$ totally deep, exchange-stable, rank-attaining, $t^\ast\in R^{2^n}$, depth $e\ge1$, $m=|W|$; $g_l=\varpi^eb_l\in R$.

**(1) Correct.** At $x\in\bigcup_WA_l$: $m(x)<0\le v(t^\ast(x))$, so [[S0144]] (re-derived in §7) gives an even number $\ge2$ of pieces at the minimal valuation, hence $\mu_W(x)\ge2$. Only total depth and integrality are used.

**(2) Correct.** Reduce $\varpi^et^\ast=\sum_Wg_ls_l$ modulo $\varpi$: the left side is $0$ ($e\ge1$), units reduce to $1$, non-units to $0$, so $\sum_{v(b_l)=-e}\mathbf 1_{A_l}=0$ in $\mathbb F_2^{2^n}$, a nontrivial dependence; $\rho_2(W)<m$.

**(3) Correct.** $W$ is independent ([[S0141]]); for a row set $X$ with $E[X,W]$ nonsingular, $t^\ast|_X=E[X,W]b$ and Cramer gives $b_l=\det E[X,W^{(l)}]/\det E[X,W]$ with $W^{(l)}$ the matrix with column $l$ replaced by $t^\ast|_X\in R^X$; so $v(b_l)\ge-v(\det E[X,W])$ for all $l$, i.e. $v(\det)\ge e$. The minor lies in $\mathbb Z[i]$ and Hadamard gives $v(\det)\le2\log_2|\det|\le\sum_{x\in X}\log_2\mu_W(x)$ (as in referee 08 §3). For $\max\mu_W\le2$: propagation along a spanning tree of each component (referee 08 §6(2)), using only independence and an $R$-integral right side, gives $e\le2$. So $e>2$ forces $\max\mu_W\ge3$.

**(5) Correct**, resting on [[S0203]] (unrefereed). The first two clauses are [[S0142]](b) and [[S0143]](1)–(3) (which need only rank-attainment). For a $P$-invariant sub-web $W'$: by [[S0203]], $\chi(\Pi_{\pm}w_{W'})=\dim\Pi_\pm V_{W'}$ and these add up to $|W'|$, so the union of rank-attaining decompositions of $\Pi_+w_{W'}$ and $\Pi_-w_{W'}$ (independent, as $\Pi_+V\cap\Pi_-V=0$) is a rank-attaining decomposition of $w_{W'}$ of depth $\max_\pm e^{\min}(\Pi_\pm w_{W'})$; exchange-stability gives $e(b|_{W'})\le\max_\pm e^{\min}(\Pi_\pm w_{W'})$, and for $Z$-type $P$ [[S0203]] gives $e^{\min}(\Pi_\pm w_{W'})\le e(b|_{W'})$. Equality.

**(4) Wrong.** Item (4) is exactly the unit-normalised certificate that referee 08 refuted for S0102/S0107(5) (coordinator's History note on the card asked the referee to confirm whether it is used "in that form": it is). The route's justification ("01 Prop 1.4") is the refuted extension step. A counterexample inside the class of the card needs a totally deep exchange-stable web; the following two lemmas provide an unconditional one.

**Lemma 3.1 (rank-2 indicator targets). Proved.** Let $S\subseteq\mathbb F_2^n$ be a non-flat with $\chi(\mathbf 1_S)=2$, and let $\mathbf 1_S=a\,\tau\mathbf 1_A+b\,\tau'\mathbf 1_{A'}$ be a rank-$2$ decomposition.
1. If $A\ne A'$, then $S=A\triangle A'$ and $a,b$ are units.
2. If $A=A'$, then $v(a)=v(b)=-2$.
3. If $|S|\ge2^{m(S)+2}$, $m(S)$ the largest dimension of a flat inside $S$, then $S$ is not the symmetric difference of two distinct flats; hence every rank-attaining decomposition of $\mathbf 1_S$ is a same-flat pair with both coefficients of valuation $-2$, $e^{\min}(\mathbf 1_S)=2$, and every such decomposition is exchange-stable.

*Proof.* (1) If $A\setminus A'$ and $A'\setminus A$ are both nonempty: at $x\in A\setminus A'$, $\mathbf 1_S(x)=a\tau(x)\ne0$, so $a\tau(x)=1$, $a\in\mu_4$ and $A\setminus A'\subseteq S$; likewise $b\in\mu_4$, $A'\setminus A\subseteq S$; on $A\cap A'$ the value lies in $\mu_4+\mu_4=\{0,\pm2,\pm2i\}\cup\varpi\mu_4$, which never contains $1$, so it is $0$. Hence $S=A\triangle A'$. If $A\subsetneq A'$: $b\in\mu_4$ as before and $A'\setminus A\subseteq S$; on $A$ the values $a\tau+b\tau'$ lie in $\{0,1\}$. If the value $0$ occurs, $|a|=1$, and then the value $1$ cannot occur ($|1-u|\in\{0,\sqrt2,2\}$ for $u=b\tau'(y)\in\mu_4$), so the value is $0$ on all of $A$, $S=A'\setminus A=A\triangle A'$ and $a=-b\tau'/\tau$ is a unit; otherwise the value is $1$ on all of $A$ and $S=A'$ is a flat, excluded. (2) $\mathbf 1_S=\tau(a+b\rho)\mathbf 1_A$ with $\rho=\tau'/\tau$ a Clifford phase on $A$. $S\ne A$ as $S$ is not a flat, so at $y\in A\setminus S$, $\rho(y)=-a/b=:\rho_0$, and $\rho_0\in\mu_4$. At $x\in S$, $b(\rho(x)-\rho_0)=\overline{\tau(x)}$ is a unit, $\rho(x)\ne\rho_0$, so $v(b)=-v(\rho(x)-\rho_0)\in\{-1,-2\}$ and $v(a)=v(b)$. If $v(b)=-1$ then $\rho/\rho_0\in\{\pm i\}$ exactly on $S$ and $=1$ on $A\setminus S$; writing the Clifford phase $\rho/\rho_0=i^{\lambda+c}(-1)^{q}$ ($\lambda$ affine, $c$ constant), $S=A\cap\{\lambda\ne c\ (2)\}$ is a flat: excluded. So $v(a)=v(b)=-2$. (3) If $S=A\triangle A'$ with $A\ne A'$ flats: disjoint flats give a flat of size $\ge|S|/2$ inside $S$; nested $A\subsetneq A'$ gives $A'\setminus H\subseteq S$ for a hyperplane $H\supseteq A$ of $A'$, size $|A'|/2>|S|/2$; otherwise $A\cap A'$ is a proper nonempty subflat of both, $A\setminus H\subseteq S$ for a hyperplane $H\supseteq A\cap A'$ of $A$, so $S$ contains flats of sizes $|A|/2$ and $|A'|/2$ while $|S|<|A|+|A'|$. In all cases $2^{m(S)}>|S|/4$. So under the hypothesis only (2) occurs: every rank-attaining decomposition has depth $2$, $e^{\min}(\mathbf 1_S)=2$. Exchange-stability: the whole web has depth $2=e^{\min}(\mathbf 1_S)$; a singleton $\{b_ls_l\}$ has depth $2$, and the only rank-$1$ decompositions of $b_ls_l$ are $(b_l\zeta^{-1})(\zeta s_l)$, $\zeta\in\mu_4$, of depth $2$. $\square$

(This re-derives, independently, the first clause and the counting clause of [[S0181]], which is a wave-2 referee target; I do not referee S0181 here.)

*Example.* $S_5=\{x\in\mathbb F_2^5:x_1x_2+x_3x_4+x_5=1\}$, $|S_5|=16$. A flat inside $S_5$ projects injectively (forget $x_5$) onto a flat of $\mathbb F_2^4$ on which $x_1x_2+x_3x_4$ is affine, i.e. on whose direction the symplectic form vanishes; such directions have dimension $\le2$. So $m(S_5)=2$ and $|S_5|=16\ge2^{4}$. $S_5$ is not a flat, $\mathbf 1_{S_5}=\frac12\mathbf 1-\frac12(-1)^q$ with $q=x_1x_2+x_3x_4+x_5$, so $\chi(\mathbf 1_{S_5})=2$. Script, Part A (exhaustive over the $2451$ flats of $\mathbb F_2^5$):
```
Part A: |S| = 16 ; #subspaces = 374 ; #flats = 2451
  S is a flat: False
  flats of size >= 8 inside S: 0 ; largest flat inside S has size 4
  pairs of distinct flats with A xor A' = S: 0
  identity 2*1_S = 1 - (-1)^q holds: True
```
So $D:=\{\frac12\mathbf 1,\,-\frac12(-1)^q\}$ is a totally deep, exchange-stable, rank-attaining decomposition of $\mathbf 1_{S_5}$ of depth $2$ (a "sieve pair" at $n=5$).

**Lemma 3.2 (scaling by $\varpi$). Proved.** If $B=(b_l,s_l)$ is an exchange-stable decomposition of $t$, then $\varpi B=(\varpi b_l,s_l)$ is an exchange-stable decomposition of $\varpi t$, with entries $\max(0,e_l-1)$. *Proof.* $\chi(\varpi w)=\chi(w)$ and the rank-attaining decompositions of $\varpi w$ are exactly those of $w$ with coefficients multiplied by $\varpi$; depth transforms by the nondecreasing map $e\mapsto\max(0,e-1)$, so $e^{\min}(\varpi w)=\max(0,e^{\min}(w)-1)$ and $e(\varpi b|_W)=\max(0,e(b|_W)-1)=e^{\min}(\varpi w_W)$ for every sub-web. $\square$

**Counterexample to (4).** $\varpi D$ decomposes $t^\ast=\varpi\mathbf 1_{S_5}$ with coefficients $\pm\varpi/2$ of valuation $-1$: totally deep, exchange-stable (Lemmas 3.1, 3.2), rank-attaining, depth $e=1$. For every $\phi\in R^{2^n}$, $\phi(t^\ast)=\varpi\phi(\mathbf 1_{S_5})\in\varpi R$ is not a unit. So (4) fails. In the language of [[S0240]](3): $t^\ast\in\varpi L_{V}$. (The pair $D$ itself does satisfy (4): $\phi=\delta_x+\delta_y$, $x\in S_5$, $y\notin S_5$, has $\phi(\mathbf 1)=2$, $\phi((-1)^q)=0$, $\phi(\mathbf 1_{S_5})=1$; $V$ is rigid since neither level set of $q$ is a flat.) Referee 08's $2t_1^{\otimes4}$ is a second counterexample if the rigid tower is exchange-stable ([[S0154]]).

*Correct form of (4).* $e=e^{\min}(V_W,t^\ast)$ (§1) and $t^\ast\in L_{V_W}$, so [[S0240]](2) gives $\psi\in R^{2^n}$ with $\psi(t^\ast)\ne0$ and $\min_{s\in\Sigma(V_W)}v(\psi(s))\ge e+v(\psi(t^\ast))$ (re-derived: take $\phi\in L_S(V_W)^\vee$ with $v(\phi(t^\ast))=-e$ from a dual Smith basis, put $\psi=\varpi^{a_{\max}(V_W)}\phi$, which is $R$-valued on $L_{V_W}$ and extends to $R^{2^n}$ because $L_{V_W}$ is saturated, hence a direct summand); the unit-normalised form holds iff $t^\ast\notin\varpi L_{V_W}+\{x\in V_W:\varpi^{e-1}x\in L_S(V_W)\}$ ([[S0240]](3)).

**(6) Wrong as stated.** Take $D$ (depth $2$). Every point of $\mathbb F_2^5$ lies in both pieces, which are the unique minimal pair. At $x_0$ with $q(x_0)=0$: $\rho(x_0)=(-1)^{q(x_0)}=1$, $\mathbf 1_{S_5}(x_0)=0$, excess $\delta(x_0)=\infty\ge3$. At $x$ with $q(x)=1$: $\rho(x)=-1\ne\rho(x_0)$, a ratio flip, $\delta(x)=v(1)-(-2)=2$, and there is no third piece at all: the flip is absorbed by the target, $v(t^\ast(x))=0=m(x)+\delta(x)$. The route's Cor 3.4(6) and the card both omit this alternative, which [[S0145]]'s own statement contains. *Correct form:* at such $x$ either $v(t^\ast(x))=m(x)+\delta(x)$, which needs $m(x)\ge-2$ as $t^\ast$ is integral, or some third piece through $x$ has valuation in $\{m(x)+1,\dots,m(x)+\delta(x)\}\subseteq\{m(x)+1,m(x)+2\}$; in particular a third piece exists whenever $m(x)\le-3$ (and "exactly $m(x)+\delta(x)$" is false in general, §8).

**Ledger action.** S0153 `deprecated`, `superseded_by: S0440`; S0440 (status proved, proofs this file) restates (1), (2), (3), (5) unchanged, (4) in the relative form with the unit form characterised, (6) in the corrected form; its `uses:` adds [[S0143]]'s corrected successor S0444, [[S0240]], and the corrected flip lemma S0441 (the card's `uses:` lacked S0143 although (5) cites it).

*Adversaries.* Sieve pair $D$: (1)–(3), (5) hold ((3): the minor at $x_0,x$ is $\det\begin{pmatrix}1&1\\1&-1\end{pmatrix}=-2$, $v=2=e$, Hadamard tight); (4) holds for $D$, fails for $\varpi D$; (6) fails for $D$. Deep chain: excluded by (5). Rigid tower: conditional on [[S0154]]; if exchange-stable, uniformly deep with all $2^m$ pieces minimal at every point (even, (1)), $\rho_2=1$ ((2)), $e=m\le\sum_X\log_2\mu=m\cdot 2^m$ ((3)).

*Unrefereed dependencies of S0440.* S0203 (route 06, wave 2), S0240 (referee 08's own card, proved, no independent referee; its clause (2) re-derived above), S0053 is refereed; S0141–S0144 refereed here.

## 4. S0155 (Prop 4.1): (E$^\ast_f$) gives $e^{\min}(t)\le f(\chi(t))$; consequences for the goal. Correct after fixes (one statement fix, dependency list corrected)

**First clause.** Let $t$ be integral with $M=\chi(t)$. If $e:=e^{\min}(t)>0$, [[S0152]] gives a totally deep exchange-stable rank-attaining decomposition of an integral $t^\ast$ with $|W|=m\le M$ and depth $e$; (E$^\ast_f$) gives $e\le f(m)\le f(M)$ as $f$ is nondecreasing ($R$- versus $\mathbb Z[i]$-integrality of $t^\ast$ is immaterial, §2). **Fix F1:** if $e^{\min}(t)=0$ the conclusion reads $0\le f(\chi(t))$, which the hypothesis does not give. The literal statement is false for nondecreasing $f$ with negative values: $f(1)=-1$, $f(m)=m\log_2m$ for $m\ge2$ satisfies (E$^\ast_f$) (no totally deep integral web has $|W|=1$, since $bs$ integral forces $b\in R$; for $|W|\ge2$ use [[S0153]](3), Correct: $e\le m\log_2\max\mu_W\le m\log_2m$), while every stabilizer state $t$ has $e^{\min}(t)=0>f(1)$. The fix is to read $f\ge0$ (depth bounds are nonnegative), or to state the conclusion for $t$ with $e^{\min}(t)>0$. All uses in the ledger have $f\ge0$ ($Cm^\theta$; $C\log_2m+C'$ may be replaced by $C\log_2m+\max(C',0)$, a weaker hypothesis), so nothing downstream changes. I classify this as a fix of a degenerate case, not a wrong statement; the coordinator may prefer to deprecate (see Hand-back).

**Polynomial clause: Correct.** (E$^\ast_f$), $f=Cm^\theta$, applied to $t=\mathbf 1_{\Lambda_5}$ (with $\chi(\mathbf 1_{\Lambda_5})=\chi(D^n_5)$, a scalar multiple) gives $e^{\min}(\mathbf 1_{\Lambda_5})\le C\chi(D^n_5)^\theta$, which is the statement of [[S0112]]. [[S0111]] (refereed) lists exactly this as sufficient for (W), and (W) gives $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$ (the argument is per $n$: if $M\le n^{2+\epsilon}$, then $e^{\min}\le Cn^{(2+\epsilon)\theta}<\frac15n^{3/5-\epsilon'}$ for small $\epsilon,\epsilon'$ since $2\theta<3/5$, which is (W) at that $n$, contradicting Cor 10.2 of [[S0054]]). That is [[S0045]]; [[S0043]] (refereed) transfers it to $\chi(T^{\otimes m})=\Omega(m^{2+\eta})$. Independent re-derivation avoiding the off-$U$ machinery: an exchange-stable decomposition of $\mathbf 1_{\Lambda_5}$ has every coefficient of valuation $\ge-e$ with $e=e^{\min}(\mathbf 1_{\Lambda_5})$; [[S0052]] (refereed; route-24 Thm 4.2) with $k=5$ and $T=\lceil\log_2N+\frac52(e+3)\rceil$ gives $M\ge N/D_5(T)$; if $M\le n^{2+\epsilon}$ then $T=O(n^{(2+\epsilon)\theta})$ and $M\ge c\,n^{5-5(2+\epsilon)\theta}$, which exceeds $n^{2+\epsilon}$ once $\epsilon(1+5\theta)<3-10\theta$. So the polynomial clause also follows from [[S0052]] alone. The route's displayed chain "$\nu_T(y)>\frac25(T+1-a_N)-3\le e^\ast_T$" is garbled; it should read $e^\ast_T\le CM^\theta<\frac25(T+1-a_N)-3<\nu_T(y)\le e^\ast_T$ (cosmetic).

**Log clause: Correct, but the cited dependency is the wrong card.** The route cites "Prop 10.7b's log form ([[S0056]] log reading, 01 Cor 6.3)". [[S0056]] is the *conjecture* card (Conj 10.7a); Prop 10.7b is only in the route-10 file, and [[S0111]]'s statement covers only the polynomial form. The log form follows from [[S0052]] directly: $M\le N$ always (point masses), so with $e\le C\log_2M+C'$ the threshold $T=\lceil\log_2N+\frac52(e+3)\rceil=O(\log n)$ and $M\ge N/D_5(T)=\Omega(n^5/\log^5n)$. (This is the proof of Prop 10.7b's log form in `attacks/round24-k5/10-exact.md` §3.2, refereed Correct in `11-referee-10.md` §3.2.)

**Dependency on S0045 and other conjecture cards.** The card's `uses:` contains [[S0045]] (the goal, a conjecture), [[S0056]] and [[S0112]] (conjectures). None of them is a premise: S0045 and S0112 are *conclusions* of the implication, and S0056 is cited for a proposition proved elsewhere. Because an open conjecture counts as `stated` in the effective-status computation, these entries would make S0155 permanently "conditional on the goal", which is false. **Ledger action:** I moved S0045, S0056, S0112 from `uses:` to `related:` and added [[S0052]] and [[S0151]] (used through S0152) to `uses:`; History records the change. The coordinator should check this edit (it changes frontmatter, not the Statement).

**Quantifiers.** The route's quantifier discussion (one exchange-stable decomposition of $\mathbf 1_{\Lambda_5}$, its single deep sub-web, one threshold, high depth only) is consistent with the proof: only $e(b)$ of one exchange-stable decomposition enters. One further remark: the converse of the first clause also holds (if $e^{\min}(t)\le f(\chi(t))$ for all integral $t$, then a totally deep exchange-stable web has depth $e^{\min}(t^\ast)\le f(\chi(t^\ast))=f(|W|)$ by §1), so (E$^\ast_f$) for nonnegative nondecreasing $f$ is *equivalent* to the universal law, as S0156's description says.

*Adversaries.* All known hereditarily rigid examples have depth $\le2\log_2|W|$ (sieve pair $2=2\log_22$; the $n=5$ pair $D$ of §3 likewise; rigid tower $m=\log_2 2^m$ if exchange-stable), consistent with (E$^\ast$) for $f=2\log_2m$; the deep chain is not rank-attaining. Nothing tests the implication itself, which is formal.

**Verdict: Correct after fixes** (F1: $f\ge0$; cosmetic: garbled chain in the route; dependencies corrected). *Unrefereed dependencies:* S0151, S0152 (Correct here), S0150/S0100 definitions; S0052, S0054, S0111, S0043 refereed.

## 5. S0143 (Prop 2.1, Cor 2.4): generalised deep chains absent. Correct after fixes

Rank-attaining $t=\sum_lb_ls_l$, sub-web $W$, $H=\{\ell=0\}\supseteq\mathrm{supp}\,w_W$. The restriction of a stabilizer state to a flat is a stabilizer state or $0$ ($\tau|_{A\cap H}$ is Clifford on the flat $A\cap H$).
- (1), (2): $w_W=w_W\mathbf 1_H=\sum_Wb_l\,s_l|_H$ exhibits $w_W$ in the span of $\{s_l|_H\}_{l\in W}$; if some restriction vanishes or they are dependent this span has dimension $<|W|$, contradicting [[S0142]] (or directly: $\chi(w_W)<|W|$ against hereditary rigidity, [[S0141]]).
- (3): if $Z^\ell V_W=V_W$, then $V_W$ is closed under restriction to $H$ and to $\{\ell=1\}$, so $V_W=V_W|_H\oplus V_W|_{\{\ell=1\}}$ and $w_W\in V_W|_H$, a space spanned by the stabilizer states (or zeros) $s_l|_H$ of dimension $|W|-\dim\Pi_-V_W<|W|$: contradiction with [[S0142]]. This direct argument does not need [[S0203]].
- (4): a sub-web $W'$ with $|W'|\ge2$ and $w_{W'}\propto$ a stabilizer state violates [[S0142]](b) (via heredity, [[S0141]]).

*Fix F1 (statement, degenerate case).* As worded, (4) reads "$|W|\ge2$ and some tail of $W$ (under any ordering) has sum proportional to a stabilizer state"; a tail of size $1$ always has this property, so the literal clause would forbid every $W$ with $|W|\ge2$. The route's Cor 2.4 has the intended condition $|W_{\ge j}|\ge2$, and the proof is for that. Read: "some tail $W'$ with $|W'|\ge2$". *Consequence clause:* the deep chain $W$ (all $2L+1$ pieces, sum $\mathbf 1_{H_0}$) is excluded by (4), and also by (1) with $\ell=c_0$ (pieces $P_t,Q_t$, $t\ge1$, lie in $\{c_0=1\}$ while $\mathrm{supp}\,\mathbf 1_{H_0}\subseteq\{c_0=0\}$); a decoration (a piece replaced by its chain times an extension of its phase) is excluded by (4). Correct.

*Remark (route 02, Thm 1.2 and Remark 1.3 of `attacks/round26-towers/02-tall-towers.md`; I checked Lemma 1.1 and Thm 1.2).* The exclusion is of exact coefficient vectors, not of shapes: perturbing the chain's target by a generic integral combination of its pieces keeps all pieces and all negative valuations and makes the decomposition rank-attaining. So S0143 is correct but says nothing about the *shape* of rank-attaining decompositions; see §13.

**Verdict: Correct after fixes** (F1; the coordinator may prefer deprecation, see Hand-back). *Unrefereed dependencies:* S0141, S0142 (Correct here); S0203, S0204, S0208 (route 06) are listed in `uses:` but not needed by the proof above.

## 6. S0142 (Lemma 1.3): exchange principle in rank form. Correct (check)

$w_W\in V'$, $V'$ spanned by stabilizer states: a spanning set contains a basis, so $w_W$ is a combination of $\dim V'$ stabilizer states and $\chi(w_W)\le\dim V'$; hereditary rigidity gives $|W|=\chi(w_W)$. (a) $V'=\mathrm{span}\{\delta_x:x\in\mathrm{supp}\,w_W\}$ (points are flats). (b) immediate. (c) $V'=\mathrm{span}\{s_l|_F\}$, of dimension $|W|$ iff the restrictions are nonzero and independent. (d) is [[S0203]] cited (unrefereed). **Correct.**

## 7. S0144 (Lemma 2.5): even cancellation. Correct

$\varpi^{-m(x)}t(x)=\sum_{x\in A_l}\varpi^{-m(x)}b_l\tau_l(x)$; the left side has valuation $\ge1$ since $v(t(x))>m(x)$; terms with $v(b_l)>m(x)$ lie in $\varpi R$; the $k$ terms with $v(b_l)=m(x)$ are units, each $\equiv1\pmod\varpi$ ($R/\varpi=\mathbb F_2$). So $k\equiv0\pmod 2$; $k\ge1$ by definition of $m(x)$, so $k\ge2$. No independence, minimality or integrality used. **Correct.** *Adversaries:* chain at $X_s$: three pieces, $P_{s-1}$ at $-2(s-1)$, $P_s,Q_s$ at $-2s$: two minimal (holds); tower: $2^m$ minimal (holds); pair $D$: two (holds).

## 8. S0145 (Lemma 2.6): ratio flip. Wrong in the last clause; corrected card S0441

*First part, Correct.* On $X_{ll'}$: $b_l\tau_l(x)+b_{l'}\tau_{l'}(x)=b_l\tau_l(x)(1+c\rho(x))$ with $\rho=\overline{\tau_l}\tau_{l'}=\tau_{l'}/\tau_l$, $c=b_{l'}/b_l$ a unit, and this equals $t(x)-r(x)$, $r(x)=\sum_{j\ne l,l'}b_j\tau_j(x)$, all of whose terms have $v(b_j)>m(x)$; so $v(1+c\rho(x))=\delta(x)$, and $\delta(x)>0$ because $v(t(x)-r(x))\ge\min(v(t(x)),v(r(x)))>m(x)$. With $\zeta=\rho(x)/\rho_0\in\{-1,\pm i\}$: $1+c\rho(x)=(1-\zeta)+\zeta(1+c\rho_0)$, $v(1-\zeta)\in\{1,2\}<3\le v(1+c\rho_0)$, so $\delta(x)=v(1-\zeta)$.

*Last clause, Wrong.* "Either $v(t(x))=m(x)+\delta(x)$ or a third piece through $x$ has valuation exactly $m(x)+\delta(x)$." What follows from $v(t(x)-r(x))=m(x)+\delta(x)$ is only: if $v(t(x))\ne m(x)+\delta(x)$ then $v(r(x))\le m(x)+\delta(x)$, so some third piece has valuation in $\{m(x)+1,\dots,m(x)+\delta(x)\}$. When $\delta(x)=2$ two third pieces at $m(x)+1$ can produce $v(r(x))=m(x)+2$ with no piece at $m(x)+2$. Script, Part B (independent pieces $\mathbf 1$, $(-1)^{x_1}$, $\delta_{(1,0)}$, $\mathbf 1_{\{x_2=0\}}$ on $\mathbb F_2^2$, coefficients $\varpi^{-3},-\varpi^{-3},-\varpi^{-2},i\varpi^{-2}$) and Part B2 (same mechanism on $\mathbb F_2^3$ with integral target $t=\mathbf 1_{\{x_1=x_2\}}$, pieces dependent, which the card allows: "an exact decomposition"):
```
Part B: valuations of b: [-3, -3, -2, -2]
  point (0, 0): m=-3, minimal pieces=[0, 1], rho=(1, 0), delta=inf, v(t)=-2, third-piece valuations=[-2]
  point (1, 0): m=-3, minimal pieces=[0, 1], rho=(-1, 0), delta=2, v(t)=inf, third-piece valuations=[-2, -2]
  det of the 4x4 evaluation matrix: (2, 0) (nonzero: independent)
Part B2: valuations of b: [-3, -3, -2, -2, -2, -2, -1, -1]
  t = {(0, 0, 0): (1, 0), (1, 1, 0): (1, 0), (0, 0, 1): (1, 0), (1, 1, 1): (1, 0)} (integral)
  point (0, 0, 0): m=-3, minimal=[0, 1], rho=(1, 0), delta=inf, v(t)=0, third-piece valuations=[-2, -2]
  point (1, 0, 0): m=-3, minimal=[0, 1], rho=(-1, 0), delta=2, v(t)=inf, third-piece valuations=[-2, -2]
```
At $x=(1,0)$ resp. $(1,0,0)$: $m=-3$, $\delta=2$, $v(t(x))=\infty\ne-1$, and the third pieces sit at $-2$, none at $-1$. When at most one third piece passes through $x$ (e.g. $\mu\le3$, as in [[S0146]](3)) "exactly" is right. **Ledger action:** S0145 `deprecated`, `superseded_by: S0441` (first part unchanged; last clause: "either $v(t(x))=m(x)+\delta(x)$ or some third piece through $x$ has valuation in $\{m(x)+1,\dots,m(x)+\delta(x)\}$; exactly $m(x)+\delta(x)$ if $x$ lies in at most one third piece").

## 9. S0146 (Prop 2.7): deep webs of multiplicity at most 3. (1), (2), (3), (5) Correct; (4) Wrong; corrected card S0442

Setting: $t_W=\sum_Wb_ls_l$ integral, all $v(b_l)<0$, $\mu_W\le3$, depth $e$.
- **(1) Correct.** At $x\in\bigcup_WA_l$, $m(x)<0\le v(t_W(x))$; [[S0144]] gives an even number of minimal pieces, at most $\mu_W(x)\le3$, hence exactly $2$; a third piece is strictly higher.
- **(2) Correct.** At $x\in A_l$, $l\in W^{(1)}$, $m(x)=-e$ is attained by $l$ and, by (1), by exactly one other piece, necessarily in $W^{(1)}$. So $W^{(1)}$ covers its support exactly twice and each $A_l$ is the disjoint union of the $A_l\cap A_{l'}$, $l'\in W^{(1)}\setminus\{l\}$.
- **(3) Correct.** At a pure shared point $x_0$ (only $l,l'$), $r(x_0)=0$ and $\delta(x_0)=v(t_W(x_0))+e\ge e\ge3$. At a shared point $x$ with $\rho(x)\ne\rho(x_0)$: $x\in X_{ll'}$ by (1)–(2), $\delta(x)\in\{1,2\}$ by the (correct) first part of [[S0145]], and $v(t_W(x))\ge0>-e+2\ge m(x)+\delta(x)$; so $v(r(x))=m(x)+\delta(x)$, and since at most one third piece passes through $x$, it has valuation exactly $-e+\delta(x)\in\{-e+1,-e+2\}$. (This is the case where [[S0145]]'s "exactly" is true.)
- **(5) Correct** (spanning-tree propagation, §3(3); [[S0053]]).
- **(4) Wrong.** "A $2$-component $\{l,l'\}$ has $A_l=A_{l'}$" is correct (by (2), $A_l=A_l\cap A_{l'}$ and symmetrically), and the sum is $b_l\tau_l(1+c\rho)\mathbf 1_A$ with $c=b_{l'}/b_l$ a unit. The two further claims fail:
  - *"supported on a level set of $\rho$"* needs $1+c\rho_0=0$ exactly for a value $\rho_0$, which nothing forces (deep cancellation is only modulo a power of $\varpi$). Script, Part C(ii): $A=\mathbb F_2$, pieces $\mathbf 1,(-1)^x$, $b=\varpi^{-2}(1,c)$, $c=-1+\varpi^3=-3+2i$:
    ```
    Part C(ii): c = (-3, 2) v(c) = 0
      varpi^2*t = [(-2, 2), (4, -2)] ; v(t) = [1, 0] (both >= 0: integral, full support)
    ```
    a deep web ($v(b_l)=-2$, $\mu=2$, integral sum) whose only component has full-support sum.
  - *"compressible iff $\rho=\pm(-1)^q$ with that level set a flat"*, direction $\Rightarrow$: Part C(i): $A=\mathbb F_2$, pieces $\mathbf 1,i^x$, $b=(\varpi^{-1},-\varpi^{-1})$:
    ```
    Part C(i): varpi*t = [(0, 0), (1, -1)] ; v(t) = ['inf', 0] ; support size 1
    ```
    the sum is $-i\delta_1$, a stabilizer state (compressible), but $\rho=i^x$ is not real.
  - Direction $\Leftarrow$ (route 02's observation, [[S0383]]; checked here): in the deep chain ([[S0055]]) add $1$ to the coefficient of $P_L$, i.e. $t=\mathbf 1_{H_0}+\omega_{P_L}\mathbf 1_{P_L}$. The deep web $\{P_t,Q_t\}_{t\ge1}$ has integral sum, valuations unchanged ($v(2^{-L}+1)=-2L$), $\mu\le3$; its top level $\{P_L,Q_L\}$ is a $2$-component on $P_L=Q_L=X_L\sqcup Y_L$ with real ratio $\rho=(-1)^{x_{a_L}}$ whose level sets $X_L,Y_L$ are flats, yet the pair sum is $(-1)^L\big((2^{1-L}+1)\mathbf 1_{X_L}+\mathbf 1_{Y_L}\big)$: full support, two different moduli, not proportional to a stabilizer state. For integral perturbations $k_{P_L}\ne k_{Q_L}$ the values are $2^{1-L}+k_P+k_Q$ and $k_P-k_Q$, never of equal modulus, so the same holds for route 02's rank-attaining perturbed chain ([[S0383]]): hereditary rigidity does not rescue (4).

  *Correct form (S0442 (4)).* A $2$-component has $A_l=A_{l'}=:A$ and sum $b_l\tau_l(1+c\rho)\mathbf 1_A$; it is compressible ([[S0142]](b)) iff this is a multiple of a stabilizer state. If $\rho=\pm(-1)^q$ is real and $1+c\rho_0=0$ for a value $\rho_0$, the sum is $2b_l\tau_l\mathbf 1_{A\cap\{\rho\ne\rho_0\}}$, compressible iff $A\cap\{\rho\ne\rho_0\}$ is a flat. Neither realness nor exact vanishing is automatic (examples above).

*Consequence for the route.* Q 2.8 / [[S0147]] ("residual = quadric chains") was derived from (4): the residual is larger (pairs with flat level sets but inexact cancellation survive), and route 02 ([[S0383]]) refutes the literal [[S0147]] with the perturbed chain itself. **Ledger action:** S0146 `deprecated`, `superseded_by: S0442`. *Unrefereed dependencies of S0442:* S0110 (refereed), S0053 (refereed), S0144 (Correct here), S0441 (this report).

## 10. S0141 (Lemma 1.2): minimality equals hereditary rigidity. Correct (check)

($\Leftarrow$) $W=[M]$. ($\Rightarrow$) $\chi(w_W)\le|W|$ always; if $\chi(w_W)=r<|W|$, replacing $W$ by $r$ pieces represents $t$ with $M-|W|+r<\chi(t)$ terms. Exchange: the new family has exactly $M$ terms representing $t$, so it is rank-attaining; a dependence or a repeated ray would give fewer terms, so it is independent, coefficients are unique and the depth is read blockwise. Heredity is ($\Rightarrow$) applied inside. ($W=\emptyset$, $w=0$, $\chi(0)=0$ is consistent.) **Correct.**

## 11. S0148 (Prop 2.10, Ex 2.11): single extra $\mathbb F_2$-dependence. First part Correct; triangle clause Wrong; corrected card S0443

*Cyclic quotient, Correct.* $W$ independent, $E_W\in R^{2^n\times m}$, $L_W$ its column lattice, $L_{V_W}$ its saturation. Smith form over the DVR: $L_{V_W}/L_W\cong\bigoplus_iR/\varpi^{c_i}$, and the number of $c_i=0$ is $\mathrm{rank}(E_W\bmod\varpi)=\rho_2(W)$ (units reduce to $1$). With $\rho_2=m-1$ exactly one $c_i>0$, the quotient is cyclic of order $\varpi^a$, $a=\sum c_i$ = the $m$-th determinantal divisor $=\min_Xv(\det E_W[X,W])\ge1$. The depth of $y\in L_{V_W}$ in the basis $W$ is $\min\{e:\varpi^ey\in L_W\}$, its order in the quotient, $\le a$. For the deep web, $\varpi^et_W=\sum g_ls_l$ reduced mod $\varpi$ gives $\sum_{W^{(1)}}\mathbf 1_{A_l}=0$; the $\mathbb F_2$-kernel of the indicator matrix is one-dimensional, so this is *the* dependence and its support is $W^{(1)}$; uniformly deep means $W^{(1)}=W$, so every point is covered an even number of times.

*Triangle, cancellation to order $3$ forces dependence: Correct* (re-derived: on $F$, $g_1\tau_1+g_2\tau_2\equiv0\pmod{\varpi^d}$ forces $\rho_{12}=\tau_2/\tau_1$ constant, since distinct elements of $\mu_4$ differ by valuation $\le2<d$, and $g_2\equiv-\rho_{12}^{-1}g_1$; likewise on $F+a$, $F+b$; then $\rho_{12}\rho_{23}=-\rho_{13}$ and $s_1-\rho_{12}^{-1}s_2-\rho_{13}^{-1}s_3$ vanishes on each of $F$, $F+a$, $F+b$). Hence an independent uniformly deep triangle has depth $\le2$.

*"Its sum is a single stabilizer state (compressible by [[S0142]](b))": Wrong.* Script, Part D: $F=\{00\}$, $a=e_1$, $b=e_2$ ($A_1=\{00,10\}$, $A_2=\{00,01\}$, $A_3=\{10,01\}$), all phases $1$, $b_j=\varpi^{-2}$:
```
Part D: varpi^2*t = [(2, 0), (2, 0), (2, 0), (0, 0)] ; v(t) = [0, 0, 0, 'inf']
  det on rows 00,10,01: (-2, 0) ; support of t has size 3 (3 is not a power of 2: t is not a stabilizer state)
```
An independent, uniformly deep triangle of depth $2$ whose sum $-i\mathbf 1_{\{00,10,01\}}$ is not a stabilizer state. (This particular web is compressible anyway, $\chi(\mathbf 1_{\{00,10,01\}})=2$, but the card's reason is false, and compressibility of independent triangles in general is not proved: the route's formula $\tau_2(g_2+g_3\rho_{23})\mathbf 1_{F+b}$ presupposes exact cancellation on two cosets.) **Ledger action:** S0148 `deprecated`, `superseded_by: S0443` (everything except the false clause; the triangle part says only "dependent if $d\ge3$, hence depth $\le2$ if independent"). [[S0159]]'s description ("true for the triangle") remains right for depth $\le2$.

## 12. S0158 (Prop 4.2): cone-local hypotheses insufficient. Gap

*First sentence.* Restricting termwise to $C_y$ gives $\delta_y=\sum_{l\in W_y}b_ls_l|_{C_y}$ (route 06 Prop 4.1), and testing against $\mathbf 1_{C_y}$ with "Clifford sums over a $d'$-flat have valuation $\ge d'$" gives $\min_{l\in W_y}(v(b_l)+\dim(A_l\cap C_y))\le0$. This holds for every decomposition and every $y\in\Lambda$. If no low piece meets $C_y$, all pieces of $W_y$ are high, $\dim(A_l\cap C_y)\ge\dim A_l-5\ge T-4$, so some piece has $v(b_l)\le4-T$: the parenthetical is **Correct**. But "so the deep web meets $C_y$" does not follow from the inequality in general: a low piece meeting $C_y$ in a single point with an integral coefficient satisfies it with value $0$. Deepness of $y$ (route 10's $\nu_T(y)$, Prop 10.9 with separators for $U_y$) would be needed, and the card does not supply that argument. *Second part* ("no hypothesis quantified only over sub-webs of $W_y$ bounds the depth"): this is not a mathematical statement with a proof; the route shows only that the specific tools (Lemma 1.3(c), invariance) do not apply. It should be a Remark, not a proved proposition.

**Verdict: Gap** (no status change; recommend re-kind as a remark or restate only the inequality and the parenthetical). *Dependencies:* S0153 (deprecated here, so S0158 becomes tainted until re-pointed to S0440; it only cites item (5), which S0440 keeps unchanged).

## 13. Do S0152, S0153, S0155 overstate the role of minimality? (coordinator's question, in the light of route 02's S0380, S0381)

I read route 02's Lemma 1.1, Thm 1.2 (S0380) and Thm 1.4 (S0381) in `attacks/round26-towers/02-tall-towers.md` §1 and find the proofs correct as far as I checked them. This is not a formal referee of route 02's cards. Lemma 1.1: each of finitely many proper subspaces kills at most $(K+1)^{M-1}$ points of the grid $\{0..K\}^M$. Thm 1.2: the bad set is the finite union of $\mathrm{span}(S)\cap V$ over $|S|<M$, or over $|S|=M$ with $\mathrm{span}(S)\ne V$, all proper subspaces of $V$. Thm 1.4: perturb an odd multiple of $t_0$ by a lattice-maximal basis.

*Statements: unaffected.* S0151, S0152, the first clause of S0155 and the corrected S0440 are true statements, and none of them asserts that minimality restricts depth.

*What S0381 adds.* Combining S0381 with §1 and §2 gives, for nondecreasing $f\ge0$: (E$^\ast_f$) $\iff$ $A(M)\le f(M)$ for all $M$. ($\Leftarrow$: a totally deep exchange-stable web has depth $e^{\min}(V_W,t^\ast)\le a_{\max}(V_W)\le A(|W|)$ by §1 and [[S0103]]. $\Rightarrow$: for $V$ with $a_{\max}(V)=a$, S0381 gives $t$ with unique rank-attaining span $V$ and $e^{\min}(t)=a$; §2 gives a totally deep exchange-stable web of size $\le M$ and depth $a$.) So the class "totally deep exchange-stable webs of modified targets" is, as far as depth versus size goes, exactly the class of lattice-deep vectors of arbitrary stabilizer spans. Exchange-stability and hereditary rigidity cut out nothing in the worst case; they only exclude exact coefficient identities (stabilizer sub-sums, vanishing projections), which a generic integral perturbation destroys (route 02 Remark 1.3).

*Where the Descriptions overstate (no card statement is affected):*
- **S0152** says the reduction produces "a statement about arbitrary integral targets in which the layer plays no role". That is true, but the target statement is then literally $A(M)\le f(M)$. The reduction does not turn the question into a *minimality* question: after it, nothing of minimality is left that a counterexample would have to respect.
- **S0153** says it is "the complete list of necessary conditions known for an obstruction". (1)–(4) hold for the deep web of *any* lattice-maximal basis ([[S0241]]); (5) excludes exact identities only; (6) is local. None of them bounds depth beyond $a_{\max}$ of the span, and an obstruction is simply a span with large $a_{\max}$ (S0381).
- **S0155** (Description) and the route's Remark 3.8 say that (E$^\ast$) "cannot be proved by minors alone" and that "a polynomial law must come from the structure of exchange-stable webs, not from valuations of determinants". This is misdirected. (E$^\ast$) is equivalent to a bound on Smith exponents of stabilizer lattices, i.e. on valuations of determinantal divisors of the full incidence matrix of $\Sigma(V)$ (not of one basis, which is the linear-horizon setting). The structure of exchange-stable webs adds nothing in the worst case.
- **S0156** (not refereed here) calls the polynomial law "the rank-attaining strengthening of [[S0106]] ... minimality must supply the rest". By S0381/S0382 it is *equivalent* to the polynomial answer to S0106's lattice question. The same holds for S0157.

*Consequence for the programme.* The goal [[S0045]] needs only $e^{\min}(\mathbf 1_{\Lambda_5})$, through [[S0155]] (or directly [[S0052]], §4). Any proof via (E$^\ast$) must bound $A(M)$, a statement about all spans with no minimality available. Any proof that uses minimality must use the specific target $\mathbf 1_{\Lambda_5}$ (or its layer structure). I recorded this as a referee note in the Evidence of S0152 and S0155. The Descriptions of S0156/S0157 are for the coordinator.

## 14. Verdict table and ledger actions

| card | claim | verdict | reason / action |
|---|---|---|---|
| S0141 | minimality = hereditary rigidity; exchange | **Correct** | §10; `refereed` |
| S0142 | exchange principle in rank form | **Correct** | §6; (d) cites S0203 (unrefereed); `refereed` |
| S0143 | generalised deep chains absent | **Correct after fixes** | §5; F1: tail of size $\ge2$ in (4); `refereed`, fix in Evidence |
| S0144 | even cancellation | **Correct** | §7; `refereed` |
| S0145 | ratio flip | **Wrong** (last clause) | §8; "exactly $m+\delta$" fails with two third pieces; `deprecated` $\to$ S0441 |
| S0146 | multiplicity $\le3$ structure | (1)(2)(3)(5) **Correct**, (4) **Wrong** | §9; support, $\Rightarrow$ and $\Leftarrow$ all fail; `deprecated` $\to$ S0442 |
| S0148 | single dependence; triangle | **Wrong** (triangle "single stabilizer state") | §11; rest Correct; `deprecated` $\to$ S0443 |
| S0151 | exchange-stable exist, attain $e^{\min}$ | **Correct** | §1; `refereed` |
| S0152 | reduction to totally deep webs | **Correct** | §2; `refereed` |
| S0153 | profile | (1)(2)(3)(5) **Correct**, (4)(6) **Wrong** | §3; unit test vector fails for $\varpi\mathbf 1_{S_5}$; flip absorbed by target; `deprecated` $\to$ S0440 |
| S0155 | (E$^\ast_f$) $\Rightarrow$ $e^{\min}\le f(\chi)$; goal | **Correct after fixes** | §4; F1: $f\ge0$; `uses:` corrected (S0045, S0056, S0112 $\to$ `related:`; S0052, S0151 added); `refereed` |
| S0158 | cone-local insufficient | **Gap** | §12; "deep web meets $C_y$" not derived in general; no-go part is a remark; no status change |

New cards (my block): **S0440** (profile, corrected), **S0441** (ratio flip, corrected), **S0442** (multiplicity $\le3$, corrected), **S0443** (single dependence, corrected). All `proved`, `proofs: [attacks/round26-towers/05-referee-r25-03.md]`.

*Dependents that the coordinator must re-point* (they become tainted by the deprecations): S0158 uses S0153 $\to$ S0440; S0146's successor S0442 already uses S0441; S0147 uses S0146 $\to$ S0442 (S0147 is route 02's, literally refuted by S0383 anyway); S0159 uses S0145, S0148 $\to$ S0441, S0443. No card uses S0143. S0156, S0157 use S0155, which stays (refereed).

## 15. Hand-back

**Main results (referee verdicts).** Correct: S0141, S0142, S0144, S0151, S0152. Correct after fixes: S0143 (tail of size $\ge2$), S0155 ($f\ge0$; dependencies corrected). Wrong, deprecated with corrected successors from my block: S0145 $\to$ S0441 ("exactly $m+\delta$" fails with two third pieces), S0146 $\to$ S0442 (item (4): support, $\Rightarrow$ and $\Leftarrow$ all fail), S0148 $\to$ S0443 (independent triangles need not sum to a stabilizer state), S0153 $\to$ S0440 (unit test vector fails for $\varpi\mathbf 1_{S_5}$; ratio flips can be absorbed by the target). Gap: S0158.

**Proved here (new, used for the counterexamples).** Lemma 3.1: for a non-flat $S$ with $\chi(\mathbf 1_S)=2$, distinct-flat decompositions force $S=A\triangle A'$ (depth $0$), same-flat ones have both coefficients of valuation exactly $-2$. If $|S|\ge2^{m(S)+2}$, every rank-attaining decomposition is a depth-$2$ exchange-stable sieve pair. This is an independent re-derivation of part of S0181, which is a wave-2 target; no new card for it. Lemma 3.2: multiplying the coefficients by $\varpi$ preserves exchange-stability. Smallest example: $S_5=\{x_1x_2+x_3x_4+x_5=1\}\subset\mathbb F_2^5$ (Computed, script Part A).

**What it says about the exchange law.** The core of route 03 stands: exchange-stable decompositions exist, attain $e^{\min}$ of every sub-sum and of their span, and the deep web is a totally deep exchange-stable decomposition of a modified target (S0151, S0152). (E$^\ast_f$) implies $e^{\min}\le f(\chi)$, hence the goal for $f=Cm^\theta$, $\theta<3/10$, and $\Omega((n/\log n)^5)$ for $f=C\log m$ (S0155; both consequences also follow directly from S0052). With route 02's S0381, (E$^\ast_f$) is *equivalent* to $A(M)\le f(M)$. The profile S0440, the $\mu\le3$ structure S0442 and the chain exclusions S0143 do not constrain worst-case depth beyond the lattice exponent. Their Descriptions (and S0156's) overstate the role of minimality (§13).

**Next step.** Either bound $A(M)$ (route 04's S0106 programme; Smith exponents of stabilizer lattices of spans), or use the specific target $\mathbf 1_{\Lambda_5}$. Abstract minimality arguments cannot give the universal law.

**Needs / for the coordinator.**
1. Check my edit of S0155's `uses:` (frontmatter only): S0045, S0056, S0112 moved to `related:` (they are conclusions or a conjecture card), S0052, S0151 added. Without this S0155 would show effective status `stated` forever.
2. Re-point dependents of the deprecated cards: S0158 (S0153 $\to$ S0440), S0159 (S0145, S0148 $\to$ S0441, S0443), S0147 (S0146 $\to$ S0442; S0147 is literally refuted by route 02's S0383 anyway).
3. S0143 and S0155 are "Correct after fixes" for degenerate-case misstatements (a size-1 tail; negative $f$). If you prefer strictness, deprecate them; I did not, to avoid churn, and recorded the fixes in Evidence.
4. S0440 rests on S0203 (route 06, wave 2) and S0240 (referee 08's own card, no independent referee; I re-derived its clause (2) in §3).
5. S0156/S0157 Descriptions should say "equivalent to a growth bound on $A(M)$" (S0382) rather than "minimality must supply the rest".
6. The mod-4 sieve target of S0182 ($n\ge7$) gives a second unconditional counterexample to S0153(4) through Lemma 3.2, once S0182 is refereed.
