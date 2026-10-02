# Route 72: the slope-$\tfrac23$ target, version 2 (supersedes `61-slope-target.md`)

Read/Write/Edit only; pure reasoning. Status labels:
- **Refereed**: checked line by line in a referee file (`58`, `59` or `70`);
- **Plausible**: proof written by its route and read by me for this file, but not refereed;
- **Conj**: open.

**Why v2.** `61` §2 used the unified target "32.2\*\*": capture $\le Kr2^{-d}$. **That target is false** (route 42 Thm 17.1, Refereed in `70`). The correct target is route 40's 32.2$^\sharp$ below.

## 1. Setting (unchanged from v1)

- Residual decomposition of $T_{m,\gamma}=D^m_2+\gamma\delta_0$ after moves R1, R2, R2′, R5 and route 39's reset. It has $r$ terms and a low/high split at dimension $\ell$.
- Post-R5 pair facts:
  - non-orthogonal pairs are pure-$Z$, with overlap $2^{-\dim(L_k+L_l)/2}$;
  - orthogonal intersecting pairs are twisted;
  - radicals are $\le1+$stick-out (route 40 Lemma 33.1).
- **Band flat:** a high term's support $F$, of dimension $d$ with $\ell<d\le\ell+2\log_2r+3$.
  - **Pieces** $\tau_i=\Pi_F\hat s_i$ are the low terms restricted to $F$. They live on flats $B_i\subseteq F$ of dimension $m_i$, with direction $L_i'=L_i\cap L_F$.
  - The **codimension** of piece $i$ is $d-m_i$. $\rho$ bounds the in-flat radicals (all pairs, including cross-class pairs).
  - $\hat s_F$ is the normalised target on $F$. Every overlap with it is exact: $\lvert\langle\tau_i|\hat s_F\rangle\rvert^2\in\{0,2^{-d}\}$ (route 58).
- **Capture:** $\mathrm{cap}_F:=\lVert P_{\mathrm{span}\{\tau_i\}}\hat s_F\rVert^2$.

## 2. The target and the chain

> **32.2$^\sharp$ (target).** There are $C$ and $c_0$ such that, in every residual and every band flat $F$, $\mathrm{cap}_F\le C\,r^2\,2^{\beta}\,2^{-d}$ with $\beta\le c_0\log_2r$ **independent of $\ell$**.

**Chain, Refereed (`58` for route 23; `70` for Prop 37.2).**
1. Put $\ell=3\log_2r+\beta+\log_2(8C)$.
2. Then $\sum_F\mathrm{cap}_F\le\tfrac14$. Flats above the band are handled by mass, with total $\le r^22^{\ell-d}$.
3. This gives (H23): $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$.
4. Then Prop 24.2, Prop 24.1 (PC), Thm 23.1 and route 39's reset give
$$\chi(D^n_2)\ge\tfrac23n-O(\log n).$$
5. (H52) is the refereed alternative entry point.

**Calibration, Refereed.**
- $Kr2^{-d}$ and 32.2\* are false: the Kerdock cluster (42 Thm 17.1, unconditional; 40 Prop 37.1) captures $2^{-k-1}(1-2^{-t})\approx\tfrac12p^22^{-d}$ with $p$ pieces.
- So the exponent $r^2$ in 32.2$^\sharp$ is forced up to constants.
- The requirement that $\beta$ be independent of $\ell$ holds for **heavy** pieces: codimension $<\log_2(4n)$ gives $\rho\le1+2\log_2(4n)$. It fails for light pieces, whose stick-out can reach about $\ell$ (`70`).

## 3. Cases of 32.2$^\sharp$ that are proved

Here $n\le r$ is the number of pieces in $F$, and $a$ is the maximal codimension within a class or coset.

**3a. Refereed (`70` unless stated otherwise).**

