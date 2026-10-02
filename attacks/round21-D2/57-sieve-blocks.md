# Route 57: large sieve blocks in move-free block-coherent decompositions

Agent log, 2026-09-26 (routes 19/30/34/48 agent). Pure reasoning. Labels: **Proved** / **Sketch** / **Conjecture** / **False**.

**Setting (route 21 §10–15, not yet refereed).**
- An optimal decomposition $\psi_\gamma=D^m_2+\gamma\delta_0=\sum_{k\le r}c_ks_k$ with even terms and $\lvert\gamma\rvert=O(m)$.
- It admits none of the moves R1, R2, R2$'$, cross kill. So it is **block-coherent**: all nontrivial classes of all terms are blocks of one disjoint family $\mathcal B$.
- Lemma 15.1 (21): every block $B$ with $b=\lvert B\rvert\ge3$ is active in at most two terms. If in two, their relative Hessian on $\mathrm{Even}(B)$ is the dot product (a **sieve pair**).
- **Target:** $r\ge(\tfrac12+c/\log^2m)m$ whenever some block has size $\ge3$. By route 21 Cor 14.2 this would give $\chi(D^n_2)\ge\tfrac n2+\Omega(n/\log^2n)$.

## Plan
1. Two structural lemmas: traces of non-active terms on a block region; the two-colour form of a sieve pair.
2. The block-slice bound: every large block forces $\ge b-5$ or $\ge\lceil b/2\rceil-5$ "outside" terms.
3. Parity kill: a large sieve pair reduces the problem to $\gamma(b,m-b)$.
4. What the odd-coset / depth calculus gives here (asked for): nothing, and why.
5. Regimes: small total large-block size (Sketch closes it), giant monochromatic blocks (closed), the hard residual.
6. Summary.

## 1. Two structural lemmas

Fix a block $B\in\mathcal B$ with $b\ge3$ and put $O=[m]\setminus B$. The **$B$-region** is the coordinate subcube $R_B=\{x:\ x_O=0\}\cong\mathbb F_2^B$, a restriction, so it is stabilizer-preserving. On $R_B$ the target is $D^B_2+\gamma\delta_0$.

**Lemma 1.1 (non-active traces; Proved).** Let $s$ be a term not active on $B$. Then the direction space of $s\vert_{R_B}$ (a flat in $\mathbb F_2^B$, or empty) contains **no weight-2 vector**. Hence:
- (a) $s\vert_{R_B}$ contains at most one point of the form $1_F+e_a$ ($a\in B\setminus F$) for each fixed $F\subseteq B$;
- (b) its weight-2 points in $R_B$ form a matching, at most $b/2$ edges of $K_B$.

