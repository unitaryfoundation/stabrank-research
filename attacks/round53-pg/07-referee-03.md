# Referee of line 03 (round 53): low-dimension normal form

Status: DONE. No counterexample to any main claim. Every PROVED card is Correct or Correct with fixes. One card statement is false in a degenerate case: S35311(c) fails when the replaced term has coefficient $0$. The corrected card is S35440 in `cards-07/`. Section 1.5(i) has two errors that are not on cards: an "iff" off by $\log^3n$, and a wrong item in the list of bounded-junk constructions (S34880(ii) has exponential junk). The E$^{(2)}$-free constant $11$ of S35305 is true but not sharp: the sharp value is $10$. Everything was checked by hand. Nothing 2-adic, nothing NORM-BASED. I am not the author of line 03.

**Card files not opened.** I have no directory listing (no Bash, no Glob). I located `S35305-junk-budget-second-layer.md`, `S35310-normal-form-collapse.md`, `S35311-replacement-cost-of-E-components.md` and `S35312-star-ladder.md` by guessing names. I did not find S35300-S35304, S35306-S35309 or S35313-S35315 (about 30 guessed names failed). For those, the verdicts below are on the statements in the attack file (Lemma A, Theorem C, Theorem D(c)). Before adoption the coordinator must check that each card's Statement matches the file. Point (F7) below is the one place where a mismatch is likely.

## 0 Inputs read

- `00-brief.md`, `README.md` of round 53; `03-low-dimension-normal-form.md` in full.
- Cards of line 03: S35305, S35310, S35311, S35312 (full text).
- Ledger: S34733, S34131, S34734, S34132, S0622, S0623, S1125, S0338, S33281, S34880, `TEMPLATE.md`, `README.md`; INDEX rows of S0351, S32860, S34730-S34740, S34761, S34762, S34763, S35120-S35124, S35211, S35212.
- `round52-first-rungs/68-bounded-E-multiplicity.md` in full.

## 1 Verdicts per card

| card | content | verdict |
|---|---|---|
| S35304 | Lemma A: junk budget for any combination | Correct (file statement; card not opened) |
| S35305 | Lemma B: layer-2 junk budget | Correct. Optional sharpening: $11\to10$ pairs (Section 2.2) |
| S35300, S35302, S35306, S35308 | LD, LD$_M$, LD$_2$, LDb$_2$ (conjectures) | Well-posed, but they are reformulations (Section 2.4). Not adopting them is recommended |
| S35301, S35303, S35307, S35309 | reductions LD $\Rightarrow$ S0622(k=3) / goal, LD$_M$ $\Rightarrow$ same, LD$_2\Rightarrow$ S1125, LDb$_2\Rightarrow$ S0338 | Correct (file statements). Exponents and constants checked |
| S35310 | collapse | Correct with fixes (F4), (F5), (F11) |
| S35311 | replacement cost | Gap in (c): false when $c_s=0$. Corrected card S35440 (F6). File-only fix (F1) |
| S35312 | star ladder | Correct. All small values checked by hand. Fix (F8) to the Description |
| S35313-S35315 | converses | Correct if their `assumes` are as in (F7); cards not opened |
| file 1.5(i) | "the question made exact", records | Wrong in two places (F9), (F10); label PROVED should go |
| file 1.4 tools | faces, subcubes, sieve, exchange | Correct with wording fixes (F2), (F3); every one of them is an instance of Lemma A |

## 2 Checks in detail

### 2.1 Lemma A (S35304): Correct