| Item | Family | Bound on $\mathrm{cap}_F$ |
|---|---|---|
| 40 Prop 36.1 | $N$ full pieces on one $s$-subflat | $\min(1,4N^22^{-s})\cdot2^{s-d}$ |
| 40 Prop 36.2 | one coset, codimension $\le a$ | $4N^22^{a+\rho}2^{-d}$ |
| 40 Lemma 38.1 / Cor 38.2 | energy $\sum_x\mu(x)^2-\sum_i2^{-m_i}\le2^{-\rho-2}$ | $2N2^{-d}$ |
| 40 Thm 39.1, **fixed in `70`** | coset classes, transversality $\tau\ge\rho+2\log_2(8n)$ | $15n^22^{a+\rho}2^{-d}$ |
| 40 Lemma 40.1 | bounded near-parallel degree | $2n2^{-d}$ |
| 42 Lemma 18.1 / Thm 18.2 | one single-support cluster of $p$ pieces | $4p^22^{-d}$ (sharp up to 8) |
| 42 Cor 19.1 | disjoint single-support clusters | (H23) directly, for $\ell\ge3\log_2r+3$ |
| 42 Thm 3.1 (`59`) | pieces of dimension $\le1$ | conditioning $\lambda_{\min}\ge N^{-2}$ |
| 23 Parts VI–IX (`58`) | chain, Prop 31.1 (exact overlaps), cover Lemma 33.1 | $\mathrm{cap}_F\le2\,\mathrm{cov}_F$ |

**3b. Plausible (route-proved, not refereed).**

*Route 40, Parts 12–13.*
- **Thm 42.1 (heavy-only).** If every piece has codimension $\le A$, then $\mathrm{cap}_F\le4N^22^{3A+1}2^{-d}$ (Gershgorin in $F$, with $\rho\le2A+1$).
- **Thm 43.1 (empty window).** Suppose no piece has codimension in $(A,A+g]$, $g=2\log_2r+4$. Then
$$\mathrm{cap}_F\le2\,\mathrm{cov}_L(F)+6N2^{-d}+4N^22^{3A+1}2^{-d},\qquad\mathrm{cov}_L\le N2^{-(A+g)},$$
where $L$ is the set of pieces of codimension $>A+g$.
- **Cor 43.2.** If every covered band flat has such a window at height $A\le C\log_2r$, then taking $\ell=(3C+3)\log_2r+8$ gives (H23), hence slope $\tfrac23$.
- **Entry 45 (two-block recursion).**
$$\mathrm{cap}_F(T\cup B)\le\mathrm{cap}_F(B)+\frac{2}{\lambda_T-\Xi}\sum_{j\in T}\big(\lvert g_j\rvert^2+\mathrm{cap}_{B_j}(B)\,\mathrm{cap}_F(B)\big),\qquad\Xi=\sum_{j\in T}\mathrm{cap}_{B_j}(B).$$
  - With conditioning $\lambda_B\ge N^{-\kappa}$ of the bottom block $B$, it closes in one step at the threshold $M_0=(\kappa+2)\log_2N+\rho+4$.
  - With mass bounds alone it runs away.
  - **This is the staircase reduction to (B)** (§5).
