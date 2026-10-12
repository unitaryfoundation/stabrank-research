# Round 29 route 24: referee of round 25 route 05 (S0180 to S0185)

Status (2026-10-10): DONE. All six statements Correct; three need fixes outside the Statement (one proof step, one descriptive clause, one `uses` list). Cards set to `refereed`.

Referee: round 29 route 24, not the prover (round 25 agent 05). Proof source: `attacks/round25-exchange/05-small-rank-ground-truth.md` (the brief's name `05-small-rank.md` does not exist). Id block S0520 to S0539: unused (no corrected replacement needed).

## Verdict table

| card | verdict | fixes (none touches a Statement) |
|---|---|---|
| S0180 | Correct after fixes | proof step (X)/(N): "a sum of two $\mu_4$ elements never has modulus 1" assumes $c_2/c_1\in\mu_4$; replaced by "$\mathbb Q(i)$ has no primitive cube root of unity". The lemma holds over $\mathbb Q(i)$ (the setting of S0100) and fails over $\mathbb C$: $\mathbf 1_{A_1}+\omega\mathbf 1_{A_2}$ is unit-supported on $A_1\cup A_2$. (N) holds after relabeling. |
| S0181 | Correct | Description note: for constant-phase targets, type (X) is realisable iff $C=\emptyset$ or $\mathrm{codim}_{A_j}C\le2$ for some $j$ (route Lemma 1.1); the sharp count is $|S|\ge2^{m(S)+2}-1$. |
| S0182 | Correct | none; $m(S_7)=2$, $m(S_8)=3$ and the four $n\le6$ decompositions checked exactly; agrees with S0403 and S0242. |
| S0183 | Correct after fixes | the list of exchange kinds in the last sentence is descriptive and incomplete as worded: the real sub-cases of (b') with codim 2, or codim 1 and $q'$ non-constant on $A_3$, exchange an overlap-$1/2$ pair $\{s,(-1)^{\ell_1\ell_2}s\}$ for $\{s,s\vert_{\ell_1=\ell_2=1}\}$ (a quarter, not a twisted half). Still one pair exchange inside the pair's span (S0122: three pairwise overlap-$1/2$ rays). Precise list in the Description. |
| S0184 | Correct | none; exhaustive check on $\mathbb F_2^3$, $\mathbb F_2^4$. |
| S0185 | Correct after fixes | `uses` gains S0180 ($n=3,4$ of (v)) and S0184 ((v) uses the shapes); (v) rests on the finer case list in the proof of S0183 (Theorem 2.1), not only on its Statement; for $n=3$ the depth-2 example is the sieve pair of $W_3$, not a $W_4$ block; (iv) is for $n\ge3$. |

## S0180 (rank-2 support lemma): re-derivation

Setting: $t\in\mathbb Q(i)^{2^n}$, $|t|=1$ on $S$, $S$ not a flat, $t=c_1s_1+c_2s_2$ with $s_j=\tau_j\mathbf 1_{A_j}$ independent. Both $c_j\ne0$ (else $S=A_1$ or $A_2$ is a flat). If $c\in\mathbb Q(i)$ has $|c|=1$ then $c\bar c=1$ and $v(\bar c)=v(c)$, so $c$ is a unit.

(N) $A_1\subsetneq A_2$ (after relabeling). On $A_2\setminus A_1\ne\emptyset$, $t=c_2\tau_2\ne0$, so $|c_2|=1$. On $A_1$, $t=c_2\tau_2(1+u)$, $u=c_1\tau_1/(c_2\tau_2)$ of modulus $|c_1|$. If $t(x)=0$ for some $x\in A_1$, then $u(x)=-1$, $|c_1|=1$, $c_1/c_2\in\mu_4$, $u$ is $\mu_4$-valued, $|1+u|\in\{0,\sqrt2,2\}$, so $t\equiv0$ on $A_1$ and $S=A_2\setminus A_1$, a flat when the codimension is 1 (excluded). If $t\ne0$ on all of $A_1$, then $S=A_2$ is a flat (excluded). Flat inside $S$: $A_2\setminus H$ for a hyperplane $H\supseteq A_1$ of $A_2$, dimension $\dim A_2-1$.

(X) incomparable, $C=A_1\cap A_2$. $A_j\setminus C\ne\emptyset$ gives $|c_j|=1$ and $A_1\triangle A_2\subseteq S$. On $C$: $|t|=|1+u|$ with $|u|=1$, $u\in\mathbb Q(i)$; $|1+u|=1$ forces $\mathrm{Re}\,u=-1/2$, $u=e^{\pm2\pi i/3}\notin\mathbb Q(i)$. So $t=0$ on $C$ and $S=A_1\triangle A_2$. **This replaces the route's "sum of two elements of $\mu_4$" (the ratio is in $\mu_4$ only after vanishing is known).** Flat inside $S$: $A_j\setminus H$ for a hyperplane $H\supseteq C$ of $A_j$ (or $A_j$ itself if $C=\emptyset$).

Count: (N) $|S|<|A_2|\le2^{m+1}$; (X), $C=\emptyset$: $|S|=|A_1|+|A_2|\le2^{m+1}$; (X), $C\ne\emptyset$: $|S|\le2\cdot2^{m+1}-2$. So $|S|\le2^{m(S)+2}-2$ in all cases.

Same flat $A$: $t=\tau_1(c_1+c_2\tau)\mathbf 1_A$, $\tau=\bar\tau_1\tau_2$ $\mu_4$-valued. $A\setminus S\ne\emptyset$ gives $\rho:=-c_1/c_2=\tau(x_0)\in\mu_4$. On $S$, $|c_2|\,|\tau/\rho-1|=1$ with $\tau/\rho\in\{i,-1,-i\}$, moduli $\sqrt2,2,\sqrt2$; constancy forces either $\tau/\rho\in\{\pm i\}$ on all of $S$ (then $S=\{\lambda=1\}$ for the $\mathbb Z_4$-linear part $\lambda$ of $\tau/\rho=i^\lambda(-1)^q$: a flat, excluded) or $\tau/\rho=-1$ on $S$: $\tau/\rho=(-1)^{\mathbf 1_S}$, Clifford iff $\deg_A\mathbf 1_S\le2$, and $\deg\le1$ makes $S$ a flat. Then $t=-2\rho c_2\tau_1\mathbf 1_S$, $v(c_2)=-2=v(c_1)$. Correct.

Numerical check (`scripts/r29_24_rank2.py`): random pairs on 3 and 4 qubits (same flat, nested, two subflats of a common flat, random), 74 ratios $r\in\mathbb Q(i)$ (including $(3+4i)/5$); whenever $w=s_1+rs_2$ has constant modulus on a non-flat support, the predicted shape and valuations are asserted exactly. Output of `uv run --with numpy python scripts/r29_24_rank2.py 3000 5`: `unit-supported non-flat combinations checked: {'distinct': 3482, 'same': 228}`, no violation.

## S0181 (rank-2 forced depth): re-derivation

Every stabilizer basis of a 2-dimensional span containing $t$ is a rank-2 decomposition of $t$, and every rank-2 decomposition arises so; hence $e^{\min}(t)$ is the minimum of the depth over all rank-2 decompositions. By S0180 each has depth $0$ (distinct flats, both coefficients units) or exactly $2$ (same flat). So $e^{\min}(t)\in\{0,2\}$, and $=0$ iff a distinct-flat decomposition exists. Such a decomposition forces $|S|\le2^{m(S)+2}-2$, so $|S|\ge2^{m(S)+2}$ (in words: $|S|$ at least 4 times the largest flat inside $S$) excludes it and gives $e^{\min}(t)=2$. The criterion is right; the sharp form is $|S|\ge2^{m(S)+2}-1$.

Converse: on $\mathrm{aff}(S)$, $\mathbf 1_S=\frac12(1-(-1)^{\mathbf 1_S})$; $(-1)^{\mathbf 1_S}$ is a real Clifford phase since $\deg\mathbf 1_S=2$, and $\tau_0(-1)^{\mathbf 1_S}$ is Clifford; the two pieces are independent ($\emptyset\ne S\ne\mathrm{aff}S$), and $\chi\ge2$ as $S$ is not a flat. Correct.

Hypotheses: unit support is essential (S0105's $t_1$ carries the value $i-1$ and has a depth-0 distinct-flat decomposition next to a rigid depth-1 span); the coefficient field is $\mathbb Q(i)$ as in S0100. For $0/1$ targets (S0589) and $\mu_4\cup\{0\}$-valued targets (round 29 route 16) the hypotheses hold. Remark for users of the "iff": for $t=\mathbf 1_S$, type (X) with $C\ne\emptyset$ is realisable iff $\mathrm{codim}_{A_j}C\le2$ for some $j$ (route Lemma 1.1; take $\psi_j=(-1)^{\mathbf 1_C}$ on that $A_j$, $\psi_k\equiv1$); a bare symmetric difference of incomparable flats does not suffice (two 3-dim subspaces meeting in $0$ inside $\mathbb F_2^6$: $\deg\mathbf 1_S=3$ on $\mathrm{aff}S=\mathbb F_2^6$ excludes a same-flat pair, (N) is excluded by size, the only (X) candidates are $A_1,A_2$ themselves (a 3-flat with 7 points in $S$ would contain two 2-dim subspaces of $A_1$, $A_2$ meeting in $0$), and $C=\{0\}$ has codim 3 in both, so $\chi(\mathbf 1_S)\ge3$). S0589 decided $\chi$ independently, so it is not affected.

Verdict: Correct.

## S0182 (mod-4 indicator): re-derivation

On $O_n$, $e_2(x)=\binom{|x|}2\bmod2$ is $0$ at weights $1,5,9,\dots$ and $1$ at $3,7,\dots$, so $\mathbf 1_{S_n}=\frac12(1+(-1)^{e_2})\mathbf 1_{O_n}$; $\mathrm{aff}(S_n)=O_n$ ($e_i+e_j$ span the even space) and $S_n$ is not a flat for $n\ge3$ ($e_1+e_2+e_3\notin S_n$); so $\chi=2$ by S0181's converse. Depth $1$ never occurs by S0180.

Flats in $S_n$: a flat $x_0+D\subseteq S_n$ has $D$ even, $e_2(x_0+\cdot)\equiv0$ on $D$, so its polar form $B(d,d')=|d||d'|+d\cdot d'=d\cdot d'$ vanishes on $D$: $D$ totally isotropic for the dot product, $\dim D\le\lfloor n/2\rfloor$. Counting: $n=7$: $|S_7|=28\ge2^{2+2}$ needs $m(S_7)=2$ (with only $m\le3$ one gets $32>28$); $n=8$: $64\ge2^{4+2}$ already with $m\le4$; $n\ge9$: $2^{n-2}-2^{n/2-1}\ge2^{\lfloor n/2\rfloor+2}$ iff $2^{n/2-1}\ge9$, true for $n\ge9$ ($|S_9|=136\ge64$). So $e^{\min}=2$ for $n\ge7$.

Exact check (`uv run --with numpy python scripts/r29_24_mod4.py`, under 1 s): the $n=3,4,5,6$ decompositions of the card are sums of two stabilizer pieces (flat and Clifford phase tested by `is_stabilizer`) with coefficients $1$ equal to $\mathbf 1_{S_n}$, with $(|A_1|,|A_2|,|C|)=(2,1,0),(2,2,0),(4,4,1),(8,8,2)$; largest flats inside $S_n$ (exhaustive DFS):

```
n=3 |S_n|=3 m=1   n=4 |S_n|=4 m=1   n=5 |S_n|=6 m=1   n=6 |S_n|=12 m=2
n=7 |S_n|=28 m=2  2^(m+2)=16  |S|>=2^(m+2): True
n=8 |S_n|=64 m=3  2^(m+2)=32  |S|>=2^(m+2): True
```

Consistency: S0403 (round 26) computes $m=2,3$ at $n=7,8$ and shows the sieve pair is the only rank-attaining decomposition for $n\ge7$, which implies the $n\ge7$ clause; S0242 is about the fixed sieve span and its $e^{\min}(V,\cdot)=2$ is compatible with $e^{\min}=0$ over other spans at $n\le6$. Verdict: Correct.

## S0184 (deep webs of size 3): re-derivation

A point of $\bigcup_WA_j$ covered, among all three supports, only by $A_j$ and pieces outside $W$ gives $c_j\tau_j(x)\in R$: so each point of $\bigcup_WA_j$ lies in at least two supports of $W$. Fact: if a flat $F\subseteq G\cup H$ ($G,H$ flats) and $F\not\subseteq G$, $F\not\subseteq H$, then $F=(F\cap G)\sqcup(F\cap H)$ with both proper subflats of size $\le|F|/2$, so both are complementary hyperplanes (parallel cosets). $|W|=2$: mutual containment. $|W|=3$: two equal and one different gives (b'); all distinct with a containment $A_1\subsetneq A_2$ gives $A_3\subseteq A_2$, and $A_2\subseteq A_1\cup A_3$ with $A_2\not\subseteq A_1,A_3$ gives (H); no containment: each $A_j$ is split into the two hyperplanes $C_{jk},C_{jl}$, so $C_{12}\cap C_{13}=\emptyset$ (empty triple intersection), $\mathrm{dir}\,C_{12}=\mathrm{dir}\,C_{13}=\mathrm{dir}\,C_{23}=D$; with $C_{13}=C_{12}+a$, $C_{23}=C_{12}+b$ distinct cosets, $b\notin D+\langle a\rangle$, so the three cosets are three of the four cosets of $D$ in $C_{12}+\langle D,a,b\rangle$ ($\Delta$). The shapes are mutually exclusive. Correct.

Exhaustive check (`scripts/r29_24_flats.py`): all multisets of three nonempty flats with no private point, classified. `uv run --with numpy python scripts/r29_24_flats.py 3`: 51 flats, `{'c': 51, 'H': 77, "b'": 246, 'Delta': 84} unclassified: 0` ($77=28\cdot1+14\cdot3+7$ as expected). $n=4$ via the watchdog (log `attacks/round29-depth/logs/r29_24_flats4.log`): 307 flats, `{'c': 307, 'H': 765, "b'": 3446, 'Delta': 1540} unclassified: 0`. Verdict: Correct.

## S0183 ($a_{\max}\le2$ for $\dim V\le3$): re-derivation

$\dim V\le2$: S0110 (refereed). $\dim V=3$: fix any stabilizer basis and integral $t$, deep web $W$. I re-derived every case of the route's Theorem 2.1.
- $|W|\le1$ impossible; $|W|=2$: same-flat pair; in a same-flat pair $c_1+c_2\tau$ integral with $\tau$ non-constant gives $c_2(\tau(x)-\tau(y))\in R$, $v(\tau(x)-\tau(y))\le2$, so presented depth $\le2$.
- (H): on $A_1$ the pair $(s_1,s_2\vert_{A_1})$ is same-flat; non-proportional gives $v(c_1),v(c_2)\ge-2$, proportional gives $c_1+\sigma c_2\in R$; both proportional makes $s_2$ dependent. Presented depth $\le2$.
- ($\Delta$): all three restrictions proportional: equations $c_j+\sigma_{jk}c_k\in R$, $\sigma\in\mu_4$, $\det=-\sigma_{13}-\sigma_{12}\sigma_{23}$, a nonzero sum of two $\mu_4$ elements ($v\le2$); zero determinant makes the pieces dependent. Cramer: $v(c_j)\ge-2$.
- (b'): $\tau$ two-valued off $A_3$ gives $v(c_2)\ge-2$, then $c_1$, $c_3$. If $\tau\equiv\tau_0$ off $A_3$: codim $\ge3$ forces $\tau$ constant (3-flats meeting $A_3$ in one point; an affine $\lambda$ vanishing on 7 of 8 points vanishes; $q(x)\delta_x$ has degree 3), i.e. dependence. Codim 2: $\varphi=\tau/\tau_0=(-1)^{\mathbf 1_{A_3}}$ (the $\mathbb Z_4$ part vanishes on $3/4$ of $A$; $q$ supported on $A_3$ of degree $\le2$ is constant on $A_3$, test on 3-flats meeting $A_3$ in a line). Codim 1: $\varphi\in\{(-1)^{\ell q'},i^\ell(-1)^{\ell q'}\}$, $q'$ affine. Then $s_2-\tau_0s_1=\varpi^as_2'$ with $s_2'$ a stabilizer piece on $A_3$ or on $F=A_3\cap\{q'=1\}$ ($a=2$ real, $a=1$ for $i(-1)^{q'}-1=\varpi\, i^{1+q'}$); in the basis $\{s_1,s_2',s_3\}$, $c_1+c_2\tau_0\in R$ (private points off $A_3$) and the rest is an integral nested or same-flat pair: depth $\le2$. Presented $v(c_2)\ge-4$.
- (c): with $\tau(x_0)=\tau'(x_0)=1$, presented depth $\ge3$ iff some primitive $(\alpha,\beta)$ has $\alpha u_x+\beta u'_x\equiv0\bmod2$ for all $x$, where $u_x=(\tau(x)-1)/\varpi$ has classes $0,i,\varpi,1$ for $\tau=1,i,-1,-i$. Both units: $u\equiv\gamma u'$, $\gamma\in\{1,i\}$; $\gamma=1$ is $\tau=\tau'$, $\gamma=i$ is $\tau'=\bar\tau$ (multiplication by $i$ fixes $0,\varpi$ and swaps $1,i$), independent iff $\tau$ takes $\ge3$ values: (T1). One unit: $\beta=\varpi\beta'$ ($\beta\in2R$ gives $\tau\equiv1$), $u\equiv\varpi[u'\ \text{unit}]$: $\tau=(-1)^q$ with $q$ the $\mathbb Z_4$-linear part of $\tau'$, so $q=\ell$ affine: (T2). Exchanges: (T1) $\tau+i\bar\tau=\varpi(-1)^q$, $\tau-i\bar\tau=(1-i)(-1)^{q+\lambda}$, a real triple, whose difference vectors in $\{0,-2\}^2$ take $\ge3$ values, so $L'=2R^2$ and depth $\le2$. (T2) basis $\{\tau_1\mathbf 1_{\ell=0},\tau_1\mathbf 1_{\ell=1},s_3\}$; $q'$ non-constant on a half gives $2c\in R$.

So every integral $t$ has a basis of $V$ with depth $\le2$: $a_{\max}(V)\le2$; minimality is never used. The statement is Correct.

**Fix (descriptive clause).** The Statement's last sentence lists three exchange kinds. Matching the cases: the Pauli pair $\{s,(-1)^\ell s\}\to$ halves covers (T2) and real (b') in codim 1 with $q'\equiv1$ on $A_3$; $\{\tau s,\bar\tau s\}\to$ real phases covers (T1); the $\mathbb Z_4$ (b') case is $\{s,\tau_0i^\ell(-1)^{\ell q'}s\}\to\{s,\ \text{twisted half}\}$ (overlap $1/2$, or $2^{-1/2}$ when $q'$ is constant on $A_3$). Not covered verbatim: real (b') in codim 2, or codim 1 with $q'$ non-constant on $A_3$. There the pair is $\{s,(-1)^{\ell_1\ell_2}s\}$ (overlap $1/2$) and it is exchanged for $\{s,\ s\vert_{\ell_1=\ell_2=1}\}$, a quarter. This is still one pair exchange onto the third ray of an overlap-$1/2$ pair span (S0122: three rays, pairwise overlap $1/2$, Clifford-equivalent to the twisted-half frame). The substantive claim "one pair exchange inside $V$ brings the depth to $\le2$" holds in every case. The precise list is recorded in the card's Description.

**Numerical check** (`scripts/r29_24_rank3.py`, exact via `r26_04_amax.sigma_and_amax`). Random 3-dim spans on 3, 4, 5 qubits; modes 0 random flats, 1 same flat, 2 (T1) triples, 3 (T2) triples, 4 (b') with ratio constant off $A_3$ (70%) or generic, 5 (H), 6 ($\Delta$), 7 three random subflats of one flat; every input state verified as a stabilizer state, dependent triples skipped. The script asserts $a_{\max}\le2$, and for every span whose presented exponent ($L_V/L_B$) is $\ge3$ it asserts that the triple is, up to relabeling, (T1), (T2) or (b') with ratio constant off $A_3$ (the only shapes the proof allows). Run: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_24_rank3.py 6000 7` (log `attacks/round29-depth/logs/r29_24_rank3.log`, peak 0.03 GiB):

```
presented depth >= 3 occurrences by exceptional shape: {'T1': 416, 'T2': 465, "b'": 11}
n=3 mode=4 spans=66  max a_max=1 max presented=4 presented hist={1: 42, 2: 18, 3: 5, 4: 1}
n=5 mode=5 spans=197 max a_max=2 max presented=2   (H: never above 2, all n)
n=5 mode=6 spans=203 max a_max=2 max presented=2   (Delta: never above 2, all n)
total spans: 3922  max a_max overall: 2
```

No counterexample; the presented depth is never above $4$, and is $4$ only in (b'); every presented depth $\ge3$ falls in an exceptional shape. Example 2.2 (`scripts/r29_24_rank2.py`, last lines): $L_V/L_B$ exponents `[0, 0, 4]`, $L_V/L_S$ exponents `[0, 0, 2]`, $|\Sigma(V)|=7$: presented depth $4$, $a_{\max}=2$, as claimed. ($\chi(t)=3$ for Example 2.2, claimed only in the Description, re-checked by hand: $|S|=22$ is not $2^a-2^b$; the only (X) split $16+8-2$ has $C$ a point of codim $4$ and $3$; $\deg_A\mathbf 1_S=\deg(1+\ell+\ell q'')=3$.)

Verdict: Correct after fixes (descriptive clause only).

## S0185 ($W_n$): re-derivation

(i) Pairs: coefficients $1$, depth $0$. Depth exactly $2$: $W_4=\frac12(1+(-1)^{e_2})\mathbf 1_{O_4}$ (on $O_4$, $e_2=0$ at weight 1, $1$ at weight 3) plus pairs and possibly a point: $2+\lceil(n-4)/2\rceil=\lceil n/2\rceil$ terms for $n\ge4$; for $n=3$ the depth-2 example is the sieve pair $W_3=\mathbf 1_{S_3}=\frac12(1+(-1)^{e_2})\mathbf 1_{O_3}$ (not a $W_4$ block; wording fix).
(ii), (iii) Restriction to $\{x_i=0\}$ maps pieces to pieces or $0$ with unchanged coefficients and $W_n$ to $W_{n-1}$; $\chi(W_{n-1})=n/2$ ($n$ even) or $M-1$ ($n$ odd) forces all (resp. all but one) restricted pieces nonzero and independent. Correct.
(iv) Work with $g_{n-1}$ ($W_n\leftrightarrow g_{n-1}\otimes\delta_1$ by the odd-coset restriction and a CNOT, coefficients unchanged both ways, so $e_{\max}(W_n)=e_{\max}(g_{n-1})$). For a piece $s_j$ with $\dim A_j\ge1$ pick $Q\in L_j\setminus L_Z$ and the killing sign (round 3 (P1)). $\Pi_{\epsilon Q}s_l=u_l\hat s_l$ with $u_l\in\mu_4\cdot\{1,\frac{1+i}2,\frac12\}$ ($v=0,-1,-2$) or $0$; Lemma B gives $\chi(\Pi g_{n-1})\ge\chi(g_{n-3})=M-1$, so the $M-1$ induced terms are nonzero, independent, rank-attaining; Lemma B's restrictions (to $x_{n-1}=0$, then to $x_k=0$, $x_p=0$, or the odd coset plus CNOT) land on $\frac12g_{n-3}$ with coefficients unchanged, and the same count keeps all terms. So $v(2b_lu_l)\ge-e_{\max}(g_{n-3})$, i.e. $v(b_l)\ge-e_{\max}(W_{n-2})-2-v(u_l)\ge-e_{\max}(W_{n-2})-2$ for $l\ne j$. Two pieces of positive dimension cover all $l$. If only $s_j$ has positive dimension, $A_j$ has a point outside the point pieces (else $s_j$ is dependent), so $b_j$ is a unit and the point coefficients are integral (the route says "units"; integral is what holds and suffices). With $e_{\max}(W_1)=e_{\max}(W_2)=0$: $e_{\max}(W_n)\le2\lfloor(n-1)/2\rfloor\le n$. Valid for $n\ge3$.
(v) $n=3,4$: S0180. $n=5,6$ ($\chi=3$): presented depth $\ge3$ needs, by the case list in the proof of S0183, (b') with $\tau$ constant off $A_3$, (T1) or (T2). (b'): $A\supseteq\mathrm{aff}E_n=O_n$, $|A\setminus A_3|\ge|A|/2\ge2^{n-2}>n$, so $t$ vanishes off $A_3$, $A_3=O_n$, and $t=\varpi^ac_2s_2'+c_3s_3$ has rank 2: contradiction. (T1)/(T2): at most two sign patterns on $A\setminus E_n$ (three of $(1,\pm1,\pm1)$ are independent), both halves of $\lambda$ (resp. $\ell$) meet $A\setminus E_n$, so $E_n\cap$ half is a level set of a quadratic on a flat of dimension $d\ge n-2$; level-set sizes $2^{d-1}\pm2^{d-1-h}$, $0$, $2^{d-1}$, $2^d$ are all even for $d\ge3$, which kills $n=5$ and the odd splits of $n=6$; $(4,2)$ fails as $2$ is not a size for $d\ge4$; $(6,0)$ needs a half $\supseteq O_6$, so $d=5$, and $6$ is not a size there. Correct.

Hygiene fix: (v) uses S0180 and S0184 directly and the case list of the proof of S0183 (Theorem 2.1 of the route file), which is finer than S0183's Statement; `uses` gains S0180, S0184 and the Description says so. Verdict: Correct after fixes.

## Scripts and outputs (all exact; library `scripts/r26_04_amax.py`)

| script | command | result |
|---|---|---|
| `scripts/r29_24_mod4.py` | `uv run --with numpy python scripts/r29_24_mod4.py` | four $n\le6$ decompositions valid; $m(S_n)=1,1,1,2,2,3$ for $n=3..8$ |
| `scripts/r29_24_flats.py` | `... r29_24_flats.py 3`; `n=4` via `run_capped.py` (log `logs/r29_24_flats4.log`) | 0 unclassified triples (458 resp. 6058) |
| `scripts/r29_24_rank3.py` | `run_capped.py --gib 4 --floor 6 scripts/r29_24_rank3.py 6000 7` (log `logs/r29_24_rank3.log`) | 3922 spans, $a_{\max}\le2$; 892 presented-deep spans all exceptional |
| `scripts/r29_24_rank2.py` | `uv run --with numpy python scripts/r29_24_rank2.py 3000 5` | 3710 unit-supported combinations, 0 violations; Example 2.2 exponents $[0,0,4]$ / $[0,0,2]$ |

A first version of `r29_24_mod4.py` had a DFS bug (it tested a direction instead of a point for membership) and reported $m(S_8)=5>\lfloor8/2\rfloor$; the isotropy bound caught it, and the fixed run is the one reported.

## Frontmatter hygiene

- `uses` of all six cards point only to definitions (S0001, S0004, S0041, S0100), refereed cards (S0110, S0030) or cards of this set. Titles are ASCII. S0110's own `uses` is fine.
- S0185: `uses` gains S0180, S0184 (see above); `related` gains S0031 (Lemma A of round 3).
- `related` additions: S0180 +S0181; S0181 +S0242, S0589; S0182 +S0242, S0403, S0824; S0183 +S0122 (ray count behind the exchange kinds), S0421, S0584; S0184 +S0185. No other card touched; no Statement touched.
- S0181's `related` keeps S0109 (deprecated, superseded by S0242); harmless as `related`, S0242 added.

## Hand-back

1. **S0180 Correct after fixes.** Re-derived. Proof gap: in (X)/(N) the route bounds $|c_1\tau_1+c_2\tau_2|$ as a sum of two $\mu_4$ elements before knowing $c_2/c_1\in\mu_4$; the right step is "$\mathbb Q(i)$ has no primitive cube root of unity". The lemma is over $\mathbb Q(i)$ (S0100); over $\mathbb C$ it fails ($\mathbf 1_{A_1}+\omega\mathbf 1_{A_2}$). 3710 random unit-supported combinations agree.
2. **S0181 Correct.** The "4 times" criterion $|S|\ge2^{m(S)+2}$ is right (sharp form $\ge2^{m(S)+2}-1$); unit support and $\mathbb Q(i)$ coefficients are the hypotheses; S0589 and route 16 satisfy them. Note added: type (X) for constant phase needs $\mathrm{codim}_{A_j}C\le2$ for some $j$.
3. **S0182 Correct.** Explicit $n\le6$ decompositions and $m(S_7)=2$, $m(S_8)=3$ verified exactly; consistent with S0403 and S0242.
4. **S0183 Correct after fixes.** Every case of Theorem 2.1 re-derived; 3922 random 3-dim spans (biased to the four shapes) have $a_{\max}\le2$, presented depth up to 4 only in (b'), and every presented depth $\ge3$ is (T1), (T2) or (b'). Fix: the list of exchange kinds in the Statement's last sentence is descriptive and misses the real (b') sub-cases with codimension 2, which exchange $\{s,(-1)^{\ell_1\ell_2}s\}$ for $\{s,s\vert_{\ell_1=\ell_2=1}\}$; this is still a pair exchange in an overlap-1/2 span. Precise list in the Description.
5. **S0184 Correct.** Exhaustive on $\mathbb F_2^3$, $\mathbb F_2^4$.
6. **S0185 Correct after fixes.** (iv) via round 3 Lemma B re-derived (the single-positive-dimension case gives integral, not unit, coefficients); (v) re-derived. `uses` gains S0180, S0184; (v) rests on the case list in the proof of S0183, not its Statement; $n=3$ example is the sieve pair of $W_3$.
7. All six cards set to `refereed` with this file as referee. Ids S0520 to S0539 unused. Downstream S0421, S0584, S0589, S0824 lose the "unrefereed S0183/S0182/S0180/S0181" caveat at the next build (coordinator: run `ledger/build.py`).