[[S34733]](a) is stated for an arbitrary stabilizer state whose support $A$ contains a weight-3 point. Its proof only uses the odd flat $A'=A\cap\mathrm{Odd}$, which is $A$ or a hyperplane of $A$, contains every weight-3 point of $A$, and has the same $J$ because $E\subseteq\mathrm{Odd}$. So no odd normalisation is needed. I checked the two numerical steps.
- $\beta(d)\le(d+1)^3/6$ only for $d\ge2$, since $(3d-5)(d+1)\ge0$. For $d\le1$ one has $t\le2\le36\le v(J)/6$. Line 68 covers this, so the bound $t_s\le v(J_s)/6$ holds for every covering term.
- Concavity: $u=\lambda^3$ with $\lambda=\log_2x+6$ gives $u''=\frac{3\lambda}{x^2\ln2}(\frac2{\ln2}-\lambda)<0$.

Every $y\in Y$ has $c_ss(y)\ne0$ for some $s$, hence $y\in A_s$. Summing over all of $T$ (non-covering terms add $v\ge0$) and applying Jensen gives the bound. Taking $Y=\operatorname{supp}\psi$ for $\psi\in\operatorname{span}T$ supported on $\Lambda_3$, or $Y=\Lambda_3$ for $M$-decompositions, is immediate. (The bound needs $|T|\ge1$; if $T=\emptyset$ then $Y=\emptyset$.)

### 2.2 Lemma B (S35305): Correct, redone by hand; $11$ is not sharp

I redid each step.
- Parity is linear, so $A''=A\cap\mathrm{Even}$ is $A$ or a hyperplane of it, and it contains $y=\mathbf 1_\tau$. Then $A''=y+V$ with $V$ an even code, and $V_\tau=\ker(V\to\mathbb F_2^\tau)$ has codimension $\le2$.
- For $v\in V_\tau$, $|y+v|=2+|v|$. So $y+v\in E^{(2)}$ iff $v\ne0$ and $4\mid|v|$, because a nonzero doubly-even word has weight $\ge4$.
- $q(v)=\frac{|v|}2\bmod2$ satisfies $q(u+v)=q(u)+q(v)+|u\cap v|$. Every quadratic form on $\mathbb F_2^{D'}$ has at least $2^{D'-2}$ zeros: the minimum is the anisotropic plane, with $2^{D'-1}-2^{D'-2}$ zeros, and every other type has more. This also holds for $D'\le1$. So $J\ge2^{D-4}-1$, i.e. $D\le\log_2(1+J)+4$. For $D\le4$ this is trivial.
- $J=0$: suppose $u,v,w\in V_\tau$ are independent and all seven nonzero combinations have $q=1$. Then the pairwise intersections are odd and $q(u+v+w)=3+3\equiv0$. The file writes "$6-2\cdot3$" and drops the term $4|u\cap v\cap w|$; both are harmless mod 4. So $\dim V_\tau\le2$ and $D\le4$.
- $\beta_2(D)=1+D+\binom D2=\frac{D^2+D+2}2\le\frac{(D+2)^2}2$ for all $D\ge0$, since $3D+2\ge0$. So no small-$D$ case is needed.
- $v_2''<0$: $\frac{d^2}{dx^2}\lambda^2=\frac2{x^2\ln2}(\frac1{\ln2}-\lambda)$. Checked.

**Sharp constant (an improvement, not an error).** A $4$-dimensional even flat $A''$ has at most $10$ weight-2 points. Suppose it had $11$. Projecting bijectively onto $4$ pivot coordinates sends weight-2 points to vectors of weight $\le2$, and $\mathbb F_2^4$ has exactly $11$ of these. So the projection is onto them. Let $a$ be the point over $0$: its two ones lie off the pivots. Let $x_{ij}$ be the point over $e_i+e_j$: its two ones are the pivots $c_i,c_j$, so its off-pivot part is $0$. The off-pivot part is affine, $\sigma(x)=a+\sum_ip_iw_i$, so $a+w_i+w_j=0$ for all $i<j$. This forces all $w_i$ to be equal, and then $a=0$. That contradicts $|a|=2$. A flat with $D\le3$ has at most $7$ such points. So an E$^{(2)}$-free covering term holds **at most $10$ pairs**. The 5-set example in the file attains $10$. E$^{(2)}$-free decompositions of $\delta_{n,2}$ therefore have $\ge\binom n2/10$ terms. The card's "$\le11$" is true, so no new card is needed. Replacing $11$ by $10$ before adoption is optional.

