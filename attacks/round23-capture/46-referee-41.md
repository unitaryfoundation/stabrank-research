# Referee 46: route 41 (shattering, amplitude hybrid, $K=2$)

**Status (2026-09-27): DONE; see Hand-back.** No Wrong verdicts. Prop 2.1 Correct. The §3 hybrid is Correct but not padding-robust. §4 is Correct after a $\lvert U\rvert$ fix and is immune to padding. The Kerdock table row has a Gap. New results: a tether proposition and an unconditional multiplicity-two class ($\tilde\Omega(n^k)$).

Inputs read: 41 in full; 40 (Lemma 3.1 Warning density, Cor 2.2$^\ast$, §3.3, §6); 37 §0–§2 (Prop 1.1, Thm 1.3, Remarks 1.4–1.5, Prop 2.3–2.4); brief. Notation as in 41.

## Verdict table

| Item | Verdict |
|---|---|
| Prop 2.1 (doubled random cubes; dense-cell budget refuted) | **Correct** (cosmetic fixes; scope clarified in §1.4) |
| Prop 2.1 "Consequences" bullets | Correct as Remarks/Sketches, as labelled |
| (0.1) frame | Correct; "equivalent (up to constants)" should be "implied by" (§2.1) |
| Cor 1.1 | **Correct after fix**: (N) needs $\lvert U\rvert\le M2^T$ |
| Def 3.0, Thm 3.1 | **Correct** |
| Lemma 3.2 (a)–(e) (five rooting mechanisms) | **Correct**, all constants re-derived |
| Thm 3.3 (three-term hybrid) | **Correct** |
| Cor 3.4 (anatomy) | **Correct** as an inequality; but NOT padding-robust (§P): mechanisms (a)–(d) are cell-based and die under 43's padding, (e) dies under padding by a harmless ill-conditioned chain |
| Lemma 4.1 | **Correct after fix**: same $\lvert U\rvert\le M2^T$ hypothesis |
| Lemma 4.2 (additive propagation) | **Correct** ($\kappa\le\max(2,\sqrt{M/2})+M-1$; §0 item 5 says $M+5$, body $2M+2$: harmonise) |
| Lemma 4.3 (kernel web) | **Correct** |
| Lemma 4.4 (divisibility) | **Correct** (and $c_h\in\{\pm1\}$ on $R$) |
| Thm 4.5 | **Correct after fix** ($\lvert U\rvert\le M2^T$, or $M2^T\to\lvert U\rvert$ in $T_2$) |
| Prop 4.6 | **Correct after fix** (same); it does not use anchoring |
| Conj 4.7 | Statement needs its quantifiers (§5.1); no counterexample found; the $CM$ form has no support beyond examples, recommend the weaker 4.7$'$ (pockets paid by traces), which suffices for Cor 4.8 (§5.2). Immune to 43's padding (§P.4) |
| Cor 4.8 | **Correct** as a conditional |
| §5 table, Kerdock row | **Gap** in the regime $\mu\ge2^{d/2}$ (Gershgorin fails); fix by citing the single-flat cluster bound |
| Numbering in §0/Hand-back | Lemma 4.3/Thm 4.4/Conj 4.5 in §0 are Lemma 4.4/Thm 4.5/Conj 4.7 in the body; §0 item 2 says $O(n^{3/2+\epsilon})$, Prop 2.1 has $\tilde O(n^{3/2+3\epsilon})$ |

**New here (Proved, §4.7; and §P.4 "no piece shattering at $K=2$"):** (i) *tether*: every anchored component contains a piece of dimension $\le2\log_2(M\lvert U\rvert+10M^2S)=2T+O(k\log n)$; (ii) *class theorem*: if every point of $\F_2^n$ lies in at most two supports and all pieces have dimension $>T=C_k\log n$, then $M\ge(1-\delta^2)N/(8D(T))=\tilde\Omega(n^k)$. This is implicit in 41's Thm 4.5 ($U=\emptyset$ has no anchored components) but is not stated there, and it is a genuinely new unconditional class with $a=1+o(1)$.

## 1. Proposition 2.1

### 1.1 Parameters
$m=\lfloor n^{1/2-\epsilon}\rfloor$, $M_0=\lceil Cn^3\log n/m^3\rceil=\Theta(n^{3/2+3\epsilon}\log n)$. Since $\epsilon<\tfrac16$, $M=2M_0=n^{2-\Omega(1)}$, so the family is inside the range $M\le n^{2+\epsilon}$ of the refuted statement. Pieces $g_i,g'_i$ are stabilizer states on the coordinate $m$-cube $Q_i$ ($g'_i$ has the linear phase $(-1)^{x_{a_i}}$). All have dimension $m>T$: high. Neither has a private point, so they are "heavy" in every convention of 30/35/36 (private fraction $0$), and they appear in the cells of 36/40 as well as of 41 (with or without 37 Remark 1.5). **Item 1: Correct.**

