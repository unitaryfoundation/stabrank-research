# Round 24, referee 06: review of agent 02 (closure lemma, tiling core, $K=2$ class theorem)

**Status (2026-09-29): DONE.** Agent 02 has no Wrong and no Gap items. Lemmas 2.1–2.2, Cor 2.3, Thm 3.1, Cor 3.2–3.3, Lemma 4.0, Thm 4.1, Cor 4.2, Lemmas 5.1–5.2 and Thm 5.3 are all Correct, with four cosmetic fixes. §7.2 is a plausible Sketch that needs extra items. Nothing transfers to all approximants. See Hand-back.

Inputs read: 00-brief; 02-schur (all); 41 §§0–6 (all); 46 (all); 43 §§5.2–6.5; 49 §§1–5; 47 §2 (the $\Z_4$ ladder); round-23 README and REPORT status. Notation as in 02 and 41. $v$ = the $(1+i)$-adic valuation, $v(2)=2$.

## Verdict table

| Item | Verdict |
|---|---|
| Lemma 2.1 (isolation by $\lceil\log_2\lvert Z\rvert\rceil$ affine forms) | **Correct** |
| Lemma 2.2 (closure lemma) | **Correct** |
| Cor 2.3 (absorption) | **Correct** |
| Cor 2.3 sharpness claim | **Correct** (tight in $\lvert P\rvert$; see §1.4 for the precise sense) |
| Thm 3.1 (flat-tiling bound, parity form) | **Correct** |
| Cor 3.2(1) (disjoint case) | **Correct** |
| Cor 3.2(2) (overlapping case) | **Correct after a cosmetic fix**: $(r+s)$ should be $(r_L+s)$ with $r_L$ the number of blue flats of dimension $\le\lceil\log_2\lvert P\rvert\rceil+k$, and the threshold is $T\ge\lceil\log_2\lvert P\rvert\rceil+k$. It does match 43 Prop 6.2's setting exactly, and it proves 43 Conj 6.5 |
| Cor 3.3 | **Correct** |
| Consistency bullet "complement of a $p$-flat needs a tile of dimension exactly $p$" | **Cosmetic**: "of dimension $\le p$" (binary-expansion argument) |
| Lemma 4.0 | **Correct** |
| Thm 4.1 (41 Conj 4.7, strong form) | **Correct**; the $T$ condition is implied by 41 Thm 4.5's (already when $5M^2S\ge2^{k-2}$) |
| Cor 4.2 (41 Cor 4.8 unconditional) | **Correct** (with 46's $\lvert U\rvert\le M2^T$ fix, automatic for $U$ = union of low supports) |
| Lemma 5.1 (size of the mod-$2^r$ closure) | **Correct** |
| Lemma 5.2 (2-adic certification) | **Correct** |
| Thm 5.3 ($K=2$ class theorem, $M\ge(1-\delta^2)N/(30D_{k+1}(T))$) | **Correct**. The use of 41 Lemma 4.3.1 at silent points and of Thm 3.3's last slot are both legitimate (§4.3–4.4). One wording error in its Scope paragraph (§4.6) |
| §6 zoo table | **Correct** (every zoo member except $K=2$ ones is outside the class; nothing is contradicted) |
| §7.2 ($K\ge3$ sketch) | **Plausible for bounded $K$ and bounded 2-adic depth, as a Sketch**; one numerical claim wrong ("quasi-polynomial for $r\approx\log n$": it is $\le r2^T=n^{O(C_k)}$, i.e. useless); the list of what breaks is incomplete (§5) |
| Transfer to all approximants | **None.** All of §§3–4 are arrangement statements, and §5 is a class theorem whose hypothesis is destroyed by padding (§6) |

No Wrong verdicts. New here: Cor 06.1 (the $M_U$ form of Thm 5.3, stated as the strongest class statement), Remark 06.2 (bounded $K$: no piece shattering, so $\lvert E\rvert$ stays polynomial), Remark 06.3 (2-adic depth: bounded row weight does not bound it, only rank does; one more item for the $K\ge3$ list).

## 1. §2: isolation, closure, absorption

### 1.1 Lemma 2.1. Correct
For $z\ne y$, $\xi\cdot(z+y)$ is uniform when $\xi$ is uniform, so a random $\ell=1+\xi\cdot(x+y)$ with $\ell(y)=1$ kills each survivor with probability $\tfrac12$; some choice kills at least half. After $a=\lceil\log_2\lvert Z\rvert\rceil$ rounds at most $(\lvert Z\rvert-1)2^{-a}<1$ survive. $\lvert Z\rvert=1$ gives $a=0$ and the empty product. Each factor is an affine $\{0,1\}$-indicator; this matters in Lemma 5.2, where it is used over $\Z$ (§3.2).

### 1.2 Lemma 2.2. Correct
Re-derived: $p=p_1p_2$ has degree $\le k+a\le D$, vanishes on $U$ and on $P\setminus\{y\}$, and $p(y)=1$. Since $O\subseteq U\sqcup P$ and $y\in O$, $\sum_{x\in O}p(x)=1$, contradicting $\mathbf 1_O\perp\mathrm{RM}(D,n)$.
- Counting: restriction $E_k(U\cup Y)\to E_k(U)$ is injective, so $h_{U\cup Y}(k)=h_U(k)$; and $h_{U\cup Y}(k)\ge h_Y(k)=\lvert Y\rvert$ because the monomials $x^{\mathrm{supp}\,y}$, $y\in Y\subseteq\Lambda_k$, restrict to the delta functions on $Y$ (49 Lemma 5.1). Cover bound: 49 Lemma 5.2 with $h_F(k)=\dim\mathrm{RM}(k,\dim F)=D_k(\dim F)$. Correct.
- Definition 2.0's gloss ("largest $X\supseteq U$ with $h_X(k)=h_U(k)$") is right: equality of dimensions makes the surjection $E_k(X)\to E_k(U)$ injective.
- Sanity check ($k=1$): $O$ an $L$-flat, $U=O\setminus P$ with $\lvert P\rvert\le2^{L-2}$. An affine form vanishing on more than half of $O$ vanishes on $O$, so $P\subseteq\mathrm{cl}_1(U)$, as the lemma says.

### 1.3 Cor 2.3. Correct
$2^L$-divisible means $\hat{\mathbf 1}_Q\in2^L\Z$ (49 Lemma 1.1(a)). By 49 Lemma 4.1, $\sum_{x\in Q}x^S=u_Q(S)\in2^{L-\lvert S\rvert}\Z$ for $\lvert S\rvert<L$, which is even for $\lvert S\rvert\le L-1$. Monomials of degree $\le L-1$ span $\mathrm{RM}(L-1,n)$, so $\mathbf 1_Q\perp\mathrm{RM}(L-1,n)$. With $D=L-1$, the condition $D\ge k+\lceil\log_2\lvert P\rvert\rceil$ is exactly $\lvert P\rvert\le2^{L-1-k}$.

### 1.4 Sharpness. Correct
$Q=F$ an $L$-flat is $2^L$-divisible ($\hat{\mathbf 1}_F\in\{0,\pm2^L\}$). For a $p$-subflat $P$:
- if $p\le L-1-k$, a degree-$\le k$ polynomial vanishing on $F\setminus P$ restricts to a function on $F$ of degree $\le k$ supported in $P$. A nonzero such function has weight $\ge2^{L-k}>2^p$, so it is zero, and $P\subseteq\mathrm{cl}_k(F\setminus P)$;
- if $p=L-k$, the product of the $L-p=k$ affine forms cutting $P$ out of $F$ is a degree-$k$ polynomial on $\F_2^n$ vanishing on $F\setminus P$ and equal to $1$ on $P$. So $h_Q(k)>h_U(k)$.

So the threshold $2^{L-1-k}$ cannot be doubled. "Exactly tight" is right in this sense: tight in $\lvert P\rvert$, for Cor 2.3's conclusion $h_Q=h_U$. (It says nothing about tightness of the counting consequence, and 02 does not claim that.)

### 1.5 Reading. Agreed
The point of §2, that 49 Thm 5.4 kept only the mass of $Q\setminus P$, is correct and is the whole reason the 57 barriers do not apply. Every 57 barrier concerns bounds on $h_Q(k)$ in terms of $c=\lvert Q\rvert/2^L$ alone. Lemma 2.2 bounds $h_Q(k)$ by $h_U(k)$, which is controlled by a flat cover of $U$, and it never looks at $c$.

## 2. §3: the tiling core

### 2.1 Thm 3.1. Correct
Re-derived. Over $\F_2$, $\mathbf 1_O=1+\sum_{\rm big}\mathbf 1_{B_i}$:
- a flat of dimension $\ge L$ has indicator of degree $n-\dim\le n-L$, and $1$ has degree $0$, so $\mathbf 1_O\in\mathrm{RM}(n-L,n)=\mathrm{RM}(L-1,n)^\perp$;
- take $x\notin U^\ast$. Only big flats can contain it, so $\#\{i:x\in B_i\}=\#\{\text{big }i:x\in B_i\}$. Then $x\in O$ iff that number is even. Points of $P$ have $0$; other points off $U\cup P$ have an odd number. So $O\setminus U^\ast=P$, and $P\cap U^\ast=\emptyset$ by hypothesis;
- Lemma 2.2 with $D=L-1=\lceil\log_2\lvert P\rvert\rceil+k$ and $U^\ast$ covered by the $F_u$ and the small $B_i$, each of dimension $\le L-1$.

The final inequality uses $U\subseteq U^\ast$ on the left. The remark on the hypothesis is right: only "$P\cap U^\ast=\emptyset$" and "off $U^\ast$, in $P$ iff covered evenly by big flats" are used.

### 2.2 Cor 3.2(1). Correct
Take $U=\emptyset$, $s=0$, and a partition. Small tiles have dimension $\le\lceil\log_2\lvert P\rvert\rceil+k$. "No polylog factor" means none beyond $D_k(\cdot)$; that is fine.

### 2.3 Cor 3.2(2) against 43 Prop 6.2. Correct after a cosmetic fix
43 Prop 6.2's hypotheses:
- $\lvert P\rvert<S$;
- blue flats $B_i$ of dimension $>T$, pairwise disjoint off $U$;
- low flats $L_u$ of dimension $\le T$, $U=\bigcup L_u$, $P\cap U=\emptyset$;
- $\F_2^n=P\sqcup U\cup\bigsqcup_i(B_i\setminus U)$.

So $P$ avoids every $B_i$, and every point off $U\cup P$ lies in exactly one blue flat. That is Thm 3.1's hypothesis with $F_u=L_u$, and the red flat (the whole cube) is not needed. The setting matches.

Fixes:
- The bound is $(r_L+s)\,D_k(\max(T,\lceil\log_2\lvert P\rvert\rceil+k))$, with $r_L$ = the number of blue flats of dimension $\le\lceil\log_2\lvert P\rvert\rceil+k$. Writing $r+s$ is valid but weaker.
- "When $T\ge\log_2\lvert P\rvert+k$" should read $T\ge\lceil\log_2\lvert P\rvert\rceil+k$ (then $\dim B_i\ge T+1\ge L$).

With 41's parameters, $\lvert P\rvert<S$ and $T\ge2\log_2(10M^2S)+1\ge\lceil\log_2S\rceil+k$ (the second inequality holds once $S\ge2^k$). So only the low flats are charged: $\lvert P\cap\Lambda_k\rvert\le s\,D_k(T)$. This proves 43 Conj 6.5 in a stronger form: polylog $=D_k(T)$, and only the $s$ low flats are counted, not $1+r+s$.

### 2.4 Consistency checks. Correct, one wording nit
- $k=1$: $P=\Lambda_1$, $\lvert P\rvert=n$, so $n\le s_L\,D_1(\lceil\log_2n\rceil+1)=s_L(\lceil\log_2n\rceil+2)$. Consistent with 49 Props 2.1 and 3.3.
- Single point $P=\{e_S\}$: $L=k+1$, a decision list has $k+1$ tiles of dimension $\le k$, and the bound is $(k+1)D_k(k)\ge1$. Fine.
- 49 Cor 1.2(1): if $s_L=0$ then $P\cap\Lambda_k=\emptyset$. Right. Nit: the complement of a $p$-flat needs a tile of dimension $\le p$, not "exactly $p$". Since $2^n-2^p\equiv2^p\pmod{2^{p+1}}$, some tile has size $\le2^p$. The conclusion is unchanged.

### 2.5 Cor 3.3. Correct
Put $N=\binom n5$. From 3.2(1): $\tfrac12N\le\lvert P\cap\Lambda_5\rvert\le s_L\,D_5(\lceil\log_2(CN)\rceil+5)$, and $s_L\le M$. For $P=\Lambda_5$: $M\ge N/D_5(\lceil\log_2N\rceil+5)\approx(n/(5\log_2n))^5$. Checked, using $D_5(d)\approx d^5/120$ and $N\approx n^5/120$.

### 2.6 What §3 does and does not settle
- It settles 43 Conj 6.5 (both forms) and makes 49 Thm 5.4 / Conj 5.5 / Target 4.2 unnecessary for the tiling application. I agree with 02 here.
- It is a statement about **arrangements** (no phases, no capture). By itself it gives no capture bound. The route to capture is 43 Prop 6.1 plus 41 Thm 4.5, i.e. the $K=2$ class only.

## 3. §4: anchored carving against 41's definitions

41's definitions, as I use them:
- **Cells** are computed with all high pieces, off $U$.
- At $K=2$ the cells are the private cells $P_j=\{x\notin U:J(x)=\{j\}\}$, one per piece (the ratio vector is trivial), and, for each pair with $W_{jl}\not\subseteq U$, the $\le4$ level sets of $\psi_{jl}=\omega_l/\omega_j$ on $W_{jl}\setminus U$. No third support meets $W_{jl}\setminus U$.
- A pair is **rigid** if it has $\ge2$ large levels (size $\ge S$), **agreeing** if it has exactly one, and **thin** if it has none.
- A component of $G_{\rm agr}$ is **rooted** if some piece in it has a large private cell or a rigid pair (with any partner), or if it has a cycle with holonomy $\ne1$ (41 Lemma 4.2; 46 §4.2).

### 3.1 Lemma 4.0. Correct
Let $J$ be the pieces of unrooted components.
1. Off $U$ at most two high pieces cover a point, so $\#\{j\in J:x\in A_j\}$ is odd iff exactly one covering piece is in $J$. So $O_J\setminus U$ consists of the private cells $P_j$ ($j\in J$) and the traces $W_{jl}\setminus U$ with $j\in J$, $l\notin J$. (A point covered by $j,l\in J$ has even count.)
2. **$P_j$ is small for $j\in J$.** A large private cell is a root (41 Lemma 3.2(a)), so $j$'s component would be rooted.
3. **Every pair $(j,l)$ with $j\in J$ unrooted and $l\notin J$ has only small levels.** This is the point the coordinator asked about, and I confirm it.
   - Exactly one large level makes $(j,l)$ an agreeing edge, so $l$ is in $j$'s component, hence $l\in J$: contradiction.
   - Two or more large levels make it a rigid pair. By 41's definition, a rigid pair of *any* piece of a component roots that component; 46 §4.2 confirms "a rigid partner outside $\mathcal K$ is rooted too". So $j\notin J$: contradiction.
   - Hence $W_{jl}\setminus U$ is a union of $\le4$ small levels, $<4S$ points.
4. **$\lvert O_J\setminus U\rvert\le5M^2S$.** Sum over $j\in J$ ($\le M$ pieces): $<S+4S\cdot\#\{\text{partners}\}\le S+4MS$ each, so the total is $<M(S+4MS)\le5M^2S$.

The same count appears in 41 Lemma 4.3.2 (per component). There it bounds the support of $h_{\mathcal K}$, which is contained in the small cells; here it bounds the odd-cover set. Note that item 3 covers $l$ rooted only. Pairs $j,l$ both in $J$ but in different unrooted components are also thin (one large level would merge the components, two would root them), but such points have even count and are not in $O_J$ anyway.

### 3.2 Thm 4.1. Correct
- Each high $A_j$ has $\dim\ge T+1$, so $\deg\mathbf 1_{A_j}\le n-T-1$, and $\mathbf 1_{O_J}=\sum_{j\in J}\mathbf 1_{A_j}\bmod2\in\mathrm{RM}(n-T-1,n)=\mathrm{RM}(T,n)^\perp$.
- Lemma 2.2 with $O=O_J$, $D=T$, $P=O_J\setminus U$, $\lvert P\rvert\le5M^2S$, which needs $T\ge k+\lceil\log_2(5M^2S)\rceil$. Then $\lvert(P\cup U)\cap\Lambda\rvert\le h_U(k)\le M\,D_k(T)$, using the cover of $U$ by the $\le M$ low flats.
- The pockets $P_j$, $j\in J$, are disjoint subsets of $O_J\setminus U$, and $\mathrm{Anc}\subseteq J$.

**$T$ condition.** 41 Thm 4.5 assumes $T\ge2\log_2(10M^2S)+1=2\log_2(5M^2S)+3$. This is $\ge k+\lceil\log_2(5M^2S)\rceil$ as soon as $\log_2(5M^2S)+2\ge k$, i.e. $5M^2S\ge2^{k-2}$, which is trivially true ($S\ge D_k(n)N/(MD_k(T))\ge N/M$ and $M\le N$). 02's sufficient condition "$M^2S\ge2^k$" is fine. So **yes, the parameter choice of 41 implies it.**

The Remark that $O_J\cap U=\emptyset$ forces $O_J=\emptyset$ (minimum weight $2^{T+1}$ of $\mathrm{RM}(n-T-1,n)$, and $\lvert O_J\rvert\le5M^2S<2^{T+1}$) is correct. It is the parity shadow of 41 Thm 4.5.1: per component, $O_{\mathcal K}\cap U\ne\emptyset$ implies $H_{\mathcal K}\vert_U\ne0$, since an odd sum of units of $\Z[i]$ is $\equiv1\bmod(1+i)$. The converse fails, so this is weaker than 41 Thm 4.5.1, as the word "parity form" signals.

### 3.3 Cor 4.2. Correct
It uses 41 Thm 4.5.2 with 46's $\lvert U\rvert\le M2^T$ fix (automatic for $U$ = union of low supports):
$$\lvert\Lambda\cap U\rvert+\sum_{\rm Anc}\lvert P_j\cap\Lambda\rvert+\sum_{\rm Anc}\deg(j)D(T_2)\ \ge\ \tfrac14(1-\delta^2)N-2MD(T).$$
Insert $\lvert\Lambda\cap U\rvert\le MD(T)$, Thm 4.1, and $\sum\deg\le M^2$. The printed inequality is right, so $M=\tilde\Omega(n^{k/2})$.

It is superseded by Thm 5.3 but stays useful as the version that needs no 2-adic input beyond 41 Lemma 4.4.

## 4. §5: mod-$2^r$ closure and the $K=2$ class theorem

### 4.1 Lemma 5.1. Correct
Re-derived. Here $A$ is the image of $\mathcal P_k$ in $(\Z/2^r)^{U\sqcup Y}$.
- $\pi_Y(A)$ is everything: $x^{\mathrm{supp}\,y}\vert_Y=\delta_y$ for $y\in Y\subseteq\Lambda_k$.
- $A\cap\ker\pi_U$ consists of the images of $P$ with $P(U)\subseteq2^r\Z$. By definition of $Y$ these are even on $Y$, so $\lvert A\cap\ker\pi_U\rvert\le2^{(r-1)\lvert Y\rvert}$.
- $\lvert A\rvert=\lvert\pi_U(A)\rvert\,\lvert A\cap\ker\pi_U\rvert$ gives $\lvert Y\rvert\le\log_2\lvert\pi_U(A)\rvert$.
- $\pi_U(A)$ injects into $\prod_u(\text{image in }(\Z/2^r)^{U\cap F_u})$, and each factor is a quotient of $A_u$.

Bound on $\lvert A_u\rvert$:
- $x^S\vert_F$ is the indicator of a subflat of codimension $\le\lvert S\rvert\le k$ (or $0$), so $A_u\subseteq\bar Z$.
- The graded pieces $\bar Z_i/\bar Z_{i+1}\hookrightarrow\F_2^F$ via $2^ig\mapsto g\bmod2$. This is well defined, since $g$ is determined mod $2^{r-i}$, and it is injective by definition of $\bar Z_{i+1}$.
- **Image in $\mathrm{RM}(k+i,t)$.** Write $f=2^ig+2^rh$. For a subflat $V$ with $\dim V=d\ge k+i+1$ and $W$ of codimension $\le k$, $\lvert V\cap W\rvert\in\{0\}\cup2^{\ge d-k}$, so $\sum_Vf\in2^{d-k}\Z\subseteq2^{i+1}\Z$. Also $2^r\sum_Vh\in2^{i+1}\Z$ because $i+1\le r$. So $\sum_Vg$ is even.
- Indicators of $(k+i+1)$-subflats span $\mathrm{RM}(t-k-i-1,t)$, whose dual is $\mathrm{RM}(k+i,t)$, of dimension $D_{k+i}(t)$ (equal to $2^t$ when $k+i\ge t$, which is consistent).

Hence $\log_2\lvert A_u\rvert\le\sum_{i<r}D_{k+i}(t_u)$. For $r=1$ this is the $\F_2$ cover bound, consistent with Lemma 2.2. The reduction "$Y^{(1)}=(\mathrm{cl}_k(U)\setminus U)\cap\Lambda_k$" is right, because every $\F_2$-polynomial of degree $\le k$ lifts to $\mathcal P_k$. Monotonicity in $r$ is immediate.

### 4.2 Lemma 5.2. Correct
Re-derived. Suppose $P_1\in\mathcal P_k$, $P_1(U)\subseteq2^r\Z$, $P_1(y)$ odd. Let $p_2=\prod_{s\le a}\ell_s$ with $\ell_s$ affine $\{0,1\}$-indicators (Lemma 2.1 with $Z=E$).
- Each $x^Sp_2$ is a product of $b=\lvert S\rvert+a\le k+a$ affine indicators $\tfrac12(1\pm\chi_{\xi_s})$, i.e. $2^{-b}\sum\pm\chi_\xi$. So $\sum_xH(x)x^Sp_2(x)\in2^{-b}(1+i)^m\Z[i]=(1+i)^{m-2b}\Z[i]\subseteq(1+i)^{2r}\Z[i]$ when $m\ge2k+2a+2r$. (It lies in $\Z[i]$ because $m-2b\ge0$.)
- $H$ vanishes off $U\sqcup E$, and $p_2$ kills $E\setminus y$. So $\Sigma=\sum_UHP_1p_2+H(y)P_1(y)$. The first sum is in $2^r\Z[i]=(1+i)^{2r}\Z[i]$; the second has valuation $v(H(y))\le2r-1$ (this also forces $H(y)\ne0$). So $v(\Sigma)\le2r-1$: contradiction.

The hypothesis $\hat H\in(1+i)^m\Z[i]$ holds for $H=\sum g_j\omega_j\mathbf 1_{A_j}$ with $g_j\in\Z[i]$ and $\dim A_j\ge m$ (41 Lemma 4.4, refereed Correct by 46; the sign convention of $\hat H$ is irrelevant).

### 4.3 Thm 5.3: step-by-step check

**Parameters.**
- WLOG $M\le N$ (else the bound holds trivially); then $S=n^{O(k)}$.
- The three terms of $S$ are exactly what steps 1, 2 and 5 need:
  - $((2M+2)MD_k(n))^2/S\le MD_k(T)$ (rooted term);
  - $D_k(n)/S\le\theta$ (large cells are sparse);
  - $(2MN)^2/S\le MD_k(T)$ (silent term).
- $T+1\ge2k+2\lceil\log_2(5M^2S)\rceil+4$ is Lemma 5.2's $m\ge2k+2a+2r$ with $m=T+1$, $a\le\lceil\log_2(5M^2S)\rceil$, $r=2$. With $S\le n^{5k+O(1)}$ this holds for $T=C_k\log n$ with $C_k\approx15k$.

**Which 41 inputs see $U$.** Lemmas 4.2, 4.3 and 4.4, Thm 3.3 and (0.1) hold for every $U\supseteq$ low supports. 46's $\lvert U\rvert\le M2^T$ fix concerns only Cor 1.1(N), Lemma 4.1, Thm 4.5 and Prop 4.6, and **none of these is used in Thm 5.3**. So the $M_U$ generalisation is legitimate.

**Step 1 (frame and split).** (0.1), then Thm 3.3 with $R$ = union of rooted components. $R$ is strongly rooted with $\kappa\le\max(2,\sqrt{M/2})+M-1\le2M+2$ (46 §4.2). The four costs are:
- $\sqrt{\lvert\Lambda\cap U\rvert}\le\sqrt{M_UD_k(T)}$;
- sparse cost $\sqrt{\theta N}=\sqrt{MD_k(T)}$;
- rooted cost $\le\sqrt{MD_k(T)}$;
- $\Lambda_{\rm un}$ = non-sparse layer points covered by at least one piece outside $R$, i.e. by an unrooted piece.

Correct.

**Step 2 (where $\Lambda_{\rm un}$ lives).** A cell of size $\ge S$ has $\lvert\alpha\cap\Lambda\rvert\le D_k(n)$ (it lies in a flat; 04 Lemma 2.1), so its density is $\le\theta$ and it is sparse. So $x\in\Lambda_{\rm un}$ is in a small cell, covered by some unrooted $j$ with component $\mathcal K$. $E=\mathrm{supp}\,H_{\mathcal K}\setminus U$ lies in the small cells of pieces of $\mathcal K$ (41 Lemma 4.3.2, re-derived by 46: the only large cells meeting $\bigcup_{\mathcal K}A_j$ are large levels of agreeing edges inside $\mathcal K$, where $H=0$). So $\lvert E\rvert\le5M^2S$. All pieces are high, so $\hat H\in(1+i)^{T+1}\Z[i]$. Correct.

**Step 3 (non-silent points).** At most two pieces cover $x$, so $H(x)$ is a unit, or a unit times $1\pm i$, $2$ or $0$ ($u_1+u_2=u_1(1+u_2/u_1)$ with $u_2/u_1\in\mu_4$). If $H(x)\ne0$ then $v(H(x))\in\{0,1,2\}\le3=2r-1$, and Lemma 5.2 puts $x$ in $Y^{(2)}_k(U)$.
- The closure set depends on $U$ only, not on $\mathcal K$. So certificates from different webs land in the **same** set, and $\lvert Y^{(2)}_k(U)\rvert\le\sum_{u\le M_U}(D_k(T)+D_{k+1}(T))\le2M_UD_{k+1}(T)$ by Lemma 5.1.
- This is the key new idea, and it is correct.

**Step 4 (silent points): see §4.4.**

**Step 5 (sum).** $\lVert\mathbf 1_{\Lambda_{\rm un}}f\rVert_1\le\sqrt{\lvert Y^{(2)}\rvert}\,\lVert f\rVert+N\cdot2M\lVert f\rVert/\sqrt S$ (Cauchy–Schwarz on $Y^{(2)}\cap\Lambda_{\rm un}$). Then
$$\sqrt{N(1-\delta^2)}\ \le\ 4\sqrt{MD_k(T)}+\sqrt{2MD_{k+1}(T)}\ \le\ (4+\sqrt2)\sqrt{MD_{k+1}(T)},$$
with $M=\max(M,M_U)$. And $(4+\sqrt2)^2=18+8\sqrt2\approx29.3<30$. Correct.

### 4.4 Hard point 1: 41 Lemma 4.3.1 at silent points. Legitimate
Claim: if $x\in\Lambda_{\rm un}$ and $H_{\mathcal K}(x)=0$, then $\lvert f(x)\rvert\le2M\lVert f\rVert/\sqrt S$ for every $f\in W$.

- **$H(x)=0$ forces two $\mathcal K$-pieces.** If exactly one piece of $\mathcal K$ covers $x$ (alone, or with a partner outside $\mathcal K$), then $H(x)=g_j\omega_j(x)$ is a unit. So $x\in A_j\cap A_l$, $j,l\in\mathcal K$, and no other high piece covers $x$.
- **Which level?** $H(x)=0$ iff $\psi_{jl}(x)=-g_j/g_l$, which is one level of $\psi_{jl}$.
  - If $(j,l)$ is an agreeing edge, $g$ was built so that $H$ vanishes on its unique large level. So the cancelling level *is* the large level, $x$ would be in a large (sparse) cell, and $x\notin\Lambda_{\rm un}$.
  - So silent points of $\Lambda_{\rm un}$ lie in **thin** pairs inside $\mathcal K$ (both ends in $\mathcal K$, joined through other edges, no large level).
  - This is consistent: such points exist, and the lemma handles them.
- **The bound.** $f\in W$, $x\notin U$, so $f(x)=a_j\omega_j(x)+a_l\omega_l(x)$ for *any* representation. 41 Lemma 4.3.1 (46 §4.3: Correct, for *every* representation) gives $a\vert_{\mathcal K}=a_{j_0}g+e$ with $\lvert e_i\rvert\le(\text{path length})\lVert f\rVert/\sqrt S\le M\lVert f\rVert/\sqrt S$. The input is only that each agreeing edge's large level $\alpha$ has $J_\alpha=\{j,l\}$ and $\lvert\beta_\alpha\rvert\le\lVert f\rVert/\sqrt{\lvert\alpha\rvert}$. Then
$$f(x)=a_{j_0}H(x)+e_j\omega_j(x)+e_l\omega_l(x)=e_j\omega_j(x)+e_l\omega_l(x),\qquad\lvert f(x)\rvert\le2M\lVert f\rVert/\sqrt S.$$
- **Different points may use different components' decompositions.** That is harmless: $f(x)$ does not depend on the representation, and each pointwise bound holds for every representation.

Verdict: the use is correct. The one thing that makes it work is special to $K=2$: the error $e$ is polynomially small because propagation along agreeing edges is additive.

### 4.5 Hard point 2: Thm 3.3's last slot. Legitimate
Thm 3.3's proof is a spatial $\ell^1$ split of $\lVert f\rVert_{1,\Lambda\setminus U}$ into $\Lambda_{\rm sp}\sqcup\Lambda_R\sqcup\Lambda_{\rm un}$, and the last term is just Cauchy–Schwarz. 41 (after Thm 3.3) and 46 §3.4 both state that the last term may be replaced by *any* bound $\lVert\mathbf 1_{\Lambda_{\rm un}}f\rVert_1\le c\lVert f\rVert$ valid for all $f\in W$. 02 supplies exactly such a bound, uniform in $f$: $c=\sqrt{2M_UD_{k+1}(T)}+\sqrt{MD_k(T)}$. The three bounds need no common representation, because each term bounds values of $f$ itself. Correct.

### 4.6 Scope and class. Correct, with one wording error
- **Arbitrary low pieces.** Low pieces enter only through $U$, via $\lvert\Lambda\cap U\rvert\le M_UD_k(T)$ and Lemma 5.1's cover. Their dimensions ($\le T$), overlaps, phases and number per flat are unrestricted; for example, a Kerdock cluster of any size $\mu$ on a $T$-flat costs one flat of $U$. Confirmed.
- **Arbitrary Clifford phases.** Every stabilizer state is $2^{-m/2}e^{i\phi}i^{\ell}(-1)^q\mathbf 1_A$, and the global phase goes into the coefficient. The $\mu_4$ form is all that 41 Lemma 4.4 and the unit-ratio arguments use. Confirmed.
- **High pieces.** Arbitrary overlap graph and no conditioning hypothesis. The only constraint is multiplicity $\le2$ off $U$. Confirmed.
- **Wording error.** "43's $\mathcal I_q$ without shields is in [the class] only with $U=\{\lvert x\rvert\le2\}$ ($M_U=\binom n2$); the theorem is then weaker than trivial for it." This is not so.
  - With $M\approx4n^{1.5}$ and $M_U=\binom n2+1$, the proof gives $\mathrm{cap}\le30\max(M,M_U)D_{k+1}(T)/N=O(n^{2-k}\,\mathrm{polylog})$.
  - That is a genuine $o(1)$ capture bound: it correctly certifies that the family is not an approximant. It is only much weaker than the known $2^{-\Omega(\sqrt n)}$.
  - Also, $U=\{\lvert x\rvert\le2\}$ is covered by the $\binom n2$ coordinate planes $\F_2^{\{a,b\}}$ (dimension $2\le T$). Two blocks of one inversive plane meet in $\le2$ ground points, so off $U$ each plane contributes $\le1$ block.

### 4.7 Adversary tests for Thm 5.3
Let $\mu(x)$ be the number of high supports through $x$. A family is in the class (for a given $T$) iff $Z_3=\{x:\mu(x)\ge3\}$, together with the low supports, is covered by $M_U$ flats of dimension $\le T$. The theorem is informative only when $M_U\ll N/D_{k+1}(T)$.

| Adversary | $\mu$ | In the class? | Outcome |
|---|---|---|---|
| Random doubled subcubes (41 Prop 2.1, any $k$) | $g_i,g'_i$ share $Q_i$. A good layer point $x$ lies in $Q_i\cap Q_{i'}$, so $\mu(x)\ge4$; typically $\mu=2\lvert\mathcal S_t\rvert=\Theta(\log n)$. The origin lies in all $2M_0$ pieces. | No. $Z_3\supseteq$ all good layer points ($(1-o(1))N$ of them), so covering $Z_3$ needs $M_U\ge(1-o(1))N/D_k(T)$. Re-basing to $h^b_i$ does not help: $\mu=\lvert\mathcal S_t\rvert\ge2$, typically $\Theta(\log n)$ (46 §5.3). | Outside. Harmless anyway; no contradiction possible. |
| Kerdock cluster, $\mu$ phases on one $d$-flat | $\mu$ on the whole flat | High flat: only if $\mu\le2$. Low flat ($d\le T$): any $\mu$, charged once in $U$. | For $\mu=2$ with full-rank relative quadratic, both levels have size $2^{d-1}\pm2^{d/2-1}\ge S$: rigid, rooted, $\Lambda_{\rm un}=\emptyset$. Consistent with the single-flat cluster bound. For $\mu\ge3$ high: outside. |
| $\Z_4$ ladder (47 Prop 2.1 / Cor 2.2) | $2m$ full-support states, or $2m$ hyperplane states per half-cube: $\mu=2m$ everywhere | No ($Z_3$ = everything, not coverable by $<2^{n-T}$ flats) | Outside. |
| Double Haar chain, nested chains of length $\ge3$ | $\mu$ = depth; $\ge3$ on the third flat from the top, which is high | No, unless the chain is short ($\le2$ high levels) | Length-2 chains are in the class; the pair is agreeing or rigid, and the theorem applies (consistent with 41 §5). |
| **Padding by $n$ hyperplanes** (43 Prop 2.1) | coordinate hyperplanes $\{x_i=0\}$: $\mu(x)=n-\lvert x\rvert$, so $n-k$ on $\Lambda_k$; generic normals: $\approx n/2$ | **No, and never.** $Z_3\supseteq\{x:\lvert x\rvert\le n-3\}$ needs $\ge2^{n-3-T}$ flats of dimension $\le T$. Adding the hyperplanes to *any* family therefore expels it from the class, whatever $M_U$ is. | The class is **not closed under adding pieces** (46 §P.4). So 43 Cor 3.3's monotonicity argument cannot lift Thm 5.3 to all approximants. |
| 43 $\mathcal I_q$ without shields | $\le2$ off $\{\lvert x\rvert\le2\}$ | Yes, $M_U=\binom n2$ | $\mathrm{cap}=O(n^{2-k}\mathrm{polylog})$ from the proof; true capture $2^{-\Omega(\sqrt n)}$. Consistent. |
| 43 $\mathcal I_q$ with shields | up to $4$ (41's frame) | No | Closed by 41 Thm 3.3 instead (46 §P.4). |
| 43 Prop 6.2 tilings (red cube + blue tiles + low flats) | $\le2$ off $U$ | Yes | Thm 5.3 and Cor 3.2(2) agree: a tiling with $P\supseteq\tfrac12\Lambda_k$ needs $s\ge N/(2D_k(T))$ low flats. |
| 35 point / pair gadgets | $\le2$ | Yes | Certified into $Y^{(1)}$ / $Y^{(2)}$ (02 §6). Checked the pair gadget: web $2\cdot\mathbf 1_{A\cap\{\ell=0\}}$, $v=2\le3$. |
| $E(6)\le7$ gadget and tensor powers (53) | 7 phases on one flat | Only if low | Low: charged once in $U$. High: outside. |

**No member of the class violates Thm 5.3, and no zoo member outside the class is claimed.** Within the class the theorem is sharp up to the factor $30D_{k+1}(T)=\mathrm{polylog}$: the $N$ basis states $\delta_x$, $x\in\Lambda_k$, are low pieces and capture exactly.

### 4.8 The strongest correct class statement

**Corollary 06.1 (capture form of Thm 5.3). Proved** (it is Thm 5.3's proof read without assuming $\mathrm{cap}\ge1-\delta^2$). Setting:
- $V$ is spanned by $M$ arbitrary stabilizer states; $T=C_k\log n$ with $C_k$ large; high means dimension $>T$.
- $Z_3$ is the set of points lying in $\ge3$ high supports.
- $Z_3$ and all low supports are covered by $M'$ flats of dimension $\le T$. Points count as $0$-flats, so any exceptional set of size $\le M'$ is allowed.

Then
$$\mathrm{cap}(V;D^n_k)\ \le\ \frac{30\,\max(M,M')\,D_{k+1}(T)}{N}\ =\ O_k\big(\max(M,M')\,\log^{k+1}n\big)\cdot\frac{F}{\rho_k}.$$
*Proof.* If $\max(M,M')>N$ the right side exceeds $1$. Otherwise take $U$ = the union of the $M'$ flats. Then high multiplicity is $\le2$ off $U$. Steps 1–5 of Thm 5.3 never use $\mathrm{cap}\ge1-\delta^2$; they bound $\sqrt{N\,\mathrm{cap}}$ directly via (0.1). $\square$

So the class exponent is $a=1$ with a $\log^{k+1}n$ loss. This is the strongest class statement I can certify from 02. It contains:
- Cor 46.2 and its dimension-gapped variant;
- 41 Thm 4.5's unconditional classes;
- every $K=2$ family with arbitrary low pieces.

It does **not** contain any family whose triple-cover locus needs more than about $N/\mathrm{polylog}$ low flats. That includes every padded family (§4.7).

## 5. §7: beyond $K=2$

### 5.1 §7.1. Correct
Cor 2.3 gives the reduction: an $\alpha$-cover of $Q$ minus an exceptional set of size $\le2^{L-1-k}$ implies Target 4.2 with exponent $\alpha$. It is a reduction, not a result, and it is labelled correctly.

### 5.2 §7.2 claims, one by one
1. **"Lemmas 5.1–5.2 are not specific to $K=2$."** Correct. Lemma 5.2 needs only an exact $\Z[i]$-combination $H$ of pieces of dimension $\ge m$, with $\lvert\mathrm{supp}\,H\setminus U\rvert\le2^{(m-2k-2r)/2}$ (with $m=T+1$ and a ceiling in $a$; 02 writes $T$). It certifies every off-$U$ point with $v(H)\le2r-1$ into $Y^{(r)}_k(U)$. Lemma 5.1 never mentions pieces.
2. **"$\lvert Y^{(r)}_k(U)\rvert\le M\sum_{i<r}D_{k+i}(T)$: polylog for bounded $r$, quasi-polynomial for $r\approx\log n$."** The first half is correct. The second is **wrong as stated**.
   - $D_{k+i}(T)\le2^T=n^{C_k}$, so for $r\approx\log n$ the bound is $\le Mr\,2^T=n^{O(C_k)}$: polynomial, but of degree about $C_k\ge15k$.
   - That is far above $N$, so the bound is useless, not quasi-polynomial.
   - Worse, $r\approx\log n$ forces $T\ge2r+\dots$, which increases $C_k$ further.
   - Only $r=O(1)$ (or $r=o(T/\log T)$ with some care) is usable.
3. **"Exact webs of rank $O(1)$ are certified at polylog cost."** Correct for bounded $K$, given two facts.
   - (a) **Depth is bounded by rank.** Cramer's rule gives an integral kernel vector whose entries are $r_0\times r_0$ minors of a $\mu_4\cup\{0\}$ matrix with $\le K$ nonzeros per row. By Hadamard these are $\le K^{r_0/2}$. So a nonzero value has $\lvert H(x)\rvert\le K^{1+r_0/2}$ and $v(H(x))\le\log_2N(H(x))\le(r_0+2)\log_2K$. Hence $r=O(r_0\log K)$ suffices.
   - (b) **The web's off-$U$ support is polynomial.** This needs Remark 06.2 below. 02 does not state it, and at $K=2$ it is 46's "no piece shattering".
4. **"What is left: (i) silent points of higher-dimensional kernels, (ii) near-kernels that are not exact."** Correct as far as it goes, but (i) is misdiagnosed and the list is incomplete; see §5.3.

### 5.3 What exactly breaks at $K\ge3$
- **(A) Non-additive propagation. This is the real break, and it drives both (i) and (ii).**
  - At $K=2$ the silent-point bound $\lvert f(x)\rvert\le2M\lVert f\rVert/\sqrt S$ comes from 41 Lemma 4.3.1: the large-cell equations along a spanning tree of unit-ratio edges determine $a\vert_{\mathcal K}$ modulo the kernel, with error $\le M\lVert f\rVert/\sqrt S$.
  - At $K\ge3$ a large cell with $\lvert J\rvert=3$ expresses one amplitude as a unit combination of **two** others. Solving the large-cell system modulo its exact kernel then has error $\sigma_{\min}^{-1}\lVert\beta\rVert$, where $\sigma_{\min}$ is the least nonzero singular value of the (weighted) large-cell system. Along Haar-type doubling this is $2^{-\text{length}}$ (41 Lemma 4.2's contrast remark; 37 §4).
  - A higher-dimensional exact kernel is *not* by itself a problem. If $a\vert_{\mathcal K}=\sum_tc_tg^{(t)}+e$ with $e$ polynomially small, then at a point where every basis web vanishes, $\lvert f(x)\rvert\le K\max\lvert e\rvert$, exactly as at $K=2$. What fails is the smallness of $e$, i.e. conditioning.
  - Likewise the rooted part: "rooted with polynomial $\kappa$" is a much smaller set at $K\ge3$, so more pieces land in $\Lambda_{\rm un}$.
- **(B) 2-adic depth (Remark 06.3).** Bounded row weight $K$ does not bound the valuation of kernel webs. Only rank does (item 3(a)).
- **(C) Unbounded $K$: piece shattering.** For $K=O(1)$ the small-cell mass of a component is polynomial (Remark 06.2), so Lemma 5.2's support hypothesis holds with $T=O_K(\log n)$. For $K$ growing (padding: $K\approx n/2$, all cells singletons, 43 Prop 2.1), the off-$U$ support of a kernel web can be $2^{\Omega(n)}$, and Lemma 5.2 is inapplicable.
- **(D) Class, not all approximants.** Even a full bounded-$K$ extension is a class theorem whose hypothesis padding destroys (§6).

**Verdict on §7.2:** plausible as a programme for "bounded $K$, unrooted components of rank $O(1)$ with polynomially conditioned large-cell systems". It is correctly labelled Sketch. It needs (A) and (B) added and the "quasi-polynomial" sentence fixed.

### 5.4 New statements

**Remark 06.2 (bounded multiplicity: no piece shattering). Proved.** Suppose every point of $U^c$ lies in $\le K$ high supports. If every cell of a high piece $A_j$ has size $<S$, then
$$\lvert A_j\setminus U\rvert\ <\ 2S\,(4M)^{K-1},$$
so $\dim A_j\le\log_2(\lvert U\rvert+2S(4M)^{K-1})+1$. The union of the small cells of the pieces of any set of $\le M$ pieces has size $<2MS(4M)^{K-1}$.

*Proof.* A cell of $A_j$ is determined by its cover set $J\ni j$, of size $\le K$, and a value of the $\lvert J\rvert-1$ ratios $\omega_l/\omega_j\in\mu_4$. So there are at most $\sum_{s<K}\binom{M-1}s4^s\le2(4M)^{K-1}$ cells in $A_j\setminus U$, each $<S$. $\square$

*Use.* For $K=O(1)$, every exact web of a set of pieces all of whose cells off $U$ are small has $\lvert\mathrm{supp}\,H\setminus U\rvert\le2MS(4M)^{K-1}=n^{O(Kk)}$. So Lemma 5.2 applies with $T=O(Kk\log n)$. This generalises 46 §P.4 ($K=2$) and is the missing input for §7.2's "rank $O(1)$" claim. For $K\approx n$ (padding) it fails, and must: 43 Prop 2.1.

**Remark 06.3 (2-adic depth is not bounded by row weight). Proved (algebraic part); geometric realisation open.**
- *The system.* Take unknowns $g(p_0),g(p_i),g(p'_i)$ ($1\le i\le L$) and, for $0\le i<L$, the equations
$$g(p_i)=g(p_{i+1})+g(p'_{i+1}),\qquad g(p_{i+1})=g(p'_{i+1}).$$
Each row has $\le3$ unit entries. The kernel over $\mathbb Q(i)$ is one-dimensional. Its primitive integral generator is $g(p_i)=g(p'_i)=2^{L-i}$ and $g(p_0)=2^L$.
- *Consequence.* At a point covered only by $p_0$ among the pieces of the web, every integral kernel web has $H(x)\in2^L\Z[i]$, so $v(H(x))\ge2L$. Lemma 5.2 then needs $r>L$ and costs $\sum_{i\le L}D_{k+i}(T)$. For $L\gtrsim\log n$ this is useless (§5.2 item 2).
- *Rank.* The system has rank $2L$, consistent with the bound $v\le(r_0+2)\log_2K$ of §5.2 item 3(a). So "rank $O(1)$" in §7.2 is the right hypothesis, and "bounded $K$" alone is not.
- *Realisation (Sketch/open).* Such cells arise from $\mu_4$ phases: pieces $a,b,c$ with $A(b)=A(c)=B$, $\omega_c/\omega_b=(-1)^\ell$ on $B$, $A(a)\cap B=B\cap\{\ell=0\}$ and $\omega_a=-\omega_b$ there. This gives the cells $\{a,b,c\}$ (equation $g_a=g_b+g_c$) and $\{b,c\}$ (equation $g_b=g_c$).
  - Chaining naively with shared supports makes the multiplicity grow like $2L+1$.
  - Whether a bounded-$K$ flat arrangement with no large private cells realises depth $\gtrsim\log n$ is **open**. It is the concrete test for any $K=3$ extension.

## 6. Transfer to all approximants: none

- **§§2–4 (Lemma 2.2, Thm 3.1, Cor 3.2, Thm 4.1)** are statements about flat arrangements and parities: no phases, no capture. They give capture bounds only through 41's $K=2$ machinery.
- **Cor 4.2 and Thm 5.3 / Cor 06.1** are class theorems whose hypothesis is "the triple-cover locus of the high supports is covered by few low flats". That hypothesis is **not monotone**.
  - Adding $n$ hyperplane pieces (43 Prop 2.1) puts every point of weight $\le n-3$ into $\ge3$ high supports, so every padded family leaves the class (§4.7).
  - Being a $\delta$-approximant *is* monotone.
  - So by 43 Cor 3.3 / 46 §P, no argument of this shape can give a bound for all approximants without an additional padding-robust ingredient. The only padding-robust slot in 41's hybrid is re-based conditioning (46 §P.3).
- **Nothing here transfers to $\ket T^{\otimes m}$.** 02 says so itself (§5 Scope, Hand-back), correctly.

**Strongest correct statements.**
- *Arrangements:* Thm 3.1, at every $k$.
- *Capture:* Cor 06.1. For the $K=2$-off-few-low-flats class, $\mathrm{cap}\le30\max(M,M')D_{k+1}(T)/N$, so $a=1+o(1)$ and $M=\Omega((1-\delta^2)n^5/\log^6n)$ at $k=5$.
- At $k=5$ this exceeds the superquadratic target by a wide margin, but only on the class.

## Hand-back

**Verdicts.** Agent 02 has no Wrong or Gap items. I re-derived everything independently of the coordinator.
- **Correct:**
  - Lemma 2.1; Lemma 2.2 (closure lemma); Cor 2.3 and its sharpness claim (tight in $\lvert P\rvert$: a $p$-subflat with $p=L-k$ breaks $h_Q=h_U$);
  - Thm 3.1; Cor 3.2(1); Cor 3.3;
  - Lemma 4.0; Thm 4.1; Cor 4.2;
  - Lemma 5.1; Lemma 5.2; **Thm 5.3**; the §6 table.
- **Correct after cosmetic fixes:**
  - Cor 3.2(2): charge $r_L+s$, not $r+s$; threshold $T\ge\lceil\log_2\lvert P\rvert\rceil+k$.
  - §3 consistency bullet: "a tile of dimension $\le p$", not "exactly $p$".
  - §5 Scope: for $\mathcal I_q$ the theorem is not "weaker than trivial"; it gives $\mathrm{cap}=O(n^{2-k}\mathrm{polylog})$.
  - §7.2: "$r\approx\log n$ is quasi-polynomial" is wrong; it is $\le Mr2^T=n^{O(C_k)}$, i.e. useless.
- **Specific checks the coordinator asked for:**
  - Cor 3.2(2) matches 43 Prop 6.2's setting exactly (every point off $U\cup P$ is in exactly one blue flat, and $P$ avoids them), so 43 Conj 6.5 is proved.
  - Lemma 4.0: every pair $(j,l)$ with $j$ unrooted and $l\notin J$ is thin. One large level would merge the components; two would root $j$'s component, because 41 roots a component on a rigid pair with *any* partner (46 §4.2). Then $\lvert O_J\setminus U\rvert<M(S+4MS)\le5M^2S$.
  - The $T$ condition of Thm 4.1 is implied by 41 Thm 4.5's (already when $5M^2S\ge2^{k-2}$).
  - Thm 5.3's silent points ($H_{\mathcal K}(x)=0$) are covered by two $\mathcal K$-pieces forming a **thin** pair (the cancelling level of an agreeing edge is its large level). 41 Lemma 4.3.1 holds for every representation, so $\lvert f(x)\rvert\le2M\lVert f\rVert/\sqrt S$. **Legitimate.**
  - Thm 3.3's last slot accepts any uniform bound on $\lVert\mathbf 1_{\Lambda_{\rm un}}f\rVert_1/\lVert f\rVert$ (spatial $\ell^1$ split). **Legitimate.**
  - None of 46's $\lvert U\rvert\le M2^T$ fixes touch the lemmas Thm 5.3 uses, so the $M_U$ form is sound.
  - The class allows arbitrary low pieces (they enter only via $U$) and arbitrary Clifford phases.
- **Adversaries** (§4.7):
  - Outside the class, for every $U$ with $M_U\ll N/\mathrm{polylog}$: random doubled subcubes ($\mu\ge4$ at every good layer point, typically $\Theta(\log n)$); Kerdock with $\mu\ge3$ on a high flat; the $\Z_4$ ladder ($\mu=2m$); chains of length $\ge3$; the $E(6)$ gadget on a high flat.
  - **Padding by $n$ hyperplanes gives $\mu\ge3$ on all points of weight $\le n-3$, so it always leaves the class.**
  - In the class and consistent: $\mathcal I_q$ without shields, 43 Prop 6.2 tilings, 35 gadgets, Kerdock pairs (rigid).

**New statements (labelled).**
- **Cor 06.1 (Proved): capture form.** If the triple-cover locus of the high supports plus the low supports is covered by $M'$ flats of dimension $\le T=C_k\log n$, then $\mathrm{cap}(V;D^n_k)\le30\max(M,M')D_{k+1}(T)/N$. This is the strongest correct class statement ($a=1+o(1)$).
- **Remark 06.2 (Proved): bounded $K$ gives no piece shattering.** $\lvert A_j\setminus U\rvert<2S(4M)^{K-1}$ if all cells of $A_j$ are small. So webs of bounded-$K$ families have polynomial off-$U$ support, and Lemma 5.2 applies with $T=O(Kk\log n)$. This is the missing input for 02's §7.2 "rank $O(1)$" claim.
- **Remark 06.3 (Proved algebraically; realisation open): 2-adic depth.** Unit-entry systems with $\le3$ entries per row can force every integral kernel web to have $v=2L$ at a point. So bounded depth needs bounded rank, not just bounded $K$. Whether bounded-$K$ flat arrangements with no large private cells realise depth $\gtrsim\log n$ is open.

**What breaks at $K\ge3$** (02 §7.2 needs this list):
- (A) non-additive propagation: the error $e$ modulo the exact kernel is $\sigma_{\min}^{-1}\lVert\beta\rVert$, exponential along doubling chains. This, not the kernel dimension, is what kills the silent-point bound and shrinks the rooted set.
- (B) 2-adic depth (Remark 06.3).
- (C) piece shattering when $K$ is unbounded (padding).
- (D) it is a class theorem regardless.

The §7.2 programme is plausible for bounded $K$, rank-$O(1)$ components and polynomially conditioned large-cell systems.

**Transfer.** **None.** §§2–4 are arrangement statements. §5 is a class theorem with a non-monotone hypothesis that padding destroys, and by 43 Cor 3.3 / 46 §P such a hypothesis cannot be lifted to all approximants. Nothing transfers to $T$.

**Best exponent at $k=5$ (class only):** $M=\Omega((1-\delta^2)n^5/\log^6n)$ for families whose high supports have multiplicity $\le2$ off $\le M$ low flats (Thm 5.3 / Cor 06.1). For all approximants: unchanged.

**Next step.**
- Add Thm 3.1, Thm 4.1 and Thm 5.3 / Cor 06.1 to the round REPORT as refereed Correct.
- Mark 43 Conj 6.5 and 41 Conj 4.7 / 4.7$'$ as Proved.
- For $K=3$: first decide whether Remark 06.3's depth chain is realisable with bounded multiplicity and no large private cells, then attack (A) (conditioning of the large-cell system modulo its exact kernel), which is the same wall as round 23's Haar doubling.

