# Line 68 (round 52): lower bounds for chi(D^n_3) in classes defined by the junk on E

Status: DONE. No quadratic bound for $\chi(D^n_3)$. Proved: two of the three classes are cubic. Class (b), junk budget $B=\sum_s|A_s\cap E|$: $\binom n3\le\frac{|T|}6(\log_2(1+B/|T|)+6)^3$, so polynomial budget gives $n^3/\log^3n$ and average junk $2^{O(n^{1/3})}$ gives $n^2$ (S34733). Class (c), cancelling groups with at most $K$ large terms: $|T|\ge\binom n3/C(K,D_1)$ by a group lemma, a cancelling group of $K$ terms is nonzero on at most $K^{O(K)}$ triples (S34730, S34731). Every decomposition splits into its $E$-components, so a sub-cubic decomposition needs unbounded chains of large terms (S34732). Class (a), bounded $E$-multiplicity, contains the star $\mathbf 1_{\rm Odd}-\sum_P\mathbf 1_{C_P}$ (multiplicity $2$, one component, exponential junk) and is outside both (S34734). The E-free constant of S34672 improves from $130$ to $26$. Open: LG$(K)$ (S34736, gives class (a) cubic, S34737), the star problem $P(n)$ (S34738), and PG$(\beta)$ (S34739, the general problem in group form, S34740). No 2-adic arguments, nothing NORM-BASED.

Ids S34730–S34759; proposed cards in `cards-68/`: S34730–S34740 used, S34741–S34759 unused.

## 0 Inputs read

- `00-brief.md` (rules 1–9, output format), `README.md`.
- `62-collective-rigidity.md` in full (S34550–S34557, Proposition 1.9); `cards-62/S34557`.
- `66-referee-62.md` in full; `cards-66/` S34671, S34672.
- `47-fresh-quadratic-third-layer.md` in full (C1 = S34132, C2 = S34131, C5, C6); the S34131 section of `56-referee-47.md` (sharper form: a covering term with no point of $E$ above $\tau$ has $\dim V_\tau\le2$).
- Ledger: S0312, S0302, titles of S0351, S0064, S0316, S0001, S0004; `ledger/TEMPLATE.md`; title of S33281.

Conventions (as in lines 62, 66). $\Lambda_w$ the weight-$w$ layer, $M=\{x:|x|\equiv3\ (4)\}$, $E=M\setminus\Lambda_3=\Lambda_7\cup\Lambda_{11}\cup\cdots$, $\mathrm{Odd}$ the odd-weight vectors, $e_2(x)=\binom{|x|}2\bmod2$, so $[x\in M]=e_2(x)$ on $\mathrm{Odd}$ (degree $2$). A stabilizer state $s$ has support the flat $A_s$; $d_s=\dim A_s$. A *decomposition* is $T$ with $c_s\ne0$ and $\sum_sc_ss=\delta_{n,3}$; an *$M$-decomposition* only asks $\sum_sc_ss=\delta_{n,3}$ on $M$ (the problem of [[S34554]], rank $\chi_M$). $\beta(D)=\sum_{j\le3}\binom Dj=\frac{D^3+5D+6}6$; a flat of dimension $D$ contains at most $\beta(D)$ weight-$3$ points (project bijectively onto $D$ coordinates). RM fact: a nonzero $\mathbb F_2$-function of degree $\le r$ on a flat of dimension $D$ has at least $2^{D-r}$ points of support (trivially true if $r\ge D$). The *E-multiplicity* of $x\in E$ is $\#\{s\in T:x\in A_s\}$. A *cancelling group* is a finite set $G$ of stabilizer states with coefficients such that $f_G=\sum_{s\in G}c_ss$ vanishes on $E$.

Everything is by hand. No 2-adic or valuation arguments; nothing NORM-BASED (coefficients enter only through exact vanishing).

## 1 Claims

### 1.0 Two harmless normalisations (PROVED)

(N1) *Odd projection.* Replacing each $s$ by $\frac12(1-Z^{\otimes n})s$ (a stabilizer state or $0$; drop zeros) keeps a decomposition a decomposition ($\delta_{n,3}$ is odd), keeps a cancelling group cancelling ($E\subseteq\mathrm{Odd}$), does not increase $|T|$, and replaces $A_s$ by $A_s\cap\mathrm{Odd}$. It leaves every $|A_s\cap E|$ and every $E$-multiplicity unchanged and changes no value on $\Lambda_3$. So all classes below are closed under it and **all terms may be assumed odd**; then $e_2|_{A_s}$ has degree $\le2$ and is $[x\in M]$.

(N2) *Full versus $M$-problem.* A decomposition is an $M$-decomposition with the same terms. Conversely ([[S34554]]) an $M$-decomposition $T$ gives the decomposition $\{s,\ S^{\otimes n}s\}$ (from $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$ on odd $s$) with $2|T|$ terms, the same supports, every $E$-multiplicity doubled, every group size doubled. So each class below has the same growth (cubic, quadratic, ...) for $\chi(D^n_3)$ and for $\chi_M$, with constants changed by a factor $\le2$ and $K$ by a factor $\le2$.

### 1.1 Class (b), a junk budget: the trade-off theorem (PROVED, S34733)