### 2.3 Reductions, Theorem C (S35301, S35303, S35307, S35309): Correct

- (1) $\log_2(1+n^a)\le a\log_2n+1$ because $n^a\ge1$. So $\binom n3\le\frac{|T|}6(a\log_2n+7)^3\le\frac{n^\delta\chi}6(a\log_2n+7)^3$. Also $\binom n3\ge n^3/27$ for $n\ge3$: at $n=3$, $(1-\frac1n)(1-\frac2n)=\frac29$, with equality, and this product increases with $n$. Hence the constant $\frac29$. $\delta<1$ gives $n^{3-\delta-o(1)}\ge n^{2+\epsilon}$ for every $\epsilon<1-\delta$, which is S0622 at $k=3$; then S0623 gives the goal. $\delta<2$ gives S33281.
- (2) Lemma A with $Y=\Lambda_3$ and $\chi_M\le\chi$ ([[S34554]]).
- (3) $\binom n2\ge n^2/4$ for $n\ge2$ (equality at $n=2$). The constant $\frac12$ is right. $\delta<1$ gives S1125. One nit: "LD$_2(0,a)$ is short of S0338 by $\log^2n$" needs $a>0$, because LD$_2(0,0)$ gives S0338.
- (4) Checked for both layers. S0351 is "$\chi(D^n_3)=\Omega(n^3)$" (INDEX), so LDb gives it.

### 2.4 Collapse, Theorem D and Corollary D' (S35310): Correct with fixes

- (a) Lower bound: if $\psi=\sum_Tc_ss$ with $B\le L|T|$, apply Lemma A (resp. Lemma B(b)) with $Y=\operatorname{supp}\psi$; the right side increases with $B$. Upper bound: basis states $|x\rangle$ with $x\in\Lambda_k$ miss $E^{(k)}$, which has weights $\ge k+4$. The $M$-version is the same.
- (b), (c) Every equivalence and constant checked: $n^3/6\le n^{1-\epsilon}\cdot n^{2+\epsilon}$; $\frac1{6c}$ for S0351; $n^2/2\le n(\lfloor n/2\rfloor+1)$, using [[S32860]] for $n\ge7$. The "open range" sentence is right.
- The collapse is a true and useful sanity statement, but it is close to a tautology. LD is defined *relative to* $\chi$ ($|T|\le n^\delta\chi$), and the basis is junk-free, so LD at $\delta$ holds as soon as $\chi\ge n^{3-\delta}/6$. I agree with the author's adoption advice: S35304, S35305, S35310, S35311, S35312 carry the content. The LD cards S35300-S35303, S35306-S35309 add only edges.
- (F4) The hand-back and the line-03 file say "the junk-$L$ rank of a $\Lambda_k$-supported vector". The proof covers only $k\in\{2,3\}$, which is what the card states. Restrict the hand-back to $k\in\{2,3\}$: a layer-$k$ junk budget is proved only at $k=2,3$.
- (F5) Support form. Let SLD$(\delta,a)$ say: every $\Lambda_3$-supported $g$ with $\chi(g)\le K$ has a decomposition with $\le K^{1+\delta}$ terms of junk $\le K^a$. Then SLD$(\delta,a)$ gives $S(K)\le\frac{K^{1+\delta}}6(a\log_2K+7)^3$. Conversely, $S(K)\le C_0K^{1+\delta}$ gives the basis decomposition with $\le C_0K^{1+\delta}$ terms. The step to PG ($N(K)$) uses the brief's sandwich $S(K)\le N(K)\le S(2K)$ (line 04's support-form card), which S35310 does not list. Correct statement: $\exists\delta<\delta_0,a:\ $SLD$(\delta,a)$ $\iff$ $\exists\beta<1+\delta_0$: PG$(\beta)$, given the sandwich. At fixed $\delta$ the two sides agree only up to $K^{o(1)}$ and a constant, so not "$\iff$ PG$(1+\delta)$". For $\delta_0=\frac12$ this is S35211. Add the support-form card to `uses` of S35310, or rephrase the bullet with $S(K)$.
- Corollary D': the class "at most $c\log n/\log\log n$ terms meeting $E$" needs $c<1$. Then $N(K)\le72\cdot2^KK^{3K}=n^{3c+o(1)}$ and $|T|\ge(\binom n3-N(K))/26$. The fact that "the terms meeting $E$ form one cancelling group" is a one-line check (every term through $x\in E$ meets $E$), not S34730. S34730 only supplies the bound on $N(K)$. The other applications check out, including that each class contains the basis decomposition, which consists of 1-term cancelling groups.
- (F7) Converses (cards not opened). The converse of S35301 needs the **$k=3$ instance** of S0622. S0622 itself quantifies over $k$ ("there are $k\ge3$ and $\epsilon$"), so S0622 does **not** imply LD. A reduction card with `assumes: [S0622]` and `concludes: [S35300]` would be wrong. It must assume "$\chi(D^n_3)\ge n^{2+\epsilon}$", which has no card as far as I know. The other converses (S33281 $\Rightarrow$ LD with $\delta<2$, S0351 $\Rightarrow$ LDb, S1125 $\Rightarrow$ LD$_2$, S0338 $\Rightarrow$ LDb$_2$) are correct by the basis decomposition.

