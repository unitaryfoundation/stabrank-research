# Route 65: is $\chi(K_7\setminus e)$ equal to 4 or 5?

Pure reasoning; Read/Write/Edit only. Labels: **Proved** / **Sketch** / **Conjecture**. $G=K_7\setminus\{67\}$ (20 edges) on $V=V_{\rm even}(7)$, with slots $(x_6,x_7)$ as in `45`. Inputs: `45` Parts 2–4 (configurations I–VI, Lemmas 11.1/11.2) and `37` (the $K_7$ machinery, especially §3.1 and its Lemma 3.2 tables).

**Outcome: not decided.** New proved results:
- (1) the common-support case of configuration VI is closed for $r\in\{0,1,3\}$; $r=1$ was a Sketch in `45`;
- (2) for $r=2$, a reduction to a short explicit list of coset structures;
- (3) a Lemma A$^+$ exclusion: no term is a $-1$ eigenvector of $X_6X_7$;
- (4) one natural construction attempt, which fails for an explicit reason.

## 1. Common support (all four supports equal to $V$)

Write $v_P=c+\alpha_Ps+\beta_Pt+\gamma_Pw$ on the pieces $P$ cut out by the $i$-twists, as in `37` §3.1. Let $r$ be the rank of the twist characters.

**Lemma 1.1 ($|Z|=3$ forces equal coefficients; Proved).** If a piece has three zero patterns, then after sign normalisation $\alpha_P=\beta_P=\gamma_P=c$.

*Proof.* Normalise the zeros to $(+,-,-)$, $(-,+,-)$, $(-,-,+)$. Pairwise sums of the three equations give $\gamma=c$, $\beta=c$, $\alpha=c$. $\square$

**Theorem 1.2 ($r\le1$ and $r=3$ are impossible; Proved).**
- **$r=3$:** `37` Thm 3.1's $r=3$ argument (route 12 Thm 4.5). It needs only $d\ge6$ and a 0/1 target inside $\Lambda_2$.
- **$r=0$:** by the $r\le1$ piece analysis of `37` §3.1, $E=\emptyset$ or $E=\{q_2=a,q_3=b\}$. The level-set step on the 6-flat uses sizes $\ge16$: a 4-flat, or $\ge24>21$. The second option is excluded by `45` Cor 1.2. I rechecked its $K_7\setminus e$ case: $F_1\cup F_2=\{67\}$ forces $j_6\in L$, since $\lvert F_k\rvert-\deg_{F_k}(6)$ is even for both $k$.
- **$r=1$:** the two pieces are 5-flats. On each piece either $E\cap P=\emptyset$ ($\lvert Z\rvert\le2$, via Lemma 2.5 of `37`), or $\lvert Z\rvert=3$ and Lemma 1.1 gives $\alpha=\beta=\gamma=c$.
  - Crossing to the other piece multiplies at least one of $\alpha,\beta,\gamma$ by $\pm i$, while $c$ is fixed. So both pieces cannot have $\lvert Z\rvert=3$ (that would force $\pm i\alpha=\pm\alpha$).
  - Hence at most one piece carries edges, and $G$ lies in a 5-flat. But $\mathrm{aff}(G)=V$, since $G\supseteq K_6$ on $[5]\cup6$ together with the edges at 7. Contradiction.
  - This replaces `45`'s Sketch. $\square$

**Proposition 1.3 ($r=2$ reduction; Proved).** Suppose all four supports equal $V$ with $r=2$. The four pieces are the cosets of a 4-dimensional $W\le V$. Then every coset carries an **even and nonzero** number of $G$-edges, and $(W,6,7)$ is one of:

| class vector of $\sigma$ | 6,7 in class | $G$-coset counts |
|---|---|---|
| $(4,2,1,0)$ | the 4-class or the 2-class | $6,8,4,2$ |
| $(3,2,2,0)$ | the 3-class or a 2-class | $4,6,6,4$ |
| $(2,2,2,1)$ | a 2-class | $2,6,6,6$ |

*Proof.*
- Parity: the zero-system solutions and the per-piece class tables of `37` Lemma 3.2 are target-independent. Every class gives an even number of edges per piece, except the exceptional $4U$ class of type III. That class lives on one piece only, so it would put $G$ in a 4-flat. So each piece is even.
- Nonempty: an empty piece would put $G$ in a hyperplane.
- Counts: the $G$-count of a coset equals the $K_7$-count (`37` Lemma 3.7) minus $[67\in\text{coset}]$. All four are even iff exactly one $K_7$-count is odd and that coset contains $67$. Checking the seven rows of Lemma 3.7 leaves exactly the rows listed, with 6 and 7 in the same class. $\square$

