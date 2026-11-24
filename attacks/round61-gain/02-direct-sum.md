# Round 61, line 02: direct-sum lower bound

**Status:** done, cards S39940–S39944 in `cards-02/` (4 PROVED, 1 definition, no new OPEN card). **No direct-sum lower bound: GAIN, $G\to\infty$ and FSW are not proved.** Proved instead: a barrier saying exactly what every direct-sum argument on isolating flats can certify (trace theorem S39942), its consequences (S39943), a weight-window cap (S39944), and the precise reading of S4484 at $k=1$ (S39940). The obstruction is the lossy form of GAIN itself; the direct-sum route has no weaker sufficient statement.

## 0 Inputs read

- `attacks/round61-gain/00-brief.md` (in full); `attacks/round60-skeleton-uncertainty/README.md` (Outcome and line tables).
- `ledger/cards/S4484-direct-sum-gain-barrier.md` and its source `attacks/round39-fullsupport/L04-note.md` (all of it: S4480-S4489, Sections 1-10); `attacks/round39-fullsupport/README.md`.
- `attacks/round60-skeleton-uncertainty/cards-06/S39600-Conj-FSW-full-support-rank-of-W-m-is-superquadratic.md`, `.../cards-06/S39601-gain-of-W-m-over-a-point-and-the-odd-product-domain.md`, and the Hand-back of `.../06-referee-01.md`.
- `ledger/INDEX.md` rows S4440-S4494; `ledger/TEMPLATE.md`.

Used without re-derivation: $Q(a+b)\le Q(a)Q(b)$ and $Q$ nondecreasing (L04 §2, §4); a stabilizer term $\tau\mathbf 1_A$ costs $\le Q(\mathrm{codim}A)$ phases (S4483); phases restrict to phases on flats and extend from flats (S39401, L04 (P3)); $Q(n)\le7^{\lceil n/6\rceil}$ (S4532); $Q(n)\ge n^2/(288\log_2n+O(1))$ (S2303); $\chi(W_m)=\lceil m/2\rceil$ (S0030).

