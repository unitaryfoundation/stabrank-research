# 50: second reader of `37` Lemma 3.2 (the fix to `12` Thm 6.1), and of `37` Props 4.3, 4.5

Pure reasoning, Read/Write/Edit only. I recomputed everything below from the definitions, without copying `37`'s increments: for each solution and piece I solved the zero equation myself, formed the increments, listed all 8 subset sums and grouped them.

## 1. The framework (checked)

**Setting.** $n_6=4$ with $r=2$: four 4-dimensional pieces $P_\varepsilon$, $\varepsilon\in W$.
- On $P_\varepsilon$ the value is $v(\sigma)=c+\sigma_1a_1+\sigma_2a_2+\sigma_3a_3$, with $(a_1,a_2,a_3)=(i^{\varepsilon_2},\,i^{\varepsilon_3}b,\,i^{\varepsilon_4}g)$, $\sigma\in\{\pm1\}^3$ the sign pattern of $(q_2,q_3,q_4)$, and $c=-(1+b+g)$.
- A point is a zero iff $v=0$. It is an edge iff $f=1$, which forces $v\in\lambda U$ for one global $\lambda$ (since $\omega_1\in U$). Any other value makes its cell empty.

**Parity criterion (checked).** For $z\in\mathbb F_2^3$, $\mathrm{cell}(z)=\prod_j(1+q_j+z_j)$ on the 4-flat. Its top ($x_1x_2x_3x_4$) coefficient is $\sum_S\tau_S\prod_{j\notin S}(1+z_j)$ with $\tau_S=\mathrm{top}(\prod_{j\in S}q_j)$.
- $\tau_\emptyset=\tau_{\{j\}}=0$, since the degree is $<4$.
- So only $\lvert S\rvert\ge2$ contributes, and the result is **affine** in $z$: this is $L$.
- Hence $\lvert E\cap P\rvert\equiv\sum_{z\in N}L(z)$, with $L=0$ on the forbidden (empty) cells.

**The reasons (α)–(δ) are valid.**
- (α) $\ge5$ forbidden points span $\mathbb F_2^3$, since a plane has only 4.
- (β) The complement of a non-plane 4-set is a non-plane, so it spans.
- (γ) An affine function sums to 0 over an affine plane.
- (δ) $L\in\{0,\mathbf 1_{H^c}\}$.
- I also checked the one case (β) guards against: $\mathcal A$ a plane with $\lvert N\rvert$ odd. Then $F$ is the complementary plane, and $L=\mathbf 1_{\mathcal A}$ is admissible, giving odd parity. This happens **only** at the $4U$ rows. No row marked (β) has $\mathcal A$ a plane; I checked each: $\{\emptyset,3,23,123\}$, $\{\emptyset,3,13,123\}$, $\{\emptyset,2,3,12\}$, $\{\emptyset,2,3,13\}$ all have nonzero sum.
- Every 4-flat piece contains a zero, since a 4-flat is not inside $\Lambda_2$, which justifies measuring increments from a zero.

## 2. The 60 pieces, recomputed

Notation: $\mu_\pm=\tfrac{-1\pm i}2$. "zero" is the sign pattern I found by solving real and imaginary parts, and "sums" lists $v$ at the flip sets $1,2,3,12,13,23,123$.

**Type I** ($W=\{000,100,010,110\}$):
- $S_1$ ($c=-\tfrac12$). Zeros $+++,\ +-+,\ ++-,\ ---$ on $000,100,010,110$.
  - 000: sums $-2,\,1-i,\,i,\,-1-i,\,-2+i,\,1,\,-1$.
  - 100: $-2i,-1+i,i,-1-i,-i,-1+2i,-1$.
  - 010: $-2,1+i,-i,-1+i,-2-i,1,-1$.
  - 110: $2i,-1-i,-i,-1+i,i,-1-2i,-1$.
  - Classes as in `37` on all four pieces, each with a unique zero.
