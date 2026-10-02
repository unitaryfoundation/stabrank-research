# 27: the (C1) Gram computation (creeping drift) and a (C2) hub test

**Status (2026-09-27):** DONE; see Hand-back. Box c1-sa deleted. (C1) is not real: $\lambda_{\min}\ge1/4$ for every chain (Proved; sharp), no amplification ($A\le1.1$). $D$-dim lattices $\ge4^{-D}$ (Proved). (C2) hubs: $\lambda_{\min}\ge1-2^{-c}$ unless extensions are shared (Proved), numerics $\ge0.5$, $A\le1.03$. Nested ladders: no decay in $L$ at fixed minimal dimension. Conj 3.2: never exceeded.

Code: `c1_gram.py` (numpy, all runs local, each $<20$ s; no box was needed so far). Pieces are coordinate subcubes $V_S$ through $0$ with a $\Z_4$ stabilizer phase $\phi=a\cdot y+2\sum_{s<t}Q_{st}y_sy_t$. Gram entries are computed **exactly** by summing $i^{\phi_q-\phi_p}$ over $V_{S_p\cap S_q}$; the target overlaps $b_p=N^{1/2}\langle\tau_p,D^n_k\rangle$ by summing over the weight-$k$ points of $V_{S_p}$. Cross-checked against dense $2^n$ vectors (error $0$). Reported:
- $\lambda_{\min}(G)$;
- $R=\mathrm{cap}/(MF)$ with $\mathrm{cap}=b^\ast G^{-1}b$ and $F=\rho_k/N$, $\rho_3=225/8$, $\rho_5=\binom{17}5^22^{-16}$ (conjectured value; for $n<17$ the best parity subcube);
- $A=\mathrm{cap}/\sum_p\lvert\langle\tau_p,D\rangle\rvert^2$ (amplification over the pieces' own fidelities; $A>1$ is what coherent amplification would look like, $A\le1/\lambda_{\min}$ always).
- the relative Gauss ranks $\mathrm{rk}(d)$ (min-max over pairs at distance $d$), to certify the drift class.

## 1. One-dimensional sliding-window chains: (C1) is not real

Setting (route 25 Cor 4.3, unthickened; by 25 §6 the thickened Gram is $G_{\rm chain}\otimes G_L$ with $\lambda_{\min}(G_L)=1/2$): $W_i=\{i,\dots,i+m-1\}$, $i=0..L-1$, $n=L+m-1$, $\tau_i=2^{-m/2}\omega_i\mathbf 1_{V_{W_i}}$ with arbitrary stabilizer phases $\omega_i$.

**Lemma 1.1 (private corners). Proved.** For every choice of phases, $\lambda_{\min}(G)\ge1/4$, independently of $L$ and $m\ge2$. More generally, if window $i$ carries a family $C_i$ of pieces all supported on $V_{W_i}$, then
$$\lambda_{\min}(G)\ \ge\ \min_i\lambda_{\min}\big(G_i^{\rm corner}\big),$$
where $G_i^{\rm corner}$ is the Gram of the pieces of $C_i$ restricted to the corner $P_i=\{y\subseteq W_i:\ y_i=y_{i+m-1}=1\}$ (an $(m-2)$-flat, holding $1/4$ of each piece's mass).
*Proof.* A point $y\in P_i$ lies in $V_{W_j}$ only if $W_j\ni i,i+m-1$, i.e. $j=i$. So the corners $P_i$ are pairwise disjoint and each meets only the pieces of window $i$. For $v=\sum_{p}c_p\tau_p$,
$$\lVert v\rVert^2\ \ge\ \sum_i\Big\lVert\Big(\sum_{p\in C_i}c_p\tau_p\Big)\Big\vert_{P_i}\Big\rVert^2\ \ge\ \sum_i\lambda_{\min}(G^{\rm corner}_i)\sum_{p\in C_i}\lvert c_p\rvert^2 .$$
For one piece per window, $G^{\rm corner}_i=1/4$. $\square$

*Consequences (Proved).*
- No one-dimensional sliding chain, with any drift (stalled rank 2, rank-1 $\Z_4$ steps, anything), is ill-conditioned: $\lambda_{\min}\ge1/4$, and with thickening $\ge1/8$. The Gershgorin row sums $1$ (Cor 4.3(iii)) and $1.09$ (rank-1 $\Z_4$) are an artefact of Gershgorin; they do not indicate conditioning loss.
- Hence $\mathrm{cap}\le b^\ast G^{-1}b\le4\sum_p\lvert\langle\tau_p,\psi\rangle\rvert^2\le4MF$ for **every** target $\psi$: a chain amplifies by at most the constant $4$ ($8$ thickened), i.e. $a=1$.
- The lemma is local: it only uses that each window has a "corner" that no other window reaches. It extends verbatim to any family of coordinate windows in which each window $W$ has two coordinates $s,t\in W$ with no other window containing both (e.g. windows of one ordering with distinct left ends, any widths $\ge2$, no window nested in another).

### 1a. Numerics (seeds 1-9; $L$ up to $256$, $m$ up to $14$)

Random members of each drift class, `c1_gram.py scan`:

| drift | certified $\mathrm{rk}(1..5)$ | $\lambda_{\min}$, $m=8$, $L=16/64/256$ | $\lambda_{\min}$, $m=14$, $L=16/64/256$ | $A_3$ range |
|---|---|---|---|---|
| none (glued, KMS) | $0,0,0,0,0$ | $0.336/0.332/0.332$ | $0.336/0.333/0.333$ | $0.26$-$0.38$ |
| stalled rank 2, $\beta+\epsilon_i[u_i\cdot y]$ | $\le2$ all $d$ | $0.66/0.59/0.44$ | $0.668/0.667/0.666$ | $0.45$-$0.54$ |
| stalled rank 2, star $\beta+2(v\cdot y)(w_i\cdot y)$ | $\le2$ all $d$ | $0.35/0.40/0.47$ | $0.669/0.666/0.666$ | $0.38$-$0.56$ |
| rank-1 $\Z_4$ steps, growth $1$ | $1,2,3,4,\le5$ | $0.45/0.47/0.46$ | $0.481/0.478/0.477$ | $0.63$-$0.69$ |
| rank-1 diagonal steps (product states) | $1,\le2,\dots$ | $0.46/0.41/0.37$ | $0.448/0.428/0.424$ | $0.59$-$0.68$ |
| random phases | large | $0.87/0.84/0.83$ | $0.983/0.982/0.977$ | $\approx1.00$ |

Adversarial annealing of $\lambda_{\min}$ (`c1_gram.py adv`, $L=8..32$, $m=6..10$, up to $2\cdot10^4$ moves):
- unconstrained phases, from random start: $0.55$-$0.76$; from constant start: never below the glued chain ($0.3296$ at $m=6$, $L=32$);
- within stalled rank 2 ($\epsilon_i,u_i$ free): $\ge0.341$; within rank-1 growth: $\ge0.398$; within the star family: $\ge0.329$.

**No decay in $L$ in any class**; the minimum over everything tried is the glued (zero-drift) chain, $\lambda_{\min}\to1/3$ (KMS with ratio $1/2$), consistent with Lemma 1.1's $1/4$. $A\le1.0$ in all random draws and $A\le1.10$ in the $\lambda_{\min}$-adversarial ones (random-start, $m=6$), i.e. no chain captures noticeably more than the sum of its pieces' fidelities.

### 1b. The dangerous sign pattern (coordinator / referee 31 request)

Referee 31: with positive signs the stalled unthickened Gram is $\tfrac12I+\tfrac12\mathrm{KMS}(\tfrac12)$, $\lambda_{\min}\ge2/3$ (my stalled $m=14$ runs give $0.666$-$0.668$, agreeing). The only way to $\lambda_{\min}\to0$ is $G_{ij}\approx-\bar u_iu_j2^{-d-1}$ for all $d<m$, i.e. (after rephasing the pieces) $G=\tfrac32I-\tfrac12\mathrm{KMS}(\tfrac12)$, whose $\lambda_{\min}=\tfrac32-\tfrac12\lambda_{\max}(\mathrm{KMS})\to0$ (only like $L^{-2}$, not exponentially).

**Can chain Gauss phases realise it? No (Proved, by Lemma 1.1):** every realisable chain Gram has $\lambda_{\min}\ge1/4$, whereas $\tfrac32I-\tfrac12\mathrm{KMS}$ has $\lambda_{\min}<1/4$ once $\lambda_{\max}(\mathrm{KMS}(\tfrac12))>5/2$, i.e. for $L\ge5$ or so. So the global sign pattern is inconsistent, although each single entry can be negative.

*Local catalogue (Proved, direct evaluation).* The normalised Gauss sum $2^{-z}\sum_{y\in\F_2^z}i^{\psi(y)}$ of a relative phase of rank $\le2$ with $\psi(0)=0$ takes the values:
- rank $0$: $1$, or $0$ (nonzero real linear part);
- rank $1$ ($\Z_4$ diagonal): $(1\pm i)/2$, or $0$;
- rank $2$: $\pm\tfrac12$, $\pm\tfrac i2$, or $0$. E.g. $(-1)^{y_1y_2}\to+\tfrac12$, $(-1)^{y_1y_2+y_1+y_2}\to-\tfrac12$, $i^{[y_1]-[y_2]}\to+\tfrac12$, $i^{-[y_1]-[y_2]}\to-\tfrac i2$.

Within the two "pure" stalled families ($\beta+\epsilon_i[u_i\cdot y]$ and the star $\beta+2(v\cdot y)(w_i\cdot y)$) no entry is ever negative real: the values are $2^{-d}\{1,\tfrac12,\pm\tfrac i2,(1\pm i)/2,0\}$. Negative entries need a relative real linear part $(-1)^{\ell}$ with $\ell$ in the image of the form, which the unconstrained search can use.

*Targeted numerics.* Annealing the Rayleigh quotient at $u=\mathbf 1$ (all entries pushed to $-1$) and at $u_i=(-1)^i$, over unconstrained phases and over the stalled family, $m=8,12$, $L=16,48$, $2\cdot10^4$ moves: resulting chains have $\lambda_{\min}\ge0.38$ (stalled, alternating $u$), $\ge0.61$ (stalled, $u=\mathbf 1$), $\ge0.78$ (unconstrained, $u=\mathbf 1$). No trend in $L$.

### 1c. Calibration against route 28 (coordinator request)

Route 28 Thm 2.2 is the same statement as Lemma 1.1 (private fraction $\ge1/4$ for non-zigzag interval chains). Checks:
1. **No value below $1/4$ was ever found** (all families, all adversaries, $\approx4\cdot10^5$ annealing moves in total). Thm 2.2 / Lemma 1.1 stand.
2. **Predicted limits, all confirmed** (exact 28 Ex 1.2 / 1.3 phases, $m=14$, $L=512$):

| family | 28's limit | $\lambda_{\min}$ ($m=14$; $L=64/256/512$) |
|---|---|---|
| Ex 1.2, $(\sigma,\mu)=(0,0)$ and $(1,0)$ | $2/3$ | $0.66667/0.66657/0.66657$; $0.66687/0.66681/0.66681$ |
| Ex 1.2, $(0,1)$ | $0.4748$ | $0.47694/0.47495/0.47485$ |
| Ex 1.2, $(1,1)$ | $1/3$ | $0.33439/0.33338/0.33333$ |
| Ex 1.3 ($\Z_4$, ratio $(1+i)/4$) | $0.4776$ | $0.47786/0.47766/0.47765$ |

3. **Infimum over all phase patterns.** Unconstrained annealing (random, constant, and Ex 1.2(1,1) starts):
   - $m=2$: $0.2645$ ($L=12$), $0.2539$ ($24$), $0.2510$ ($48$), $0.25026$ ($96$). **The bound $1/4$ is sharp** (approached from above as $L\to\infty$).
   - $m=3$: $0.2776$ ($L=48$); $m=4$: $0.282$-$0.290$; $m=5$: $0.340$; $m\ge6$: nothing below the $1/3$ classes (glued chain, Ex 1.2(1,1)); best $0.3296$ at $m=6$, $L=32$ (finite-$L$ effect of the far entries $2^{-m}$).
   - So the infimum is in $[1/4,1/3]$ as 28 conjectured: $\to1/4$ at $m=2$, and apparently $1/3$ for $m\ge6$ (search evidence only).
4. Capture in these families: $A=\mathrm{cap}/\sum\mathrm{fid}\le1.02$ for all of Ex 1.2/1.3 (max $1.0165$, Ex 1.2(0,1), $m=14$, $L=64$). The largest $A$ seen anywhere in §1 is $1.49$, at $m=3$ (where $D^n_3$ meets each window in one point, so this is the $1/\lambda_{\min}$ slack on a trivial target, with $R\le0.007$).

### 1d. Capture of $D^n_3$, $D^n_5$ by chains (task item 2)

The chain is embedded as in 25: coordinate windows of $[n]$, $n=L+m-1$ (plus $t$ thickening coordinates $e_t$, whose pieces $V_{W\cup\{t\}}$ also see weight-$(k-1)$ points of $W$). Since $\mathrm{cap}$ and $F$ both scale as $1/N$, $R$ does not depend on $N$.
- **Upper bound (Proved, Lemma 1.1):** $\mathrm{cap}\le4\sum_p\mathrm{fid}_p$; a full window has $\mathrm{fid}\le\binom mk^22^{-m}/N\le\tfrac12F$ at $k=3$, so $R\le2$ unconditionally.
- **Measured.**
  - Maximum of $R_3$: $0.295$ ($R$-maximising anneal, stalled family, $m=10$, $L=8$), falling with $L$ ($0.21$ at $L=16$, $0.17$ at $L=32$).
  - Maximum of $R_5$: $0.176$ ($m=14$, $L=8$, unconstrained anneal). This is limited by $m\le14<17$, the optimal flat size at $k=5$.
  - Thickened chains ($3$ directions): $R_3\le0.09$, $A\le0.34$.
  - Worst ($\lambda_{\min}$-minimising) chains: $R_3\le0.19$, $A_3\le1.10$.
  - $A=\mathrm{cap}/\sum\mathrm{fid}$ is $\le1$ for every structured drift and $\le1.1$ adversarially (apart from the trivial $m=3$ case, §1c).
- **So creeping chains capture at most about the sum of their pieces' fidelities: no amplification, $a=1$.**

## 2. Two- and higher-dimensional product-window lattices (route 29 §5.2(iii))

Code `c1_lattice.py`: $Y=Y_1\sqcup\dots\sqcup Y_D$, windows $W_{\mathbf i}=\bigsqcup_dW^d_{i_d}$ (sliding windows of width $m$ in each block), arbitrary $\Z_4$ phases on the $Dm$ window coordinates.

**Lemma 2.1 (product corners). Proved.** For any phases, $\lambda_{\min}\ge4^{-D}$, uniformly in the lattice size. *Proof.* The point set $\{y:\ y\text{ has both end coordinates of every }W^d_{i_d}\text{ set}\}$ lies in no other product window (each block's corner is private to its 1D window), and it carries $4^{-D}$ of the piece's mass. Apply the argument of Lemma 1.1. $\square$
For product phases $\omega=\bigotimes_d\omega^d$ the Gram is $\bigotimes_dG^d$, so $\lambda_{\min}=\prod_d\lambda_{\min}(G^d)$: the $m=2$ adversarial chain gives $\approx4^{-D}$, so **the $4^{-D}$ is sharp up to $L\to\infty$**, and the glued ($\omega\equiv1$) lattice has $\lambda_{\min}\approx3^{-D}$ (exponential in $D$, but it is a single glued cluster).

Numerics ($m=3,4$):

| phases | $D=1$ ($L=6$) | $D=2$ ($6\times6$ / $12\times12$) | $D=3$ ($6^3$ / $5^3$, $m=4$) | $D=4$ ($4^4$) | $A_3$ |
|---|---|---|---|---|---|
| glued (const) | $0.363$ | $0.132$ / $0.106$ | $0.048$ / $0.047$ | $0.0198$ | $0.42\to0.06$ (decreasing in $D$) |
| stalled rank $\le2$ total (random $\epsilon[u\cdot y]$ on the product window) | $0.409$ | $0.334$ / $0.387$ | $0.417$ / $0.505$ | $0.461$ | $\le0.52$ |
| product of Ex 1.2(1,1) | | $0.131$ / $0.113$ ($\to1/9$) | $0.080$ | | $\le0.66$ |
| random | | $0.75$ / $0.72$ | $0.90$ | | $\approx1.0$ |

Piece-level annealing of $\lambda_{\min}$ on $4\times4$, $6\times6$, $8\times8$ lattices ($m=3,4$, $1.5\cdot10^4$ moves) never went below the product patterns. **No dependence on lattice size; route 29's sign question has answer "uniformly positive, $\ge4^{-D}$" for every $D$ (Proved), with the stalled rank-2 lattices at $\approx0.33$-$0.5$ numerically.** The glued lattice shows that exponential smallness in $D$ does occur, but with $A$ falling like $\approx3^{-D}$-ish, i.e. anti-amplification (a product lattice's capture of $D^n_k$ splits over $\le\binom{D+k}{k}$ weight compositions, each a product of per-block captures, route 29 Lemma 2.5).

## 3. Nested ladders (route 30 PCC test; referee 32 sanity check)

Code `c1_ladder.py`: $\tau_j=2^{-(m-j)/2}i^{\phi_j}\mathbf 1[\mathrm{supp}\,y\subseteq[j,m)]$, $j<L\le m$; $\phi_{j+1}=\phi_j\vert+\mathrm{step}_j$ with step $\epsilon[u\cdot y]$ (rank-1 $\Z_4$) or $2(u\cdot y)(v\cdot y)$ (rank 2). "Peeled" = Gram of the pieces of dimension $>T$ restricted to the complement of $U=V_{[m-T,m)}$ (the union of the low supports).

- **Sanity (referee 32):** equal phases give $\lambda_{\min}=0.2929,0.1974,\dots,0.1736$ at $L=2..14$, converging to $(1-2^{-1/2})/(1+2^{-1/2})=0.1716$. Code confirmed.
- Random steps ($m=14$, $L\le14$): $\lambda_{\min}\ge0.25$ (rank 1), $\ge0.42$ (rank 2).
- **Adversarial steps** ($m=14$, 3000 moves per $L$, $T=5$), full / peeled:

| $L$ | 4 | 6 | 8 | 10 | 12 | 14 |
|---|---|---|---|---|---|---|
| rank-1 $\Z_4$ | $0.280$ | $0.212$ | $0.242$ | $0.221$ / $0.226$ | $0.150$ / $0.182$ | $0.094$ / $0.243$ |
| rank 2 | $0.455$ | $0.399$ | $0.261$ | $0.097$ / $0.095$ | $0.150$ / $0.332$ | $0.041$ / $0.386$ |

  The full $\lambda_{\min}$ drops only once the ladder reaches pieces of dimension $\le4$ ($L\ge10$); the peeled one stays $\ge0.18$ except one run. Larger $m$ runs are on the box (below).
- **Box, $m=16$** (dims $16..17-L$; $T=6$; 2500 annealing moves; 3 seeds; objective = full or peeled $\lambda_{\min}$). Minimum over seeds:

| $L$ | 4 | 6 | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|---|---|
| smallest piece dim | 13 | 11 | 9 | 7 | 5 | 3 | 1 |
| rank-1 $\Z_4$: full | $0.362$ | $0.276$ | $0.268$ | $0.197$ | $0.192$ | $0.131$ | $0.109$ |
| rank-1 $\Z_4$: peeled (min) | – | – | – | – | $0.160$ | $0.137$ | $0.227$ |
| rank 2: full | $0.455$ | $0.270$ | $0.203$ | $0.341$ | $0.168$ | $0.066$ | $0.033$ |
| rank 2: peeled (min) | – | – | – | – | $0.169$ | $0.178$ | $0.313$ |

  ("–" = no piece of dimension $\le T$, so peeled = full.)
- **Box, $m=18$** (partial): $L=4$: $0.375$ / $0.515$; $L=6$: $0.276$ / $0.468$ (rank 1 / rank 2), identical to $m=16$.

**Reading.**
- *All-high ladders* (every piece of dimension $>T$; $L\le10$ at $m=16$): $\lambda_{\min}$ levels off at about $0.2$ for both step types. There is no sign of exponential decay; the values sit at or above the equal-phase KMS limit $0.1716$.
- *Full ladders:* $\lambda_{\min}$ falls roughly by $\times\tfrac12$ per two steps once the bottom reaches dimension $\le5$ (rank 2: $0.17\to0.066\to0.033$). But this is carried by the **low** pieces (dimension $1$-$5$, which on a few coordinates behave like arbitrary vectors).
- *Peeled Gram* (the PCC object: high pieces on $U^c$): stays $\ge0.137$ in every run, including runs that minimise it directly.
- **No PCC violation candidate.** Caveat: the ladders are at most $m=18$ long, so on this range "exponential in $L$" can be excluded only at rates $\gtrsim2^{-L/10}$.
- *Correction to the peeled minimum.* The local $m=14$, $T=5$, $L=10$ rank-2 run (dims $5..14$) has peeled $\lambda_{\min}=0.095$. A longer local anneal at $m=12$ (8000 moves) gives the following full $\lambda_{\min}$ (rank 2 / rank 1):

| $L$ | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| smallest dim | 9 | 7 | 5 | 3 | 1 |
| rank 2 | $0.180$ | $0.181$ | $0.081$ | $0.132$ | $0.016$ |
| rank 1 | $0.220$ | $0.169$ | $0.124$ | $0.154$ | $0.119$ |

  So the value depends on the **smallest piece dimension** $d_{\min}$, not on $L$:
  - $d_{\min}\ge7$: $0.17$-$0.26$ at $L=6,8,10$ (for $m=12,14,16$);
  - $d_{\min}=5$: $0.08$-$0.10$ at $L=8,10$;
  - $d_{\min}=1$: down to $0.016$.

  At fixed $d_{\min}$ there is no decay in $L$. Pieces of dimension $\le6$ are "low" in any application ($T\gg\log n$), and there the Gram is that of nearly arbitrary short vectors.

### 3a. Box runs (c1-sa): longer anneals
- **1D chains, unconstrained phases, $6\cdot10^4$ moves, $L=32,64$, 2 seeds × 2 starts:** minima $0.2772$ ($m=3$), $0.289$ ($m=4$), $0.311$ ($m=5$), $0.329$ ($m=6$), $0.333$ ($m=8$), $0.334$ ($m=10$). Nothing below $1/4$; for $m\ge6$ nothing below the $1/3$ classes.
- **$D=2$ lattices, $6\cdot10^4$ moves, $6\times6$ and $10\times10$:** minima $0.0730$ ($m=2$; bound $1/16=0.0625$), $0.177$ ($m=3$), $0.119$ ($m=4$, from the product of Ex 1.2(1,1)). All above Lemma 2.1. $A_3\le1.39$ (at $m=2$, where each window holds no layer-3 point at all and the target is seen only through products; $R_3\le0.015$).
- **Looped chains (route 28 (C1$^\ast$)(a)):** windows of a linear recurrence $v_{s+p}=v_s+v_{s+1}$ with $p=10,11,12$, $m=8$, $L=16,48$. The hull has dimension $p$ (a single-hull cluster), and the private fraction drops to $0$-$0.06$.
  - Glued phases: $\lambda_{\min}$ decays with $L$ ($0.215\to0.062$ at $p=10$).
  - With Ex 1.2(1,1) or random phases, and after $2\cdot10^4$ annealing moves, it stays $\ge0.218$ and $\ge0.45$.
  - $A_3\le1.03$ everywhere, i.e. no amplification. This matches 28's reading that loops reduce to single-hull clusters.
- **Long-range dependent generators** ($v_s=e_s+e_{s-q}$, $q\in[2,2m]$): still interval-like (triangular), private fraction $1/4$; $\lambda_{\min}\ge0.33$.

## 4. (C2) distinct-phase hubs

Code `c1_hub.py`. Common flat $Z=V_{[0,m-c)}$; $H\in\{1,2\}$ hubs $V_{Z\cup H_h}$ and $K=2^c$ neighbours $V_{Z\cup T_j}$, all of dimension $m$, each meeting every hub exactly in $Z$ (codimension $c$). The $T_j$ are drawn from a pool of $P$ disjoint $c$-sets: $P=1$ puts all neighbours on one flat, $P=K$ makes them meet pairwise only in $Z$. On $Z$ a neighbour's phase is the hub phase plus a random relative form of rank exactly $r\in\{0,1,2,c,2c-1\}$ ($<2c$); off $Z$ it is random. The runs used $m=10$, $c=2,3,4$, $20$ random trials per cell (all local, $<1$ min).

- **$\lambda_{\min}$ (worst over trials):** $0.50$ at $c=2$, $P=1$, $r=0$ (rank-0 neighbours on one flat, i.e. same-phase near-duplicates); otherwise $0.54$-$0.95$.
  - For $P=K$ it equals $1-2^{-c}$ exactly ($0.75$, $0.875$, $0.9375$), which is the private-mass value: $V_{Z\cup T}\setminus Z$ is private.
- **Capture:** $A_3=\mathrm{cap}/\sum\mathrm{fid}\le1.025$ over all $1440$ hub instances, and $R_3\le0.06$.
- **Lemma 4.1 (Proved, private mass).** If the extension sets $T_j$ and $H_h$ are pairwise disjoint, every piece has private fraction $1-2^{-c}$, so $\lambda_{\min}\ge1-2^{-c}$ whatever the phases and ranks. A hub can therefore be ill-conditioned only through pieces that *share* extension directions. If they all share one flat ($P=1$), the neighbours form a single-flat phase cluster on $V_{Z\cup T}$, which is route 04 Thm 4.2 territory. If they share $O(\log M)$ directions, route 29 Lemma 2.5 (tensor reduction) applies.
- I did not run an adversarial hub search (random only), because Lemma 4.1 already leaves only shared-direction hubs, and those are single-flat clusters or route 29's family.

## 5. Route 33 requests

### 5a. Dependent-triple star (`c1_star.py star`)
Setup:
- the hub is $A=\F_2^m$;
- for $b<q$ and each functional $f\in\{x_{2b},x_{2b+1},x_{2b}+x_{2b+1}\}$ there is a neighbour $\ker f\oplus\mathrm{span}(e_t)$ with its own fresh outside coordinate $t$, so $p=3q$ neighbours;
- the hub has **no private point**, since every $x$ lies in one of the three kernels for each $b$.

Results, $m=8,10$:

| phases | $p=3$ | $6$ | $9$ | $12$ | $\lambda_{\min}(p+4)$ | max point capture on the hub, $/(\#\text{pieces at }x\cdot2^{-m})$ |
|---|---|---|---|---|---|---|
| glued (all $0$) | $0.3486$ | $0.2500$ | $0.1972$ | $0.1635$ | $2.44$-$2.62$ | $1.000$ (point cap $=(q+1)2^{-m}$) |
| random $\Z_4$ (30 trials, min) | $0.879$ | $0.841$ | $0.804$ | $0.785$ | $6.2$-$14$ | $\le1.12$ |
| random real $\pm1$ (200 trials, min) | $0.790$ | $0.800$ | $0.774$ | $0.738$ | $5.5$-$13.8$ | $\le1.24$ |

- The prediction $\lambda_{\min}\ge c/(p+4)$ holds, with $c\approx2.44$ at the glued extreme. The glued star is the worst case, and it is exactly $\Theta(1/p)$, i.e. polynomial, not exponential.
- Random phases are far better conditioned.
- Point capture never exceeds $1.24\times$ the orthonormal count, i.e. there is no point amplification in the hub cell.

### 5b. Route 04 Conj 3.2 (point capture of $N$ phases on a $d$-flat vs $N^22^{-d}$)
- **$N=2$ exactly (Proved, by the Gauss-sum catalogue of §1b).** $2^d\,\mathrm{cap}(\delta_0)=(2-2\,\mathrm{Re}\,g)/(1-\lvert g\rvert^2)$ with $g=\langle s_1,s_2\rangle$. Over the admissible values ($\lvert g\rvert=2^{-r/2}$, phase an eighth root of unity, rank-1 phases only $e^{\pm i\pi/4}$) the maximum is $4=N^2$, at $g=-\tfrac12$ (relative phase $(-1)^{y_1y_2+y_1+y_2}$). Rank $3$ gives $2.857$, rank $4$ gives $2.667$. So Conj 3.2 is tight with $C=1$ at $N=2$.
- **$N\ge3$, search.**
  - A plain annealer over the phases (`c1_star.py c32`, box, $5\cdot10^4$ moves, 8 runs per cell) is too weak: it never even reaches the known $N^2$ cases, and reports $\le0.71\,N^22^{-d}$. It is discarded.
  - A greedy + exchange search in the style of 01's `capsa` (`c1_c32g.py`) uses candidates made by 1-4 moves (rank-2 blocks $(-1)^{x_sx_t+c_1x_s+c_2x_t}$, single $Q$ or $\Z_4$-diagonal flips, and random states), with pool 2000-3000. It **reproduces the extremal constructions exactly**: $2^d\mathrm{cap}=N^2$ at $N=2,4,8,16$ ($d=8$, reaching $\mathrm{cap}=1$ at $N=16=2^{d/2}$) and at $N=8$ ($d=10$). These are tensor products of the 2-qubit pair $\{1,(-1)^{y_1y_2+y_1+y_2}\}$, whose span contains $\delta_0$ on each pair.
  - Values of $2^d\mathrm{cap}/N^2$, local runs:

| $d$ | $N=2$ | $3$ | $4$ | $5$ | $6$ | $8$ | $12$ | $16$ | $32$ |
|---|---|---|---|---|---|---|---|---|---|
| 8 | $1$ | $0.778$ | $1$ | | $0.611$ | $1$ | | $1$ ($\mathrm{cap}=1$) | |
| 10 | | $0.778$ | | $0.760$ | $0.778$ | $1$ | $0.722$ | $0.723$ | $0.512$ |

  - Box runs (3 seeds, pool 3000, 4 exchange passes), best of 3:
    - $d=8$: $N=7$: $0.755$; $N=12$: $0.778$; $N\ge24$: $\mathrm{cap}=1$ (saturated; $N\ge2^{d/2}$).
    - $d=10$: $N=7$: $0.755$; $N=16$: $1.000$; $N=24$: $0.536$; $N=32$: $0.496$.
    - $d=12$: $N=3$: $0.778$; $N=5$: $0.760$; $N=6$: $0.778$; $N=7$: $0.737$; $N=12$: $0.754$; $N=16$: $1.000$; $N=24$: $0.461$; $N=32$: $0.409$.
  - **Never above $N^22^{-d}$.** The maximum sits exactly at $N^2$ for powers of $2$ and below it otherwise ($2^d\mathrm{cap}=7$ at $N=3$, $19$ at $N=5$, $28$ at $N=6$). This agrees with 01's power test ($1,4,7,16,19.2,28,37.2,64$) and supports Conj 3.2 with $C=1$ (Conjecture; search evidence only). The $d=12$ runs are on the box.

## 6. Route 37 Q 6.2: phase-twisted layer targets $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_{\Lambda_3}$

Code `capsig.cpp`: agent 01's `capsp` (sparse Gram capture search, terms $d\le11$) with the target replaced by $\psi_\sigma$. Validated: $\sigma\equiv1$ at $n=10$ reproduces 01 exactly ($\mathrm{cap}_1=0.234375$, $\mathrm{cap}_2=0.5$, $R_3=0.856$).

$\sigma$ modes:
- random unimodular;
- random sign;
- $T$ on a random half $A$: $\omega^{\lvert x\wedge A\rvert}$;
- controlled-$T$ graph: $\omega^{\sum_{st\in E}x_sx_t}$ with $E$ random;
- random eighth roots;
- **alternating adversary:** after each round, $\sigma\leftarrow$ the phase of $P_S\psi_\sigma$ on $\Lambda$ for the best $M=10$ set. The next round is seeded with the old sets, so $\mathrm{cap}$ is monotone, since $\lVert P_S\psi_{\sigma'}\rVert^2\ge\lVert f\rVert_{1,\Lambda}^2/(N\lVert f\rVert^2)$ with $f=P_S\psi_\sigma$.

Reported: $R_\sigma=\mathrm{cap}_M/(MF_\sigma)$, with $F_\sigma=\mathrm{cap}_1$ found by the search. Always $F_\sigma\le F(D)$, because $\lvert\langle s,\psi_\sigma\rangle\rvert\le\lvert A\cap\Lambda\rvert2^{-d/2}N^{-1/2}$. Also reported: $\mathrm{cap}_M/(MF(D))$, which compares directly with $D^n_3$.

*Local test, $n=10$.* Random unimodular $\sigma$ gives $F_\sigma=0.33F$ and $R_\sigma\le0.89$. After 2 adversarial rounds, $\mathrm{cap}_4=0.365$, against $0.70$ for $D^{10}_3$ itself.

**Box, fixed $\sigma$** ($n=16$: $1/F=19.9$; $n=20$: $1/F=40.5$; $M\le16$; 40 s per $M$ on 16 threads). The fidelity column is $F_\sigma/F(D)$.

| $\sigma$ | $n$ | $F_\sigma/F(D)$ | $R_\sigma$ at $M=2,4,8,16$ | $\mathrm{cap}_{16}/(16F(D))$ | slope $\log(\mathrm{cap}/F_\sigma)/\log M$ at $M=16$ |
|---|---|---|---|---|---|
| $1$ ($D^n_3$) | 16 | $1$ | $1.067,1.050,0.950,0.731$ | $0.731$ | $0.887$ |
| random unimodular | 16 | $0.372$ | $0.917,0.875,0.844,0.782$ | $0.291$ | $0.911$ |
| random sign | 16 | $0.534$ | $0.918,0.875,0.861,0.796$ | $0.425$ | $0.918$ |
| $T$ on half ($\omega^{\lvert x\wedge A\rvert}$) | 16 | $0.871$ | $1.044,1.044,0.920,0.743$ | $0.647$ | $0.893$ |
| controlled-$T$ graph | 16 | $0.727$ | $1.067,1.044,0.949,0.769$ | $0.559$ | $0.905$ |
| random $\omega^{r}$ | 16 | $0.340$ | $0.997,0.953,0.891,0.879$ | $0.299$ | $0.954$ |
| $1$ ($D^n_3$) | 20 | $1$ | $1.067,1.067,1.041,0.924$ | $0.924$ | $0.972$ |
| random unimodular | 20 | $0.302$ | $1.209,1.109,1.075,1.024$ | $0.309$ | $1.008$ |
| random sign | 20 | $0.490$ | $1.000,1.000,1.019,1.003$ | $0.492$ | $1.001$ |
| $T$ on half | 20 | $1.000$ | $1.067,1.056,0.881,0.774$ | $0.774$ | $0.907$ |
| controlled-$T$ graph | 20 | $0.759$ | $1.067,1.056,1.008,0.907$ | $0.688$ | $0.965$ |
| random $\omega^r$ | 20 | $0.298$ | $0.972,1.001,1.047,1.028$ | $0.307$ | $1.010$ |

**Reading.**
- In all 10 twisted runs, $\mathrm{cap}_M(\psi_\sigma)\le\mathrm{cap}_M(D^n_3)$ at every $M$ (equality only at $M\le2$ for $T$ on half, whose best flat avoids $A$).
- Relative to $F(D)$, $\mathrm{cap}_M/(MF(D))\le1.067$ always.
- Random phases lower $F_\sigma$ to $0.3$-$0.5F$. Relative to this smaller $F_\sigma$ there is a small early gain ($R_\sigma=1.21$ at $M=2$ for random unimodular $\sigma$, $n=20$), which decays to $1.02$ by $M=16$. The exponent is $a=1.00$-$1.01$ in the unsaturated window ($n=20$).
- Structured non-Clifford twists ($T$ on half the qubits, controlled-$T$ graphs) behave like $D^n_3$ with a smaller fidelity.
- **No cheap phased layer among fixed $\sigma$.**

**Box, alternating adversary** (4 rounds; $\sigma\leftarrow\arg P_S\psi_\sigma$ from the best $M=10$ set; $M\le10$, 30 s per $M$):
- From $\sigma=1$: $D^n_3$ is a **fixed point**. The phase of $P_SD$ on $\Lambda$ is constant, so $\sigma$ never moves, and $\mathrm{cap}_{10}=0.449$ ($n=16$) and $0.248$ ($n=20$) are unchanged over the rounds.
- From random unimodular $\sigma$: the rounds raise the $M=10$ capture, $0.150\to0.202$ ($n=16$) and $0.076\to0.1435$ ($n=20$), and converge to a local optimum **far below** $D^n_3$ ($0.45\times$ and $0.58\times$ of $D$'s $\mathrm{cap}_{10}$).
  - Relative to its own $F_\sigma$ the converged target has $R_\sigma=1.26,1.19,1.11$ at $M=4,8,10$ ($n=20$), with local slope $1.16\to1.04$. This is the same early-$M$ transient as for random $\sigma$, not a growing exponent.
  - $\mathrm{cap}_M/(MF(D))\le0.66$.
- **Answer to Q 6.2 (numerical, $k=3$, $n\le20$): no phased layer cheaper than $D^n_3$ was found.** The trivial phase is a fixed point of the phase-blind optimisation, and every other $\sigma$ tried captures less at every $M$. Search evidence only, and $n\le20$ is far from asymptotic.

**Exact rank for small $n$ (route 42's version)** (`capsig`, dense-equivalent at $n\le9$, $\mathrm{cap}=1$ detection):
- Fixed $\sigma$ (5 seeds each; random sign, $T$ on half, controlled-$T$, random unimodular, random $\omega^r$):
  - $n=7$: exact capture at $M=5$-$6$ for random sign and $T$ on half; the others not by $6$. Compare $\chi(D^7_3)=3$.
  - $n=8$: $M=10$ for random sign; the others not by $10$. Compare $\chi(D^8_3)\le6$.
  - Generic phases therefore **raise** the rank.
- Alternating adversary aimed just below $\chi(D)$ ($M=\chi(D)-1$: $2$, $5$, $7$ at $n=7,8,9$; 8 rounds; 3 seeds × 4 starts):
  - the best $\mathrm{cap}_M$ reached is exactly $D$'s value: $0.97222$ ($n=7$, $M=2$), $0.97524$ ($n=8$, $M=5$), $0.93527$ ($n=9$, $M=7$);
  - no $\sigma$ reached $\mathrm{cap}=1$ below $\chi(D)$.
- So $\min_\sigma\chi(\sigma\mathbf 1_{\Lambda_3})=\chi(D^n_3)$ within the searched space for $n=7$ (and no counterexample at $n=8,9$). $\binom n3/\min_\sigma\chi$ grows exactly as for $\sigma=1$.

## 7. Route 39 Conj 2.5: $\Gamma_N(h)$ = best point capture by $N$ full-support Clifford phases on $\F_2^h$

`c1_c32g.py` (greedy + exchange; box, $h=3..12$, $N=2..32$). All values are **search lower bounds** on $\Gamma_N(h)$; for $N\ge16$ the search is visibly weak (it misses the Kerdock value $1$ at $N=2^{h/2}$ for $N=32$).

- **Structure.** $2^h\Gamma_N(h)/N^2=:c_N$ is independent of $h$ (as long as $N<2^{h/2}$):

| $N$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| $2^h\Gamma_N$ | $4$ | $7$ | $16$ | $19$ | $28$ | $37$ | $64$ | $76$ | $112$ | $256$ |
| $c_N$ | $1$ | $0.778$ | $1$ | $0.760$ | $0.778$ | $0.755$ | $1$ | $0.760$ | $0.778$ | $1$ |

  The values are multiplicative under tensor products ($c_{2N}=c_N$: $6=2\cdot3$, $10=2\cdot5$, $12=4\cdot3$). Powers of $2$ are exactly the Kerdock / pair-tensor value $N^2$. $N=2$ is Proved ($4$, §5b); the rest are search values (reached from several seeds).
- **$h_0(N)$** (smallest $h$ with $\Gamma_N(h)\le1/8$). A found value $>1/8$ certifies $\Gamma>1/8$, so these are **lower bounds** on $h_0$:
  - $h_0(2)=5$ exactly: $\Gamma_2(h)=2^{2-h}$ (Proved);
  - $h_0(3)\ge6$, $h_0(4)\ge7$, $h_0(5)\ge8$, $h_0(6)\ge8$, $h_0(7)\ge9$, $h_0(8)\ge9$, $h_0(10)\ge10$, $h_0(12)\ge10$, $h_0(16)\ge11$;
  - rule of thumb: $h_0(N)\approx\lceil\log_2(8c_NN^2)\rceil=2\log_2N+3-O(1)$.
- **Does some $N<2^{h/2-1}$ capture $\ge1/8$ of a point? Yes, by a constant factor:**
  - $h=8$: $N=7$ gives $0.1445$;
  - $h=9$: $N=10$ gives $0.1446$, and $N=8$ gives exactly $1/8$ (Kerdock).
  - The empirical threshold is $N\approx2^{(h-3)/2}/\sqrt{c_N}\approx0.8\cdot2^{h/2-1}$. So Conj 2.5's cut-off $2^{h/2-1}$ must be relaxed by a constant factor, but **$h_0(N)$ is logarithmic in $N$, well within "$h\ge\mathrm{polylog}(N)$"**.
- **$m(5)$, $m(6)$** (fewest phases whose span contains $\delta_0$; 4 seeds each):
  - $h=5$: $\Gamma_7=0.766<1$, $\Gamma_8=1$, so $m(5)=8$ by search;
  - $h=6$: $\Gamma_7=0.578$, $\Gamma_8=1$ by this search. But 01 §6 reports exact capture by $7$ phases at $d=6$ (its stronger `capsa` search), so $m(6)\le7$ and my greedy is not decisive at $N=7$.

## 8. Route 43 Q 2.5: hyperplane states ($\{a\cdot x=b\}$, Clifford phases), $n\le12$

`c1_hyper.py`: dense vectors; $\lambda_{\min}$ is annealed over the phases (8000 single-flip moves, 3 seeds). Families:
- random distinct hyperplanes, $M=n,2n,n^2/2,n^2$;
- `rand2` (every hyperplane carries 2 phases);
- coordinate hyperplanes $x_i=0/1$;
- prefix ladders $e_1+\dots+e_j$, offsets $0/1$.

Minimum of $\log_2\lambda_{\min}$ over seeds, $M=n^2$ (random family):

| $n$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|
| $\log_2\lambda_{\min}$ | $-10.9$ | $-7.7$ | $-5.5$ | $-3.7$ | $-2.5$ | $-1.6$ | $-1.1$ | $-0.76$ |

At $M=2n$ (all families) it is $\approx-0.35$ at $n=12$.

- Small $\lambda_{\min}$ occurs only when $M$ is comparable to the dimension $2^n$ (dimension crowding). Exact zeros at $n\le6$ are genuine linear dependences.
- As $n$ grows with $M\le n^2$, $\lambda_{\min}$ **increases**. **No exponential decay in $n$ was found.**
- *Caveat (important).* The annealer is weak for structured degeneracies. With all phases $0$ the coordinate family is **exactly dependent** ($\mathbf 1_{x_i=0}+\mathbf 1_{x_i=1}=\mathbf 1$ for every $i$, so $\lambda_{\min}=0$), and the random-start annealer does not find this for $n\ge5$. The question is only meaningful modulo exact dependences.
- *Near-dependences (Sketch).* Perturbing one state of such a relation by a Clifford phase $\omega$ moves the norm by $2(1-\mathrm{Re}\,g)$ with $g$ a Gauss sum, $\lvert g\rvert\le2^{-1/2}$ unless $\omega$ is constant. So it cannot produce small nonzero $\lambda_{\min}$. Equal-dimension (hyperplane) families showed no ill-conditioning beyond constants or crowding.
- This is consistent with route 37 §4 and 28 §1: the known exponentially ill-conditioned families (double Haar chain, glued lattices in growing $D$) use a **dimension ladder** or a growing tensor dimension. That is evidence (not a proof) that ill-conditioned directions need a ladder.

## Hand-back

**(C1) creeping drift is not real.**
- **Lemma 1.1 (Proved):** every one-dimensional sliding-window chain has $\lambda_{\min}\ge1/4$ for **any** phases, uniformly in $L$ and $m$ (private corners); thickened chains have $\ge1/8$. The bound is sharp ($m=2$ adversary: $0.25026$ at $L=96$). It is the same statement as route 28 Thm 2.2, and no value below $1/4$ occurred anywhere.
- **Consequence (Proved):** $\mathrm{cap}\le4\sum\mathrm{fid}\le4MF$.
- **Measured:**
  - route 28's limits are confirmed exactly ($2/3$, $0.4748$, $1/3$, $0.4776$);
  - the infimum over phases is $1/4$ at $m=2$ and $\approx1/3$ for $m\ge6$;
  - capture $A=\mathrm{cap}/\sum\mathrm{fid}\le1.1$ (except trivial $m=3$, $A\le1.49$ with $R\le0.007$); $R_3\le0.30$ and $R_5\le0.18$ ($m\le14$).
- The Gershgorin row sums $1$ and $1.09$ were an artefact.
- **$D$-dimensional product lattices (Proved):** $\lambda_{\min}\ge4^{-D}$, sharp. Glued lattices reach $\approx3^{-D}$, but capture falls ($A\to0.06$). The stalled rank-2 lattices stay at $0.33$-$0.5$.
- **Looped (single-hull) chains:** only glued phases decay, and $A\le1.03$.
- **Nested ladders (PCC test):** there is no decay in $L$ at fixed minimal piece dimension, and the peeled $\lambda_{\min}\ge0.095$ (mostly $\ge0.14$) for $m\le18$. The drop in the full $\lambda_{\min}$ is carried by pieces of dimension $\le5$. **No PCC-violation candidate.**

**(C2) hubs.**
- **Lemma 4.1 (Proved):** $\lambda_{\min}\ge1-2^{-c}$ when the extension directions are disjoint.
- Random hubs have $\lambda_{\min}\ge0.5$ and $A\le1.025$.
- The dependent-triple star (route 33) has $\lambda_{\min}=\Theta(1/p)$ exactly at glued phases ($\approx2.5/(p+4)$) and $\ge0.74$ for random phases. Its point capture is never above $1.24\times$ orthonormal.
- (C2) is not a source of amplification in any tested form.

**Route 37 Q 6.2 (phased layers; numerics, $k=3$, $n\le20$).**
- No $\sigma$ (random unimodular or sign, $T$ on half, controlled-$T$ graphs, random eighth roots, alternating phase-blind adversary) beats $D^n_3$. $\mathrm{cap}_M(\psi_\sigma)\le\mathrm{cap}_M(D)$ at every $M$, and the exponent is $a\approx1.0$.
- $\sigma=1$ is a fixed point of the phase-blind optimisation.
- In exact rank ($n=7,8,9$), no $\sigma$ reached $\mathrm{cap}=1$ below $\chi(D^n_3)$, and generic $\sigma$ raise the rank.
- So the phase-blind barrier did not materialise in this range (search evidence only).

**Conj 3.2 / route 39.**
- Point capture of $N$ phases on $\F_2^h$ is never above $N^22^{-h}$; it equals $N^2$ at powers of $2$, and $c_N\in[0.755,1]$ otherwise. $N=2$ is Proved.
- $h_0(N)\approx2\log_2N+3$.
- $N$ slightly below $2^{h/2-1}$ *can* capture $1/8$ (e.g. $N=7$, $h=8$: $0.1445$), so Conj 2.5's cut-off needs a constant-factor relaxation, but it stays logarithmic.
- $m(5)=8$ by search; for $m(6)$ my search found $8$, while 01 reports $7$.

**Route 43:** no exponential ill-conditioning of hyperplane families modulo exact dependences (caveat: the search is weak on structured degeneracies).

**Box:** c1-sa was created once, used, and **deleted** (confirmed: no instances). Results are in `results27.tgz` and `results27b.tgz`. Code: `c1_gram.py`, `c1_lattice.py`, `c1_flats.py`, `c1_ladder.py`, `c1_hub.py`, `c1_star.py`, `c1_c32g.py`, `c1_hyper.py`, `capsig.cpp`.

*Remarks on 31's corrections.* My Grams use the exact entries, including $2^{-m}$ (not $2^{-d}$) for $d\ge m$; they are exact, so the Cor 4.3 slip does not affect anything here.