### 2.5 Replacement cost, Theorem E (S35311): (a), (b), (d) Correct; (c) Gap

- (a) For $x\in E$ the terms through $x$ are pairwise adjacent, so they lie in one component $C$, and $f_C(x)=\delta_{n,3}(x)=0$. Isolated terms are singleton components. On $E$ the rest sums to $f-f_G=0$; on $\Lambda_3$ it sums to $\delta_{n,3}$. Correct. (If a new $|y\rangle$ already occurs in $T\setminus G$, coefficients merge, so the count is "at most".)
- (b) $f_R=\delta_{n,3}-f_{T\setminus G}=f_G$ on $M$, then apply Lemma A. Correct. For $R=\emptyset$ the right side is undefined, but then $N_G=0$; add a convention.
- **(c) Gap (counterexample, degenerate).** The hypothesis allows $c_s=0$. Take $s$ meeting $E$ with $c_s=0$ and $R=\emptyset$. Then $(T\setminus\{s\})\cup R$ still sums to $\delta_{n,3}$ on $M$, but $B(R)=0<|\operatorname{supp}s\cap E|$. The proof needs $c_s\ne0$, so that $f_R=c_ss\ne0$ on $A_s\cap M$. With $c_s\ne0$ the proof is right: every point of $A_s\cap E$ lies in a support of $R$. Corrected card: **S35440** (`cards-07/`). Since S35311 has not been built yet, the coordinator may instead edit its Statement before the first build.
- (F1) In the **file**, E(c) reads "$J_s\ge2^{d_s-5}-1$" with $d_s=\dim A_s$ (conventions line). That is false for terms that are not odd: $s=|+\rangle^{\otimes6}\otimes|0\rangle^{\otimes(n-6)}$ has $d_s=6$, covers $20$ triples and has $J_s=0<1$. The card correctly uses the dimension of the odd part. Fix the file to "$d_s$ = dimension of $A_s\cap\mathrm{Odd}$". Otherwise one gets only $2^{d_s-6}-1$.
- (d) $\sum_Cf_C(y)=1$ at every triple, so $\sum_CN_C\ge\binom n3$, and $\sum_{\rm low}N_C\le\lambda|T|$. Correct. $|T_\lambda|\le\max(1,\lambda)|T|$. Correct (use one application of (a) to the union). The file's last sentence of (d) ("costs at least $6(\binom n3-\lambda|T|)/(a\log_2n+7)^3$") needs $N_{G'}\ge\binom n3-\lambda|T|$ for the *union* $G'$ of the high components. That is not $\sum_{G'}N_C$: components can cancel each other on $\Lambda_3$. It is still true: $f_{G'}=1-f_{G_{\rm low}}$ on $\Lambda_3$, so $f_{G'}(y)=0$ forces $y\in\operatorname{supp}f_{G_{\rm low}}$, a set of size $\le\lambda|T|$. Add this line. The same caveat applies to the Reading of 1.4 ("exactly when they sit in components of efficiency $\le\lambda$"). The joint cost of replacing $G$ is governed by $N_G$ of the union, which can be smaller than $\sum_{C\subseteq G}N_C$. So "exactly when" holds per union, up to the polylog factor, not per component.

