# Line 15: from the layer-2 rungs to layer 3 and beyond

Status: DONE. No superlinear bound at layer 3. Proved: the layer-2 rungs pass upward one for one by slicing (S33280), and nothing more passes through stability arguments: the lift of Theorem H to every layer (S33288) gains at most a factor $1+2^{-w-3}$ per layer. Growth needs a cross-layer law. Four such laws (increment, straddle, reach, product) are carded with proved reductions to [[S33281]] (layer 3 superlinear), [[S0622]] and [[S0351]]. Headline: [[S1125]] (layer 2 superlinear) plus any one of IL3 (S33292), MW(1) (S33306) or DD (S33308) gives [[S0622]]. Ids used: S33280–S33309 (all), cards in `cards-15/`.

Notation. $\delta_{n,k}=\sum_{|x|=k}|x\rangle$ (unnormalized $D^n_k$), $f_k(n)=\chi(D^n_k)$, with $f_k(n)=0$ for $n<k$ and $f_0(n)=1$. A decomposition of $\psi$ is a finite set $T$ of stabilizer states with $\psi\in\operatorname{span}T$. For $s\in T$: $A_s$ its support (an affine subspace), $d_s=\dim A_s$, $T_\beta(s)=\{i:x_i\equiv\beta\text{ on }A_s\}$, the reach $N(s)=[n]\setminus T_0(s)$, the balanced set $B(s)=[n]\setminus(T_0(s)\cup T_1(s))$ (the union of supports of the direction space of $A_s$). For a coordinate $i$: $t_\beta(i)=|\{s:i\in T_\beta(s)\}|$ and the straddle number $\beta_T(i)=|\{s:i\in B(s)\}|=|T|-t_0(i)-t_1(i)$.

## 0 Inputs read

- Briefs `00-brief-wave2b.md`, `00-brief-wave2.md`, `00-brief.md`; `README.md` (wave 1).
- `ledger/FRONTIER.md` Weights; cards [[S0301]], [[S0309]], [[S0310]], [[S0311]], [[S0313]], [[S0314]], [[S0317]], [[S0320]], [[S0327]], [[S0338]], [[S0348]], [[S0351]], [[S0352]], [[S0353]], [[S0622]], [[S0623]], [[S1125]], [[S4100]] (statement).
- `03-d2-slope.md` in full; `cards-03/` S32860, S32861, S32863, S32865, S32866, S32867, S32869, S32873, S32874; `07-referee-03.md` fix list (F1.1–F7.3).
- INDEX searched for: layer-3 lower bounds (only [[S0311]], [[S0064]] upper, [[S0063]] fidelity, and 2-adic/Hilbert cards of rounds 31–35, not used), tripartite or $W\otimes W\otimes W$ sandwiches (none; [[S0348]] has one direction), growth or increment laws across layers (none; [[S0211]] asks the strict form of Pascal subadditivity at $k=5$), the reduction $S0338\Rightarrow S1125$ (missing, noted in the S1125 History).

## 1 Claims

### 1.1 Free transfer by slicing (PROVED, S33280, S33282, S33283)

**Theorem 1.1.** For $2\le k\le n$: $f_k(n)\ge f_2(n-k+2)$. Hence $f_k(n)\ge\lfloor\frac{n-k}2\rfloor+2$ for $n\ge k+5$, one above [[S0311]] ($\lceil\frac{n-k+1}2\rceil=\lfloor\frac{n-k}2\rfloor+1$) at every layer. At $k=3$: $\chi(D^n_3)\ge\lceil n/2\rceil$ for every $n\ge8$.

Proof. Restricting $x_n=1$ maps $\delta_{n,k}$ to $\delta_{n-1,k-1}$, so $f_k(n)\ge f_{k-1}(n-1)$ ([[S0314]]); iterate $k-2$ times. With $m=n-k+2\ge7$, [[S32860]] gives $f_2(m)\ge\lfloor m/2\rfloor+1=\lfloor\frac{n-k}2\rfloor+2$. At $k=3$, $\lfloor\frac{n-3}2\rfloor+2=\lceil\frac n2\rceil$. $\square$

Dependencies. At $m=7$, [[S32860]] needs only $\chi(D^7_2)\ge4=\gamma(3,4)$ (referee 07, F1.1). At $m\ge8$ it rests on $\gamma(3,5)=5$ ([[S0323]], a computation without a referee file). The value $\chi(D^8_3)\ge5$ of [[S0371]] goes through [[S0328]], whose referee verdict is "Not established", so I do not use it.

This is the best unconditional bound I can prove at layer 3 from the wave-1 results. Section 1.6 shows why the other wave-1 tools give nothing more there. The same slicing turns every layer-2 lower bound $g(m)$ into $f_k(n)\ge g(n-k+2)$, with the same rate:
- [[S32866]] gives $f_k(n)-\frac n2\to\infty$; [[S32867]] gives $\liminf f_k(n)/n\ge\liminf f_2(n)/n$; [[S32873]] gives slope $\ge\frac47$ at every layer (through [[S32874]], hence through [[S0328]]);
- [[S1125]] gives $f_k(n)\ge(1-o(1))n^{1+\epsilon}$, in particular the new open card S33281 ($\chi(D^n_3)\ge n^{1+\epsilon}$): reduction S33282;
- [[S0338]] gives $f_k(n)=\Omega(n^2)$, not superquadratic. Also $S0338\Rightarrow S1125$ (reduction S33283, the card the S1125 History asks for): $c^*_2\binom n2\ge n^{3/2}$ for large $n$.

