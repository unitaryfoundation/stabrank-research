# 02 Support-rank adversary: constructions and class bounds for $S_k(K)$

Line 02, round 53. Status: DONE. No construction beats linear; proved the polynomial ceiling $S_k(K)\le k!(2K)^k$, hence $N(K)\le384K^3$ (first polynomial bound, PG at $\beta=3$), polynomial $E$-component bounds, class bounds, and the reductions S35211 $\Rightarrow$ Q3W$_2$ $\Rightarrow$ goal. Whether $\beta_2=2$ or $\beta_3\ge\frac32$ stays open. Ids S35260-S35269 used.

## 0 Inputs read

- `00-brief.md` (objects, support form, ladder, rules, output format).
- Round 52: `README.md`; `68-bounded-E-multiplicity.md` Sections 0-1.7 (normalisations (N1)/(N2), Lemma 1.1, Theorem 1.2, Lemma 1.3, Theorem 1.4, Proposition 1.5, star (ii)-(iii)).
- Cards: [[S35211]], [[S34739]], [[S34761]], [[S34880]], [[S34138]], [[S0030]], [[S0031]], [[S33171]] (weighted $W$ with origin), [[S34734]] (head); INDEX rows S0319-S0373 and S34467-S35212 (values of $\gamma$, Dicke records, [[S35120]]-[[S35124]], [[S35180]]); `lean/Dicke/W/Lower.lean` header; `ledger/TEMPLATE.md`.

Conventions. $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$; a *$\Lambda_k$-vector* is a nonzero $g\in\mathbb C^{2^n}$ supported in $\Lambda_k$ (arbitrary nonzero values on its support); $H(g)=\{\operatorname{supp}x:x\in\operatorname{supp}g\}$ is its *support hypergraph* ($k$-uniform on $[n]$), $N(g)=|\operatorname{supp}g|=|H(g)|$. $S_k(K)=\sup_n\max\{N(g):\chi(g)\le K\}$, $S_0\equiv1$. $\nu(H)$ is the matching number, $\deg_H(v)$ the vertex degree, $\Delta(H)$ the maximum degree. $\beta_k=\limsup_K\log S_k(K)/\log K$. $M,E,N(K)$ as in the brief; $M^{(2)}=\{|x|\equiv2\ (4)\}$, $E^{(2)}=M^{(2)}\setminus\Lambda_2$. $\beta(D)=\sum_{j\le3}\binom Dj$. Everything is by hand; nothing 2-adic; the only NORM-BASED item is 1.7(e) and it is labelled.

## 1 Claims

### 1.1 Two tools (PROVED)

**Lemma R (restriction to a flat).** Let $\phi:\mathbb F_2^m\to\mathbb F_2^n$ be an injective affine map. Then $\chi(f\circ\phi)\le\chi(f)$ for every $f\in\mathbb C^{2^n}$.

Proof. Write $\phi(y)=c+Ly$. The map $f\mapsto f\mathbf 1_{\operatorname{im}\phi}$ is a product of $Z$-type Pauli projectors $\frac12(1\pm Z^{a})$, each sending a stabilizer state to a stabilizer state or $0$. Extend $L$ to an invertible $\hat L$ on $\mathbb F_2^n$ with $\hat L(y,0)=Ly$; $f\mapsto f(c+\hat L\,\cdot)$ is an $X$-shift followed by a CNOT circuit (Clifford). The result is supported on $\{z:z_{m+1}=\dots=z_n=0\}$, and $\langle0|$ on those qubits is again stabilizer-preserving. Apply termwise to an optimal decomposition. $\square$

Special cases: $\langle1|_v$ and $\langle0|_v$ (restriction to a coordinate face), and duplication $\phi(y)=\sum_ty_t\mathbf 1_{X_t}$ for disjoint nonempty $X_t$.

**Lemma W (weighted $W$; [[S33171]], Lean `Dicke.W.Lower.w_weighted_lower`).** $\chi(\zeta|0^m\rangle+\sum_{t=1}^m\alpha_t|e_t\rangle)\ge\lceil m/2\rceil$ for all $\zeta$ and all nonzero $\alpha_t$.

**Lemma F (flats inside a layer).** An affine flat $A\subseteq\Lambda_k$ has $\dim A\le k$, with equality iff, up to the order of coordinates, $A=\{x:x_{2i-1}+x_{2i}=1\ (i\le k),\ x_j=0\ (j>2k)\}$. Hence $S_k(1)=2^k$ (attained by $(|01\rangle+|10\rangle)^{\otimes k}$).

Proof. $A=x_0+V$, $\dim V=d$. Let $C_1$ be the coordinates constant $1$ on $A$ and $B$ the non-constant ones; for $i\in B$, $x_i=a_i+\ell_i(v)$ with $\ell_i\in V^*\setminus0$. Then $|x|=|C_1|+\frac{|B|}2-\frac12\sum_{i\in B}(-1)^{a_i}(-1)^{\ell_i(v)}$ is constant on $V$ iff for every $\ell\ne0$, $\sum_{i:\ell_i=\ell}(-1)^{a_i}=0$ (independence of characters). So each occurring $\ell$ occurs an even number $\ge2$ of times. The $\ell_i$ span $V^*$ (a $v\ne0$ killed by all of them would vanish on every coordinate), so at least $d$ distinct values occur, $|B|\ge2d$ and $k=|C_1|+|B|/2\ge d$. Equality forces $C_1=\emptyset$ and exactly a basis of $V^*$, each value twice with opposite constants: the stated form. $\square$