- $S_2$ ($c=-\tfrac i2$). Zeros $+++,+-+,---,+\!+\!-$. Increments and classes $U\{3,13|23,123\}$ and $(1+i)U\{2,12\}$ agree on all four.
- $S_3$ ($c=\tfrac{1-i}2$). Zeros $+++,-+-,--+,++-$. $2U\{1,12\}$ and $(1+i)U\{3,13|23,123\}$ agree. The singletons ($2\pm2i$, $3-i$, $-1\mp3i$, $3+i$) have moduli $2\sqrt2,\sqrt{10}$.
- $S_4$ ($c=\tfrac{-1-i}2$).
  - 000: unique zero; $(1+i)U=\{3,13,23,123\}$ is the plane $z_3=1$ (γ).
  - 100: zeros $+--,-+-$, so $Z=\{\emptyset,12\}$.
  - 010: zeros $++-,---$, so $Z=\{\emptyset,12\}$.
  - 110: unique zero $+-+$.
  - In the (δ) rows: for the class $2U=\{1,2\}$, $F$ is the plane $z_3=1$ and $N\cap H^c=\{1,2\}$. For the class $(1+i)U=\{3,23,123\}$, $F=\{100,010,101\}$ spans $H=\{100,010,101,011\}$ and $N\cap H^c=\{3,123\}$. Both even.
- $S_5$ ($c=\tfrac{1-i}2$). Zeros: 000 $\{+++,--+\}$; 100 $+\!+\!-$; 010 $---$; 110 $\{+++,--+\}$. All classes and (γ)/(δ) reasons agree; in the (δ) rows $N\cap H^c=\{3,123\}$.
- $S_6$ ($c=\tfrac{-1-i}2$). Zeros $+++,+--,--+,---$, all unique. $2U\{1,12\}$ and $(1+i)U$ are $\{3,23,123\}$ on 000 and 100 and $\{3,13,123\}$ on 010 and 110, all (β).
- $S_7$ ($c=\tfrac{-1-i}2$). Zeros: 000 $\{+++,--+\}$; 100 $+--$; 010 $+--$; 110 $\{+++,--+\}$. Agrees (δ, γ, γ, δ).

**Type II** ($W=\{000,100,011,111\}$):
- $(\mu_+,\mu_+)$ ($c=-i$).
  - 000 and 011: unique zeros; $(1+i)U=\{2,3,12,13\}$ has sum $0$, so it is a plane (γ).
  - 100 and 111: $Z=\{\emptyset,23\}$.
  - (δ): the class $2U=\{1,123\}$ has $\mathcal A$ equal to the plane $\{000,011,100,111\}$, and $\lvert N\rvert=2$. For the class $(1+i)U=\{2,3,13\}$ resp. $\{2,3,12\}$, $N\cap H^c=\{2,3\}$.
- $(\mu_+,-\mu_+)$ ($c=-1$). $Z=\{\emptyset,23\}$ on 000 and 011, unique zeros on 100 and 111. Agrees.
- $(\mu_+,-\mu_-)$ ($c=-1-i$). Unique zeros $+++,+-+,+-+,+--$. $2U=\{1,23\}$ and $(1+i)U=\{2,3,12\}$ resp. $\{2,3,13\}$, all (β). Agrees.
- $U_1=(-\tfrac12,\tfrac i2)$ ($c=-\tfrac{1+i}2$). Unique zeros $+++,+--,+-+,++-$. $U=\{2,3,12\}/\{2,3,13\}$ (β) and $(1+i)U=\{23,123\}$ (α). Agrees.
- $(\mu_+,\mu_-)$ has $c=0$. Excluded, correctly.

**Type III** ($W$ = the even plane; pieces $000,110,101,011$ carry $(1,b,g),(i,ib,g),(i,b,ig),(1,ib,ig)$):
- $(-1,-1)$ ($c=1$).
  - 000: $Z=\{\emptyset,12,13\}$, $d=(-2,2,2)$. The sums are $-2,2,2,0,0,4,2$, so $2U$ is the odd plane (γ) and $4U=\{23\}$ (exceptional).
  - 110: $Z=\{\emptyset,12\}$, $d=(-2i,2i,2)$, $2\sqrt2$-pair $\{13,23\}$ (ratio $i$).
  - 101: $Z=\{\emptyset,13\}$, pair $\{12,23\}$.
  - 011: $Z=\{\emptyset,23\}$, pair $\{12,13\}$.
- $(-1,i)$ ($c=-i$).
  - 000: $Z=\{\emptyset,12\}$.
  - 110: $Z=\{\emptyset,12,23\}$, $d=(-2i,2i,-2i)$, sums $-2i,2i,-2i,0,-4i,0,-2i$, so $4U=\{13\}$ (exceptional).
  - 101: $Z=\{\emptyset,23\}$.
  - 011: $Z=\{\emptyset,13\}$.
