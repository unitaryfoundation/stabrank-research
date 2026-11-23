# Line 71 (round 52): referee of line 68 (bounded E-multiplicity, cards S34730–S34740)

Status: DONE. No claim of line 68 is wrong. S34730, S34732, S34733, S34735, S34740 Correct; S34731, S34734, remark 1.5(iv) Correct with wording fixes; S34737 Correct with a metadata fix (`concludes` S33281 unjustified), fix cards S34820, S34821. S34736, S34738, S34739 well-posed (S34736 to be read "for every $K$").

Ids S34820–S34849; fix cards in `cards-71/`.

## 0 Inputs read

- `00-brief.md`; `68-bounded-E-multiplicity.md` in full; all eleven cards in `cards-68/` (S34730–S34740).
- `cards-47/S34131`; Section 1 of `56-referee-47.md` (the sharper form $\ge2^{\dim V_\tau-2}-1$ and the $3$-dimensional even code argument).
- `cards-62/` S34550, S34552, S34554, S34557; `cards-66/` S34672; title of `cards-56/S34372`.
- Ledger: S0312, S0351, S0302, S0064, `TEMPLATE.md`; `cards-15/S33281` (statement).
- Not read: `62-collective-rigidity.md`, `66-referee-62.md` in full (only their cards), `cards-66/S34671` (only as cited), the round 23 construction behind S0064.

Everything by hand; no computation, no 2-adic argument. Notation as in file 68: $\Lambda_w$, $M$, $E$, $\mathrm{Odd}$, $e_2$, $\beta(D)=\sum_{j\le3}\binom Dj$, $F_\tau$, $V_\tau$.

Preliminary checks used throughout (all **Correct**).
- (N1) $\frac12(1-Z^{\otimes n})$ is a Pauli projector, so it maps a stabilizer state to a stabilizer state or $0$, with support $A_s\cap\mathrm{Odd}$ (all of $A_s$, a hyperplane of it, or empty). It fixes values on $\mathrm{Odd}\supseteq M$. A dropped term has $A_s\subseteq\mathrm{Even}$, so $|A_s\cap E|=0$: $B$, the $E$-multiplicities and the graph $\Gamma$ of 1.4 are unchanged (dropped terms are isolated vertices).
- (N2) $(S^{\otimes n}s)(x)=i^{|x|}s(x)$ and, for odd $|x|$, $\frac12(1+i\cdot i^{|x|})$ is $1$ at $|x|\equiv3$ and $0$ at $|x|\equiv1$ (mod 4). So $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$ for odd $s$; this is [[S34554]]. Supports are unchanged, so $E$-multiplicities double.
- $\beta(D)$ bounds the weight-3 points of a $D$-flat (information set of $D$ coordinates, injective projection to vectors of weight $\le3$). Note $\beta(-1)=0$ from $\beta(D)=\frac{D^3+5D+6}6$, so $C(K,0)$ in S34731 is well defined.
- RM fact: a nonzero $\mathbb F_2$-function of degree $\le r$ on a $D$-flat, $r\le D$, has $\ge2^{D-r}$ support points.

## 1 Verdicts

### 1.1 S34733 (junk budget)

Verdict: **Correct** (statement (a), (b) and all four consequences). Two wording points, no fix card needed (1.1.5).

1.1.1 Lemma 1.1. Let $s$ be odd and cover $\tau$. $A_s\cap F_\tau=\mathbf 1_\tau+V_\tau$ with $\dim V_\tau\ge d_s-3$, and the nonzero doubly-even words of $V_\tau$ give distinct points of $A_s\cap E$. By [[S34131]] as stated, $J_s\ge2^{d_s-5}-1$, i.e. $d_s\le\log_2(1+J_s)+5$. Checked. Remark: the sharp form of referee 56 is **not needed** anywhere in Lemma 1.1: $J_s=0$ already gives $2^{d_s-5}\le1$, i.e. $d_s\le5$, from the card statement of S34131. (The sharp form is consistent: $\dim V_\tau\le2$.) So the improvement $130\to26$ of [[S34672]] follows from S34131 as stated.

Triple count: $t_s\le\beta(d_s)$, and $\beta(d)\le\frac{(d+1)^3}6$ iff $3d^2-2d-5=(3d-5)(d+1)\ge0$, i.e. $d\ge2$. For $d\in\{0,1\}$ the inequality $\beta(d)\le(d+1)^3/6$ is **false** ($\beta(0)=1>\frac16$, $\beta(1)=2>\frac43$), and the file handles this correctly by comparing with the target bound directly: $\frac16(\log_2(1+J)+6)^3\ge36>2\ge\beta(d)$. For $d\ge2$: $d+1\le\log_2(1+J)+6$. So $t_s\le\frac16(\log_2(1+J_s)+6)^3$ for every covering odd term. Checked. $J=0$: $t_s\le\beta(5)=1+5+10+10=26$. Checked.

