# Referee report: S41566

Referee: independent agent (auto-S41569 referee round), 2026-12-02. Not the prover.

## Card and statement

[[S41566]] (reduction). If [[S41562]] (Euclidean prices, planar case), [[S41563]] (exact extension) and [[S41564]] (midpoint uniqueness) hold, then [[S41565]] holds with $S=\{A,B,C,M\}$, $A,B,C$ the vertices of a unit equilateral triangle, $M$ the midpoint of $AB$, and $\phi$ any spectral point on $S$ with $d_\phi(a,b)=\frac23\|a-b\|_2$.

## What I read

- Statements of [[S41561]], [[S41562]], [[S41563]], [[S41564]], [[S41565]], [[S41566]].
- `attacks/round64-spectral-point/01-liu-zhou-analysis.md`, Sections 1 and 4 (lines 1-60).
- `attacks/round65-exponent/liu-zhou-source-check.md` (whole file).
- The Liu-Zhou preprint `hexagon:2611.01073v1`, fetched from https://hexagonmath.org/pdf/2611.01073v1 on 2026-12-02 (5 pages): definition of spectral point and $V_j$ (p. 2), condition (1) and Claim 1 (p. 3), boxed [OAI26] statements and proof of Claim 1 with Figure 1 (p. 4).

The three OAI26 statements are taken as given, as instructed.

## Step-by-step check

1. **Points and hull.** $J=\{A,B,C,M\}$ is finite and noncollinear. $M$ lies on the side $AB$, so the convex hull is the triangle, perimeter $3$, $W(J)=\frac32$. [[S41562]] gives a spectral point $\phi$ on $J$ with $d_\phi=\frac23\|\cdot\|_2$. Correct.
2. **Distances.** Sides: $\frac23$. $\|M-A\|=\|M-B\|=\frac12$, so $d=\frac13$. $\|M-C\|=\frac{\sqrt3}2$ (height), so $d(M,C)=\frac23\cdot\frac{\sqrt3}2=\frac1{\sqrt3}\approx0.577$. Correct. In particular $\phi(E_{AB})=\phi(E_{BC})=\phi(E_{CA})=2^{2/3}$, the EPR bound of [[S41565]] with equality.
3. **Contradiction hypothesis.** Suppose $\phi(U)\le2^j$ for all $j\ge1$, $U\in V_j$. For $U\ne0$, $U$ restricts to the scalar tensor $1$ (apply a functional at each party that is nonzero on $U$ in turn), so $\phi(U)\ge1$ and $\log_2\phi(U)\ge0$ is defined.
4. **Formats in [[S41563]].** With $w_A=w_B=w_C=1$, $w_M=0$ the format is $\mathbb C^{2^h}\otimes\mathbb C^{2^h}\otimes\mathbb C^{2^h}\otimes\mathbb C^1$. This is $V_h$ of [[S41561]] up to the fixed isomorphism $(\mathbb C^2)^{\otimes h}\cong\mathbb C^{2^h}$ at each register, an invertible local map, under which $\phi$ is invariant. So the supremum ranges over $\log_2\phi(U)/h$ for nonzero $U\in V_h$, $h\ge1$, and is $\le1$ under step 3. The card's sentence "the tensors in the supremum are the nonzero elements of the spaces $V_h$" is right.
5. **Extension.** [[S41563]] gives $p\notin J$ and $\phi'$ on $J\cup\{p\}$ with $d'(p,A)+d'(p,B)+d'(p,C)\le1$. Old distances are kept: $E_{ab}$ for $a,b\in J$, read with a one-dimensional factor at $p$, is exactly $E_{ab}$ on $J\cup\{p\}$, and $\phi'$ agrees with $\phi$ on such tensors. Correct.
6. **Triangle inequality for $d'$.** $d_{\phi'}$ is a pseudometric for every spectral point (analysis file, Section 1, (P3): $E_{ac}$ is the restriction of $E_{ab}\otimes E_{bc}$ by $\sum_i\langle ii|$ at $b$; I rechecked this contraction). Applied to $\phi'$ on $J\cup\{p\}$: $x+y\ge\frac23$, $y+z\ge\frac23$, $z+x\ge\frac23$ for $x=d'(p,A)$, $y=d'(p,B)$, $z=d'(p,C)$.
7. **Tightness.** Summing, $2(x+y+z)\ge2$; with $x+y+z\le1$ this forces $x+y+z=1$ and each pairwise sum exactly $\frac23$ (three quantities each $\ge\frac23$ with total $2$). Solving, $x=y=z=\frac13$. Correct.
8. **Midpoint.** In $\phi'$: $d'(p,A)=d'(p,B)=\frac13$ and $d'(M,A)=d'(M,B)=\frac13$ (step 5), and $\frac12d'(A,B)=\frac13$. [[S41564]] applies to $\phi'$ on the finite set $J\cup\{p\}$ with $a=A$, $b=B$, $x=p$, $y=M$, giving $d'(p,M)=0$.
9. **Contradiction.** By the triangle inequality $|d'(p,C)-d'(M,C)|\le d'(p,M)=0$, so $\frac13=d'(p,C)=d'(M,C)=\frac1{\sqrt3}$, false. Hence some $j\ge1$ and $U\in V_j$ have $\phi(U)>2^j$; $U\ne0$ since $\phi(0)=0$.
10. **Conclusion matches [[S41565]].** $S=\{A,B,C,M\}\supseteq\{A,B,C\}$ is finite; $\phi$ (the original point on $S$, not $\phi'$) satisfies the EPR bound; $\Psi:=U\in V_j$ in the sense of [[S41561]] (qubit registers at $A,B,C$, one-dimensional at $M$); $\phi(\Psi)>2^j$. Every quantifier matches.
11. **"Any spectral point" clause.** Steps 3-10 use only $d_\phi=\frac23\|\cdot\|_2$ on $S$, so the conclusion holds for every such $\phi$; [[S41562]] supplies existence. The statement is correct in this stronger form.
12. **Source comparison.** The argument is the proof of Claim 1 on p. 4 of Liu-Zhou, step for step, with the same points, weights $(1,1,1,0)$ and Figure 1. The three boxed [OAI26] statements on p. 4 match the Statements of [[S41562]], [[S41563]], [[S41564]] (the card versions add only that $p$ is new and that old tensors are read with a one-dimensional factor at $p$, both explicit in the paper's wording).

## Issues

- Minor (bookkeeping). The card's front matter has `assumes: []` and `concludes: []` although it is a reduction; README asks reduction cards to name them. History says the hypotheses were discharged, so this may be deliberate; the coordinator may want `assumes: [S41562, S41563, S41564]`, `concludes: [S41565]`.
- Minor. The pseudometric property of $d_\phi$ is used for the extension $\phi'$ and comes from the Description of [[S41561]] / analysis Section 1 (P3), not from a card. It is elementary and correct (step 6).
- Minor. The positivity $\phi(U)\ge1$ for $U\ne0$, needed for $\log_2$ in the supremum, is not stated; it is immediate (step 3).

No essential issue.

Verdict: Correct
