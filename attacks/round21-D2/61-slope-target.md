# Route 61: the slope-$\tfrac23$ programme — definitions, target, chain, status

> **COORDINATOR CORRECTION (after route 40 Part 10, Entries 36–38).** The target 32.2\*\* stated below ($\mathrm{cap}(F)\le Kr2^{-d}$) is **FALSE**. A Kerdock–Fourier dual cluster on an $s$-coset captures $N^2\,2^{-d}$ with $N=2^{s/2}\le r$ pieces (Prop 37.1). **The corrected target is 32.2\*\*\*:** $\mathrm{cap}(F)\le Cr^2\,2^{\beta}\,2^{-d}$ with $\beta=O(\log r)$. It suffices once the split is $\ell\ge3\log_2r+\beta+O(1)$ (Prop 37.2), and the chain to $\tfrac23n-O(\log n)$ is unchanged otherwise. 32.2\*\*\* is proved for single-coset bounded-codimension clusters (Props 36.1/36.2) and for low-energy families (Cor 38.2). **Open: Conj 38.3**, high-energy clusters spread over several cosets in different directions.

Statement file for the other routes. It adds no new mathematics; each item cites where it is proved and who refereed it. Labels:
- **Refereed** — checked line by line by a referee route;
- **Plausible** — written out as a proof, not yet refereed;
- **Conj** — open.

Math in $\$\dots\$$.

## 1. Definitions

- **Target and moves.** $T_{m,\gamma}=D^m_2+\gamma\delta_0$ on $V_{\rm even}(m)$, and $N_m=\binom m2$.
  - The moves are route 23's R1, R2, R2$'$ (single and cherry/Bell kills) and **R5**: a Pauli with nonzero $X$-part stabilizing $\ge2$ terms with the same sign kills all of them, at rate $\ge\tfrac23$.
  - A **residual** is an optimal decomposition of $T_{m,\gamma}$ with $r<\tfrac23m$ terms, $\lvert\gamma\rvert^2\le N_m(1+o(1))$, and no applicable move.
  - Terms are $\hat s_k=2^{-d_k/2}\omega_k\mathbf 1_{A_k}$, with $A_k=y_k+L_k$, $d_k=\dim L_k$, $\omega_k$ taking values in $U=\{\pm1,\pm i\}$, and Gram matrix $G$.
- **Post-R5 family.** An independent family in which every pair $(k,l)$, with $M=L_k\cap L_l$ and relative Hessian $b_{kl}$ on $M$, satisfies:
  - non-orthogonal pairs are **pure-$Z$**: no common stabilizer with nonzero $X$-part, overlap exactly $2^{-\dim(L_k+L_l)/2}$, and $b_{kl}$ nondegenerate on $M$;
  - orthogonal intersecting pairs are **twisted**: $b_{kl}$ has corank exactly 1 and its radical carries the twist (Gauss sum 0);
  - disjoint pairs have $b_{kl}$ nondegenerate on $M$.

  Residuals are post-R5: route 23 Lemma 16.2 (Refereed 46; follows from R5 alone, 54 §5) and route 42 Lemma 6.1 (Refereed 59).
- **Parameters.**
  - $\theta$-cluster: the terms lying in some pair with $\lvert G_{kl}\rvert\ge\theta$.
  - $\ell=\lceil2\log_2r\rceil+O(1)$, with $\ell\ge2\log_2r+\log_2(8K)$: the low/high split for (H23). Low means $d\le\ell$.
  - $f=\lceil2\log_2(2r)\rceil$ (floor) and $h=H_m\approx0.866\sqrt m$ (cap): the splits for (H52).
  - $e(d)=\max\big(\binom{d+1}2,\lfloor(d+2)^2/4\rfloor\big)$ is the maximum number of edges on a $d$-flat.