**The four tools (file 1.4).** All four are correct, but each one is Lemma A applied to the output of the tool. None of them gives tool-specific information: *any* procedure that outputs a low-junk decomposition is subject to the same floor. So the hand-back sentence "faces, subcubes, the sieve and exchange do not lower these costs" is true but says nothing beyond Lemma A.
- Faces: $\Pi_\tau\delta_{n,3}=|\mathbf 1_\tau\rangle$. Correct.
- Subcubes: $R_B$ preserves weights, so junk does not increase. The scale $b\le|T|^{1/3+o(1)}$ is right.
- (F2) Sieve: "$s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$ has the same support" is wrong as written: $s\mathbf 1_M$ is supported on $A_s\cap M$ and is not a stabilizer state. Write instead: "the two sieve terms $s$ and $S^{\otimes n}s$ each have support $A_s$ and junk $J_s$, so the sieve doubles $B$". The identity itself checks: $\frac12(1+i\cdot i^{|x|})$ is $0$ for $|x|\equiv1$ and $1$ for $|x|\equiv3$.
- (F3) Exchange: correct. But "the span of a sub-cubic decomposition" should read "of a decomposition with fewer than $6\binom n3/(a\log_2n+7)^3$ terms". A decomposition with $n^3/\log n$ terms is sub-cubic and is not covered.

### 2.6 Star ladder (S35312): Correct

