# Referee R37 (round 37)

Cards: S4314, S4315, S4316, S4317, S4318. Each verdict was reached before reading the card's History. Referee files were opened only where they are the card's own proof pointer (R22, R23, R25, R27, and `attacks/round28-amax/05-referee-r25-04.md`). Nothing in `attacks/dicke-program/` or `writeup/dicke-proxy/` was opened.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4314 | Minor | yes | $e\ge1$ and (i)-(v) rederived from S4234(1),(4), S0101, S0169, S4212, S4180. The sealed text leaves $a_N$, $e^*_T$, its $U$ and $c_{-1}$ undefined; one line imports them. |
| S4315 | Minor | yes | Every identity rechecked by hand, including all 32 monomials. The substitution step needs $L(V)=\{a,b,c\}$, which no pointer shows; three-line proof in the notes. |
| S4316 | Minor | yes | Union bound, $Y(x)$ and the consequence rechecked for every $1\le k\le n$. $\delta_{n,k}$ is defined neither in the sealed text nor in `uses`; read it as the indicator of $\Lambda_k$. |
| S4317 | Minor | yes | All four clauses rederived. Clause 3 needs "layer density" read as $\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert$, as in route 43. "Coarsest" holds on the points with $\mathrm{ev}_x\vert_W\ne0$, as clause 1 scopes it. |
| S4318 | Correct | yes | Witness, extent value, Fact 1.1, $\lVert\psi-\phi_\delta\rVert\le\delta$, master inequality and both directions of clause 2 rederived. The only literature input is $\xi(T^{\otimes m})=\xi(T)^m$, which the card names. |

## 2. Clauses that stand

Not needed: every card is Correct or Minor, and every clause holds.

Where a Statement goes beyond its pointer, as the list asks:

- **S4314:** nowhere. R25 asserts that $e\ge1$ is automatic; the argument is in the card's Description and checks.
- **S4315:** by one step, the letter set of $V$. Repaired in the notes.
- **S4316:** nowhere.
- **S4317:** clause 2 covers every class, while 43 Prop 3.2(1) covers classes meeting $\bigcup\mathcal H$. The card's own proof covers the extra case and is right.
- **S4318:** the factor $\epsilon^2/(1+\epsilon^2)$ and $F(\psi)$ in place of $\rho_5/N$ are sharper or more general than route 05 prints. The card's own proof covers both and is right.

## 3. `uses` corrections

- **S4314:** none.
- **S4315:** S3613's sealed Statement is not what is invoked; the proof uses the 15-word identity printed in R27's notes. I rechecked that identity directly, so S3613 is provenance only. Harmless; keep it or move it to `related`.
- **S4316:** none.
- **S4317:** none.
- **S4318:** none among cards. `proofs` has no literature pointer for multiplicativity (Bravyi, Browne, Calpin, Campbell, Gosset, Howard 2019); worth adding.

## 4. Notes