1.1.2 Theorem 1.2, the convexity step. Every triple is in $M$ and has value $1$, so lies in some support: $\binom n3\le\sum_st_s$. Non-covering terms have $t_s=0\le\frac16v(J_s)$ since $v\ge0$. With $x=1+J$, $\lambda=\log_2x+6$, $u(x)=\lambda^3$: $u'=\frac{3\lambda^2}{x\ln2}$, $u''=\frac{3\lambda}{x^2\ln2}\big(\frac2{\ln2}-\lambda\big)$. Rederived. Since $\lambda\ge6>\frac2{\ln2}\approx2.89$ on $x\ge1$, $u''<0$, so $v(J)=u(1+J)$ is concave on $[0,\infty)$. Jensen in the right direction: $\frac1{|T|}\sum_sv(J_s)\le v\big(\frac B{|T|}\big)$. Checked.

Monotonicity (needed because (N1) can drop terms): for concave $v$, the tangent at $x$ lies above the graph, so $v(0)\le v(x)-xv'(x)$; hence $\frac d{dr}\big[r\,v(B/r)\big]=v(x)-xv'(x)\ge v(0)=216>0$ with $x=B/r$. $B$ is unchanged by (N1) (1.0). Also covers terms of $T$ with zero coefficient in the card's "span" formulation (dropping them lowers $|T|$ and $B$, and the right side is increasing in both). Checked.

1.1.3 Consequences.
- $B=0$: $|T|\ge\binom n3/36$ from the theorem, $/26$ from (a). Checked.
- $B\le n^a|T|$: $\log_2(1+n^a)\le a\log_2n+1$, so $|T|\ge6\binom n3/(a\log_2n+7)^3=\Omega(n^3/(a\log n)^3)$ (for fixed $a>0$). Checked.
- $B/|T|\le2^{(\lambda n)^{1/3}}-1$: $|T|\ge n(n-1)(n-2)/((\lambda n)^{1/3}+6)^3=(\frac1\lambda-o(1))n^2$. Checked; dropping the "$-1$" (card version) changes $\log_2(1+B/|T|)$ by $o(1)$, same conclusion. The $n^{\gamma/3}$ variant gives $(1-o(1))n^{3-\gamma}$, for fixed $\gamma>0$. Checked.
- Contrapositive: $|T|\le n^{3-\gamma}/7$ gives $(\log_2(1+B/|T|)+6)^3\ge7n^\gamma(1-\frac3n)$, so $\log_2(1+B/|T|)\ge7^{1/3}n^{\gamma/3}(1-o(1))-6\ge n^{\gamma/3}$ for large $n$, and $B/|T|\ge2^{n^{\gamma/3}-1}$; any $c<1$ works. Checked, **for fixed $\gamma>0$** (at $\gamma=0$ it says nothing). The "quadratic" reading ($|T|\le Cn^2$ for any fixed $C$ forces $B/|T|\ge2^{\Omega(n^{1/3})}$) also checks.

1.1.4 The S0312 tile as a test: its sieve terms have $d=6$, $J=1$ ($1^70$), $t=35$ (the triples of $[7]$; $f$ is not in $A$). Lemma 1.1 allows $d\le6$, $t\le\frac16\cdot7^3\approx57$. Consistent. The basis-state correction has $d=1$, $J=1$. Consistent.

1.1.5 Wording (file only). (i) "general decompositions may have $B$ of order $|T|2^n$" (Reading of 1.1) should read $B/|T|=2^{n-O(\log n)}$, as in the card and Section 1.5; trivially $B/|T|\le2^{n-1}$. (ii) The card's `uses` cites S34131, which suffices (1.1.1); the description's appeal to the "sharp form" can be dropped. Neither touches a Statement.

### 1.2 S34730 (group lemma)

Verdict: **Correct** (Statement, proof, constants). One Description wording fix and one overclaim in the file's hand-back (1.2.6); no fix card.

1.2.1 Reduction to odd terms. $f$ vanishes on $E\subseteq\mathrm{Odd}$, and odd projection fixes $f$ on $\mathrm{Odd}$, so the projected group is cancelling with the same values on $\Lambda_3$; the card's hypotheses are already stated on odd parts. Checked.