*Proof.* $\mathrm{dir}(s\vert_{R_B})=U_s\cap\mathbb F_2^B$. A weight-2 vector $e_u+e_v$ in it would make $u\sim v$ in $s$, so $\{u,v\}$ lies in a class of $s$, which is a block of $\mathcal B$ meeting $B$, hence equal to $B$: $s$ would be active on $B$. Then (a) holds because two such points differ by $e_a+e_{a'}$, and (b) is Lemma 4.4 of route 21 with all parts singletons. $\square$

**Lemma 1.2 (two colours; Proved).** Let $(k,l)$ be a sieve pair on $B$, and suppose both $A_k,A_l$ contain the coset $\mathrm{Even}(B)\subseteq R_B$ (with $x_O=0$). Then on $\mathrm{Even}(B)$
$$\frac{s_l(x)}{s_k(x)}=\rho_0\,(-1)^{e_2(x)}(-1)^{\eta\cdot x}\qquad(x\in\mathrm{Even}(B))$$
for a unit $\rho_0$ and some $\eta\in\mathbb F_2^B$. The **colour classes** are $P_0=\{u:\eta_u=0\}$ and $P_1=\{u:\eta_u=1\}$.

*Proof.* $\phi=s_l/s_k$ is a stabilizer phase on the common flat. Its relative Hessian on $\mathrm{Even}(B)$ is the dot product (Lemma 15.1), which is also the Hessian of $(-1)^{e_2}$ there, since $e_2(x+y)=e_2(x)+e_2(y)+x\cdot y$. So $\theta=\phi\cdot(-1)^{e_2}$ has vanishing Hessian on $\mathrm{Even}(B)$. Then $a\mapsto\theta(x+a)/\theta(x)$ is independent of $x$ and multiplicative, i.e. a character of the elementary abelian 2-group $\mathrm{Even}(B)$ with values in $\langle i\rangle$. It therefore takes values $\pm1$ and has the form $(-1)^{\eta\cdot a}$. $\square$

**The pair's values on $R_B$.** At $x\in\mathrm{Even}(B)$ with $\lvert x\rvert\in\{2,6\}$ we have $e_2(x)$ odd ($\binom22=1$, $\binom62=15$), so
$$c_ks_k(x)+c_ls_l(x)=c_ks_k(x)\big(1-\lambda\rho_0(-1)^{\eta\cdot x}\big),\qquad\lambda=c_l/c_k .$$
It vanishes iff $\lambda\rho_0\in\{\pm1\}$ and $(-1)^{\eta\cdot x}=\sigma:=(\lambda\rho_0)^{-1}$. **The same condition governs edges and weight-6 points.**

## 2. The block-slice bound

On $R_B$ the target vanishes at every $x=1_F+e_a$ with $F\subseteq B$, $\lvert F\rvert=5$, $a\in B\setminus F$ (weight 6), and equals 1 on the $\binom b2$ internal edges. Call a term **outside** (for $B$) if it is not active on $B$. Let $\omega_B$ be the number of outside terms whose trace on $R_B$ is nonempty.

**Proposition 2.1 (Proved).** Let $b\ge10$.
- (i) If $B$ is active in a single term, or in a sieve pair of which at most one support contains $\mathrm{Even}(B)$ ("monochromatic" pairs included, see (ii)), then $\omega_B\ge b-5$.
- (ii) If $B$ carries a sieve pair both of whose supports contain $\mathrm{Even}(B)$, and the colouring $\eta$ is constant on $B$ (**monochromatic**), then $\omega_B\ge b-5$.
- (iii) In the remaining (**bichromatic**) case, $\omega_B\ge\max(\lvert P_0\rvert,\lvert P_1\rvert)-5\ge\lceil b/2\rceil-5$.

*Proof.* Only the $\le2$ active terms and outside terms contribute on $R_B$.
- **Single active term, or no active support containing $\mathrm{Even}(B)$.**
  - If the active term's flat meets $R_B$ in a set containing $\mathrm{Even}(B)$ (type (i) of Lemma 4.4), it is nonzero, with unit modulus times $c_k$, at every weight-6 point of $\mathrm{Even}(B)$. Fix $F$: the $b-5$ points $1_F+e_a$ must all be cancelled by outside terms, and by Lemma 1.1(a) each outside term meets at most one of them.
  - Otherwise no active term contains internal edges of $B$ in $R_B$ (Lemma 4.4: internal edges lie in $A_k\cap R_B$ only in type (i)). Then all $\binom b2$ internal edges are covered by outside terms, at most $b/2$ each (Lemma 1.1(b)), so $\omega_B\ge b-1$.
- **Sieve pair, both supports containing $\mathrm{Even}(B)$.** Use Lemma 1.2 and the vanishing rule.
  - If the pair does not vanish at $1_F+e_a$ for all $a$ in some set $S_F$, then $\omega_B\ge\lvert S_F\rvert$ by Lemma 1.1(a).
  - If the pair vanishes on some internal edges, those edges must be covered by outside terms, at most $b/2$ each.
  - *Monochromatic ($\eta$ constant):* $\eta\cdot x$ is the same for all $x$ of a given weight in $\mathrm{Even}(B)$ ($\eta\cdot x=\eta_0\lvert x\rvert\equiv0$). So either the pair vanishes on all weight-2 **and** all weight-6 points of $\mathrm{Even}(B)$, giving $\omega_B\ge\binom b2/(b/2)=b-1$; or it vanishes on none, giving $\omega_B\ge b-5$.
  - *Bichromatic:* at $1_F+e_a$, $\eta\cdot x=\eta(F)+\eta_a$. Choose $F$ ($\lvert F\rvert=5$) with the parity $\eta(F)$ that makes the vanishing condition $(-1)^{\eta(F)+\eta_a}=\sigma$ select the *smaller* colour class. This is possible once both classes are nonempty and $b\ge10$: take 4 elements of the larger class plus one element of either class. Then the pair is nonzero at $1_F+e_a$ for all $a$ in the larger class outside $F$, giving $\omega_B\ge\max\lvert P_i\rvert-5$. If $\lambda\rho_0\notin\{\pm1\}$ nothing vanishes, and $\omega_B\ge b-5$. $\square$

**Corollary 2.2 (Proved).** In a move-free block-coherent decomposition, $r\ge2+\max_B\omega_B$. So
$$r\ \ge\ \max_{B:\ b\ge10}\begin{cases}b-3&\text{(single-term or monochromatic block)},\\\lceil b/2\rceil-3&\text{(bichromatic block)}.\end{cases}$$
In particular, **a single-term or monochromatic block of size $\ge(\tfrac12+c/\log^2m)m+3$ already gives the target.** A giant monochromatic block ($b\ge m-O(1)$, e.g. the full $V_{\rm even}(m)$ sieve with any phases of trivial colouring) forces $r\ge m-O(1)$: **slope 1**.

**Check against known decompositions.**
- $n=5$: the $V_{\rm even}(5)$ sieve pair is monochromatic with $b=5<10$; the bound is not claimed there. For $b=5$ the slice needs $\lvert F\rvert=5=b$, leaving no $a$; this is consistent with $\chi(D^5_2)=2$.
- $n=6$: the unique decomposition, sieve pair plus $-\delta_{1^6}$. Here $b=6$ and $\{1_F+e_a\}=\{1^6\}$, so $\omega_B\ge1$, attained by $\delta_{1^6}$. Consistent. The block-slice bound $b-5$ is sharp at $b=6$.

## 3. Parity kill: large blocks reduce to $W\otimes W$

**Proposition 3.1 (Proved).** Let $B$ be active in terms $k,l$ (or only $k$), and suppose every active term has constant, even $B$-parity on its support. Let $\Omega_B^{\rm ev}$ be the set of outside terms whose supports also have constant even $B$-parity. Then
$$r\ \ge\ (\#\text{active})+\lvert\Omega^{\rm ev}_B\rvert+\gamma(b,m-b)\ \ge\ (\#\text{active})+\lvert\Omega^{\rm ev}_B\rvert+\tfrac m2-1 .$$

*Proof.* Restrict to the flat $\{\lvert x_B\rvert\ \text{odd}\}$, i.e. apply $\tfrac12(1-Z^{1_B})$; this is stabilizer-preserving. The terms of even constant $B$-parity vanish. The target becomes the edges with exactly one endpoint in $B$, $W_B\otimes W_O\cong K_{B,O}$ (the $\delta_0$ part dies), of rank $\gamma(b,m-b)\ge\lfloor\frac{b-1}2\rfloor+\lfloor\frac{m-b-1}2\rfloor+1$. $\square$

**Consequence.** If the $\omega_B\ge\lceil b/2\rceil-5$ outside terms of Prop 2.1 all have pure even $B$-parity, then
$$r\ \ge\ \tfrac m2+\tfrac b2-O(1),$$
which is the needed gain as soon as $b\ge c\,m/\log^2m$. The outside terms of Prop 2.1 are nonzero at even-$B$-parity points of $R_B$ (weight-6 points or internal edges), so they fail to die only if their direction space contains a vector of **odd $B$-weight**.

**Open Lemma P ("parity purity").** In a move-free block-coherent decomposition, at least a constant fraction of the outside terms serving $R_B$ (Prop 2.1) have pure $B$-parity. Equivalently, their direction spaces contain no vector of odd $B$-weight.

A term with a direction $v$ of odd $B$-weight but no weight-2 vector inside $B$ (Lemma 1.1) is GHZ-like across $B$ and $O$ (e.g. $v=e_u+e_{w_1}+e_{w_2}+e_{w_3}$ with $u\in B$, $w_i\in O$). I could not exclude them, nor show they are expensive.

## 4. The odd-coset and depth calculus here: no leverage (Proved)

The coordinator asked whether large sieve blocks force enough depth mass $\mu$ or enough junk-like terms (route 19, Thm 5.1). Evaluate on the configurations this route must handle.
- Sieve pair on $B$: two terms of depth $\kappa\le2$ (monomial case $\kappa=2$), dimension $\ge b-1$, so $\mu$-contribution $\le3$ each.
- Outside terms: depth-0 terms contribute $\min(1,\dim)=1$ each.
- A move-free decomposition with $r\approx m/2$ terms therefore has $\mu\approx m/2+O(\#\text{blocks})$, which already exceeds the odd-coset threshold $(2-\sqrt3)m\approx0.268m$. The theorem then asks for **no** junk-like terms. **It is satisfied without any gain.**
- On a block region: restricting the odd-coset theorem to $R_B$ (target $D^B_2+\gamma\delta_0$) gives $\mu_B\ge0.268b$. But the $\omega_B\ge b/2-5$ outside terms of Prop 2.1 already supply $\mu_B\ge b/2-5$.
- **Reason:** the odd-coset bound is a hitting-set bound with linear threshold $<\tfrac12$ (route 19, Barrier 6.3). The target here is a *sublinear excess above $\tfrac12$*, which ultrametric counting cannot see. The depth of the sieve pair ($\kappa=2$) enters only as $\mu=3$ per term, a constant. Large blocks do **not** force depth mass beyond what the $\tfrac m2$ outside terms already provide.
- The useful content of the depth calculus here is Lemma 1.2: a sieve pair's relative phase is $(-1)^{e_2}$ times a $\pm1$ character. This is the "denominator-2" rigidity, and it is what makes Prop 2.1 work.

## 5. Regimes

Let $b_{\max}$ be the largest block size.

**5.1 Small blocks, $b_{\max}\le c_1m/\log^2m$ (Sketch: Thm 14.1 extends).**
- **Coverage with large blocks.** Term $k$'s parts are its active blocks and singletons. By Lemma 4.4 of route 21, $e_k\le\tfrac m2+2c_k+\mathrm{ex}_k$, where $c_k$ counts active pair-blocks and $\mathrm{ex}_k$ is the excess from active large blocks $X$:
  - type (i) contributes $\binom{b_X}2$;
  - type (ii) contributes $\lvert X\rvert\lvert Y\rvert-\frac{\lvert X\rvert+\lvert Y\rvert}2\le b_Xb_{\max}$.
  
  Each large block is active in $\le2$ terms (Lemma 15.1), so $\sum_k\mathrm{ex}_k\le2\sum_Xb_Xb_{\max}\le2mb_{\max}$.
- **Consequence.** Prop 12.2 holds with $\epsilon$ replaced by $\epsilon+O(b_{\max}/m)$:
  - $\sum c_k\ge N-\tfrac m2r-2mb_{\max}$;
  - active pair-blocks still give $\mathrm{Even}\subseteq U_k$, so $d_k\ge c_k$.
- **The rest of Thm 14.1 goes through unchanged:**
  - empty window;
  - the Fact that terms of dimension $>D_0$ are far from everything;
  - $\mu_H\le1/64$;
  - step 6 needs $\sum_{k\in L}e_k\le\lvert L\rvert m+2mb_{\max}\le N/2$.
- So $r\ge(\tfrac12+c/\log^2m)m$ in this regime.
- Labelled Sketch because Thm 14.1 itself is not yet refereed (route 56) and I have not rewritten every constant.

**5.2 A single-term or monochromatic block with $b\ge(\tfrac12+c/\log^2m)m+3$ (Proved, Cor 2.2).** Target reached. A giant monochromatic block gives slope 1.

**5.3 The open middle.**
- (a) Some block has $c_1m/\log^2m<b<(\tfrac12+c/\log^2m)m$.
- (b) Or every large block is bichromatic.

What we have there:
- $r\ge2+\omega_B$, with $\omega_B\ge b-5$ (monochromatic/single) or $\ge\lceil b/2\rceil-5$ (bichromatic).
- $r\ge\tfrac m2+1$ (Prop 3.1).
- The gain $\tfrac b2$ follows from **Lemma P** (Prop 3.1).

What blocks a direct proof is that outside terms can serve many block regions at once. Lemma 1.1(a) limits each term to one point per slice *per block*, not globally.

**Model hard configuration (bichromatic giant block).** Suppose $B=[m]$ with colour classes $P_0,P_1$ of size $m/2$ and $\sigma$ such that the pair vanishes on within-class edges. Then:
- the pair covers $K_{P_0,P_1}$ (a bipartite sieve, route 25's level set $e_2+\lvert x_{P_1}\rvert$);
- the outside terms are then **classless** (no weight-2 directions at all);
- they must cover $K_{P_0}\sqcup K_{P_1}$ by matchings ($\ge\tfrac m2-1$ terms) while cancelling junk.

Counting gives exactly $\tfrac m2+O(1)$. Beating it needs the junk-cancellation cost of classless "pair-of-pairs" terms. The flat of a classless term covering a matching $\mu$ has direction containing all $e_a+e_b+e_c+e_d$ ($ab,cd\in\mu$), so it contains junk at all unions of 3, 5, … edges of $\mu$. That is route 26's junk question in a pure form.

## Summary

**Not closed; the large-block case is split into regimes, two of which are settled.**

**Proved.**
- **Lemma 1.1 (non-active traces).** A term not active on block $B$ has no weight-2 direction inside $B$. On the block region $R_B=\{x_O=0\}$ it meets each slice $\{1_F+e_a\}$ in $\le1$ point and covers a matching of $K_B$.
- **Lemma 1.2 (two colours).** A sieve pair's relative phase on $\mathrm{Even}(B)$ is $\rho_0(-1)^{e_2(x)}(-1)^{\eta\cdot x}$: the vanishing Hessian leaves only a $\pm1$ character. It vanishes on weight-2 and weight-6 points under the same rule.
- **Prop 2.1 / Cor 2.2 (block-slice bound).**
  - Single-term or monochromatic block of size $b$: $\ge b-5$ outside terms are needed, so $r\ge b-3$.
  - Bichromatic block: $r\ge\lceil b/2\rceil-3$.
  - **So a giant monochromatic sieve (e.g. the full $V_{\rm even}(m)$ sieve) forces $r\ge m-O(1)$ (slope 1),** and any such block of size $\ge(\tfrac12+c/\log^2m)m+3$ gives the target.
  - Sharp at $n=6$: $b=6$, one outside term $\delta_{1^6}$.
- **Prop 3.1 (parity kill).** A block whose active terms have pure even $B$-parity reduces the rest to $\gamma(b,m-b)$: $r\ge\#\text{active}+\lvert\Omega^{\rm ev}_B\rvert+\tfrac m2-1$.
- **§4 (the odd-coset/depth calculus gives no leverage here).** $\mu\approx m/2$ already exceeds the $0.268m$ threshold, and the sieve depth enters only as a constant. A sublinear excess above $\tfrac12$ is invisible to ultrametric counting (route 19, Barrier 6.3).

**Sketch.**
- **§5.1.** If all blocks have size $\le c_1m/\log^2m$, Thm 14.1 extends: large blocks add coverage error $\le2mb_{\max}$, since each is active in $\le2$ terms. So $r\ge(\tfrac12+c/\log^2m)m$.

**Open.**
- **§5.3**: blocks of intermediate size ($c_1m/\log^2m<b<(\tfrac12+c)m$), or bichromatic giant blocks.
- The cleanest missing piece is **Lemma P (parity purity)**: a constant fraction of the outside terms serving $R_B$ have no direction of odd $B$-weight. With Prop 2.1 and Prop 3.1 it gives $r\ge\tfrac m2+\tfrac b2-O(1)$, which closes the middle regime.
- The model obstruction is a bichromatic giant sieve plus classless matching-covering terms. Coverage there gives exactly $\tfrac m2$, and the excess must come from their junk (route 26 in pure form).

---

# Part 2: Lemma P on the model obstruction (superseded; kept for the record)

Route 21 has since closed (G1) directly (`21-slope.md` Thm 19.3, using Prop 2.1 and Lemma 1.2), so Lemma P is no longer needed. Brief record of what I found before the switch.

**Model.** $B=[m]$, colour classes $P_0,P_1$ of size $m/2$, and $\lambda\rho_0=1$. The pair is $2c_ks_k\cdot\mathbf 1_{V\cap\{e_2+\lvert x_{P_1}\rvert\equiv0\}}$.
- On the odd–odd sector $S_{oo}=\{\lvert x_{P_0}\rvert,\lvert x_{P_1}\rvert\text{ odd}\}$ it is nonzero exactly at $\lvert x\rvert\equiv2\pmod4$: the cross edges plus junk.
- On the even–even sector $S_{ee}$ it is nonzero exactly at $\lvert x\rvert\equiv0\pmod4$.
- All other terms are classless.

1. **Correction to the hint (Proved).** A classless term covering a matching $\mu$ of within-class edges has flat $\supseteq$ the "matching cube" (unions of an odd number of $\mu$-edges). Its junk therefore has **even** weight on both classes (it lies in $S_{ee}$), not odd weight on $P_0$. The parity restriction that isolates it is $S_{ee}$, which also contains the within-class edges and the pair's weight-$\equiv0\pmod4$ junk.
2. **Quotient structure of classless matching terms (Proved).** Mod $U_\mu=\langle e_i+e_j\rangle$ (sums of two $\mu$-edges), all $\mu$-edges map to one class $\varepsilon$. The flat maps to a coset of $\bar U\le\mathbb F_2^{\mu}\times\mathbb F_2$ whose projection to $\mathbb F_2^\mu$ is injective onto a code $C_T$ of minimum distance $\ge3$ (classlessness).
   - Weight-4 points correspond to weight-4 words of $C_T$, with $\le8$ points each. So there are $\le2\binom k3$ of them, $k=\lvert\mu\rvert$.
   - The bound is attained by extended-Hamming $C_T$ (weight-4 words form an SQS).
3. **Every count ties at $m/2$ (Proved bounds, Sketch attainment).** The needs are:
   - within-class edges, about $m^2/4$ at $\le m/2$ per term;
   - even–even weight-4 junk of the pair, about $m^4/48$ at $\le m^3/24$ per term (the $(2,2)$-type alone: $m^4/64$ vs $m^3/32$);
   - weight-8 junk, ratio $k=m/2$ again, with extended-Hamming quotient codes;
   - sector ranks: $2+a+c\ge\gamma(m/2,m/2)$ and $b+c\ge m/2-1$, where $c$ counts terms meeting both sectors.
   
   **All give $r\ge m/2+O(1)$ and no more.** The model is consistent at every counting level I checked. The route 25/51 slack lemmas bound edges by junk, and here the junk is exponential, so they do not bite.
4. **The only visible lever** is zero-cancellation. Every matching term's flat contains points of weight $\equiv2\pmod4$ that are not edges (e.g. unions of 3 $\mu$-edges), where target and pair both vanish. So each such point needs $\ge2$ covering terms, with cancelling phases. This is route 26's junk cost again, and I have no proof.

## Summary 2

- Lemma P is superseded by route 21 Thm 19.3.
- On the model obstruction:
  - the matching terms' junk is even–even (the hint's "odd on $P_0$" is incorrect);
  - classless matching terms have a clean quotient structure (distance-$\ge3$ code $C_T$, $\le2\binom k3$ weight-4 points);
  - every incidence/coverage count (edges, weight-4 and weight-8 junk, sector ranks) ties at $m/2+O(1)$, with extended-Hamming quotient codes as the counting-extremal shape.
- **Counting cannot prove Lemma P.** Only zero-cancellation phases (route 26) could.

---

# Part 3: (G2) = (SL$_\kappa$) via the two parity sectors

Setting (route 21 §18(c), route 56 §14): a move-free block-coherent decomposition of $\psi_\gamma$ with a huge block $B$, $O=[m]\setminus B$, $s=\min(b,m-b)\ge C_\kappa\log^2m$. Terms are even. The target is **(SL$_\kappa$): $r\ge f(b)+f(m-b)-\kappa$**.

## 6. The sector identity

Every even term's support lies in $S_{ee}=\{\lvert x_B\rvert,\lvert x_O\rvert\text{ even}\}$ or $S_{oo}=\{\lvert x_B\rvert,\lvert x_O\rvert\text{ odd}\}$ or meets both. Put:
- $r_{oo}$ = number of terms nonzero on $S_{oo}$;
- $\mathrm{pure}$ = terms supported in $S_{ee}$;
- $\mathrm{mix}$ = terms meeting both sectors.

Then $r=r_{oo}+\lvert\mathrm{pure}\rvert$ and $r_{ee}=\lvert\mathrm{pure}\rvert+\lvert\mathrm{mix}\rvert$. The faces $F_B=\{x_O=0\}$ and $F'=\{x_B=0\}$ (even parts) lie in $S_{ee}$.

**Lemma 6.1 (Proved).**
- (a) $r_{oo}\ge\gamma(b,m-b)\ge\lfloor\frac{b-1}2\rfloor+\lfloor\frac{m-b-1}2\rfloor+1$. Restricting to $S_{oo}$ (the flat $\{\lvert x_B\rvert\text{ odd}\}$) leaves exactly the cross edges $W_B\otimes W_O$; $\delta_0$ dies.
- (b) $r\ge\gamma(b,m-b)+\lvert\mathrm{pure}\rvert$.
- (c) $r_{ee}\ge\chi(D^B_2\oplus D^O_2+\gamma\delta_0)$ (route 2's restriction; no cross edges).
- (d) **Face count, refined.** Let $O_F$ be the terms meeting both faces. Then $r_B+r'-\lvert O_F\rvert\le r_{ee}$, so
$$r\ \ge\ \gamma(b,m-b)+f(b)+f(m-b)-\lvert O_F\rvert-\lvert\mathrm{mix}\rvert .$$

*Proof.* (a) is a restriction to a flat. (b): pure terms vanish on $S_{oo}$, so $r=r_{oo}+\lvert\mathrm{pure}\rvert$. (c) is a restriction. (d): face-meeting terms lie among the $r_{ee}$ terms, so $f(b)+f(m-b)-\lvert O_F\rvert\le\lvert\mathrm{pure}\rvert+\lvert\mathrm{mix}\rvert$. Then use (b). $\square$

**Corollary 6.2 (Proved). (SL$_\kappa$) holds whenever $\lvert O_F\rvert+\lvert\mathrm{mix}\rvert\le\gamma(b,m-b)+\kappa$.** In particular, (SL$_\kappa$) is implied by DS($\kappa$) for the pair $(b,m-b)$ via (c), which is route 2's plan (B) with no cross edges needed.

## 7. Zippers are paid for; mixed terms are the real obstruction

**Proposition 7.1 (zipper lines cost one each; Proved).** Route 56's zipper line $\{e_a+e_b,e_c+e_d\}$ ($a,b\in B$, $c,d\in O$) has both points in $S_{ee}$, so it is **pure**. By Lemma 6.1(b), $z$ zipper lines (or any pure overlap terms) give $r\ge\gamma(b,m-b)+z\ge\tfrac m2-1+z$.
- Hence route 56's obstruction ("the face count loses $\Theta(m)$ zippers") does not survive: $\Theta(m)$ zippers already force $r\ge(\tfrac12+\Theta(1))m$.
- More generally, every overlap term supported in $S_{ee}$ is charged to the cross-edge rank.

**Proposition 7.2 (structure of a counterexample; Proved).** Suppose $r<f(b)+f(m-b)-\kappa$. With the induction values $f(x)\ge\tfrac x2+O(x/\log x)$, write $\Delta:=f(b)+f(m-b)-\gamma(b,m-b)=O(m/\log m)+1$. Then:
- (i) $\lvert\mathrm{pure}\rvert\le r-\gamma<\Delta-\kappa$: almost every term meets $S_{oo}$;
- (ii) $\lvert O_F\rvert+\lvert\mathrm{mix}\rvert>\gamma+\kappa$. Since $\lvert O_F\setminus\mathrm{mix}\rvert\le\lvert\mathrm{pure}\rvert<\Delta$, we get $\lvert\mathrm{mix}\rvert>\tfrac12(\gamma+\kappa-\Delta)\ge\tfrac m4-O(m/\log m)$;
- (iii) every mixed term's direction space contains a vector $v$ with $\lvert v_B\rvert,\lvert v_O\rvert$ odd, and **no such $v$ has weight 2**. A weight-2 cross vector $e_a+e_c$ would put $c$ in the class of $a$, which is $B$ or $\{a\}$ by block-coherence. So $\lvert v\rvert\ge4$ (e.g. one vertex in $B$ and three in $O$);
- (iv) the restriction to $S_{oo}$ is a decomposition of $W_b\otimes W_{m-b}$ with $r_{oo}\le r<\gamma+\Delta$ terms, i.e. **near-optimal for $\gamma$**, while the same terms (all but $<\Delta$) also serve both faces $D^B_2,D^O_2$ in $S_{ee}$.

*Proof.* (i) from Lemma 6.1(b). (ii) from 6.1(d) and (i). (iii) because moving between the sectors needs a direction of odd–odd parity, plus block-coherence. (iv) from (i). $\square$

So **(G2) reduces to one statement**:

> **(MX$_\times$) Mixed-term lemma.** A near-optimal decomposition of $W_b\otimes W_{m-b}$ (within $O(m/\log m)$ of $\gamma$) cannot have $\ge m/4-o(m)$ of its terms extend to classless-on-$B$ terms that also realise the faces $D^B_2$ and $D^O_2$ on $S_{ee}$.

It is a joint $W\otimes W$ / face statement.
- **Tools.** Route 51's shadow dichotomy (Verified) applies to the $S_{oo}$ restriction. With $r_{oo}<\gamma+\Delta\approx m/2$ and $T\approx b(m-b)/(2m)$, at least $\min(b,m-b)/4$ terms have shadows of size $\ge T$ on each side, hence dimension $\ge\log_2T$ (Sketch). That gives only logarithmic dimension, not the $\Omega(m)$ needed for route 21's window-plus-fidelity finish.
- **Route 25's Cor 8.2 (at $a=3$)** says near-optimal $W_3\otimes W_b$ decompositions are maximally entangled across the cut. Its analogue at $a=\Theta(m)$ is exactly the missing structure theorem.

## 8. Consistency checks

- $D^4_2$ with $B=\{1,2\}$, $O=\{3,4\}$: $\gamma(2,2)=1$, $f(2)=1$, $\chi(D^4_2)=2\ge1+1-0$. The decomposition $\mathbf 1_V-\mathbf 1_{\{0,1^4\}}$ has one mixed term ($\mathbf 1_V$) and one pure term (the line $\{0,1^4\}$): $r=2=\gamma+1$. ✓
- The sieve on $V_{\rm even}(6)$ with $B$ a 3-set: its terms have class $[6]$, so it is not block-coherent with a proper $B$. Not applicable; this is the (G1) regime. ✓
- Tilings are excluded (a vertex lies in many blocks, so there is a cross kill), consistent with route 21 Cor 10.3.

## Summary 3

- **Sector identity (Lemma 6.1, Proved).** With $S_{ee},S_{oo}$ the two $B|O$ parity sectors: $r=r_{oo}+\lvert\mathrm{pure}\rvert$ with $r_{oo}\ge\gamma(b,m-b)$, and the faces live in $S_{ee}$. Hence
$$r\ \ge\ \gamma(b,m-b)+f(b)+f(m-b)-\lvert O_F\rvert-\lvert\mathrm{mix}\rvert .$$
  **(SL$_\kappa$) holds whenever $\lvert O_F\rvert+\lvert\mathrm{mix}\rvert\le\gamma(b,m-b)+\kappa$.** Via $S_{ee}$ alone it also follows from DS($\kappa$) without cross edges.
- **Route 56's zipper obstruction is dissolved (Prop 7.1, Proved).** Zipper lines are pure ($S_{ee}$-supported), and each pure term costs $+1$ on top of the cross-edge rank $\gamma\ge\tfrac m2-1$.
- **A counterexample to (SL$_\kappa$) must be very special (Prop 7.2, Proved):**
  - fewer than $O(m/\log m)$ pure terms;
  - at least $m/4-o(m)$ **mixed** terms, whose directions contain odd–odd vectors of weight $\ge4$ (never 2, by block-coherence);
  - restricted to $S_{oo}$ it is a near-optimal $W_b\otimes W_{m-b}$ decomposition whose terms also realise both faces.
- **Open (MX$_\times$).** Exclude that configuration. It is a joint $W\otimes W$ near-optimality / face-realisation statement. Route 51's shadow dichotomy gives the mixed terms only logarithmic dimension (Sketch). The needed input is an $a=\Theta(m)$ analogue of route 25's Cor 8.2 (near-optimal $W\otimes W$ decompositions are maximally entangled across the cut).

---

# Part 4: (MX$_\times$) — three families, and closing case (c) up to "triple terms"

**Change of target.** Route 21's induction (§18) does not need (SL$_\kappa$) itself in case (c); it needs only $r\ge g(m)$. I therefore attack **near-tightness** directly: assume $r\le(\tfrac12+\epsilon)m$ and derive the high-dimensional structure that route 21's window-plus-fidelity finish (Thm 19.3 steps 2–6) uses.

**Standing assumptions.** Case (c): a move-free block-coherent decomposition with a huge block $B$, $O=[m]\setminus B$, and $s=\min(b,m-b)\ge cm/\log m$.
- **Extra assumption (A):** $O$ contains no second huge block. By route 21 Cor 16.3 there are $O(\log m)$ huge blocks; the general case needs iterating over them, which I do not do.

## 9. Three families

Fix a slice $F_T=\{x_T=1_T,\ x_O=0\}$ with $T\subseteq B$, $\lvert T\rvert=4$, chosen as in route 21 Lemma 19.2 (so the larger class of $y$-edges must be covered). Define:
- $\mathcal C_B$: the **$B$-correctors**, non-carrier terms covering at least one required $y$-edge on $F_T$;
- $\mathcal C_O$: terms meeting the face $F'=\{x_B=0\}$;
- $\mathcal R_{oo}$: terms meeting the odd–odd sector $S_{oo}$;
- $\mathcal D=\mathcal C_B\cap\mathcal C_O$: the **double terms**.

**Lemma 9.1 (Proved).**
- (a) $\lvert\mathcal C_B\rvert\ge b-5$ if $B$ is odd-coset, single-carrier or monochromatic (my Prop 2.1; route 21 Lemma 19.2). Otherwise $\lvert\mathcal C_B\rvert\ge E_c/\tfrac{b-4}2\ge\tfrac{b-5}2$.
- (b) $\lvert\mathcal C_O\rvert\ge f(m-b)\ge\tfrac{m-b}2$ (restriction to $F'$).
- (c) $\lvert\mathcal R_{oo}\rvert\ge\gamma(b,m-b)\ge\tfrac m2-1$ (Lemma 6.1).
- (d) With $r\le(\tfrac12+\epsilon)m$: $\lvert\mathrm{pure}\rvert\le r-\gamma\le\epsilon m+1$. So all but $\epsilon m+1$ terms lie in $\mathcal R_{oo}$.
- (e) A double term's direction space contains $v=p+q$ with $p=1_T+e_i+e_j$ ($x_O=0$) and $q\in F'$. So $\lvert v_B\rvert=6$ and $v_O=q_O$ has even weight: a "weight-6 zipper". Double terms lie in $S_{ee}$ and are either pure (at most $\epsilon m+1$ of them, by (d)) or mixed. Call the mixed ones **triple terms**: they meet $F_T$, $F'$ and $S_{oo}$.

## 10. The conditional closure

**Theorem 10.1 (Proved modulo route 21's refereed steps).** Under (A) (with large blocks in $O$ of size $\le c\,m/\log^2m$), suppose the number of triple terms is $\le\eta m$. Then
$$r\ \ge\ \Big(\tfrac12+\frac{c'}{\log^2m}\Big)m\quad\text{whenever }\eta\le\frac{c''}{\log^2m}.$$

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=c'/\log^2m$. By Lemma 9.1(e), $\lvert\mathcal D\rvert\le\eta m+\epsilon m+1=:\eta'm$.
1. **Monochromatic / single / odd-coset $B$.** $r\ge\lvert\mathcal C_B\cup\mathcal C_O\rvert\ge(b-5)+\tfrac{m-b}2-\eta'm=\tfrac m2+\tfrac b2-5-\eta'm>(\tfrac12+\epsilon)m$, since $b\ge cm/\log m\gg\eta'm$. Contradiction.
2. **Bichromatic $B$: $\mathcal C_B$ is near-tight.** $\lvert\mathcal C_B\rvert\le r-\lvert\mathcal C_O\rvert+\lvert\mathcal D\rvert\le\tfrac b2+(\epsilon+\eta')m$. The deficiency count of route 21 Thm 19.3 step 1 gives
$$\sum_{j\in\mathcal C_B}\Big(\tfrac{b-4}2-\mathrm{cov}_j\Big)\le\tfrac{b-4}2\big((\epsilon+\eta')m+O(1)\big).$$
   So at most $2(\epsilon+\eta')m+O(1)$ $B$-correctors have $\mathrm{cov}_j<\tfrac{b-4}4$. All others have dimension $\ge\tfrac{b-4}4-1$ (route 21 Lemma 19.1).
3. **$\mathcal C_O$ is near-tight.** $\lvert\mathcal C_O\rvert\le r-\lvert\mathcal C_B\rvert+\lvert\mathcal D\rvert\le\tfrac{m-b}2+(\epsilon+\eta')m+3$. Restricted to $F'$, these terms decompose $D^{O}_2+\gamma\delta_0$. Their classes are blocks inside $O$: pair-blocks and large blocks of size $\le s_0=cm/\log m$, by (A).
   - The coverage count of route 21 Lemma 16.1 / Prop 12.2(b), inside $O$, gives $\sum_{k\in\mathcal C_O}c_k\ge\binom{m-b}2-\lvert\mathcal C_O\rvert\tfrac{m-b}2-2s_0(m-b)$.
   - Let $m'=m-b$, $\delta=\epsilon+\eta'$, and let $\ell$ be the number of face terms with $c_k<m'/4$. Since $c_k\le m'/2$,
   $$\sum_kc_k\ \le\ \lvert\mathcal C_O\rvert\tfrac{m'}2-\ell\tfrac{m'}4 .$$
   - Comparing with the lower bound gives $\ell\le4\delta m+8s_0+O(1)$.
   - All other face terms have dimension $\ge c_k\ge m'/4$.
4. **Few low terms.** Terms outside $\mathcal C_B\cup\mathcal C_O$ number $\le r-\lvert\mathcal C_B\cup\mathcal C_O\rvert\le\delta m+3$. Combining this with 2 and 3, the terms of dimension $<\tfrac s5$ (carriers have dimension $\ge b-1$) number at most $X:=O(\delta m+s_0)$.
   - The disjoint windows of width $g=2\log_2r+6$ in $[D_0,\tfrac s5)$ number $\ge\tfrac s{11\log_2m}\ge\tfrac{cm}{11\log^2m}$.
   - An empty window exists if $X<\tfrac{cm}{11\log^2m}$. This needs $\epsilon,\eta'\le c'''/\log^2m$, and (A) with large blocks in $O$ of size $s_0\le c'''m/\log^2m$.
5. **Finish.** This is route 21 Thm 19.3 steps 4–6 verbatim:
   - the terms above the window are far (the Fact), so the Gershgorin step gives $\lambda_{\min}\ge\tfrac12$;
   - their mass on the supports of the $\le X$ low terms is $\le2^{-6}$;
   - the low terms cover $\le X\cdot m\ll N$ edges;
   - fidelity on the remaining $\ge N/2$ edges then forces $\Omega(m^2)$ high terms, a contradiction.
   
   (Route 66's Thm 4.1 variant, with cross edges only, is not needed, since $X$ is small.) $\square$

**Remark 10.2 (the induction at scale $1/\log^2$).** Route 21 §18 goes through with $\varphi(x)=\tfrac x2+\tfrac{cx}{\log^2x}$:
- moves are unaffected;
- case (b) and (G1) give the stronger $1/\log$;
- case (c) is now handled by Thm 10.1 directly, with no split lemma needed.

**So, modulo (A) and the triple-term bound, $\chi(D^n_2)\ge\tfrac n2+\Omega(n/\log^2n)$.**

## 11. What is left: triple terms

**Corollary 11.1 (Proved).** Under (A), a counterexample to Theorem 10.1's conclusion has at least $c''m/\log^2m$ **triple terms**. These are classless-on-$B$ terms whose supports meet:
- the $B$-slice $F_T$, at weight-6 points $1_T+e_i+e_j$;
- the $O$-face $\{x_B=0\}$;
- the cross sector $S_{oo}$.

So their direction spaces contain simultaneously:
- a weight-6-on-$B$ zipper $(1_T+e_i+e_j,\ q_O)$;
- an odd–odd vector of weight $\ge4$.

In the bichromatic case they also cover required $y$-edges on the slice.

**Why I could not exclude them.**
- Each triple term is a single term doing three jobs at once: $B$-junk correction, $O$-face coverage, cross-edge coverage.
- The three counts (b/2, (m−b)/2, m/2) are each tight at $r\approx m/2$ only because of the overlaps, so they cannot be excluded by counting (compare Part 2).
- An exclusion needs a *value* argument. On $F_T$ the correctors must reproduce the carriers' junk values $-h$ exactly (route 21 Lemma 19.2), while on $F'$ the same term's values must fit the $O$-face target. Both traces are cosets of one direction space, related by the weight-6 zipper $v$, so the phases on the two faces are linked by the stabilizer shift formula. Showing this link is incompatible with near-perfect matchings on both sides is the concrete open step.

**Consistency.**
- $D^4_2$ and $D^5_2,D^6_2$ have no proper huge block, so nothing is claimed.
- Tilings are cross-killed.
- No known construction has triple terms, so nothing known is contradicted.

## Summary 4

- **Target changed, as the induction allows.** Case (c) needs only $r\ge g(m)$, not superadditivity. I prove near-tightness forces high dimension via **three families**:
  - $B$-slice correctors (at least $\tfrac{b-5}2$, or $b-5$);
  - $O$-face terms (at least $f(m-b)$);
  - cross-sector terms (at least $\gamma\ge\tfrac m2-1$).
  
  Pure terms are at most $\epsilon m+1$.
- **Theorem 10.1 (Proved modulo route 21's refereed steps; extra assumption (A): no second huge block in $O$, large blocks there $\le cm/\log^2m$).** Suppose the number of *triple terms* (meeting the $B$-slice, the $O$-face and the cross sector) is $\le cm/\log^2m$. Then $r\ge(\tfrac12+c'/\log^2m)m$.
  - Monochromatic, single-carrier and odd-coset huge blocks are closed outright (gain $\tfrac b2$).
  - Bichromatic ones: near-tightness of both corrector families forces all but $O(m/\log^2m)$ terms to dimension $\ge s/5$. An empty window then exists, and route 21 Thm 19.3 steps 4–6 finish.
- **Remark 10.2.** With the $1/\log^2$ version of route 21's induction, this would give $\chi(D^n_2)\ge\tfrac n2+\Omega(n/\log^2n)$, **modulo (A) and the triple-term bound.**
- **Open (Cor 11.1).** Exclude $\ge cm/\log^2m$ triple terms. These are classless-on-$B$ terms carrying both a weight-6 zipper (linking the $B$-slice to the $O$-face) and an odd–odd direction. Counting cannot exclude them. The concrete step is a value argument: the stabilizer shift formula links a triple term's phases on $F_T$ (where it must reproduce the carriers' junk) and on $F'$ (where it must fit the $O$-face target).
- **Division with route 66.**
  - Route 66's Cor 4.2 needs an empty window among cross-covering terms; Thm 10.1 supplies it whenever triple terms are few.
  - Route 66's multi-scale step would instead make windows unnecessary.
  - The two are complementary: a counterexample must have both $\gtrsim m/\log^2m$ triple terms and a dense dimension profile.

---

# Part 5: triple terms are not needed — a coverage-slack identity closes the unique-huge-block case

## 12. Why the per-term value argument is the wrong tool (Proved remarks)

1. The traces of a term on $F_T=\{x_T=1_T,x_O=0\}$ and on $F'=\{x_B=0\}$ are cosets of **different** direction spaces, $U\cap\mathbb F_2^{B\setminus T}$ and $U\cap\mathbb F_2^{O}$. They are linked only through one vector $v=p+q$, and $U\supseteq(U\cap\mathbb F_2^{B\setminus T})\oplus(U\cap\mathbb F_2^O)\oplus\langle v\rangle$. The shift formula ties the phases at $x$ and $x+v$, but $x+v\notin F_T\cup F'$ except at the two base points. So it gives one scalar relation per term, not a functional constraint.
2. The slice identity "correctors reproduce $-h$ on $F_T$" constrains only the **sum** of the correctors. Any single corrector's phases can be compensated by the others. So no per-term contradiction is available, and "at most $O(1)$ triple terms per $T$" cannot follow from values alone.
3. What *does* survive is additive: the dimension bound $\dim U\ge\dim(U\cap\mathbb F_2^{B\setminus T})+\dim(U\cap\mathbb F_2^O)$. A term that is near-perfect on both sides has dimension $\ge\tfrac b4+\tfrac{m-b}4-O(1)$. So double duty makes a term **high**, which is harmless for the window argument.

This suggests bypassing triple terms: force high dimension by a **global coverage-slack identity** instead of per-family tightness.

## 13. The coverage-slack identity

Setting: case (c), a move-free block-coherent decomposition with $r\le(\tfrac12+\epsilon)m$ and a **unique** block $B$ of size $>s_1:=c_1m/\log^2m$ ("huge", at route 21's original threshold). All other blocks have size $\le s_1$. Write $m'=m-b$, with $c_3m/\log m\le m'$ (otherwise route 21's Thm 19.3 (G1) applies) and $b>s_1$.

**Lemma 13.1 (Proved).** Let $\mathcal N$ be the non-carriers of $B$ (all but $\le2$ terms), $c_k$ the number of active pair-blocks of term $k$ inside $O$ (so $c_k\le m'/2$), and $\delta_k:=\tfrac{m'}2-c_k\ge0$. Let $V_B$ be the number of edges inside $B$ at which the carriers' sum is $\ne1$. Then
$$0\ \le\ \sum_{k\in\mathcal N}\delta_k\ \le\ S:=\frac{b(b-m')}4-V_B+\epsilon m\,\frac{m+m'}2+2s_1m'+O(m).$$

*Proof.*
1. **What non-carriers must cover.** Every edge where the carriers do not already give exactly 1 lies in some non-carrier support. By Lemma 1.1 of Part 1, carriers cover no cross edge $B\times O$ in type (i). A carrier of type (ii) would make $B$ singly carried; that case is handled in 13.2. Carriers cover $\le O(m)$ edges inside $O$ (their active pair-blocks and a matching). So the non-carriers must cover
$$E_{nc}\ \ge\ V_B+bm'+\tbinom{m'}2-O(m)$$
   edges.
2. **What each non-carrier can cover.** By route 21's Lemma 4.4 / Prop 12.2(a), with $B$'s vertices singletons, $e_k\le c_k+\tfrac m2+x_k$. Here $x_k$ is the excess from active blocks of size $3..s_1$ inside $O$, and $\sum_kx_k\le2s_1m'$ (route 21 Lemma 16.1, since those blocks have total size $\le m'$).
3. **Combine.** $\sum_{\mathcal N}(c_k+\tfrac m2)\ge E_{nc}-2s_1m'$, and $\lvert\mathcal N\rvert\le r\le(\tfrac12+\epsilon)m$. So
$$\sum\delta_k=\lvert\mathcal N\rvert\tfrac{m'}2-\sum c_k\ \le\ (\tfrac12+\epsilon)m\tfrac{m+m'}2-E_{nc}+2s_1m' .$$
4. **Evaluate.** $\tfrac m2\cdot\tfrac{m+m'}2-bm'-\tfrac{m'^2}2=\tfrac14(m-m')(m-2m')=\tfrac{b(b-m')}4$. $\square$

**Corollary 13.2 (low terms are few).** At most $4S/m'$ non-carriers have $c_k<m'/4$. All others have dimension $\ge c_k\ge m'/4$, since each active pair-block contributes an independent direction.

## 14. Theorem: the unique-huge-block case closes

**Theorem 14.1 (Proved modulo route 21's refereed window-and-fidelity steps; constants not optimised).** There are $c,c'>0$ such that, for large $m$, every move-free block-coherent decomposition of $\psi_\gamma$ with exactly one block of size $>c_1m/\log^2m$ satisfies
$$r\ \ge\ \Big(\tfrac12+\frac{c'}{\log^3m}\Big)m .$$

*Proof.* Put $\epsilon=c'/\log^3m$ and suppose $r\le(\tfrac12+\epsilon)m$. If $m'\le c_3m/\log m$, route 21 Thm 19.3 already contradicts this. So assume $m'\ge c_3m/\log m$. We show $S$ is small, then conclude by windows.

- **(a) $B$ not doubly carried** (single type-(i) carrier, type-(ii) carriers only, or an odd coset). By Prop 2.1(i), $r\ge b-3$, so $b\le(\tfrac12+\epsilon)m+3$.
  - If there is no type-(i) carrier, every edge inside $B$ needs non-carriers, so $V_B=\binom b2$. Then $S\le\tfrac{b(b-m')}4-\tfrac{b^2}2+\epsilon m^2+O(s_1m)=-\tfrac{bm}4+\ldots<0$ (since $b>s_1\gg\epsilon m$). **Contradiction.**
  - With one type-(i) carrier, a possible type-(ii) carrier adds $\le bs_1$ cross edges. Then $S\le\tfrac{b(b-m')}4+\epsilon m^2+O(bs_1)$, with $b-m'=2b-m\le2\epsilon m+6$.
- **(b) Monochromatic sieve pair.** Prop 2.1(ii): $r\ge b-3$, so again $b-m'\le2\epsilon m+6$ and $S\le O(\epsilon m^2+s_1m)$.
- **(c) Bichromatic sieve pair**, colour classes $p\le q$, $p+q=b$.
  - Prop 2.1(iii): $r\ge q-3$, so $q\le(\tfrac12+\epsilon)m+3$ and $p=b-q\ge\tfrac{b-m'}2-\epsilon m-3$.
  - The carriers vanish on one edge class of $B$, the within-colour or the cross-colour edges. Either class has $\ge pq-b/2$ edges. So $V_B\ge pq-\tfrac b2\ge\tfrac b2\big(\tfrac{b-m'}2-\epsilon m-3\big)-\tfrac b2$.
  - Hence $S\le\tfrac{b(b-m')}4-V_B+\epsilon m^2+O(s_1m)\le O(\epsilon m^2+s_1m)$. (If $b\le m'$ then $\tfrac{b(b-m')}4\le0$ directly.)
- **(d) $b\le m'$, any carrier type.** $\tfrac{b(b-m')}4\le0$ and $V_B\ge0$, so $S\le\epsilon m^2+O(s_1m)$.

**In all cases $S=O(\epsilon m^2+s_1m+m)$.** By Cor 13.2, the non-carriers with $c_k<m'/4$ number at most $X:=O(\epsilon m^2/m'+s_1+m/m')$. With $m'\ge c_3m/\log m$:
$$X=O\Big(\epsilon m\log m+\frac m{\log^2m}\Big).$$

**Window.** All terms except the $\le X$ low non-carriers and the $\le2$ carriers have dimension $\ge m'/4$.
- The disjoint windows of width $g=2\log_2r+6$ in $[D_0,m'/4)$ number $\ge\tfrac{m'}{9\log_2m}\ge\tfrac{c_3m}{9\log^2m}$.
- With $\epsilon\log m\le c/\log^2m$ (i.e. $\epsilon=c'/\log^3m$) and $c_1$ small against $c_3$, we get $X+2<\tfrac{c_3m}{9\log^2m}$, so some window is empty.

**Finish.** Route 21 Thm 19.3 steps 4–6 (Verified by route 56 in their Thm 14.1 form):
- terms above the window have dimension $>D_0$, so they are far (the Fact), and Gershgorin gives $\lambda_{\min}\ge\tfrac12$;
- their mass on the supports of the terms below the window is $\le r^22^{-g}\le2^{-6}$;
- the terms below the window are the $\le X$ low non-carriers, covering $\le X\cdot m=o(N)$ edges, plus possibly the two carriers, covering $\le\binom b2$ edges inside $B$;
- in cases (a)–(c) $b\le(\tfrac12+\epsilon)m+3$, and in case (d) $b\le m/2$, so $\binom b2\le N/4+O(\epsilon m^2)$;
- so $\ge N/2$ edges avoid all low supports, and fidelity there gives $\lvert H\rvert=\Omega(m^2)$. This contradicts $r=O(m)$. $\square$

**Remarks.**
- No triple-term bound, no (SL$_\kappa$) and no value argument is used. The high structure comes from the **coverage slack** $S$: the identity $\tfrac m2\cdot\tfrac{m+m'}2-bm'-\tfrac{m'^2}2=\tfrac{b(b-m')}4$ is exactly compensated by either the slice bound ($b\le\tfrac m2+\epsilon m$) or the bichromatic vanishing edges ($V_B\ge b(b-m')/4$).
- The gain $1/\log^3$ comes from the worst range $m'\approx c_3m/\log m$ (factor $m/m'$ in $X$). For $m'=\Theta(m)$ it is $1/\log m$.
- **Consistency:** $D^5_2$ and $D^6_2$ have $b=m$ (so $m'=0$), which is (G1), not this case.

## 15. Removing (A): several huge blocks

With the huge threshold $c_1m/\log^2m$ there are $h\le\log^2m/c_1$ huge blocks $B_1,\dots,B_h$. Lemma 13.1 generalises; each non-carrier sees all huge blocks as singletons. The new feature is **product carriers**: a type-(ii) carrier of $B_i$ matched with $B_j$ covers all $b_ib_j$ edges $B_i\times B_j$ at once.
- **Without product carriers (Sketch).** The identity becomes
$$S=\tfrac m2\cdot\tfrac{m+m_0}2-\big(N-\textstyle\sum_i\binom{b_i}2\big)-\ldots+\sum_iV_{B_i},$$
  where $m_0$ is the non-huge part. Each huge block $B_i$ contributes, via its own slice bound ($r\ge q_i-3$) or its vanishing edges, the same compensation as in §14. I expect the same conclusion with an extra factor $h$ in $X$. That costs one more $\log^2$ in the gain. Not written out.
- **With product carriers (open, and genuinely different).** Model: two blocks $B_1,B_2$ of size $m/2$, carriers $t_1$ (type (i) on $B_1$), $t_2$ (type (i) on $B_2$), $t_3$ (product $B_1\times B_2$).
  - The carriers cover **every** edge, so $E_{nc}\approx0$ and the coverage slack gives nothing.
  - Each $B_i$ is singly carried internally, so its slice needs $\ge b_i-5=m/2-5$ correctors.
  - $t_3$'s odd–odd junk needs $\ge\gamma(m/2,m/2)-1\approx m/2$ correctors in $S_{oo}$.
  - All three corrector families can be shared (mixed terms), so counting gives only $r\ge m/2+O(1)$.
  - Moreover the point-slice correctors of a single-term region need only logarithmic dimension (one point per slice), so the window argument is unavailable.
  
  **This two-block product configuration is the precise remaining obstruction to removing (A).** Deciding it needs either a junk-cost bound for single-term regions (route 26 again) or a proof that sharing correctors across $B_1$, $B_2$ and $S_{oo}$ is impossible.

## Summary 5

- **The per-term value argument is the wrong tool (§12):**
  - a term's traces on $F_T$ and $\{x_B=0\}$ are cosets of *different* direction spaces, linked by a single vector;
  - the slice identity constrains only sums of correctors;
  - so "$O(1)$ triple terms per $T$" cannot follow from phases.
  
  What survives is additive: double duty forces dimension $\ge\tfrac b4+\tfrac{m-b}4$, which is harmless.
- **Coverage-slack identity (Lemma 13.1, Proved).** Non-carriers' pair-block deficits satisfy
$$\sum_k\big(\tfrac{m'}2-c_k\big)\le\tfrac{b(b-m')}4-V_B+\epsilon m^2+O(s_1m).$$
  The term $\tfrac{b(b-m')}4$ is exactly cancelled by the slice bound ($b\le\tfrac m2+\epsilon m$ for monochromatic or single carriers) or by the bichromatic vanishing edges ($V_B\ge pq\ge b(b-m')/4-O(\epsilon m^2)$).
- **Theorem 14.1 (Proved modulo route 21's refereed window/fidelity steps).** Every move-free block-coherent decomposition with **exactly one** huge block (size $>c_1m/\log^2m$) has $r\ge(\tfrac12+c'/\log^3m)m$.
  - This closes case (c) under (A) **without** the triple-term bound, (SL$_\kappa$) or any value argument.
  - Combined with route 21's cases (a), (b) and (G1) (Thm 19.3), the induction at scale $\varphi(x)=\tfrac x2+\tfrac{cx}{\log^3x}$ gives **$\chi(D^n_2)\ge\tfrac n2+\Omega(n/\log^3n)$ for every decomposition path whose move-free residuals have at most one huge block.** That is exactly route 69's "(T)" input for route 63.
- **Removing (A) (§15).**
  - Several huge blocks *without product carriers* should go the same way (Sketch; extra $\log^2$ loss).
  - **The remaining obstruction is product carriers**: e.g. two half-size blocks with carriers covering $K_{B_1}$, $K_{B_2}$ and $B_1\times B_2$ with three terms. There coverage slack vanishes, all three corrector families can be shared, and single-term regions give only logarithmic dimensions. This needs a junk-cost bound for single-term regions, or a no-sharing lemma.

**Note on (DL) and route 56 Prop 30.1 (added after the coordinator's message).**
- Route 56 Prop 30.1 (no single mixed term is obstructed by the shift formula) agrees with §12 here: per-term value arguments cannot work.
- In the unique-huge-block case, Cor 13.2 plus the case analysis of Thm 14.1 give a **stronger form of (DL)**: all but $X+2=O(\epsilon m\log m+m/\log^2m)$ terms have dimension $\ge m'/4\ge c_3m/(4\log m)$, far above $2\log_2(2r)$, when $r\le(\tfrac12+\epsilon)m$. This is exactly the per-term coverage route: the pair-block deficits $\tfrac{m'}2-c_k$ are globally bounded by the slack $S$.
- So (DL) is now needed only for the multi-huge-block product-carrier configuration of §15. There the coverage slack vanishes and the question is genuinely one of junk cost. This is the configuration to hand to route 56's (DL) attack.

---

# Part 6: several large blocks without thick products — full proof, and the exact residual

Route 64 (`64-G2.md` Thms 1.1, 2.3, 3.2, Prop 4.1, Cor 3.3) states the same result; I found it after starting. Below is an **independent full proof** in the coverage-slack formalism of Lemma 13.1, for the referee to compare. It has two refinements:
- the vanishing edges $V_i$ are kept for **every** block, not only the dominant one;
- dimension is taken from covered edges (route 64 Lemma 2.1) rather than from pair-blocks. This improves my Thm 14.1's gain from $1/\log^3$ to $1/\log$.

## 16. The multi-block coverage-slack theorem

**Setting.** A move-free, block-coherent decomposition of $\psi_\gamma$ ($\lvert\gamma\rvert=O(m)$, even terms). Large blocks (size $\ge3$) are $B_1,\dots,B_t$ with $b_i=\beta_im$, $S=\sum\beta_i$, $Q=\sum\beta_i^2$. Each is active in $\le2$ terms (Lemma 15.1).
- A **product piece** is a type-(ii) piece $A\times A'$ of one term matching two large blocks.
- It is **thin** if $\min(\lvert A\rvert,\lvert A'\rvert)\le s_1:=c_1m/\log m$, **thick** otherwise.

**Hypothesis (NT): no thick product piece.**

Let $V_i$ be the set of edges inside $B_i$ at which the sum of $B_i$'s active terms is $\ne1$. Let $E^\ast$ be the set of edges not inside any large block, together with $\bigcup_iV_i$.

**Lemma 16.1 (capacity; Proved).** For every term $k$, let $e^\ast_k$ be the number of $E^\ast$-edges in its support, excluding within-class edges of large blocks. Then
$$e^\ast_k\le c_k+\tfrac m2+X_k,$$
where $c_k\le\tfrac{(1-S)m}2$ counts its active pair-blocks and $\sum_kX_k\le4m+2s_1m$. Every $E^\ast$-edge is counted by some term.

*Proof.* By Lemma 4.4, term $k$'s edges are within-class edges (type i) or products over a matching of its parts.
- **Pieces with only pair-blocks and singletons:** charge 2 per active pair-block and $\tfrac12$ per singleton, giving $\le c_k+\tfrac m2$. $B_i$-vertices are singletons in every term not active on $B_i$, so the $V_i$-edges covered by such terms are among these $1\times1$ pieces.
- **Pieces "large $\times$ ($\le2$)":** $\le2\lvert A\rvert$ edges, and each large block lies in $\le1$ piece in each of its $\le2$ active terms, so these total $\le4m$.
- **Thin products:** $\le\lvert A\rvert s_1$ each, $\le2s_1m$ in total.
- **Coverage.** An $E^\ast$-edge outside the large blocks has target value 1, so it lies in some support. A $V_i$-edge is not correctly supplied by $B_i$'s active terms, so some term covers it as a $1\times1$ piece. $\square$

**Lemma 16.2 (slack identity; Proved).** Put $\sigma_k:=\tfrac{(2-S)m}2+X_k-e^\ast_k\ge0$. If $r\le(\tfrac12+\epsilon)m$, then
$$\sum_k\sigma_k\ \le\ \frac{(2Q-S)m^2}4-\sum_i\lvert V_i\rvert+\epsilon m^2+(5+2s_1)m .$$

*Proof.* $\sum\sigma_k=r\tfrac{(2-S)m}2+\sum X_k-\sum e^\ast_k\le r\tfrac{(2-S)m}2+(4+2s_1)m-\lvert E^\ast\rvert$. Also $\lvert E^\ast\rvert\ge N-\sum\binom{b_i}2+\sum\lvert V_i\rvert\ge\tfrac{(1-Q)m^2-m}2+\sum\lvert V_i\rvert$. Finally $\tfrac{2-S}4-\tfrac{1-Q}2=\tfrac{2Q-S}4$. $\square$

(With one block this is exactly Lemma 13.1: $(2Q-S)m^2/4=\beta(2\beta-1)m^2/4=b(b-m')/4$.)

**Lemma 16.3 (dimension from coverage; route 64 Lemma 2.1, re-derived).** Under (NT), a term with $e^\ast_k-(\text{thin-product edges})\ge m/16$ has dimension $\ge m/64-1$.

*Proof.* By route 23 Lemma 3.1(b), the dimension is $\ge\sum_{\rm pieces}(\lvert A\rvert+\lvert A'\rvert-1)-1$.
- A pair/singleton piece has $\le4$ edges and contributes $\ge1$.
- A "large $\times\le2$" piece has $\le2\lvert A\rvert$ edges and contributes $\ge\lvert A\rvert$.
- A type-(i) term's pair-block edges contribute 1 each. $\square$

**Theorem 16.4 (Target T under (NT); Proved modulo route 21's refereed window/fidelity steps).** There are $c,c_1,m_0>0$ such that for $m\ge m_0$ every move-free block-coherent decomposition satisfying (NT) has
$$r\ \ge\ \Big(\tfrac12+\frac c{\log m}\Big)m .$$

*Proof.* Suppose $r\le(\tfrac12+\epsilon)m$ with $\epsilon=c/\log m$. Put $\Phi:=\sum_k\sigma_k\ge0$. Note $2Q-S=\sum_i\beta_i(2\beta_i-1)$: only a block with $\beta_i>\tfrac12$ contributes positively, and there is at most one; call it $B_1$ if it exists.

1. **Spread case: $S-2Q\ge C/\log m$.** Then Lemma 16.2 gives $\Phi\le-\tfrac{Cm^2}{4\log m}+\epsilon m^2+O(s_1m)<0$ for $c,c_1\ll C$. **Contradiction.**
2. **Dominant block: $\beta_1\ge\tfrac12+C/\log m$.** Classify $B_1$ as in Prop 2.1.
   - **Single-term region, monochromatic, or not doubly carried:** Prop 2.1(i)/(ii) gives $r\ge b_1-3>(\tfrac12+\epsilon)m$. **Contradiction.**
   - **Odd coset:** $\lvert V_1\rvert=\binom{b_1}2$ and $\Phi\le\tfrac{\beta_1(2\beta_1-1)m^2}4-\tfrac{\beta_1^2m^2}2+\ldots=-\tfrac{\beta_1m^2}4+\ldots<0$. **Contradiction.**
   - **Bichromatic, classes $p\le q$:** Prop 2.1(iii) gives $q\le(\tfrac12+\epsilon)m+3$. So $p\ge\tfrac{(2\beta_1-1)m}2-\epsilon m-3$ and $\lvert V_1\rvert\ge pq-\tfrac{b_1}2\ge\tfrac{\beta_1(2\beta_1-1)m^2}4-O(\epsilon m^2+m)$. Hence **$\Phi=O(\epsilon m^2+s_1m+m)$.**
3. **Balanced case: $\lvert S-2Q\rvert<C/\log m$ and no block with $\beta\ge\tfrac12+C/\log m$.** Directly $\Phi\le\tfrac{Cm^2}{4\log m}+\epsilon m^2+O(s_1m)$.
4. **Tightness gives few under-used terms (cases 2-bichromatic and 3).**
   - A term with $e^\ast_k<m/8$ has $\sigma_k\ge\tfrac m2-\tfrac m8=\tfrac{3m}8$ (since $S\le1$).
   - So the under-used terms number $\le\tfrac{8\Phi}{3m}=O\big((C+c)\tfrac m{\log m}+s_1\big)$.
   - Terms whose $e^\ast$ is mostly thin-product edges number $\le2s_1m/(m/16)=32s_1$.
   - All other terms have dimension $\ge m/64-1$ (Lemma 16.3).
   - Let $\mathcal U$ be the under-used and thin-dominated terms: $\lvert\mathcal U\rvert=O((C+c+c_1)m/\log m)$.
5. **Empty window.** $[D_0,m/64-1)$ contains $\ge m/(140\log_2m)$ disjoint windows of width $g=2\log_2r+6$. For $C,c,c_1\le10^{-4}$ one of them contains no term's dimension. Split at it into $L$ (below) and $H$ (above); $L\subseteq\mathcal U$.
6. **Finish (route 21 Thm 19.3 steps 4–6, as refereed).**
   - $H$ terms have dimension $>D_0$, so they are far (the Fact), and $\lambda_{\min}(G_{HH})\ge\tfrac12$.
   - $\mu_H\le r^22^{-g}\le2^{-6}$, so $\lVert c_H\rVert^2\le2.07(N+\lvert\gamma\rvert^2)$.
   - **Edges avoiding $L$'s supports.**
     - $L$-terms cover $<m/8+X_k$ $E^\ast$-edges each, $o(m^2)$ in total.
     - Within-class edges of large blocks can be covered by $L$-terms only for blocks active in an $L$-term. Such a term has dimension $<m/64$, so the block has size $<m/64$, and these contribute $\le2\sum_{b<m/64}\binom b2\le m^2/64$.
     - Blocks active only in $H$-terms do not reduce $E'$, since $E'$ is defined against $L$'s supports.
     - So $\lvert E'\rvert\ge N-m^2/64-o(m^2)\ge N/2$.
   - Fidelity gives $\lvert H\rvert=\Omega(m^2)$, contradicting $r=O(m)$. $\square$

**Remarks.**
- **Relation to route 21 and my Thm 14.1.** Route 21's Thm 20.2 ($M_H\le(\tfrac12+c/\log m)m$) and my Thm 14.1 (one huge block) are special cases. Thm 16.4 needs neither the huge/large distinction nor any bound on the number of blocks.
- **The gain is $1/\log m$ everywhere.** Dimension comes from covered edges, so the $m/m'$ loss of my Part 5 disappears.
- **Near-global blocks** ($b\ge m-c_3m/\log m$) are covered too, via the bichromatic branch or the slice contradiction. Route 21's Thm 19.3 is thus not needed as a separate case, though it is consistent.
- **Checks.**
  - $D^5_2$, $D^6_2$: one block $[m]$, monochromatic, so the slice bound applies at $b=5,6$. The theorem is asymptotic and claims nothing at $m\le m_0$.
  - Tilings are cross-killed before this point.

## 17. The exact residual for Target T

Collect what is now proved, all within move-free block-coherent decompositions:
- (i) no large block of size $\ge3$ beyond pair-blocks: route 21 Thm 14.1 (refereed);
- (ii) blocks all $\le c_1m/\log m$: route 21 Thm 16.2 (refereed form, route 56 §9);
- (iii) (NT), any number and sizes of blocks: Thm 16.4 here (= route 64 Cor 3.3 + Prop 4.1);
- (iv) near-global block: route 21 Thm 19.3 (refereed, route 62);
- (v) thick products with $S\le\tfrac12-C/\log m$, or $\lvert S-2Q-2\pi\rvert<c_0/\log m$: route 64 Thms 7.1, 7.2 ($\pi$ = product-edge density);
- (vi) a block $A$ with $a\ge(\tfrac12-\eta)m$ that is single-carried on its region $R_A$: route 64 Prop 9.1 (Sketch).

**Theorem 17.1 (the residual; Proved as a consequence of (i)–(v), with (vi) as Sketch).** If Target T fails for some move-free block-coherent decomposition, then:
- (R1) some term has a **thick product piece** $A\times A'$ ($a,a'>c_1m/\log m$), and the product-edge density satisfies $2(Q+\pi)-S\ge c_0/\log m$, so in particular $S\ge\tfrac12+\Omega(1/\log m)$;
- (R2) **every block $A$ in a thick product is single-carried on its region.**
  - $A$'s two slots are the product and at most one type-(i) term, and the product vanishes on $R_A=\{x_{[m]\setminus A}=0\}$ ($\lvert x_{A'}\rvert=0$ is even).
  - So Prop 2.1(i) gives $r\ge a-3$, hence $a\le(\tfrac12+\epsilon)m+3$.
  - With (vi), in fact $a<(\tfrac12-\eta)m$.
  - If both slots are products, $A$'s internal edges need $\ge a-1$ matching terms: the same bound.
- (R3) hence the large blocks carrying thick products each have size in $(c_1m/\log m,\ (\tfrac12-\eta)m)$, while the large blocks together cover $\ge(\tfrac12+\Omega(1/\log m))m$ vertices.

**The model** is route 64's **split two-block sieve**:
- $A\sqcup A'$ with $a,a'\approx0.45m$;
- one type-(i) carrier with classes $A,A'$ and one thick product $A\times A'$;
- correctors that must decompose three junk functions $g_A$, $g_{A'}$, $g_\times$ on $R_A$, $R_{A'}$ and the $(A,A')$ odd–odd sector (route 64 Lemma 12.1);
- plus coverage of the remaining $\approx0.1m$ vertices.

What is needed is route 64's **Conjecture 13.2** (joint face-junk rank; superadditivity of junk ranks over the three regions). Per-term value arguments are excluded (route 56 Prop 30.1, route 64 Lemma 13.1, my §12).

**Counts in the model (for orientation, Proved).**
- The $R_A$ and $R_{A'}$ slices each need $\ge a-5$ and $\ge a'-5$ correctors (single-term regions, Prop 2.1(i)).
- The grid needs $\ge\max(a,a')-O(1)$ (route 64 Lemma 6.1).
- The odd–odd sector needs $\ge\gamma(a,a')-1$.
- Target T needs only that these families are not almost entirely shared: $\lvert\mathcal C_A\cup\mathcal C_{A'}\rvert\ge(\tfrac12+c/\log m)m$ would do, since $a+a'\ge(\tfrac12+\Omega(1/\log m))m$.

## Summary 6

- **Theorem 16.4 (Proved modulo route 21's refereed window/fidelity steps; an independent proof of route 64's Cor 3.3 + Prop 4.1).** Every move-free block-coherent decomposition with **no thick product piece** has $r\ge(\tfrac12+c/\log m)m$, for any number and sizes of large blocks.
  - **Slack identity (Lemma 16.2):** $\sum_k\sigma_k\le\tfrac{(2Q-S)m^2}4-\sum_i\lvert V_i\rvert+\epsilon m^2+O(m)$, with $S=\sum\beta_i$, $Q=\sum\beta_i^2$, and $V_i$ the carrier-uncovered edges of block $i$. Only a block with $\beta>\tfrac12$ makes $2Q-S$ positive.
  - **Cases:**
    - spread ($S-2Q\ge C/\log m$): contradiction outright;
    - dominant block: slice bound (monochromatic/single) or vanishing edges $V_1\ge pq$ (bichromatic) cancel the positive term;
    - balanced: slack $O(m^2/\log m)$.
  - **Tightness** then leaves $O(m/\log m)$ under-used terms; the rest have dimension $\ge m/64$ (coverage-to-dimension, Lemma 16.3). Window plus fidelity finishes.
  - It subsumes route 21 Thm 20.2 and my Thm 14.1, with gain $1/\log m$ (my Part 5 had $1/\log^3$).
- **Theorem 17.1 (the exact residual for Target T).** Combining route 21 Thms 14.1, 16.2, 19.3, route 64 Thms 7.1, 7.2 (and Prop 9.1, Sketch) and Thm 16.4, Target T can fail only if:
  - (R1) a thick product piece exists and the configuration is product-dominated ($2(Q+\pi)-S\ge c_0/\log m$, so $S>\tfrac12$);
  - (R2) every block in a thick product is single-carried on its own region, hence has size $\le(\tfrac12+\epsilon)m+3$, and (with Prop 9.1) $<(\tfrac12-\eta)m$;
  - (R3) the large blocks nevertheless cover $\ge(\tfrac12+\Omega(1/\log m))m$ vertices.
- **Model: route 64's split two-block sieve.** What remains is route 64's Conj 13.2 (joint face-junk rank): the $A$-slice, $A'$-slice and grid/sector corrector families (each forced to size $\approx a$, $a'$, $\max(a,a')$) cannot be almost entirely the same terms. Per-term value arguments are ruled out (route 56 Prop 30.1, route 64 Lemma 13.1, §12 here).