### 1.2 The support constant $\sigma_k$ and the catalogue of constructions (PROVED)

**Proposition 1.1.** (a) $S_k(K_1+K_2)\ge S_k(K_1)+S_k(K_2)$ (place two vectors on disjoint qubit sets, pad with $|0\rangle$, add). Hence by Fekete $\sigma_k:=\lim_KS_k(K)/K=\sup_KS_k(K)/K=\sup_g N(g)/\chi(g)\in[2^k,\infty]$.
(b) $S_{j+l}(K_1K_2)\ge S_j(K_1)S_l(K_2)$ (tensor product on disjoint qubits), so $\sigma_{j+l}\ge\sigma_j\sigma_l$; $S_k(K)\le S_{k+1}(K)$ ($g\otimes|1\rangle$), so $\sigma_k\le\sigma_{k+1}$ and $\beta_k\le\beta_{k+1}$.
(c) $\sigma_k\ge1/c^*_k$, where $c^*_k=\inf_H\chi(\mathbf 1_H)/|E(H)|$ over $k$-graphs with unit coefficients ([[S0309]]). So $\sigma_k$ is the arbitrary-coefficient version of the inverse layer constant, and $\sigma_k<\infty$ implies $c^*_k>0$.
(d) $\sigma_1=2$ exactly: $W_{2K}$ gives $\ge$, Lemma W gives $S_1(K)\le2K$.

Proof. (a) The padded sum is supported on $\Lambda_k$ with support the disjoint union, and $\chi$ is subadditive. Fekete's lemma for superadditive sequences gives the limit equal to the supremum (possibly $+\infty$); $S_k(K)/K\ge N(g)/K$ for $\chi(g)\le K$ and $N(g)/K\le N(g)/\chi(g)$ give the last form, and $K=1$ with Lemma F gives $2^k$. (b) $\chi(g\otimes h)\le\chi(g)\chi(h)$, the support is the product, the layers add; $g\otimes|1\rangle$ has the same rank and support. (c) take $g=\mathbf 1_H$. (d) as stated. $\square$

**Catalogue (PROVED by the cited cards; ratio $N/\chi$, so each line is a lower bound on $\sigma_k$).**

| layer | vector | $N$ | $\chi\le$ | ratio | source |
|---|---|---|---|---|---|
| 1 | $W_{2K}$ | $2K$ | $K$ | $2$ (optimal) | [[S0030]], Lemma W |
| 2 | $(|01\rangle+|10\rangle)^{\otimes2}$ | 4 | 1 | 4 | Lemma F |
| 2 | $D^5_2$, $D^6_2$ | 10, 15 | 2, 3 | 5 | [[S0371]] |
| 2 | $D^8_2$, $D^9_2$, $D^{10}_2$ | 28, 36, 45 | 6, 8, 11 | 4.67, 4.5, 4.1 | [[S0329]], [[S0370]] |
| 2 | $W_4\otimes W_4$, $W_4\otimes W_6$, $W_5\otimes W_5$ | 16, 24, 25 | 4, 6, 7 | 4, 4, 3.57 | [[S0372]], [[S34161]], [[S0319]] |
| 2 | $W_{3^j}\otimes W_{t3^j}$ | $ab$ | $\frac{ab}4+\frac{3t}4$ | $\to4$ | [[S0350]] |
| 2 | star tile ($K_8$ minus a matching) | 120 | 19 | $6.32$ | [[S35120]] |
| 3 | $(|01\rangle+|10\rangle)^{\otimes3}$ | 8 | 1 | 8 | Lemma F |
| 3 | $D^6_3$, $D^7_3$ | 20, 35 | 2, 3 | 10, 11.7 | [[S0371]] |
| 3 | six-set sieve block ($M$-problem) | 20 | 2 | 10 | 68, 1.1 |
| 3 | $W_{2K_1}\otimes$(star tile) | $240K_1$ | $19K_1$ | 12.6 | Prop. 1.1(b) |
| 3 | hexad tile | 210 | 14 | 15 | [[S34761]] |
| 4, 5 | $D^8_4$; products of tiles | 70; | 3; | 23.3; $(120/19)^2=39.9$; $1800/19=94.7$ | [[S0371]], [[S35121]] |

So $\sigma_1=2$, $\sigma_2\ge\frac{120}{19}$, $\sigma_3\ge15$, $\sigma_4\ge39.9$, $\sigma_5\ge94.7$, and generally $\sigma_k\ge1/c^*_k\ge2^{1.66k-O(\log k)}$ ([[S0334]]). **Every known construction is linear in $K$ at a fixed layer**; nothing in the catalogue gives $\beta_k>1$.

*Free coefficients in the tile families (PROVED remark).* Scaling the sieve pair of block $a$ by $\lambda_a\ne0$ keeps every covered point in the support and replaces the junk by $\sum_a\lambda_a\epsilon_a|j_a\rangle$. If the junk points are affinely independent, an affine bijection (Lemma R, both directions are Clifford) sends them to $0,e_1,\dots,e_{m-1}$, and Lemma W gives junk rank $\ge\lceil(m-1)/2\rceil$, against $\lceil m/2\rceil$ for unit coefficients ([[S35180]]). So free scalings save at most one cleaner in that case; they can only matter for affinely dependent junk (the hexad, [[S34760]], already uses signs only). No record above improves this way.

### 1.3 The polynomial ceiling: $S_k(K)\le k!\,(2K)^k$ and $N(K)\le384K^3$ (PROVED, card S35260)

