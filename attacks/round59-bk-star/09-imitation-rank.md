# Round 59, line 09: imitation rank

Status: DONE. TG$'$ and BK$^*$ are not touched; this line decides the imitation-rank risk of CG (S38646). Nothing is NORM-BASED and nothing is 2-adic.
- **PROVED:**
  - $\iota_5(m)>\frac14\log_2\log_2m-2$ (S38945). This makes referee 08's Ramsey limit (iterated logarithm) quantitative, via a mod-4 normal form on a set of size $m^{6^{-k}}$ (S38943) and a zero-sum 5-clique bound (S38944).
  - The relaxed-rank sandwich $\max\{\chi(\Psi),\iota_r,\chi(W_r\otimes\Psi)\}\le\rho_r\le\iota_r\chi(\Psi)$ (S38942). Hence $\rho_2=\chi(\Psi)$ and $\rho_4\le2\chi(\Psi)$.
  - Basic properties of $\iota$: monotone, subadditive, $\iota_{1,2}=1$ (S38941).
  - Upper constructions from zero-sum-free colourings (S38946).
- **Conclusion:** CG$_{r_0}$ is viable for every $r_0\ge3$ and false for $r_0\le2$. Product imitators never refute it.
- **OPEN:** the order of $\iota_5(m)$, which lies in $[\frac14\log\log m,\ m/2]$ (S38947), and the zero-sum Ramsey function ZS (S38948).

## 0 Inputs read

- Briefs `00-brief-wave2.md` (line 09) and `00-brief.md` (rules).
- `02-entangled-regime.md` in full; cards `cards-02/S38645`, `cards-02/S38646` in full.
- `08-referee-02.md` in full (arrived mid-line). I cite and do not re-prove its §1.6-1.7 results:
  - (R1) $\rho_r(m;\Psi)\ge\chi(W_r\otimes\Psi)$ for $m\ge r$, hence TG$_3\Rightarrow$CG$_r\Rightarrow$TG$'$;
  - (R2) $\chi(f_4)=2$ and $\chi(W_3\otimes\Psi)\le\chi(W_4\otimes\Psi)\le\chi(f_4\otimes\Psi)\le2\chi(\Psi)$;
  - (R3) $\iota_r(m)\ge\lceil r/2\rceil$ ($m\ge r$), $\iota_3=\iota_4=2$ ($m\ge4$);
  - (R4) $\iota_5(m)\to\infty$, by 5-uniform hypergraph Ramsey (iterated-logarithm rate).
- Ledger: `INDEX.md` lines 1-45; cards `S0030` ($\chi(W_n)=\lceil n/2\rceil$) and `S0031` (projection-separation lemma); `ledger/TEMPLATE.md`.
- Not opened: S38190, S38191 (used as stated in the briefs). Private folders untouched. No Bash, no code, no numerics, nothing 2-adic, nothing NORM-BASED.

## 1 Claims

### 1.0 Definitions and notation

$W_m=\sum_a|e_a\rangle$, $B_r=\{x\in\mathbb F_2^m:|x|\le r\}$, $1_S$ the indicator vector of $S\subseteq[m]$.
- **Imitation rank** (S38940): $\iota_r(m)=\min\{\chi(\varphi):\varphi(x)=W_m(x)\ \forall x\in B_r\}$.
- **Relaxed rank** $\rho_r(m;\Psi)$: as in S38646.
- **Stabilizer functions.** Every stabilizer state on $m$ qubits is $s=\kappa\,\mathbf 1_A\,i^{Q}$ with $A=\{x:Hx=u\}$ affine and
$$Q(x)=\sum_a\lambda_ax_a+2\sum_{a<b}\beta_{ab}x_ax_b\pmod 4,\qquad\lambda_a\in\mathbb Z_4,\ \beta_{ab}\in\mathbb F_2,$$
in integer arithmetic on $x\in\{0,1\}^m$. Proof: write $s$ in the standard form on a parametrization of $A$ by free coordinates, and expand parities by $\bigoplus z\equiv\sum z-2\sum_{k<k'}z_kz_{k'}\ (4)$ (as in referee 08, R4 step 1). Conversely every such function is a stabilizer state or $0$. Pointwise products of stabilizer functions are stabilizer functions ($\mathbf 1_{A\cap A'}i^{Q+Q'}$), so $\chi(fg)\le\chi(f)\chi(g)$ for pointwise products.
- The column of coordinate $a$ in $A$ is $h_a=He_a$. Then $1_S\in A$ iff $\sum_{a\in S}h_a=u$.
- $f_4=\sum_{|x|\equiv1(4)}|x\rangle=\frac12\big(o_m-i\sum_{|x|\ \rm odd}i^{|x|}|x\rangle\big)$, where $o_m=\sum_{|x|\ \rm odd}|x\rangle$ (R2).