- Definitions against [[S34734]]: $\Pi_3=\mathrm{Odd}$ and "no point of weight $3$" is $F_j\cap\Lambda_3=\emptyset$. Partition of $E^{(3)}=E_n$ on $M_n$. Identical, so $P_3=P$. Since $k\le3$, $M^{(k)}=\Lambda_k\sqcup E^{(k)}$: no weight $\equiv k\ (4)$ lies below $k$. This is used in (c).
- (a) Upper: the cells $\{u\in\mathrm{Even}:u_{<p}=0,u_p=1\}$ are affine and avoid $0$. A nonzero doubly-even $u$ has $\ge3$ ones after its first one, so $p\le m-3$. The cells are disjoint and their $M^{(0)}$-parts lie in $E^{(0)}$. Lower: a flat $c+W$ with $c\notin W$ lies in $\langle a,u\rangle=1$ for some $a$ that kills $W$ and has $a(c)=1$. The product is $1$ at $0$; it is $0$ at odd $u$; it is $0$ at $|u|\equiv2\ (4)$, because $e_2=\binom{|u|}2\equiv1$ ($|u|=2$: $1$; $|u|=6$: $15$); and it is $0$ on $E^{(0)}$ by covering. Degree $\le k+3$, so $k\ge m-3$. (Only covering is used.) At $m=4$: one flat $\{1111\}$.
- (b) Lower: on the face $x_1=1$, with $x=e_1+u$, parity shifts by one and $|x|\equiv k\iff|u|\equiv k-1$. $|x|\ge k+4\iff|u|\ge k+3$. Empty traces are dropped. $m-1\ge(k-1)+4$. Correct. Upper: the lift $\{x_{<p}=0,x_p=1,u\in G_j\}$ is affine, lies in $\Pi_k$ and misses $\Lambda_k$. Its $M^{(k)}$-part is $e_p+(G_j\cap M^{(k-1)})\subseteq E^{(k)}$. Lifts with different $p$ are disjoint. $p\le m-k-3$ because $x$ has $\ge k+3$ ones after $p$, and then $m-p\ge(k-1)+4$, so $P_{k-1}(m-p)$ is defined. Closed form, by induction: $\sum_{p=1}^{m-k-3}\binom{m-p-3}k=\sum_{j=k}^{m-4}\binom jk=\binom{m-3}{k+1}$ (hockey stick). At $k=3$ this gives S34734's $\binom{m-3}4$.
- (c) For $x\in M^{(k)}$: $1-0$ on $\Lambda_k$ and $1-1$ on $E^{(k)}$. The sieve $\frac12(1+i^{|x|-k})$ is the indicator of $|x|\equiv k\ (4)$ on $\Pi_k$. So there are $2(P_k+1)$ terms. Correct.
- (d) $P_1(m)\ge P_0(m-1)=m-4$.
  - $m=5$: $\{1^5\}$.
  - $m=6$: the line $\{1+e_1,1+e_2\}$ and $1+e_3+\langle e_3+e_4,e_3+e_5,e_3+e_6\rangle$. Expanding, with $S'\subseteq\{4,5,6\}$, gives exactly $\{1+e_S:S\subseteq\{3,..,6\},|S|\text{ odd}\}$: four points of weight 5 and four of weight 3. Both flats are odd and avoid weight 1. Their weight-5 parts are $\{1+e_1,1+e_2\}$ and $\{1+e_3,..,1+e_6\}$, which partition $\Lambda_5$.
  - $m=7$: complementation maps the problem to even flats avoiding $\Lambda_6$ whose $\Lambda_2$-parts partition the $21$ edges of $K_7$. The three flats are even, have no weight-6 point, and their edge sets $\binom{[5]}2$ ($10$), $[4]\times\{6,7\}$ ($8$) and $\binom{\{5,6,7\}}2$ ($3$) partition $\binom{[7]}2$: edges $5$–$6$, $5$–$7$, $6$–$7$ lie in the third, and $i$–$5$ for $i\le4$ in the first. Correct.
- (F8) Card Description: "or from $P_1(m)\ge m^{1+\delta}$, which (d) makes doubtful" is a heuristic from three values (the file itself says "not checked beyond $m=7$"). Say "(d) is consistent with $P_1(m)=m-4$; no general construction is known". The implication S1125 $\Rightarrow$ weak S34738 ($P(n)\ge P_2(n-1)\ge\frac12\chi(D^{n-1}_2)-1$) is proved here and is a candidate reduction card. It is not carded.

### 2.7 File Section 1.5

**(i) "The question, made exact" (F9).** Let $\chi^{[L]}=\chi^{[L]}(\delta_{n,3})$ and $A=\chi^{[n^a]}/\chi(D^n_3)$ (the advantage of high junk). Theorem D gives only
$$\frac{6\binom n3}{(a\log_2n+7)^3\chi}\le A\le\frac{\binom n3}{\chi}.$$
- "High junk does strictly better than every decomposition of average junk $\le n^a$" means $\chi<\chi^{[n^a]}$. The condition $\chi<6\binom n3/(a\log_2n+7)^3$ is **sufficient** for this, not equivalent to it. If $\chi^{[n^a]}=\binom n3/10$ and $\chi=\binom n3/11$, high junk wins and the inequality fails.
- "An advantage by a factor $\omega(\log^3n)$ exists iff $\chi=o(n^3/\log^3n)$" is **wrong in the backward direction**. From $\chi=o(n^3/\log^3n)$ the bounds give only $A=\omega(1)$. Correct form: $A=\omega(\log^3n)\Rightarrow\chi=o(n^3/\log^3n)$; $\chi=o(n^3/\log^3n)\Rightarrow A\to\infty$; $\chi=o(n^3/\log^6n)\Rightarrow A=\omega(\log^3n)$.
- The $n^\gamma$ statement holds with $n^{\pm o(1)}$ on both sides.