Rates do not improve. A layer-2 statement about values says nothing more at layer 3 unless it is combined with a statement about how a layer-3 decomposition uses its slices (Sections 1.7–1.10).

### 1.2 The layer-$k$ sandwich by $W$ products (PROVED, S33284)

Put $c^{(k)}=\inf_{a_1,\dots,a_k\ge1}\chi(W_{a_1}\otimes\dots\otimes W_{a_k})/(a_1\cdots a_k)$.

**Theorem 1.2.** $\frac{k!}{k^k}c^{(k)}\le c^*_k\le c^{(k)}$ for every $k\ge1$. So $c^*_k>0$ iff $c^{(k)}>0$. In particular [[S0351]] holds iff $\chi(W_a\otimes W_b\otimes W_c)\ge c\,abc$ for some $c>0$ and all $a,b,c\ge1$.

Proof. Up to the order of coordinates, $W_{a_1}\otimes\dots\otimes W_{a_k}$ is the edge indicator of the complete $k$-partite $k$-graph $K_{a_1,\dots,a_k}$, which has $\prod a_i$ edges. [[S0309]] gives $c^*_k=\inf_H\chi(H)/|E(H)|\le c^{(k)}$. Conversely, $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})\ge c^{(k)}m^k$ ([[S0348]]), and $c^*_k=\lim_m\chi(D^{km}_k)/\binom{km}k$ ([[S0309]], the limit exists), while $\binom{km}k\sim(km)^k/k!$. $\square$

At $k=2$ this is the sandwich of [[S0320]] ($c^*=c^*_2/2$, $c^{**}=c^{(2)}$). So the triple $W$ product is the layer-3 analog of $\gamma(a,b)$, and the cubic conjecture is a multiplicativity statement for three copies of $W$.

### 1.3 Split inequalities (PROVED, S33285)

**Lemma 1.3.** (1) For $1\le a\le n-2$: $\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)-\chi(D^a_3)$, hence $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$. (2) For $2\le a\le n-2$: $3\chi(D^n_4)\ge\chi(D^a_2\otimes D^{n-a}_2)$.

Proof. Let $A=[a]$ and $B=[n]\setminus A$. The projection $\frac12(1-Z^A)$ keeps the points with $|x_A|$ odd, so it maps $\delta_{n,3}$ to $W_A\otimes\delta_{B,2}+\delta_{A,3}\otimes|0_B\rangle$. Stabilizer maps do not increase $\chi$, and $\chi(u)\le\chi(u+v)+\chi(v)$. Then $\chi(D^a_3)\le\chi(D^n_3)$ by [[S0314]] (and $\delta_{A,3}=0$ if $a<3$). For (2), $\frac12(1+Z^A)$ maps $\delta_{n,4}$ to $\delta_{A,2}\otimes\delta_{B,2}+\delta_{A,4}\otimes|0\rangle+|0\rangle\otimes\delta_{B,4}$, and both junk terms have rank $\le\chi(D^n_4)$ by [[S0314]]. $\square$

No $Z$-cut separates $|x_A|=1$ from $|x_A|=3$ when $a,n-a\ge3$ (PROVED): a linear form that is constant on each part is constant on the $e_i$, $i\in A$, and must take the value $1$ on every $e_j+e_l$, $j,l\in B$, which is impossible for $|B|\ge3$. So the junk term is unavoidable, and monotonicity absorbs it at the cost of a factor $2$ (or $3$). The three-part cut $\frac18(1-Z^A)(1-Z^B)(1-Z^C)$ gives exactly $W_A\otimes W_B\otimes W_C$; that is the cut behind Theorem 1.2.

### 1.4 Slice counts: straddle and reach (PROVED, S33286)

**Lemma 1.4.** Let $1\le k\le n-1$ and let $T$ be any decomposition of $\delta_{n,k}$.
- (a) For every $i$: $|T|-t_1(i)\ge f_k(n-1)$ and $|T|-t_0(i)\ge f_{k-1}(n-1)$.
- (b) (straddle) For every $i$: $|T|+\beta_T(i)\ge f_k(n-1)+f_{k-1}(n-1)$.
- (c) (reach) $\sum_{s\in T}|N(s)|\ge n\,f_{k-1}(n-1)$. More generally, for $1\le j\le k$, $\sum_{s\in T}N_j(s)\ge\binom nj f_{k-j}(n-j)$, where $N_j(s)$ is the number of $j$-sets $J$ with $A_s\cap\{x_J=1\}\ne\emptyset$.
- (d) (averaged straddle) $|T|\ge f_k(n-1)+f_{k-1}(n-1)-\frac1n\sum_{s\in T}|B(s)|$.