**Lemma 1.1 (dimension from junk).** Let $s$ be an odd stabilizer state covering a triple ($A_s\cap\Lambda_3\ne\emptyset$), $J_s=|A_s\cap E|$, $t_s=|A_s\cap\Lambda_3|$. Then $d_s\le\log_2(1+J_s)+5$ and $t_s\le\frac16\big(\log_2(1+J_s)+6\big)^3$. In particular $J_s=0$ forces $d_s\le5$ and $t_s\le\beta(5)=26$.

Proof. Let $\tau$ be a covered triple. By [[S34131]] in its sharp form (referee 56), $A_s\cap F_\tau\cap E$ has at least $2^{\dim V_\tau-2}-1$ points, with $\dim V_\tau\ge d_s-3$; so $J_s+1\ge2^{d_s-5}$. Then $t_s\le\beta(d_s)\le\frac{(d_s+1)^3}6$ (valid for $d\ge2$: $3d^2+3d+1\ge5d+6$; for $d\le1$, $\beta(d)\le2<36$). For $J_s=0$: $\dim V_\tau\le2$ (a $3$-dimensional even code has a nonzero doubly-even word, referee 56), so $d_s\le5$. $\square$

This sharpens [[S34672]]: E-free decompositions have $|T|\ge\binom n3/26$ (not $/130$), since an E-free covering term has odd part of dimension $\le5$. The $6$-set sieve blocks have $20$ triples per support.

**Theorem 1.2 (junk budget).** Let $T$ be a decomposition (or an $M$-decomposition) of $\delta_{n,3}$ and $B=\sum_{s\in T}|A_s\cap E|$ its total essential junk (equivalently $\sum_{x\in E}$ multiplicity). Then
$$\binom n3\ \le\ \frac{|T|}6\Big(\log_2\big(1+\tfrac B{|T|}\big)+6\Big)^3 .$$

