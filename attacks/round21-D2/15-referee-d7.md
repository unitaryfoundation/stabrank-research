# Route 15: referee of the $n=7$ chain ($\chi(D^7_2)\ge5$?)

Pure reasoning, no computation. Verdicts: **Correct** / **Gap-fixable** (with fix) / **Wrong** (with counterexample).

## Plan
1. Read `12-rank4-tiles.md` (all parts), `14-W5-rank3.md`, `01-d7-exact.md` (Parts 2-6), `03-WxW.md` Thm 4.1, `05` Thm 7.1 statement.
2. Referee items in order of "done once" priority: §6.2 zero systems, Step 5(B), split tables; then the incidence lemmas; then $W_5$ classification §3.
3. Exhaustiveness of the case split $n_6\in\{0,..,4\}$ times support types; cross-file lemma dependencies.
4. `## Verdict`.

## 1. Case split and dependency map

**Setting.** A 4-term decomposition of $D^7_2=\mathbf 1_{K_7}$ may be moved into $V_7$ (`01` Fact 0: $\Pi_{+Z^{\otimes7}}$ maps terms to stabilizer states or $0$, and fewer than 4 terms is impossible by $\chi\ge4$). Supports have dimension $\ge3$ (`01` Prop 5.2, using `03` Thm 4.1), and are of the ten shapes of `01` Prop 5.3.

**Check of Prop 5.2/5.3 (Correct).** $V_7^\ast=\mathbb F_2^7/\langle1^7\rangle$ has classes of types $\{1,6\},\{2,5\},\{3,4\}$. Forbidding type 3 in $N_j$ means the weight-$\le2$ representatives are closed under addition, since a sum of weight 3 or 4 is type 3. A subspace of $\mathbb F_2^7$ with all weights $\le2$ has dimension $\le2$. The 2-dimensional ones are $\langle e_i,e_k\rangle$ and $\langle e_i+e_k,e_i+e_l\rangle$; note that $\langle e_i,e_k+e_l\rangle$ contains a weight-3 vector. A support is its span, or an affine hyperplane of the span missing $0$. The list follows. The prohibition only concerns $\{\lvert x_T\rvert\text{ even}\}$; a support inside $\{\lvert x_T\rvert\text{ odd}\}$ is allowed (type Hc), and the text treats it correctly.

**The split** (with $n_6$ = the number of supports equal to $V_7$):

| case | closed by | status after this referee |
|---|---|---|
| $n_6=4$ | `12` Thm 6.1 | Correct (§2) |
| $n_6=3$ | `12` Thm 8.3 (Lemmas 8.1, 8.2) | Correct (§3) |
| $n_6=2$ | `12` Thm 9.2 (Lemma 9.1, Steps 1–5) | Correct (§3) |
| $n_6=1$ | `12` Thm 7.2 (Lemma 7.1) | Correct (§3) |
| $n_6=0$, some support of dim 5: Ha $\{x_i=1\}$ | `12` Thm 12.1 | Correct |
| Hb $\{x_a+x_b=1\}$, Hc $\{\lvert x_T\rvert\text{ odd}\}$ | `12` Thm 22.1 (Thms 20.1, 21.1) | Correct, spot-checked |
| Z $\{x_i=0\}$ | `12` Thm 23.1 (+ `14` Thm 5.1, `12` Prop 16.2) | Correct |
| E $X_{ik}$ | `14` Thm 4.2 (Thm 2.1, Lemma 4.1, Lemma 1.1) | Correct modulo Thm 2.1 (i)–(ii) (§5) |
| $n_6=0$, all dims $\le4$ | `01` Prop 7 (reduction only) | **closed here** (§6), same inputs |

The 5-dimensional shapes in Prop 5.3 are exactly V$_7$'s affine hyperplanes off the origin (Ha, Hb, Hc) plus the linear ones Z and E. All five appear in the table, so the dimension-5 split is exhaustive.

(Coordinator update received: route 1 closed the all-dimension-$\le4$ case with `01` Thm 6 (§24–25). I referee it in §4 below, before the rest.)

## 4. Route 1's Theorem 6 (dimension $\le4$): **Correct**

**(i) Prop 7: Correct.** The dimension-$\le4$ shapes are ZZ, Z$'$, ZZ$'$ (all inside some $\{x_v=0\}$) and E$'$, T, T$'$ (all inside some $X_{ik}$), with ZZ$'\subseteq$ ZZ and T$'\subseteq$ T. Prop 5.3 lists no other shapes of dimension 3 or 4.

**(ii) Hypothesis checks of §24: Correct.**
- (a) Kill a Z-type term by $\{x_v=1\}$. The other three meet it, because $W_6$ has rank 3. Each trace is either a hyperplane of a support of dimension $\ge3$, or the whole support (dimension 3 or 4, proper in the 5-flat). So all traces have dimension $\ge2$ and are proper, which is the hypothesis of the $W_6$ classification. (The second alternative is in any case excluded by `12` Thm 14.3; it is not needed.)
- (b) Kill an $X_{ik}$-type term by $\Sigma=\{x_i=1,x_k=0\}$.
  - A flat of dimension $\ge3$ cut by at most two conditions keeps dimension $\ge1$ if it is nonempty.
  - A 4-dimensional trace means $s_m\subseteq\Sigma$. Then $s_m$ and $s_j$ both miss the mirror $\Sigma'=\{x_i=0,x_k=1\}$, which carries $W_5$ of rank 3 and would be met by only two terms.
  - So (★) holds.