- **Band flat.** A high cluster term $F$ ($\omega_F$, $L_F$) with $\ell<d\le\ell+2\log_2r+3$. Flats above the band contribute $\le\tfrac18$ in total by mass: $\sum_F\lvert U_{lo}\rvert2^{-d_F}\le r^22^{\ell-d}$ (route 52 band correction, Refereed 58).
- **Pieces.** For each low term $t_i$ meeting $F$, the piece is $\tau_i=\Pi_Ft_i/\lVert\Pi_Ft_i\rVert$, a stabilizer state on $B_i=A_i\cap F$. Its direction space is exactly $L_i\cap L_F$ (Refereed 58). Relative to $\omega_F$, every piece is either:
  - **flat-spectrum** (nondegenerate relative Hessian): $\lvert\langle\tau_i|\hat s_F\rangle\rvert=2^{-d/2}$, and all twisted-Fourier coefficients have modulus $2^{-d/2}$; or
  - **twisted** (corank-1 twisted): $\langle\tau_i|\hat s_F\rangle=0$.

  Piece dimensions satisfy $m_i\le\ell<d$.
- **Capture.** $\mathrm{cap}(F)=\lVert P_{\mathrm{span}\{\tau_i\}}\hat s_F\rVert^2$. It is always $\ge\lVert P_{lo}\hat s_F\rVert^2$ (route 23 Prop 31.1 = route 42 Lemma 8.1; Refereed 58, 59).

## 2. The hypotheses

- **Conj 32.2\*\* (unified target; coordinator, merging routes 58 and 59).** There is a constant $K$ such that, in every residual, for every band flat $F$ and its $\le r$ pieces (post-R5, flat-spectrum or twisted, of dimension $<d$):
$$\mathrm{cap}(F)\le K\,r\,2^{-d}.$$
  This is the Bessel scale that well-conditioned families attain (Prop 31.1).
- **(H23)** (route 23 Conj 24.4, "no capture"). In every $\theta$-cluster, $\lVert P_{lo}S_{hi}\rVert^2\le\tfrac14$.
- **(H52)** (route 52 Conj 52.1, multi-term form). There are $c<1$ and $C$ such that every unit combination $x$ of the terms with dimension in $(f,h]$ satisfies
$$\mathrm{dist}\Big(\textstyle\sum x_t\hat s_t,\ \mathrm{span}\{\hat s_l:d_l\le f\}\Big)^2\ge2^{-ch}m^{-C}.$$
  The single-term version does not suffice (Refereed 58).

**Relations.**
- **32.2\*\* ⇒ (H23)** (Refereed 58, gap fixes 1(b), 2, 3):
  - by Frobenius, $\lVert P_{lo}S_{hi}\rVert^2\le\sum_F\lVert P_{lo}\hat s_F\rVert^2$;
  - band flats contribute $\le r\cdot Kr2^{-\ell}\le\tfrac18$;
  - flats above the band contribute $\le\tfrac18$ by mass.
- **32.2\*\* ⇒ route 59's 32.2$'$** (threshold $\tfrac14$) **⇒ route 42's Conj 10.1** (direction-diverse case).
- **The original Conj 32.2 does NOT imply (H23)** (Refereed 58). It fails on three counts: per-flat threshold $\tfrac12$, twisted pieces excluded, and a range that is too short.
- **(H23) and (H52)** are two independent sufficient hypotheses. No implication between them is known. Both say that low/floor terms cannot reproduce high/middle combinations in a band of width $O(\log r)$ above $\approx2\log_2r$.

## 3. The implication chain to $\chi(D^n_2)\ge\tfrac23n-O(\log n)$

The base is route 39's reset: $\chi(D^m_2+\gamma\delta_0)\ge\chi(D^m_2)-1$, restarting whenever $m$ shrinks by a factor $1+1/\sqrt2$. Its moves contribute rate $\ge\tfrac23$, with R5 added (Refereed 39, 46). So it suffices to show that **no residual exists**.