Proof. The restriction $x_i=\beta$ maps $\delta_{n,k}$ to $\delta_{n-1,k-\beta}$ and each $s$ to a stabilizer state or $0$; it vanishes exactly when $i\in T_{1-\beta}(s)$. The nonzero images span a space containing $\delta_{n-1,k-\beta}$, so their number is at least $f_{k-\beta}(n-1)$. That is (a). Adding the two inequalities of (a) and using $t_0+t_1=|T|-\beta_T(i)$ gives (b). Summing the second inequality of (a) over $i$ gives (c) at $j=1$: $\sum_i(|T|-t_0(i))=\sum_s|N(s)|$. For general $j$, restrict $x_J=1$, which maps $\delta_{n,k}$ to $\delta_{n-j,k-j}$. (d) is the average of (b) over $i$, since $\sum_i\beta_T(i)=\sum_s|B(s)|$. $\square$

(a) and (c) are [[S32861]] with point masses or the uniform measure on restrictions. Reading:
- (b) is Pascal superadditivity up to straddling: $f_k(n)\ge f_k(n-1)+f_{k-1}(n-1)-\min_i\beta_T(i)$ for an optimal $T$. Terms constant at $i$ feed only one of the two slices. The Pascal deficit $f_{k-1}(n-1)-(f_k(n)-f_k(n-1))$ is at most the straddle number of every coordinate.
- (c) is the multiplicative mechanism: $f_k(n)\ge n f_{k-1}(n-1)/\bar\nu$ with $\bar\nu$ the average reach of an optimal $T$. For $W_n$ by $\frac n2$ pairs, $\bar\nu=2$ and (c) is tight. Tilings by bounded tiles have bounded reach and give $\binom nk$-type growth.
- Calibration (PROVED from (a), (b)). Suppose $f_3(n)=f_2(n-1)+K$ and $f_3(n)=f_3(n-1)+K'$. Then every coordinate is $0$-pinned on at most $K$ terms and $1$-pinned on at most $K'$, and straddled by at least $|T|-K-K'$ terms. Summing over $i$: on average a term is pinned (constant) at only $(K+K')n/|T|$ coordinates. In a world with $f_3(n)\le\Lambda n$, the increment $K'$ is at most $2\Lambda$ for at least half of the $n\le N$. At those $n$ every coordinate is straddled by at least $f_2(n-1)-2\Lambda$ terms (by (b)), so the whole layer-2 budget straddles every coordinate up to $O(1)$, and the average reach is $\ge nf_2(n-1)/|T|\ge\frac{n-2}{2\Lambda}$ (by (c)). If moreover $K=O(1)$ (layer 3 within $O(1)$ of layer 2), the average term is pinned at $O(1)$ coordinates. That is the world any growth law must exclude.

### 1.5 Pair cuts at every layer (PROVED, S33287)

**Lemma 1.5.** Let $3\le n$, $1\le k\le n-1$ and $T$ a decomposition of $\delta_{n,k}$. For $s\in T$ let $\pi(s)$ be the fraction of pairs $\{i,j\}$ with $x_i\equiv x_j$ on $A_s$. Then
$$\sum_{s\in T}\pi(s)\le|T|-f_{k-1}(n-2),\qquad \pi(s)\ge2^{-d_s-1}-\tfrac1{n-1}.$$
So for $n-1>2^{t+2}$, at most $2^{t+2}(|T|-f_{k-1}(n-2))$ terms have $d_s\le t$.

Proof. $\Pi_{ij}=\frac12(1-Z_iZ_j)$ keeps the points with $x_i\ne x_j$: $\Pi_{ij}\delta_{n,k}=(|10\rangle+|01\rangle)_{ij}\otimes\delta_{n-2,k-1}$. Its rank is $f_{k-1}(n-2)$: at most this by tensoring with a stabilizer state, and at least this by contracting with $\langle10|_{ij}$. $\Pi_{ij}s=0$ iff $(-1)^{x_i+x_j}=1$ on $A_s$. Then [[S32861]] with $\mu$ uniform on the $\binom n2$ maps $\Pi_{ij}$ gives the first inequality. For the bound on $\pi(s)$, sort the coordinates by the affine function $x_i|_{A_s}$. There are at most $L=2^{d_s+1}$ classes, with sizes $c_\ell$, so $\sum_\ell\binom{c_\ell}2\ge\frac12(n^2/L-n)$ by Cauchy–Schwarz. Dividing by $\binom n2$ gives $\pi(s)\ge\frac{n-L}{L(n-1)}\ge\frac1L-\frac1{n-1}$. For the count, terms with $d_s\le t$ have $\pi(s)\ge2^{-t-1}-\frac1{n-1}\ge2^{-t-2}$. $\square$

At $k=2$ this is a pair-cut version of [[S32863]] with floor $\lceil\frac{n-2}2\rceil$. At $k=3$ the floor is the layer-2 rank $f_2(n-2)$. A cut $\frac12(1-Z^C)$ with $|C|=c\ge3$ has image $W_C\otimes\delta_{\bar C,2}+\delta_{C,3}\otimes|0\rangle$ and floor only $f_2(n-c)$, which degrades with $c$. The uniform cuts used in [[S32863]] have known floors only $\approx\frac n2$ at layer 3. So **low-dimensional terms are rare at layer 3 relative to the layer-2 floor**. This is what lets Theorem H lift (Section 1.6). The cut $\Pi_{ij}$ also kills a term of small reach with probability $\ge\binom{n-|N(s)|}2/\binom n2$, so it recovers (c) of Lemma 1.4 up to a factor $2$.

