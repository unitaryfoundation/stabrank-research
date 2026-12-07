# auto-S45263-rewrite-frames

Agent E, run 88, claim S45263 (Q HIT). Reserved ids S46700-S46739.

## 01 Claim

**Card.** [[S45263]] (Q HIT): is $\xi(|Z|^{-1/2}\mathbf 1_Z)\le Ac^C$ for the complement $Z$ of $c$ pairwise disjoint subcubes (tiles) $T_1,\dots,T_c$ of $\mathbb F_2^n$, uniformly in $n$?

**Why this card.** By [[S45262]], HIT is equivalent to polynomial rank-extent for laminar subcube lists, a class case of [[S42120]] (priority high, with chains to S41800). HIT has no carded chain to a goal itself, so this is exploratory work in the brief's sense. The hypothesis: a polynomial frame method that settles HIT is a candidate for [[S42120]] on all subcube lists. The mechanism is that frames bound extent: a frame $U$ of $N$ states with Gram floor $\lambda$ gives $\xi(v)\le N\|v\|^2/\lambda$ for every $v$ in its span.

**Method.** Every attempt so far splits (single-coordinate splits, compatible-subcube splits [[S46101]]) or uses Fourier or Möbius expansions ([[S45266]], [[S45267]]). Here we rewrite instead: on a qubit, $|1\rangle=\sqrt2|{+}\rangle-|0\rangle$ expresses a letter through the two others. This is the multi-alphabet frame theorem [[S46381]]. For the hitting list $\{{+}^n,T_1,\dots,T_c\}$:
- an alphabet without ${+}$ letters, $e=\bar z$ for a point $z$, leaves the cube unexpanded;
- it expands $T_i$ into $2^{\mathrm{dist}(z,T_i)}$ words.

So one anchor $z$ gives $\xi(\psi_Z)\le N^3$ with $N=1+\sum_i2^{\mathrm{dist}(z,T_i)}$. Tiles far from every anchor need several alphabets, or splits.

## 02 The anchored expansion (run 88, notes)

**Exact form.** Fix an anchor $z$. The $2^n$ functions $[x_R=z_R]$, $R\subseteq[n]$, form a basis: they are the subcube words over the alphabet $\{z_q,{+}\}$. Every $f$ has a unique expansion $f=\sum_R\mu_z(R)[x_R=z_R]$, with
$$\mu_z(R)=\sum_{A\subseteq R}(-1)^{|R\setminus A|}f(z\oplus\mathbf 1_{[n]\setminus A})$$
(Möbius inversion over the agreement set $A$). For a tile $T$ with fixed set $F=F^0\sqcup F^1$, where $F^0$ agrees with $z$ and $F^1$ disagrees ($|F^1|=\mathrm{dist}(z,T)$), we get $\mathbf 1_T=\sum_{F^0\subseteq R\subseteq F}(-1)^{|R\cap F^1|}[x_R=z_R]$. So for $f=\mathbf 1_Z=1-\sum_i\mathbf 1_{T_i}$,
$$\mu_z(R)=[R=\emptyset]-\sum_i[F_i^0\subseteq R\subseteq F_i](-1)^{|R\cap F_i^1|},$$
and $\Lambda(\mathbf 1_Z)\le\Lambda_z:=\sum_R|\mu_z(R)|\,2^{(n-|R|)/2}$. This is the extent bound behind the single-anchor frame, without the loss from passing through a Gram floor.

**Cancellation is forced.** Small $R$ carry weight $2^{(n-|R|)/2}$, which is much larger than $\sqrt{|Z|}$ when $Z$ is sparse. So $\Lambda_z\le\mathrm{poly}(c)\sqrt{|Z|}$ needs $\mu_z(R)=0$ for most small $R$. Without cancellation, the cube term alone costs $2^{n/2}$.

**A single anchor is not enough.** If $Z$ is the complement of $c$ random points and $n\gg\log c$, every anchor is at distance about $n/2$ from most points. Each point then costs $(1+\sqrt2)^{n/2}$, so $\Lambda_z/\sqrt{|Z|}$ grows like $c\,(1.207)^{n/2}$. Subtracting the light tiles ($|T_i|\le K|Z|$) directly, at cost $\sqrt{|T_i|}$ each, removes this example. The mixed algorithm is: subtract the light tiles, then anchor the complement $Z'$ of the heavy tiles at the best $z\in Z'$.

**Numerics** (`anchor.py`, scratchpad only; $n=10,11$; best anchor over $z\in Z$):
- random disjoint tiles with $c=12$ and large $Z$: anchored ratio $\Lambda_z/\sqrt{|Z|}$ between $11$ and $18$, mixed ratio between $5$ and $8$;
- greedy near-tilings with $c=9,10,15$ and $|Z|=36,104,120$: anchored ratios $4.5$, $10.6$, $36$, mixed ratios $7.4$, $6.3$, $24$.

