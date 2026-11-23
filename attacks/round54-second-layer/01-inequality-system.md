# Round 54 line 01: the inequality system at layer 2

Status: DONE. **The system cannot give R2.** Every listed condition (restriction/block reach, junk budgets, shadows and group lemma, face lemma with kill/expand/absorb at every flat and split, flat dichotomy at support level, disjoint supports, low-dimension rarity, cuts) is met by $\lfloor n/2\rfloor+2+\lceil192\ln n\rceil$ flats: copies of Even, one half, and a $(2,1)$-separating family of flats $\mathrm{Ev}(P_t)$ that cuts every face to a point (S35780). The same trick lowers the layer-3 face-lever cap of S35613 from $O(n\log n)$ to $O(\log n)$ extra flats. One use of exact values, the dichotomy-restriction inequality DR (S35781, NORM-BASED), kills this cap; with DR the cap is $\frac{3n}2+O(\log n)$ (S35782), so still nothing superlinear; whether the system with DR forces $(\frac12+\epsilon)n$ is open (Q-DR, S35783). Pure reasoning; NORM-BASED where marked; nothing 2-adic.

## 0 Inputs read

- `00-brief.md` (round 54).
- Round-53 cards S35500, S35502, S35505, S35611, S35613, S35655, S35660, S35662.
- Round-53 files: `01-pg-from-E-structure.md` Sections 0-1.6 (layer-2 set-up, junk above a covered pair, layer-2 group lemma, shadows, $N_2(K)\le32K^2$); `09-superlinear-third-layer.md` Sections 0-1.1; `11-referee-09.md` Sections 0-1 (S35500 verdict); `12-uncertainty-giant-webs.md` Sections 0-2.5 (Lemma 1.1, Lemma 2.2, Corollaries, Proposition 2.5); `15-referee-12.md` status; `16-referee-13.md` Sections 0-3 (S35662 verdict: S35611(a) excludes $T^\sharp$).
- Ledger: S1125, S2303; INDEX rows S32800-S33123 (S32860, S32862, S32863, S33091, S33093, S33094 used below).

I did not find a card or section titled "disjoint-support bound". I read it as the rank of a sum of point functions on disjoint pairs, $\chi(\sum_{i\le r}w_i|\mathbf 1_{\tau_i}\rangle)=\lceil r/2\rceil$ (CNOT inside each pair and $\langle0|$ on one qubit of each give a weighted $W_r$; this is the layer-2 case of S35655(c)), used through restriction to the flat $\{x_{a_i}=x_{b_i}\}$; item (I1d) below.

Conventions. $\mathrm{Even}$, $\Lambda_2$, $M^{(2)}=\{|x|\equiv2\ (4)\}$, $E^{(2)}=M^{(2)}\setminus\Lambda_2$, $F_\tau=\{x:x_\tau=11\}$, $y=y_\tau=\mathbf 1_\tau$. After the even projection all terms are even ([[S35229]] = line 01 (N1$^{(2)}$)); $A_t$ is the support flat of $t$, $d_t=\dim A_t$; $S(y)=\{t:y\in A_t\}$, $k(y)=|S(y)|$, face $U_y=\bigcap_{t\in S(y)}A_t\cap F_\tau$ (so $U_y\cap\Lambda_2=\{y\}$), $N(y)$ = number of terms not through $y$ meeting $U_y$. $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. $K=|T|$.

## 1 Claims

### 1.1 The system at layer 2 (PROVED: each item is a cited theorem or a verbatim transfer)

Let $T$ be a decomposition of $\delta_{n,2}$ by even stabilizer states, all coefficients nonzero.