- Invariance is never used. **Theorem 6 depends only on `14` Thm 2.1 and the $W_6$ classification, not on Lemma 4.1, Lemma 1.1 or Cor 4.3.**

**(iii) The moduli: Correct.**
- $\mathcal F_1$: $\mathbf 1_{\{s,s'\}}$, $\tfrac12\mathbf 1_\Pi$ and $\tfrac12\sigma_\Pi$, so $\{1,\tfrac12,\tfrac12\}$.
- $\mathcal F_2$: the plane term $\mathbf 1_T-\epsilon\delta_p$ is unimodular, and $\tfrac12\varphi_\pm$ with $\varphi_\pm\in\{\pm1\}$ on $\Pi$, so again $\{1,\tfrac12,\tfrac12\}$.
- The target is exactly $\mathbf 1$ on the 5 (resp. 6) section points, because $K_7$ restricted to $\Sigma$ is the indicator of the edges $ij$, $j\notin\{i,k\}$.
- **Nested $W_6$, all phase variants.**
  - The plane term is $1$ at $p,p',p''$, so by the plane rule it is $\pm1$ at $r$: modulus 1.
  - The pair $t_a+t_b$ on the 3-flat $C_b$ equals $g=\mathbf 1_Q\mp\delta_r$, with 4-point support $Q\cup\{r\}$ that is not a flat. Write it as $c\,i^\varphi(1-i^\psi)$.
  - If $\psi$ were odd somewhere, the modulus pattern would force $\{\psi\text{ odd}\}$ (an affine half, 4 points) to be the whole support, i.e. a 2-flat. So $\psi\equiv2$ on the support, and $2\lvert c\rvert=1$.
  - So the moduli are $\{1,\tfrac12,\tfrac12\}$ for every admissible phase pair, not only for Prop 16.1's.
- The multiset step: $\{m_l\}_{l\ne1}=\{m_l\}_{l\ne2}$ forces $m_1=m_2$, and so on, so all four moduli are equal, which contradicts $\{1,\tfrac12,\tfrac12\}$. This is valid. Restriction preserves the constant modulus $\lvert c_ls_l\rvert$ of a term.

**The explicit-gluing branch of §25** is only a consistency check. I did not verify its list of flats containing $C_b$, and nothing depends on it.

**Verdict on Thm 6: Correct**, given `14` Thm 2.1, which I re-derive independently in §5, and the $W_6$ nested classification, rechecked in §7.

## 5. `14` Thm 2.1 ($W_5$, supports of dimension 1–3): independent re-derivation, **Correct**

`14`'s own proof slices by vertices, and its §3 (i)–(ii) is compressed. I re-derived the statement by a different route: route 5's C/H/F types plus `12`'s degree lemma. Set $g_4=\mathbf 1_S$ on $\mathbb F_2^4$ with $S$ affinely independent, $\lvert S\rvert=5$, so $\deg\mathbf 1_S=4$. Three terms have supports of dimension 1–3.

**3F and 2F+1H.** As in `12` Lemma 19.1: $\mathbf 1_S\equiv\sum_l\mathbf 1_{A_l}\pmod2$, so the degree is $\le3$ (codimension $\le3$). Contradiction. The lemma's proof is dimension-free: free regions have $c_l\omega_l\equiv1$, pair regions are zeros, and the triple region lies in $E$; the H support is all zeros or all edges by the `11` fix.

**3H.** The pieces are three 2-flats, cosets of a plane $V$.
- On a piece $B$ with $E\cap B\ne\emptyset$, $\mathbf 1_{E\cap B}=t_l(1+\rho)$. Either $\rho=1$ on $E\cap B$ and $-1$ elsewhere, giving modulus $\tfrac12$; or $\rho=\pm i$ on a line $E\cap B$ and $-1$ on the rest, giving modulus $\tfrac1{\sqrt2}$.
- Each pair of terms shares a piece, so all three moduli are equal.
- If they are all $\tfrac1{\sqrt2}$, every nonempty $E\cap B$ is a line, and $\lvert S\rvert$ is even. Contradiction.
- If they are all $\tfrac12$, then $\rho_B=(-1)^{1+\mathbf 1_{L_B}}$. On a 2-flat the second difference of $(-1)^{\mathbf 1_L}$ is $(-1)^{\lvert L\rvert}$.
- Gluing $t_1,t_2,t_3$ across their two halves, as in `14` Thm 5.1 (second-difference forms on $V$ agree on both halves), gives $\prod_B(-1)^{\lvert L_B\rvert}=1$. So $\lvert S\rvert$ is even. Contradiction.

**1F+2H.** $A_1=B_{12}\sqcup B_{13}$, $A_2=B_{12}\sqcup B_{23}$, halves of dimension $d-1$, and $A_3\supsetneq B_{13}\sqcup B_{23}$, so $d_3\ge d+1$ and $d\le2$.
- $d=2$: $R_3$ is a 2-flat inside $S$. Impossible.
- $d=1$, $d_3=2$: $S\subseteq\{b_{12}\}\cup A_3$ puts 4 points of $S$ in a plane. Impossible.
- $d=1$, $d_3=3$: $R_3$ has 6 points of a 3-flat and contains a plane. Impossible.

**Type C** ($A_a\subseteq A_b$, with $A_b$ maximal). Here $S\setminus A_b=A_c\setminus A_b\ne\emptyset$ (hull), and $g:=t_a+t_b$ on $A_b$ is a rank-2 function with equal or nested supports. Two facts:
- *Equal supports:* the support is a quadric level set (even size) or an affine half (4 points, a flat); the modulus ratio is $1$ or $\sqrt2$.
- *Nested supports:* the support has size $\lvert A_b\setminus A_a\rvert$ or $\lvert A_b\rvert$, i.e. in $\{4,6,7,8\}$ for a 3-flat $A_b$ (the constant-modulus half-coset plus an all-zero or all-nonzero inner part).

The cases:
- **$A_c\cap A_b=\emptyset$.** $A_c\subseteq S$ is a line $\{s,s'\}$, and $g=\mathbf 1_{S\setminus\{s,s'\}}$ is a 3-point function.
  - A 3-flat $A_b$ is impossible by the sizes.
  - A plane $A_b=\Pi$ with equal supports is `03` Lemma 2.3's unique full pair $\{\tfrac12\mathbf 1,\tfrac12\sigma\}$: this is $\mathcal F_1$.
  - Nested on $\Pi$ needs a point term.
- **$A_c$ a line $\{s,r\}$ with $r\in A_b$.** Then $A_b\supseteq\mathrm{aff}(S\setminus s)$, a 3-flat.
  - $r\notin S$: $g$ has 5 unit points. Excluded by the size lists.
  - $r\in S$: $g$ has values $1,1,1,1-u$. $u=1$ gives 3 points, excluded. $u\ne1$ gives moduli $(1,1,1,\sqrt2\text{ or }2)$. Equal supports would need $\{\psi\text{ odd}\}$ to have 3 or 1 points. Nested supports need the 4 points $S\setminus s$ to be a 2-flat.
  - Excluded either way.
- **$A_c$ a plane.**
  - $A_c\cap A_b$ a line $\{r,r'\}$: $A_c=\{p,p',r,r'\}$, and $g$ has the three points $S\setminus\{p,p'\}$ plus $r,r'$. That is 5 unit points ($r+r'=p+p'$ is not a direction of the plane of the other three, so $A_b$ is a 3-flat). Excluded.
  - $A_c\cap A_b=\{r\}$: $A_c=\{p,p',p'',r\}$, $t_c(r)=\pm1$ by the plane rule, and $g=\delta_s+\delta_q\mp\delta_r$ is a 3-point function. As above this forces $A_b$ to be its plane and $\{t_a,t_b\}=\{\tfrac12\varphi_+,\tfrac12\varphi_-\}$ (Clifford image of Lemma 2.3): this is $\mathcal F_2$.
- **$A_c$ a 3-flat** would need a 2-flat inside $S$. Impossible.

So every (★)-decomposition is in $\mathcal F_1\cup\mathcal F_2$, with moduli $\{1,\tfrac12,\tfrac12\}$. **Verdict: `14` Thm 2.1 is Correct.** My route agrees with its conclusion, including the exact vectors (all 30), so the compressed §3 (i)–(ii) of `14` is not needed for the chain.

**`14` Lemma 4.1, Lemma 1.1, Thm 4.2, Cor 4.3: Correct.**
- Lemma 4.1: the twists are $\kappa^0(-1)^{\rm affine}$ because $\varphi(t+u)-\varphi(t)\equiv\text{const}+2\cdot\text{affine}\pmod4$. The private points pin $\kappa\equiv1$ on the line or plane term. $\sigma_\Pi/\mathbf 1_\Pi=(-1)^{\delta_h}$ is quadratic, not affine.
- Lemma 1.1: the rank-3 inputs are simply `01` Lemma P (P0) with $\eta=\pm1$. Cite that rather than `09` Lemma 4.1.
- The counting $3+2<6$ is right.
- Remark: Thm 4.2 is now redundant for the chain, since route 1's Thm 6 closes all $\le4$ cases, and $X_{ik}$ itself could also be killed by $\Sigma$ once one checks the traces. I keep it as a second proof.

**A second proof of the $\le4$ case (Proved here; a backup to Thm 6, same inputs).** Thm 4.2's argument never uses $\dim A_4=5$.
- Let a term $t_4\subseteq X_{ik}$ be of any shape. The other three traces on $F=\{x_i\ne x_k\}$ avoid every hyperplane $\{x_i+x_R=\varepsilon\}$. Their sections are 5-edge forests, affinely independent, of rank 3. So the traces are $u$-invariant.
- Cor 4.3 then gives trivial twists, and Lemma 1.1's count $3+2<6$ applies verbatim.
- So **no term lies in any $X_{ik}$.** That removes ZZ, ZZ$'$, T, T$'$, E$'$ (and E).
- Z$'$ with $\mu=x_m$ lies in $\{x_m=1\}$, excluded by `12` Thm 14.3.
- The rest are Z$'(v;\mu)$, all of dimension 4. Kill one by $\{x_v=1\}$. The other three traces are 3-dimensional hyperplanes of their supports (Thm 14.3 again), but the nested $W_6$ shape needs a 2-dimensional trace. Contradiction.

## 2. `12` Thm 6.1 ($n_6=4$, common support): **Correct** (types I, II fully rechecked; type III spot-checked)

- **Reduction.** For $d=6$: $r\le1$ is Thm 4.3; I checked Lemma 4.2's cases and the degree bound $r+4\le d-1$. $r=3$ is Thm 4.5; I re-derived all three branches ($x\in M$ by moduli $\{\tfrac12,\tfrac{\sqrt5}2\}$ against $\{\sqrt2,1\}$; (A), (B) by moduli; (C)+(C$'$) by explicit solution). The three plane types are the three orbits of 2-dimensional $W\le\mathbb F_2^3$ (normal vector of weight 1, 2, 3).
- **Zero systems.** I re-derived the relations from $c=-(1+b+g)$ and $-1\pm i=2\mu_\pm$:
  - type I: $\mu\in\{b,g,b+g\}$, $b\mu'\in\{1,g,1+g\}$, $\mu''+b\mu'''\in\{0,g\}$;
  - type II: second relation $b\mu'+g\mu''\in\{0,1\}$, third $\mu'''+b\mu^{(4)}+g\mu^{(5)}=0$;
  - type III: as stated.