The prior LP found the subcube extent at most $2c+1$ on its families, so these ratios (whose squares bound $\xi$) are far from tight. The samples are too small to show a growth rate.

**Next.** Find which cancellations make $\mu_z(R)$ vanish for small $R$. A plausible form: $\mu_z(R)$ is a signed count of tiles whose interval $[F_i^0,F_i]$ contains $R$, and it vanishes when these tiles tile the subcube $\{x_R=z_R\}$ up to zeros. A proof would bound the number of $R$ with $\mu_z(R)\ne0$ and $|R|<n-\log_2|Z|$ for a good anchor $z$.

## 03 Disjointness, tile removal and the multiplicity of a split (run 89, notes)

**Disjointness is essential.** If the subcubes may overlap, the analogue of HIT fails. Then $Z$ is the solution set of a CNF with $c$ clauses. Take $n=2c$ and the $c$ subcubes $\{x_{2j-1}=x_{2j}=0\}$, so that $Z=\{01,10,11\}^c$ and $\psi_Z$ is the $c$-fold tensor power of $\phi=(|01\rangle+|10\rangle+|11\rangle)/\sqrt3$.
- Its product fidelity is at most $(3/4)^c$: stabilizer fidelity is multiplicative over factors of at most $3$ qubits, and $F(\phi)=3/4$, attained by $|{+}{+}\rangle$.
- Its extent is at least $\xi(\phi)^c$ by the same multiplicativity, and $\xi(\phi)>1$.

So [[S45265]] (product fidelity $1/(64c^4)$) and HIT both use disjointness. A recursion must keep the family disjoint at every step. In particular "$Z\setminus A$ is the zero set of the tiles and $A$" leaves the class.

**Signed tile removal keeps the class.** $\mathbf 1_Z=\mathbf 1_{Z\cup T_1}-\mathbf 1_{T_1}$, and $Z\cup T_1$ is the zero set of the $c-1$ disjoint tiles $T_2,\dots,T_c$. So $\Lambda(\mathbf 1_Z)\le\Lambda(\mathbf 1_{Z\cup T_1})+\sqrt{|T_1|}$. It pays only when $|T_1|\le\mathrm{poly}(c)|Z|$ (light tiles). Choosing a light/heavy threshold with a gap by pigeonhole over $c$ scales gives thresholds up to $(2c)^c$, so removal alone does not answer HIT.

**Splitting along the largest tile.** Let all tiles meet the ambient subcube $Q$, and let $\delta=|Z\cap Q|/|Q|$.
- If $\delta\ge\varepsilon$, then $\Lambda(\mathbf 1_{Z\cap Q})\le\sqrt{|Q|}+\sum_i\sqrt{|T_i\cap Q|}\le(1+\sqrt{c_Q})\sqrt{|Z\cap Q|/\varepsilon}$, with $c_Q$ the number of tiles meeting $Q$.
- Otherwise the largest tile $T_1$ has $|T_1\cap Q|\ge(1-\varepsilon)|Q|/c$, so it fixes $f\le\log_2(2c)$ coordinates of $Q$. Order them as $\pi(1),\dots,\pi(f)$, and split $Q\setminus T_1$ into the pieces $B_j$ that agree with $T_1$ on $\pi(1),\dots,\pi(j-1)$ and disagree at $\pi(j)$.
- Each piece carries a disjoint family again.
- A tile $T_i$ meets $B_j$ exactly when $j$ is its first clash with $T_1$ in the order $\pi$, or $j$ comes before that clash and $T_i$ is free at $\pi(j)$. So its multiplicity is one plus the number of free coordinates of $T_i$ before its first clash.
- If the multiplicities sum to at most $c-1$ over the pieces, then Hölder ($\sum_jc_j^\alpha\sqrt{|Z_j|}\le(\sum_jc_j)^\alpha\sqrt{|Z|}$ for $\alpha\ge\frac12$) closes the induction $\Lambda\le Pc^\alpha\sqrt{|Z|}$.
- The excess multiplicity, from tiles that are free on $T_1$'s coordinates, is what makes the recursion quasi-polynomial, as in the attempt `auto-S45263-hitting-families` section 03.

**What a proof needs.** Either an order $\pi$ (or a choice of the splitting tile) with total excess $O(1)$ amortised, or a signed move that charges the excess to tile removal. A tile free at $\pi(1)$ is cut in half by the split, so its pieces are lighter relative to $Q$. Charging the excess to the light pieces is the next thing to try.

## 04 Products, partition number, flattenings and decision trees (run 90, notes)

Write $\Lambda_{\rm sub}$ and $\xi_{\rm sub}$ as in [[S46101]], and $d(Z)$ for the least number of subcubes that partition $Z$.