### 1.6 Theorem H at every layer, and its cap (PROVED, S33288; reduction S33291)

Hypothesis $\mathrm{Stab}_{j}(m;\kappa,L,w)$: every set $S$ of stabilizer states on $m$ qubits with $\delta_{m,j}\in\operatorname{span}S$ and $|S|\le f_j(m)+\kappa$ contains at least $L$ states of support dimension $\le w$. At $j=1$ this is $W$-stability ([[S32865]], [[S32869]]); at $j=2$ it is a stability statement for near-optimal decompositions of $D^m_2$.

**Theorem 1.6.** Let $k\ge2$ and $n\ge k+2$. If $\mathrm{Stab}_{k-1}(n-2;\kappa,L,w)$ holds, then
$$f_k(n)\ \ge\ f_{k-1}(n-2)+\min\big\{\kappa,\ L\,(2^{-w-3}-\tfrac1{n-1})\big\}.$$
Cap: whenever $\mathrm{Stab}_{k-1}(n-2;\kappa,L,w)$ holds for some $\kappa\ge0$, $L\le f_{k-1}(n-2)$. So the theorem never gives more than $f_k(n)\ge(1+2^{-w-3})f_{k-1}(n-2)$.

Proof. Let $T$ be optimal for $\delta_{n,k}$. If $|T|>f_{k-1}(n-2)+\kappa$ we are done. Otherwise restrict $x_1=1$, $x_2=0$. This maps $\delta_{n,k}$ to $\delta_{n-2,k-1}$, and the nonzero images form a set $S$ with $|S|\le|T|\le f_{k-1}(n-2)+\kappa$. By hypothesis at least $L$ elements $u\in S$ have $\dim A_u\le w$. Choose a parent $s_u\in T$ for each; distinct $u$ have distinct parents. Since $A_u$ is $A_{s_u}\cap\{x_1=1,x_2=0\}$ with two coordinates deleted, $d_{s_u}\le w+2$. Lemma 1.5 then gives $|T|\ge f_{k-1}(n-2)+\sum_u\pi(s_u)\ge f_{k-1}(n-2)+L(2^{-w-3}-\frac1{n-1})$. Cap: an optimal decomposition $S_0$ of $\delta_{n-2,k-1}$ is admissible ($|S_0|=f_{k-1}(n-2)$), so $L\le|S_0|$. $\square$

At $k=2$ this is Theorem H of line 03 ([[S32868]], [[S32870]]) with $2^{-w-3}$ for $2^{-w-2}$.

Consequences.
- (S33291, reduction: OPEN S33289 $\Rightarrow$ OPEN S33290.) The linear-excess $D_2$-stability conjecture S33289 ($\mathrm{Stab}_2(m;\epsilon m,\beta m,w)$ for all $m\ge m_0$) gives $f_3(n)-f_2(n-2)\ge c\,(n-2)$ with $c=\min(\epsilon,\beta2^{-w-4})$ for $n-1\ge2^{w+4}$ and $n-2\ge m_0$. That is S33290: $\liminf_n(f_3(n)-f_2(n-2))/n>0$. Hence $\liminf f_3(n)/n\ge\liminf f_2(n)/n+c$: a slope gap between layers 2 and 3.
- (PROVED) $W$-stability helps at layer 3 only through layer 2. The hypothesis $\mathrm{Stab}_1$ concerns sets of size $\le\frac m2+\kappa$; a slice of a layer-3 decomposition has $|T|\ge f_2(n-1)$ terms, which is $>\frac n2+\kappa$ as soon as layer 2 has excess above $\kappa$. Each instance $\mathrm{Stab}_{k-1}$ is a separate conjecture and buys one slope gap at layer $k$.
- (PROVED, the cap) The best possible input $L=f_{k-1}(n-2)$ gives a factor $1+2^{-w-3}$ per layer. Iterated over the layers $3,\dots,k$ this is a constant factor at fixed $k$, so **no stability statement of this form changes an exponent**. The same holds for every argument of the shape "slice, extract $L$ special terms from a hypothesis about the lower layer, charge them with a family of floor $F$ and kill probability $p$": it gives $|T|\ge F+pL\le F+p\,f_{k-1}$. A multiplicative gain needs a family that kills a $1-o(1)$ fraction of the terms, and by Lemmas 1.4(c) and 1.5 restrictions and pair cuts do that only for terms of small reach.
- Unconditionally, wave 1 gives no lower bound on the number of low-dimensional terms at layer 2 (only upper bounds: [[S32863]], [[S32961]]). So Theorem 1.6 adds nothing to Theorem 1.1 unconditionally.

### 1.7 Growth laws: which ones iterate (PROVED, arithmetic)

Write $e_2$ for an exponent with $f_2(m)\ge c\,m^{e_2}$ for large $m$. Unconditionally $e_2=1$ ([[S0311]]); [[S1125]] is $e_2=1+\epsilon$, [[S0338]] is $e_2=2$.