- $(i,-i)$ ($c=-1$). $Z$ is $\{\emptyset,23\},\{\emptyset,13\},\{\emptyset,12\},\{\emptyset,12,23\}$ on $000,110,101,011$. $4U$ sits on 011 only.
- $(-1,1)$ ($c=-1$). $Z$ is $\{\emptyset,12,23\}$ on 000 ($4U=\{13\}$), then $\{\emptyset,12\},\{\emptyset,13\},\{\emptyset,23\}$.
- Throughout type III the $2U$ class is exactly the odd flip-sets. The $2\sqrt2$ pairs together with $Z$ form the even plane, so $F$ is the odd plane and $\lvert N\cap H^c\rvert=2$.

**Exceptional class.**
- In each type-III solution, $4U$ occurs on exactly one piece. The other three pieces take only the moduli $2$ and $2\sqrt2$.
- So $\lambda U=4U$ puts $E$ inside one 4-flat, contradicting $\dim\mathrm{aff}(E)=6$.
- Conjugation and the swap $b\leftrightarrow g$ act on the tables by conjugating values and permuting coordinates 2 and 3. Both preserve $U$-classes, zero sets and affine planes, so the 9 type-III solutions and the conjugate/swap images in I and II are covered.

**All 60 rows agree with `37` Lemma 3.2**: increments, zero sets, class lists, and the (α)–(δ)/exceptional reasons. I found no row where a listed class is incomplete. For each piece I checked every coincidence among the 7 nonzero sums.

**Consequence.** For every $\lambda$ and every piece, $\lvert E\cap P\rvert$ is even, except for $\lambda U=4U$ in type III, which the hull kills. So $\lvert E\rvert$ is even, contradicting 21. **`12` Thm 6.1 holds, with `37` §3.1 as its proof.** I did not re-derive the completeness of the solution list (Lemma 3.1). It was done twice before (`12`, `15` §§2 and 8). The zero system is homogeneous in $\lambda$, so it is unaffected by the gap.

## 3. `37` Prop 4.3 ($K_4\sqcup K_3$, $K_5\sqcup K_2$): **Correct**, one wording slip

**Framework.** Every point of a non-contained, non-free support lies in the union of the two proper intersections, so that support is **halved** (two complementary hyperplane cosets). So the list contained / 3F / 2F+1H / 1F+2H / 3H is exhaustive.
- 3F: pair regions are zeros (F4), and the triple region lies in $E$.
- 2F+1H: $\lvert t_3\rvert$ is 1 at zeros and $\lvert1-u\rvert\in\{\sqrt2,2\}$ at edges, so $C_3$ is all zeros or all edges. Then $\mathbf 1_E\equiv\sum\mathbf 1_{C_l}$ or $\mathbf 1_{C_1}+\mathbf 1_{C_2}$, of degree $\le3<5$. ✓
- 3H: the three halves are cosets of one $D$ (parallel halves). $\mathrm{aff}(E)=F$ forces $\dim D=3$. Each is a two-term 3-flat and even by Lemma 1.1; the sum is odd. ✓
- 1F+2H: $C_3\cap C_1=B_{13}$ because the triple intersection is empty. The free region contains a flat of dimension $d_3-1\ge e+1$. Supports have dimension $\ge2$, so $e\ge1$, which forces $e=1$ and $d_3=3$, and $\lvert E\rvert\le2+6=8$. ✓

**Contained case.** $C_b$ is maximal and $E\setminus C_b=C_c\setminus C_b\ne\emptyset$ by the hull. Cases [1]–[5] are exhaustive: $d_c=3$ meeting $C_b$ in $\le1$ point would put 7 edges in a 3-flat.
- (E): at a zero the moduli agree and the ratio lies in $U$. With one modulus the support is an affine half or a level set; with two, the ratio is $\sqrt2$ and the smaller set is a half. ✓
- (N): $\{4,8,12,16\}$ are the possible sizes. ✓