**$\Lambda_{\rm sub}$ is multiplicative.** For $f_1$ on $\mathbb F_2^{n_1}$ and $f_2$ on $\mathbb F_2^{n_2}$, $\Lambda_{\rm sub}(f_1\otimes f_2)=\Lambda_{\rm sub}(f_1)\Lambda_{\rm sub}(f_2)$.
- $\le$: multiply two decompositions. A product of subcubes is a subcube, and $\sqrt{|Q_1\times Q_2|}=\sqrt{|Q_1|}\sqrt{|Q_2|}$.
- $\ge$: by LP duality $\Lambda_{\rm sub}(f)=\max\{\langle f,g\rangle:|\langle1_Q,g\rangle|\le\sqrt{|Q|}\ \forall Q\}$. Every subcube of $\mathbb F_2^{n_1+n_2}$ is a product $Q_1\times Q_2$, so $g_1\otimes g_2$ is feasible when $g_1,g_2$ are.

So $\xi_{\rm sub}(Z_1\times Z_2)=\xi_{\rm sub}(Z_1)\xi_{\rm sub}(Z_2)$ exactly, unlike the stabilizer extent.

**Partition bound.** Gluing gives $\xi_{\rm sub}(Z)\le d(Z)$. With products this is consistent with HIT: the complement of $Z_1\times Z_2$ is $(Z_1^c\times B_2)\sqcup(Z_1\times Z_2^c)$, so it uses at most $c_1+d(Z_1)c_2$ tiles. Powers $Z_1^{\times k}$ then give $\xi_{\rm sub}$ polynomial in $c$ with exponent at most $\log\xi_{\rm sub}(Z_1)/\log d(Z_1)\le1$. **A counterexample to HIT through $\xi_{\rm sub}$ needs $d(Z)$ superpolynomial in $c$.** It also needs the signed forms to fail, since $Z=B\setminus\{\text{pt}\}$ has $d=n$, $c=1$ and $\xi_{\rm sub}<6$.

**Flattening lower bounds cannot refute HIT.** For any split of the coordinates, a subcube flattens to a rank-one matrix of nuclear norm $\sqrt{|Q|}$, so $\|M_Z\|_*\le\Lambda_{\rm sub}(1_Z)$. But $M_Z=J-\sum_iM_{T_i}$ has rank at most $c+1$, so $\|M_Z\|_*^2\le(c+1)|Z|$. Nuclear-norm witnesses certify at most $\xi_{\rm sub}\ge c+1$.

**Decision trees, numerics** (`dt.py`, scratchpad only). DP over all $3^n$ subcubes of the signed decision-tree cost: a leaf $L$ costs $\sqrt{|L|}+\sum_i\sqrt{|T_i\cap L|}$, or $0$ if $Z\cap L=\emptyset$, and an inner node splits one coordinate. Results:
- Random-merge partitions at $n=7$ with $Z$ = 1 to 3 parts: $\xi_{DT}\le2.7$.
- A local search maximising $\xi_{DT}/c$ at $n=8$, $c=12$ (300 steps) ends on a single dense leaf with $\xi_{DT}=23.3\approx2c$, the trivial bound.

Random local search does not reach sparse, spread zero sets, so this says nothing about growth.

**Why decision trees alone may stop at quasi-polynomial.** The cost of a tree is at least $\sum_{\rm leaves}\sqrt{|Z\cap L|}$. If every tree with dense $Z$-leaves needs $c^{\Omega(\log c)}$ balanced leaves, the method is quasi-polynomial at best. Query complexity has quasi-polynomial gaps between subcube partition number and decision-tree size (Kothari–Racicot-Desloges–Santha 2015, Göös–Pitassi–Watson 2015). I did not check that they transfer to dense-leaf trees. If they do, they explain the quasi-polynomial recursion of `auto-S45263-hitting-families` section 03 and of section 03 here. A proof of HIT would then need non-tree signed forms on prime families ([[S46101]] part 1).

## 05 Exact LP adversary (run 91, notes)

`lpadv.py` (scratchpad only) computes $\xi_{\rm sub}(Z)$ exactly by an LP over all $3^n$ subcubes. A local search then maximises $\xi_{\rm sub}/c$, dropping one or two tiles and refilling with random disjoint tiles of codimension at most $5$.
- $n=5$, $c\le6$, 30 steps: best $\xi_{\rm sub}=6.87$ at $c=6$.
- $n=6$, $c=10$, 600 steps: best $\xi_{\rm sub}=13.03$ at $|Z|=36$, so $\xi_{\rm sub}/c=1.30$. It stalls after step 300.