**Lemma 1.2 (matching lemma).** For every $\Lambda_k$-vector $g$, $\chi(g)\ge\lceil\nu(H(g))/2\rceil$.

Proof. Let $x^1,\dots,x^m\in\operatorname{supp}g$ have pairwise disjoint supports $X_t$, $m=\nu$. Put $\phi(y)=\sum_ty_t\mathbf 1_{X_t}$ (injective, linear). Then $|\phi(y)|=k|y|$, so $(g\circ\phi)(y)\ne0$ forces $|y|=1$, and $g\circ\phi=\sum_tg(x^t)|e_t\rangle$ with all coefficients nonzero. Lemma R and Lemma W give $\chi(g)\ge\chi(g\circ\phi)\ge\lceil m/2\rceil$. $\square$

**Lemma 1.3 (link lemma).** For $v\in[n]$, $\langle1|_vg$ is a $\Lambda_{k-1}$-vector on $n-1$ qubits (or $0$) with support the link of $v$, so $\deg_{H(g)}(v)\le S_{k-1}(\chi(g))$. (Lemma R with the face $x_v=1$.)

**Theorem 1.4.** For $k\ge1$ and $K\ge1$: $S_k(K)\le2kK\cdot S_{k-1}(K)$. Hence $S_k(K)\le k!\,(2K)^k$; in particular $S_1(K)=2K$, $S_2(K)\le8K^2$, $S_3(K)\le48K^3$, and $1\le\beta_{k-1}\le\beta_k\le\beta_{k-1}+1\le k$.

Proof. Let $\chi(g)\le K$ and let $U$ be the union of a maximum matching of $H=H(g)$; $|U|=k\nu\le2kK$ by Lemma 1.2. By maximality every edge meets $U$, so $N(g)=|H|\le\sum_{u\in U}\deg_H(u)\le2kK\,S_{k-1}(K)$ by Lemma 1.3. Induct from $S_0=1$. For exponents: $\log S_k(K)\le\log(2kK)+\log S_{k-1}(K)$; the lower inequality is Proposition 1.1(b). $\square$

**Corollary 1.5 (PG(3) holds).** $N(K)\le S_3(2K)\le384K^3$ for all $K\ge1$. This is the first polynomial bound on $N(K)$; [[S34730]] gives $72\cdot2^KK^{3K}$ (better only at $K\le2$: $N(1)\le26$, $N(2)\le2502$).

Proof. Given $K$ states with $f=\sum c_ss$ vanishing on $E$, replace each $s$ by its odd part ((N1) of line 68: a stabilizer state or $0$; values on $\mathrm{Odd}\supseteq\Lambda_3\cup E$ unchanged). For odd $s$, $s\mathbf 1_M=\frac12(s+iS^{\otimes n}s)$ (on odd $x$: $\frac12(1+i\cdot i^{|x|})=[|x|\equiv3\ (4)]$). So $f\mathbf 1_M$ has $\le2K$ terms, vanishes on $E$, so is supported on $\Lambda_3$ and equals $f$ there. Apply Theorem 1.4. $\square$

Reading. $\beta=3$ is exactly the exponent of the known linear lower bounds: Corollary 1.5 with [[S34740]] gives only $\chi(D^n_3)\ge(\binom n3/384)^{1/3}\approx n/13$. Theorem 1.4 is the support form of the linear Dicke bound, and its proof shows where it loses: the matching gives $\nu\le2K$ (linear, sharp for $W$), the link gives $\deg\le S_{k-1}(K)$, and the product of the two is the whole exponent $1+\beta_{k-1}$. Any improvement of the exponent at layer 2 is the support form of a superlinear second layer ([[S1125]]); see Theorem 1.8.

**Proposition 1.6 (bounded degree is linear).** $N(g)\le\big(k(\Delta(H(g))-1)+1\big)\cdot2\chi(g)$. So a family with $N\ge K^{1+\epsilon}$ has $\Delta\ge K^\epsilon/(2k)$, and its links are $\Lambda_{k-1}$-vectors of rank $\le K$ and support $\ge K^\epsilon/(2k)$.

Proof. An edge meets at most $k(\Delta-1)$ others, so a greedy matching has $\nu\ge|H|/(k(\Delta-1)+1)$; Lemma 1.2. $\square$

**Proposition 1.7 (layer 2: rank is at least a sixth of the active qubits).** Let $g$ be a $\Lambda_2$-vector whose support graph $G$ has $n_{\rm act}$ non-isolated vertices. Then $\chi(g)\ge n_{\rm act}/6$.