Per case:
- **[1]** The 5 points $K_3\cup\{ab,cd\}$ have a 4-dimensional hull. ✓
- **[2]** Values 7 units, 5 units, or 6 points with one of modulus 2. ✓
- **[3]** By the hull formula $v-c-[\mathrm{bip}]$, the only way to drop to dimension 4 is to remove two $K_3$ edges at a common vertex. $C_c=\{(e',0),(e'',0),(0,y),(e,y)\}$ is automatically a plane. ✓
- **[4]** The only 6-edge 3-flat is $\{0\}\times\mathrm{Even}(T^c)$, which gives 5 unit points. ✓
- **[5]** $C_b=\mathrm{Even}(T)\times W$ is forced. ✓
- **$K_5\sqcup K_2$ [3]:** removing $ab$ plus one $K_5$ edge is the only way to reach hull 4. The direction $(1,e)$ is not in $\{y=0\}$. ✓
- **$K_5\sqcup K_2$ [5]:** $K_5$ minus a $C_4$ is connected and non-bipartite on 5 vertices. With $ab$ the hull is 5-dimensional. ✓

**Wording slip, $K_4\sqcup K_3$ [5] with $e=0$.**
- The text says "5 or 7 unit points, or 6 points with one exceptional modulus".
- When $u_{ab}\ne1$ and $u_{cd}\ne1$, the support has 7 points with **two** exceptional values ($5$ units plus $1-u_{ab}$, $1-u_{cd}$). The same slip is in `15` §9.
- Still excluded. (E) allows only the moduli $\{\sqrt2m,2m\}$ with the smaller set an affine half (8 points of the 4-flat $C_b$), not 5. (N) needs 8 points of one modulus on $C_b\setminus C_a$.
- Fix: add "or 7 points of which 2 are non-units".

## 4. `37` Prop 4.5 ($W_5$ rigidity): **Correct**, one omitted sub-case

- **3F, 2F+1H.** An all-edge halved support is a line in $S$, so the degree is $\le3<4$. ✓
- **3H.** The halves are 2-flats (the hull forces $\dim D=2$), each with $\le3$ points of $S$. Every piece meeting $S$ has a zero, so both terms there have modulus $\tfrac12$ ($\rho=1$) or $\tfrac1{\sqrt2}$ ($\rho=\pm i$ on a line). Pieces share terms, so all moduli are equal.
  - $\tfrac1{\sqrt2}$: every piece meets $S$ in 0 or 2 points, so $\lvert S\rvert$ is even. ✓
  - $\tfrac12$: the second difference of $\rho_B=-(-1)^{\mathbf 1_{L_B}}$ is $(-1)^{\lvert L_B\rvert}$ and equals $\varepsilon_l\varepsilon_m$ (each term's plane-rule sign on $D$ is the same on both halves). The product over the three pieces is 1, so $\lvert S\rvert$ is even. ✓
- **1F+2H.** $e=1$ gives a free 2-flat in $S$. $e=0$ gives 4 points of $S$ in a plane, or 6 free points in a 3-flat. ✓
- **Contained.** The free part contains a flat of dimension $d_c-1$ inside $S$, which has no 2-flats, so $d_c\le2$. The sub-cases:
  - disjoint line: a 3-point function on a plane, then Lemma A.2, giving $\mathcal F_1$. A 3-flat is excluded (odd size), and nesting would need a point term. ✓
  - line meeting in a point: $A_b=\mathrm{aff}(S\setminus s)$. The support has 5 units, 3 points, or $(1,1,1,1-u)$. ✓
  - plane meeting in a point: $r\notin S$, $t_c(r)=\pm1$, a 3-point function, so $\mathcal F_2$ up to a diagonal Clifford. ✓
  - **plane meeting in a line** $\{r,r'\}$: the text says "5 unit points", which covers only $r,r'\notin S$. If $r\in S$ (then $r'\notin S$, since otherwise a 2-flat lies in $S$), the support is 3 points ($t_c(r)=1$) or 4 points $(1,1,1-u,\text{unit})$ with one non-unit. Both are excluded by (E)/(N) exactly as in the preceding sub-case.
  - Fix: add this sentence.
- **Moduli** $\{1,\tfrac12,\tfrac12\}$ in $\mathcal F_1$ and $\mathcal F_2$. ✓

## Verdict

- **`37` Lemma 3.2 (the fix to `12` Thm 6.1): Correct.**
  - I independently re-derived all 60 piece computations (zeros, increments, all subset sums, $U$-classes), the parity criterion, the four reasons (α)–(δ), and the single-piece exceptional class $4U$ in type III.
  - Every row matches, and every class is complete.
  - So $n_6=4$ is excluded for every scale $\lambda$. **This was the last unverified step. With it, $\chi(D^7_2)\ge5$ is verified by two independent readers on every step of the chain.**
- **`37` Prop 4.3: Correct.** Wording slip in $K_4\sqcup K_3$ [5], $e=0$ (also in `15` §9): a 7-point support can have two non-unit values. It is still excluded by (E)/(N).
- **`37` Prop 4.5: Correct.** One omitted sub-case: plane meeting $A_b$ in a line with $r\in S$. It gives 3 points, or 4 points with one non-unit, both excluded by (E)/(N).
- **No mathematical errors found.** The [check] marks on Lemma 3.2 and Props 4.3/4.5 can be removed once the two one-sentence fixes are added.