Notation. $Q(n)=\mathrm{fs}(\delta_0^{(n)})$, $Q(0)=1$. $e_1,\dots,e_m$ are the units, $O$ the odd-weight coset of $\mathbb F_2^m$, $f_4=\mathbf 1[|x|\equiv1\ (4)]=\frac14\sum_{k=0}^3i^{-k}i^{k|x|}$ (4 phases). $\binom m{\le R}=\sum_{k\le R}\binom mk$. For $S'\subseteq[m]$, $\mathrm{aff}(S')$ is the affine hull of $\{e_i:i\in S'\}$, i.e. the odd-weight vectors supported in $S'$ (dimension $|S'|-1$); these hulls are pairwise disjoint for disjoint $S'$.

## 1 Claims

### 1.1 What S4484 blocks at $k=1$ (PROVED, card S39940)

S4484 at $(n,k)=(m,1)$ has three clauses. With $G(m)=\mathrm{fs}(W_m)/Q(m-1)$:
1. $\mathrm{fs}(W_m)\ge gQ(m)\Rightarrow g\le\chi(W_m)=\lceil m/2\rceil$, and $Q(m)\le\frac32 2^{\lceil m/2\rceil}/g$.
2. $\mathrm{fs}(W_m)\ge gQ(m-1)\Rightarrow Q(m-1)\le\frac32 2^{\lceil m/2\rceil}/g$.
3. ($m$ even) $\mathrm{fs}(W_m)\ge Q(m-1)+g\Rightarrow Q(m-1)\le2^{m/2}-g$.

By S4532, $Q(m)\le7^{\lceil m/6\rceil}\le 7\cdot2^{0.468m}$. So the $Q$-clauses of (1), (2), (3) hold automatically for every $g\le\frac3{14}2^{0.032m}$ (resp. $g\le 2^{m/2}-7^{\lceil(m-1)/6\rceil}$): they constrain no gain below an exponential, in particular no polynomial gain. The only operative content is $g\le\lceil m/2\rceil$ in (1), whose proof is S4483 applied to the pair decomposition; its sharp form over $Q(m-1)$ is S39601(a), $G(m)\le\lfloor m/2\rfloor+2$.

**What it blocks.** Exactly the *full* direct sum: "the $m$ point problems need $m$ separate prices" is false, by a factor about 2, because two units $e_a,e_b$ lie on one line, a stabilizer term of codimension $m-1$, priced $Q(m-1)$. **What it leaves open.** It gives no lower bound beyond $G\ge1$ and no upper bound below $\lceil m/2\rceil Q(m)/Q(m-1)\ge\lceil m/2\rceil$: $G\to\infty$, GAIN$_\eta$ for every $\eta<1$, and $G(m)\ge cm$ for $c<\frac12$ are all consistent with it. It also says nothing about *partial* direct sums (a phase list that only has to be right on the isolating flats), which is the class studied below. In the language of §1.3, S4484's sharing mechanism is the case $t=2$ of the flat shadow: $\mathrm{aff}\{e_a,e_b\}=\{e_a,e_b\}$ contains no odd sum of three or more units, so the line serves both point problems at the price of one.

### 1.2 Direct-sum arguments as restricted ranks (definitions, card S39941)

For $U\subseteq\mathbb F_2^m$ and $f$ on $\mathbb F_2^m$ let $\mathrm{fs}_U(f)=\min\{\mathrm{fs}(g):g|_U=f|_U\}$, the least number of phases whose span, restricted to $U$, contains $f|_U$. It is monotone in $U$ and $\mathrm{fs}_{\mathbb F_2^m}=\mathrm{fs}$.

An **isolating family** is $\mathcal F=(F_i)_{i\in S}$, $S\subseteq[m]$, $t=|S|\ge1$, of flats with $F_i\cap\{e_1,\dots,e_m\}=\{e_i\}$. Put $U=U_{\mathcal F}=\bigcup_iF_i$, $D=\max_i\dim F_i$. A **direct-sum argument** with family $\mathcal F$ is any proof of a lower bound on $\mathrm{fs}_U(W_m)$: it may use that one phase list with one coefficient vector restricts to a decomposition of $\delta_{e_i}$ on every $F_i$, and nothing else. Its **certified gain** is $\Gamma(\mathcal F)=\mathrm{fs}_U(W_m)/Q(D)$. Always $\Gamma\ge1$ (restrict to the largest $F_i$) and $\mathrm{fs}(W_m)\ge\Gamma(\mathcal F)Q(D)$.

The **trace** of a group $S'\subseteq S$ is $U\cap\mathrm{aff}(S')$; it contains $\{e_i:i\in S'\}$ and otherwise only zeros of $W_m$ (odd sums of $\ge3$ units). Its **window index** $R(S')$ is the least $R\ge0$ such that the trace has no point of weight in $\{4R+5,4R+9,\dots\}$. The **W-content** is
$$\kappa(\mathcal F)=\min_{S=S_1\sqcup\dots\sqcup S_k}\ \sum_j\binom{|S_j|}{\le R(S_j)}.$$
The **heavy hypergraph** $\mathcal H_{\mathcal F}$ on $S$ has an edge $B$ for each $B\subseteq S$ with $|B|\ge5$, $|B|\equiv1\ (4)$, $\sum_{i\in B}e_i\in U$. A group has $R(S')=0$ iff it contains no edge, so $\kappa\le\chi(\mathcal H_{\mathcal F})$ (proper colourings, no monochromatic edge), and $\kappa\le\lceil t/4\rceil$. The family is **clean** if $U\cap\mathrm{aff}(S)=\{e_i:i\in S\}$.

### 1.3 Trace theorem: the shadow mechanism (PROVED, card S39942)

**Theorem.** For every isolating family $\mathcal F$ (notation of §1.2) and every partition $S=S_1\sqcup\dots\sqcup S_k$,
$$Q(D)\ \le\ \mathrm{fs}_U(W_m)\ \le\ 4\,Q\big(D+2+\lfloor\log_2t\rfloor\big)\sum_{j=1}^k\binom{|S_j|}{\le R(S_j)}.$$
If $\mathcal F$ is clean, $\mathrm{fs}_U(W_m)\le Q(D+2+\lfloor\log_2t\rfloor)$. Hence $\Gamma(\mathcal F)\le4\kappa(\mathcal F)\,Q(\lfloor\log_2t\rfloor+2)$, and $\Gamma\le Q(\lfloor\log_2t\rfloor+2)$ for clean families.

*Step 1 (shadow flats).* Fix a group $S'=S_j$ and let $L=\mathrm{span}\{e_i:i\in S'\}$. For $i\in S$ write $F_i=e_i+\vec F_i$ and $M_i=L+\langle e_i\rangle+\vec F_i$, a subspace of dimension $\le|S'|+1+D$. Build $V'$ greedily: start with $V'=0$; while some $w\notin\bigcup_{i\in S}(V'+M_i)$ exists, replace $V'$ by $V'+\langle w\rangle$. Inductively $V'\cap M_i=0$ for all $i$: if $v+w\in M_i$ with $v\in V'$ then $w\in V'+M_i$. So $|V'+M_i|=2^{\dim V'+\dim M_i}$, and a step is possible whenever $t\,2^{\dim V'+|S'|+1+D}<2^m$. At the end $\dim V'\ge m-|S'|-1-D-\log_2t$ (or $V'=0$ and then $m-|S'|-1-D\le\log_2t$). Put $A=\mathrm{aff}(S')+V'$. Its codimension is $m-(|S'|-1)-\dim V'\le D+2+\log_2t$, hence $\le D+2+\lfloor\log_2t\rfloor$.