### 1.1 Basic properties (PROVED, S38941, S38942)

**Proposition 1 (S38941).** For all $r,m\ge1$:
1. $\iota_r(m)\le\iota_{r+1}(m)$, and $\iota_r(m')\le\iota_r(m)$ for $m'\le m$.
2. Subadditivity: $\iota_r(m_1+m_2)\le\iota_r(m_1)+\iota_r(m_2)$.
3. $\iota_r(m)=\lceil m/2\rceil$ for $m\le r$; $\iota_1(m)=\iota_2(m)=1$.
4. With R3: $\iota_r(m)\ge\lceil\min(r,m)/2\rceil$, and $\iota_3=\iota_4=2$ for $m\ge4$.

*Proof.*
1. More constraints; restriction $\langle0|_{[m]\setminus I}$ of an imitator imitates $W_I$ (R1's argument).
2. $\varphi=\varphi_1\otimes|0^{m_2}\rangle+|0^{m_1}\rangle\otimes\varphi_2$. At $x=(x_1,x_2)\in B_r$: if $x_2=0$ the value is $\varphi_1(x_1)+[x_1=0]\varphi_2(0)=W(x_1)$, because $\varphi_2(0)=W(0)=0$; symmetrically if $x_1=0$; if both are nonzero, $0=W(x)$.
3. For $m\le r$ the constraint is $\varphi=W_m$, and S0030 applies. $o_m$ is a stabilizer state with $o_m(0)=0$, $o_m(e_a)=1$, $o_m=0$ at weight $2$. $\square$

**Proposition 2 (relaxed-rank sandwich, S38942).** For every $\Psi\ne0$ and $m\ge r$:
$$\max\{\chi(\Psi),\ \iota_r(m),\ \chi(W_r\otimes\Psi)\}\ \le\ \rho_r(m;\Psi)\ \le\ \min\{\iota_r(m)\,\chi(\Psi),\ \chi(W_m\otimes\Psi)\}.$$
Hence $\rho_1=\rho_2=\chi(\Psi)$, $\rho_3,\rho_4\le2\chi(\Psi)$, and $\rho_r(m;|0\rangle)=\iota_r(m)$.

*Proof.*
- Upper: (imitator)$\otimes$(optimal decomposition of $\Psi$) is a set of $\iota_r\chi(\Psi)$ products of stabilizer states; $W_m\otimes\Psi$ itself qualifies.
- $\rho_r\ge\iota_r(m)$: take $T$ attaining $\rho_r$ and a stabilizer state $\sigma$ on $R$ with $\langle\sigma|\Psi\rangle\ne0$ (stabilizer states span). Then $(I\otimes\langle\sigma|)\Theta/\langle\sigma|\Psi\rangle$ imitates $W_m$ on $B_r$ and lies in the span of the $(I\otimes\langle\sigma|)t$, which are stabilizer states or $0$.
- $\rho_r\ge\chi(W_r\otimes\Psi)$ is R1; $\rho_r\ge\chi(\Psi)$ by $\langle e_1|$.
- The corollaries use $\iota_1=\iota_2=1$, $\iota_3=\iota_4=2$. $\square$

### 1.2 Mod-4 normal form on a large coordinate set (PROVED, S38943)

The referee's R4 needs 5-uniform Ramsey for the supports. A linear-algebra dichotomy replaces it, and the edges are kept as a coloring rather than homogenized.

**Lemma 3 (S38943).** Let $s_1,\dots,s_k$ be stabilizer states on $m$ qubits, $L=\log_2m$. There is $I\subseteq[m]$ with $\log_2|I|\ge L/6^k-2k-3$ such that each $s_j$ is of one of two types on $I$:
- *dead*: $s_j(e_a)=s_j(1_S)=0$ for all $a\in I$ and all 5-sets $S\subseteq I$;
- *live*: $s_j(e_a)=\nu_j\ne0$ for all $a\in I$, and $s_j(1_S)=(-1)^{e(\beta^j[S])}\nu_j$ for all 5-sets $S\subseteq I$.

Here $\beta^j$ is the graph of $s_j$'s quadratic form (§1.0) and $e(\beta^j[S])$ is the number of its edges inside $S$.

*Proof.* Process $j=1,\dots,k$, shrinking a current set $Y$ ($|Y|=N$) to $Y'\subseteq Y$; all properties below are inherited by subsets.

*Support step.* Let $D$ be the number of distinct columns $h^j_a$, $a\in Y$.
- If $D<N^{5/6}$, some column value $v$ occurs at least $N^{1/6}$ times; let $Y'$ be those coordinates. On $Y'$, $\sum_{a\in S}h^j_a=|S|v$, so for odd $|S|$ membership $1_S\in A_j$ is the single condition $v=u_j$, the same for units and 5-sets.
- If $D\ge N^{5/6}$, keep one coordinate per column value and choose greedily. After $p$ choices (set $P$), forbid the at most $\sum_{i\le4}\binom pi\le(p+1)^4$ values $u_j+\sum_{b\in S'}h^j_b$, $S'\subseteq P$, $|S'|\le4$; distinct columns mean each forbidden value excludes at most one candidate. So $l$ choices are possible once $D\ge2l^5$, giving $|Y'|\ge\lfloor(N^{5/6}/2)^{1/5}\rfloor$. On $Y'$ no $S$ with $1\le|S|\le5$ has $1_S\in A_j$, so $s_j$ is dead.

Either way $|Y'|\ge\lfloor N^{1/6}/2^{1/5}\rfloor$, so $\log_2|Y'|\ge\frac16\log_2N-2$ while $N\ge2^{6}$.

*Phase step.* After the $k$ support steps, pigeonhole the vector $(\lambda^j_a)_{j\le k}\in\mathbb Z_4^k$: this costs a factor $4^k$.

*Values.* For a live $s_j$ (equal columns, $v=u_j$), $e_a$ and $1_S$ lie in $A_j$. With $\lambda^j_a\equiv\lambda_j$ on $I$:
- $Q_j(e_a)=\lambda_j$;
- $Q_j(1_S)=5\lambda_j+2e(\beta^j[S])\equiv\lambda_j+2e(\beta^j[S])\pmod 4$.

So $s_j(1_S)=(-1)^{e(\beta^j[S])}s_j(e_a)$, with $\nu_j=\kappa_ji^{\lambda_j}$. Otherwise $s_j$ is dead.

*Size.* $\log_2|I|\ge L/6^k-2\sum_{i<k}6^{-i}-2k\ge L/6^k-2k-3$. $\square$

**Reading.** On $I$, the units and the 5-sets see each term only through one constant and one edge parity. The $\mathbb Z_4$-phases cancel at weight $5$ because $5\equiv1\pmod 4$: this is the mod-4 wall in its exact form. The only W-distinguishing data left are the $k$ graphs $\beta^j$.

### 1.3 Zero-sum 5-cliques (PROVED, S38944)

For an edge coloring $\chi:E(K_N)\to\mathbb F_2^k$ and a 5-set $S$, put $\sigma_\chi(S)=\sum_{e\subseteq S}\chi(e)$. Let $\mathrm{ZS}(k)$ be the largest $N$ that admits a coloring with no zero-sum 5-clique ($\sigma_\chi(S)\ne0$ for every $S$).

**Lemma 4 (S38944).** $2^{k+1}+2\ \le\ \mathrm{ZS}(k)\ <\ 2^{(k+1)(2^{k+1}+3)}$, and $\mathrm{ZS}(1)=6$.

*Proof.*

*Upper bound (end-homogeneous chase).* Put $Y_0=V$. Pick $v_i\in Y_{i-1}$, and let $Y_i$ be the largest class of $Y_{i-1}\setminus v_i$ under $u\mapsto\chi(v_iu)$, with colour $\gamma_i$. While $|Y_{i-1}|\ge2$ we have $|Y_i|\ge|Y_{i-1}|/2^{k+1}$. So $N\ge2^{(k+1)t}$ gives $v_1,\dots,v_t$ with $\chi(v_iv_l)=\gamma_i$ for $i<l$. For $i_1<\dots<i_5$,
$$\sigma=4\gamma_{i_1}+3\gamma_{i_2}+2\gamma_{i_3}+\gamma_{i_4}=\gamma_{i_2}+\gamma_{i_4}.$$
For $t=2^{k+1}+3$, some colour occurs three times among $\gamma_2,\dots,\gamma_{t-1}$. Take $i_2,i_4$ to be its first and third occurrences, $i_3$ the second, $i_1=1$ and $i_5=t$.

*Lower bound.* Colour $\chi(il)=\gamma_i$ for $i<l$ on $[N]$, where $\gamma_2,\dots,\gamma_{N-1}$ uses each colour of $\mathbb F_2^k$ on two adjacent positions. Then $\gamma_{i_2}\ne\gamma_{i_4}$ whenever $i_4\ge i_2+2$, so $N=2^{k+1}+2$ works.

*$k=1$.* $\chi$ is a graph $G$, and $\sigma(S)$ is the parity of $e(G[S])$. On 7 vertices each edge lies in $\binom53=10$ five-subsets, so the 21 parities sum to $0$ and one of them is even: $\mathrm{ZS}(1)\le6$. $K_{1,3}\sqcup K_2$ on 6 vertices has $e=4$ and degrees $(3,1,1,1,1,1)$. Deleting any vertex leaves an odd number of edges ($1$ or $3$), so it attains $6$. $\square$

### 1.4 A doubly logarithmic lower bound (PROVED, S38945)

**Theorem 5 (S38945).** Let $\varphi$ be a vector on $m$ qubits with $\varphi(e_a)=\alpha$ for every unit and $\varphi(1_S)=\beta$ for every 5-set, $\alpha\ne\beta$. Then $\chi(\varphi)>\frac14\log_2\log_2m-2$. In particular
$$\iota_r(m)\ \ge\ \iota_5(m)\ >\ \tfrac14\log_2\log_2m-2\qquad(r\ge5).$$

*Proof.* Let $\varphi=\sum_{j\le k}c_js_j$ with $k=\chi(\varphi)$, and take $I$ from Lemma 3. Colour each edge $ab$ of $I$ by $\chi(ab)=(\beta^j_{ab})_{j\ \rm live}\in\mathbb F_2^{k}$. For a 5-set $S\subseteq I$ and $a\in S$,
$$\varphi(1_S)-\varphi(e_a)=\sum_{j\ \rm live}c_j\nu_j\big((-1)^{e(\beta^j[S])}-1\big),$$
which vanishes when $\sigma_\chi(S)=0$. That is impossible since $\alpha\ne\beta$, so the colouring has no zero-sum 5-clique and $|I|\le\mathrm{ZS}(k)$. By Lemmas 3 and 4,
$$L/6^k-2k-3<(k+1)(2^{k+1}+3),\qquad\text{so}\qquad L<6^k(k+1)2^{k+3}=8(k+1)12^k$$
(using $2^{k+1}+6\le2^{k+3}$). If $k\le\frac14\log_2L-2$, then $L\ge2^{4k+8}=256\cdot16^k\ge8(k+1)12^k$, a contradiction. $\square$

**Remarks.**
1. Compared with R4, which inverts 5-uniform hypergraph Ramsey (iterated logarithm), this is one logarithm more than $\log\log$. The double exponential has two sources: the support step ($6^{-k}$ in the exponent) and the chase of Lemma 4.
2. *Subfamilies (PROVED, same proof).*
   - If every term's support contains the odd coset (all columns equal, no support step), then $m\le4^k\,\mathrm{ZS}(k)$. With Lemma 4 this gives $k\ge\log_2\log_2m-O(\log\log\log m)$.
   - If moreover every $\beta^j=0$ (diagonal $\mathbb Z_4$-phases on the odd coset or the cube), five coordinates with equal $(\lambda^j_a)_j$ give a contradiction (take $S$ = those five and $a\in S$). So $m\le4^{k+1}$ and $k\ge\log_4m-1$.
3. The theorem reads only weights $1$ and $5$. Weights $2,3,4$ are irrelevant to the growth of $\iota_5$; they enter only through the constant $\iota_4=2$.

### 1.5 Upper bounds (PROVED, S38946) and capped construction families

**Proposition 6 (S38946).** If $K_m$ has an $\mathbb F_2^q$-colouring $\chi$ with no zero-sum 5-clique, then
$$\varphi_\chi(x)=f_4(x)\cdot[\sigma_\chi(x)=0],\qquad\sigma_\chi(x)=\sum_{a<b,\ a,b\in x}\chi(ab),$$
agrees with $W_m$ on $B_5$ and $\chi(\varphi_\chi)\le2^{q+1}$. Hence $\iota_5(m)\le2^{q(m)+1}$, with $q(m)=\min\{q:\mathrm{ZS}(q)\ge m\}$.

*Proof.* $[\sigma=0]=2^{-q}\sum_{w\in\mathbb F_2^q}(-1)^{e(G_w[x])}$, where $G_w=\{ab:\langle w,\chi(ab)\rangle=1\}$. Each summand is a graph-state phase, a stabilizer function. $f_4$ has rank $2$ (R2), and pointwise products multiply ranks (§1.0). The values:
- units: $f_4=1$ and $\sigma=0$, so $1$;
- weights $0,2,3,4$: $f_4=0$;
- 5-sets: $f_4=1$ and $\sigma\ne0$, so $0$. $\square$

**What the known colourings give.**
- The end-homogeneous colouring of Lemma 4 gives $m=2^{q+1}+2$ and rank $2^{q+1}\approx m$: worse than $W_m$ itself.
- Random colourings need $2^q>\binom m5$, so the rank is $\approx m^5$.

So Proposition 6 beats $\lceil m/2\rceil$ only if $\mathrm{ZS}(q)>2^{q+2}$ for some $q$. It gives polylogarithmic imitators iff $\mathrm{ZS}(q)\ge2^{2^{cq}}$ (OPEN, S38948).

**Other natural families do not beat $\lceil m/2\rceil$ (SKETCH).**
1. *Hash products* $f_4(x)\prod_i\psi_i(M_ix)$, with $M_i$ the parity maps of coordinate merges $\pi_i:[m]\to[n_i]$ and $\psi_i$ imitators. This is a valid recursion: $\iota_5(m)\le2\prod_i\iota_5(n_i)$ whenever every 5-set is killed by some map. A 5-set survives $\pi_i$ iff its image multiset reduces mod 2 to one point. Two maps amount to a bipartite graph (rows, columns) with $m$ edges. A 5-edge set survives both maps iff it has exactly one odd-degree row and one odd-degree column; a path with 5 edges is such a set. Path-free bipartite graphs have $O(n)$ edges (Erdős–Gallai), so $m=O(n)$, and the recursion costs $2\iota_5(n)^2$ for $m=O(n)$: no gain. I did not settle $t\ge3$ maps.
2. *Block measures* $\sum_Tc_Tf_4^{(T)}\otimes|0\rangle_{T^c}$ (rank $2N$). These need $\sum_{T\ni a}c_T=1$ and $\sum_{T\supseteq S}c_T=0$ for 5-sets $S$. If every membership class has at least 3 points, then all pairwise class intersections have measure $0$, and the Gram identity $U^{\top}\mathrm{diag}(c)U=I$ on class indicators gives $\#\text{classes}\le N$, hence $m\le4N$. The flat-lattice (Möbius) choices reduce to blocks of size $\le4$.
3. *Cayley colourings* on all of $\mathbb F_2^n$, $\chi(ab)=g(a+b)$ (PROVED).
   - The 5-set $\{0,u,v,w,u+v+w\}$ has $\sigma=g(u)+g(v)+g(w)+g(u+v+w)$, because the pair sums $u+v$, $u+w$, $v+w$ each occur twice.
   - A colour class $X$ with $|X|\ge(2^n-1)2^{-q}$ has at least $|X|^4/2^n$ solutions of $x_1+x_2+x_3+x_4=0$ (energy), of which at most $3|X|^2$ are degenerate. Four distinct solutions give five distinct points and $\sigma=4g=0$.
   - So $n\le2q+2$, i.e. $m\le4^{q+1}$, and the rank $2^{q+1}\ge\sqrt m$.

4. *Product (lexicographic) colourings* (SKETCH). These are the colourings that make multicolour $R(K_5)$ exponential in the number of colours. Colour an edge of $[A]^L$ by (first differing level, base colour of the letter pair) and map colours to $\mathbb F_2^q$.
   - A 5-set is a trie, and only child-group pairs of odd sizes contribute.
   - The trie "root $(1,2,2)$, both pairs split at the same level with the same letter pair" has sum $2\varphi=0$.
   - Separating such parallel nodes needs prefix-dependent colours, i.e. about $\log m$ bits. So these colourings do not reach $\mathrm{ZS}(q)\ge2^{2^{cq}}$.

No construction of rank $o(m)$ is known to me. **The true order of $\iota_5(m)$ lies between $\frac14\log_2\log_2m$ and $\lceil m/2\rceil$ (OPEN, S38947).**

### 1.6 Dependence on r, fixed and growing (PROVED; rates OPEN)

| $r$ | $\iota_r(m)$ | source |
|---|---|---|
| $1,2$ | $1$ | Prop 1 ($o_m$) |
| $3,4$ | $2$ ($m\ge4$) | R2, R3 ($f_4$) |
| fixed $\ge5$ | $\iota_r(m)\ge\lceil r/2\rceil$, $\iota_r(m)>\frac14\log_2\log_2m-2$, $\iota_r(m)\le\lceil m/2\rceil$; unbounded in $m$ | Prop 1, Thm 5 |
| $r=r(m)$ | $\ge\lceil r/2\rceil$; so $\Theta(m)$ once $r\ge\epsilon m$ | R3 |
| $r\ge m$ | $\lceil m/2\rceil$ | S0030 |

**Readings.**
1. *Separating $W_m$ from all states of rank $\le k$.*
   - Reading weights $\le2k+1$ suffices for every $m\ge2k+1$, since $\iota_{2k+1}(m)\ge k+1$ by restriction to $2k+1$ units.
   - Reading weights $\le5$ suffices once $m\ge2^{2^{4k+8}}$ (Thm 5).
   - Reading weights $\le4$ never suffices for $k\ge2$, whatever $m$ ($f_4$).
   - Reading weights $\le2$ never suffices for $k\ge1$ ($o_m$).
2. *Weight 5 is the threshold* at which bounded rank stops imitating: $\iota_4=2$, while $\iota_5\to\infty$. Theorem 5 only needs the values at weights $1$ and $5$. By Lemma 3 this is the exact form of "symmetric stabilizer data see $|x|$ only mod 4": on a large coordinate set, a bounded-rank state differs between weight 1 and weight 5 only through edge parities of its quadratic forms.
3. The $r$-dependence beyond $\lceil r/2\rceil$ is not controlled. I found no upper bound below $\lceil m/2\rceil$ for any $5\le r<m$.

### 1.7 Tower version and CG (PROVED, S38942; SKETCH where marked)

**Products never violate CG$_r$ for $r\ge3$.** By Prop 2, (imitator)$\otimes$(optimal decomposition of $\Psi$) gives $\rho_r\le\iota_r(m)\chi(\Psi)$. For $r\ge3$ that is at least $2\chi(\Psi)$, and for $r\ge5$ at least $3\chi(\Psi)$, never below $(1+\delta)\chi(\Psi)$ when $\delta<1$. So an $O(1)$-rank imitator times an optimal $\Psi$-decomposition does **not** make CG false.

**CG$_{r_0}$ with $r_0\le2$ is false.** $\rho_2(m;\Psi)=\chi(\Psi)$ (Prop 2). At $j=1$, $\min\{(1+\delta)\lceil m/2\rceil,m^{2+\epsilon}\}>\lceil m/2\rceil$.

**CG$_{r_0}$ with $r_0\ge3$ is not vacuous.** It implies TG$'$ (S38647) and is implied by TG$_3$ (R1). TG$_3$ at $j=1$ is $\lambda(3)>\frac12$, which is open (referee 08 §1.2). The imitation rank enters only as a lower bound $\rho_r\ge\iota_r(m)$ (Prop 2), which is negligible in the window ($\chi(\Psi)\approx m^2\gg\log\log m$).

**Entangled imitators (SKETCH).** For fixed $\Psi$ and $r\ge5$, $\rho_r(m;\Psi)\ge\iota_r(m)\to\infty$. Lemma 3 does not lift to the tower, though. For a term $t$ on $C\cup R$ the analogue of the phase data is the twist $a\mapsto\tau_t(e_a)-\tau_t(0)\in\mathbb F_2^{R}$ (S38642). Pigeonholing it costs $2^{|R|}=2^{jm}$ colours, so the homogeneous set is empty at window sizes. I found no entangled family with $\rho_5(m;W_m^{\otimes j})<(1+\delta)\chi(W_m^{\otimes j})$. Such a family would refute CG$_5$, and with it TG$_3$, since CG$_5$ is implied by TG$_3$ (R1).

### 1.8 How many weights an argument must read

An argument whose maps factor through $\Pi_{B_r}$ proves its bound for $\rho_r$ (referee 08 §1.2). Applied to $\Psi=|0\rangle$ (Prop 2), it can prove a per-block factor of at most $\iota_r(m)$.

| weights read | best provable per-block factor | consequence |
|---|---|---|
| $\le2$ | $1$ | no growth at all; weight 3 is necessary |
| $\le4$ | $\le2$ | enough for TG$'$ ($1+\delta$); also proves growth under $f_4$, which follows from TG$_3$ (R2): a calibration |
| $\le5$ (fixed $r$) | $\le\iota_r(m)\in[\frac14\log_2\log_2m-2,\lceil m/2\rceil]$ | any constant factor allowed |
| $\le r(m)$ | $\le\iota_{r(m)}(m)$; the cap is $\ge\lceil r/2\rceil$ | if $\iota_r(m)=o(m)$ for fixed $r$ (open), per-block factors of order $m$ need $r\to\infty$ |

**Answer.**
- For TG$'$ the minimal weight range is $0..3$. Product imitators impose no further requirement: CG$_{r_0}$ is a viable target for every $r_0\ge3$, sandwiched as TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$.
- To see $W_m$ as opposed to a bounded-rank imitator an argument must read weight $5$ (weights $\le4$ are matched by $f_4$). Weight $5$ suffices for large $m$, but the proved separation covers only imitators of rank $\lesssim\frac14\log_2\log_2m$.
- So "uses the weight-5 vanishing" is a genuine W-specific input, but quantitatively it is invisible in the window unless $\iota_5(m)$ is polynomial (OPEN).

## 2 Obstruction

The line's decision question is settled. $\iota_5$ grows (rate $\ge\frac14\log_2\log_2m$, Thm 5), and CG$_{r_0}$ is viable for every $r_0\ge3$, independently of the imitation rank (Prop 2 with R1). What remains open is the **rate**.

**Question ZS (S38948).** Is $\mathrm{ZS}(k)\le2^{Ck}$ for an absolute $C$? Equivalently: does every $\mathbb F_2^k$-colouring of $E(K_N)$ with $N\ge2^{Ck}$ contain a 5-clique whose ten edge colours sum to $0$? Known: $2^{k+1}+2\le\mathrm{ZS}(k)<2^{(k+1)(2^{k+1}+3)}$, $\mathrm{ZS}(1)=6$, and Cayley colourings of $\mathbb F_2^n$ need $n\le2k+2$ (Lemma 4, §1.5).
- *Yes* would give:
  - rank $\ge c\log m$ for every imitator whose terms all contain the odd coset in their support (§1.4 Remark 2, $m\le4^k\mathrm{ZS}(k)$);
  - rank $\ge m^{c}$ for the graph-phase imitators of Prop 6.
- *No*, in the strong form $\mathrm{ZS}(k)\ge2^{2^{ck}}$, would give $\iota_5(m)\le(\log m)^{O(1)}$ by Prop 6.

**Question IR5 (S38947).** Order of $\iota_5(m)$: is $\iota_5(m)\ge m^{\epsilon}$ for some $\epsilon>0$, or $\iota_5(m)\le(\log m)^{O(1)}$, or neither? Known: $\frac14\log_2\log_2m-2<\iota_5(m)\le\lceil m/2\rceil$. The lower-bound loss sits in two places: the support step of Lemma 3 ($6^{-k}$) and Lemma 4.

**Restatement checks.**
1. *Not TG-type.* Both are statements about single states on $m$ qubits, or about edge colourings. Neither implies or follows from TG$'$, TG$_3$ or CG.
2. *Not a witness target* (wave-2 brief item 1): no decomposition of $\Psi$ appears.
3. *Bearing on the program.* By Prop 2 they bound only what weight-local arguments can prove per block (cap $\iota_r(m)$). CG's viability is settled without them. They matter only for an argument whose W-input is weight-5 structure of single terms: such an input is worth at most $\iota_5(m)$, which is proved only to be $\gtrsim\log\log m$.
4. *Calibrated.* For $k=1$, $\mathrm{ZS}(1)=6$ is exact. The subfamily $\beta\equiv0$ is settled ($k\ge\log_4m-1$).

## Hand-back

Line 09 (imitation rank), file `attacks/round59-bk-star/09-imitation-rank.md`. I cite referee 08's R1–R4 and do not re-prove them. No Bash, numerics or 2-adic depth; nothing NORM-BASED.

- **PROVED S38945:** $\iota_5(m)>\frac14\log_2\log_2m-2$ (reads only weights 1, 5), replacing R4's iterated-log rate. Ingredients: **S38943** mod-4 normal form (on $I$ with $\log|I|\ge\log m/6^k-2k-3$ each term is dead, or constant on units with $s(1_S)=\pm s(e_a)$ by an edge parity) and **S38944** zero-sum 5-cliques, $2^{k+1}+2\le\mathrm{ZS}(k)<2^{(k+1)(2^{k+1}+3)}$, $\mathrm{ZS}(1)=6$.
- **PROVED S38946:** zero-sum-free colourings give imitators of rank $2^{q+1}$; Cayley colourings force rank $\ge\sqrt m$. Hash, block and product families give no gain (SKETCH). No imitator of rank $o(m)$ is known.
- **PROVED S38942:** $\max\{\chi(\Psi),\iota_r,\chi(W_r\otimes\Psi)\}\le\rho_r\le\iota_r\chi(\Psi)$, so $\rho_2=\chi(\Psi)$ and $\rho_4\le2\chi(\Psi)$. **S38941:** $\iota$ is monotone and subadditive, $\iota_{1,2}=1$, $\iota_r\ge\lceil\min(r,m)/2\rceil$.
- **CG:** viable for every $r_0\ge3$ (TG$_3\Rightarrow$CG$_{r_0}\Rightarrow$TG$'$), false for $r_0\le2$. An $O(1)$-rank imitator times an optimal $\Psi$-decomposition costs at least $2\chi(\Psi)$, so it neither refutes CG nor makes it vacuous. The imitation rank only caps the per-block factor a weight-$\le r$ argument can prove: $1$ for $r\le2$, $2$ for $r\le4$, $\iota_r(m)$ beyond.
- **Weights:** weight 3 is needed for any growth. Weight 5 is needed to separate $W_m$ from bounded-rank imitators ($f_4$ matches weights $\le4$); it suffices for rank $\le k$ once $m\ge2^{2^{4k+8}}$, and weights $\le2k+1$ suffice for every $m$. So the weight-5 input is genuine but proved only at the $\log\log m$ scale.
- **OPEN:** S38947, the order of $\iota_5(m)$ in $[\frac14\log\log m,\lceil m/2\rceil]$; S38948, whether ZS is single or double exponential (double would give polylog imitators).

Cards in `attacks/round59-bk-star/cards-09/`:
- `S38940-imitation-rank-iota-r-m-least-stabilizer-rank-of-a-state-agreeing-with-W-m-on-all-weights-at-most-r.md`
- `S38941-imitation-rank-is-monotone-and-subadditive-equals-1-for-r-at-most-2-and-ceil-m-over-2-for-m-at-most-r.md`
- `S38942-relaxed-rank-sandwich-max-of-chi-Psi-iota-r-and-chi-W-r-tensor-Psi-at-most-rho-r-at-most-iota-r-times-chi-Psi.md`
- `S38943-mod-4-normal-form-k-stabilizer-states-are-dead-or-live-with-edge-parity-on-a-coordinate-set-of-log-size-L-over-6-to-the-k.md`
- `S38944-zero-sum-5-cliques-2-to-the-k-plus-1-plus-2-at-most-ZS-k-below-2-to-the-k-plus-1-times-2-to-the-k-plus-1-plus-3.md`
- `S38945-iota-5-m-exceeds-a-quarter-of-log-log-m-minus-2.md`
- `S38946-zero-sum-free-edge-colourings-give-W-imitators-of-rank-2-to-the-q-plus-1-and-Cayley-colourings-are-capped-at-rank-sqrt-m.md`
- `S38947-Q-order-of-the-imitation-rank-iota-5-m-polynomial-or-polylogarithmic.md`
- `S38948-Q-zero-sum-Ramsey-for-5-cliques-over-F-2-to-the-k-is-ZS-k-single-exponential.md`

Ids S38949–S38979 are unused.