**(i) The records (F10).** I checked each item.
- Bounded junk: the basis; the 6-set sieve blocks (support $\mathrm{Odd}$ of 6 coordinates, $J=0$); the [[S0312]] tiles (7 or 8 coordinates); the hexad tile [[S34761]] (21 vertices, $J\le2^{21}$); the layer-2 record [[S35120]] (a 120-edge tile, so a bounded vertex set); layer 1 (pairs $|e_a\rangle+|e_b\rangle$, junk-free). All built from tiles of bounded size. Correct.
- **Wrong item: "the block-sieve schemes ([[S34880]])".** S34880(ii) is a block-sieve scheme with $\mathcal B=\{[n]\}$ and $|T|\le\chi(D^n_3)+4$. Its two sieve terms have support $\mathrm{Odd}$ and junk $|E_n|=2^{n-O(1)}$. The star ([[S34734]], file 1.5(ii)) is also a known construction with exponential junk. Correct statement: "every known *record* (best known constant at layers 1, 2, 3) is a tiling by bounded tiles and so has bounded junk. The known exponential-junk constructions, the star and the one-block scheme of S34880(ii), are not records: the first loses by about $n/4$, and the second is an optimal decomposition in disguise, with $\chi+4$ terms whatever $\chi$ is." With this correction the conclusion "no scale is known at which high junk wins" stands.
- Label: this is a survey of the literature, not a proof. Replace PROVED by "checked survey".

**(ii)** Correct: $(\binom{n-3}4+1)/\binom n3\sim n/4$.

