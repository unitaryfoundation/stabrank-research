# Route 08: the qutrit pure/mixed $K_5$ lead, decided by hand (partly)

Started 2026-09-19. Pure hand work, no computation (brief `00-brief.md`).

**Plan.** Round 18 route 09, Prop 5.1: a decomposition of $K_5\cong\Phi_4$ with $p$ terms mixed on the glued qutrit $y_1$ and $q$ terms pure on it (of the form $\ket c_{y_1}\otimes k'$) gives the pattern $\{3^p,4^q\}$, which wins iff $p+q/\sqrt3<3^{3/2}$. At rank 6 the candidate shapes are $(4,2),(3,3),(2,4)$. Steps:
1. Write the 3 optimal decompositions of a $\Phi_3$-fibre explicitly (the round-16 data are binary files, so find them by hand).
2. Rigidity of tight fibres: which fibre components can a mixed term have?
3. Kill shapes one by one with a block/flattening argument.

## Entry 1 (2026-09-19): notation and the explicit decompositions of $\Phi_3$

Everything lives in the $K_5$ picture: $K_5=\Pi_0T_3^{\otimes5}$ on qutrits $y_1,\dots,y_5$ (support $\sum y\equiv0$, amplitude $\xi^{\lvert y\rvert}\in\{1,\omega,\omega^2\}$). It is $S_5$-symmetric, so "pure on $y_1$" can be read on any qutrit.

**2-qutrit slices.** $A_a:=\Pi_a T_3^{\otimes2}\,\xi^{-a}$, i.e. $A_a=\sum_{x_i+x_j\equiv a}\omega^{[x_i+x_j\ge3]}\ket{x_ix_j}$. Each is a stabilizer state on a 3-point line. In the coordinate $x_i$ along the line its phase is $\omega^{g_a(x_i)}$ with
- $a=0$: points $(0,0),(1,2),(2,1)$, phases $\omega^{0,1,1}$, $g_0=x^2$;
- $a=1$: points $(0,1),(1,0),(2,2)$, phases $\omega^{0,0,1}$, $g_1=2x^2+x$;
- $a=2$: points $(0,2),(1,1),(2,0)$, all phases $1$, $g_2=0$.

Define the **type** $\kappa(A_a)=1+a\in\mathbb F_3$ (the $x^2$-coefficient). $X^v$ translates the line and $Z^u$ adds a linear term, so **the type is a Pauli invariant** of a 3-point line state, and the $A_a$ are pairwise not Pauli-related (Proved; this is route 09's hand check, made uniform).

**Fibres.** The $y_1$-fibre of $K_5$ is $\ket c\otimes F_c$ with $F_c=\sum_{y'\,:\,\sum y'\equiv-c}\xi^{c+\lvert y'\rvert}\ket{y'}$ on $y_2..y_5$ (a slice of $T_3^{\otimes4}$, $\cong\Phi_3$). For each pairing $\pi=\{ij\vert kl\}$ of $\{2,3,4,5\}$, splitting $T_3^{\otimes4}=T_3^{\otimes2}\otimes T_3^{\otimes2}$ gives
$$F_c=\sum_{a+b\equiv-c}\epsilon_{ab}\,A_a(ij)\otimes A_b(kl),\qquad \epsilon_{ab}\in\mu_3 .$$
Three product terms. **The three pairings give three distinct rank-3 decompositions of $F_c$** (the term supports $\{x_i+x_j\equiv a,\ x_k+x_l\equiv b\}$ differ between pairings). Round 16 (`phi_small.py`, exhaustive) says $\Phi_3$ has exactly 3 optimal decompositions. **So the optimal decompositions of every fibre are exactly the pairing decompositions** (Proved, given that computer fact; call it (R16)).

**Blocks.** For a pairing $\pi$ and a fibre $c$, the *blocks* are the 9-point planes $B_{\alpha}=\{x_i+x_j\equiv\alpha,\ x_k+x_l\equiv\beta\}$ with $\alpha+\beta\equiv-c$. Each block is a product of two lines, and $F_c\vert_{B_\alpha}=\epsilon\,A_\alpha\otimes A_\beta$ has type $(1+\alpha,1+\beta)$.

**Flattening fact (Proved).** View a vector on a block as a $3\times3$ matrix (line $ij$ by line $kl$). A stabilizer state restricted to a block has matrix rank 1 or 3, never 2. Its support in the block is a point, an axis line, a diagonal line or the whole plane, and a full plane has rank 3 exactly when there is an $x_ix_k$ cross term.

## Entry 2 (2026-09-19): tight-fibre rigidity, and $(2,4)$ is dead

Let $K_5=\sum_{i\le p}\lambda_im_i+\sum_{j\le q}\rho_jk_j$. Here $m_i$ is mixed on $y_1$ and $k_j=\ket{c_j}\otimes k_j'$ is pure; $q_c$ counts the $j$ with $c_j=c$.

A mixed stabilizer state has affine support whose projection to $y_1$ is all of $\mathbb F_3$. So $m_i=\sum_c\ket c\otimes m_{i,c}$ with **every** $m_{i,c}\neq0$ and $m_{i,c'}=\nu\,Q_i^{\,c'-c}m_{i,c}$ for a Pauli $Q_i$ on $y_2..y_5$ and a scalar $\nu$ (this is the standard mixed form). The fibre-$c$ identity reads
$$F_c=\sum_i\lambda_im_{i,c}+\sum_{c_j=c}\rho_jk_j' .\qquad(\ast)$$
Call fibre $c$ **tight** if $p+q_c=3$. By $\chi(\Phi_3)=3$, $(\ast)$ is then an optimal decomposition: all coefficients are nonzero, and by (R16) the rays are the three terms of one pairing decomposition.

**Lemma 2.1 (a mixed term is rigid in at most one fibre, Proved given R16).** No mixed term has its components in the optimal decompositions of two different fibres $c\ne c'$.

*Proof.* Suppose $m_{i,c}\propto A_a(ij)\otimes A_b(kl)$ with $a+b\equiv-c$, and $m_{i,c'}\propto A_{a'}(i'j')\otimes A_{b'}(k'l')$ with $a'+b'\equiv-c'$. Also $m_{i,c'}\propto Q m_{i,c}$ with $Q$ a Pauli. A Pauli translates supports, so the support of $Qm_{i,c}$ is again a product of an $ij$-line and a $kl$-line. Hence the pairing is the same, $\pi'=\pi$. Then $Q=Q_{ij}\otimes Q_{kl}$ gives $Q_{ij}A_a\propto A_{a'}$ and $Q_{kl}A_b\propto A_{b'}$. By Pauli invariance of the type, $a'=a$ and $b'=b$, so $-c\equiv a+b\equiv-c'$. $\square$

**Corollary 2.2 (Proved given R16).** At most one fibre is tight whenever $p\ge1$: all $p$ mixed terms appear in every tight fibre's optimal decomposition.

**Kill of $(2,4)$.** The fibre bound $p+q_c\ge3$ forces $q_c\ge1$ for every $c$, so $(q_c)$ is a permutation of $(2,1,1)$. The two fibres with $q_c=1$ are both tight, which Cor 2.2 forbids. **$(2,4)$ is impossible (Proved given R16).** This removes the best target, $\alpha\approx0.451$.

At rank 7 the same argument kills $(2,5)$ with $(q_c)=(3,1,1)$. The case $(2,5)$ with $(2,2,1)$, which would give weight $4.89$ and $\alpha\approx0.49$, is not killed by it.

## Entry 3 (2026-09-19): three mixed terms in a tight fibre force two pure terms in each other fibre

**Proposition 3.1 (Proved given R16).** Let $p=3$ and let fibre $c_0$ be tight ($q_{c_0}=0$). Then $q_c\ge2$ for both $c\ne c_0$.

*Proof.* Tightness and (R16) give a pairing $\pi=\{ij\vert kl\}$ with $m_{i,c_0}\propto A_{a_i}(ij)\otimes A_{b_i}(kl)$, $a_i+b_i\equiv-c_0$. The $a_i$ run over all of $\mathbb F_3$. Take $c\ne c_0$. Then:
- $q_c=0$ contradicts Cor 2.2.
- Suppose $q_c=1$, with pure term $k:=k'_j$.
- Each $m_{i,c}\propto Q_i^{c-c_0}m_{i,c_0}$ is a product over $\pi$ of an $ij$-line state and a $kl$-line state, of type $(1+a_i,1+b_i)$. So it lies in exactly one block $B_\alpha$ of fibre $c$.
- Its type is never that of $F_c\vert_{B_\alpha}$, namely $(1+\alpha,1+\beta)$, because $a_i+b_i\equiv-c_0\not\equiv-c\equiv\alpha+\beta$. $(\dagger)$

*Step 1: every block holds exactly one mixed term.* Suppose some block $B$ holds none. Then $\rho k\vert_B=F_c\vert_B=\epsilon A_\alpha\otimes A_\beta$, so the support $S$ of $k$ contains $B$. Either $S=B$ or $S$ is the whole fibre.
- If $S=B$: each other block $B'$ has $F_c\vert_{B'}$ equal to the sum of its mixed terms. One mixed term is impossible by $(\dagger)$, and zero is impossible because $F_c\vert_{B'}\ne0$. So each needs $\ge2$, i.e. $\ge4>3$ mixed terms.
- If $S$ is the whole fibre: the quadratic part of $k$ on the common direction space $\langle e_i-e_j,e_k-e_l\rangle$ of the blocks is the same in every block. On $B$ it is $(1+\alpha)t^2+(1+\beta)u^2$, with no cross term. So $k\vert_{B'}$ is a product of states of types $1+\alpha\ne1+\alpha'$ and $1+\beta\ne1+\beta'$. Then $F_c\vert_{B'}-\rho k\vert_{B'}$ has matrix rank exactly 2 (two independent pairs). It needs $\ge2$ product mixed terms in $B'$, and likewise in $B''$: $\ge4>3$.

*Step 2: one mixed term per block.* In $B_\alpha$ we have $F_c\vert_B-\lambda m=\rho k\vert_B$. The left side has matrix rank $\le2$, so by the flattening fact $k\vert_B$ has rank $\le1$.
- $k\vert_B\ne0$, since otherwise $m\propto A_\alpha\otimes A_\beta$, against $(\dagger)$.
- So the left side has rank 1. With $m=u\otimes w$ this forces $u\propto A_\alpha$ or $w\propto A_\beta$, and by type exactly one of them. Hence $k\vert_B\propto A_\alpha\otimes g$ (an "$\alpha$-match") or $g\otimes A_\beta$ (a "$\beta$-match").
- In both cases $S\cap B$ contains a full axis line, and $k$ meets all three blocks.

Now let $S$ be the support of $k$ and $D=\mathrm{dir}(S)\cap\langle e_i-e_j,e_k-e_l\rangle$, the same for every block.
- **$\dim D=0$:** $S\cap B$ is a point, not a line. Contradiction.
- **$\dim D=1$:** $S\cap B$ is a line parallel to $D$ in every block. It must be an axis line of the same kind every time, say $e_i-e_j$. Then every block is an $\alpha$-match, and the $t^2$-coefficient of $k$ along $D$ equals $1+\alpha$ in $B_\alpha$. But restrictions of one quadratic form to parallel lines of the plane $S$ share their quadratic coefficient, while $1+\alpha$ takes three values. Contradiction.
- **$\dim D=2$** ($S$ is the whole fibre): the quadratic part $Pt^2+Ru^2$ is common to all blocks. An $\alpha$-match in $B_\alpha$ forces $P=1+\alpha$, so there is at most one $\alpha$-match. A $\beta$-match forces $R=1+\beta=1-c-\alpha$, so there is at most one $\beta$-match. But all three blocks need a match. Contradiction. $\square$

**Kill.** For $(3,3)$ the distributions $(3,0,0)$ (Cor 2.2) and $(2,1,0)$ (Prop 3.1) are dead. **Only $(3,3)$ with $(q_c)=(1,1,1)$ survives.** At rank 7, $(3,4)$ survives only as $(2,2,0)$, $(2,1,1)$ and permutations. This shape is not winning, weight $5.31$.

## Entry 4 (2026-09-19): what survives, and self-audit

**Where the proof is weakest.**
1. **(R16):** that $\Phi_3$ has exactly 3 optimal decompositions is a round-16 exhaustive computation that I cite, not re-prove. Everything above is conditional on it. The hand part is that the 3 pairing decompositions exist and are distinct, which is shown above. A hand proof of uniqueness would make entries 2–3 unconditional.
2. **The mixed form $m_{i,c'}\propto Q_i^{c'-c}m_{i,c}$.** This is the standard fibre structure of a stabilizer state whose support projects onto all of $\mathbb F_3$ on $y_1$ (round 16, `mates.py` description; also elementary). It is used only through "Pauli images preserve the pairing product structure and the types".
3. **Type invariance.** The $x^2$-coefficient of a 3-point line state is measured in the coordinate $x_i$ along the direction $e_i-e_j$. A translation keeps the direction, so the coefficient is intrinsic. I checked this for all three $A_a$ above.

**Surviving shapes for a winning pure/mixed $K_5$ decomposition:**

| rank | $(p,q)$ | $(q_c)$ | weight | $\alpha$ | status |
|---|---|---|---|---|---|
| 6 | $(2,4)$ | $(2,1,1)$ | $4.31$ | $0.451$ | **dead** (Cor 2.2) |
| 6 | $(3,3)$ | $(3,0,0)$, $(2,1,0)$ | $4.73$ | $0.474$ | **dead** (Cor 2.2, Prop 3.1) |
| 6 | $(3,3)$ | $(1,1,1)$ | $4.73$ | $0.474$ | open |
| 6 | $(4,2)$ | $(2,0,0)$, $(1,1,0)$ | $5.155$ | $0.498$ | open (no tight fibre, so the tools do not bite) |
| 7 | $(2,5)$ | $(3,1,1)$ | $4.89$ | $\approx0.49$ | **dead** (Cor 2.2) |
| 7 | $(2,5)$ | $(2,2,1)$ | $4.89$ | $\approx0.49$ | open (one tight fibre; Prop 3.1 needs $p=3$) |

**Why the open cases resist.** Every surviving case has either no tight fibre or a tight fibre with only $p=2$ rigid terms. In a non-tight fibre, $(\ast)$ is a rank-4 or rank-5 expression of a $\Phi_3$-slice, and those are not classified. The block/flattening argument of Prop 3.1 needs the mixed terms to be products over a *common* pairing, and only a tight fibre with $p=3$ provides that.

**Not attempted:** the $n=3$ targets ($T_3^{\otimes3}$ as 2 triples + 1 ray, or 1 triple + 3 rays). These are not equivalent to $K_4$ decompositions, because the lift $Y$ with $T_3^{\otimes3}\propto\langle\beta\vert(T_3\otimes Y)$ is not unique. Through $K_4$ they would be infeasible: the fibre bound gives $q\ge3(3-p)$.

**No construction found.** I could not rebuild the known $S_2\times S_2$-invariant rank-6 $\Phi_4$ decomposition by hand. In particular the natural 2+2 carry map $\ket s\mapsto A_s$ is not a stabilizer map: its phase $g(s,x)=(1+s)x^2+(2s-s^2)x$ has a cubic $s^2x$ term. So the rank-9 product decomposition does not compress to 6 by regrouping.

## Verdict

- **Proved (conditional only on the round-16 count of optimal $\Phi_3$ decompositions):**
  - the optimal decompositions of every $K_5$-fibre are the 3 pairing decompositions $\sum_{a+b\equiv-c}\epsilon A_a(ij)\otimes A_b(kl)$;
  - a mixed term is rigid in at most one fibre;
  - with $p=3$, a tight fibre forces $\ge2$ pure terms in each other fibre.
- **Consequences:**
  - **the best target, $(2,4)$ with $\alpha\approx0.451$, is impossible;**
  - $(3,3)$ survives only with exactly one pure term per fibre;
  - $(4,2)$ ($\alpha\approx0.498$) and rank-7 $(2,5)$ with $(2,2,1)$ remain open.
- Lead 5 is **narrowed, not closed.** What remains is worth at most $\alpha\approx0.474$.
- **Confidence:**
  - Lemma 2.1 and Cor 2.2: 90%;
  - Prop 3.1: 80% (long case analysis);
  - that some surviving shape exists: about 8%.