**Lemma 1.7.** Let $k_0\ge3$, and suppose the law below holds for $3\le k\le k_0$ and all large $n$.
1. Additive, $f_k(n)\ge f_{k-1}(n-1)+h(n)$: iterating gives $f_{k_0}(n)\ge f_2(n-k_0+2)+\sum_{j=0}^{k_0-3}h(n-j)$. This is never more than $f_2+(k_0-2)\max h$, so it is superquadratic only if $f_2$ or $h$ already is.
2. Multiplicative, $f_k(n)\ge c\,n^\alpha f_{k-1}(n-1)$: $f_{k_0}(n)\ge c^{k_0-2}(n-k_0)^{(k_0-2)\alpha}f_2(n-k_0+2)$, exponent $e_2+(k_0-2)\alpha$.
3. Increment, $f_k(n)-f_k(n-1)\ge\epsilon\,n^{\theta-1}f_{k-1}(n-1)$ with $0<\theta\le1$: if $f_{k-1}(m)\ge c\,m^b$ for $m\ge m_0$ then $f_k(n)\ge\frac{\epsilon c}{2(b+\theta)}n^{b+\theta}(1-o(1))$. So the exponent rises by $\theta$ per layer, to $e_2+(k_0-2)\theta$.
4. Power, $f_k(n)\ge f_{k-1}(n-1)^{1+\alpha}$: exponent $e_2(1+\alpha)^{k_0-2}$.
So the bound obtained from a law of type 2 or 3 is superquadratic at layer $k_0$ (giving [[S0622]]) iff $e_2+(k_0-2)\alpha>2$ (resp. $\theta$). With $e_2=1$ that needs $\alpha>\frac1{k_0-2}$: $\alpha>1$ at $k_0=3$, $\alpha>\frac12$ at $k_0=4$, $\alpha>\frac13$ at $k_0=5$. Any $\alpha>0$ at layer 3 suffices together with [[S0338]].

Proof. 1, 2 and 4 are induction on $k$. For 3, telescope from $N=\max(n_0,m_0+1)$: $f_k(n)\ge\epsilon c\sum_{m=N}^{n-1}(m+1)^{\theta-1}m^b\ge\frac{\epsilon c}2\sum_{m=N}^{n-1}m^{b+\theta-1}$, using $(m+1)^{\theta-1}\ge(2m)^{\theta-1}\ge\frac12m^{\theta-1}$; compare with $\int_{N-1}^{n-1}x^{b+\theta-1}dx$. $\square$

The brief asks for $g(\chi(D^{n-1}_{k-1}),n)$. By 1 and by 2 with $\alpha=0$, additive gains and constant factors never iterate, and these are all that Theorem 1.6 and the results of wave 1 give. The laws that iterate multiply by a power of $n$, or add a fraction of the lower layer at every step (Pascal type). Lemma 1.4 says what each of them means for decompositions: 2 is small average reach (1.4(c)), 3 is a coordinate with small straddle number (1.4(b)).

### 1.8 Increment and straddle laws (reductions PROVED; S33292–S33299)

- **IL3 (OPEN, S33292).** There are $\epsilon>0$ and $n_0$ with $f_3(n)\ge f_3(n-1)+\epsilon f_2(n-1)$ for all $n\ge n_0$.
- **IL4 (OPEN, S33293).** The same one layer up: $f_4(n)\ge f_4(n-1)+\epsilon f_3(n-1)$.

Pascal's rule $\binom n3=\binom{n-1}3+\binom{n-1}2$ is IL3 with $\epsilon=1$ at the level of edge counts. If $c^*_3,c^*_2>0$, IL3 holds on average over $n$ with $\epsilon\approx c^*_3/c^*_2$; IL3 asks for it at every large $n$. It fails at $n=6$ ($f_3(6)=f_3(5)=2$, [[S0371]]), hence $n\ge n_0$. It is the lower-bound counterpart of the strict-subadditivity question [[S0211]]. Reductions (each from Lemma 1.7.3):
- S33294: IL3 $\Rightarrow$ S33281. With $f_2(m)\ge\frac{m-1}2$, telescoping gives $f_3(n)\ge\frac\epsilon2\binom{n-1}2-O(1)$, quadratic at layer 3 from the linear layer 2.
- S33295: IL3 and [[S1125]] $\Rightarrow$ [[S0622]] at $k=3$: $f_3(n)\ge\epsilon\sum_{m<n}m^{1+\epsilon'}-O(1)\ge n^{2+\epsilon'/2}$ for large $n$.
- S33296: IL3 and [[S0338]] $\Rightarrow$ [[S0351]]: $f_3(n)\ge\epsilon c^*_2\sum_{m=n_0-1}^{n-1}\binom m2=\epsilon c^*_2(\binom n3-\binom{n_0-1}3)$ (hockey stick), so $c^*_3\ge\epsilon c^*_2$.
- S33297: IL3 and IL4 $\Rightarrow$ [[S0622]] at $k=4$, with no layer-2 input beyond [[S0311]]: $f_3(n)\ge c_3n^2$, then $f_4(n)\ge\epsilon c_3\sum_{m<n}m^2-O(1)\ge c_4n^3$.