**Route via (H23):**
1. (H23) ⇒ $\Lambda\ge\tfrac14$, where $\Lambda=\lambda_{\min}$ of the Schur complement of the high part modulo the low span. $\Lambda\ge\tfrac12-\lVert P_{lo}S_{hi}\rVert^2$ because $G_{hi}\succeq\tfrac12I$ (route 23 Prop 24.2; Refereed 58).
2. $\Lambda\ge\tfrac14$ ⇒ (PC) with $\kappa=6$: $\sum_{k\in F}\lVert P_{\mathcal C}\hat s_k\rVert^2=O(s^6\theta^2/\Lambda)$ (Prop 24.1; Refereed 58).
3. (PC) ⇒ no residual (route 23 Thm 23.1 via Thm 22.1 / Thm 13.1, using Cor 3.2 $\lvert\langle\mathbf 1_{E'}|\hat s\rangle\rvert^2\le225/32$ and $e(\kappa\log_2r+O(1))=O(\log^2m)$; Refereed 58).
   - The bound is $r\ge\min\big(\tfrac2{225}\tfrac{N_m^2}{N_m+\lvert\gamma\rvert^2},\ \tfrac{N_m}{2e(D)}\big)\ge\tfrac23m$.

**Route via (H52):**
1. (H52) ⇒ (W$_8$): $\lambda_{\min}(\Sigma')\ge11r^22^{f-h}$ (route 52 Prop 3.4; Refereed 58).
2. (W$_8$) ⇒ leakage $\Lambda(h)\le\tfrac14$ (Thm 2.3, needs $h-f\ge2\log_2r+3$; Refereed 58).
3. Leakage $\le\tfrac14$ for one $h\in[2\log_2(2r),H_m]$ ⇒ no residual (Thm 1.1 / Cor 1.2; Refereed 58).

**Fixes carried along.**
- The Prop 31.1 caveat is vacuous (58).
- The band width is $2\log_2r$ in aggregate, not $\log_2r$ (52, 58).
- Route 42 Prop 1.1(a) "iff" needs (H$^+$); every use needs only the upper bound (59).
- Route 42 Cor 9.2 needs $\rho:=1+\max\dim(L_j\cap L_{j'})-w$ (59).
- The depth lemma exponent is the DAG height, with $K=0$ handled separately (54).

## 4. Proved special cases (a counterexample must avoid all of them)

| case | statement | source | status |
|---|---|---|---|
| dimension $\le1$ | families of points and lines have $\lambda_{\min}\ge1/(4(s+1)^2)$ (magnetic Laplacian); pieces of dimension $\le1$ never capture (cover $\le2r<2^{d-1}$) | 42 Thm 3.1; 23 Lemma 33.1 | Refereed 59; Plausible |
| all-high / all-low | (PC) holds if every cluster term has dimension $\ge2\log_2s+2$, or every one has dimension $\le\ell$ (this includes every Fibonacci/plane chain) | 23 Cor 24.3(a),(b) | Refereed 58 |
| small cover / polynomial low part | low supports cover $\le\tfrac14$ of the high mass; or $\lambda_{lo}\ge s^{-b}$ | 23 Cor 24.3(c),(d) | Refereed 58 |
| gap in dimension | an empty window $(\delta,\delta+2\log_2(4s)]$ gives (PC), so a counterexample is a dimension staircase | 42 Thm 5.2, Cor 5.3 (with Lemma 7.1) | Refereed 59 |
| private points | high terms split into $H_1$ with private mass $\ge\tau$ (one private point if $d_j\le D_\theta-6\log_2r-8$) and $H_2$ with cover $\le\tfrac14$ | 23 Thm 28.3 | Refereed 58 |
| small components | components of the non-orthogonality graph with excess volume $\le0.86\sqrt m-O(\log m)$ | 23 Thm 26.2, Cor 26.3 | Refereed 58 |
| aligned clusters | common $W$ inside all pieces with $w\ge\rho+2\log_2(4s)$ gives no capture; also mixed with a sparse non-aligned remainder (aggregate cover $\le\tfrac18$) | 42 Cor 9.2 ($\rho$ fixed); 23 Thm 36.1, Cor 38.1 | Refereed 59; Plausible |
| Bessel-scale coset pieces | the coset-piece case of 32.2\* | 23 Cor 38.1 | Plausible |
| bounded-dimension ill-conditioning | a family of dimension $<d-\log_2(4N)$ cannot capture, since capture needs support $\ge2^d/4$ | 40 Prop 30.1; 42 Cor 8.3 | Plausible; Refereed 59 |
| pivoted chains | $\lambda_{\min}\ge M^{-1}(K2^{\Delta/2}+1)^{-2\lceil M/g\rceil}2^{-d_{\max}}$, and a pivoted chain has $\le d$ links inside $F$ | 40 Lemma 19.1 | Refereed 54 |
| small instances | $\le8$ pieces in $\mathbb F_2^8$, piece dimension 3–7: no capture $\ge\tfrac12$, **except twisted fattened chains at $w\approx4$**. Those have capture $\le\tfrac12$, but $(\tfrac14,\tfrac12]$ is not excluded | 42 Part 4 §14–15 | Plausible |

Two useful necessary conditions on any capturing family inside $F$ (route 23 §35, Plausible):
- **cover:** $\sum2^{m_i}\ge2^{d-1}$;
- **generation:** the relative forms generate $\ge(d-1)/3$ directions (Warning bound: capture $\le2^{3s-d}$);
- together with ill-conditioning $\lambda_F\le2r2^{-d}$.

These conditions pull against each other. The missing step is cluster decoupling (Conj 35.1).

## 5. Extremal examples, and why none is a counterexample

- **Kerdock capture** (23 Prop 34.1; coordinator-Verified). With $d=2k$, $f$ an anisotropic $\mathbb F_{2^k}$-quadratic, and $q_a=\mathrm{Tr}(af)$:
$$\delta_0=2^{-k}\sum_{a\in\mathbb F_{2^k}}(-1)^{q_a}$$
exactly. These are $2^{d/2}$ pairwise pure-$Z$ full-support pieces capturing completely. **Not a counterexample:** the pieces have dimension $d$, but pieces come from low terms ($m_i\le\ell<d$). It shows that $\ell\approx2\log_2r$ is sharp. Half the family captures only $\le2^{-d/2}$.
- **Plane (Fibonacci) chain** (route 40; Refereed 47). Planes $P_k=\{z_k,z_{k+1},z_{k+2},s_k\}$ plus seed points. It is independent, has no shared $X$-stabilizer, and $\lambda_{\min}=O(2^{-0.528m})$. It refutes SCNC, (W) and (W$_5$). **Not a counterexample:**
  - all dimensions are $\le2$ (all-low case);
  - its span is local ($\le4\cdot$size points), so it cannot cover a band flat;
  - thickening costs $2^{(w-r)/2}$ per coset (42 Cor 4.3).
- **Dyadic chain** (23 Prop 15.1; coordinator-checked). $\delta_0=\sum_j2^{-j}(-1)^{\ell_j}\mathbf 1_{A_j}+2^{-t}\mathbf 1_{A_t}$ with $A_1\subset\dots\subset A_t$, so $\lambda_{\min}\approx2^{-t}$. **Not a counterexample:** nested terms share an $X$-stabilizer with the same sign, so R5 kills it and it is not post-R5.
  - Ring chains (route 40 Part 3) are the same story: R5 plus the depth lemma leave only $\lambda\ge1/\mathrm{poly}$ (Refereed 54).
- **Weighted path** (route 40 Entry 27). A positive-definite dyadic weighted path with $\lambda_{\min}=O(2^{-N/4})$, so no pure Gram-pattern proof can work. **Not a counterexample:**
  - no stabilizer realisation is known (the rigidity Conj 28.3 would forbid one);
  - it has bounded dimension ($\delta\le3$), so it cannot capture (40 Prop 30.1).
- **Interlacing obstruction** (Refereed 47). A plane chain plus an unrelated high close pair meets every whole-cluster $\lambda_{\min}$ condition. This is why the hypotheses are stated as projection/Schur-complement statements, not conditioning statements.

## 6. The open core, in one sentence

A counterexample to 32.2\*\* must be a post-R5 family of $\le r$ pieces of dimension $\le\ell$ inside a band flat $F$ ($\ell<d\le\ell+2\log_2r+3$) that:
- covers half of $F$;
- is a dimension staircase;
- is neither aligned nor sparse;
- has no private points and no pivots;
- has many low-rank relative Hessians;
- still captures more than $Kr2^{-d}$ of $\hat s_F$.

The smallest unresolved instance is the twisted fattened chain at $w\approx4$ in $\mathbb F_2^8$. Its local form: can $\le3$ stabilizer states on $\mathbb F_2^4$, each overlapping the uniform state by $\le2^{-3/2}$, capture it exactly? (42 Part 4.)