This agrees with the earlier LP bound $\xi_{\rm sub}\le2c+1$ ([[S46101]], Evidence) and points to a linear law, not just a polynomial one. At $n\le6$ the cube is too small for the sparse, spread zero sets that section 04 says a counterexample needs, so this is weak evidence.

**Candidate sharp form.** $\xi_{\rm sub}(Z)\le2c+1$ for every hitting family. It is not carded, because nothing here proves it. A proof would have to handle prime families ([[S46101]] part 1). Section 04 suggests it must use signed forms that are not trees.

## 06 Dense subcube partitions, a target past trees (run 92, notes)

For $0<\varepsilon\le1$ let $p_\varepsilon(Z)$ be the least number of parts meeting $Z$ in a partition of $B$ into subcubes in which every part $Q$ that meets $Z$ has $|Z\cap Q|\ge\varepsilon|Q|$. The partition need not come from a decision tree. Partitions always exist: the tiles together with the points of $Z$ form one.

**Bound.** $\xi_{\rm sub}(Z)\le(1+\sqrt c)^2\,p_\varepsilon(Z)/\varepsilon$.
- On a part $Q$: $1_{Z\cap Q}=1_Q-\sum_i1_{T_i\cap Q}$, so $\Lambda_{\rm sub}(1_{Z\cap Q})\le(1+\sqrt c)\sqrt{|Q|}\le(1+\sqrt c)\sqrt{|Z\cap Q|/\varepsilon}$.
- Sum over the parts and apply Cauchy–Schwarz: $\sum_Q\sqrt{|Z\cap Q|}\le\sqrt{p_\varepsilon|Z|}$.

**Question DP.** Is $p_\varepsilon(Z)\le\mathrm{poly}(c)$ with $\varepsilon=1/\mathrm{poly}(c)$, uniformly in $n$? A yes gives HIT. Section 03's recursion is the special case of tree partitions, and section 04 explains why trees may stop at quasi-polynomial. A general partition can cut tiles anywhere and is not bound by the tree lower bounds.

**Checks.**
- *Caterpillar* with $Z$ a point or a subcube: the tiles and $Z$ form a partition, so $p_1=1$.
- *Pinwheel* $\{01{*},{*}01,1{*}0\}$: $p_1(\{000,111\})=2$.
- *$B\setminus\{\mathrm{pt}\}$*: $p_{1/2}=1$, from the whole cube as a single part.
- *Products.* Product partitions give $p_{\varepsilon_1\varepsilon_2}(Z_1\times Z_2)\le p_{\varepsilon_1}(Z_1)\,p_{\varepsilon_2}(Z_2)$, so density can decay like $\varepsilon^k$ on $k$-fold powers. On the two power families above that stays $\ge1/\mathrm{poly}(c)$:
  - $(B\setminus T)^{\times k}$ with $T$ of codimension $f\ge2$ has $c\approx f^k$ and density $(1-2^{-f})^k\ge2^{-k}$;
  - pinwheel powers have $p_1=2^k\approx c/3$.

**A fact that does not help.** Each tile, removed in increasing order of size, is at most as large as the zero set at that stage. This is the mechanism behind $\mu\ge2^{-c}$ ([[S46101]], Fact 1.2). Signed removal along it doubles $|Z|$ per step, so it is exponential.

Nothing here is proved beyond the bound. DP is the cleanest open target I can state for the next runs.

## Log

- Run 88: claim opened. Exact form of the anchored expansion. A single anchor fails on random points unless light tiles are subtracted directly. Small numerics give no growth rate. Held for run 89.
- Run 89: disjointness is essential (a CNF example), signed tile removal stays in the class, and the split along the largest tile closes by Hölder exactly when the tile multiplicities sum to $c-1$. The excess multiplicity is the obstruction. No proof; held for run 90.
- Run 90: $\Lambda_{\rm sub}$ is exactly multiplicative, $\xi_{\rm sub}\le d(Z)$, and flattening witnesses cap at $c+1$. Decision-tree DP numerics found only the trivial dense case. Decision trees are probably quasi-polynomial at best. No proof; held for run 91.
- Run 91: exact LP adversary at $n\le6$; worst $\xi_{\rm sub}/c=1.30$, consistent with a linear law. No proof; held for run 92.
- Run 92: question DP (dense subcube partitions) stated, with the bound $\xi_{\rm sub}\le(1+\sqrt c)^2p_\varepsilon/\varepsilon$ and checks on the known families. No proof; held for run 93.
- Run 93: sixth run without a proved card or a carded reduction, so the claim is closed without a result. Attempt lines are in `ledger/attempts/S45263-2026-12-07-auto-s45263-rewrite-frames.md`. The scripts (`anchor.py`, `dt.py`, `lpadv.py`) stayed in the agent's scratchpad and are not in the repository. Question DP (section 06) is the suggested next target.