**S4314.** Repair, to read after the first sentence: $a_N=\lceil\log_2N\rceil$; $e^*_T$ as in S4234 with $U$ the union of the $A_l$, $\dim A_l\le T$; $c_{-1}=0$ as in S4212. Pieces are independent, so $b\in\mathbb Q(i)^M$ by Cramer, and $e=e(B,t)\ge e(b|_H)=e_H(T)$ by S0101.
- $e\ge1$: at $T=n^{3/5-\epsilon''}$ with $\epsilon''\in(\epsilon/5,3/5)$, $\mathrm{thr}_T\ge0$ for large $n$, so S4234(4) gives $e_H(T)>0$. The choice of $\epsilon''$ depends on $\epsilon$ only, so $n_0(\epsilon,\epsilon')$ suffices.
- (ii): $J_0\ne\emptyset$ since $\min_lv(g_l)=0$, so the runs partition the levels, with equality in the first inequality.
- (iii): S0169 at $j+r_j<e$ with $W_{j+r_j}=W_j$; $\chi(c_j)\ge2$ excludes a stabilizer state; S4212(1) at $0\le j<e$.
- (iv): $1+r_j\le a_{\max}(V_{W_j})-j\le C\log_2M$; $C>0$, $M\ge2$ are forced by $a_{\max}(V_{W_{e-1}})\ge e\ge1$.
- (v): S4180 for $V_{W_{e-1}}$ of dimension $\lvert W_{e-1}\rvert$.

**S4315.** $L(V)=\{a,b,c\}$: let $a+yb$, $y\ne0$, be a stabilizer ray. Its entries at $01,10$ are $i$. Support 2 needs $y=(1-i)/2$ and $y=(1+i)/2$ at once, so the support is full, with $\epsilon_1=i+y(1-i)$, $\epsilon_2=-i+y(1+i)$ in $\mu_4$. Eliminating $y$ gives $\epsilon_1+i\epsilon_2=1+i$, so $\{\epsilon_1,i\epsilon_2\}=\{1,i\}$: $y=1$ or $y=0$. Hence $y=1$, the ray of $c$.
- Letters are stabilizer: $a=i\,\mathrm{CZ}\lvert{+}{+}\rangle$ up to scale, $b\propto(1,0,0,i)$, $c=i^{x_1+x_2}(-1)^{x_1x_2}$. $v=\frac{i}{(1+\sqrt3)(1+i)}F^{\otimes2}$ entrywise.
- 15 words: with $B$ the set of $b$-positions, the coefficient is $z^{\lvert B\rvert}$ at $\lvert B\rvert=0,\dots,5$, each of the 32 sets checked by hand.
- $\tau$ is well defined, $\tau v=-zv$, $S$ fixes $v^{\otimes5}$. I recomputed all 15 images with signs. Shared words: bbccc, ccbbc, baabb, abbab, cacaa, acaca, and $\alpha_w=z\beta_w$ on all six.
- First letters split the 24 words $8+8+8$ (listed by hand). $E(a)+E(b)=E(c)$ by $z^2=z-1$; $E(v)=A+C$ by $z(1-z)=1$.
- With $L(V)$ known, $E\otimes\mathrm{id}$ sends each word to at most 8 words, so $R_{k+4}\le8R_k$. $R_1\le2$, $R_2\le3$, and $c_F\le3/8$ along $m=4+8l$.

**S4316.** Repair: $\delta_{n,k}=\mathbf 1_{\Lambda_k}$ on $\mathbb F_2^n$.
- Pair probability $\ge1/(e(k+2))$ from $(1-1/M)^{M-1}\ge e^{-1}$, $M=k+2$. Pairs $\le n\cdot2n^{k+1}$ for $n\ge2$. Failure $<1$ exactly under the sealed bound.
- $k=n$ is covered: $x=1^n$ has no pair and $Y(x)=[n]$.
- $\lvert Y(x)\rvert=k$ iff $\lvert x\rvert=k$. $Y(x)$ reads only the $u_{S_t}(x)$, each $u_{S_t}$ a nonzero stabilizer state. Normalisation changes no information.
- Consequence: $f(n,k)\le m$ with $m$ the least integer above the bound, which is $O_k(\log n)$ at $n\ge2$.

**S4317.** Repair: the layer density of a cell $\alpha$ is $\lvert\alpha\cap\Lambda\rvert/\lvert\alpha\rvert$ (43 §0, Prop 2.2). Under $\lvert\alpha\cap\Lambda\rvert/N$ a singleton need not be dense, so the reading matters.
- Clause 1: a cover part meeting $X=\{\mathrm{ev}_x\vert_W\ne0\}$ has $b_\alpha=0$ on its points off $X$, and its trace on $X$ lies in one class. A cover can add such points to a part, so "coarsest" means on $X$; the sealed "on the points" says that.
- Clause 2: $H_i$ has at most one private point, $\varphi(x)=e_i$; $2^{-(n-1)}<\frac12$ needs $n\ge3$. If $x\ne y$ in $X$, some $H_i$ holds exactly one, so proportionality with nonzero scalar fails. This includes the point $\varphi=0$. The last sentence holds on $X$, by definition of "depends only on".
- Clause 3: every $x\in U^c$ is a singleton cell after padding, density $1>F/(6M_0)$ as $F\le1$ and $M_0\ge n$. Then $N\le2g(M_0)<N$. The converse is vacuous.
- Clause 4: $\varphi$ is a bijection and $D_2(n)$ points have $\lvert\varphi\rvert\le2$.

**S4318.** $\log_2(4-2\sqrt2)=0.228447$, and $4-2\sqrt2=\sec^2(\pi/8)$. The Description's check: the ratio $2^{0.2285m}/\xi(T)^m$ is $2^{1.07}$ at $m=2\cdot10^4$, so $\frac18\cdot2.1>\frac15$; the sealed decimal of S0059 fails there, as stated.
- Witness: $(\langle1^6\rvert\otimes I)s$ is $0$ or a stabilizer of norm $\le1$; $\psi$ vanishes on $x_1=\dots=x_6=1$. Dual feasibility of $y$ checks.
- $\lVert\psi-\phi_\epsilon\rVert^2=2-2/\sqrt{1+\epsilon^2}\le\epsilon^2$. Also $\lvert\langle\psi,\phi_\delta\rangle\rvert^2\ge1-\delta^2$, so $\phi_\delta$ is a $\delta$-approximant under either reading of that unsealed word. No repair needed.
- Minimum length gives independence, $r=\chi(\phi_\delta)\le N+\chi(T^{\otimes m})$, and $\xi\le\lVert c\rVert_1^2\le r/\Lambda^+$ gives the exponential bound with $N=O(m^5)$.
- Clause 2: $\mathrm{Re}\langle\psi,\phi\rangle\ge1-\delta$ and $\lVert\phi\rVert\le1+\delta$ give the left inequality; the right is Cauchy-Schwarz on an optimal basis. An optimal set for $\chi_\delta$ is independent, else a shorter set has the same span. Forward direction: class empty.

## 5. Flags outside the batch

- The R37 list splits S4315's literature pointer at its comma into two lines, one a non-path; the card's frontmatter is fine.
- S3610 is `proved`, unrefereed; its "exactly 3 rays" for this plane now has a hand proof in the S4315 note.
- `attacks/round24-k5/05-straighten.md` Fact 1.1 and Prop 1.2 still print $2^{0.2285m}$, which fails for large $m$; route text only.
- $c_{-1}=0$ is defined only in S4212, while S0164 defines $c_j$ for $0\le j<e$; other cards citing $\bar c_{-1}$ lean on that.