**What finishes $r=2$ (not done).** For each zero-system solution and class, `37`'s tables give the exact form of $E\cap P$: a single quadric level set (reasons (γ) and type III), a union of two cells (δ), or a union of $\le3$ cells (α, β). Matching these forms against the explicit coset graphs above is a finite check. Examples of coset graphs:
- the star $K_{1,4}$ (4 points, not a 2-flat);
- $P_3$ (2 points);
- $C_4$ (a 2-flat).

I did not complete it.

## 2. A Lemma A$^+$ exclusion (Proved)

**Corollary 2.1.** In a 4-term decomposition of $\mathbf 1_G$ (terms in $V$), no term $s$ satisfies $X_6X_7s=-s$.

*Proof.*
- $\Pi_{+X_6X_7}$ kills such a term.
- By `45` Entry 6, $\Pi_{+X_6X_7}\mathbf 1_G\cong\lvert+\rangle\otimes\varphi_0$ with $\varphi_0=\tfrac12D^5_2\lvert0\rangle+W_5\lvert1\rangle$, and $\chi(\varphi_0)=4$ (lower bound route 1 Thm 2, upper bound `45` Thm 10.1).
- So the remaining 3 terms would decompose a rank-4 state. Contradiction. $\square$

(The other sign, $\Pi_{-X_6X_7}\mathbf 1_G=\tfrac12K_5\otimes\Phi^-$, has rank 2, so terms with $X_6X_7s=+s$ are not excluded this way. In slot language: every term that meets both slot $00$ and slot $11$, with direction $e_6+e_7$, carries the sign $+$.)

## 3. A construction attempt, and why it fails (Proved)

Use the frame $G\cong D^5_2\otimes\lvert+\rangle_6\lvert0\rangle_7+\sqrt2\,W_5\otimes\lvert0\rangle_6\lvert1\rangle_7$ (`45` Entry 12), where $x_7$ is the parity of $y$. Try the Entry 10 shape:
- $t_1=a\,u_1(q_6)$ and $t_2=-a(-1)^{e_2(y)+\lvert y\rvert}u_2(q_6)$ on the whole $(y,q_6)$ flat, with $u_1,u_2\in\{(1,1),(1,-1)\}$ on odd $y$ and $(1,1)$ on even $y$;
- then $a=1/(2\sqrt2)$ is forced by the even slice.

On the odd slice, the remainder for $t_3,t_4$ is in all four choices:
- a signed $\Xi_4$ $\tfrac1{\sqrt2}(\mathbf 1_S-\delta_\omega)$ on one $q_6$-slice;
- a 10- or 6-point quadric level set ($\{e_2=1\}$ or $\{e_2=0\}$ on $O_5$) on the other.

Each of $t_3,t_4$ has Pauli-related $q_6$-slices ($t(\cdot,1)=\kappa(-1)^{\rm aff}t(\cdot,0)$).
- The signed $\Xi_4$ needs $\{\tfrac12(-1)^R,\tfrac12(-1)^{R+e_2(y_{1..4})}\}$ with $R$ a pure quadratic, $R(e_i)=0$ and $R(1^4)=1$, i.e. an odd number of monomials.
- The level set needs slices $\propto1$ and $\propto(-1)^{e_2}$. This forces $R\in\{0,e_2(y_{1..4})\}$, which has an even number of monomials. Contradiction.

So the φ$_0$-gluing does not lift, in agreement with `45`'s conclusion that slot 11 cannot be paid.

## 4. What remains