1.2.2 The atom argument. For a triple $y=\mathbf 1_\tau$ with $f(y)\ne0$ in no small support, $S=S(y)=\{s:y\in A_s\}$ is a nonempty set of large terms. All triples $y'$ with $S(y')=S$ and $f(y')\ne0$ lie in $F_S$; so once $\dim F_S\le\Delta+3$ is shown from one such $y$, the atom $S$ contributes $\le|F_S\cap\Lambda_3|\le\beta(\Delta+3)$. Nonempty $S\subseteq G_{\rm large}$: $\le2^K-1$. Triples in a small support: $\le m'\beta(D_1-1)$. Checked. (The atoms $X_S$ need not be flats; only $F_S\supseteq X_S$ is used. Correct as written.)

1.2.3 The degree of $h$. On $U=F_S\cap F_\tau\subseteq A_s$ ($s\in S$), every $s\in S$ is nowhere zero, and in normal form $s=\kappa_si^{\ell_s}(-1)^{q_s}$; with $\ell\in\{0,1\}$, $i^{\ell_s-\ell_{s_0}}=i^{\ell_s\oplus\ell_{s_0}}(-1)^{\ell_{s_0}(1+\ell_s)}$, so $s/s_0=\kappa i^{L_s}(-1)^{Q_s}$ with $L_s$ affine, $Q_s$ of degree $\le2$, as in [[S34550]]. Then $[g\ne0]=\Phi\big((L_s,Q_s)_{s\ne s_0}\big)$ has degree $\le3(|S|-1)$. $\deg e_2|_U\le2$; $\mathbf 1_{P_j}$ is a product of $c_j$ affine functions. With $|S|\le K$, $|\mathcal L|\le K-1$: $\deg h\le3K-1+(K-1)\theta_i\le R_K$. Checked.

1.2.4 The gap. The large $j\notin S$ number $\le K-|S|\le K-1$; the $K$ windows $(\theta_i,\theta_{i+1}]$, $0\le i\le K-1$, are disjoint, so one contains no $c_j$ (values $>\theta_K$ or $\infty$ are harmless). With $r\le3K-1+(K-1)\theta_i$ (the $i$-dependent bound, which is what the file uses):
$$\theta_{i+1}-r\ge K\theta_i+a_K-3K+1-(K-1)\theta_i=\theta_i+3+\lceil\log_2K\rceil\ge3+\lceil\log_2K\rceil .$$
Rederived. Large traces in $\mathcal S$ have $c_j\ge\theta_{i+1}+1$, so total size $\le(K-1)2^{D-\theta_{i+1}-1}<2^{D-r-4}$.

1.2.5 Support and RM absorption. If $h(x)=1$: $x\in U\subseteq\mathrm{Odd}$ and $e_2(x)=1$ give $x\in M$; $g(x)\ne0$; $x\notin P_j$ ($j\in\mathcal L$). If moreover $x\notin\bigcup_{\mathcal S}P_j$, the terms through $x$ are exactly $S$, so $f(x)=g(x)\ne0$, $x\notin E$, $x\in U\cap\Lambda_3=\{y\}$ (one weight-3 point per face). Hence $\operatorname{supp}h\subseteq\{y\}\cup\bigcup_{\mathcal S}P_j$, small traces having $|P_j|\le2^{D_1-1}$. If $D\ge\Delta+1$ then $D-r\ge1+\lceil\log_2(1+m'2^{D_1-1})\rceil$, so $1+m'2^{D_1-1}\le2^{D-r-1}$ and $|\operatorname{supp}h|\le(\frac12+\frac1{16})2^{D-r}<2^{D-r}$, with $r<D$. RM gives $h\equiv0$, but $h(y)=1$ ($e_2(y)=\binom32\bmod2=1$, $g(y)=f(y)$). Checked. Then $\dim F_S\le\dim U+3\le\Delta+3$ ([[S34131]], face dimension). Checked.

Use of S34550. Only the normal-form/degree count of its proof is used, on a flat contained in all of $S$; none of its hypotheses ($|F\cap\Lambda_3|<2^{D-\kappa}$, codimension budget) is invoked. Correct use. The new ingredient (absorbing high-codimension traces into the RM error instead of paying their degree) is genuinely different from S34550, which pays $c'_s+3$ for every trace.

Numbers. $a_1=5$, $R_1=2$, $\beta(5)=26$; $a_2=9$, $\theta_1=9$, $R_2=14$, $\beta(17)=1+17+136+680=834$, $3\cdot834=2502$; $a_3=13$, $\theta_1=13$, $\theta_2=52$, $R_3=112$. General: $\theta_i=a_K\frac{K^i-1}{K-1}$, so $R_K+3=a_KK^{K-1}-\lceil\log_2K\rceil\le a_KK^{K-1}\le6K^K$ since $a_K\le6K$ for all $K\ge1$. $\beta(D)\le D^3/3$ iff $D^3-5D-6\ge0$, true for $D\ge3$. So $N(K)\le2^K(6K^K)^3/3=72\cdot2^KK^{3K}$. All checked.

1.2.6 Fixes (wording, no Statement change).
- Card Description, first paragraph: "That lemma needs every relevant term to contain the flat" is inaccurate. [[S34550]] allows terms meeting $F$ in any trace and pays $c'_s+3$ per term in the degree. Replace by: "S34550 pays the codimension of every trace in the degree, so one trace of large codimension defeats it; here such traces are absorbed into the Reed-Muller error." Same for the file's Reading 2.
- File hand-back says "$N(1)=26$"; only $N(1)\le26$ is proved (and $N(1)\ge20$, one 6-set block term). The card is right ("at most 26").

### 1.3 S34731, S34732

**S34731 (class (c) cubic).** Verdict: **Correct**, with two Description wording fixes (no fix card).

Main bound. For each triple $\sum_if_{G_i}(y)=1$, so some $f_{G_i}(y)\ne0$; by S34730 group $i$ is nonzero on $\le m'_i\beta(D_1-1)+(2^K-1)\beta(\Delta_i+3)\le C(K,D_1)\max(1,m'_i)\le C(K,D_1)|G_i|$ triples (groups nonempty). Summing, $\binom n3\le C(K,D_1)|T|$. The supremum is finite (numerator $O_{K,D_1}(\log^3(m'+2))$). At $D_1=0$ all terms are large, $m'_i=0$, and $\beta(-1)=0$. Checked. Bounded group size: $\binom n3\le mN(K)\le|T|N(K)$. Checked.

Variants.
- Variable sizes: same proof. Checked.
- Overlapping groups: $\sum_ic_ss=\sum_if_i$ with $f_i$ any cancelling combinations (coefficients need not be the $c_s$) gives some $f_i(y)\ne0$ at every triple, so $\binom n3\le mN(K)$ and $m\le\sum_i|G_i|\le R|T|$. Checked.
- Growing $K$: $\log_2N(K)\le\log_272+K+3K\log_2K$; with $K\log_2K\le(\frac13-\epsilon)\log_2n$ one has $K=O(\log n/\log\log n)=o(\log n)$, so $N(K)\le n^{1-3\epsilon+o(1)}$ and $|T|\ge n^{2+3\epsilon-o(1)}$. Checked. ("Quadratic" means at least quadratic.) The two forms of the size condition ($K\log_2K$ versus $(\frac13-\epsilon)\log n/\log\log n$) agree up to $1+o(1)$ in the constant, absorbed by $\epsilon$.

Interpolation, checked by hand. The S0312 tile: $\frac12\mathbf 1_A-\frac12(-1)^{e_2}\mathbf 1_A$ is $\mathbf 1$ on weights $3,7$ of $A$ (odd vectors on $[7]$), and $A$'s only $E$-point is $1^70$, where the three terms give $\frac12+\frac12-1=0$: a $3$-term cancelling group. Tiles with distinct $7$-sets share no $E$-point; the basis-state corrections are $E$-free. Checked.

Fixes (Description and file, not Statement).
- "the 6-set sieve blocks are 2-term groups (1-term in the $M$-problem)": each sieve term $\frac12\mathbf 1_{A_B}$, $\frac i2S^{\otimes n}\mathbf 1_{A_B}$ has support the odd vectors on a $6$-set (weights $1,3,5$), so it is $E$-free and **is itself a $1$-term cancelling group** in the full problem. The blocks lie in $(c)_1$, as [[S34672]] says. Replace "2-term groups" by "1-term groups ($E$-free terms)", and in the file's hand-back "$(c)_3$ and $(c)_2$" by "$(c)_3$ and $(c)_1$".
- "The known cubic constructions all lie in $(c)_3$": checked only for the two named constructions. The construction behind [[S0064]] ($\binom n3/14$, round 23) was not available to me; either check it or restrict the sentence to S0312 and the 6-set blocks. **Unchecked** for S0064.

**S34732 (E-components).** Verdict: **Correct** (no fix).

(a) For $x\in E$ the terms through $x$ are pairwise adjacent in $\Gamma$, hence in one component $C$; other components vanish at $x$, and $f_C(x)=f(x)=\delta_{n,3}(x)=0$ ($f=\delta_{n,3}$ on $M$). Checked. $\Gamma$ is the same for odd parts (1.0).
(b) Tame components are nonzero, in total, on $\le C(K,D_1)\sum_{\rm tame}|C|\le C(K,D_1)|T|<\frac12\binom n3$ triples. Checked. Isolated ($E$-free) terms are tame for $K\ge1$.
(c) and Proposition 1.9. $|T'|\le|T|+R'$ (deletions only help), and $|T'|\ge\binom n3/C(K,D_1)$. Checked. Consequence for [[S0351]]: if every optimal decomposition enters $(c)_{K,D_1}$ after adding $\le R$ terms (fixed $K,D_1,R$), then $\chi(D^n_3)\ge\binom n3/C(K,D_1)-R$, which is S0351. Checked; this is an implication from an uncarded hypothesis about all optimal decompositions, so it correctly appears only as a Reading. Converse ($\chi=o(n^3)$ forces $\ge(\frac1{C}-o(1))\binom n3$ added terms): checked; the budget form $(\frac1\lambda-o(1))n^2-\chi(D^n_3)$: checked. The polynomial-budget form "up to $(\log n)^3$": checked.

Reading. "Essential junk is then cancelled along unboundedly long chains of large terms": as a reading of (b) correct (components with $>K$ large terms are connected through $E$-points).

### 1.4 S34734, S34735

**S34734 (the star; $n-6\le P(n)\le\binom{n-3}4$; $\chi\le2P+2$).** Verdict: **Correct**, with one numerical slip in the Description (no Statement change, no fix card).

Cells. $C_P$ fixes coordinates $1,\dots,p_4$ ($1$ on $P$, $0$ on $Z=[p_4]\setminus P$) and leaves the $n-p_4\ge3$ later coordinates free subject to odd parity: an odd flat of dimension $n-p_4-1\ge2$, all of whose points have weight $4+|U|\ge5$, $|U|$ odd. So $C_P\cap\Lambda_3=\emptyset$, $C_P\cap M\subseteq E$. A point $x\in E$ lies in $C_P$ iff $P$ is its first four ones (the parity condition is then automatic), and $|x|\ge7$ puts $\ge3$ ones after $p_4$, so $p_4\le n-3$. Each $C_P$ meets $E$ (take $|U|=3$). Checked.

The star. On $\Lambda_3$: $1-0=1$; on $E$: $1-1=0$. $E$-multiplicity exactly $2$; $\mathbf 1_{\rm Odd}$ is adjacent to every cell, so $\Gamma$ is connected. $B=|E|+\sum_P|C_P\cap E|=2|E|$, $|E|=2^{n-2}(1+o(1))$, so $B/|T|=2^{n-O(\log n)}$. Checked.

Slip. The number of terms of dimension $\ge D_1$ (for $2\le D_1\le n-1$) is $\binom{n-1-D_1}4+1$, not $\binom{n-1-D_1}4$: cells with $p_4\le n-1-D_1$, **plus** $\mathbf 1_{\rm Odd}$ (dimension $n-1$). Fix in the card Description and the file. Irrelevant to every conclusion.

Outside $(c)_{L,D_1}$. Not only is the one $E$-component unbounded: **every** partition of the star into cancelling groups puts all cells in the group of $\mathbf 1_{\rm Odd}$ (at $x\in C_P\cap E$ the only two terms are $1$ and $-1$). After (N2), at $x\in E$ the four terms through $x$ have values $\frac12,\frac12,-\frac12,-\frac12$ ($\frac i2\cdot i^{|x|}=\frac12$ at $|x|\equiv3$), and a zero-sum subset containing $\frac12\mathbf 1_{\rm Odd}$ contains a $C_P$-term; so again every $P$ is represented in that group. Hence the star, and its sieved version, lie outside $(c)_{L,D_1}$ as soon as $\binom{n-1-D_1}4\ge L$. Checked; the file's claim via Proposition 1.5 is right, and this is the stronger reason.

Wording. "Class (a) is strictly between the classes of 1.1–1.4 and the general problem" claims containments that are not shown (bounded group size does not bound $E$-multiplicity: several groups may cancel separately at one point of $E$). What is proved is: class (a) at $K=2$ is contained in neither the budget class $B/|T|=2^{o(n)}$ nor any $(c)_{L,D_1}$. Suggest that phrasing.

$P(n)$. Admissible family $\{F_j\}$: since $F_j\cap\Lambda_3=\emptyset$, $F_j\cap M\subseteq E$, so "$M$-parts partition $E$" is the same as "each $x\in E$ in exactly one $F_j$" (the form of S34738). $\mathbf 1_{\rm Odd}-\sum_j\mathbf 1_{F_j}$ is an $M$-decomposition; with [[S34554]], $\chi(D^n_3)\le2\chi_M\le2P(n)+2$. Upper bound by the cells. Checked.

Lower bound $n-6$, rederived. On $F_\tau$, $x=\mathbf 1_\tau+v$; $x\in M$ iff $|v|\equiv0$ (4), $x\in E$ iff moreover $v\ne0$. Each $F_j\cap F_\tau$ is an affine subspace of the $v$-space avoiding $0$ ($\mathbf 1_\tau\in\Lambda_3$), so lies in some $\{\langle a_j,v\rangle=1\}$ ($w+L\not\ni0$: take $a\perp L$, $\langle a,w\rangle=1$). For even $|v|=2t$, $e_2(v)=t(2t-1)\equiv t$, so $(1+\sum v_i)(1+e_2(v))=[|v|\equiv0\ (4)]$. At $v\ne0$ with $|v|\equiv0$ (4) some $\langle a_j,v\rangle=1$. So $q=\delta_0$ on $\mathbb F_2^{n-3}$, degree $n-3\le k+3$. Checked. Only covering is used, not disjointness or oddness. At $n=7$: $E=\{1^7\}$, $P(7)=1=n-6=\binom44$. Consistent. Consequences for [[S0351]], [[S0064]]: checked.

**S34735 (sum-free labelings).** Verdict: **Correct** (no fix).

For odd $|x|$, $\sum_{i\in x}(Le_i+b)=Lx+|x|b=Lx+b$. A $3$-set of coordinates has label sum $0$ iff: three distinct labels (then none is $0$, since $0+u+w=0$ forces $u=w$), all in $V$, summing to $0$; or labels $u,u,w$ with $w=0$ (two equal nonzero labels plus a zero label, or three zero labels); labels $u,u,u$ sum to $u$. Conditions (1), (2) exclude exactly these: with $1$ or $2$ zero labels and injectivity off $\ell^{-1}(0)$, the triples $0,0,u$ and $0,u,w$ ($u\ne w$) have nonzero sum. Checked both directions. In $\mathbb F_2^c$, "no three distinct elements of $V\not\ni0$ summing to $0$" is the usual sum-freeness ($a+b=c$ with $a=b$ gives $c=0\notin V$). The hypothesis "meeting Odd" is not needed for the equivalence. Examples: cell labels $b$ (free coordinates), $b+e_i$ ($i\in P\cup Z$), $|b|=4$; three of the $\epsilon\in\{0,e_i\}$ summing to $b$ would need weight $4$ from $\le3$ unit vectors, impossible; no zero labels. Consistent. Five-block example: the labels $e_j+\mathbf 1\in\mathbb F_2^5$ are sum-free (three of them sum to $e_a+e_b+e_c+\mathbf 1$, weight $2$) with no zero label, so they do define a $\Lambda_3$-free flat; that this is the flat of S34671 was not rechecked (card not read in full), immaterial.

### 1.5 Reductions S34737, S34740; questions S34736, S34738, S34739; remark 1.5(iv)

**Remark 1.5(iv).** Verdict: **Correct with fixes** (labelling).
Kraft inequality, rederived: a trace $P_j=A_j\cap U$ meeting $M$ has $e_2|_{P_j}\ne0$ of degree $\le2$, so $|P_j\cap M|\ge2^{\dim P_j-2}$, and $P_j\cap\Lambda_3\subseteq\{y\}$; for $\dim P_j\ge3$, $|P_j\cap E|\ge2^{\dim P_j-3}$. Each point of $U\cap E$ lies in $A_s$ and in $\le K-1$ other supports, so $\sum_j2^{\dim P_j-3}\le(K-1)|U|$, i.e. $\sum_j2^{-\operatorname{codim}_UP_j}\le8(K-1)$. Checked. Cells example: for $s=\mathbf 1_{\rm Odd}$ and $\tau=\{n-2,n-1,n\}$, every $C_P$ meets $F_\tau$, with codimension $p_4$ in $U=F_\tau\cap\mathrm{Odd}$; there are $\binom{p-1}3$ traces at codimension $p$ and $\sum_{p\ge4}\binom{p-1}32^{-p}=\frac12\cdot\frac{(1/2)^3}{(1/2)^4}=1$: total measure about $|U|$ on $n-6$ scales. Checked. The [[S34372]] cleaner ($D$ coordinate-cut pieces of codimensions $1,\dots,D$, multiplicity $2$): checked from its title.
Fix. "This Kraft inequality is all that bounded multiplicity gives" is not a proved statement, and is at odds with 1.5(i) of the same file (the alignment clause of [[S34552]] is extra information at $K=2$). Label that sentence and "that defeats the absorption step" as heuristic (SKETCH). A sharper, **proved** form of the remark is available and should replace it: *the local conclusion of Lemma 1.3 fails at multiplicity $2$.* Let $U\ni y$ be any odd face flat of dimension $D$ (e.g. $\mathbf 1_\tau+$ an even code), and take $\mathbf 1_U$ minus the $D$ coordinate-cut pieces of $U$ ([[S34372]]). This is a cancelling group (its supports lie in $U$ and its sum is $\delta_y$), every point of $U\setminus\{y\}$ has multiplicity exactly $2$, $f(y)=1$, and $\dim U=D$ is arbitrary. So no bound $\dim U\le\Delta(K)$ holds at $K=2$, and any proof of LG$(2)$ must be global (count triples against $|G|$, as LG does: here $|G|=D+1$ and one triple), not a face-by-face dimension bound. Same for S34736's Description paragraph "Why S34730 does not extend".

**S34736 (LG$(K)$).** Well-posed. Ambiguity: the Statement reads "For a given $K\ge1$, is there $C(K)$...", a family of questions with no single truth value. S34737 uses it at $K=2$ only. Fix (before adoption, or at the coordinator's choice): read and phrase it as "for every $K\ge1$" (a yes then contains LG$(2)$, and the reduction S34737(a) is valid as carded). Known cases: $K=1$ checked (a point of $E$ in exactly one support has $f\ne0$ there, so multiplicity $\le1$ means $E$-free; then $26$); bounded-size groups by S34730: checked.

**S34737 (LG implies class (a) cubic).** (a) **Correct**: the $E$-components (S34732(a)) are cancelling groups with multiplicity $\le K$, nonzero on $\le C(K)|C_i|$ triples, together on all $\binom n3$. The star family gives an $M$-decomposition of multiplicity exactly $2$ with $P(n)+1$ terms, so $P(n)\ge\binom n3/C(2)-1$. Checked. So `concludes: [S34557, S34738]` is right (S34557 asks $cn^2$ for multiplicity $\le2$ decompositions of $D^n_3$, the same multiplicity notion).
(b) The mathematics is **Correct** ($E$-multiplicity $\le|T|$; $\binom n3\le C_0|T|^{1+\alpha}$; $\alpha<2$ superlinear, $\alpha\le\frac12$ quadratic; transfer by [[S0302]] and monotonicity of $\chi(T^{\otimes M})$ in $M$). **Metadata error:** `concludes` lists [[S33281]], but the `assumes` card S34736 carries no growth condition on $C(K)$; LG$(K)$ for every $K$ with, say, $C(K)=K^{K}$ gives nothing. Fix: remove S33281 from `concludes` of S34737. The polynomial hypothesis is carded as S34820, and S34821 proves S34820 $\Rightarrow$ [[S34739]] (a group of $\le K$ terms has multiplicity $\le K$, so $N(K)\le C_0K^{1+\alpha}$), after which [[S34740]] gives S33281 with the same exponent $3/(1+\alpha)$. So S34737(b) is a corollary of S34740.

**S34738 ($P(n)$).** Well-posed for $n\ge7$; equivalent to the file's definition (above). Description checked, except the $\approx5.4\%$ of [[S34671]] (not recomputed, **Unchecked**, immaterial).

**S34739 (PG$(\beta)$).** Well-posed: $N(K)<\infty$ for every $K$ by S34730. "$N(K)\ge20K$": $K$ six-set block terms $\mathbf 1_{A_B}$ on $6$-sets meeting pairwise in $\le2$ points are $E$-free and nonzero on $20K$ distinct triples. Checked. Converse "$\chi_M\le C_1n^a\Rightarrow N(K)\ge cK^{3/a}$": for $K$ given take the largest $n$ with $C_1n^a\le K$; $N$ is nondecreasing, so $N(K)\ge N(\chi_M(n))\ge\binom n3$ with $n\ge(K/C_1)^{1/a}-1$. Checked; "compatible only with $a>1$" should read $a\ge3/\beta$ $(>1)$.

**S34740 (PG implies superlinear).** **Correct.** A decomposition of $D^n_3$ is one cancelling group nonzero on all triples, so $\binom n3\le N(\chi)\le C_0\chi^\beta$. Transfer with $n=\lfloor M/4\rfloor+1$, $4n-4\le M$: checked. `assumes`/`concludes` consistent.

## 2 Fixes, collected

Fix cards (`cards-71/`): S34820 (question: LG with constants $C_0K^\alpha$, $\alpha<2$, uniformly in $K$); S34821 (PROVED reduction: S34820 $\Rightarrow$ S34739 with $\beta=1+\alpha$). Ids S34822–S34849 unused.

Front-matter and Description edits for the coordinator (no Statement is changed):
1. S34737: `concludes: [S34557, S34738]` (drop S33281); its (b) is the chain S34820 $\to$ S34821 $\to$ S34739 $\to$ S34740 $\to$ S33281.
2. S34736: phrase as "for every $K\ge1$" (it is a family as written); replace the paragraph "Why S34730 does not extend" by the proved form of 1.5 above (the cleaner of [[S34372]] on any face flat is a multiplicity-2 cancelling group nonzero only at $y$, of arbitrary dimension, so LG(2) needs a global count).
3. S34730: Description, "That lemma needs every relevant term to contain the flat" $\to$ "S34550 pays the codimension of every trace in the degree, so one trace of large codimension defeats it; here such traces are absorbed into the Reed-Muller error."
4. S34731: "6-set sieve blocks are 2-term groups" $\to$ "1-term groups ($E$-free terms)". "Known cubic constructions" checked only for S0312 and the 6-set blocks, not for S0064.
5. S34734: "$\binom{n-1-D_1}4$ terms of dimension $\ge D_1$" $\to$ "$\binom{n-1-D_1}4+1$".
6. S34733: the sharp form of S34131 is not needed; the card statement of S34131 already gives $J=0\Rightarrow\dim\le5$.
7. File 68 only: "$B$ of order $|T|2^n$" $\to$ "$B/|T|=2^{n-O(\log n)}$"; hand-back "$N(1)=26$" $\to$ "$20\le N(1)\le26$"; "strictly between" $\to$ "contained in neither (b) with $B/|T|=2^{o(n)}$ nor any $(c)_{L,D_1}$"; contrapositive of Theorem 1.2 for fixed $\gamma>0$; 1.5(iv) "all that bounded multiplicity gives" relabelled SKETCH; Prop. 1.8 "only with $a>1$" $\to$ "$a\ge3/\beta$".

Statuses: S34730–S34735, S34737, S34740 stay `proved`, with this file as referee for all of them. S34737 is refereed only after the `concludes` fix.

## Hand-back

Referee line 71 on line 68 (cards S34730–S34740). By hand; no Wrong verdict.
- S34733 junk budget: **Correct**. Lemma 1.1 rederived. $\beta(d)\le(d+1)^3/6$ fails at $d\le1$, but the file handles that case separately. The concavity ($u''=\frac{3\lambda}{x^2\ln2}(\frac2{\ln2}-\lambda)<0$), the direction of Jensen and the monotonicity in $|T|$ all check. $n^3/\log^3n$, $(\frac1\lambda-o(1))n^2$, the contrapositive (for fixed $\gamma>0$) and $\binom n3/26$ check. The sharp form of S34131 is not needed.
- S34730 group lemma: **Correct**. Checked: the atoms, the window pigeonhole, $\theta_{i+1}-r\ge3+\lceil\log_2K\rceil$, the RM absorption ($\frac12+\frac1{16}<1$), the normal-form degree count borrowed from S34550, and $R_1,R_2,R_3$, 2502 and $72\cdot2^KK^{3K}$. Description fix: S34550 pays trace codimensions; it does not need containment.
- S34731: **Correct with wording fixes**. The 6-set blocks are $1$-term groups; S0064 is unchecked against $(c)_3$. Overlap and growing-$K$ variants check.
- S34732: **Correct**, including (c) and the bounded-modification consequence for S0351.
- S34734 star: **Correct with fix**: there are $\binom{n-1-D_1}4+1$ large terms. Every cancelling partition of the star, sieved or not, puts all cells in one group. $n-6\le P(n)$ rederived; $P(7)=1$.
- S34735: **Correct**, both directions.
- Remark 1.5(iv): **Correct with fixes**. The Kraft inequality checks; "all that multiplicity gives" is heuristic. Proved replacement: the S34372 cleaner on a face flat is a multiplicity-2 cancelling group of any dimension, nonzero only at $y$, so no local dimension bound exists at $K=2$.
- S34737: (a) **Correct**. (b) is correct mathematics but carries a **metadata error**: `concludes` S33281 does not follow from `assumes` S34736, which has no growth condition on $C(K)$. Fix: drop S33281; see S34820 and S34821.
- S34740: **Correct**. S34736: well-posed as a family; read it as "for every $K$". S34738 and S34739 are well-posed ($N(K)<\infty$ by S34730; $N(K)\ge20K$ checks).
- Fix cards: S34820 (Q: LG with $C_0K^\alpha$, $\alpha<2$) and S34821 (PROVED: S34820 implies S34739 with $\beta=1+\alpha$). S34822–S34849 are unused.