- **SL3 (OPEN, S33298), the straddle law.** There are $\epsilon>0$ and $n_0$ such that for every $n\ge n_0$ some optimal decomposition $T$ of $\delta_{n,3}$ has a coordinate $i$ with $\beta_T(i)\le(1-\epsilon)f_2(n-1)$. Equivalently, at least $|T|-(1-\epsilon)f_2(n-1)$ terms are constant at $x_i$.
- S33299: SL3 $\Rightarrow$ IL3, by Lemma 1.4(b): $f_3(n)=|T|\ge f_3(n-1)+f_2(n-1)-\beta_T(i)\ge f_3(n-1)+\epsilon f_2(n-1)$.

So the whole layer-3 route through increments is one structural statement, SL3: the optimal decomposition has a coordinate at which a fixed fraction of the "layer-2 budget" of terms is pinned, not straddling. By the calibration in 1.4, a linear layer 3 needs the opposite at every coordinate.

### 1.9 The reach law (reductions PROVED; S33300–S33302)

- **RL3 (OPEN, S33300).** There are $\theta>0$, $C$ and $n_0$ such that for every $n\ge n_0$ some optimal decomposition $T$ of $\delta_{n,3}$ has $\sum_{s\in T}|N(s)|\le C\,n^{1-\theta}|T|$: the average term vanishes identically on all but $Cn^{1-\theta}$ coordinates.
- S33301: RL3 $\Rightarrow$ S33281. By Lemma 1.4(c), $nf_2(n-1)\le Cn^{1-\theta}|T|$, so $f_3(n)\ge n^\theta f_2(n-1)/C\ge n^\theta\frac{n-2}{2C}$.
- S33302: RL3 and [[S0338]] $\Rightarrow$ [[S0622]] at $k=3$: $f_3(n)\ge n^\theta c^*_2\binom{n-1}2/C$.

RL3 is the type-2 law of Lemma 1.7 with $\alpha=\theta$. Bounded average reach ($\theta=1$) holds for decompositions by bounded tiles ([[S0309]]: those give the upper bounds) and gives $f_3(n)\ge nf_2(n-1)/C$. Calibration: by 1.4(c) a linear layer 3 forces average reach $\ge nf_2(n-1)/|T|=\Theta(n)$. Low dimension does not give small reach (a line $p+\langle\mathbf 1\rangle$ has full reach), but small reach gives low dimension ($A_s\subseteq\mathbb F_2^{N(s)}$, $d_s\le|N(s)|$).

### 1.10 Product laws (reductions PROVED; S33303–S33309)

These are multiplicativity statements for products of Dicke layers, one layer above [[S0339]] ($\gamma(a,b)\ge\frac{ab}4=\chi(W_a)\chi(W_b)$ for even $a,b$). They enter through the splits of Lemma 1.3.
- **MW($\theta$) (OPEN, S33303).** There are $\theta\in(0,1]$ and $c>0$ with $\chi(W_a\otimes D^b_2)\ge c\,a^\theta\chi(D^b_2)$ for all $1\le a\le b$, $b\ge2$.
- S33304: MW($\theta$) $\Rightarrow$ S33281. Lemma 1.3(1) with $a=\lfloor n/2\rfloor$, $b=\lceil n/2\rceil$: $2f_3(n)\ge c\lfloor\frac n2\rfloor^\theta f_2(\lceil\frac n2\rceil)$.
- S33305: MW($\theta$) and [[S0338]] $\Rightarrow$ [[S0622]] at $k=3$ (exponent $2+\theta$).
- **MW(1) (OPEN, S33306)**, the case $\theta=1$.
- S33307: MW(1) and [[S1125]] $\Rightarrow$ [[S0622]] at $k=3$: $2f_3(n)\ge c\lfloor\frac n2\rfloor\lceil\frac n2\rceil^{1+\epsilon}$.
- **DD (OPEN, S33308).** There is $c>0$ with $\chi(D^a_2\otimes D^b_2)\ge c\,\chi(D^a_2)\chi(D^b_2)$ for all $a,b\ge2$.
- S33309: DD and [[S1125]] $\Rightarrow$ [[S0622]] at $k=4$. Lemma 1.3(2): $3f_4(n)\ge c\,f_2(\lfloor\frac n2\rfloor)f_2(\lceil\frac n2\rceil)\ge c\lfloor\frac n2\rfloor^{2+2\epsilon}$.

Remarks (PROVED).
- [[S0351]] $\Rightarrow$ MW(1): $\frac12(1-Z^{B_1})$ maps $\delta_{B,2}$ to $W_{B_1}\otimes W_{B_2}$, so by Theorem 1.2 $\chi(W_a\otimes D^b_2)\ge c^{(3)}a\lfloor\frac b2\rfloor\lceil\frac b2\rceil\ge\frac{c^{(3)}}2a\binom b2\ge\frac{c^{(3)}}2a f_2(b)$. Conversely MW(1) and [[S0338]] give $f_3(n)=\Omega(n^3)$. So given S0338, MW(1) is equivalent to S0351, and MW(1) is necessary for the layer-3 constant route.
- MW($\theta$) at $a=1$ is trivial, and the cases $b\le3$ hold with $c=\frac14$ ($D^2_2$ is a basis state; $\chi(D^3_2)=2$ and $\chi(W_a\otimes D^3_2)\ge\lceil a/2\rceil$ by contraction). DD at $a=2$ holds with $c=1$. No small case is known to fail.
- DD with only [[S0311]] gives $f_4(n)=\Omega(n^2)$; with [[S0338]], $f_4(n)=\Omega(n^4)$.
- SKETCH (general principle). Multiplicativity on products $D^{a_1}_{k_1}\otimes\dots\otimes D^{a_r}_{k_r}$ makes exponents add along compositions $k=k_1+\dots+k_r$. The obstacle beyond $r=2$ (and beyond the two splits of Lemma 1.3) is the junk of the $r$-part cuts, which monotonicity no longer absorbs.