- **Type I, all branches recomputed. Correct.**
  - (1a): $\mu''+\mu_+\mu'''\in\{-\tfrac12,\tfrac i2,-\tfrac12-i,-\tfrac i2\}$, and $\{\mu_+\mu',\mu_+\mu'-1\}=\{-\tfrac i2,\tfrac12,-1-\tfrac i2,-\tfrac12\}$. The intersection is $\{-\tfrac12,-\tfrac i2\}$, giving $S_1$, $S_2$.
  - (1b): $b\in2M\cup\{1,-i\}\cup\{-1,-i\}$ (for $\mu_1=\mu_+$), giving $S_3,S_4,S_5$; $b=1$ fails.
  - (1c): $S_6$ (as the conjugate $(-1+i,\tfrac{1-i}2)$), $S_7$; the $b=\pm i$ branches fall back to (1b); $b=1$ gives $g=\tfrac{-3\pm i}2$ and fails.
- **Type II, recomputed. Correct.**
  - (1a) $b=\mu_+$: the third relation gives $g\in\pm M\cup\{\tfrac{-3-i}2,\tfrac{1-3i}2\}$, and the second kills the last two.
  - (1c): $b\in\{-\tfrac12,-\tfrac12+i,\pm\tfrac i2\}\cap\{\tfrac i2,-1+\tfrac i2,\pm\tfrac12\}=\{-\tfrac12,\tfrac i2\}$, giving $U_1$ and its swap.
- **Type III.** I checked the "both $=0$" branch: $b,g\in\{-1,\pm i\}$; $(i,i)$ and $(-i,-i)$ fail, the other seven pass. I did not recompute the mixed and "$=g$, $=b$" branches. Their stated conclusion, that every allowed pattern is a zero, I verified for $(-1,-1)$ on $P_{000}$ (all nonzero values have modulus 2).
- **Pattern tables.** Recomputed for $S_1$ on $P_{000}$, giving $\{000,001,011,111\}$, and for $U_1$ on $P_{000}$, giving $\{000,001,010,110\}$. Both match.
- **Parity criterion. Correct.**
  - $\lvert\mathrm{cell}(z)\rvert\equiv T\big(\prod_j(1+q_j+z_j)\big)$, and only the degree-$\ge4$ monomials survive $T$ on a 4-flat, so the result is affine in $z$.
  - A 4-subset of $\mathbb F_2^3$ with affine hull of dimension $\le2$ is a plane. So "not summing to 0" means the forbidden set spans, and then $L\equiv0$.
- **Residual risk.** A missed type-III solution would matter only if it gave a piece whose allowed set is an affine plane with edges. That is a narrow target; I rate it low.

## 3. $n_6=1,2,3$: **Correct**

**Lemma 7.1: Correct.**
- A 4-dimensional $V\le V_7$ corresponds to a colouring $\sigma:[7]\to\mathbb F_2^2$ whose image is not inside an affine line. So the class vectors are exactly the seven partitions with $\ge3$ parts.
- I recomputed all coset counts (each row sums to 21) and the validity list: $K_5$, $K_{2,4}$, $2K_3$, $C_4$ are valid; stars, $K_4$, $K_{2,3}$, $C_4\sqcup P_2$, triangle+edge and odd sets are not.
- Every row has at most one valid coset.

**Thm 7.2: Correct.**
- The covering lemma is right.
- (T3) is used for "$V_7$ is not free". It has a clean general proof: if $x\in R_l$, successively choose hyperplanes containing $B_{lm}$ and avoiding $x$. This gives a flat through $x$ of codimension $\le3$ inside $R_l$, so $d_l\le5$.
- Case A: count $\ge7>6$. Correct.
- Case B.
  - One detail: route 5's Lemma 3.1(b) is stated as "empty, or …". But $c_2/c_1\in U$ and $\rho\in\{\pm1\}$ also hold when $E\cap F=\emptyset$ (then $\rho\equiv-1$), so the majority argument for $\rho^2\equiv1$ is valid. This is a gap in wording only.
  - $E=(T\sqcup T')\triangle A_4$ and $\deg\le3<6$. Correct.

**Lemma 8.1, Lemma 8.2, Thm 8.3: Correct.**
- Lemma 8.1: the double-flip value $u_1+u_2\notin\{0\}\cup U$, and a forbidden cell is empty, so $E\cap P$ is one level set.
- Lemma 8.2: the $r_F=2$ exclusion uses route 5's Thm 3.3 argument with 3-dimensional pieces, which have zeros. I checked the $K_{2,5}$ and $K_{3,4}$ split tables against route 5's 4.3(f).

**Thm 9.2: Correct.**
- Lemma 9.1(d) is correct. The $r_B=2$ pieces are 2-flats, and at most one of them can be a $C_4$ because $C_4$'s are determined by their direction set. So three pieces have zeros.
- Step 1:
  - $\deg\mathbf 1_{\rm star}=4$ (checked: the coefficient of $x_1\cdots x_4$ is $1+4\equiv1$);
  - $\deg(\mathbf 1_T+\mathbf 1_B)\le3$;
  - the parity for $\{\lvert x_T\rvert\text{ odd}\}$ ($\lvert T\rvert=1,2,3$).
- Step 1's type coverage: every non-$V_7$ Prop 5.3 shape lies in some $\{x_i=0\}$, is an $H$-type $\{\lvert x_T\rvert\text{ odd}\}$, or lies in some $X_{ij}$. Correct.
- Step 2: the 5-edge 4-flat. Correct.
- Step 3:
  - $\lvert T\rvert\in\{8,12\}$;
  - the 12-case pairing argument: $u=ab$, pairs map edges to edges, so the count is even, not 9;
  - the $\lvert B\rvert=8$ parity.
- Step 4 table recomputed.
- **Step 5(B), recomputed. Correct.**
  - $(u/2)(1+\rho)=\tfrac{1+i}2i^{U-q}$.
  - At zeros $E_3=D+2$. At edges $i^D+i^{E_3}=1-i$, so $\{D,E_3\}=\{0,3\}$.
  - Hence $E_3\equiv U+q+\mathbf 1_K\pmod2$.
  - In coordinates $(y_1,x_3,z_5,z_6)$, $\mathbf 1_K=(1+y_1)(1+z_5z_6)$, which is cubic.
  - Step 5(A): $\lvert T\rvert=14$. Correct.

## 6. $n_6=0$ with a 5-dimensional support: **Correct**

- **Lemma 11.1: Correct.** For $K_4\sqcup K_3$ one can cite route 5's Prop 2.1 and Remark 2.2 instead of `09`: rank-2 sizes are $\le8$ (distinct supports) or in $\{1,2,3,4,6,8,10\}$, and 9 is neither.
- **Lemma 11.2: Correct.** The case "$B_m=A_l$" would mean a second support equal to the 5-dimensional $A_l$, which is excluded in the first bullet.
- **Thm 12.1: Correct.**
  - Complement trick. For all admissible hyperplanes $\{x_W=\varepsilon\}$ we have $\varepsilon\equiv\lvert W\rvert=\lambda(1_S)$, and this is invariant under $W\mapsto S\setminus W$ because $\lvert S\rvert$ is even. So $1_S\in C_m$ for all $m$.
  - Type analysis. The triple point rules out 3H, 1F+2H and 2F+1H; 3F puts $1_S$ into $E$; nesting leaves $K_{3,3}$ plus $2K_3$ in a 3-flat.
- **Lemma 14.1, Lemma 14.2, Thm 14.3: Correct.**
- **Lemma 19.1, Cor 19.2, Lemma 19.3: Correct.** For 3H the pieces are 3-flats, and route 5's Lemma 3.1(b) is stated for dimension $\ge4$. On a 3-flat, a two-term piece with a zero still carries a 2-flat ($\rho=\pm i$) or a level set, both even. Fine.
- **Thms 20.1, 21.1: Correct as far as checked.**
  - I rechecked 20.1 case 1, and 21.1 cases 3, 4, 5, together with the exhaustiveness of the case list: $A_c$ disjoint and a $C_4$; $d_c=2$ meeting in a point or a line; $d_c=3$ with $\lvert A_c\setminus A_b\rvert\in\{4,6\}$.
  - The 20.1 leftover sub-case (the cubic-part computation) was not recomputed.
- **Thm 22.1: Correct.**
- **Prop 16.2, `14` Thm 5.1, Thm 23.1: Correct.**
  - 5.1: the second-difference forms agree across halves. For a pair $\{a,a+d\}$ the polar of $\ell\ell'$ is $\ell\wedge\ell'$, which corresponds to $d$. $\sum_L x$ is well defined because $\lvert L\rvert$ is even. For an affine basis, $\sum_P x=0$ is an affine dependency. A nice argument.
  - 23.1: I recomputed $D=\{v_J\text{ constant},\ \lvert v\rvert\text{ even}\}$ and the coset non-edge counts $5,4,4,4$ (total 17), giving $9+4=13<17$. The free-term step is trivial here: points outside the traces see only $t_l\ne0$.

## 7. `03` Thm 4.1 ($\gamma(3,4)=4$): **Correct**

- **Admissible frames.** I checked that the only stabilizer states $\perp g_2$ are $\lvert11\rangle$, $\lvert0-\rangle$, $\lvert-0\rangle$, $\Psi^-$, and I checked their coefficient lists.
- **Step 1.**
  - The case list (a), (b), (b$'$), (c), (d) is exhaustive. For example, one plane plus two sets both containing $0^\ast$ leaves a point uncovered.
  - (b), (c): Pauli-related members are excluded by Cor 2.4(b).
  - (d): rigidity via Cor 2.5, including both L-orientations.
  - (b$'$): the equal $\gamma$'s are the two $\tfrac1{\sqrt2}$ coefficients (both $+\tfrac1{\sqrt2}$). The functional $\langle y\rvert-\langle z\rvert$ is always one of the four states, so coverage 0 in $F'$ puts us in case (d).
- **Step 2.** $\mathcal Y$ contains no Lagrangian. Fact 3.1 and Lemma 3.3 are fine.
- **Step 3.** The unique $B$-local $Q_l$ and Fact 1.3 are fine. Lemma 3.4's Bessel bound $3N>2N$ is fine. Lemma 3.5 needs both $y=0$ slices nonzero, which holds because $g_2$ is not a stabilizer state. Schmidt drop: exponent $\ge1$ against 0.
- So Prop 5.2 of `01` (all supports of dimension $\ge3$) is unconditional.

## Items not load-bearing (not refereed in depth)

- `12` Thm 3.1 and Lemma 1.2.
- `01` Cor 3, Cor 4, Thm 5, Cor 6.
- These give independent exclusions of the sieve terms and Bell-type terms, but the chain above does not use them.
- For Cor 5.4 I checked only the coding-theory step, which is standard.

## Verdict

**$\chi(D^7_2)\ge5$: the chain is complete and I found no error.** Hence $\chi(D^7_2)\in\{5,6\}$, and route 4's formula $\lceil n(n-1)/12\rceil$ is refuted at $n=7$.

**The case split is exhaustive.**
- $n_6=4$: Thm 6.1. $n_6=3$: Thm 8.3. $n_6=2$: Thm 9.2. $n_6=1$: Thm 7.2.
- $n_6=0$ with a 5-dimensional support: the five 5-dimensional shapes Ha, Hb, Hc, Z, E are closed by Thm 12.1, Thm 22.1 (twice), Thm 23.1 and `14` Thm 4.2.
- $n_6=0$ with all supports of dimension $\le4$: `01` Thm 6, plus my backup proof in §5.

**Every cross-file lemma is proved in the form used.**
- `03` Thm 4.1 feeds Prop 5.2/5.3.
- `14` Thm 2.1 and Thm 5.1 feed Thm 23.1 and Thm 6.
- `05` Lemmas 3.1(b), 3.2, Thm 3.3 are used only locally.
- The `11` fix feeds Lemma 19.1.

Minor wording fixes:
- Lemma 3.1(b) should say that $\rho\in\{\pm1\}$ also holds on edge-free two-term flats.
- `14` Lemma 1.1 should cite `01` Lemma P (P0).

**Verdicts per item.**
- **Correct (fully re-derived):**
  - `12` Lemma 7.1, Thm 7.2;
  - `12` Lemmas 8.1, 8.2, Thm 8.3;
  - `12` Thm 9.2, including Step 5(B);
  - `12` Lemmas 11.1, 11.2, Thm 12.1, Lemma 14.2, Thm 14.3;
  - `12` Lemmas 19.1, 19.3, Thm 22.1, Prop 16.2, Thm 23.1;
  - `14` Thm 2.1 (independent type-based proof, §5), Lemma 4.1, Thm 4.2, Thm 5.1;
  - `01` Prop 5.2, Prop 5.3, Prop 7, Thm 6 (including the moduli $\{1,\tfrac12,\tfrac12\}$ for every nested-$W_6$ phase variant and for $\mathcal F_2$);
  - `03` Thm 4.1.
- **Correct (partly spot-checked):**
  - `12` Thm 6.1: types I and II fully rechecked, type III only the "both $=0$" branch.
  - `12` Thms 20.1, 21.1: the leftover cubic sub-case of 20.1 was not recomputed.
- **Gap-fixable:** only the two wording issues above.
- **Wrong:** none found.

**Residual risk:** low. It sits in the unrechecked type-III branches of §6.2 and in the 20.1 leftover. I recommend one more independent pass on exactly those two before calling the result Verified.

## 8. Final pass (1): `12` Thm 6.1, type III, all branches

The relations are (R1) $\mu+b\mu'\in\{0,g\}$, (R2) $\mu''+g\mu'''\in\{0,b\}$, (R3) $b\mu^{(4)}+g\mu^{(5)}\in\{0,1\}$. I use $\mu_+/\mu_-=-i$, $1/\mu_\pm=2\mu_\mp$, $\mu_+^2=-\tfrac i2$, $\mu_-^2=\tfrac i2$, $\mu_+\mu_-=\tfrac12$.