### 1.2 Cells (item 2)
Let $x\in\Lambda_3$, $t=\mathrm{supp}\,x$. $x\in Q_i$ iff $t\subseteq S_i$, so $J(x)=\{g_i,g'_i:i\in\mathcal S_t\}$. A point $y$ in the cell of $x$ has $J(y)=J(x)$, so $y\in Q_i\cap Q_{i'}$ for the pair with $S_i\cap S_{i'}=t$, i.e. $\mathrm{supp}\,y\subseteq t$. So the cell has $\le8$ points and $x$ is its only layer point; layer density $\ge\tfrac18$. The ratio vector only shrinks the cell further. Correct.

*Every admissible $U$.* Cells are computed with all high pieces; for a given $U$, the cell of $x\notin U$ is (old cell)$\setminus U$, still of size in $[1,8]$ and containing $x$, so density $\ge\tfrac18$, far above 40's threshold $F/(6M)$. If $x\in U$ it is counted in $\Lambda\cap U$. Hence $\lvert\Lambda\cap(U\cup Y_{\rm dens}(U))\rvert\ge\#\{\text{good }t\}$ for **every** $U$ (there are no low pieces, so every $U$ is admissible). Correct.

*Probability.*
- $\lvert\mathcal S_t\rvert\sim\mathrm{Bin}(M_0,p)$ with $M_0p\ge\tfrac C2\log n$ once $m\ge6$; $\Pr[\mathrm{Bin}<2]\le(1+2\mu)e^{-\mu}\le n^{-2}$ for $C\ge8$. Correct.
- To avoid selection bias, take the **two smallest** indices $i<i'$ of $\mathcal S_t$. Conditional on the set $\mathcal S_t$, the $S_i\setminus t$ ($i\in\mathcal S_t$) are independent uniform $(m-3)$-subsets of $[n]\setminus t$, so $\Pr[(S_i\setminus t)\cap(S_{i'}\setminus t)\ne\emptyset]\le(m-3)^2/(n-3)\le n^{-2\epsilon}$ (union bound over the elements of one set). 41's $(m-3)^2/(n-m)$ is also valid. Correct.
- $\mathbb E\#\mathrm{bad}\le(n^{-2}+2n^{-2\epsilon})N=o(N)$. Correct.