- **IV$'$:** two slot-full terms plus $\{B,C\}$, $\{A,B\}$, $\{A,C\}$, $\{A,L_{00}\}$ or $\{A,P_{00}\}$, with trace dimension $k\le3$.
- **V:** $\{F,F,F,A\}$.
- **VI:** common support with $r=2$ (reduced to Prop 1.3's list), and non-common support.
- New constraint for all of them: Cor 2.1 (no $-X_6X_7$ eigenterm).
- **Suggested closing tool.** There are 15 tight $K_{3,4}$ hyperplanes $\{\lvert x_T\rvert\text{ odd}\}$, $T\subseteq[5]$ or $T=\{6,7,a\}$. `45` counted "20"; I count $10+5=15$, since $T=\{6,a,b\}$ gives $K_{3,4}$ minus the edge $67$.
  - Every term meets all 15, so the annihilator of each support avoids those 15 weight-3 classes; only the 20 classes $\{6,a,b\}$, $\{7,a,b\}$ are allowed. This is `37` Prop 2.3's argument with fewer forbidden classes, and it does not force dimension $\ge3$: e.g. $N=\langle x_6+x_a+x_b\rangle$-type annihilators survive.
  - Combining this with Lemma A$^+$ certificates for the other Bell directions ($X_aX_b$, $X_aX_6$), in the style of route 1 Thms 2–3, is the natural next step.

## Summary

- **Not decided:** $\chi(K_7\setminus e)\in\{4,5\}$, hence $\chi(D^7_2)\in\{5,6\}$ unchanged. No 4-term decomposition found; no proof of 5.
- **Proved (new):**
  - Common-support configuration VI is impossible for $r=0$ (rechecking `45` Cor 1.2), $r=1$ (Lemma 1.1: three zero patterns force $\alpha=\beta=\gamma=c$, incompatible with an $i$-twist across pieces; this closes `45`'s Sketch), and $r=3$.
  - For $r=2$: every coset of the twist subspace carries an even, nonzero number of edges, by the target-independent parity tables of `37` Lemma 3.2 plus the hull. This leaves only class vectors $(4,2,1,0)$, $(3,2,2,0)$, $(2,2,2,1)$ with 6 and 7 in the same class.
  - Cor 2.1: no term is a $-1$ eigenvector of $X_6X_7$ (from $\chi(\varphi_0)=4$).
  - The natural lift of `45`'s $\varphi_0$ decomposition fails: a signed $\Xi_4$ needs an odd number of quadratic monomials, a level set an even number.
- **Correction to `45`:** the number of tight $K_{3,4}$ hyperplanes is 15, not 20.
- **Open:** IV$'$ ($k\le3$), V, VI with $r=2$ (finite matching against Prop 1.3's coset graphs), and non-common-support VI.
- **Lean:** 5 (moderate-low), unchanged from `45`.

---

# Part 2: common-support VI with $r=2$ is impossible

## 5. Every piece carries a single quadric level set (Proved)

Setting: four terms, all with support $V$, $r=2$. The pieces are the four cosets $P$ of a 4-dimensional $W$. On each piece the allowed patterns are $\mathcal A_P=Z_P\cup N_P$:
- $Z_P$ are the zero patterns;
- $N_P$ are the patterns whose value lies in the global edge class $\lambda U$;
- every other cell is empty.

A point in an $N_P$-cell has $\lvert f\rvert=1$ with $f\in\{0,1\}$, so it is an edge; points in $Z_P$-cells are zeros.

**Lemma 5.1.** For every zero-system solution, every piece and every class **except** the exceptional $4U$ class of type III, there is a linear functional $\phi$ on the pattern space $\mathbb F_2^3$ (flip coordinates) with $\phi=0$ on $Z_P$ and $\phi=1$ on $N_P$. Consequently
$$E\cap P=\Big\{x\in P:\ \sum_{j:\phi_j=1}q_j(x)=\text{const}\Big\},$$
a single quadric level set of the 4-flat $P$.

*Proof.* Go through the rows of `37` Lemma 3.2 (flip sets relative to the piece's zero). The separating functionals, grouped by the shape of $\mathcal A_P$:
- Chains $\{\emptyset,3,23,123\}$ and $\{\emptyset,3,13,123\}$, i.e. classes $U$ of $S_1,S_2$ and $(1+i)U$ of $S_3,S_6$: $\phi=z_3$.
- $\{\emptyset,2,3,12\}$ and $\{\emptyset,2,3,13\}$ ($U_1$'s $U$, and $(1+i)U$ of $(\mu_+,-\mu_-)$): $\phi=z_2+z_3$.
- Planes (γ): $\{z_3=1\}$ in $S_4,S_5,S_7$ gives $\phi=z_3$. $\{z_2+z_3=1\}$ in type II gives $\phi=z_2+z_3$. The odd class of type III gives $\phi=z_1+z_2+z_3$.
- $Z=\{\emptyset,12\}$ with $N=\{1,2\}$: $\phi=z_1+z_2$. With $N=\{3,23,123\}$ or $\{3,13,123\}$: $\phi=z_3$. With the type-III pairs $\{13,23\}$: $\phi=z_3$.
- $Z=\{\emptyset,23\}$ (type II):
  - $N=\{1,123\}$: $\phi=z_1$;
  - $N=\{2,3,13\}$ or $\{2,3,12\}$: $\phi=z_2+z_3$;
  - the $\sqrt{10}$ singletons $\{12\}$ and $\{13\}$: $\phi=z_1$.
- $Z=\{\emptyset,13\}$ or $\{\emptyset,23\}$ in type III: the $2\sqrt2$ pairs are separated by the coordinate outside the zero's flip set. The $2U$ odd class uses parity.
- Two- and three-element $\mathcal A$ with $Z=\{\emptyset\}$:
  - $\{1\}$, $\{2,12\}$, $\{1,12\}$: $\phi=z_1$, $z_2$, $z_1$;
  - $\{1,2\}$: $\phi=z_1+z_2$;
  - $\{1,123\}$: $\phi=z_1$;
  - $\{1,23\}$: $\phi=z_1+z_2$;
  - $\{23,123\}$: $\phi=z_2$;
  - every singleton is trivially separable.
- Singletons with $Z=\{\emptyset,12\}$ ($\sqrt{10}$ classes $\{13\}$, $\{23\}$ of $S_5,S_7$): $\phi=z_3$.
- Type III pieces with three zeros and class $2U$: $\phi$ = parity.

The only non-separable configuration is $N=\{23\}$ against $Z=\{\emptyset,12,13\}$, i.e. the exceptional class: $f_1+f_2=f_1+f_3=0$ forces $f(011)=0$. Given separation, the cells with $\phi=1$ are exactly the edges, and $\phi(\text{pattern}(x))=\sum_{\phi_j=1}q_j(x)+\text{const}$. $\square$

(This also re-proves the per-piece evenness used in `37` §3.1 and Prop 1.3.)

## 6. Theorem: no common-support 4-term decomposition of $K_7\setminus e$ (Proved)

*Proof.*
- $r\ne0,1,3$ by Thm 1.2.
- Let $r=2$. The exceptional class would put all edges into a single 4-flat, which is impossible.
- Otherwise, by Lemma 5.1, each coset of $W$ meets $G$ in a quadric level set of a 4-flat. Such sets have sizes in $\{0,4,6,8,10,12,16\}$, with size 4 only for a 2-flat.
- By Prop 1.3 the coset counts are:
  - $(4,2,1,0)$: $6,8,4,2$. A coset with 2 edges is impossible.
  - $(2,2,2,1)$: $2,6,6,6$. The same.
  - $(3,2,2,0)$: $4,6,6,4$. The 4-edge coset through $0$ must be a 2-flat.
    - With 6,7 in the 3-class it is $\{6a,7a,bc,de\}$, with sum $e_{67}+e_{bcde}\ne0$.
    - With 6,7 in a 2-class it is $\{ab,ac,bc,de\}$, with sum $e_{de}\ne0$.
    - Neither is a flat.
- All cases fail. $\square$

So **configuration VI is now closed in the common-support case for every $r$.**

## 7. Lemma A$^+$ certificates for $X_aX_b$, $X_aX_6$

Not attempted, per the instruction to keep this bounded.

## Summary 2

- **Proved: common-support VI is impossible for $K_7\setminus e$ at every $r$** ($r=0,1,3$ in Part 1, $r=2$ here).
- The key new step is **Lemma 5.1**. In every zero-system solution, every non-exceptional edge class is separated from the zero patterns by a linear functional on the pattern space. So each piece's edge set is a single quadric level set of the 4-flat. Its size is then in $\{0,4,6,8,10,12,16\}$, and size 4 means a 2-flat.
- Against Prop 1.3's coset graphs this fails at once:
  - class vectors $(4,2,1,0)$ and $(2,2,2,1)$ have a 2-edge coset;
  - $(3,2,2,0)$ has a 4-edge coset that is not a 2-flat.
- Lemma 5.1 also gives a cleaner proof of the per-piece parity in `37` §3.1.
- **Still open for $\chi(K_7\setminus e)$:** IV$'$ ($k\le3$), V $\{F,F,F,A\}$, and non-common-support VI. The Lemma A$^+$ certificates were not attempted.
- $\chi(K_7\setminus e)\in\{4,5\}$ and $\chi(D^7_2)\in\{5,6\}$ unchanged. Stopping here as instructed.