**(I1) Restriction to flats.** For every affine flat $L$, $\#\{t:A_t\cap L\ne\emptyset\}\ge\chi(\delta_{n,2}\mathbf 1_L)$. Proof: $\mathbf 1_L\cdot$ is a product of Pauli projectors $\frac12(1\pm Z^a)$, which sends a stabilizer state to a stabilizer state with flat $A_t\cap L$, or to $0$. Instances:
- (I1a) block patterns, the pointwise form of [[S35500]] at $k=2$: for $i\in B_1$, $L=\{x_{B_1}=e_i\}$ gives $\ge\lceil(n-|B_1|)/2\rceil$ realising terms (weighted W law, S35220); summed, $\binom n2\le4\sum_t(d_t+1)$, i.e. $\sum_t(d_t+1)\ge\lfloor\frac n2\rfloor\lceil\frac12\lceil\frac n2\rceil\rceil$ ([[S35502]](b)). $B_1=\{i\}$ is reach: every coordinate is active in $\ge\lceil\frac{n-1}2\rceil$ terms.
- (I1b) subcubes: $L=\{x_C=0\}$ gives $\ge\chi(D^{n-|C|}_2)$, fed with the input $\lfloor\frac{n-|C|}2\rfloor+1$ ([[S32860]]).
- (I1c) $L=F_\tau$ gives $k(y)+\#\{t\notin S(y):A_t\cap F_\tau\ne\emptyset\}\ge1$.
- (I1d) disjoint supports: for a matching $\{a_i,b_i\}_{i\le r}$, $L=\{x_{a_i}=x_{b_i}\ \forall i,\ x_j=0\ \text{off the matching}\}$ gives $\ge\lceil r/2\rceil$.

**(I2) Junk budgets.** $\binom n2\le8K(\log_2(1+B/K)+5)$ ([[S35502]](a)) and $\binom n2\le\frac K2(\log_2(1+B/K)+6)^2$ (line 01 Theorem 1.2, S35229), $B=\sum_t|A_t\cap E^{(2)}|$; per term $d_t\le\log_2(1+J_t)+4$ when $A_t\cap M^{(2)}\ne\emptyset$.

**(I3) Shadows and the layer-2 group lemma.** For every cancelling group $G$ (a set of terms whose sum vanishes on $E^{(2)}$, e.g. an $E^{(2)}$-component): its pair set has at most $N_2(|G|)\le32|G|^2$ pairs and its vertex set at most $16|G|$ vertices; over a partition into such groups $\binom n2\le32\sum_i|G_i|^2$ (line 01 Lemma 1.4, Theorems 1.5, 1.6; S35221-S35224).

**(I4) Face lemma at layer 2** ([[S35611]], NORM-BASED in (a)). For every pair $\tau$, every flat $W$ with $y\in W\subseteq F_\tau\cap\mathrm{Even}$ and every split $X\sqcup Q\sqcup Y$ of the non-full terms meeting $W$ with $S(y)\setminus\mathrm{Full}(W)\subseteq X$:
(a) $2^{\dim W-|Q|}\le\mathcal B(s)\big(1+\sum_{t\in Y}2^{\dim W-c_t}\big)$, $s=|\mathrm{Full}(W)|+\sum_{t\in X}2^{c_t}$, $c_t=\operatorname{codim}_W(A_t\cap W)$;
(b) $\dim U_y\le N(y)+\min\big(3(k(y)-1),\,12\sqrt{k(y)\log_2(2k(y))}\big)$.
Transfer: the proof of line 12 Lemma 2.2 uses only that $g|_W=g(y)\delta_y$ on flats $W\ni y$ inside $F_\tau$ and the parity hyperplane, and Lemma 1.1 (restrictions are $\mathbb Z_4$-quadratic phases); at layer 2, $F_\tau\cap\Lambda_2=\{y\}$, so it holds verbatim with $\mathrm{Even}$ for $\mathrm{Odd}$. For $M^{(2)}$-decompositions (only $E^{(2)}$-cancellation) use $\mathcal B(2s)$ and $+2$ in the degree, as in S35611(c), since $\mathbf 1_{M^{(2)}}=e_2$ on Even.