### 1.11 What each layer-2 statement buys higher up (summary of 1.1–1.10)

| layer-2 input | at layer 3 and beyond | card |
|---|---|---|
| unconditional (wave 1: [[S32860]]) | $f_3(n)\ge\lceil n/2\rceil$ ($n\ge8$); $f_k(n)\ge\lfloor\frac{n-k}2\rfloor+2$ | S33280 |
| [[S32866]] excess $\to\infty$ / [[S32867]] slope $>\frac12$ | the same at every layer, same rate | S33280 |
| [[S32865]], [[S32869]] ($W$-stability) | only through [[S32868]], [[S32870]] and slicing; the hypothesis is about sets of size $\approx\frac m2$, which a layer-3 slice is not once layer 2 has excess | 1.6 |
| [[S32873]] (superadditivity, constant $C$) | slope $\ge\frac47$ (through [[S0328]]) or the dichotomy, at every layer | S32874, S33280 |
| $D_2$-stability S33289 | slope gap $\liminf(f_3(n)-f_2(n-2))/n>0$ (S33290), at most a factor $1+2^{-w-3}$ | S33288, S33291 |
| [[S1125]] | S33281; with IL3, MW(1) or DD: [[S0622]] | S33282, S33295, S33307, S33309 |
| [[S0338]] | $\Omega(n^2)$ at every layer; with IL3: [[S0351]]; with RL3 or MW($\theta$): [[S0622]] | S33296, S33302, S33305 |
| none | IL3 and IL4 give [[S0622]] at $k=4$ | S33297 |

The answer to the brief's question is therefore negative as posed. No statement about single decompositions of $D^m_2$ in the list gives $f_3(n)\ge n^{1+\epsilon}$, except [[S1125]] itself (and statements implying it). What iterates is a cross-layer law (1.7–1.10), and [[S1125]] plus any one of IL3, MW(1), DD reaches [[S0622]]. That puts the layer-2 milestone S1125 one cross-layer law from the goal, without the quadratic [[S0338]].

## 2 Obstruction

Smallest open statements found:
- For $f_3(n)\ge n^{1+\epsilon}$ from the linear layer 2: the straddle law **SL3** (S33298; $\Rightarrow$ IL3 $\Rightarrow$ quadratic layer 3), or its weakening "some optimal $T$ has a coordinate $i$ with $\beta_T(i)\le f_2(n-1)-\epsilon n^{\theta-1}f_2(n-1)$" (gives exponent $1+\theta$ by Lemma 1.7.3), or the reach law RL3.
- For the goal from layer 2: [[S1125]] together with IL3 (or MW(1), or DD).

Why the layer-2 tools stop (labels per item):
1. (PROVED, Theorem 1.6 cap) Slice, extract low-dimensional terms from a hypothesis on the lower layer, charge them by pair cuts: the gain is at most $2^{-w-3}f_{k-1}(n-2)$. A hypothesis about decompositions of $D^m_2$ cannot guarantee more special terms than an optimal decomposition has.
2. (PROVED, Lemma 1.4 calibration) If layer 3 were linear, $f_3(n)\le\Lambda n$, then for at least half of the $n\le N$ every coordinate is straddled by at least $f_2(n-1)-2\Lambda$ terms and the average reach is $\ge\frac{n-2}{2\Lambda}$. SL3 and RL3 say the opposite, and IL3 fails at those $n$ once $\epsilon f_2(n-1)>2\Lambda$. So proving any of them is proving that layer 3 is not linear "in the slice picture".
3. (SKETCH) What the slices of one layer-3 decomposition form is a compatible system: $n$ decompositions $T^{(i)}$ of $\delta_{n-1,2}$, built from the same $|T|$ terms, with $T^{(i)}|_{x_j=1}=T^{(j)}|_{x_i=1}$ (both decompose $W_{n-2}$). A linear layer 3 needs a compatible system in which almost every term appears in almost every slice. A statement about one decomposition of $D^m_2$ at a time cannot exclude this. The input has to be about compatible systems, or about products (MW, DD), which see two slices at once.
4. (PROVED) The other $Z$-type maps at layer 3. A cut $\frac12(1-Z^C)$ with $|C|=c$ has floor $\ge f_2(n-c)$: contract $C$ with a weight-one pattern, which kills the junk $\delta_{C,3}$ (by the remark after Lemma 1.3, no $Z$-cut removes it). It kills $s$ iff $\mathbf 1_C\perp\langle A_s\rangle$. For $c=2$ this is Lemma 1.5, and larger $c$ only lowers the floor. Uniform cuts and three-part cuts have known floors only $\approx\frac n2$ ([[S0317]]). In all cases (PROVED for pair cuts and uniform cuts, SKETCH for fixed $c\ge3$) the kill probability is large only if few distinct affine functions occur among the $x_i|_{A_s}$, or one occurs very often: the term has low dimension, or small reach, or junk support. On spread terms of full reach the averaging ([[S32861]]) gives nothing beyond item 1.
5. NORM-BASED: not used. [[S0063]] gives $F(D^n_3)=\frac{225}8\binom n3^{-1}$, so $r\|a\|_2^2\ge\frac8{225}\binom n3$. Without a Gram floor (refuted in round 21) this does not count terms, as at layer 2.
6. No 2-adic or valuation arguments anywhere.