Proof. Let $U$ be the vertex set of a maximum matching ($|U|\le4\chi(g)$, Lemma 1.2); $U$ is a vertex cover, so $W=V(G)\setminus U$ is independent. For each non-isolated $w\in W$ choose a neighbour $u(w)\in U$; the edges $x^w=e_w+e_{u(w)}$ form a star forest $F$, hence are linearly independent. Let $\phi(y)=\sum_wy_wx^w$. For $T\subseteq F$ the point $\phi(\mathbf 1_T)$ has weight $\sum_u(|T_u|+[|T_u|\text{ odd}])$, $T_u$ the edges of $T$ at centre $u$. Weight $2$ occurs only for one $|T_u|\in\{1,2\}$; for $|T_u|=2$ the point is $e_{w}+e_{w'}$ with $w,w'\in W$, not an edge. So $g\circ\phi=\sum_wg(x^w)|e_w\rangle$ and Lemma R, W give $\chi(g)\ge|W_{\rm act}|/2$. Add: $n_{\rm act}\le|U|+|W_{\rm act}|\le6\chi(g)$. $\square$

### 1.4 At layer 2 only dense vectors matter (PROVED, card S35261, a reduction)

Say DENSE$_2(\delta)$ holds if there is $n_0$ such that every $\Lambda_2$-vector $g$ with $n_{\rm act}\ge n_0$ non-isolated qubits and $N(g)\ge n_{\rm act}^{2-\delta}$ has $\chi(g)\ge n_{\rm act}^{1+\delta}$.

**Theorem 1.8.** $\beta_2<2$ iff DENSE$_2(\delta)$ holds for some $\delta>0$.

Proof. ($\Leftarrow$) Let $\chi(g)=K$, $n=n_{\rm act}\le6K$ (Proposition 1.7). If $n<n_0$ then $N\le n_0^2$. If $N\ge n^{2-\delta}$ then $K\ge n^{1+\delta}$ and $N\le n^2\le K^{2/(1+\delta)}$. Otherwise $N<n^{2-\delta}\le(6K)^{2-\delta}$. So $S_2(K)\le\max(n_0^2,36K^{2-\delta},K^{2/(1+\delta)})$ and $\beta_2\le\max(2-\delta,\frac2{1+\delta})<2$. ($\Rightarrow$) Fix $b\in(\beta_2,2)$; $S_2(K)\le K^b$ for $K\ge K_0$. Choose $\delta>0$ with $\frac{2-\delta}b>1+2\delta$. For $n\ge6K_0$, Proposition 1.7 gives $\chi(g)\ge K_0$, so $N(g)\le S_2(\chi(g))\le\chi(g)^b$; if $N(g)\ge n^{2-\delta}$ this gives $\chi(g)\ge n^{(2-\delta)/b}\ge n^{1+2\delta}$. $\square$

So the adversary at layer 2 may restrict to dense vectors: **$\beta_2=2$ iff for every $\delta>0$ there are $\Lambda_2$-vectors on $n$ active qubits with $N\ge n^{2-\delta}$ and $\chi<n^{1+\delta}$**, i.e. near-full support at near-linear rank. Unit-coefficient instances are $\chi(D^n_2)$ (best known $\ge\lfloor n/2\rfloor+1$, [[S32860]], against $\le\frac{19}{120}\binom n2$) and $\gamma(m,m)$; DENSE$_2$ is the arbitrary-coefficient form of [[S1125]] at density $n^{-\delta}$.

### 1.5 $E$-components of polynomial size are forced (PROVED, card S35262)

For a combination $f=\sum_{s\in T}c_ss$ of odd states vanishing on $E$, the $E$-components are the components of the graph "$A_s\cap A_{s'}\cap E\ne\emptyset$" (line 68, Proposition 1.5: each is a cancelling group). Let $L(T)$ be the largest component size. Layer 2: even states, $E^{(2)}$, the same definition.

**Theorem 1.9.** (a) $\#\{y\in\Lambda_3:f(y)\ne0\}\le384\sum_C|C|^3\le384\,L(T)^2\,|T|$.
(b) Every decomposition, or $M$-decomposition, of $\delta_{n,3}$ has $|T|\ge\binom n3/(384L(T)^2)$. So $E$-components of size $\le n^{1/2-\epsilon}$ force $|T|\ge c\,n^{2+2\epsilon}$, and every decomposition with $|T|\le n^{2+\epsilon}$ has an $E$-component of size $\ge n^{(1-\epsilon)/2}/48$ (large $n$).
(c) Layer 2: every decomposition of $\delta_{n,2}$ has $|T|\ge\binom n2/(32L(T))$; components of size $\le n^{1-\epsilon}$ force $|T|\ge n^{1+\epsilon}/65$ (large $n$), and a decomposition with $|T|\le Cn$ has an $E^{(2)}$-component of size $\ge(n-1)/(64C)$.
(d) Support form: a $\Lambda_3$-vector with $\chi\le K$ and $N\ge K^{3/2}$ has, in every optimal decomposition (odd parts), an $E$-component with $\ge K^{1/4}/20$ terms.

Proof. (a) A triple with $f(y)\ne0$ has $f_C(y)\ne0$ for some component $C$; $f_C$ is a cancelling group of $|C|$ terms, nonzero on $\le N(|C|)\le384|C|^3$ triples (Corollary 1.5); and $\sum_C|C|^3\le L^2\sum_C|C|$. (b) apply (a) to $f=\delta_{n,3}$ (odd parts by (N1)); arithmetic. (c) Same proof at layer 2: even parts by $\frac12(1+Z^{\otimes n})$; for even $s$, $s\mathbf 1_{M^{(2)}}=\frac12(s-S^{\otimes n}s)$; so $f_C\mathbf 1_{M^{(2)}}$ is a $\Lambda_2$-vector (or $0$) of rank $\le2|C|$ equal to $f_C$ on $\Lambda_2$, nonzero on $\le S_2(2|C|)\le32|C|^2$ edges; sum: $\binom n2\le32L|T|$. (d) (a) with $N\le384L^2K$. $\square$

Reading. Line 68's Theorem 1.4 ("growing $K$") gave quadratic only for groups of size $\frac13\log n/\log\log n$; (b) gives superquadratic for components up to $n^{1/2-\epsilon}$. A decomposition of $D^n_3$ with at most $n^{2+\epsilon}$ terms (what the goal must exclude) must contain a cancelling web of polynomial size $n^{(1-\epsilon)/2}/48$; a linear-size decomposition of $D^n_2$ must contain one with a constant fraction of all terms.

### 1.6 Products: the thresholds that would kill S35211 (PROVED, cards S35263-S35265)

Put $a_2=\liminf_m\log\gamma(m,m)/\log m\in[1,2]$ and $a_3=\liminf_m\log\chi(W_m^{\otimes3})/\log m\in[1,3]$ ($\gamma(m,m)\ge\lceil m/2\rceil$ by restriction to one block and Lemma W; $\gamma(m,m)\le\chi(W_m^{\otimes3})\le\lceil m/2\rceil\gamma(m,m)$, [[S34138]]).

**Proposition 1.10.** (a) $\beta_2\ge2/a_2$ and $\beta_3\ge\max(3/a_3,\,2/a_2)$. More generally $\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ge\max_i\lceil a_i/2\rceil$, so products of $k$ layer-1 vectors obey $N\le(2K)^k$ and no better bound on their exponent is known.
(b) **S35211 implies** $\gamma(m,m)\ge c\,m^{4/3+\epsilon}$ and $\chi(W_m^{\otimes3})\ge c\,m^{2+\epsilon}$ for some $c,\epsilon>0$.
(c) $\chi(W_m^{\otimes3})\ge c\,m^{2+\epsilon}$ **implies** $\chi(D^n_3)\ge c'n^{2+\epsilon}$, i.e. [[S0622]] at $k=3$, hence the goal [[S0023]] by [[S0623]].
(d) Consequently each of $\gamma(m,m)=O(m^{4/3})$, $\chi(W_m^{\otimes3})=O(m^2)$, $\chi(D^n_2)=O(n^{4/3})$, $\chi(D^n_3)=O(n^2)$, or a family of $\Lambda_2$- or $\Lambda_3$-vectors with $N\ge K^{3/2}$, refutes S35211.

Proof. (a) $W_m\otimes W_m$ is a $\Lambda_2$-vector with $N=m^2$; along $m$ with $\gamma(m,m)\le m^{a_2+o(1)}$, $S_2(m^{a_2+o(1)})\ge m^2$; $S_k$ is nondecreasing, so $\beta_2\ge2/a_2$. Same for $W_m^{\otimes3}$ at layer 3, and $\beta_3\ge\beta_2$. Restricting all blocks but one to a support point gives $\lceil a_i/2\rceil$. (b) A $\Lambda_3$-vector of rank $K$ vanishes on $E$, so $S_3(K)\le N(K)\le C_0K^\beta$ with $\beta<\frac32$. Apply to $W_m^{\otimes3}$ ($N=m^3$) and $W_m\otimes W_m\otimes|1\rangle$ ($N=m^2$): $\chi\ge(m^3/C_0)^{1/\beta}$, $3/\beta>2$, and $\gamma\ge(m^2/C_0)^{1/\beta}$, $2/\beta>\frac43$. (c) $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$ ([[S34130]]) and $\chi(D^n_3)\ge\chi(D^{n-1}_3)$ (slice $\langle0|_n$, [[S0314]]). (d) contrapositives of (b), of the ladder, and of $S_3\le N$. $\square$

Reading. The adversary's cheapest kill is a product construction, but it is far: the best upper bounds are $\gamma(m,m)\le\frac{m^2}4+O(m)$ ([[S0319]], [[S0350]]) and $\chi(W_m^{\otimes3})\le\frac{m^3}8+O(m^2)$, i.e. $a_2\le2$, $a_3\le3$, against the needed $a_2\le\frac43$ or $a_3\le2$. Under [[S0339]] ($\gamma\ge ab/4$) one has $a_2=2$ and $\chi(W_m^{\otimes3})\ge m^2/4$, so then S35211 needs exactly the extra factor $\chi(W_m\otimes\psi)\ge m^\epsilon\chi(\psi)$ at $\psi=W_m\otimes W_m$: **one more $W$ factor must cost a polynomial factor**, a multiplicative form of $W$-stability (the known forms are additive: $\chi(\phi\otimes W_b)\ge\lceil b/2\rceil+1$, [[S33120]]). The intermediate statement (c), call it Q3W$_2$ (S35263), is implied by S35211 and implies the goal, so it is a sufficient target for the goal that is at most as hard as S35211 (no converse is known).

### 1.7 Further natural classes are linear (PROVED, card S35266)

Let $g=\sum_{t\le K}c_ts_t$ be a $\Lambda_k$-vector, terms replaced by their parity parts ($A_t$ the support flat, $d_t=\dim A_t$).
(a) *Bounded dimension.* If $d_t\le d$ for all $t$ then $N(g)\le K\binom d{\le k}$, $\binom d{\le k}=\sum_{j\le k}\binom dj$: a $d$-flat projects bijectively onto $d$ coordinates, and points of weight $k$ go to points of weight $\le k$.
(b) *Junk budget, layer 3.* With $B=\sum_t|A_t\cap E|$: $N(g)\le\frac K6\big(\log_2(1+B/K)+6\big)^3$. Proof: Theorem 1.2 of line 68 ([[S34733]]) verbatim; it uses only that every support point lies in some $A_t$ and the per-term Lemma 1.1.
(c) *Bounded degree* (Proposition 1.6) and *bounded $E$-components* (Theorem 1.9: $N\le384L^2K$ at layer 3, $N\le32LK$ at layer 2).
(d) *Products of layer-1 vectors*: $N\le(2K)^k$ only (Proposition 1.10(a)); linearity in this class is the open [[S0339]]/[[S0338]] at $k=2$ (via [[S0320]]).
(e) *NORM-BASED, bounded coefficients.* Write $g=\sum_ta_ts_t$ with $\|s_t\|_2=1$ and $\mu=\min_{x\in\operatorname{supp}g}|g(x)|$. Then $N(g)\,\mu\le C_k\|a\|_1$ with $C_k=\sup_d2^{-d/2}\binom d{\le k}$ ($C_2=2\sqrt2$ at $d=5$, $C_3=\frac{93}{16}$ at $d=8$). Hence $K\ge\|a\|_1^2/\|a\|_2^2\ge N^2\mu^2/(C_k^2\|a\|_2^2)$, and in the class $\|a\|_2^2\le M\,N\mu^2$ one has $N\le C_k^2MK$.
Proof of (e): $|s_t(x)|=2^{-d_t/2}$ on $A_t$, so $\mu\le|g(x)|\le\sum_{t:x\in A_t}|a_t|2^{-d_t/2}$; sum over $\operatorname{supp}g$ and use (a) per term: $N\mu\le\sum_t|a_t|2^{-d_t/2}\binom{d_t}{\le k}\le C_k\|a\|_1$; then Cauchy-Schwarz. $\square$
Reading of (e): it is the support form of the extent bound $\xi(g)\ge N/C_k^2$ for flat-magnitude $g$; it is far from the known constructions, whose sieve pairs have normalised coefficients of order $2^{n/2}$, so it only says that superlinearity needs coefficient mass $\|a\|_2^2\gg N\mu^2$.

### 1.8 What a construction with $N\ge K^{3/2}$ must look like (PROVED, collecting 1.3-1.7)

At layer 3 (this also covers layer-2 constructions via $g\otimes|1\rangle$), for large $K$:
1. not a product $W_a\otimes W_b\otimes W_c$ unless $a_3\le2$, and not a Dicke vector unless $\chi(D^n_3)=O(n^2)$ (Proposition 1.10);
2. maximum degree $\Delta\ge\sqrt K/6$ (Proposition 1.6);
3. in every decomposition with $\le K$ terms an $E$-component of $\ge K^{1/4}/20$ terms (Theorem 1.9(d));
4. a term of dimension $\ge(6\sqrt K)^{1/3}-1$ and average essential junk $B/K\ge2^{(6\sqrt K)^{1/3}-6}-1$ (1.7(a), (b), with $\binom d{\le3}\le(d+1)^3/6$);
5. NORM-BASED: $\|a\|_2^2\ge\sqrt K\,N\mu^2/34$ (1.7(e)).

At layer 2, $N\ge K^{3/2}$ needs in addition: $n_{\rm act}\le6K$ (Proposition 1.7), so density $N/\binom{n_{\rm act}}2\ge1/(18\sqrt K)$; $\Delta\ge\sqrt K/4$; an $E^{(2)}$-component of $\ge\sqrt K/32$ terms; a term of dimension $\ge(2\sqrt K)^{1/2}-1$.
The catalogue families violate item 3: at scale they are near-perfect packings of one tile ([[S0309]]), tiles share at most $k-1$ qubits, so no point of weight $\ge k+1$ lies in terms of two tiles, and every $E$-component sits inside one tile (at most 19 terms). Theorem 1.9 then caps them at linear, as observed.

### 1.9 Packing, tensoring and amplifiers: what an exponent gain needs

**Proposition 1.11 (PROVED).** (a) *Sums and products with product decompositions do not raise exponents.* If $N_i\le C_iK_i^{b}$ for vectors $g_i$ given with decompositions of $K_i$ terms, then the disjoint sum has $N\le\max_iC_i\,(\sum K_i)^b$ and the tensor product, with the product decomposition, has $N_1N_2\le C_1C_2(K_1K_2)^b$. A gain from tensoring needs a genuinely sub-multiplicative rank, $\chi(g\otimes h)\ll\chi(g)\chi(h)$.
(b) *Amplifiers.* Let $\mathcal A$ be a sum of $\kappa$ stabilizer-preserving linear maps (each sends stabilizer states to multiples of stabilizer states or $0$) that maps $\Lambda_k$-vectors to $\Lambda_k$-vectors with $N(\mathcal Ag)\ge\mu N(g)$. Then $\chi(\mathcal Ag)\le\kappa\chi(g)$, iterating gives $S_k(\kappa^rK)\ge\mu^rS_k(K)$, so $\beta_k\ge\log\mu/\log\kappa$; and Theorem 1.4 forces $\mu\le\kappa^k$. To refute S35211 an amplifier needs $\mu\ge\kappa^{3/2}$ (at layer 2 or 3).
(c) *Substitutions are not free.* For a $\Lambda_1$-vector $w$ on $m$ qubits let $V_w=|0^m\rangle\langle0|+|w\rangle\langle1|$. Then $V_w^{\otimes n}$ maps $\Lambda_k$-vectors to $\Lambda_k$-vectors with $\mu=|\operatorname{supp}w|^k$, but $V_w$ is stabilizer-preserving only if $|\operatorname{supp}w|\le1$ (then $\mu=1$). Applied to the single point $|1^k\rangle$ it produces $w^{\otimes k}$, so its rank cost at a point is $\chi(w^{\otimes k})$: substitution is the product question of Proposition 1.10.
(d) *The bipartite doubling recursion.* By [[S0320]], $\chi(D^{2m}_2)\le2\chi(D^m_2)+\gamma(m,m)$. If $\gamma(m,m)\le c\,\chi(D^m_2)$ along $m=2^jm_0$, then $\chi(D^{2^jm_0}_2)\le(2+c)^j\chi(D^{m_0}_2)$ while $N$ grows by $4^j$: exponent $\log4/\log(2+c)$, which is $>1$ iff $c<2$ and $\ge\frac32$ iff $c\le4^{2/3}-2\approx0.52$. The current values give $c\approx\frac{m^2/4}{(19/240)m^2}\approx3.2$.

Proof. (a) $\sum C_iK_i^b\le\max C_i(\sum K_i)^b$ for $b\ge1$; the product is clear. (b) subadditivity of $\chi$ over the $\kappa$ maps, then iterate; and $\mu^rS_k(K)\le S_k(\kappa^rK)\le k!(2\kappa^rK)^k$ for all $r$ gives $\mu\le\kappa^k$. (c) $V_w|+\rangle\propto|0^m\rangle+|w\rangle$ has support $\{0\}\cup\{e_t:t\in\operatorname{supp}w\}$, which for $|\operatorname{supp}w|\ge2$ contains $0,e_s,e_t$ but not $e_s+e_t$, so is no flat. (d) iterate. $\square$

SKETCH (c'). On a term $s$ of dimension $d$ of a decomposition of $g$, $V_w^{\otimes n}s$ contains, after restriction, tensor powers $(|0^m\rangle+|w\rangle)^{\otimes d'}$ of a non-stabilizer state; by 1.8 item 4 superlinear constructions have terms of dimension $\ge K^{1/6}$, so a substitution pays a magic-state rank on exactly the terms that matter. I do not have a clean lower bound for this cost, only the observation that it is not a stabilizer operation.

**Answer to task (2).** From one vector $(K_0,N_0)$ any family $(K_0^{br},N_0^{ar})$ at a fixed layer needs $a/b\le k\log(2K_0)/\log N_0$ (Theorem 1.4); a recursive construction needs an amplifier with $\mu\ge\kappa^{3/2}$, which no stabilizer-preserving map provides; the candidate non-stabilizer amplifiers (substitution, tensoring, bipartite doubling) all reduce to sub-multiplicativity of products of $W$ states: $\chi(W_m\otimes W_m)\le m^{4/3}$, $\chi(W_m^{\otimes3})\le m^2$, or $\gamma(m,m)\le0.52\chi(D^m_2)$ on a geometric sequence.

### 1.10 Layer-2 progress transfers to $N(K)$ (PROVED, card S35269, a reduction)

**Corollary 1.12.** If $S_2(K)\le CK^b$ for all $K$ (some $b\in[1,2)$; call this PG$_2(b)$, card S35268), then $S_3(K)\le6CK^{1+b}$ and $N(K)\le6C\,2^{1+b}K^{1+b}$: PG$(1+b)$ with $1+b<3$ answers [[S34739]]. With $\sigma_2<\infty$ ($b=1$, $C=\sigma_2$) this is $N(K)\le24\sigma_2K^2$, PG(2). By Theorem 1.8, PG$_2(b)$ for some $b<2$ is equivalent to DENSE$_2(\delta)$ for some $\delta>0$.

Proof. Theorem 1.4's step $S_3(K)\le6K\,S_2(K)$, then $N(K)\le S_3(2K)$ (Corollary 1.5's first step). $\square$