**(I5) Flat dichotomy** ([[S35660]], NORM-BASED; layer-free as stated): (i) on every flat $W$, $\Phi_W\equiv0$ or $|Z\cup\bigcup_{\rm partial}(A_t\cap W)|\ge2^{\dim W}/\mathcal B(\#\mathrm{full})$, $Z=\mathrm{supp}(f|_W)=W\cap\Lambda_2$; (ii)-(iv) companions and chains as in the card.

**(I6) Low-dimensional terms are rare** ([[S32863]]): $\sum_t2^{-\dim\mathrm{span}A_t}\le K-\lceil\frac n2\rceil+1+K2^{2-n}$.

**(I7) Cuts** ([[S33091]]): for every cut $[n]=A\sqcup B$, $\sum_t\mathrm{SR}_{A|B}(t)\ge\chi(D^{|A|}_2)+\chi(D^{|B|}_2)-1$. (Schmidt ranks depend on phases; any cap may choose generic phases.)

Inputs. The values enter only through lower bounds on $\chi$ of restrictions of $\delta_{n,2}$; every known one is at most $\rho(n):=\lfloor n/2\rfloor+1$ (S32860, S33093, S33094, the weighted W law, (I1d)). I write $K_0=\max(\rho(n),\text{any input bound used})$.

### 1.2 What the system forces (PROVED)

**Proposition 1.1.** In every decomposition with $K$ terms:
(a) $K\ge\lceil\frac{n-1}2\rceil$ (I1a with $B_1=\{i\}$), and $K\ge\rho(n)$ (input).
(b) (face budget) for every pair $\tau$, writing $c'_t=\operatorname{codim}_{F_\tau\cap\mathrm{Even}}(A_t\cap F_\tau)$,
$$K\ \ge\ n-3+k(y)-\sum_{t\in S(y)}c'_t-12\sqrt{k(y)\log_2(2k(y))}.$$
(c) If $K\le(\frac12+\epsilon)n$, then every coordinate is inactive in at most $\epsilon n+1$ terms, and every pair $\tau$ has $\sum_{t\in S(y)}c'_t\ge(\frac12-\epsilon)n+k(y)-3-12\sqrt{k(y)\log_2 2k(y)}$.

Proof. (b): $\dim(F_\tau\cap\mathrm{Even})=n-3$ and codimensions are subadditive, so $\dim U_y\ge n-3-\sum_{S(y)}c'_t$; (I4b) with $N(y)\le K-k(y)$. (c) is (a), (b) rearranged. $\square$

Readings. (b) is the only place where (I4) enters a count, and it is a per-pair statement: it is met by making the terms through each pair cut its face down (co-covering), at no cost in $K$. (b) does exclude two natural families: $K$ copies of Even alone need $n-3\le12\sqrt{K\log_22K}$, i.e. $K=\Omega(n^2/\log n)$ (line 12, 2.4(c)); and a family of hyperplanes of Even ($c'_t\le1$) needs $K\ge n-3-12\sqrt{K\log_2 2K}$, i.e. slope $1$. Neither is a lower bound for decompositions: Section 1.3 shows co-covering costs $O(\log n)$ terms.

### 1.3 The layer-2 cap: $\lfloor n/2\rfloor+O(\log n)$ flats (PROVED)

For $P\subseteq[n]$ let $\mathrm{Ev}(P)=\{x\in\mathrm{Even}:\mathrm{supp}\,x\subseteq P\}$ (dimension $|P|-1$), and $H_1=\{x\in\mathrm{Even}:x_1=1\}$.

**Lemma 1.2 (separating family).** Let $n\ge4$ and $R=\lceil192\ln n\rceil$. There are $P_1,\dots,P_R\subseteq[n]$ with $\frac n4\le|P_t|\le\frac{3n}4$ for all $t$ (for $n\ge n_0$) and, for every pair $\tau$ and every $a\notin\tau$,
$$\#\{t:\tau\subseteq P_t,\ a\notin P_t\}\ \ge\ R/16 .$$
Proof. Choose the $P_t$ independently, each element in $P_t$ with probability $\frac12$. For fixed $(\tau,a)$ the count is $\mathrm{Bin}(R,\frac18)$; Chernoff ($\Pr[X\le\frac\mu2]\le e^{-\mu/8}$, $\mu=R/8$) gives probability $\le e^{-R/64}\le n^{-3}$, and there are fewer than $n^3/2$ pairs $(\tau,a)$. The size condition fails with probability $\le2Re^{-n/16}$. Both together fail with probability $<1$ for $n\ge n_0$. $\square$

**Configuration $\Sigma^\flat$.** $K_0$ pairwise non-proportional stabilizer states $\phi_1,\dots,\phi_{K_0}$ with support Even (for instance $(-1)^{\ell\cdot x}\mathbf 1_{\mathrm{Even}}$ for distinct $\ell$ with $\ell_1=0$, or with generic quadratic phases), the states $\mathbf 1_{\mathrm{Ev}(P_t)}$, $t\le R$, and $\mathbf 1_{H_1}$. So $|\Sigma^\flat|=K_0+R+1=\lfloor\frac n2\rfloor+2+\lceil192\ln n\rceil$ with the present inputs.

**Proposition 1.3.** $\Sigma^\flat$, with each flat in the role of a support, satisfies:
1. (I1) for every flat $L$ meeting Even, with every input bound $\le K_0$; in particular (I1a)-(I1d) and the block dimension reach;
2. (I2) and (I3) (one $E^{(2)}$-component);
3. (I4)(a) at every pair, every admissible $W$ and every split, also with $\mathcal B(2s)$; and (I4)(b), with $U_y=\{y\}$ at every pair;
4. (I5)(i)-(iv) in their support-level form: on every $W$ with $\#\mathrm{full}\ge2$ the first alternative is not excluded by supports; and also the form strengthened by linear independence of the terms (the first alternative is impossible at $W=\mathrm{Even}$, the only flat that is the common support of all its full terms);
5. (I6) and, with generic phases on the $\phi_k$, (I7).

Proof. *1.* Every flat $L$ that meets Even meets each $\phi_k$, so at least $K_0$ terms meet $L$; every input bound is $\le K_0$. For (I1a), $\{x_{B_1}=e_i\}$ meets Even whenever $B_2\ne\emptyset$, and $K_0\ge\lceil\frac{n-1}2\rceil$; the summed form follows. (I1b) and (I1d) need $K_0\ge\lfloor\frac{n-|C|}2\rfloor+1$ and $K_0\ge\lceil r/2\rceil$, both $\le\rho(n)$.
*2.* $|E^{(2)}\cap\mathrm{Even}|=|E^{(2)}|\ge2^{n-3}$ for $n\ge10$, so $B/K\ge\frac{K_0}{K}2^{n-3}$ and $\log_2(1+B/K)\ge n-5$ for large $n$; both budgets hold with room ($8K(n)\ge\binom n2$). Every $\phi_k$ meets every other term on $E^{(2)}$ ($|P_t|\ge n/4\ge6$ puts weight-6 points in $\mathrm{Ev}(P_t)$, and $H_1$ has them too), so there is one component of size $K\ge n/8$, and $32K^2\ge\binom n2$; the vertex bound $n\le16K$ holds.
*3.* Fix $\tau$, $y=\mathbf 1_\tau$, a flat $W$ with $y\in W\subseteq F_\tau\cap\mathrm{Even}$, $m=\dim W$. Terms through $y$: all $\phi_k$ (full on $W$), $H_1$ if $1\in\tau$ (full on $W$, since $x_1=1$ on $F_\tau$), and $\mathrm{Ev}(P_t)$ for the $r_\tau$ indices with $\tau\subseteq P_t$; if $\tau\not\subseteq P_t$ then $\mathrm{Ev}(P_t)\cap F_\tau=\emptyset$. The only term not through $y$ that can meet $W$ is $H_1$ ($1\notin\tau$). As in line 12 Proposition 2.5, a term not through $y$ only weakens (I4a) wherever it is placed ($Q$ lowers the left side; $X$ raises $s$; $Y$ raises the right side; $\mathcal B$ increases), so it suffices to show $2^m\le\mathcal B(s_0)$, $s_0=\sum_{t:\tau\subseteq P_t}2^{c_t}$.
Write $W=y+D$ with $D\subseteq\{v:v_\tau=0\}$. For $\tau\subseteq P_t$, $y+v\in\mathrm{Ev}(P_t)$ iff $v_a=0$ for all $a\notin P_t$, so $c_t=\operatorname{rank}\{x_a|_D:a\notin P_t\}$. The coordinate functions $x_b|_D$, $b\notin\tau$, span $D^*$; pick $b_1,\dots,b_m\notin\tau$ whose restrictions form a basis. Then $c_t\ge\#\{i:b_i\notin P_t\}$, and by Lemma 1.2
$$\sum_{t:\tau\subseteq P_t}c_t\ \ge\ \sum_{i=1}^m\#\{t:\tau\subseteq P_t,\ b_i\notin P_t\}\ \ge\ \frac{mR}{16}.$$
Since $1\le r_\tau\le R$ ($R/16\ge1$ sets contain $\tau$), convexity gives $s_0\ge r_\tau2^{mR/(16r_\tau)}\ge2^{m/16}$. Then $\log_2\mathcal B(s_0)\ge h(m):=12\cdot2^{m/32}\sqrt{1+m/16}$, and $h(m)\ge m$ for all $m\ge0$: $h\ge12$ covers $m\le12$; $h$ is increasing with $h(12)>20.6$, $h(20.6)>28.3$, $h(28.3)>37.2$, $h(32)>41.6$, $h(41.6)>56.2$, $h(56.2)>86$, which covers $[12,64]$; and $h(m+32)\ge2h(m)$, so for $m=m'+32j$ with $m'\in[32,64)$, $h(m)\ge2^jm'\ge(1+j)m'\ge m'+32j=m$. The $\mathcal B(2s)$ form is weaker. (I4b): $U_y=\{x\in F_\tau\cap\mathrm{Even}:\mathrm{supp}\,x\subseteq\bigcap_{\tau\subseteq P_t}P_t\}=\{y\}$, because every $a\notin\tau$ is excluded by some $P_t\supseteq\tau$.
*4.* Every flat $W\subseteq\mathrm{Even}$ lies in all $K_0\ge2$ states $\phi_k$; flats not in Even lie in no term. The companion (iii) is any other $\phi_k$; the chain (iv) holds with the $K_0$ states $\phi_k$ all containing $W$ ($K_0\ge n/2\ge(\dim W-h_0)/g(K)$, $g\ge12$), as in referee 16's check of S35662. With independence, the full terms on Even are exactly the $\phi_k$, $\Phi_{\mathrm{Even}}=\sum_kc_k\phi_k\ne0$, and the partial term $H_1$ covers $2^{n-2}\ge2^{n-1}/\mathcal B(K_0)$ points.
*5.* $\dim\mathrm{span}\,\mathrm{Even}=\dim\mathrm{span}\,H_1=n-1$ and $\dim\mathrm{span}\,\mathrm{Ev}(P_t)=|P_t|-1\ge n/4-1$, so the left side of (I6) is $o(1)$ and the right side is $\ge1$. For (I7), a state with support Even and a generic quadratic phase has Schmidt rank $\ge2$ across every cut with both sides nonempty, so the left side is $\ge2K_0\ge n+2$. $\square$

**Corollary 1.4 (the system cannot give R2).** Any argument whose inequalities are those of (I1)-(I7) (support flats, junk counts, trace codimensions, which terms contain which flats, the NORM-BASED face and dichotomy inequalities, independence at common supports), fed with restriction values $\le K_0$, proves at most $\chi(D^n_2)\ge K_0+R+1=\lfloor\frac n2\rfloor+2+\lceil192\ln n\rceil$. So it gives neither R2 ([[S32867]]) nor $\chi(D^n_2)/n\to\infty$. The least $|T|$ the system allows is $\lfloor\frac n2\rfloor+O(\log n)$: at least $\rho(n)$ by Proposition 1.1(a), at most $|\Sigma^\flat|$. Whether it forces an excess $|T|-\frac n2\to\infty$ is OPEN (the separators cost $\Theta(\log n)$ only because a $(2,1)$-separating family needs $\Omega(\log n)$ sets).

Remark (layer 3, PROVED by the same proof). With $\mathrm{Od}(P)=\{x\in\mathrm{Odd}:\mathrm{supp}\,x\subseteq P\}$ and a family with $\#\{t:\tau\subseteq P_t,a\notin P_t\}\ge R/32$ for all triples $\tau$ and $a\notin\tau$ ($R=\lceil512\ln n\rceil$; the probability is $\frac1{16}$), the $K_0$ copies of Odd of [[S35613]] plus the $R$ flats $\mathrm{Od}(P_t)$ satisfy every inequality S35613 lists (use $s_0\ge2^{m/32}$ and $12\cdot2^{m/64}\sqrt{1+m/32}\ge m$, checked as above in blocks of $64$). This lowers the cap of the face lever at layer 3 from $\max(\chi(D^{n-1}_2),O(n\log n))$ to $\max(\chi(D^{n-1}_2),\lceil\frac n2\rceil)+O(\log n)$: staircases ($n$ flats per ordering) are not needed, only a separating family of co-covering flats.

### 1.4 What kills $\Sigma^\flat$: the dichotomy-restriction inequality (PROVED, NORM-BASED)

**Lemma 1.5 (DR).** For every flat $W\subseteq\mathrm{Even}$ with $F=\#\mathrm{full}(W)\ge1$: either $\big|Z\cup\bigcup_{t\text{ partial on }W}(A_t\cap W)\big|\ge2^{\dim W}/\mathcal B(F)$, or $\#\{t\text{ partial on }W\}\ge\chi(\delta_{n,2}\mathbf 1_W)$.
Proof. If the first fails, (I5)(i) gives $\Phi_W\equiv0$, so $\delta_{n,2}\mathbf 1_W=\sum_{t\text{ partial}}c_t\,t\mathbf 1_{A_t\cap W}$, a combination of the partial terms restricted to $W$. $\square$

DR is (I5)(i) read through (I1): full terms that cannot be seen by their partial neighbours cancel and drop out of the restriction count. It is not support-level in the sense of Proposition 1.3.4 (it uses the exact vanishing of $\Phi_W$), but its statement involves only supports and restriction values.

**Proposition 1.6.** (a) $\Sigma^\flat$ violates DR for large $n$. (b) $\Sigma^\sharp=\Sigma^\flat\cup\{H_i:2\le i\le n\}$, $H_i=\{x\in\mathrm{Even}:x_i=1\}$, satisfies DR and every item of Proposition 1.3; $|\Sigma^\sharp|=K_0+n+R=\frac{3n}2+O(\log n)$.
Proof. (a) Take $W=\mathrm{Even}\cap\{x_1=0\}$, $\dim W=n-2$, $\delta_{n,2}\mathbf 1_W=\delta_{n-1,2}$ on coordinates $2..n$. Full: the $\phi_k$. Partial: all $R$ flats $\mathrm{Ev}(P_t)$ (their traces $\mathrm{Ev}(P_t\setminus\{1\})$ are nonempty proper subflats of $W$), covering $\le R2^{3n/4}$ points; $H_1\cap W=\emptyset$; $|Z|=\binom{n-1}2$. For large $n$, $R2^{3n/4}+n^2<2^{n-2}/\mathcal B(K_0)$, so DR needs $R\ge\chi(D^{n-1}_2)\ge\lfloor\frac{n-1}2\rfloor+1$, false. (b) For $W\subseteq\mathrm{Even}$ with $\dim W\ge1$, let $N_W$ be the coordinates not constant on $W$; $H_i$ is partial on $W$ for $i\in N_W$, and a point of $W$ outside all of them has $x_{N_W}=0$, which determines it; so the partial halves cover $\ge2^{\dim W}-1\ge2^{\dim W}/\mathcal B(1)$ points, and the first alternative of DR holds ($\dim W=0$: $W=\{x\}$, $Z\ni x$ or $\delta\mathbf 1_W=0$). Adding the halves keeps Proposition 1.3: (I1)-(I3), (I6), (I7) are monotone under adding terms of dimension $n-2$; in (I4) the halves not through $y$ only weaken (a), and the two through $y$ contain $F_\tau\cap\mathrm{Even}$ (full); $U_y$ stays $\{y\}$. $\square$

So with DR the least $|T|$ the system allows lies in $[\rho(n),\frac{3n}2+O(\log n)]$: the system still gives no superlinear bound, and R2 from it is the open question Q-DR of Section 2. The extra information that kills $\Sigma^\flat$ is exactly the vanishing of $\Phi_W$ on a large flat with sparse partial cover, i.e. values of the full terms on flats they share, combined with the restriction value $\chi(D^{n-1}_2)$.

## 2 Obstruction

1. Without DR the system is capped at $\lfloor\frac n2\rfloor+O(\log n)$ (Corollary 1.4), so no use of block reach, junk budgets, shadows, group lemma, face lemma (kill/expand/absorb, at every flat and split), flat dichotomy at support level, low-dimension rarity or cut inequalities can give R2, let alone $\omega(n)$. The face lemma, which at layer 2 is "at its strongest" in the brief's words, is paid for by $O(\log n)$ co-covering flats $\mathrm{Ev}(P_t)$: it constrains faces, and faces of a pair are cut by the other terms through the same pair at no cost in the count. The dimensions of the main terms ($\approx n$) never meet the $\sqrt{K\log K}$ scale, because every face is a point.
2. With DR the cap is $\Sigma^\sharp$, $\frac{3n}2+O(\log n)$ flats. The smallest precise open statement that would give R2 from this system:

**Q-DR (OPEN).** Is there $\epsilon>0$ such that, for all large $n$, every multiset of even flats (with junk counts and restriction values $\ge\rho$) that satisfies (I1)-(I7) and DR has at least $(\frac12+\epsilon)n$ members?

Not a restatement of the target: Q-DR is about configurations, which need not come from decompositions, so it implies R2 (by Section 1.1 and Lemma 1.5) and is not implied by it. A no-answer would be a configuration of $(\frac12+o(1))n$ flats meeting DR; by the avoidance remark (one linear condition per partial term makes it disjoint or full) such a configuration needs, on every large flat $W$ that contains a weight-2 point and lies in some term, either $\ge\chi(\delta_{n,2}\mathbf 1_W)$ partial terms or a dense partial cover; $\Sigma^\flat$ fails exactly at $W=\mathrm{Even}\cap\{x_1=0\}$, where the $K_0$ big terms are full and nothing dense is partial. I did not decide Q-DR.
3. What a proof of R2 must use beyond (I1)-(I7): the exact values of the full terms on shared flats (DR is the first such use), or the round-52 Schmidt-rank/slice inequalities (Theorem A, S32800), which are not in this system. Round 21's warning (pairwise-overlap data cannot decide) applies to (I1)-(I7): every item is a statement about flats and their pairwise or common intersections.

## Hand-back

Line 01, round 54, `attacks/round54-second-layer/01-inequality-system.md`. Ids used S35780-S35783; S35784-S35819 free.
1. PROVED (1.1): the layer-2 system (I1)-(I7); the face lemma S35611 and dichotomy S35660 transfer verbatim (Even for Odd, $F_\tau\cap\Lambda_2=\{y\}$). "Disjoint-support bound" read as $\chi(\sum_{i\le r}w_i|\mathbf 1_{\tau_i}\rangle)=\lceil r/2\rceil$ via restriction (I1d); no card of that name found.
2. PROVED (Prop 1.1): the system forces $K\ge\max(\lceil\frac{n-1}2\rceil,\rho(n))$ and the per-pair face budget $K\ge n-3+k-\sum_{S(y)}c'_t-12\sqrt{k\log_22k}$; it excludes copies of Even alone and hyperplane families, nothing more.
3. PROVED (Prop 1.3, Cor 1.4, NORM-BASED face checks): cap $\Sigma^\flat$ = $K_0$ copies of Even + $H_1$ + $R=\lceil192\ln n\rceil$ separating flats $\mathrm{Ev}(P_t)$ satisfies every item; least $|T|$ allowed is $\lfloor n/2\rfloor+O(\log n)$. No R2, no $\omega(n)$ from these inequalities. Whether they force excess $\to\infty$: OPEN.
4. PROVED (Remark): at layer 3, $K_0$ copies of Odd + $O(\log n)$ flats $\mathrm{Od}(P_t)$ satisfy every inequality of S35613, improving its cap from $O(n\log n)$ to $O(\log n)$ extra flats.
5. PROVED (Lemma 1.5, NORM-BASED): DR, if partial cover of $W$ is below $2^{\dim W}/\mathcal B(F)$ then #partial $\ge\chi(\delta\mathbf 1_W)$. It kills $\Sigma^\flat$ at $W=\mathrm{Even}\cap\{x_1=0\}$ (Prop 1.6a).
6. PROVED (Prop 1.6b): with DR, $\Sigma^\sharp=\Sigma^\flat$ + the $n$ halves satisfies everything: $\frac{3n}2+O(\log n)$; still no superlinear bound.
7. OPEN (Q-DR): does the system with DR force $(\frac12+\epsilon)n$? Implies R2, not implied by it (not a restatement).
8. Extra information a proof needs: exact values of full terms on shared flats (DR is the first such use) or the round-52 Schmidt-rank inequalities; everything in (I1)-(I7) is flat-incidence data.

Proposed cards (`attacks/round54-second-layer/cards-01/`):
- `S35780-layer-two-system-cap-separating-flats.md` (proposition, proved)
- `S35781-dichotomy-restriction-inequality.md` (lemma, proved, NORM-BASED)
- `S35782-layer-two-system-with-DR-cap-three-halves.md` (proposition, proved)
- `S35783-Q-layer-two-system-with-DR-forces-slope.md` (question, open)
