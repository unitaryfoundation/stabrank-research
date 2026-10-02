# Route 5 follow-up: rank-3 tiles with arbitrary weights

Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. References `§n`, `Lemma n.m` are to `05-rank3-tiles.md`; the referee report is `11-verify-rank3.md`.

Setting: $f=\sum_{l\le3}c_l\omega_l\mathbf 1_{A_l}$ with $\mathrm{supp}f=E\subseteq\Lambda_2$, values on $E$ arbitrary nonzero. $\sigma(3)=\max\lvert E\rvert$. The only change from the 0/1 case: a point is in $E$ iff $f\ne0$ there (no constraint $f=1$). Points off $\Lambda_2$ are still zeros.

## Plan
1. Audit every lemma of `05` for use of the values.
2. Rank 2 with weights ($\sigma(2)$).
3. Rank 3: which cases survive with the bound $16$, which degrade.
4. Q1: weighted $K_7$.

## 1. Audit

**Weight-free (Proved; the proofs in `05` never use $f=1$, only $f\ne0$ versus $f=0$):**
- Cor 1.2, 1.3, Lemma 1.1 (pure geometry).
- Lemma 3.1(a): one-term flats lie in $\Lambda_2$.
- Lemma 3.1(b), two-term flat $F$, $\dim F\ge4$. Zeros exist, so $c_m/c_l\in U$ up to normalisation and zeros are $\{\rho=\rho_0\}$. Then $\{\rho\ne\rho_0\}\supseteq\{\rho^2\ne\rho_0^2\}$, a hyperplane coset of dimension $\ge3$ inside $E\subseteq\Lambda_2$ unless empty. So $\rho=\pm\rho_0$ and $E\cap F=\{\rho=-\rho_0\}$ is a quadric level set (values $2c\,\omega_l$, not nec. $1$). Hence **$\dim F\ge5\Rightarrow E\cap F=\emptyset$** holds with weights.
- Lemma 3.2: free supports have $d_l\le4$. Only "$c_l\in U$" is lost.
- Theorem 3.3 (common support, $\le15$). The proof uses only "exactly one zero sign pattern per piece" and "$E\cap P$ = complement of the zero class". **Weight-free.**
- Lemma 4.1, 4.3, 5.2 (geometric parts), 6.3: geometric.
- Theorem 4.4 (type H, $\le16$). It uses only that $E\cap X$ is a quadric level set in a two-term $4$-flat, plus geometry. **Weight-free.**
- Prop 5.1 bullets "some C" ($\le10+6$), "all H" ($\le15$), "1F+2H" ($\le14$): geometric counts. **Weight-free.**

**Value-dependent:**
- Theorem 4.2, main case ($d=5$, $R_3\ne\emptyset$). It used $u=2c\omega_1\in U$ and "$u+\omega_3\ne1$", so that $T\cap B$ consists of zeros. With weights, points of $T\cap B$ may be edges, and one only gets $T\triangle A_3\subseteq E\subseteq T\cup A_3$.
- Prop 5.1 bullet "2F+1H": it used $c_1=c_2=1$, so that pair regions carry no edges.
- All of §6 (type 3F). It used $c_l=1$: pair regions are zeros and $K\subseteq E$. Lemma 6.1/6.2 also used the 0/1 rank-2 bound $8$ for distinct supports.

## 2. Rank 2 with weights

**Proposition 2.1. Proved.** $\sigma(2)=10$. With a common support the support is a quadric level set (so $\le10$, $=10$ only for $K_5$). With distinct supports $\lvert E\rvert\le9$.
*Proof.* Common support: Lemma 3.1(b) (weighted) if $\dim\mathrm{aff}(E)\ge4$, else $\le M(3)=6$. Distinct supports $A_1\ne A_2$, $B=A_1\cap A_2$:
- Nested: $A_2\setminus A_1\subseteq\Lambda_2$, so $\le6$.
- Disjoint: both lie in $\Lambda_2$, so $\le8$.
- If $B\subseteq\Lambda_2$ then both $A_i\subseteq\Lambda_2$, so $\le7$.
- Otherwise $d_i\le3$, $A_i\setminus B\subseteq\Lambda_2$, every non-edge of $A_i$ lies in $B$, and $\lvert E\rvert\le\lvert A_1\setminus B\rvert+\lvert A_2\setminus B\rvert+\lvert B\cap\Lambda_2\rvert$.
  - $d_1=d_2=3$. $\lvert B\rvert=1$ gives $7$ edges in a $3$-flat (impossible). $\lvert B\rvert=2$ forces $B$ to be the common non-edge pair, so $A_1=A_2$ (Prop 2.1 of `05`). $\lvert B\rvert=4$: $B$ contains the $\ge2$ non-edges of each $A_i$, so $\lvert B\cap\Lambda_2\rvert\le2$ and $\lvert E\rvert\le4+4+2=10$. Equality needs both $A_i$ to be $K_4$/$K_{2,3}$-hulls, with $B\supseteq N_1$ and $B+w=A_2\setminus B$ a $4$-cycle not in $A_1$.
    - $K_4$-hull on $P$: $B=\{0,1_P,e,1_P+e\}$, and $w,w+e,w+1_P+e$ of weight $2$ force $w$ to be an edge inside $P$, so $B+w\subseteq A_1$.
    - $K_{2,3}$-hull $(\{x,y\},\{a,b,c\})$: $B=\{xabc,yabc,xa,ya\}$ up to symmetry. $w+xa$ and $w+xabc$ are edges differing by $bc$, so $w=xaby$ ($z=y$ is forced by $w+ya\in\Lambda_2$), and $B+w=\{xb,xc,yb,yc\}\subseteq A_1$.

    Both cases contradict $A_1\cap A_2=B$, so $\le9$.
  - $d_1=3$, $d_2\le2$: $\lvert B\rvert\ge2$ and $B$ contains the non-edges of $A_1$, so $\le6+2=8$.
  - $d_i\le2$: $\le7$. $\square$