The transfer loses a full factor $K$ (the link step), so it can never give S35211: that would need $b<\frac12$, while $b\ge1$.

## 2 Obstruction

**Answer to the task's question.** It is not known whether $\beta_2=2$ or $\beta_3\ge\frac32$. Both are excluded by nothing proved: the only unconditional upper bound is Theorem 1.4 ($\beta_k\le k$, matching plus links), and it is exactly the support form of the linear Dicke lower bounds. Both are realised by nothing known: every construction (Section 1.2) is linear, $\sigma_2\ge\frac{120}{19}$, $\sigma_3\ge15$. A construction refuting S35211 must leave every class of 1.7 and have the features of 1.8 (polynomially large $E$-components, terms of dimension $\ge K^{1/6}$, junk $2^{\Omega(K^{1/6})}$ per term, degree $\ge\sqrt K/6$); the cheapest candidates are products, and they need $\gamma(m,m)\le m^{4/3}$ or $\chi(W_m^{\otimes3})\le m^2$, against current upper bounds $m^2/4$ and $m^3/8$.

**Smallest open statements.**
- **Q3W$_2$ (S35263):** is $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$? Implied by S35211 (S35264), implies the goal (S35265). Under [[S0339]] it is the statement that one more $W_m$ factor multiplies the rank of $W_m\otimes W_m$ by $m^\epsilon$.
- **PG$_2$ / DENSE$_2$ (S35268, Theorem 1.8):** $\beta_2<2$, equivalently near-full-support $\Lambda_2$-vectors on $n$ active qubits need rank $n^{1+\delta}$. Implies [[S1125]] and, by Corollary 1.12, [[S34739]].
- Where Theorem 1.4 is lossy: a single $\Lambda_2$-vector of rank $K$ has $\nu\le2K$ and $\Delta\le2K$; beating $N\le8K^2$ needs a lower bound that uses many links at once (for $D^n_2$ all $n$ links are $W_{n-1}$, each of rank $\frac n2$, and the question is whether they can share terms). This is the round-52 wall ([[S32940]]) in support language.