## Hand-back

No superlinear bound at layer 3. Cards in `cards-15/`, ids S33280–S33309 (all used). All reductions are PROVED in this file; no hypothesis below is proved.
- PROVED (S33280) $\chi(D^n_k)\ge\chi(D^{n-k+2}_2)\ge\lfloor\frac{n-k}2\rfloor+2$ ($n\ge k+5$), one above [[S0311]] at every layer; $\chi(D^n_3)\ge\lceil n/2\rceil$ for $n\ge8$. This is the best unconditional layer-3 bound from wave 1. It rests on [[S32860]], hence on [[S0323]] for $n\ge k+6$. Every layer-2 rung ([[S32866]], [[S32867]], [[S32874]]'s $\frac47$, [[S1125]], [[S0338]]) passes up at the same rate. Reductions: S33282 ([[S1125]] $\Rightarrow$ S33281, the new open card $\chi(D^n_3)\ge n^{1+\epsilon}$); S33283 ([[S0338]] $\Rightarrow$ [[S1125]], the card the S1125 History asks for).
- PROVED (S33284) $\frac{k!}{k^k}c^{(k)}\le c^*_k\le c^{(k)}$ for $c^{(k)}$ the $k$-fold $W$-product constant; so [[S0351]] iff $\chi(W_a\otimes W_b\otimes W_c)=\Omega(abc)$, the layer-3 analog of [[S0320]].
- PROVED tools at every layer: (S33285) $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ and $3\chi(D^n_4)\ge\chi(D^a_2\otimes D^{n-a}_2)$; (S33286) straddle $|T|+\beta_T(i)\ge f_k(n-1)+f_{k-1}(n-1)$ and reach $\sum_s|N(s)|\ge nf_{k-1}(n-1)$; (S33287) pair cuts $\sum_s\pi(s)\le|T|-f_{k-1}(n-2)$ with $\pi(s)\ge2^{-d_s-1}-\frac1{n-1}$, so low-dimensional terms are rare at layer 3 relative to the layer-2 floor.
- PROVED (S33288) Theorem H at every layer: stability at layer $k-1$ gives $f_k(n)\ge f_{k-1}(n-2)+\min\{\kappa,L(2^{-w-3}-\frac1{n-1})\}$. Cap: $L\le f_{k-1}(n-2)$, so at most a factor $1+2^{-w-3}$ per layer and **no exponent changes**. Reduction S33291: $D_2$-stability (OPEN S33289) $\Rightarrow$ layer-3 slope gap $\liminf(f_3(n)-f_2(n-2))/n>0$ (OPEN S33290). $W$-stability helps above layer 2 only through layer 2.
- PROVED (Lemma 1.7, no card) Additive and constant-factor growth laws never iterate to superquadratic. Multiplicative ($n^\alpha$) and increment ($n^{\theta-1}$-weighted Pascal) laws do, iff $e_2+(k_0-2)\alpha>2$.
- Cross-layer laws (all OPEN) and their PROVED reductions:
  - Increment IL3 (S33292), IL4 (S33293): IL3 $\Rightarrow$ S33281 (S33294); IL3 + [[S1125]] $\Rightarrow$ [[S0622]] (S33295); IL3 + [[S0338]] $\Rightarrow$ [[S0351]] (S33296); IL3 + IL4 $\Rightarrow$ [[S0622]] at $k=4$ with no layer-2 input (S33297).
  - Straddle SL3 (S33298) $\Rightarrow$ IL3 (S33299).
  - Reach RL3 (S33300): $\Rightarrow$ S33281 (S33301); with [[S0338]] $\Rightarrow$ [[S0622]] (S33302).
  - Products: MW($\theta$) (S33303) $\Rightarrow$ S33281 (S33304), and with [[S0338]] $\Rightarrow$ [[S0622]] (S33305). MW(1) (S33306) + [[S1125]] $\Rightarrow$ [[S0622]] (S33307); [[S0351]] $\Rightarrow$ MW(1) (in the S33306 card). DD (S33308) + [[S1125]] $\Rightarrow$ [[S0622]] at $k=4$ (S33309).
- Headline: [[S1125]] plus any one of IL3, MW(1), DD reaches [[S0622]], hence the goal via [[S0623]]. DD with S1125 is the only route found whose hypotheses mention only the second layer (S1125 and multiplicativity of its tensor square). No layer-2 statement in the brief's list gives $\chi(D^n_3)\ge n^{1+\epsilon}$ except S1125 itself. Obstruction: a linear layer 3 is a compatible system of $n$ slice decompositions in which every coordinate is straddled by the whole layer-2 budget (PROVED calibration). Single-decomposition statements at layer 2 cannot exclude it (SKETCH).