- **Entry 46.** Partial cases of (B):
  - 46.1: dimension $\le1$, with $\kappa=2$;
  - 46.2: bounded dimension is mass-negligible (Prop 30.1);
  - 46.3: a two-layer bottom with an empty window;
  - 46.4: short bottom staircases, $\lambda\ge2^{-sM_0}/e$.
  - Negative results: 46.5, the fixed point fails ($\kappa'=O(\kappa^2)$); 46.6, route 56's count does not force windows.

*Route 42, Parts 5–7.*
- **Thm 21.1 (big/small classes).** Transversality is needed only for (small piece, other class) pairs; big classes are paid by mass. The route states $30n^22^{a+\rho}2^{-d}$. With `70`'s sum-of-squares fix the constant is $15$.
- **Prop 22.1.** If the small classes have bounded class degree $\Delta$, then $\mathrm{cap}_F\le30(\Delta+1)^2n^22^{a+2\tau+\rho}2^{-d}$.
- **Lemma 23.1 (stars).** All but $\tfrac1{16}$ of the Gram energy sits on $\le n^22^{\rho+4}$ heavy points.
- Prop 20.1 (drifting chain, **False** for the subspace form of Conj 40.2), and Cor 21.2: absorbing a class raises $a$ by $\tau$, and termination is not automatic.

*Route 23, Parts X–XII.*
- **Lemma 33.2 (Warning bound).** Pieces whose Fourier forms generate $\le s$ directions capture $\le2^{3s-d}$, or $2^{2s-d}$ for real phases.
- **Prop 34.1 (Kerdock capture).** $\delta_0=2^{-k}\sum_a(-1)^{\mathrm{Tr}(af)}$ exactly. It is an elementary identity, and it is the construction behind 42 Thm 17.1.
- **Thm 36.1 (aligned cluster plus remainder).** Let $K$ be a cluster with common direction $W$, excess $\rho$ and coset multiplicity $q$, and let $\varphi'$ be the cover of the remainder. If $q2^{-(w-\rho)/2}\le\tfrac14$, then
$$\mathrm{cap}_F\le(2+4q)\varphi'+4q2^{-(w-\rho)}.$$
  - **Cor 38.1.** (H23) holds when every high flat has an aligned sub-cluster with $w\ge\rho+\log_2(128qr)$ and the aggregate non-aligned cover is $\le\tfrac18$.
  - **Bessel scale.** Coset-parallel families satisfy $\mathrm{cap}_F\le2^{\rho+1}n2^{-d}$.
- **Thm 40.1 (transverse fat classes).** Suppose the classes are fat with $q_c2^{-(w_c-\rho_c)/2}\le\tfrac14$, and cross pairs have $\dim(L_i+L_j)\ge2\log_2(4n)$. Then $\lambda_{\min}\ge\tfrac12$ and $\mathrm{cap}_F\le2n2^{-d}$.
  - Cor 40.2 gives (H23) with no light pieces.
  - With light pieces it recurses into "light pieces capturing a heavy piece". This is the same bottom problem as (B).

*Route 66 Part 3 (the (G2) side).*
- **Thm 11.1 (one band).** Take a move-free, block-coherent decomposition with a huge block and $r<m$. Put $L=\{d_k\le D_0\}$ and $H=\{d_k>D_0\}$. If
$$\Lambda=\sum_{k\in H}\lvert A_k\cap U_L\rvert2^{-d_k}\le2^{-6},$$
then $r\ge s^2/350$, and (SL$_\kappa$) holds.
  - **Cor 11.2.** Only the band $D_0<d_k\le D_0+2\log_2r+7$ matters.
  - **Thm 16.1 (capture ladder).** The same holds at every threshold $\tau_j=D_0+j(2\log_2r+7)$ below $\sqrt s$.
- **Link to this file (Plausible, my check).**
  - The proof of Thm 11.1 uses $\Lambda$ only to bound the leakage $\sum_{k\in H}\lVert\Pi_W\hat s_k\rVert^2$, where $W=\mathrm{span}\{\hat s_l:l\in L\}$.
  - By 42 Lemma 8.1 each summand is $\le\mathrm{cap}_{A_k}$ of the low pieces restricted to $A_k$. So **the (G2) residual is the same band-capture core**, with $F=A_k$ in the band above $D_0$.
  - 32.2$^\sharp$ for those pieces gives leakage $\le r\cdot Cr^22^{\beta}2^{-D_0}$. That is $\le2^{-6}$ once $D_0\ge3\log_2r+\beta+\log_2C+6$.
  - Raising $D_0$ from $2\log_2(2r)$ to this value is harmless for Thm 11.1: Gershgorin above $D_0$ only improves, and $rM_b(D_0)=O(r\log^2r)\le ms/4$ still holds.
  - Caveat: (G2) terms are move-free rather than R5-reduced. So "post-R5" must be read as the move-free Fact: non-orthogonal pairs are pure-$Z$ with the same overlap formula. This is the only point to check.

## 4. Calibrating examples

- **Kerdock cluster** (42 Thm 17.1): $p\approx2^{t}$ full pieces, capture $\approx\tfrac12p^22^{-d}$. It saturates Thm 18.2 and refutes $Kr2^{-d}$.
- **Fibonacci / plane chain** (route 40 Entries 8–9, refereed 47): post-R5, dimension $\le2$, $\lambda_{\min}=2^{-\Omega(N)}$, but support $O(N)$. So it is mass-negligible. It shows that (B) needs its second alternative, and it refutes (W2) of route 66.
- **Drifting chain of dense clusters** (42 Prop 20.1): refutes the subspace form of Conj 40.2. Thm 21.1 handles it.
- **Codimension staircase** (40 Entry 44): pieces in every codimension window up to $O(\log r)$. It defeats Thm 43.1 and the heavy/light split. **It is the residual** (§6).

## 5. The three open reductions

- **(B) Bottom conditioning** (route 40 Entry 45; Conj). In every band flat, the pieces of dimension $<M_0=(\kappa+2)\log_2N+\rho+4$ satisfy one of:
  - $\lambda_{\min}(G)\ge N^{-\kappa}$ with $\kappa=O(1)$;
  - their ill-conditioned part has total support $\le\mathrm{poly}(N)$, i.e. it is mass-negligible.
- **Conj 23.2 (hub lemma)** (route 42; Conj). After big classes are paid by mass (Thm 21.1), each small class of class degree $\Delta$ contributes $O(\Delta2^{-(\mu-\rho)})$ to $\lVert G-I\rVert$.
- **Conj 40.2′ (decomposition)** (`70`; Conj). Every post-R5 family of $n\le r$ pieces in a band flat partitions into parts that are mutually $\tau$-transverse, with $\tau\ge\rho+2\log_2(8n)$. Each part is one of:
  - a single-coset class of codimension $\le a$;
  - a fat class;
  - a bounded-degree family;
  - a part of support $\le n^22^a$.

  Here $a,\rho=O(\log r)$, independent of $\ell$.

## 6. Which implies which

Let **(S)** denote the staircase form of 32.2$^\sharp$ (stated in the box in §7).

**Known implications (all Plausible):**
1. **(S) + Thm 43.1 $\Rightarrow$ (H23) $\Rightarrow$ $\tfrac23n-O(\log n)$.** Every band flat either has an empty codimension window at height $\le c_0\log_2r$ or is a staircase.
   - Summing Thm 43.1's $2\,\mathrm{cov}_L\le2N2^{-(A+g)}$ over $\le r$ flats gives $\le2^{-3}$.
   - The rest is Bessel scale, as in Cor 43.2.
   - The same sum bounds route 66's leakage, so (S) also closes the (G2) band residual for huge blocks, subject to the move-free caveat of §3b.
   - Conversely (S) is a special case of 32.2$^\sharp$. So **(S) and 32.2$^\sharp$ are equivalent for the purpose of (H23)**.
2. **(B) $\Rightarrow$ (S).** Via Entry 45's recursion: the conditioned bottom closes in one step, and the mass-negligible part enters as cover (route 40 Part 13).
3. **Conj 23.2 $\Rightarrow$ 32.2$^\sharp$ for families with $a,\rho=O(\log r)$.** This goes through Thm 21.1 and Prop 22.1, the latter with $\Delta$ replaced by the hub bound.
   - For staircases, light pieces have $\rho$ up to about $\ell$. So 23.2 $\Rightarrow$ (S) also needs the **light-piece step** (item 2 of `70`).
4. **Conj 40.2′ $\Rightarrow$ 32.2$^\sharp$ modulo `70`'s three extra steps:** mixtures, light pieces, and Kerdock-scale fat classes. Mixtures are part of 40.2′'s statement. The fat step is outlined in `70`. **The light-piece step is again the gap.**

**Not known, in either direction:**
- *(B) vs 23.2.*
  - (B) is target-free and concerns only dimensions $<M_0$.
  - 23.2 is a Gram-deviation bound for small classes at all dimensions.
  - Neither controls the other's objects. The Fibonacci chain satisfies (B) through mass, but it is a single small class whose $\lVert G-I\rVert$ is about $1$, so 23.2's constant must absorb it through $\Delta$.
- *(B) vs 40.2′.* A transverse partition says nothing about conditioning inside a bottom part. Conversely, (B) gives no partition of the heavy layer.
- *23.2 vs 40.2′.* Both are statements about heavy classes. 40.2′ with a bounded-degree part gives 23.2-type bounds for that part only.
- 32.2$^\sharp$ implies none of the three, since each is a structure statement and 32.2$^\sharp$ only bounds capture.

**Summary of the logic:**
$$(B)\Rightarrow(S);\qquad 23.2+\text{light step}\Rightarrow(S);\qquad 40.2'+\text{light step}\Rightarrow(S);\qquad(S)\Leftrightarrow_{(H23)}32.2^\sharp\Rightarrow\tfrac23n-O(\log n).$$
**Only (B) handles the light/bottom layer by itself.** 23.2 and 40.2′ each need (B)'s content, the light-piece step, as an extra input. So (B) is the strongest of the three, and it is the only one that is known to suffice alone.

## 7. The single sharpest open statement

> **(S) Staircase capture.** There are absolute constants $C,c_0$ with the following property. Let $F$ be a flat of dimension $d$, and let $\tau_1,\dots,\tau_N$ ($N\le r$) be post-R5 pieces in $F$ whose codimension profile meets **every** window $(A,A+g]$, where $0\le A\le c_0\log_2r$ and $g=2\log_2r+4$. Then
> $$\lVert P_{\mathrm{span}\{\tau_i\}}\hat s_F\rVert^2\ \le\ r^{C}\,2^{-d}.$$

**Why this one.**
- It is exactly the residual of Thm 43.1, and by §6.1 it suffices for (H23), so for $\chi(D^n_2)\ge\tfrac23n-O(\log n)$ and for the (G2) band.
- It is implied by (B), and by 23.2 or 40.2′ plus the light-piece step.
- It is **target-dependent and allows ill-conditioning**, so the Fibonacci chain does not threaten it: capture $\le$ cover $\le N2^{O(1)-d}$.
- The Kerdock cluster shows that $r^C$ cannot be replaced by $o(r^2)$.
- Its only unsolved regime is a **staircase that mixes heavy classes with an ill-conditioned light bottom whose support is not negligible.** This is precisely the "light pieces capturing a heavy piece" recursion of 23 Cor 40.2 and 40 Entry 45.

**Recommended next attack.** Prove (S) for staircases of **bounded length**, i.e. $c_0\log_2r/g=O(1)$ windows. Entry 46.4 already gives conditioning $\lambda\ge2^{-sM_0}/e$ for short staircases. Then treat the general case by pigeonholing a window with small *mass* rather than an empty one: a mass-weighted variant of Thm 43.1, in which the window carries total support $\le2^{d-2\log_2r}$ instead of nothing.

## 8. Status in one line

- Chain: Refereed.
- Target 32.2$^\sharp$: open. It is proved (Refereed or Plausible) for every structured family listed in §3.
- Exact residual: (S), the staircase case.
- (B) $\Rightarrow$ (S). 23.2 and 40.2′ reach (S) only with the extra light-piece step.
- No implications are known among (B), 23.2 and 40.2′.
- **Update (route 76, `76-staircase-S.md`).**
  - In full-term language the light-piece step disappears.
  - 32.2$^\sharp$ follows uniformly from a single-level hand-off $\eta(D')\le\tfrac38$.
  - The new sharpest open statement is Conj 4.2 there, L$_{\rm bot}$: near-null outputs of the bottom family are localised at one level.