## Proposed cards (`cards-02/`, ids S35260-S35269 used, S35270-S35299 unused)

- S35260 theorem (PROVED): matching lemma, $S_k(K)\le k!(2K)^k$, $\beta_{k-1}\le\beta_k\le\beta_{k-1}+1$, $N(K)\le384K^3$.
- S35261 proposition (PROVED): bounded degree is linear; layer 2: $\chi\ge n_{\rm act}/6$.
- S35262 theorem (PROVED): $E$-components of size $\le L$ give $|T|\ge\binom n3/(384L^2)$; layer 2 $\binom n2/(32L)$.
- S35263 question (OPEN): Q3W$_2$, $\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$.
- S35264 reduction (PROVED): S35211 $\Rightarrow$ S35263 (and $\gamma(m,m)\ge cm^{4/3+\epsilon}$).
- S35265 reduction (PROVED): S35263 $\Rightarrow$ S0622 at $k=3$ (hence S0023).
- S35266 proposition (PROVED): $\sigma_k$, Fekete, supermultiplicativity, $S_k(1)=2^k$, catalogue.
- S35267 proposition (PROVED, (c) NORM-BASED): class bounds and the features of a $K^{3/2}$ construction.
- S35268 question (OPEN): PG$_2$ support form $S_2(K)\le CK^b$, $b<2$ (may duplicate line 04).
- S35269 reduction (PROVED): S35268 $\Leftrightarrow$ dense form; S35268 $\Rightarrow$ S34739 (PG$(1+b)$) and S1125.