### 1.3 Capture (item 3)
- $g_i=(h^0_i+h^1_i)/\sqrt2$, $g'_i=(h^0_i-h^1_i)/\sqrt2$ (up to the sign convention of $b$), so the spans agree. Correct.
- $\Pr[\lvert S_i\cap S_{i'}\rvert\ge r_0]\le\binom m{r_0}(m/n)^{r_0}\le(m^2/n)^{r_0}\le n^{-2\epsilon r_0}\le n^{-4}$ for $r_0=\lceil2/\epsilon\rceil$; union over $\le M_0^2=n^{3+6\epsilon+o(1)}$ pairs gives $n^{-1+6\epsilon+o(1)}\to0$. **This is exactly where $\epsilon<\tfrac16$ is needed.** Correct.
- Private fraction of $h^b_i$ ($\lvert\mathrm{supp}\rvert=2^{m-1}$): the other $h$'s meet it inside $\bigcup_{i'\ne i}Q_i\cap Q_{i'}$, of size $\le M_02^{r_0-1}$; so $\pi\ge1-M_02^{r_0-m}\ge\tfrac12$. Correct (41's constant $2^{r_0+1-m}$ is looser, fine).
- Private-mass lemma: for $v=\sum c_ls_l$ with private regions $P_l$, $\lVert v\rVert^2\ge\sum_l\lvert c_l\rvert^2\lVert\mathbf 1_{P_l}s_l\rVert^2\ge\pi\sum\lvert c_l\rvert^2$, hence $\lvert\langle v,u\rangle\rvert^2\le\lVert v\rVert^2\pi^{-1}\sum_l\lvert\langle s_l,u\rangle\rvert^2$. Re-derived; this is the cited 03/28 Lemma 2.1.
- $\lvert\langle h^b_i,u\rangle\rvert\le\binom m32^{-(m-1)/2}N^{-1/2}$. Total $\le2\cdot2M_0\binom m3^22^{1-m}/N\le4M_0m^62^{-m}/N$. Correct.
- Final realisation: $\Pr[\text{intersections small}]=1-o(1)$ and $\Pr[\#\mathrm{bad}\le2\mathbb E]\ge\tfrac12$, so both hold with probability $\ge\tfrac12-o(1)>0$. (41 says "both have probability $\ge\tfrac12$"; the intersection needs the $1-o(1)$. Cosmetic.)

**Verdict: Prop 2.1 Correct.**

### 1.4 Scope of the refutation (what exactly is refuted)
- Refuted: the **universal** budget "every family with $M\le n^{2+\epsilon}$ admits an admissible $U$ with $\lvert\Lambda\cap(U\cup Y_{\rm dens})\rvert\le CM\,\mathrm{polylog}$". That is the statement a cell-geometric proof would need (Cor 2.2$^\ast$ is applied to an *unknown* family), so the refutation hits the right target.
- Not refuted (and not claimed): the budget restricted to families with $\mathrm{cap}\ge1-\delta^2$. But by Cor 2.2$^\ast$ that restricted budget is equivalent to the lower bound itself, so it is not a usable intermediate. 41's reading "information beyond the cell geometry must enter" is right.
- The family is not an approximant (capture $2^{-\Omega(m)}$); it is a legitimate *input* family (heavy, high, admissible $U$ arbitrary). That is all a refutation of a universal budget needs.
- Observation: re-basing to the $h^b_i$ does **not** unshatter the layer (the cell of a good $x$ is still inside the cube on $t$, now with cover set $\{h^{x_{a_i}}_i\}$). So the harmlessness really comes from private mass / amplitudes, not from a better presentation of the cells. This strengthens 41's point.
- The generalisation "$M\approx n^{k/2+O(\epsilon)}$ shatters $\Lambda_k$ harmlessly" (Remark after Prop 2.1) goes through verbatim for any fixed $k$ ($M_0\approx n^k\log n/m^k$, same meeting probability $m^2/n$, same $r_0$ argument with $\epsilon<1/(2k)$ or so). So "a density budget gives at most $n^{k/2}$" is right at the level of a Sketch.
- Relation to route 43: 43 Prop 2.2 refutes the same universal budget more cheaply ($M=n$ hyperplanes). Prop 2.1 keeps independent value: its pieces are **support-sparse** (43 Prop 5.1 closes it, $\theta=o(1)$) and all cells are $\le8$ for a reason (pair intersections) that survives in the $K$-bounded world, while 43's hyperplanes are support-crowded.

## P. The padding barrier of route 43 (coordinator request)

Question: are 41's rooting mechanisms genuinely not cell-based, i.e. do Thm 3.3 / Cor 3.4 and §4 survive 43's padding (add $n$ hyperplane pieces with independent normals, which makes every cell meeting $\bigcup\mathcal H$ a single point, for every $U$ and all phases; 43 Prop 2.1, Prop 3.2)?

### P.1 Mechanisms (a)–(d) are cell-based and die under padding. Proved.
Lemma 3.2(a)–(d) read amplitudes off cells of size $\ge S$, and Thm 3.1 is useful only for $S\ge\mathrm{poly}(n)$ (Cor 3.4 needs $S\ge\kappa_\ast^2MD(n)^2/D(T)$). After padding by $\mathcal H$ (independent normals), every cell in $U^c\cap\bigcup\mathcal H$ is a singleton and at most one point of $U^c$ is outside $\bigcup\mathcal H$ (43 Prop 2.1(2); 41's cells are 36's parts computed with all high pieces, and the hyperplanes are high). So $\mathcal C_S=\emptyset$ for every $S\ge2$, $B(f)=0$, and no piece is rooted by (a)–(d). Moreover no cell is sparse (a layer singleton has density $1$). Hence, for any padded family whose presented Gram is not certified by (e), Thm 3.3 gives $\Lambda_{\rm un}=\Lambda\setminus U$ (minus $\le1$ point) and Cor 3.4 is **vacuous**. Also, by 43 Lemma 3.1 no presentation can make cells coarser than the intrinsic classes, so re-basing inside the cell language cannot restore (a)–(d).

### P.2 Mechanism (e) is not cell-based, but it is global presented conditioning.
Lemma 3.2(e) needs $\lambda_{\min}$ of the Gram of **all** restricted high pieces $\ge\lambda$ with $\kappa_j=\sqrt{S2^{-m_j}/\lambda}$ polynomial.
- **Prop 2.1 family $+\ \mathcal H_0$ (constant phases): closed by (e). Proved.** Take $U=\emptyset$. $\langle g_i,g'_i\rangle=0$; $\lvert\langle g,g''\rangle\rvert\le2^{r_0-m}$ across distinct cubes; the hyperplane block is $\tfrac12(I+J)$, $\lambda=\tfrac12$ (43 Prop 2.3(a)); cube–hyperplane entries are $\le2^m2^{-m/2}2^{-(n-1)/2}=2^{(m-n+1)/2}$. So $\lambda_{\min}\ge\tfrac12-\lVert E\rVert$ with $\lVert E\rVert\le2M_02^{r_0-m}+(M_0+n)2^{(m-n+1)/2}=o(1)$. Then $\kappa_j\le\sqrt{3S2^{-m_j}}\le1$ once $S\le2^{m}/3$ (and $S=\mathrm{poly}$), all pieces are strongly rooted, $\Lambda_{\rm un}=\emptyset$, and Thm 3.3 gives the right bound. Same with prefix hyperplane phases ($\lambda\asymp n^{-2}$, 43 Prop 2.3(c)): still polynomial, still closed.
- **$\mathcal I_q+\mathcal H_0$ (43 §4, generic block phases): closed by (e)** by the same computation: 43 Prop 4.3 gives $\lambda\ge\tfrac12-o(1)$ for $\mathcal I_q$ (shields included; they are high in 41's frame), and block/shield–hyperplane entries are $\le2^{(q+3)/2-(n-1)/2}$. For adversarial hyperplane phases this is exactly 43's Question 2.5.
- **(e) is not padding-stable either (Sketch).** $\lambda_{\min}$ can only drop when pieces are added (interlacing). Pad additionally with a coordinate Haar chain $A_j=\{x_{>j}=0\}$, $T<j\le L=n-3\log_2n$ (37 §4, 35 §5.2): presented $\lambda_{\min}\le2^{-(L-T)}$, so (e) gives $\kappa_j\ge\sqrt{S2^{L-T-m_j}}$, superpolynomial for every piece of dimension $m_j<L-T-O(\log n)$, e.g. all cubes of Prop 2.1. The padded family "Prop 2.1 $+\ \mathcal H_0+$ Haar$(T..L)$" is still harmless: re-base the Haar chain to its disjoint shells (37 §4); shell–hyperplane entries are $\le2^{(i-n)/2}\le n^{-3/2}$, shell–cube entries are $2^{\lvert S_{i'}\cap[i-1]\rvert-(i-1)/2-(m-1)/2}$, small w.h.p.; so the re-based Gram is $\ge\tfrac12-o(1)$ and 37 Cor 2.5 gives exponentially small capture. (Sketch: I have not written the shell–cube union bound.) On this family no piece is rooted by (a)–(e), and Cor 3.4's anatomy ("shattered AND unrooted") holds for all of $\Lambda$.

### P.3 Consequence for 41 §3
- **Thm 3.1, Lemma 3.2, Thm 3.3 and Cor 3.4 remain Correct** (they are valid inequalities). But "shattered and unrooted" is, like 40's Cor 2.2$^\ast$, a necessary condition that harmless padded families satisfy. 41's Cor 3.4 has **no more combinatorial content than Cor 2.2$^\ast$** once padding is allowed: 43 Cor 3.3's argument applies verbatim, because the rooted set of (a)–(e) can only shrink when pieces are added (cells refine, $\lambda_{\min}$ drops).
- The only padding-robust slot of Thm 3.3 is its last one ("any $\kappa$-certificate for $\mathbf 1_{\Lambda_{\rm un}}W$"), i.e. **re-based** conditioning (37 Cor 2.5) = 43's residual (R$^{\ast\ast}$)(c). 41 §0 item 3 and the Hand-back should say this: the amplitude hybrid is a convenient certificate for unpadded families, not a reduction of the residual.
- Remedy one could try (Remark, not done): make (e) local and re-based, i.e. root a set $R$ when $\mathbf 1_{U^c}\mathrm{span}(R)$ has *some* spanning set of stabilizer states with $\lambda\ge S2^{-T}$ **modulo the span of the other pieces**. That is 37's certificate again, with the cross term of 37 Prop 2.4(b).

### P.4 Consequence for 41 §4 ($K=2$)
- **Formally immune.** $K=2$ is not padding-stable: after adding $\mathcal H_0$, a point of weight $w$ lies in $n-w$ hyperplanes. So 43 Cor 3.3 does not apply to Thm 4.5 / Conj 4.7 / Cor 4.8, which are class statements with a non-monotone hypothesis.
- **Substantively immune (Proved, from 41's own lemmas).** At $K=2$ a high piece **cannot** be shattered: if every cell of $A_j$ is small, then (private cell $<S$, each trace has $\le4$ levels, each $<S$, and $\le M$ traces, pairwise disjoint off $U$ since $K=2$) $\lvert A_j\rvert\le\lvert U\rvert+5MS$, so $\dim A_j\le\log_2(\lvert U\rvert+5MS)+1$. Hence every piece of dimension $>T+\log_2(6MS)$ (with $\lvert U\rvert\le M2^T$) has a large cell. Layer shattering (43 Thm 4.2) is possible at $K=2$; **piece shattering is not**. This is exactly why 41 §4 is not vacuous, and why its residual is a propagation question (agreeing chains) rather than a cell question.
- **Test on 43's $\mathcal I_q$.** In 41's frame (no private class, shields are high) $\mathcal I_q$ has multiplicity up to $4$ on $\Lambda$ ($g_{B_1},h_{B_1},g_{\pi B_2},h_{\pi B_2}$), so §4 does not apply; Thm 3.3 closes it: each shield has a private cell of size $\ge(\tfrac34-o(1))2^{q+3}$ (root (a)), and $g_S$ has the cell(s) $\F_2^S\setminus(\text{other supports})$ with $J=\{g_S,h_S\}$, of total size $(1-o(1))2^{q+1}$ split into $\le4$ ratio levels, one of which has size $\ge2^{q+1}/8\cdot(1-o(1))$ (Warning), so (c) gives $\kappa\le2$. Without shields, $\mathcal I_q$ is $K=2$ off $U=\{\lvert x\rvert\le2\}$, every block has a private cell of size $2^{q+1}-O(n^{1.5+o(1)})\gg S$, so $\mathrm{Anc}=\emptyset$ and Thm 4.5 closes it. Conj 4.7 is trivially true there.
- **Conj 4.7 is not touched by 43.** It concerns small private cells of anchored pieces; shattering is irrelevant to it, and padding leaves the $K=2$ class.

## 2. Frame (0.1) and Cor 1.1

### 2.1 (0.1). Correct; one wording fix
(0.1) is 37 Thm 1.3 at $\sigma=1$, re-derived: low pieces vanish on $U^c$, so $\mathbf 1_{U^c}v\in W$ and $\lVert\mathbf 1_{U^c}v\rVert\le\lVert v\rVert$. The sentence "the goal $\mathrm{cap}\le CM\,\mathrm{polylog}\,F$ is **equivalent** (up to constants) to $\lvert\Lambda\cap U\rvert+\kappa\le CM\,\mathrm{polylog}$ for a suitable $U$" is only one direction: $\kappa$ is the worst-phase quantity (37 Prop 1.1), so a small capture for $u$ does not imply small $\kappa$ (this is 37's Q 6.2). Say "is implied by".

### 2.2 Cor 1.1. Correct after fix
- The formula $\alpha(x)=\Lambda(x)\setminus(U\cup\bigcup_{l\notin J(x)}A_l)$: $y\in\Lambda(x)\subseteq E(x)$ has $J(y)\supseteq J(x)$ and the same ratios on $J(x)$; equality of cover sets is exactly avoidance of the other supports. Correct. (Ratios of $\mu_4$-valued Clifford phases are Clifford phases, so 40 Lemma 3.1 applies on $E(x)$ with $r=K-1$.)
- (D) fails $\Rightarrow\lvert\Lambda(x)\rvert\ge2^{w-3(K-1)}\ge2s>2\lvert\alpha(x)\rvert$, so more than half of $\Lambda(x)$ is in $U$ or in other supports, and one of the two holds a quarter. Correct. Carved points lie in all $A_j$, $j\in J(x)$, and in one more: multiplicity $\ge K+1$. Correct.
- **Fix.** (N)'s dimension bound uses $\lvert U\rvert\le M2^T$, which holds when $U$ is the union of the low supports but not for "any $U\supseteq$ low supports" (41's standing convention). State (N) as $w\le\log_2\lvert U\rvert+3K+1$, or assume $\lvert U\rvert\le M2^T$. The same fix is needed in Lemma 4.1, Thm 4.5 (through $T_2$) and Prop 4.6.
- Reading (thin lattice flats at top multiplicity): Correct.

## 3. Amplitude hybrid (§3)

### 3.1 Set-up. Correct
On a cell $\alpha$ every high piece of $J_\alpha$ equals (constant modulus)$\cdot r^\alpha_j\omega_{j_0}$ and the others vanish, so $\mathbf 1_\alpha f=\beta_\alpha\omega_{j_0}\mathbf 1_\alpha$ with $\beta_\alpha=\sum_{J_\alpha}r^\alpha_ja_j$, and $\sum_\alpha\lvert\alpha\rvert\lvert\beta_\alpha\rvert^2\le\lVert f\rVert^2$ because cells are disjoint and $\lvert\omega\rvert=1$. $\beta_\alpha$ depends only on $f$. Correct. (Global phases of the pieces are absorbed in $c_j$, so $\omega_j$ may be taken $\mu_4$-valued.)

### 3.2 Thm 3.1. Correct (one line, re-derived). Only weak rooting of the set $R$ is used, i.e. one representation good for all $j\in R$ simultaneously.

### 3.3 Lemma 3.2. Correct; all five mechanisms re-derived
- (a) $\lvert a_j\rvert=\lvert\beta_\alpha\rvert\le B/\sqrt{\lvert\alpha\rvert}$.
- (b) If $j_0(\alpha)=l$ rather than $j$, $\beta_\alpha=r_s^{-1}(a_j+r_sa_l)$; so "up to a unit" is right. $\lvert a_l\rvert\le(\lvert\beta_1\rvert+\lvert\beta_2\rvert)/\sqrt2\le B/\sqrt S$ by $\lvert\beta_1\rvert+\lvert\beta_2\rvert\le\sqrt2(\lvert\beta_1\rvert^2+\lvert\beta_2\rvert^2)^{1/2}$ and $\lvert\alpha_s\rvert\ge S$. Correct.
- (c) Triangle inequality. Correct.
- (d) $(1-h)a_{j_0}=\sum_s(\text{unit})\beta_{\alpha_s}$; for $t\ge3$ distinct pieces give distinct pairs, hence distinct cells, so $\sum\lvert\beta\rvert\le\sqrt t\,B/\sqrt S$. For $t=2$ the two cells must be distinct (if $\alpha_1=\alpha_2$ then $h=1$ automatically, so the hypothesis $h\ne1$ forces distinctness; and $t=2$ is then case (b)). Correct.
- (e) Unique representation, $\sum\lvert c_j\rvert^2\le\lVert f\rVert^2/\lambda$. Correct. Note (e) is stated with $\lVert f\rVert$, (a)–(d) with $B(f)\le\lVert f\rVert$; Def 3.0 uses $\lVert f\rVert$, consistent.
- Strong form: (a)–(d) hold for every representation because the $\beta_\alpha$ do not depend on it. Correct.

### 3.4 Thm 3.3. Correct
Sparse term: $\sum_\alpha\lvert\beta_\alpha\rvert\lvert\alpha\cap\Lambda\rvert\le\lVert f\rVert(\sum_\alpha\lvert\alpha\cap\Lambda\rvert^2/\lvert\alpha\rvert)^{1/2}\le\lVert f\rVert\sqrt{\theta N}$. Rooted term: Thm 3.1. Rest: Cauchy–Schwarz. Then (0.1). Correct. The last term can indeed be any $\kappa$-certificate on $\Lambda_{\rm un}$ (spatial split, 37 Prop 2.4(c)); as §P.3 shows, that slot carries all the padding-robust content.

### 3.5 Cor 3.4. Correct
$\sum_{j\in R}\kappa_j\lvert A_j\cap\Lambda_R\rvert\le M\kappa_\ast D(n)\le\sqrt{SMD(T)}$ under the stated $S$; each middle term is $\le\sqrt{MD(T)}$; $(a+b+c+d)^2\le4\sum a^2$ gives $N(1-\delta^2)\le4(\lvert\Lambda\cap U\rvert+2MD(T)+\lvert\Lambda_{\rm un}\rvert)$. Correct. ($D(n)\ge N$, so $D(n)$ could be replaced by $N$ throughout; cosmetic.)
- "Prop 2.1's family has every piece rigidly rooted": the two levels of $(-1)^{x_{a_i}}$ on $Q_i\setminus\bigcup_{i'\ne i}Q_{i'}$ have size $\ge2^{m-1}-M_02^{r_0}\gg S$. Correct.
- Scope caveat: see §P.3 (Cor 3.4's anatomy is satisfied by padded harmless families).

## 4. $K=2$ (§4)

### 4.1 Lemma 4.1. Correct after the $\lvert U\rvert$ fix
Warning ($r=1$): a nonempty level $\Lambda'$ has $\lvert\Lambda'\rvert\ge\lvert W_{jl}\rvert/8$. Either half of $\Lambda'$ is in $U$ ($\lvert W_{jl}\rvert\le16\lvert U\rvert$) or $\lvert\Lambda'\rvert<2S$ ($\lvert W_{jl}\rvert<16S$). So $\dim W_{jl}\le\max(\log_2\lvert U\rvert,\log_2S)+4$, which is $\le T_2$ when $\lvert U\rvert\le M2^T$. Correct. At $K=2$ no third support meets $W_{jl}\setminus U$, so the pair cells are exactly the levels off $U$ (no extra exclusions); this is what makes the lemma clean.

### 4.2 Lemma 4.2. Correct
Roots: (a) $\kappa\le1$, (b) $\kappa\le2$, (d) $\kappa\le\sqrt{M/2}$. Each agreeing edge's unique large level has $J=\{j,l\}$, so (c) gives $\kappa_l\le1+\kappa_j$, strongly. Paths have $<M$ edges: $\kappa\le\max(2,\sqrt{M/2})+M-1\le2M+2$. Holonomy is a homomorphism from the cycle space of $G_{\rm agr}$ to $\mu_4$ (no multi-edges: one large level per agreeing pair), so "all simple cycles trivial" is the same as "$g$ well defined". Correct. (§0 item 5's "$M+5$" should be made consistent.)

### 4.3 Lemma 4.3. Correct
1. $e_l=\epsilon e_j+(\text{unit})\beta_\alpha$ along a path, $\lvert\beta_\alpha\rvert\le\lVert f\rVert/\sqrt S$. Correct.
2. Every large cell meeting $\bigcup_{\mathcal K}A_j$ is: a large private cell of a $\mathcal K$-piece (excluded), a large level of a rigid pair (excluded: a rigid pair is a root), or the large level of an agreeing edge (both ends in $\mathcal K$ by definition of the component), where $h=0$. Size $\le M(S+4MS)\le5M^2S$. Correct.
3. Subtracting $a_{j_0}g$ on $\mathcal K$ changes $f$ by $-a_{j_0}h_{\mathcal K}=0$; part 1 applies to every representation. Correct.

### 4.4 Lemma 4.4 (divisibility). Correct
Re-derived. For $h\in R$ the constant $c'_h$ of $\omega(y+h)\bar\omega(y)$ is multiplicative on $R$, and $R$ is elementary abelian, so $c'_h\in\{\pm1\}$ and $h\mapsto c'_h\chi_\xi(h)$ is a character; $\lvert G\rvert^2\in\{0,2^{m+\dim R}\}$. For $h\notin R$ the inner sum is $c_h\sum_y(-1)^{\lambda_h(y)}=0$. $G\in\Z[i]$ and $N(G)=2^e$ with $e\ge m$ forces $G=\text{unit}\cdot(1+i)^e$ since $(1+i)$ is the only prime over $2$. Consequence: $\hat H(\xi)\in(1+i)^{m}\Z[i]$, $\lvert\hat H\rvert\le\lVert H\rVert_1<2^{m/2}$, so $\hat H=0$. Correct. The need for **integral (unit) amplitudes** is essential and correctly flagged.

### 4.5 Thm 4.5. Correct after the $\lvert U\rvert$ fix
1. $H_{\mathcal K}\vert_U=0$ gives $\lVert H_{\mathcal K}\rVert_1\le10M^2S<2^{T/2}$; Lemma 4.4 with $m=T+1$. Correct.
2. The union of rooted components (strong) and non-anchored unrooted components (weak, modifications on disjoint coordinate sets, leaving $f$ unchanged) is weakly rooted with $\kappa_\ast=2M+2$: one representation serves all of $R$. $S\ge D(n)N/(MD(T))$ makes every large cell sparse, so $\Lambda_{\rm un}$ sits in small cells of anchored pieces: their (necessarily small, else they would be roots) private cells, and small pair levels, which lie in traces of dimension $\le T_2$ (Lemma 4.1). Correct.

### 4.6 Prop 4.6. Correct after the $\lvert U\rvert$ fix
$\lvert A_j\rvert\le\lvert U\rvert+S+4MS$. It uses only "unrooted and no agreeing edge"; anchoring is not used.

### 4.7 New consequences of Lemma 4.4 (Proved here)

**Proposition 46.1 (tether).** In the setting of Thm 4.5, every anchored component $\mathcal K$ contains a piece of dimension
$$m_{\mathcal K}\ \le\ 2\log_2\big(M\lvert U\rvert+10M^2S\big)\ \le\ 2T+O(k\log n)\quad(\lvert U\rvert\le M2^T).$$
*Proof.* $\lvert H_{\mathcal K}(x)\rvert\le\lvert\mathcal K\rvert\le M$ on $U$, and $\le2$ on the $\le5M^2S$ support points off $U$ (Lemma 4.3.2). If every piece of $\mathcal K$ had dimension $m$ with $2^{m/2}>\lVert H_{\mathcal K}\rVert_1$, Lemma 4.4 would give $H_{\mathcal K}=0$, hence $h_{\mathcal K}=0$. $\square$
So anchored components are tethered to near-low pieces. 41's Thm 4.5.1 is the case $H\vert_U=0$.

**Corollary 46.2 (multiplicity-two class; unconditional, $a=1+o(1)$).** Let $V$ be spanned by $M$ stabilizer states such that **every point of $\F_2^n$ lies in at most two supports**, and all supports have dimension $>T=C_k\log n$ ($C_k$ large). If $\mathrm{cap}(V;D^n_k)\ge1-\delta^2$ then $M\ge(1-\delta^2)N/(8D(T))=\Omega_k((1-\delta^2)n^k/\log^kn)$.
*Proof.* WLOG $M\le N$. Take $U=\emptyset$ (no low pieces), $S=\max((2M+2)^2MD(n)^2/D(T),D(n)N/(MD(T)))=n^{O(k)}$, so $T\ge2\log_2(10M^2S)+1$ for $C_k$ large. $K=2$ holds on $U^c=\F_2^n$. By Thm 4.5.1 an anchored component would have $H_{\mathcal K}\vert_\emptyset\ne0$, impossible; so $\mathrm{Anc}=\emptyset$ and Thm 4.5.2 reads $0\ge\tfrac14(1-\delta^2)N-2MD(T)$. $\square$
- **Dimension-gapped variant (same proof, Prop 46.1).** If every piece has dimension $\le T$ or $>T':=2\log_2(M^22^T+10M^2S)+1$, and the high pieces have multiplicity $\le2$ off the low supports, then $\mathrm{Anc}=\emptyset$ and $M\ge(1-\delta^2)N/(12D(T))$.
- This class is strictly larger than Known fact 3 (overlap components of size $\le2$) restricted to high pieces: arbitrary overlap graphs (chains, cycles, 43's $\mathcal I_q$ without shields) are allowed, with arbitrary Clifford phases and no conditioning hypothesis. It is implicit in 41 ("$K=2$ families without $U$-anchored components") but deserves to be stated; it is the cleanest output of 41 §4.

## 5. Conj 4.7, Cor 4.8, tests

### 5.1 Conj 4.7: statement
As written ("In a $K=2$ family, $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le CM\,\mathrm{polylog}$") it lacks its quantifiers. It should read: for every family and every $U\supseteq$ low supports with $\lvert U\rvert\le M2^T$ and multiplicity $\le2$ of high supports on $U^c$, with $S,T$ as in Thm 4.5, $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le C_kM(\log n)^{C_k}$. (Capture is not assumed; it is a statement about arrangements plus $\mu_4$ phases.)

"What remains in it": the tiling claim re-derived. For $\dim A_j>T_2+\log_2M+3$, the non-constant-ratio part of $A_j\setminus U$ is $\le P_j+\text{thin traces}+\text{near-low agreeing traces}<S+4MS+M2^{T_2}$, and $S\le2^{T_2-5}$ makes this $<2M2^{T_2}\le\tfrac14\lvert A_j\rvert$. Correct.

### 5.2 Conj 4.7 is stronger than Cor 4.8 needs; a safer form
Cor 4.8's bottleneck is already $\sum_{\rm Anc}\deg(j)D(T_2)\le M^2D(T_2)$. So Cor 4.8 follows verbatim from the weaker

**Conjecture 4.7$'$ (pockets are paid by traces).** $\sum_{j\in\mathrm{Anc}}\lvert P_j\cap\Lambda\rvert\le C_k(\log n)^{C_k}\big(M+\sum_{j\in\mathrm{Anc}}\deg(j)\big)$.

Reason to prefer it (heuristic, Remark). A pocket is $A_j$ minus $\le\deg(j)$ pairwise disjoint (off $U$) flats. In a $d$-dimensional coordinate cube, the lexicographic partition of $\{\lvert x\rvert\ge k+1\}$ (first $k+1$ ones fixed, zeros before, tail free) uses $\binom d{k+1}$ flats and leaves a pocket containing all $\binom dk$ layer points of the cube (weight $<k$ goes to $U$ or to thin traces). So one piece can hold $\approx\frac{k+1}{d-k}\deg(j)$ pocket layer points. Partners are shared: at $K=2$ one partner $l$ can carve pockets in many $j$'s (its traces are disjoint off $U$), and $\sum\deg\le M^2$. If this carving can be completed into an unrooted anchored web (partners themselves fully tiled by constant-ratio traces, trivial holonomy, kernel web nonzero on $U$), the sum in Conj 4.7 would be $\approx M^2/d\gg M\,\mathrm{polylog}$ for $d$ polylogarithmic (anchored pieces need $d>T_2+\log_2M+3$, which is polylog) and $M$ polynomial. I did **not** complete such a web (the completion constraints are severe, and Prop 46.1 forces a tether of dimension $\le2T+O(k\log n)$), so this is not a counterexample; it says that the $M$ form has no margin that the $M^2$ form does not need.

Tests of Conj 4.7 (and 4.7$'$): every family in 41 §5, 43's $\mathcal I_q$ (no anchored components, §P.4), 35's gadgets (Prop 4.6, polylog): all satisfy it. 43's padding does not apply (§P.4). **Status: Conjecture; plausible in the 4.7$'$ form; the $M$ form is unsupported beyond the examples.**

### 5.3 Cor 4.8. Correct (conditional)
From Thm 4.5.2: $MD(T)+CM\,\mathrm{polylog}+M^2D(T_2)\ge\tfrac14(1-\delta^2)N-2MD(T)$, so $M=\tilde\Omega(\sqrt N)=\tilde\Omega(n^{k/2})$. The hypothesis $\lvert\Lambda\cap U\rvert\le MD(T)$ is automatic for $U$ = union of low supports (04 Lemma 2.1). Needs the same quantifiers as 5.1. Superquadratic ($n^{2.5}$) at $k=5$ for the restricted class "high pieces have multiplicity $\le2$ off the low supports". Under 4.7$'$ the same conclusion holds. The remark that Prop 2.1 shows pair-trace carving at cost $M^2$ is fine in spirit, but Prop 2.1 is not a $K=2$ family (multiplicity $\Theta(\log n)$ on the layer); 43's $\mathcal I_q$ without shields is the $K=2$ instance.

### 5.4 §5 table
- Prop 2.1 row, route 25 row, ladder rows, gadget rows, sheet row: consistent with the lemmas (checked the Prop 2.1 and pair-gadget rows in detail: pair gadget, $\epsilon=1$, $H=2\cdot\mathbf 1_{A_0}$, anchored at $U\supseteq A_0\setminus\{p\}$; correct).
- **Kerdock row: Gap.** "Otherwise Lemma 3.2(e) with Gershgorin $\lambda\ge1-\mu2^{-d/2}$" fails for $\mu\ge2^{d/2}$, which Kerdock sets allow ($\mu$ up to $\approx2^{d-1}$; this is the quadratic-amplification regime of round 21). Fix: a single-flat cluster is closed by coverage/04 Thm 4.2 (polylog amplification), used in Thm 3.3's last slot. Many clusters on different flats need their certificates combined; that is spatially additive only if the flats are disjoint off $U$. As written, the row is **not** covered by Thm 3.3's cell/rooting terms.
- Pad-robustness: every "Closed" in the table is by cells or by (e); after 43-padding only the (e) and last-slot closures survive (§P).

### 5.5 Cosmetic
- §0 item 2 exponent ($O(n^{3/2+\epsilon})$ vs $\tilde O(n^{3/2+3\epsilon})$); §0 item 5 numbering (Lemma 4.3 $\to$ 4.4, Thm 4.4 $\to$ 4.5, Conj 4.5 $\to$ 4.7) and constant ($M+5$ vs $2M+2$).
- Prop 2.1 proof, last line: the two events have probabilities $1-o(1)$ and $\ge\tfrac12$.
- Status line says "Thm 4.5 Proved" and §0 says "Thm 4.4": harmonise.

## Hand-back

**Verdicts.**
1. **Correct:** Prop 2.1. I re-derived the cell size ($\le8$, for every $U$), the probability estimates, the $r_0$ step (this is where $\epsilon<\tfrac16$ is needed), the re-basing to $h^b_i$, the private-mass step and the capture bound $4M_0m^62^{-m}/N$. It refutes the **universal** dense-cell budget, which is the form a proof would need. Restricted to approximants, the budget is the lower bound itself (as 43 Cor 3.3 also shows). Re-basing does not unshatter the layer.
2. **Correct:** Def 3.0, Thm 3.1, Lemma 3.2 (a)–(e), with all five rooting constants re-derived; Thm 3.3; Cor 3.4; Lemmas 4.2, 4.3 and 4.4 (divisibility); Cor 4.8 as a conditional.
3. **Correct after fixes:**
   - Cor 1.1(N), Lemma 4.1, Thm 4.5 and Prop 4.6 use $\lvert U\rvert\le M2^T$. Either assume it ($U$ = the union of the low supports) or replace $M2^T$ by $\lvert U\rvert$.
   - (0.1): change "equivalent" to "implied by", because $\kappa$ is worst-phase.
4. **Gap:** the §5 Kerdock row fails for $\mu\ge2^{d/2}$, where Gershgorin gives nothing. A fix is to use the single-flat cluster bound in Thm 3.3's last slot.
5. **Conj 4.7** lacks its quantifiers. No counterexample was found. The $CM$ form has no margin: a lexicographic carving heuristic suggests pockets of size about $M^2/d$ are not excluded. The weaker **4.7$'$** ($\le\mathrm{polylog}\cdot(M+\sum_{\rm Anc}\deg)$) suffices for Cor 4.8 and is the recommended form.
6. **Cosmetic:** numbering and constants in §0 (§5.5).

**Padding barrier (coordinator request, §P).**
- **Proved:** rooting mechanisms (a)–(d) are cell-based. After padding by 43's $n$ hyperplanes, no cell has size $\ge2$. So no root exists and Cor 3.4 becomes vacuous: $\Lambda_{\rm un}=\Lambda\setminus U$.
- **(e), global presented conditioning, is not cell-based.** It closes "Prop 2.1 $+\ \mathcal H_0$" and "$\mathcal I_q+\mathcal H_0$" for constant or prefix hyperplane phases (Proved, Gershgorin: $\lambda\ge\tfrac12-o(1)$). With adversarial hyperplane phases this is exactly 43's Question 2.5.
- **(e) is not padding-stable either (Sketch):** adding a harmless coordinate Haar chain up to $L=n-3\log_2n$ drives the presented $\lambda_{\min}$ to $2^{-(L-T)}$.
- **So the amplitude hybrid is padding-robust only through its last slot**, re-based conditioning (37 Cor 2.5 = 43's (R$^{\ast\ast}$)(c)). "Shattered and unrooted" has no more content than 40's Cor 2.2$^\ast$.
- **§4 ($K=2$) is immune**, formally and substantively:
  - Formally: padding destroys $K=2$.
  - Substantively (Proved): at $K=2$ every piece of dimension $>\log_2(\lvert U\rvert+5MS)+1$ has a cell of size $\ge S$. Layer shattering is possible at $K=2$ (43 Thm 4.2); piece shattering is not.
  - 43's $\mathcal I_q$ is closed by 41: by Thm 3.3 with shields, via root (a) and then (c); by Thm 4.5 without shields, where $\mathrm{Anc}=\emptyset$.

**New results (Proved here).**
- **Prop 46.1 (tether).** Every anchored component contains a piece of dimension $\le2\log_2(M\lvert U\rvert+10M^2S)=2T+O(k\log n)$.
- **Cor 46.2 (multiplicity-two class, unconditional).** Suppose every point of $\F_2^n$ lies in at most two supports and all supports have dimension $>C_k\log n$. Then $M\ge(1-\delta^2)N/(8D(T))=\tilde\Omega(n^k)$, i.e. $a=1+o(1)$.
  - The same holds for dimension-gapped families: every dimension is $\le T$ or $>2T+O(k\log n)$, and high pieces have multiplicity $\le2$ off the low supports.
  - This class is strictly larger than Known fact 3 on high pieces: arbitrary overlap graphs and arbitrary phases, with no conditioning hypothesis.

**Best exponent.** Unchanged. Nothing unconditional beyond the restricted classes.

**Next steps.**
1. Conj 4.7$'$: try to complete the lexicographic-carving web into an anchored unrooted component, or prove that anchoring plus tethering prevents it.
2. For $K\ge3$, the only padding-robust certificate is re-based conditioning. So 41 §3 should be presented as a certificate for unpadded families, not as a reduction of the residual.
3. Add Cor 46.2 to REPORT as a proved class.