## 3. Rank 3 with weights: what survives

**Proposition 3.1. Proved.** Let $f$ have $3$ terms and support $E\subseteq\Lambda_2$.
(a) If the supports have a common flat: $\lvert E\rvert\le15$ (Thm 3.3, weight-free).
(b) If some support has dimension $\ge5$: $\lvert E\rvert\le20$; and $\le16$ unless we are in type C, $d=5$, $R_3\ne\emptyset$.
(c) If all supports have dimension $\le4$ and some term is not free: $\lvert E\rvert\le20$; and $\le16$ unless the configuration is "2 free + 1 of type H".
(d) Three free terms: $\lvert E\rvert\le\sum_l\lvert A_l\cap\Lambda_2\rvert\le30$, and $\le18$ if two supports are disjoint.
Hence $16\le\sigma(3)\le30$.
*Proof.*
(b) Type H: Thm 4.4 is weight-free. Type C, all sub-cases except the main one are weight-free ($\le15$, $\le4$, $\le6$). In the main case ($A_1=A_2=A$, $\dim A=5$, $B=A\cap A_3$, $R_3\ne\emptyset$, $d_3\le3$) we have $E\setminus A=R_3$ with $\lvert R_3\rvert\le M(3)=6$ and $\lvert E\cap A\rvert\le M(5)=15$, so $\lvert E\rvert\le21$. Equality needs $A=\mathrm{Even}(S)$, $\lvert S\rvert=6$ (Lemma 4.3(d)), and $A_3\setminus B$ six edges, so $A_3$ is a $K_4$/$K_{2,3}$-hull with $B$ its non-edge pair. Then $B\subseteq\mathrm{Even}(S)$ puts its vertex set in $S$ and its edges in $A$ (the $(8,2)$ step of Thm 4.2, which is geometric). So $\le20$.
(c) Prop 5.1: the C, all-H and 1F+2H bullets are geometric. For 2F+1H, $A_3=B_{13}\sqcup B_{23}\subseteq A_1\cup A_2$ gives $E\subseteq A_1\cup A_2$, so $\le10+10$.
(d) The separation of Lemma 6.1 with the weighted bound $9$ of Prop 2.1 gives $\le9+9$ (the two surviving supports on each side are distinct because the terms are free). $\square$

Weighted 3F with pairwise-intersecting supports, and the two "$\le20$" configurations, are the open cases for $\sigma(3)\le16$. What fails there: pair overlaps can now carry edges, and the $K_6$-sieve junk point $1_S$ is no longer forced to cancel exactly.

**Sanity checks.** Both natural weighted extensions of the record tile fail.
- A third term meeting $\mathrm{Even}(S)$ in more than $\{1_S\}$: Lemma 4.1 still forces $\lvert B\rvert\le2$ with an edge direction, and $1_S+e$ has weight $4$, a zero of the sieve that a third term cannot touch. So the tile stays at $16$.
- A $K_5$-hull $\beta$-support with $\lvert K\rvert=1$: the weighted neighbours still have $d\le3$ and no $4$-cycle parallel to $P,P'$, so the total is $\le10+3+3$.

I found no weighted configuration with $>16$ edges.

**Conjecture 3.2.** $\sigma(3)=16$.

## 4. Q1: weighted $K_7$ has rank $\ge4$

**Theorem 4.1. Proved.** If $\psi=\sum_{i<j\le7}\beta_{ij}\delta_{e_i+e_j}$ with all $21$ weights nonzero, then $\chi(\psi)\ge4$. Consequently every $\psi=\sum_{\lvert x\rvert=2}\beta_x\delta_x$ on $n\ge7$ qubits with all $\beta_x\ne0$ has $\chi\ge4$ (restrict to $x_8=\dots=x_n=0$).
*Proof.* Suppose $\psi=\sum_{l\le3}c_ls_l$. Rank $\le2$ is excluded by $\sigma(2)=10<21$. By Prop 3.1(a)–(c) every configuration other than type 3F has $\le20<21$ edges. So all three terms are free, and $d_l\le4$ (Lemma 3.2).