Notes for the coordinator: Lemma W is [[S33171]] (Lean-proved); the uses lists put open cards in `related` only. S35260 changes the state-of-the-art line of the brief: $N(K)$ is now known to be polynomial ($\le384K^3$), and PG$(\beta)$ is open exactly for $\beta<3$.

## Hand-back

Line 02 (support-rank adversary), file `attacks/round53-pg/02-support-rank-adversary.md`, cards `cards-02/` S35260-S35269.

- PROVED (S35260): $\chi(g)\ge\lceil\nu/2\rceil$ for every $\Lambda_k$-vector ($\nu$ = disjoint support points), and $S_k(K)\le2kK\,S_{k-1}(K)$, so $S_k(K)\le k!(2K)^k$ and $N(K)\le S_3(2K)\le384K^3$: the first polynomial bound on $N(K)$ (PG at $\beta=3$, the borderline, so no new Dicke bound). Exponents: $\beta_{k-1}\le\beta_k\le\beta_{k-1}+1\le k$, $\beta_1=1$, $\sigma_1=2$.
- PROVED (S35262): $E$-components with $\le L$ terms force $|T|\ge\binom n3/(384L^2)$ for $D^n_3$ (superquadratic for $L\le n^{1/2-\epsilon}$; S34731 needed $L\lesssim\log n/\log\log n$) and $|T|\ge\binom n2/(32L)$ for $D^n_2$.
- PROVED (S35266): $\sigma_k=\lim S_k(K)/K=\sup|\mathrm{supp}|/\chi$, supermultiplicative, $\ge1/c^*_k$, $S_k(1)=2^k$. Catalogue: every known construction is linear; best $\sigma_2\ge120/19$ (star tile), $\sigma_3\ge15$ (hexad). Free coefficients do not improve the tile families.
- PROVED (S35261, S35267): linear classes: bounded degree, bounded dimension, junk budget, bounded $E$-components, NORM-BASED bounded coefficient mass. A $K^{3/2}$ construction needs degree $\ge\sqrt K/6$, an $E$-component of $\ge K^{1/4}/20$ terms, a term of dimension $\ge(6\sqrt K)^{1/3}-1$, junk $2^{\Omega(K^{1/6})}$ per term. Layer 2: $\chi\ge n_{\rm act}/6$.
- PROVED reductions: S35211 $\Rightarrow$ Q3W$_2$ ($\chi(W_m^{\otimes3})\ge m^{2+\epsilon}$, S35263) $\Rightarrow$ S0622 at $k=3$ $\Rightarrow$ goal (S35264, S35265); S35211 also forces $\gamma(m,m)\ge cm^{4/3+\epsilon}$. PG$_2$ ($\beta_2<2$, S35268) is equivalent to its dense form and implies PG$(1+\beta_2)$, i.e. S34739, and S1125 (S35269); it can never reach S35211.
- PROVED (Section 1.9): tensoring with product decompositions and stabilizer-preserving amplifiers cannot raise exponents ($\mu\le\kappa^k$); substitution gadgets are stabilizer-preserving only when trivial; the bipartite doubling recursion beats $K^{3/2}$ iff $\gamma(m,m)\le0.52\chi(D^m_2)$ (currently about 3.2). SKETCH: substitution pays magic-state rank on high-dimensional terms.
- OPEN, answer to the question: neither $\beta_2=2$ nor $\beta_3\ge\frac32$ is excluded (Theorem 1.4 is the limit of matching-plus-link arguments) or realised (all constructions linear). Cheapest kills of S35211: $\gamma(m,m)=O(m^{4/3})$ or $\chi(W_m^{\otimes3})=O(m^2)$, far from the known $m^2/4$, $m^3/8$.
- Smallest open statements: Q3W$_2$ (S35263; under S0339 it says one more $W_m$ factor costs $m^\epsilon$), and PG$_2$/DENSE$_2$ (S35268).