Proof. By (N1) assume odd terms; this does not increase $|T|$ or $B$, and the right side is increasing in $B$ and in $|T|$ (for fixed $B$: $r\mapsto r\,v(B/r)$ has derivative $v(x)-xv'(x)\ge v(0)>0$ for concave $v\ge0$). Every triple lies in some support, so $\binom n3\le\sum_st_s\le\frac16\sum_sv(J_s)$ with $v(J)=(\log_2(1+J)+6)^3$ (Lemma 1.1; non-covering terms have $t_s=0$). $v(J)=u(1+J)$ with $u(x)=\lambda^3$, $\lambda=\log_2x+6$, and $u''(x)=\frac{3\lambda}{x^2\ln2}\big(\frac2{\ln2}-\lambda\big)<0$ for $x\ge1$ since $\lambda\ge6>\frac2{\ln2}$. So $v$ is concave on $[0,\infty)$ and Jensen gives $\sum_sv(J_s)\le|T|\,v(B/|T|)$. $\square$

Corollaries (PROVED).
- $B=0$: $|T|\ge\binom n3/36$ (Lemma 1.1 gives $/26$ directly).
- Polynomial budget $B\le n^a|T|$: $|T|\ge6\binom n3/(a\log_2n+7)^3=\Omega(n^3/(a\log n)^3)$, near-cubic.
- Average junk $B/|T|\le2^{(\lambda n)^{1/3}}-1$: $|T|\ge6\binom n3/((\lambda n)^{1/3}+6)^3=(\frac1\lambda-o(1))\,n^2$, quadratic; with $2^{n^{\gamma/3}}$ in place of $2^{(\lambda n)^{1/3}}$ one gets $|T|\ge(1-o(1))n^{3-\gamma}$.
- Contrapositive: a decomposition with $|T|\le\frac17n^{3-\gamma}$ has average junk per term $B/|T|\ge2^{c\,n^{\gamma/3}}$ for an absolute $c>0$ and large $n$. A quadratic decomposition must carry on average $2^{\Omega(n^{1/3})}$ points of $E$ per term.

Reading. This is pure counting (no cancellation is used), the junk-weighted form of SC ([[S34135]]): dense terms are paid for by their essential junk. It cannot go further, because general decompositions may have $B$ of order $|T|2^n$ (Section 1.5). It interpolates exactly as asked: $B=0$ is [[S34672]], and the bound degrades only logarithmically in the budget.

### 1.2 The group lemma: a cancelling group with $K$ large terms is nonzero on $O_K(1)$ triples (PROVED, S34730)

Constants. For $K\ge1$: $a_K=3K+2+\lceil\log_2K\rceil$, $\theta_0=0$, $\theta_{i+1}=K\theta_i+a_K$, $R_K=3K-1+(K-1)\theta_{K-1}$. So $R_1=2$, $R_2=14$, $R_3=112$, and $R_K+3\le6K^K$ for $K\ge2$.

**Lemma 1.3 (group lemma).** Let $G$ be a cancelling group of odd stabilizer states ($f=\sum_{s\in G}c_ss$ vanishes on $E$; any $n$). Fix $D_1\ge0$, call $s$ *large* if $d_s\ge D_1$, and suppose $G$ has at most $K$ large terms and $m'$ others. Put $\Delta=R_K+\lceil\log_2(1+m'2^{D_1-1})\rceil$ ($\Delta=R_K$ if $m'=0$). Then
$$\#\{y\in\Lambda_3:\ f(y)\ne0\}\ \le\ m'\beta(D_1-1)+(2^K-1)\,\beta(\Delta+3).$$
In particular, if $N(K)$ denotes the largest number of weight-$3$ points on which a cancelling group of at most $K$ stabilizer states (any $n$; odd or not, by (N1)) can be nonzero, then $N(K)\le(2^K-1)\beta(R_K+3)$: $N(1)\le26$, $N(2)\le3\beta(17)=2502$, and $N(K)\le72\cdot2^KK^{3K}$ for $K\ge2$.

Proof. Triples lying in a small support number at most $m'\beta(D_1-1)$. Let $y=\mathbf 1_\tau$ be a triple in no small support with $f(y)\ne0$, $S=\{s\in G:y\in A_s\}$; then $\emptyset\ne S\subseteq G_{\rm large}$. Put $F_S=\bigcap_{s\in S}A_s$ and $U=F_S\cap F_\tau$, a flat through $y$ of dimension $D$, with $U\cap\Lambda_3=\{y\}$ (the only weight-$3$ point of a face). We show $D\le\Delta$.

Suppose $D\ge\Delta+1$. On $U$: $g=\sum_{s\in S}c_ss$. Every $s\in S$ contains $U$; fix $s_0\in S$; as in [[S34550]] (proof of Lemma 1.1), $s/s_0=\kappa_s i^{L_s}(-1)^{Q_s}$ on $U$ with $L_s$ affine, $Q_s$ of degree $\le2$, so $[g\ne0]$ is a Boolean function of the $2(|S|-1)$ bits $(L_s,Q_s)$ and has degree $\le3(|S|-1)$ on $U$. For $j\in G\setminus S$ let $P_j=A_j\cap U$ and $c_j=\operatorname{codim}_UP_j\in\{1,\dots,D\}\cup\{\infty\}$ ($c_j\ge1$ because $y\notin A_j$).

Gap. The at most $K-1$ finite values $c_j$, $j$ large, avoid one of the $K$ intervals $(\theta_i,\theta_{i+1}]$, $0\le i\le K-1$; fix such an $i$. Let $\mathcal L=\{j\text{ large}:c_j\le\theta_i\}$ and $\mathcal S$ the rest of $G\setminus S$ (large $j$ with $c_j>\theta_{i+1}$, and all small $j$). Define on $U$
$$h=[g\ne0]\cdot e_2\cdot\prod_{j\in\mathcal L}(1+\mathbf 1_{P_j})\qquad(\text{values in }\mathbb F_2).$$
Its degree is $r\le3(|S|-1)+2+|\mathcal L|\theta_i\le3K-1+(K-1)\theta_i\le R_K$, since $|S|+|\mathcal L|\le K$.

Support. If $h(x)=1$ then $x\in U\cap M$, $g(x)\ne0$ and $x\notin P_j$ for $j\in\mathcal L$. If also $x\notin P_j$ for all $j\in\mathcal S$, then the terms through $x$ are exactly those of $S$ (all contain $U$), so $f(x)=g(x)\ne0$, hence $x\notin E$, so $x=y$. Therefore $\operatorname{supp}h\subseteq\{y\}\cup\bigcup_{j\in\mathcal S}P_j$, and
$$|\operatorname{supp}h|\le1+(K-1)2^{D-\theta_{i+1}-1}+m'2^{D_1-1}.$$
Since $\theta_{i+1}-r\ge\theta_i+a_K-3K+1\ge3+\lceil\log_2K\rceil$, the middle term is $\le2^{D-r-4}$. Since $D-r\ge D-R_K\ge1+\lceil\log_2(1+m'2^{D_1-1})\rceil$, we get $1+m'2^{D_1-1}\le2^{D-r-1}$. So $|\operatorname{supp}h|\le(\frac1{16}+\frac12)2^{D-r}<2^{D-r}$, and the RM fact gives $h\equiv0$. But $h(y)=1$ ($y\in M$, $g(y)=f(y)\ne0$, $y\notin P_j$). Contradiction.

So $D\le\Delta$, hence $\dim F_S\le\Delta+3$ (face dimension, [[S34131]](a)). The triples of $f$ outside small supports lie in atoms $X_S=F_S\setminus\bigcup_{j\notin S}A_j$, $\emptyset\ne S\subseteq G_{\rm large}$; each atom holding such a triple has $\dim F_S\le\Delta+3$ and so at most $\beta(\Delta+3)$ triples. There are at most $2^K-1$ atoms. Numbers: $R_2=5+\theta_1=14$, $\beta(17)=834$; $R_1=2$, $\beta(5)=26$; $\beta(D)\le D^3/3$ for $D\ge4$ and $2^K(6K^K)^3/3=72\cdot2^KK^{3K}$. $\square$

Readings.
1. $K=1$, $m'=0$ is Lemma 1.1 at $J=0$: an E-free term covers at most $26$ triples.
2. The lemma is [[S34550]] without the hypothesis that every term contains the flat. The degree argument of S34550 is defeated by one small trace (its Reading (2)); here small traces are absorbed into the RM error, and the gap among the $\le K-1$ codimensions produces the scale separation that makes this possible. What the lemma needs is that the traces on $U$ come in boundedly many sizes; Section 1.5 shows that bounded $E$-multiplicity does not give this.
3. The bound is $K^{O(K)}$ because the argument is a degree argument; Section 1.6 explains why its $K$-dependence is the whole problem.

### 1.3 Class (c), bounded relation size, is cubic (PROVED, S34731)

Interpretation of (c): the $E$-equations hold through cancelling groups, i.e. $T=G_1\sqcup\dots\sqcup G_m$ with every $f_{G_i}$ vanishing on $E$. Write $(c)_{K,D_1}$ for: each $G_i$ has at most $K$ terms with $d_s\ge D_1$ (odd parts); $(c)_K=(c)_{K,0}$ is "each group has at most $K$ terms".

**Theorem 1.4.** Let $T$ be an $M$-decomposition (in particular a decomposition) of $\delta_{n,3}$ in class $(c)_{K,D_1}$. Then $|T|\ge\binom n3/C(K,D_1)$, where
$$C(K,D_1)=\beta(D_1-1)+(2^K-1)\sup_{m'\ge0}\frac{\beta\big(R_K+3+\lceil\log_2(1+m'2^{D_1-1})\rceil\big)}{\max(1,m')}<\infty .$$
In class $(c)_K$: $|T|\ge m\ge\binom n3/N(K)$; so $\binom n3/26$ for $K=1$, $\binom n3/2502$ for $K=2$, and $\binom n3/(72\cdot2^KK^{3K})$ in general.

Proof. By (N1) the terms are odd, and the groups stay cancelling. For each triple $y$, $\sum_if_{G_i}(y)=1$, so some $f_{G_i}(y)\ne0$. By Lemma 1.3, $f_{G_i}$ is nonzero on at most $m'_i\beta(D_1-1)+(2^K-1)\beta(\Delta_i+3)\le C(K,D_1)\max(1,m'_i)\le C(K,D_1)|G_i|$ triples. Sum over $i$. The supremum is finite since $\beta(R_K+3+\lceil\log_2(1+m'2^{D_1-1})\rceil)=O_{K,D_1}(\log^3(m'+2))$. For $(c)_K$ take $D_1=0$, $m'_i=0$: each group gives $\le N(K)$ triples and $m$ groups are needed. $\square$

Variants (PROVED, same proof).
- *Variable sizes.* $\sum_iN(|G_i|)\ge\binom n3$ for every partition into cancelling groups.
- *Overlapping groups.* If $\sum_sc_ss=\sum_if_i$ with each $f_i$ a cancelling combination of at most $K$ terms of $T$ and every term used in at most $R$ of the $f_i$, then $|T|\ge\binom n3/(R\,N(K))$ (since $m\le\sum_i|G_i|\le R|T|$).
- *Growing $K$.* Groups of at most $K(n)$ terms with $K\log_2K\le(\frac13-\epsilon)\log_2n$ give $N(K)\le n^{1-3\epsilon+o(1)}$, so $|T|\ge n^{2+3\epsilon-o(1)}$: quadratic for groups of size up to $(\frac13-\epsilon)\log n/\log\log n$.

Interpolation. $(c)_1$ is the E-free class ([[S34672]], now with constant $26$); the general problem is $(c)_{|T|}$ (one group). The known cubic constructions all lie in $(c)_3$: the [[S0312]] tile is a $3$-term cancelling group (its only $E$-point $1^70$ lies in its own three terms, and tiles on $8$-sets meeting in $\le2$ points share no $E$-point), and the $6$-set sieve blocks are $2$-term groups ($1$-term in the $M$-problem).

### 1.4 E-components: every decomposition splits canonically into cancelling groups (PROVED, S34732)

Let $\Gamma(T)$ be the graph on $T$ with $s\sim s'$ iff $A_s\cap A_{s'}\cap E\ne\emptyset$, and $C_1,\dots,C_m$ its components.