**(iv)** Correct. Here "carry" holds both as $\sum N_C$ and as the union, by the complement argument of 2.5. "Needs $N_G>n^\gamma|G|$" should read $n^{\gamma-o(1)}$: $|T|\le n^{3-\gamma}<\binom n3/(2\lambda)$ needs $\lambda\le n^{\gamma}/12$. The ladder example (an optimal $\delta_{m,2}$-decomposition $\otimes|1\rangle$ is a cancelling group with $N_G=\binom m2$) is correct. "No unconditional example of efficiency above a constant": consistent with everything I know (products of $W$'s give $8$, the 6-set block gives $20$, $N(1)\le26$).

### 2.8 PROVED labels

The full proofs are in the file for Lemma A, Lemma B, Theorems C, D, E, Corollary D', the four tool remarks, 1.5(ii), (iii) and (iv), with the fixes above. Nothing needs downgrading to SKETCH. One label is wrong: **1.5(i)**, as described in (F9) and (F10).

## 3 Fixes

- (F1) File, Theorem E(c): $d_s$ must be the dimension of the odd part $A_s\cap\mathrm{Odd}$. For $d_s=\dim A_s$, the state $|+\rangle^{\otimes6}\otimes|0\rangle^{\otimes(n-6)}$ is a counterexample. The card S35311 already has this right.
- (F2) File 1.4, sieve: the two sieve terms each have support $A_s$ and junk $J_s$; $s\mathbf 1_M$ itself is supported on $A_s\cap M$.
- (F3) File 1.4, exchange: replace "sub-cubic" by "with fewer than $6\binom n3/(a\log_2n+7)^3$ terms".
- (F4) Hand-back and status line: "junk-$L$ rank of a $\Lambda_k$-supported vector" only for $k\in\{2,3\}$.
- (F5) S35310 Description and file 1.3 Reading: the support form uses the sandwich $S(K)\le N(K)\le S(2K)$ (line 04's support-form card); add it to `uses` or phrase the bullet with $S(K)$. State it as "$\exists\delta<\delta_0$ SLD $\iff\exists\beta<1+\delta_0$ PG$(\beta)$". At fixed $\delta$ the two sides agree only up to $K^{o(1)}$.
- (F6) S35311: (c) is false if $c_s=0$; (b) is undefined if $R=\emptyset$. Corrected card **S35440**, which requires $c_s\ne0$, treats $R=\emptyset$ separately and adds the union bound $N_{G'}\ge\binom n3-\lambda|T|$. Alternatively, edit S35311 before its first build. In the file, add the complement argument to the last sentence of E(d). In the Reading of 1.4, "exactly when" refers to $N_G$ of the union, not to individual components.
- (F7) Converse cards: the converse of S35301 must assume "$\chi(D^n_3)\ge n^{2+\epsilon}$" (the $k=3$ instance), not S0622. Check `assumes` of S35313-S35315.
- (F8) S35312 Description: "(d) makes doubtful" becomes "(d) is consistent with $P_1(m)=m-4$; nothing is known beyond $m=7$". Optionally add a reduction card S1125 $\Rightarrow$ weak S34738.
- (F9) File 1.5(i): "means" becomes "is implied by". The $\omega(\log^3n)$ "iff" becomes the three one-way implications of Section 2.7.
- (F10) File 1.5(i) and hand-back: remove "the block-sieve schemes (S34880)" from the bounded-junk list, because S34880(ii) has exponential junk, and say "records" instead of "constructions". Relabel the paragraph as a checked survey, not PROVED.
- (F11) Corollary D': $c<1$ in "$c\log n/\log\log n$ terms meeting $E$". The cancelling-group property of those terms is a one-line check, not S34730.
- (F12) Optional: S35305 and Lemma B can say "at most $10$ pairs" (sharp, proof in Section 2.2), giving $\binom n2/10$ for E$^{(2)}$-free decompositions.
- (F13) Nit: Theorem C(3), "short of S0338 by $\log^2n$" needs $a>0$.

## Hand-back

Referee 07 of line 03. No counterexample to any main result. By hand, nothing 2-adic. Card files S35300-S35304, S35306-S35309 and S35313-S35315 could not be located without a directory listing, so I judged them on the file's statements; check that the cards match.
- Correct: S35304 (Lemma A); S35305 (Lemma B, redone by hand); reductions S35301, S35303, S35307, S35309 (exponents and constants checked); S35312 (star ladder: definitions match S34734; $P_0=m-3$, the ladder, hockey stick, sieve bound and $P_1(5,6,7)=1,2,3$ all verified).
- Sharpening (optional): an E$^{(2)}$-free covering term holds at most **10** pairs, not 11. Proof: a 4-flat with 11 weight-2 points would force the point over $0$ to be $0$. The 5-set example attains 10.
- Correct with fixes: S35310. The support-form equivalence needs line 04's sandwich $S\le N\le S(2K)$ and holds only as "$\exists\delta<\delta_0\iff\exists\beta<1+\delta_0$". The "$\Lambda_k$" claim holds only for $k=2,3$. Corollary D' needs $c<1$.
- Gap: S35311(c) is false when $c_s=0$ ($R=\emptyset$). Corrected card **S35440** in `cards-07/`, which also adds the union bound behind E(d)'s last sentence. File: E(c) needs $d_s$ = odd-part dimension (counterexample $|+\rangle^{\otimes6}$).
- Converse S35313: it must assume the $k=3$ instance of S0622; S0622 does not imply LD.
- File 1.5(i): (1) the "$\omega(\log^3n)$ iff" is wrong backwards; only $A=\omega(1)$ follows. (2) "Block-sieve schemes have bounded junk" is wrong: S34880(ii) has exponential junk with $\chi+4$ terms. Records (tiles) do have bounded junk, so the conclusion stands. Drop the PROVED label.
- The four tool remarks are correct but are all Lemma A. The collapse is right and close to a tautology; I agree with adopting only S35304, S35305, S35310, S35440 (for S35311) and S35312.