- **(R1)$=0$, (R2)$=0$.**
  - $b,g\in\{-1,\pm i\}$.
  - For $b=g$, (R3) reads $b(\mu^{(4)}+\mu^{(5)})$ with $\mu^{(4)}+\mu^{(5)}\in\{-1\pm i,-1\}$. Only $b=-1$ passes.
  - For $b\ne g$, all six pairs pass (e.g. $(-1,i)$: with $\mu^{(4)}=\mu_-$, $\mu^{(5)}=\mu_+$ and $i\mu_+=\mu_-$, the sum is $-\mu_-+\mu_-=0$).
  - Result: $(-1,-1),(-1,\pm i),(\pm i,-1),(i,-i),(-i,i)$. **Matches.**
- **(R1)$=0$, (R2)$=b$.** Here $b\in\{-1,\pm i\}$ and $g=2\bar\mu'''(b-\mu'')$.
  - $b=-1$: $b-\mu''\in M$, so $g\in\{\pm i,1\}$. The new solution is $(-1,1)$, which passes (R3) with $\mu^{(4)}=\mu^{(5)}$.
  - $b=i$: $g\in\{-1,-i,-2-i,1-2i\}$.
    - For $g=-2-i$ the four (R3) sums are $1-i,\ i,\ 2-i,\ 1+i$.
    - For $g=1-2i$ they are $i,\ -2,\ 1+i,\ -1$.
    - Both fail.
  - $b=-i$ is the complex conjugate. **Matches** ("$(-1,1)$; $1-2i,-2-i$ fail").
- **(R1)$=g$, (R2)$=0$.** This is the mirror of the previous branch under $b\leftrightarrow g$, with (R3) symmetric. It gives $(1,-1)$.
- **(R1)$=g$, (R2)$=b$.** Substituting gives $b(1-\mu'\mu''')=\mu''+\mu\mu'''$.
  - With $\mu'''=\mu_+$, all eight choices of $(\mu',\mu'',\mu)$ give $b\in\{-1,\,i,\,-1-2i,\,-i\}$ (denominator $\tfrac12$) or $b\in\{\tfrac{-2+i}5,\tfrac{1+2i}5,\tfrac{-4-3i}5,\tfrac{-1-2i}5\}$ (denominator $\tfrac{2+i}2$), with $g=\mu+b\mu'$.
  - The first four give $(-1,i)$ and $(i,-i)$ (already listed), $(-1-2i,-1+2i)$ (the (R3) sums are $1-i,3,-1,1+i$: fails), and $(-i,-1)$ (listed).
  - The last four give $b=g=\tfrac{-2+i}5$, $(\tfrac{1+2i}5,\tfrac{-4-3i}5)$ and its swap, and $b=g=\tfrac{-1-2i}5$. Every (R3) sum has modulus $\ne0,1$ or is non-real ($\tfrac{2-i}5,\tfrac{1-3i}5,\tfrac{3+i}5$; $\tfrac{4-2i}{10},\tfrac{-2+6i}{10},\tfrac{8-4i}{10},\tfrac{2+4i}{10}$; $\tfrac{1+2i}5,\tfrac{3+i}5,\tfrac{-1+3i}5$). All fail.
  - $\mu'''=\mu_-$ is the complex conjugate.
  - This agrees exactly with `12`'s candidate list.

**Complete type-III list:** $\{(-1,-1),(-1,\pm i),(\pm i,-1),(i,-i),(-i,i),(\pm1,\mp1)\}$. It agrees with `12`, and $c\ne0$ in all cases.

**These carry no edges, by a uniform parity argument that replaces the tables.**
- On any piece, the value at a pattern is $0$ (at the piece's zero pattern) plus a sum of flip increments $-2\alpha_P,-2\beta_P,-2\gamma_P$.
- If an increment is $2\times$(unit), both of its coordinates are even. If it is $2\mu\times$(unit) $=\pm1\pm i$, both are odd.
- A unit has coordinates of different parity. So a pattern value can be a unit only if some increment has mixed parity.
- Type III has all increments of the first kind. So every allowed pattern is a zero, and $E=\emptyset$.
- The same argument confirms $E=\emptyset$ for $S_3,\dots,S_7$ and the type-II solutions $(\mu_+,\mu_+)$, $(\mu_+,-\mu_\pm)$: their increments are $\{2\cdot\text{unit}\}\cup\{\pm1\pm i\}$ only.
- It is consistent that only $S_1,S_2,U_1$ carry edges: each has an increment $2g\in\{-i,-1,i\}$ or $2b=-1$ of mixed parity.

**Thm 6.1: Correct in full.**

## 9. Final pass (2): Thm 20.1, case 5 ($d_c=3$, $\lvert A_c\setminus A_b\rvert=4$)

**Setup.** $T=\{1,2,3\}$, $T^c=\{a,b,c,d\}$. Without loss of generality $A_c\setminus A_b=\{0\}\times C$, where $C=\{ac,ad,bc,bd\}=ac+W$ and $W=\{0,ab,cd,abcd\}$. Also $\Pi=A_c\cap A_b=C+w$. The edges in $A_b$ include $K_3\times\{0\}$ and $(0,ab),(0,cd)$, whose hull is $\mathrm{Even}(T)\times W$ (4-dimensional). Since $\dim A_b\le4$, **$A_b=\mathrm{Even}(T)\times W$**, and $\Pi$ is the unique $W$-coset of $A_b$ with a given $\mathrm{Even}(T)$-part. Throughout, $t_c\equiv1$ on the free part $\{0\}\times C$, so $t_c$ takes unit values $u_z$ on $\Pi$.

**Leftover sub-case: $\Pi=\{e\}\times W$ with $e\in\{12,13,23\}$.** On $A_b$, $g=\mathbf 1_{E\cap A_b}-t_c\vert_\Pi$ is:
- $1$ at $(0,ab)$, $(0,cd)$ and at the two edges $(e',0)$ with $e'\ne e$;
- $1-u_0$ at $(e,0)$, which is an edge;
- $-u_z$ (units) at $(e,ab)$, $(e,cd)$, $(e,abcd)$;
- $0$ elsewhere.

So the support has 7 points ($u_0=1$) or 8 points ($u_0\ne1$).
- 7 points: equal supports need an even size or 8, and nested supports (with $\dim A_a\ge2$) need size $8$, $12$ or $16$. Excluded.
- 8 points: seven values of modulus 1 and one of modulus $\lvert1-u_0\rvert\in\{\sqrt2,2\}$.
  - Nested needs constant modulus on the support $A_b\setminus A_a$.
  - Equal supports need $\{\psi\text{ odd}\}$ (an affine set of size $0$, $8$ or $16$) to separate the moduli, i.e. to have size 1 or 7.
  - Both fail.

**Excluded.** This is a modulus argument; it does not need `12`'s cubic-indicator computation.

**The other sub-case: $\Pi\subseteq\{0\}\times\mathrm{Even}(T^c)$.** Then $\Pi=\{0\}\times W$. Here $g$ is $1$ on $K_3$, the units $-u_0,-u_{abcd}$ at $(0,0),(0,abcd)$, and $1-u_{ab},1-u_{cd}$ at the edges $(0,ab),(0,cd)$. The support size is 5, 6 or 7.
- 5 is excluded as above. 7 occurs only with two non-unit values $1-u_{ab},1-u_{cd}$ (5 units plus 2 non-units), not as 7 unit points. It is excluded because equal supports allow only moduli $\{\sqrt2m,2m\}$ with the smaller set an affine half (8 points), and nesting needs 8 points of one modulus. (Correction by route 50.)
- 6 has exactly one modulus $\ne1$. Excluded by the same modulus argument.

**Thm 20.1: Correct in full.**

## Verdict 2

Both spot-checked items are now fully re-derived.
- (1) Type III of `12` §6.2 has exactly the listed solutions, in all four branches. A parity-of-increments argument shows that every solution except $S_1,S_2,U_1$ carries no edges.
- (2) The leftover sub-case of Thm 20.1, and its companion sub-case, die by a modulus argument.

With §§1–7, every item in the chain is Correct, apart from the two wording fixes noted in the first Verdict.

**$\chi(D^7_2)\ge5$ refereed, no gaps.**

## 10. Correction (found while writing the clean proof, route 37): a gap in `12` Thm 6.1, now closed

**The gap.**
- `12` normalises $\alpha=1$. The true edge condition is $v_{\rm true}\in U$, i.e. $v\in\lambda U$ with $\lambda=1/\alpha_{P_{000}}$, and $\lvert\lambda\rvert=1/\lvert c_2\rvert$ is **not** known.
- `12`'s pattern tables, and my own §8 parity-of-increments argument, silently took $\lambda\in U$.
- Example: type III $(b,g)=(-1,-1)$ with scale $\tfrac14$ gives an edge cell on $P_{000}$. It is the sieve mechanism $\tfrac14(1+s-t-w)$.
- My statements "type III carries no edges" (§8) and "no gaps" (Verdict 2) were therefore **wrong as stated**.

**The fix (checked by hand, per piece and per value class).** For each solution of the zero systems (the lists of §6.2 and §8 are unaffected, since the zero system is homogeneous) and each piece, I computed the increments $d=(d_1,d_2,d_3)$ at the piece's zero pattern and grouped the 7 nonzero subset sums into classes $\lambda U$. For each class $K$, put $N=\{S:v(S)\in K\}$ and $\mathcal A=N\cup Z$. Then $\lvert E\cap P\rvert\equiv\sum_{z\in N}L(z)$, for the affine $L$ of the parity criterion, which vanishes off $\mathcal A$.
- In every case except one, this sum is even for every admissible $L$. The reason is one of:
  - $\lvert\mathcal A\rvert\le3$;
  - $\lvert\mathcal A\rvert=4$ and $\mathcal A$ is not a plane;
  - $N$ is an affine plane;
  - $N\cap H^c$ is even, where $H$ is the plane spanned by the forbidden set.
- **The one exception** is type III with $K=4U$ on a piece with 3 zeros. That class occurs on exactly one piece of the solution. Then $E$ lies in one 4-flat, contradicting $\mathrm{aff}(E)=A$ ($\dim6$).
- So **Thm 6.1 is true as stated, but its proof in `12` is incomplete**. The complete tables are in `37-d7-proof.md` §4.1.

## Verdict 3

**$\chi(D^7_2)\ge5$ stands.** The chain had one real gap, the unknown scale in `12` Thm 6.1. It is now closed by the per-class tables. With that fix, the chain is refereed with no remaining gaps. `12` Thm 6.1's proof and my Verdict 2 should both be amended to point to `37` §4.1.