**Proposition 1.5.** (a) Each $C_i$ is a cancelling group. (b) If every $E$-component has at most $K$ terms with $d_s\ge D_1$, then $|T|\ge\binom n3/C(K,D_1)$. (c) For every $K,D_1$: if $|T|<\binom n3/(2C(K,D_1))$, then at more than half of the triples $y$, every $E$-component with at most $K$ large terms has $f_C(y)=0$; the value $1$ there is carried entirely by $E$-components with more than $K$ terms of dimension $\ge D_1$.

Proof. (a) For $x\in E$ the terms through $x$ are pairwise adjacent, so lie in one component $C$; then $f_{C'}(x)=0$ for $C'\ne C$ and $f_C(x)=f(x)=0$. (b) Theorem 1.4 with the groups $C_i$. (c) The components with $\le K$ large terms are nonzero, in total, on at most $C(K,D_1)\sum|C|\le C(K,D_1)|T|<\frac12\binom n3$ triples (Lemma 1.3 as in Theorem 1.4). $\square$

So a decomposition with $o(n^3)$ terms has, for every fixed $K$ and $D_1$, most triples served only by $E$-components containing more than $K$ terms of dimension $\ge D_1$: essential junk must be cancelled along unboundedly long chains of large terms. Together with Theorem 1.2 (average junk $2^{\Omega(n^{\gamma/3})}$ when $|T|\le n^{3-\gamma}/7$), these are the two unconditional necessary features of a sub-cubic decomposition proved here.

### 1.5 Class (a), bounded E-multiplicity: what holds and why the group lemma stops

**(i) What transfers (PROVED).** By Proposition 1.5, a decomposition with $E$-multiplicity $\le K$ whose $E$-components each have at most $L$ terms of dimension $\ge D_1$ has $|T|\ge\binom n3/C(L,D_1)$. Multiplicity $K=1$ means no support meets $E$ (a single term cannot vanish at a point of its support): Lemma 1.1, $|T|\ge\binom n3/26$. For $K=2$, the first clause of the pair theorem [[S34552]] (two terms alone on the $E$-part of a common flat cancel on its $M$-part) comes from the same degree argument, in the case where both terms contain the flat; its alignment clause (A)/(S) is extra information that Lemma 1.3 does not give.

**(ii) The star decomposition: class (a) is not inside (b) or (c) (PROVED, S34734).** For $P=\{p_1<p_2<p_3<p_4\}\subseteq[n-3]$ let $C_P=\{x\in\mathrm{Odd}:x_{p_k}=1\ (k\le4),\ x_q=0\ (q<p_4,\ q\notin P)\}$, an odd flat of dimension $n-p_4-1\ge2$. Then:
- every point of $C_P$ has weight $4+|U|\ge5$ ($U$ the ones after $p_4$, $|U|$ odd), so $C_P\cap\Lambda_3=\emptyset$ and $C_P\cap M\subseteq E$;
- every $x\in E$ lies in exactly one $C_P$, namely $P$ = its first four ones (and $p_4\le n-3$ since $|x|\ge7$);
- so $T^\star=\{\mathbf 1_{\rm Odd}\}\cup\{-\mathbf 1_{C_P}\}$ is an $M$-decomposition with $\binom{n-3}4+1$ terms, $E$-multiplicity exactly $2$, a single $E$-component, $\binom{n-1-D_1}4$ terms of dimension $\ge D_1$ (for $D_1\ge2$), and $B=2|E|$, so $B/|T|=2^{n-O(\log n)}$.

By (N2) it gives a decomposition of $D^n_3$ with $2\binom{n-3}4+2$ terms and $E$-multiplicity $4$. So class (a) with $K=2$ (for $\chi_M$; $K=4$ for $\chi$) contains decompositions outside every class $(c)_{L,D_1}$ (Proposition 1.5 does not apply) and outside every budget class with $B/|T|=2^{o(n)}$ (Theorem 1.2 gives nothing). Class (a) is strictly between the classes of 1.1–1.4 and the general problem, and none of the theorems above says anything about it.

**(iii) The star problem.** Let $P(n)$ be the least number of odd flats avoiding $\Lambda_3$ whose $M$-parts partition $E$. Any such family gives the $M$-decomposition $\mathbf 1_{\rm Odd}-\sum_j\mathbf 1_{F_j}$ of the same shape. So (PROVED)
$$n-6\ \le\ P(n)\ \le\ \binom{n-3}4,\qquad \chi_M(n)\le P(n)+1,\qquad \chi(D^n_3)\le2P(n)+2 .$$
Upper bound: the cells. $\chi_M\le P+1$: the $M$-decomposition above. Lower bound $n-6$, per face (PROVED): fix a triple $\tau$, write $x=\mathbf 1_\tau+v$, $v\in\mathbb F_2^{[n]\setminus\tau}$; then $F_\tau\cap M\leftrightarrow\{v:|v|\equiv0\ (4)\}$ and $F_\tau\cap E\leftrightarrow$ its nonzero part. The flats $F_j\cap F_\tau$ meeting $E$, say $k$ of them, avoid $v=0$, so each lies in an affine hyperplane $\langle a_j,v\rangle=1$. Then $q(v)=\prod_j(1+\langle a_j,v\rangle)\cdot(1+\sum_iv_i)\cdot(1+e_2(v))$ is $\delta_0$ on $\mathbb F_2^{n-3}$ (the last two factors are $[|v|\equiv0\ (4)]$, as $e_2(v)\equiv|v|/2$ for even $v$), so $k+3\ge\deg\delta_0=n-3$.
So $P(n)=o(n^3)$ would refute the cubic conjecture [[S0351]] and beat the best known construction ([[S0064]], $\frac1{14}\binom n3$); conversely [[S0351]] implies $P(n)\ge cn^3$. Line 62's "$\mathbf 1_{\rm odd}$ plus partners" construction is exactly this problem; [[S34671]] shows that single flats can hold a constant fraction of $\Lambda_7$, so no counting of $\Lambda_7$ decides it.

**Lemma 1.6 ($\Lambda_3$-free flats are sum-free labelings; PROVED, S34735).** Let $F=\{x:Lx=b\}$ be a flat meeting $\mathrm{Odd}$, $L:\mathbb F_2^n\to\mathbb F_2^c$ linear, and put $\ell(i)=Le_i+b$. For odd $x$: $x\in F$ iff $\sum_{i\in x}\ell(i)=0$. Moreover $F\cap\Lambda_3=\emptyset$ iff (1) the set $V=\ell([n])\setminus\{0\}$ contains no three distinct elements with sum $0$ (it is sum-free), and (2) either no coordinate has label $0$, or at most two do and $\ell$ is injective on the other coordinates (then $2^c\ge n-1$).

Proof. $Lx+b=\sum_{i\in x}Le_i+|x|b=\sum_{i\in x}\ell(i)$ for odd $|x|$. A $3$-set $\{a,a',a''\}$ has label sum $0$ iff its labels are three distinct elements of $V$ summing to $0$, or two equal labels $u$ and a third label $0$ (if $u=0$ this needs three $0$-labels). Since $0+u+w=0$ forces $u=w$, condition (1) only concerns $V$. If some label is $0$, a repeated label among the other coordinates, or a third $0$-label, gives a triple; conversely (1) and (2) exclude all three cases. $\square$

Examples: the five-block flat of [[S34671]] has labels $e_j+\mathbf 1\in\mathbb F_2^5$ (weight $4$; sums of two have weight $2$); the cells $C_P$ have labels $b$ (free coordinates) and $b+e_i$ ($i\in P\cup Z$), $|b|=4$. So $P(n)$ asks for the least number of such labelings $\ell_j$ with: every $x\in E$ has $\sum_{i\in x}\ell_j(i)=0$ for exactly one $j$.

**(iv) Why Lemma 1.3 stops at bounded multiplicity (PROVED remark).** Let $T$ have $E$-multiplicity $\le K$, $s\in T$ cover $\tau$, $U=A_s\cap F_\tau$ ($\dim D$). The traces $P_j=A_j\cap U$ that meet $M$ and have dimension $\ge3$ satisfy $|P_j\cap E|\ge2^{\dim P_j-2}-1\ge2^{\dim P_j-3}$, and these sets cover each point of $U\cap E$ at most $K-1$ times, so $\sum_j2^{-\operatorname{codim}_UP_j}\le8(K-1)$. This Kraft inequality is all that bounded multiplicity gives. It allows up to $8(K-1)2^c$ traces at each codimension $c$, i.e. unboundedly many scales of total measure comparable to $|U|$, and that defeats the absorption step of Lemma 1.3. The pivot cleaners of [[S34372]] (codimensions $1,2,\dots,D$, multiplicity $2$) and the cells inside $\mathbf 1_{\rm Odd}$ in (ii) are such configurations.

### 1.6 Reductions: the classes as one scale, and the general problem as its end point

**Question LG$(K)$ (OPEN, S34736; linear group lemma at multiplicity $K$).** Is there $C(K)$ such that for every $n$ and every cancelling group $G$ in which each point of $E$ lies in at most $K$ supports, $f_G$ is nonzero on at most $C(K)\,|G|$ weight-$3$ points?

LG$(1)$ holds with $C(1)=26$ (multiplicity $1$ means no support meets $E$; Lemma 1.1). LG$(K)$ for groups of bounded size is Lemma 1.3. The open content is groups with long chains of large terms, such as the star $T^\star$.

**Proposition 1.7 (PROVED, S34737; reduction).** (a) LG$(K)$ implies: every $M$-decomposition, in particular every decomposition, of $\delta_{n,3}$ with $E$-multiplicity $\le K$ has $|T|\ge\binom n3/C(K)$. So LG$(2)$ gives a cubic, hence positive, answer to [[S34557]], and $P(n)\ge\binom n3/C(2)-1$.
(b) If LG$(K)$ holds for all $K$ with $C(K)\le C_0K^\alpha$, then $\chi(D^n_3)\ge\chi_M(n)\ge(\binom n3/C_0)^{1/(1+\alpha)}$: superlinear for $\alpha<2$ ([[S33281]]), quadratic for $\alpha\le\frac12$, and then $\chi(T^{\otimes M})=\Omega(M^2)$ by [[S0302]].

Proof. (a) The $E$-components (Proposition 1.5(a)) are cancelling groups of multiplicity $\le K$; each is nonzero on $\le C(K)|C_i|$ triples and together they are nonzero on all $\binom n3$. (b) Every $M$-decomposition has $E$-multiplicity $\le|T|$; apply (a) with $K=|T|$: $\binom n3\le C_0|T|^{1+\alpha}$. Transfer: $\chi(D^n_3)\le\chi(T^{\otimes(4n-4)})$ ([[S0302]]). $\square$

**Question PG$(\beta)$ (OPEN, S34739; polynomial group lemma).** Is $N(K)\le C_0K^\beta$ for some $\beta<3$, where $N(K)$ is the largest number of weight-$3$ points on which a cancelling group of at most $K$ stabilizer states (any $n$) can be nonzero?

**Proposition 1.8 (PROVED, S34740; reduction).** PG$(\beta)$ implies $\chi(D^n_3)\ge(\binom n3/C_0)^{1/\beta}$, superlinear ([[S33281]]); $\beta\le\frac32$ gives $\chi(D^n_3)\ge cn^2$ and $\chi(T^{\otimes M})=\Omega(M^2)$. Conversely $N(\chi_M(n))\ge\binom n3$, so if $\chi_M(n)\le C_1n^a$ then $N(K)\ge c\,K^{3/a}$; PG$(\beta)$ with $\beta<3$ is compatible only with $a>1$.

Proof. An $M$-decomposition is one cancelling group of $|T|$ terms, nonzero on all $\binom n3$ triples; and $\chi_M\le\chi$. Transfer as in 1.7(b). $\square$

Reading. The three classes sit on one scale. (c) is "groups of size $K$", (a) is "multiplicity $K$", and the general problem is both at $K=|T|$. Lemma 1.3 gives $N(K)=K^{O(K)}$, which is useless at $K=|T|$ (it gives only $|T|\log|T|\gtrsim\log n$). Upper bounds on $N$ give lower bounds on $\chi$ (Proposition 1.8), and upper bounds on $\chi_M$ give lower bounds on $N$. The two exponents can differ only through the gap between rank and the support version, where the values on $\Lambda_3$ are arbitrary nonzero numbers. PG$(\frac32)$ and LG with $\alpha=\frac12$ are two forms of the quadratic goal; neither is easier than the goal itself (PG$(\beta)$ for $\beta<3$ is itself a superlinear lower bound, for the support version: functions that vanish on $E$ and are nonzero on prescribed triples).

### 1.7 How far the classes are from the general case

**Proposition 1.9 (PROVED, in S34732).** Suppose a decomposition $T'$ is obtained from a decomposition $T$ by deleting some terms and adding $R'$ terms.
(a) If $T'$ is in class $(c)_{K,D_1}$ (or has $E$-components with $\le K$ large terms), then $|T|\ge\binom n3/C(K,D_1)-R'$. If $T'$ has budget $B'$, then $|T|\ge|T'|-R'$ with $|T'|$ bounded by Theorem 1.2.
(b) So if every optimal decomposition is, after adding at most $R$ terms, in $(c)_{K,D_1}$ for fixed $K,D_1,R$, then $\chi(D^n_3)\ge\binom n3/C(K,D_1)-R$: the cubic conjecture [[S0351]]. The same holds for budget $B'\le n^a|T'|$, up to a factor $(\log n)^3$.
(c) Conversely, if $\chi(D^n_3)=o(n^3)$, every optimal decomposition needs at least $(\frac1{C(K,D_1)}-o(1))\binom n3$ added terms to enter $(c)_{K,D_1}$, and at least $(\frac1\lambda-o(1))n^2-\chi(D^n_3)$ to enter the budget class $B/|T|\le2^{(\lambda n)^{1/3}}$.

Proof. $|T|\ge|T'|-R'$ and the class bounds. $\square$

Answer to the question of the brief. No: with the present knowledge a bounded modification into class (b) or (c) is not available. Any such statement for (c), or for (b) with polynomial budget, is at least as strong as the cubic conjecture, and in a sub-cubic world optimal decompositions are at distance $\Omega(n^3)$ from these classes. Class (a) is different: it is not known to be cubic or even quadratic, it contains decompositions with one unbounded $E$-component and exponential junk (the star), and I do not know whether optimal decompositions can be pushed into bounded multiplicity. For $K=2$ the obstruction is concrete: the star problem $P(n)$.

## 2 Obstruction

What is proved: classes (b) and (c) give cubic bounds, up to $\log^3$ in (b). Class (a) gives a cubic bound only when its $E$-components are bounded in the sense of (c). Nothing quadratic or superlinear is proved for the general problem or for class (a).

1. (PROVED, S34733) *Budget.* Lemma 1.1 ($d\le\log_2(1+J)+5$) and Jensen: $\binom n3\le\frac{|T|}6(\log_2(1+B/|T|)+6)^3$. This is counting. It cannot use cancellation, and general decompositions can have $B/|T|=2^{n-O(\log n)}$ (the star).
2. (PROVED, S34730, S34731) *Groups.* A cancelling group with $\le K$ large terms and $m'$ small ones is nonzero on $\le m'\beta(D_1-1)+(2^K-1)\beta(R_K+3+O(\log m'))$ triples. Proof: atoms of the support algebra, a gap among the $\le K-1$ trace codimensions, and the degree argument of [[S34550]] on the face flat of the atom, with small traces absorbed into the RM error. So class $(c)_{K,D_1}$ is cubic, $(c)_1$ with constant $26$ (improving [[S34672]]) and $(c)_2$ with $2502$.
3. (PROVED, S34732) *Components.* Every decomposition splits into $E$-components, which are cancelling groups. A decomposition with $o(n^3)$ terms has most triples served only by components with unboundedly many large terms.
4. (PROVED, S34734, S34735) *Class (a) is separate.* The star $\mathbf 1_{\rm Odd}-\sum_P\mathbf 1_{C_P}$ has $E$-multiplicity $2$, one component of size $\binom{n-3}4+1$, and exponential junk. $\Lambda_3$-free flats are sum-free labelings, and $n-6\le P(n)\le\binom{n-3}4$.
5. (The gap.) Bounded $E$-multiplicity gives on each face flat only a Kraft inequality $\sum2^{-\operatorname{codim}}\le8(K-1)$ for the traces. Traces can occupy unboundedly many scales with total measure comparable to the flat (the cleaners of [[S34372]], the cells), and that is exactly what the group lemma cannot absorb. A proof for class (a) must control cancellation along chains of large terms, each cancelling the next on part of its $E$-junk. No local (bounded-$k$) tool does this: [[S34550]], [[S34552]], [[S34253]] and Lemma 1.3 all need boundedly many terms or boundedly many scales.
6. The $K$-dependence of Lemma 1.3 is $K^{O(K)}$ (degree argument), so its end point $K=|T|$ gives only $|T|\gtrsim\log n/\log\log n$. The general problem is PG$(\beta)$ / LG with polynomial constants (S34739/S34740, S34736/S34737).
7. No 2-adic or valuation arguments; nothing NORM-BASED.

Smallest precise open statements.
- **P(n) (S34738):** is $P(n)\ge cn^{1+\delta}$, or even $\ge cn^3$? Here $P(n)$ is the least number of odd flats avoiding $\Lambda_3$ whose $M$-parts partition $E=\Lambda_7\cup\Lambda_{11}\cup\cdots$. Equivalently, by Lemma 1.6: the least number of labelings $\ell_j:[n]\to\mathbb F_2^{c_j}$ with sum-free nonzero values (and the exceptional $0$-label case) such that every $x\in E$ has zero label sum under exactly one $\ell_j$. Known: $n-6\le P(n)\le\binom{n-3}4$. $P(n)=o(n^3)$ refutes [[S0351]], and [[S0351]] gives $P(n)=\Omega(n^3)$. It is the E-simple question [[S34557]] restricted to stars, and the special case of LG$(2)$ in which one term carries all triples.
- **LG$(2)$ (S34736):** is every cancelling group of $E$-multiplicity $\le2$ nonzero on at most $C|G|$ triples? By S34737 it gives the E-simple class cubic (S34557 positively) and $P(n)=\Omega(n^3)$.
- **PG$(\frac32)$ (S34739):** $N(K)\le C_0K^{3/2}$, which gives the quadratic third layer (S34740). It is the general problem in group language; Lemma 1.3 is its bounded-$K$ form.

## Hand-back

Line 68 (classes by how the junk on $E$ is handled). No quadratic bound in general; two of the three classes are cubic. By hand, no 2-adic, nothing NORM-BASED. Cards `cards-68/` S34730–S34740 (S34741–S34759 unused).
- PROVED (S34733) Junk budget (b). A covering term has $d\le\log_2(1+J)+5$ (sharp S34131), so $\binom n3\le\frac{|T|}6(\log_2(1+B/|T|)+6)^3$ with $B=\sum_s|A_s\cap E|$. Polynomial $B/|T|$ gives $\Omega(n^3/\log^3n)$; $B/|T|\le2^{(\lambda n)^{1/3}}$ gives $(\frac1\lambda-o(1))n^2$. Contrapositive: a decomposition with $\le n^{3-\gamma}/7$ terms averages $2^{\Omega(n^{\gamma/3})}$ $E$-points per term. E-free: $|T|\ge\binom n3/26$, improving S34672's $130$.
- PROVED (S34730) Group lemma. A cancelling group (sum vanishes on $E$) with $\le K$ terms of dimension $\ge D_1$ and $m'$ smaller ones is nonzero on $\le m'\beta(D_1-1)+(2^K-1)\beta(R_K+3+\lceil\log_2(1+m'2^{D_1-1})\rceil)$ triples. With $m'=0$: $N(1)=26$, $N(2)\le2502$, $N(K)\le72\cdot2^KK^{3K}$. Proof: atoms of the support algebra; a gap among the $\le K-1$ trace codimensions; S34550's degree argument on the atom's face flat, with small traces absorbed into the RM error. This removes S34550's "every term contains the flat".
- PROVED (S34731) Class (c) is cubic. If $T$ is partitioned into cancelling groups with $\le K$ large terms each, then $|T|\ge\binom n3/C(K,D_1)$; groups of $\le K$ terms give $\binom n3/N(K)$. Also with overlaps ($/RN(K)$), and quadratic for group sizes up to $(\frac13-\epsilon)\log n/\log\log n$. The tiles of S0312 and the 6-set blocks lie in $(c)_3$ and $(c)_2$.
- PROVED (S34732) $E$-components are cancelling groups. A decomposition with $<\binom n3/(2C(K,D_1))$ terms has most triples carried only by components with $>K$ large terms. Bounded modification: if all optimal decompositions were, after adding $R$ terms, in $(c)_{K,D_1}$, the cubic conjecture S0351 would follow. If $\chi=o(n^3)$, they need $\Omega(n^3)$ added terms.
- PROVED (S34734) Class (a) is separate. The star $\mathbf 1_{\rm Odd}-\sum_P\mathbf 1_{C_P}$ (cells by the first four ones) is an $M$-decomposition with $\binom{n-3}4+1$ terms, $E$-multiplicity 2 (4 after the sieve), one $E$-component and $B=2|E|$. With $P(n)$ the least number of $\Lambda_3$-free flats partitioning $E$ on $M$: $n-6\le P(n)\le\binom{n-3}4$ and $\chi(D^n_3)\le2P(n)+2$. The lower bound is the polynomial method per face.
- PROVED (S34735) An odd flat avoids $\Lambda_3$ iff its labels $\ell(i)=Le_i+b$ have sum-free nonzero values (exceptional case: $\le2$ zero labels and injective otherwise). Membership of odd $x$ is "zero label sum". Five-block flats and cells are examples.
- PROVED remark (file 1.5(iv)): bounded multiplicity gives only a Kraft inequality $\sum2^{-\rm codim}\le8(K-1)$ for traces on a face flat, so traces occupy unboundedly many scales; this is exactly where the group lemma stops.
- OPEN (S34736) LG$(K)$: is a cancelling group of $E$-multiplicity $\le K$ nonzero on $\le C(K)|G|$ triples? It holds at $K=1$ ($C=26$). Reduction (S34737, PROVED): LG$(K)$ gives class (a) cubic; LG$(2)$ answers S34557 positively and gives $P(n)=\Omega(n^3)$; $C(K)\le C_0K^\alpha$ for all $K$ gives $\chi\ge cn^{3/(1+\alpha)}$, quadratic at $\alpha=\frac12$.
- OPEN (S34738), smallest: is $P(n)\ge cn^{1+\delta}$? $P(n)=o(n^3)$ would refute S0351; S0351 gives $P(n)=\Omega(n^3)$. It is S34557 restricted to stars.
- OPEN (S34739) PG$(\beta)$: is $N(K)\le C_0K^\beta$ with $\beta<3$? Reduction (S34740, PROVED): it gives $\chi(D^n_3)\ge c\,n^{3/\beta}$, quadratic and $\chi(T^{\otimes M})=\Omega(M^2)$ at $\beta=\frac32$. The general problem is the class at $K=|T|$; Lemma 1.3's $K^{O(K)}$ is useless there.