*Every support meets every vertex hyperplane.* For $p\in[7]$, restricting to $F_p=\{x_p=1\}$ gives $e_p\otimes\sum_{q\ne p}\beta_{pq}\delta_{e_q}$, a weighted $W_6$ with six nonzero weights, which has rank $\ge\lceil6/2\rceil=3$ (radius-2-ball bound, round 4-D R3, the $n'$ term). So all three $A_l$ meet $F_p$, i.e. for every $p$ some point of $A_l$ has $x_p=1$.

*Hence each support carries $\le7$ edges.* Let $H_l=A_l\cap\Lambda_2$ and $e_l=\lvert H_l\rvert$. If $e_l\ge7$ then $\dim\mathrm{aff}(H_l)\ge4$ (a $3$-flat has $\le6$), so $A_l=\mathrm{aff}(H_l)$. Every point of $A_l$ is then a sum of an odd number of edges of $H_l$, so has support in $V(H_l)$, and the previous paragraph forces $V(H_l)=[7]$. By Lemma 1.1, a graph on $7$ vertices with hull dimension $4$ either has a non-bipartite component and $c=3$ (component sizes $3,2,2$, $\le5$ edges), or is bipartite with $c=2$ (sizes $5,2$: $\le\lvert K_{2,3}\rvert+1=7$; sizes $4,3$: $\le6$). So $e_l\le7$, with equality only for $H_l=K_{2,3}\sqcup K_2$.

*Counting.* The $21$ edges are covered by $\bigcup_lH_l$, so $\sum_le_l\ge21$. Hence $e_l=7$ for all $l$ and the $H_l$ are pairwise disjoint. Then no edge lies in two supports, so $R_l=H_l$ exactly, and the $16-7=9$ non-edges of $A_l$ make up $B_{lm}\cup B_{ln}$ exactly. Two proper subflats of a $4$-flat covering $9$ points must include a $3$-flat $S$ (two sets of size $\le4$ cover $\le8$). Then $R_l\subseteq A_l\setminus S$, a $3$-flat, which would contain $7$ edges. Contradiction with Cor 1.3. $\square$

*Remarks.*
- The argument uses the weights only through "nonzero". So it also proves Cor 7.2 of `05` a second way, and it covers every $\{\pm1,\pm i\}$-weighting (every two-graph of route 6, §2).
- The vertex-hyperplane step is the new ingredient. For a general weighted graph it gives: every support of a rank-$3$ decomposition meets $F_p$ for every vertex $p$ of degree $\ge5$.

So **no weighted $K_7$ of rank $3$ exists; route 2's weighted induction can start from $\chi\ge4$ at $n=7$.** The general value of $\sigma(3)$ remains open between $16$ and $30$. The gap is exactly the weighted type 3F with pairwise-intersecting supports, plus two configurations bounded by $20$.

## Summary

- **Q1, Proved (Thm 4.1): there is no weighted $K_7$ of rank $3$.** Every $\psi=\sum_{\lvert x\rvert=2}\beta_x\delta_x$ with all $\beta_x\ne0$ on $n\ge7$ qubits has $\chi\ge4$.
  - The proof reuses the weight-free parts of the rank-$3$ theorem, and every non-3F configuration has $\le20$ edges.
  - It adds one new step: each support must meet every vertex hyperplane $\{x_p=1\}$, since the star at $p$ is a weighted $W_6$ of rank $3$. So a $\le4$-dimensional support carries $\le7$ edges ($K_{2,3}\sqcup K_2$), and $3\cdot7=21$ forces a $3$-flat with $7$ edges.
- **Audit (Proved).** Most of `05` is weight-free:
  - Lemma 3.1(b): two-term flats of dimension $\ge5$ carry nothing.
  - Lemma 3.2: free supports have $d\le4$.
  - Thm 3.3: common support gives $\le15$.
  - Thm 4.4: type H gives $\le16$.
  - Prop 5.1: the C, all-H and 1F+2H bullets.

  Value-dependent: Thm 4.2's identity $E=T\triangle A_3$, the 2F+1H bullet, and all of §6 (they use $c_l=1$).
- **$\sigma(2)=10$ (Proved, Prop 2.1).** With distinct supports the weighted bound is $\le9$ (versus $8$ for 0/1 weights).
- **$\sigma(3)$: $16\le\sigma(3)\le30$ (Proved).**
  - $\le20$ in every configuration except weighted three-free-terms with pairwise-intersecting supports (Prop 3.1).
  - $\le18$ for three free terms when two supports are disjoint.
  - Conjecture $\sigma(3)=16$: every weighted extension I tried stays at $16$.
- **Next step.** Close weighted 3F. The ingredients are the weighted averaging lemma (with per-hyperplane bound $9$ it gives at most one support with $\ge8$ free edges) and a treatment of edges in pair overlaps. For route 2's induction, Thm 4.1 may already be enough. Its vertex-hyperplane idea extends to any weighted graph with minimum degree $\ge5$.