Claim: $A\cap U=\mathrm{aff}(S')\cap U$. If $a+v\in F_i$ with $a\in\mathrm{aff}(S')$, $v\in V'$, then $a+v=e_i+f$ with $f\in\vec F_i$, so $v=a+e_i+f\in M_i$ (as $a\in L$), hence $v=0$. $\square$

*Step 2 (one group).* Let $p_R(w)=\prod_{s=1}^R\big(1-\frac{w-1}{4s}\big)$, a polynomial of degree $R$ with $p_R(1)=1$ and $p_R(5)=\dots=p_R(4R+1)=0$ ($p_0\equiv1$). With $R=R(S')$ put
$$g_{S'}(x)=\mathbf 1_A(x)\,f_4(x)\,p_R\big(|x_{S'}|\big),\qquad |x_{S'}|=\textstyle\sum_{i\in S'}x_i .$$
Expanding $|x_{S'}|^r$ into multilinear monomials of degree $\le r$ and each monomial $x_T=\prod_{i\in T}\frac{1-(-1)^{x_i}}2$ into characters $(-1)^{v\cdot x}$, $\mathrm{supp}\,v\subseteq T\subseteq S'$, shows $p_R(|x_{S'}|)$ lies in the span of $\binom{|S'|}{\le R}$ characters. $f_4$ is 4 phases, $\mathbf 1_A$ is $\le Q(\mathrm{codim}A)$ phases (S4483), and products of phases are phases. So $\mathrm{fs}(g_{S'})\le4\binom{|S'|}{\le R}Q(D+2+\lfloor\log_2t\rfloor)$, using that $Q$ is nondecreasing.

On $U$: $g_{S'}$ vanishes off $A$, and $A\cap U=\mathrm{aff}(S')\cap U$ (Step 1). A point $x$ of the trace is an odd sum of units of $S'$, so $|x|=|x_{S'}|$. If $|x|\equiv3\ (4)$ then $f_4(x)=0=W_m(x)$. If $|x|=1$ then $x$ is a unit of $S'$ and $g_{S'}(x)=p_R(1)=1=W_m(x)$. If $|x|\equiv1\ (4)$, $5\le|x|\le4R+1$, then $p_R(|x|)=0=W_m(x)$. By the choice of $R$ no trace point has weight $\equiv1\ (4)$ above $4R+1$.

*Step 3 (sum over groups).* Put $g=\sum_jg_{S_j}$. For $x\in U$, $x$ lies in at most one shadow $A_j$, since $A_j\cap U\subseteq\mathrm{aff}(S_j)$ and the hulls of disjoint groups are disjoint. If $x\in A_j$, $g(x)=g_{S_j}(x)=W_m(x)$ by Step 2. If $x$ lies in no $A_j$, then $x$ is not a unit of $S$ (each $e_i\in\mathrm{aff}(S_j)\subseteq A_j$), and $x\in U$ is a unit only if it is some $e_i$, $i\in S$ (isolation); so $W_m(x)=0=g(x)$. Thus $g|_U=W_m|_U$ and $\mathrm{fs}_U(W_m)\le\sum_j\mathrm{fs}(g_{S_j})$.

*Clean case.* One group $S'=S$; the trace is $\{e_i:i\in S\}$, so $g=\mathbf 1_A$ already agrees with $W_m$ on $U$.

*Lower bound and $\Gamma$.* $W_m|_{F_i}=\delta_{e_i}$ and phases restrict to phases on flats (S39401), so $\mathrm{fs}_U(W_m)\ge Q(\dim F_i)$ for each $i$. Finally $Q(D+2+\ell)\le Q(D)Q(2+\ell)$. $\square$

*Tests.* (i) $t=2$: $\mathrm{aff}\{e_a,e_b\}=\{e_a,e_b\}$, so every family on two units is clean and $\Gamma\le Q(3)=4$; the global version of the shadow is the line itself (codimension $m-1$), the pairing behind S4484. (ii) The function identity of Step 2 with $A=\mathbb F_2^m$, $S'=[m]$: $f_4\,p_R(|x|)=W_m$ on all of $\mathbb F_2^m$ when $m\le4R+4$. At $m=4$, $R=0$: $\mathrm{fs}(W_4)\le4$, matching $\mathrm{fs}(D^4_1)=4$ (S4485) and the brief's $G(4)=1$. At $m=5$, $R=1$, $p_1(w)=\frac{5-w}4$: $f_4p_1$ is $1$ at weight 1 and $0$ at weight 5, so $\mathrm{fs}(W_5)\le4\cdot6=24$; S39601(a) gives the better $2Q(4)+Q(5)\le16$, no conflict. (iii) $\Gamma\ge1$ is consistent with the upper bound since $4\kappa Q(\ell+2)\ge4$.

### 1.4 Consequences: which direct sums can gain (PROVED, card S39943)

(a) **Numbers.** With $\ell=\lfloor\log_2t\rfloor+2$, S4532 gives $Q(\ell)\le7^{(\ell+5)/6}\le7^{7/6}t^{\log_27/6}\le9.7\,t^{0.468}$. So every clean family certifies $\Gamma\le9.7\,t^{0.468}$, and every family $\Gamma\le39\,\kappa(\mathcal F)\,t^{0.468}$. A clean direct sum never certifies a gain $m^\eta$ with $\eta>0.468$.

(b) **Dichotomy.** If $\Gamma(\mathcal F)\ge m^\eta$ (any $t\le m$), then $\kappa(\mathcal F)\ge m^{\eta/2}/4$, hence $\chi(\mathcal H_{\mathcal F})\ge m^{\eta/2}/4$, or $Q(\lfloor\log_2m\rfloor+2)\ge m^{\eta/2}$. The second alternative is an exponential lower bound $Q(\ell)\ge2^{\eta(\ell-2)/2}$ at $\ell=\lfloor\log_2m\rfloor+2$, far beyond the known $\ell^2/\log\ell$. Proof: $4\kappa Q(\ell)\ge\Gamma$ by §1.3.

(c) **No W-content in clean families.** On a clean family, $W_m|_U=\mathbf 1_A|_U$ for the shadow $A$ of §1.3, so $\mathrm{fs}_U(W_m)=\mathrm{fs}_U(\mathbf 1_A)$ is a partial AND problem, sandwiched between $Q(D)$ and $Q(D+\ell)$. A clean direct sum proving $G\to\infty$ proves only local growth of AND, $Q(D+\ell)/Q(D)\to\infty$ over $\ell=O(\log m)$ extra dimensions; if $Q$ is polynomial this ratio is $1+o(1)$ and the argument certifies $O(1)$.

(d) **Random lossy flats are clean.** Let each $\vec F_i$ be a uniform $D$-dimensional subspace. A fixed nonzero vector lies in it with probability $(2^D-1)/(2^m-1)\le2^{D-m}$. Cleanness of $F_i$ is $\vec F_i\cap\mathrm{span}\{e_a+e_b:a,b\in S\}=0$ ($2^{t-1}-1$ vectors) and isolation from units outside $S$ is $e_i+e_j\notin\vec F_i$ ($m-t$ vectors). The union bound gives failure probability $\le t(2^{t-1}+m)2^{D-m}\to0$ when $D\le m-t-2\log_2m-\omega(1)$. So in the lossy regime $D=cm$, random isolating flats on up to $(1-c)m-2\log_2m-\omega(1)$ units certify $\Gamma\le9.7t^{0.468}$ w.h.p., and $O(1)$ if $Q$ is polynomial.

(e) **The canonical family is GAIN itself.** $F_i=O\cap\{x_i=1\}$, $i\in[m]$, is isolating, of dimension $m-2$, and $U=O$. Phases on $O$ are exactly restrictions of phases, so $\mathrm{fs}_O(W_m)=\mathrm{ph}_O(W_m|_O)\in[\frac12\mathrm{fs}(W_m),\mathrm{fs}(W_m)]$ (S39601(b)). Every group of $\ge5$ units has $R\ge1$, so $\kappa=\lceil m/4\rceil$ (groups of four). The sub-simplex family on $R\subseteq[m]$, $|R|=r$ (the same flats inside $\mathbb F_2^R\times0$) has $D=r-2$ and $\Gamma\ge\frac12G(r)$. Hence "some isolating family with $D\ge c'm$ certifies $\Gamma\ge m^\eta$" is implied by GAIN$_{\eta'}$ for any $\eta'>\eta$ (canonical family) and implies the lossy form $\mathrm{fs}(W_m)\ge m^\eta Q(c'm)$ of GAIN: the direct-sum form of GAIN is GAIN, up to the lossy relaxation the brief already allows.

(f) **Groups of four are free of W-content.** $\kappa\le\lceil t/4\rceil$: on any family, a phase list of $4Q(D+\ell)$ terms serves four point problems at once. This is S4484's pair sharing (two per price) extended to four per four prices, now on traces; the first unit sums it cannot handle are the weight-5 sums.

**Reading.** A direct-sum argument has two parts: an AND part with $O(\log t)$ extra dimensions, which carries no W-content, and trace parts on unit simplices, where the gain is at most the W-content $\kappa$. Any polynomial gain needs flats that contain heavy unit sums (weight $\equiv1\ (4)$, $\ge5$) so densely that every partition of the units into $m^{\eta/2}/4$ groups leaves a group with such a sum in some flat, or else an exponential AND bound. Random, generic or "general position" lossy families fail this.

### 1.5 Weight windows (PROVED, card S39944)

**Proposition.** For $R\ge0$ let $g_R=f_4\cdot p_R(|x|)$ with $p_R$ as in §1.3. Then $\mathrm{fs}(g_R)\le4\binom m{\le R}$, and $g_R=W_m$ at every $x$ except those with $|x|\equiv1\ (4)$, $|x|\ge4R+5$. Likewise $\mathbf 1[|x|\equiv0\ (4)]\prod_{s\le R}(1-\frac{|x|}{4s})$ (S4488's construction, truncated) has $\mathrm{fs}\le4\binom n{\le R}$ and equals $\delta_0^{(n)}$ except at weights $4R+4,4R+8,\dots$.

*Proof.* Step 2 of §1.3 with $A=\mathbb F_2^m$, $S'=[m]$; for $\delta_0$ the same expansion with $\mathbf 1[|x|\equiv0\ (4)]=\frac14\sum_ki^{k|x|}$. $\square$

Consequences.
1. If $U$ has no point of weight in $\{4R+5,4R+9,\dots\}$, then $\mathrm{fs}_U(W_m)\le4\binom m{\le R}$. Weights $\le8$: at most $4(m+1)$, which is below $Q(m-1)$ for large $m$, so even the trivial bound $\mathrm{fs}(W_m)\ge Q(m-1)$ (S39601(a)) reads a point of weight $9,13,\dots$. Weights $\le12$: at most $2m^2+2m+4$. **So every proof of FSW reads $W_m$ at some point of weight $\equiv1\ (4)$ and $\ge13$**; this sharpens the mod-4 calibration of the brief (weight $\ge5$, S38645).
2. Put $h_R=g_R-W_m=f_4\,p_R(|x|)\,\mathbf 1[|x|\ge4R+5]$. Then $|\mathrm{fs}(W_m)-\mathrm{fs}(h_R)|\le4\binom m{\le R}$. At $R=2$ the error is $O(m^2)=o(m^\eta Q(m-1))$, so FSW holds iff $\mathrm{fs}(h_2)\ge m^{2+\epsilon}$ for some $\epsilon>0$ and all large $m$, and GAIN$_\eta$ is equivalent, up to a factor $1-o(1)$, to $\mathrm{fs}(h_2)\ge m^\eta Q(m-1)$ (as $m^2=o(m^\eta Q(m-1))$ by S2303). Both are statements about a function supported on weights $13,17,\dots$ only.
3. Windowed point problem $Q^{(r)}(n):=\mathrm{fs}_{\{|y|\le r\}}(\delta_0^{(n)})$. Restricting to the flat $\{x_1=1\}$ and translating by $e_1$ maps the window $\{|x|\le4R+4\}$ of $W_m$ onto the ball of radius $4R+3$ in $\mathbb F_2^{m-1}$, so
$$Q^{(4R+3)}(m-1)\ \le\ \mathrm{fs}_{\{|x|\le4R+4\}}(W_m)\ \le\ 4\tbinom m{\le R},\qquad Q^{(4R+3)}(n)\le4\tbinom n{\le R}.$$
In a fixed window both sides are capped at order $m^R$: if the windowed point problem is tight ($Q^{(4R+3)}(n)\ge c_Rn^R$) then the windowed gain is $O_R(1)$. A gain $m^\eta$ can then only be read on windows growing with $m$. (Tightness at $R=3$ would already give $Q(n)\ge c\,n^3$, superquadratic AND.)

*Tests.* $R=0$: $g_0=f_4$, the brief's calibration (agreement on weights $\le4$). $m=5$, $R=1$: §1.3 test (ii). $n=4$, $R=0$: $\mathbf 1[|x|\equiv0\ (4)]$ errs only at weight 4, consistent with $Q(4)=4>1$.

### 1.6 Attempts at a positive direct sum (no result)

- *Additive gains.* $\mathrm{fs}(W_m)\ge Q(m-1)+1$ fails at $m=4$ ($f_4$, S4485). For $m\ge5$ a decomposition with exactly $Q(m-1)$ terms restricts on each $\{x_i=1\}$ to an optimal point decomposition (pairwise non-proportional restricted phases) and on each $\{x_i=0\}$ to one of $W_{m-1}$; I found no contradiction without structure theory of optimal point decompositions, which does not exist.
- *Translate sums.* Writing $W_m|_O$ as $\sum_jc_j\phi_jg_j$ from one point decomposition, $g_j$ a sum of $m$ characters, gives nothing: generic linear functions have $\mathrm{fs}=n+1$ (SKETCH, by the generic-rank argument of L04 §2: finitely many phase spans meet the $(n+1)$-dimensional space of affine functions in subspaces, and only a span containing all of it covers a generic point), so compression needs cancellation across $j$ (as S4487 already says).
- *Symmetrization and swaps* are capped at $m+1$ (L04 §9).
- *Lower bounds on $\kappa$-rich families.* §1.4 shows where a proof must look, but bounding $\mathrm{fs}_U(W_m)$ below on a family with large $\kappa$ was not achieved even for the simplest such families (heavy sums of weight 5 only); there the trace problem is a partial point problem on Hamming balls, item 3 of §1.5, with no lower bound beyond $Q$ of the flat dimension.

## 2 Obstruction

**Smallest open statement for the direct-sum route: the lossy form of GAIN itself.** There are $\eta,c>0$ with
$$\mathrm{fs}(W_m)\ \ge\ m^\eta\,Q(cm)\quad\text{for all large }m$$
(brief §1; with $c\to1$ and $Q(m-1)$ it is GAIN$_\eta$, in ball form $\mathrm{ph}_O(W_m|_O)\ge m^\eta Q(m-2)$ up to a factor 2 each way by S39601(b)). It is line 01's card; I do not re-card it.

Why nothing smaller exists in the restriction class, and what any proof must contain:
1. *Equivalence with the direct-sum form* (S39943(e)). "Some isolating family has $\mathrm{fs}_U(W_m)\ge m^\eta Q(cm)$" implies the display (as $\mathrm{fs}\ge\mathrm{fs}_U$) and follows from it (canonical family, $\mathrm{fs}_O\ge\frac12\mathrm{fs}$). So restricting to flats never yields a weaker sufficient statement.
2. *Witness families must be $\kappa$-rich* (S39942, S39943(b)). A family certifying $m^\eta$ has $\chi(\mathcal H_{\mathcal F})\ge\kappa(\mathcal F)\ge m^{\eta/2}/4$, or proves $Q(\lfloor\log_2m\rfloor+2)\ge m^{\eta/2}$ (exponential AND at scale $\log m$). Clean, random lossy, and 4-clean-with-few-groups families fail; for clean families the certified gain is a pure AND local-growth ratio.
3. *Witnesses must read weight $\ge13$* (S39944) if they are to give FSW, and every argument above $4(m+1)$ reads weight $\ge9$.

Restatement check of the obstruction.
- Not implied by S4484, which allows every $G\le\lfloor m/2\rfloor+2$ (S39940); not implied by S2303 (gives $G\ge1$ only).
- Not refuted: nothing known excludes $G(m)\ge cm$ (S39600); S39942 is an upper bound on what restricted arguments certify, not on $\mathrm{fs}(W_m)$. Its global form, $W_m=\sum_jf_4\mathbf 1_{\mathrm{aff}(S_j)}$ over groups of four, gives $\mathrm{fs}(W_m)\le4\lceil m/4\rceil Q(m-3)$, never better than pairing since $Q(m-1)\le2Q(m-3)$.
- Within the restriction class it has no weaker sufficient form (item 1); it implies FSW (S39600) via S2303.
- Unchecked: whether round 39's certificate barriers (S4455, S4476, S4517: order $n^2$ caps for annihilator and stabilizer certificates of $\delta_0$) also cap certificate proofs for $\mathrm{fs}(W_m)$ at order $m^2$. If they do, a proof of FSW must also leave that class.
- Line 03 (norm methods on all of $\mathbb F_2^m$) lies outside the restriction class and is not covered by S39942; line 04's constructions must, by §1.5, handle the weights $13,17,\dots$, where every symmetric phase is blind (round 15) and $p_2$ no longer vanishes.

Finite-window alternative (not carded). $\mathrm{WIN}_{16}$: $\mathrm{fs}_{\{|x|\le16\}}(W_m)\ge m^{2+\epsilon}$. It is the smallest window not excluded by S39944 (cap $4\binom m{\le3}$), lives on a polynomial-size domain and implies FSW; it is logically stronger than FSW and its natural lower route, the windowed point problem $Q^{(15)}$, would already be superquadratic AND if tight.

## Hand-back

Line 02 (direct sum), report `attacks/round61-gain/02-direct-sum.md`. No lower bound beyond $Q(m-1)$: GAIN$_\eta$, $G\to\infty$ and FSW not proved. Cards in `attacks/round61-gain/cards-02/`:
- `S39940-S4484-at-k-one-blocks-only-the-full-direct-sum.md` (PROVED): S4484 at $k=1$ blocks only the full $m$-fold direct sum (pairs share a line); its $Q$-clauses exclude no gain below $2^{0.032m}$; every $G$ up to order $m$ stays open.
- `S39941-def-isolating-families-restricted-rank-and-W-content.md` (definition): $\mathrm{fs}_U$, isolating families, traces, window index, W-content $\kappa$, heavy hypergraph, clean families.
- `S39942-trace-theorem-shadow-bound-for-direct-sum-arguments.md` (PROVED, main): every direct-sum argument certifies $\Gamma\le4\kappa\,Q(\lfloor\log_2t\rfloor+2)$, clean ones $\le Q(\lfloor\log_2t\rfloor+2)$. Mechanism: flat shadows $\times f_4\times$ low-degree weight polynomials; $t=2$ is S4484's pairing.
- `S39943-direct-sum-gain-needs-kappa-rich-families.md` (PROVED): $\Gamma\le39\kappa t^{0.468}$; random lossy flats are clean w.h.p. and carry no W-content; gain $m^\eta$ needs $\chi(\mathcal H)\ge\kappa\ge m^{\eta/2}/4$ or $Q(\log_2m+2)\ge m^{\eta/2}$ (exponential AND); the canonical family $O\cap\{x_i=1\}$ is GAIN itself.
- `S39944-weight-window-cap-for-W-m.md` (PROVED): $f_4p_R(|x|)$, $4\binom m{\le R}$ phases, equals $W_m$ off weights $4R+5,4R+9,\dots$. Any proof of FSW reads weight $\ge13$; FSW and GAIN are statements about $h_2$ (weights $\ge13$).

Obstruction (§2, restatement-checked): the lossy form $\mathrm{fs}(W_m)\ge m^\eta Q(cm)$ of GAIN (line 01's card, not re-carded). Its direct-sum form is equivalent to it (canonical family), so restricting to flats yields nothing weaker. Unchecked: whether round 39's certificate barriers (S4455, S4476, S4517) also cap certificate proofs for $\mathrm{fs}(W_m)$ at order $m^2$.

Scope: S39942 bounds restriction-based arguments only; norm arguments over all of $\mathbb F_2^m$ (line 03) are outside it. For line 04: any construction must handle weights $13,17,\dots$ (S39944). No ledger edits; ids S39945–S39979 unused.
