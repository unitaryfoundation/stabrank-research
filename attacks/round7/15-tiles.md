# R15 — graph tiles: is $c^\ast=0$?

**Question.** $c^\ast=\lim_n\chi(D^n_2)/n^2=\inf_G\chi(\Psi_G)/(2\lvert E(G)\rvert)$: zero or positive?
Equivalently $\mathrm{eff}(G)=\lvert E(G)\rvert/\chi(\Psi_G)$ bounded or not; equivalently
$\gamma(m,m)=\chi(W_m\otimes W_m)=o(m^2)$?

## Summary (kept updated)

**Main new results.**
1. **$c^\ast_3\le1/12$ (Proved, §4, Theorem T3)** — a new $3$-uniform tile of efficiency $12$:
   $D^7_3$ plus one pendant triple on a fresh $8$th vertex, $\chi=3$ exactly. Improves $35/3$.
   Likewise **$\chi(D^8_4)=3$ exactly (Proved, T4)**, giving $\mathrm{eff}_4=70/3$ and $c^\ast_4\le3/70$.
2. **Proposition T1 (Proved)**: the hypergraph-tile calculus. $c^\ast_k=\lim\chi(D^n_k)/\binom nk
   =1/\sup_H\mathrm{eff}_k(H)$ via Keevash designs; so $c^\ast_k=0\iff\mathrm{eff}_k$ unbounded.
3. **Lemma A' (Proved)**: a flat contained in the layer $W_k$ has dimension $\le k$, and the extremal
   ones are exactly the boxes $\prod_{i\le k}\{a_i,b_i\}$ ($=W_2^{\otimes k}$). So $M_k(1)=2^k$.
   This generalises R5/R7's "largest flat in $E(K_{a,b})$ is a $2\times2$ block".
4. **Proposition S1 (Proved)**: for $k=2$ the *whole* rank-2 sieve family on $A=V_{\rm even}(p)$ is
   indexed by a graph $H$ on $[p]$ and a bit: $Q(x)=c_0(1+\lvert x\rvert/2)+e_H(\mathrm{supp}\,x)$,
   $T\cap W_2=E(H)$. Its bilinear form is the adjacency matrix $A_H$, whence
   **$\lvert T\rvert\ge3\cdot2^{p-4}$ for every non-flat sieve (Cor. S3)** — the exponential junk
   growth that caps the $k=2$ ladder at $p=6$.
5. **Theorem C (Proved)**: in any sieve+merge decomposition each merge term contributes a *rank-$2$
   tile* of fresh edges, hence at most $M_2=10$ of them: $\mathrm{eff}\le(\lvert E_1\rvert+10k)/(2+k)$.
6. **Exhaustive (computational, Proved for the family)**: no rank-$3$ sieve+merge tile on
   $A=V_{\rm even}(7)$ with junk $\le14$ reaches $\lvert E\rvert\ge17$; the record $16/3$ stands.

7. **Proposition T2 (Proved)**: $\mathrm{eff}_{k_1+k_2}\ge\mathrm{eff}_{k_1}\mathrm{eff}_{k_2}$
   (tensor of tiles), so $c^\ast_{k_1+k_2}\le c^\ast_{k_1}c^\ast_{k_2}$ and, from T1's $c^\ast_2\le3/16$,
   $c^\ast_4\le9/256$, $c^\ast_5\le1/64$, $c^\ast_6\le27/4096$ (all new, §7).
8. **Lemma L / Corollary L1 (Proved)**: links and deletions do not increase $\chi$, so
   $\chi(D^n_k)\ge\max\{\chi(D^{n-1}_{k-1}),\chi(D^{n-1}_k)\}$; in particular
   $\chi(D^8_3)\ge\chi(D^7_2)$ — **the $k=3$ and $k=2$ questions are the same question** (§9).
9. **Tooling (Verified, affects round 6)**: `bip_pursuit.greedy_stab` does *not* certify its terms
   (`complex64` in the Pauli table); it reported a bogus exact rank-$4$ decomposition of $D^8_3$.
   `scripts/r15_stabpursuit.py` is a certified replacement (§6).

**The decisive open number.** $M_k(r)=\max\{\lvert E\rvert:E\subseteq W_k,\chi(\mathbf 1_E)\le r\}$ reads
$M_2=4,10,16$ and $M_3=8,20,36$. $M_3$ has second difference $4$ ($2r^2+6r$, i.e.
$\mathrm{eff}_3=2r+6\to\infty$, $c^\ast_3=0$, Conjecture H refuted), $M_2$ has second difference $0$
(bounded). **$\chi(D^8_3)$ decides it**: $=4$ gives $\mathrm{eff}_3\ge14$; $\ge5$ breaks the pattern.
See §8. **Current reading: $\chi(D^8_3)\ge5$ is likely** (two certified restarts stall at the same
rational residual $385/118$, and $\chi(D^8_3)\ge\chi(D^7_2)$ with round 6's $\chi(D^7_2)=5$), so
$\mathrm{eff}_3\le11.2$ there, **T3's $12$ stands, and the evidence is for $c^\ast_3>0$ — i.e. the
$k=3$ layer does NOT kill R21's cubic transfer.**

## 0. Standing facts (rounds 4–6, not re-proved)

- $c^\ast=\inf_G\chi(\Psi_G)/(2\lvert E\rvert)=1/(2\sup_G\mathrm{eff}(G))$; $M(r):=\max\{\lvert E\rvert:E\subseteq W_2,\ \chi(\mathbf 1_E)\le r\}$ is superadditive, so $\sup_G\mathrm{eff}=\lim M(r)/r$ and $c^\ast=0\iff M(r)/r\to\infty$.
- $M(1)=4$, $M(2)=10$ ($K_5$, exhaustive $\le9$ vertices, R5 Result R2a), $M(3)\ge16$ (record tile T1 $=K_6+$pendant).
- Lemma M (R5, Proved): sieve$+$merge rank-3 family; $\lvert E\rvert=\lvert E_1\rvert+\lvert S\rvert-\lvert J\rvert$.
- Prop. P2 (R11, Proved): joint invariance subspace $W$ of any decomposition obeys $r\ge2^{\dim W}/\lfloor(\dim W+2)^2/4\rfloor$.
- $\gamma(2,2)=1,\gamma(3,3)=3,\gamma(3,4)=4,\gamma(4,4)=4$; $\gamma\le\lceil a/2\rceil\lceil b/2\rceil$,
  $\gamma(a,b)\ge\lfloor\frac{a-1}2\rfloor+\lfloor\frac{b-1}2\rfloor+1$.

## 1. The hypergraph-tile calculus (all $k$ at once)

For a $k$-uniform hypergraph $H$ on $[v]$ put $\Psi_H=\sum_{e\in E(H)}\delta_{\mathbf 1_e}\in\mathbb C^{\mathbb F_2^v}$,
so $D^n_k=\Psi_{K^{(k)}_n}$, and $\mathrm{eff}_k(H)=\lvert E(H)\rvert/\chi(\Psi_H)$.
Write $W_k=\{x\in\mathbb F_2^v:\lvert x\rvert=k\}$; a tile is a set $E\subseteq W_k$ and $\Psi_H=\mathbf 1_E$.

**Proposition T1 (Proved).** $c^\ast_k:=\lim_n\chi(D^n_k)/\binom nk$ exists and
$$c^\ast_k=\frac1{\sup_H\mathrm{eff}_k(H)},\qquad\text{in particular }c^\ast_k=0\iff\sup_H\mathrm{eff}_k(H)=\infty .$$
*Proof.* ($\le$) Keevash's existence theorem for $H$-designs (equivalently, for $k=2$, Wilson's
theorem) gives, for every fixed $k$-uniform $H$ and all large $n$ in the right residue classes, a
partition of $E(K^{(k)}_n)$ into $(1-o(1))\binom nk/\lvert E(H)\rvert$ edge-disjoint copies of $H$
together with $o(\binom nk)$ leftover edges; $\chi$ is subadditive and $\chi(\delta_x)=1$, and
$\chi(\Psi_{H'})=\chi(\Psi_H)$ for every copy $H'$ (relabelling qubits is Clifford, and padding with
$\ket0$'s changes nothing). Hence $\limsup\chi(D^n_k)/\binom nk\le\chi(\Psi_H)/\lvert E(H)\rvert$.
($\ge$) Taking $H=K^{(k)}_n$ itself shows the infimum over $H$ of $\chi/\lvert E\rvert$ is
$\le\liminf\chi(D^n_k)/\binom nk$. Existence of the limit follows because the two bounds squeeze.
$\square$

So $k=2$ is the graph case with $c^\ast=\lim\chi(D^n_2)/n^2=c^\ast_2/2$.
**Consequence of R21's Corollary E.1:** if $\sup_H\mathrm{eff}_3(H)=\infty$ then
$\chi(D^n_3)=o(n^3)$ and the cubic transfer to $\ket T^{\otimes m}$ is dead.

### Table of records

| $k$ | tile | $\lvert E\rvert$ | $\chi$ | $\mathrm{eff}_k$ | $c^\ast_k\le$ | status |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $K_5$ (mod-4 sieve) | $10$ | $2$ | $5$ | $1/5$ | R5, Proved |
| $2$ | $K_6+$pendant (T1) | $16$ | $3$ | $16/3$ | $3/16$ | R5, Proved |
| $3$ | $K^{(3)}_6=D^6_3$ | $20$ | $2$ | $10$ | $1/10$ | R5, Proved |
| $3$ | $D^7_3$ | $35$ | $3$ | $35/3$ | $3/35$ | R5, Proved |
| $3$ | **$D^7_3+$pendant triple (T3)** | $36$ | $3$ | $\mathbf{12}$ | $\mathbf{1/12}$ | **new, §4, Proved** |
| $4$ | $K^{(4)}_{2,2,2,2}$ (a $4$-flat) | $16$ | $1$ | $16$ | $1/16$ | §4, Proved |
| $4$ | $D^7_4$ | $35$ | $3$ | $35/3$ | $3/35$ | §4, Proved |
| $4$ | **$D^8_4$ (T4)** | $70$ | $3$ | $\mathbf{70/3}$ | $\mathbf{3/70}$ | **new, §4, Proved** |

## 2. The sieve, reparametrised: sieves on $V_{\rm even}(p)$ are graphs (Proved)

Let $A=V_{\rm even}(p)\subseteq\mathbb F_2^p$ (dimension $p-1$), the affine hull of $E(K_p)\subseteq W_2$.

**Proposition S1 (Proved).** The restriction map {quadratics on $A$} $\to$ {functions on $\{0\}\cup(A\cap W_2)$}
is a bijection, and in closed form every quadratic on $A$ is
$$Q(x)=c_0\Big(1+\tfrac{\lvert x\rvert}2\Big)+e_H(\mathrm{supp}\,x)\pmod 2,$$
where $c_0=Q(0)\in\mathbb F_2$, $H$ is an arbitrary graph on $[p]$ and $e_H(S)=\#\{\text{edges of }H\text{ inside }S\}$.
Consequently, for $T=\{Q=1\}$,
$$T\cap W_2=E(H)\quad\text{(for either }c_0\text{)},\qquad
J:=T\setminus W_2=\{S:\lvert S\rvert\text{ even},\ \lvert S\rvert\neq2,\ e_H(S)\equiv1+c_0(1+\tfrac{\lvert S\rvert}2)\}.$$
*Proof.* $\dim\{$quadratics on $\mathbb F_2^{p-1}\}=1+(p-1)+\binom{p-1}2=1+\binom p2=1+\lvert\{0\}\cup(A\cap W_2)\rvert$,
so it suffices to show injectivity, i.e. that a quadratic vanishing on $\{0\}\cup(A\cap W_2)$ vanishes.
In the coordinates $u_i=e_i+e_p$ ($i<p$), $A\cap W_2$ is $\{\lvert y\rvert\in\{1,2\}\}$ and
$Q(0)=c_0$, $Q(e_i)=c_0+c_i$, $Q(e_i+e_j)=c_0+c_i+c_j+c_{ij}$ determine $c_0,c_i,c_{ij}$ triangularly.
For the formula, expanding $Q(y)$ at $\lvert y\rvert=w$ gives
$Q(y)=c_0(1+w+\binom w2)+w\sigma_1(y)+\sigma_2(y)$ with $\sigma_1=\sum_{i\in y}Q(e_i)$,
$\sigma_2=\sum_{i<j\in y}Q(e_ie_j)$; translating back to $x$ (where $\mathrm{supp}\,x=y$ for $w$ even and
$y\cup\{p\}$ for $w$ odd) merges $w\sigma_1+\sigma_2$ into $e_H(\mathrm{supp}\,x)$ with
$H=\{ij:Q(e_i+e_j)=1\}$, and $1+w+\binom w2\equiv 1+\lvert x\rvert/2$ in both parities. $\square$

**Corollary S2 (Proved; uniqueness of the mod-4 sieve).** The only quadratic on $V_{\rm even}(p)$ that
equals $1$ on **every** weight-$2$ point is $H=K_p$, $c_0=0$, i.e. $Q=\binom{\lvert x\rvert}2$, the mod-$4$
sieve, with $T=\{\lvert x\rvert\equiv2\bmod 4\}$ and junk $\sum_{j\ge1}\binom p{4j+2}$
($0,1,7,28,84,211$ for $p=5,\dots,10$).

**Corollary S3 (Proved).** The bilinear form of $Q$ is the adjacency matrix $A_H$ over $\mathbb F_2$;
hence, with $2h=\mathrm{rank}_{\mathbb F_2}(A_H\!\restriction_{V_{\rm even}(p)})$,
$$\lvert T\rvert\in\{0,2^{p-1}\}\cup\{2^{p-2}\}\cup\{2^{p-2}\pm2^{p-2-h}\},\qquad
\text{so }T\neq\emptyset,A\ \Longrightarrow\ \lvert T\rvert\ge2^{p-3},$$
with equality iff $T$ is a flat (then $\chi(\mathbf 1_T)=1$). **Non-flat sieves therefore obey
$\lvert T\rvert\ge3\cdot2^{p-4}$, so the junk obeys $\lvert J\rvert\ge3\cdot2^{p-4}-\binom p2$:**
$\ge3$ at $p=7$, $\ge20$ at $p=8$, $\ge60$ at $p=9$, $\ge147$ at $p=10$, $\ge329$ at $p=11$.

## 3. Two hard structural lemmas

**Lemma A (Proved).** A flat $S\subseteq\mathbb F_2^v$ with $S\subseteq W_2$ has $\dim S\le2$; the
$2$-flats inside $W_2$ are exactly the $4$-cycles.
*Proof.* Four distinct weight-$2$ points sum to $0$ iff, as a multigraph, every degree is even, i.e.
iff they form a $4$-cycle; so every $2$-subflat of $S$ is a $4$-cycle. Suppose $\dim S\ge3$ and fix a
$2$-subflat $\{12,24,43,31\}$ and $e\in S$ outside it. From $e+f=12+24=14$ ($f=12+24+e\in S$) the pair
$e,f$ shares a vertex $w$ with $\{e,f\}=\{1w,4w\}$; from $e+g=12+43=1234$ the pair $e,g$ is a perfect
matching of $\{1,2,3,4\}$. Combining forces $e=14$; but then $12+31+e=1234\notin W_2$, contradiction. $\square$

**Lemma B (Proved).** Let $S$ be a flat and $J\subseteq S$ with $S\setminus J\subseteq W_2$. Then $J$
meets every $3$-subflat of $S$, hence $\lvert J\rvert\ge2^{\dim S-3}$ (partition $S$ into parallel
$3$-flats). Together with the RM$(2,\dim S)$ minimum weight, $\lvert J\rvert\ge2^{\dim S-2}$ when
$\mathbf 1_J$ has degree $\le2$ on $S$.

**Theorem C (Proved; the merge terms are rank-$2$ tiles).** In the generalised Lemma-M family
$$\mathbf 1_E=\tfrac12\mathbf 1_A-\tfrac12(-1)^Q\mathbf 1_A+\sum_{i=1}^k\big(\mathbf 1_{S_i\setminus J_i}-\mathbf 1_{J_i}\big),
\qquad \chi(\mathbf 1_E)\le2+k,$$
each fresh part $F_i:=S_i\setminus J_i\subseteq W_2$ satisfies
$\mathbf 1_{F_i}=\tfrac12(\mathbf 1_{S_i}+\sigma_i)$ with $\sigma_i$ the $i$-th merge term, so
$\chi(\mathbf 1_{F_i})\le2$ **with common support $S_i$**. By R5's Result R2a (exhaustive over all
flats on $\le9$ vertices) $\lvert F_i\rvert\le10$, with equality only for $F_i\cong K_5$. Hence
$$\lvert E\rvert\le\lvert E_1\rvert+10k,\qquad
\mathrm{eff}\le\frac{\lvert E_1\rvert+10k}{2+k}\le\max\Big(10,\ \frac{\lvert E_1\rvert+10k_{\min}}{2+k_{\min}}\Big).$$
*(The bound $\lvert F_i\rvert\le10$ is unconditional as long as $\dim S_i\le7$, which is what
$\lvert J_i\rvert\le2^{\dim S_i}$ and $\lvert F_i\rvert\le\binom{\dim S_i+1}2$ force in every case met below.)*

**Corollary C1 (Proved).** The whole sieve$+$merge paradigm caps at $\mathrm{eff}\le10$ unless
$\lvert E_1\rvert>20$, i.e. unless the sieve alone already has more than $20$ edges. Combined with
Corollary S3 this is a genuine finiteness statement: $\lvert E_1\rvert\le\binom p2$ and
$\lvert J\rvert\ge3\cdot2^{p-4}-\binom p2$ grows like $2^p$, while each merge term removes at most
$\lvert S_i\rvert\le\lvert J_i\rvert+10$ junk points.

## 4. The $k$-uniform sieve ladder: new records for $k=3,4$

**Lemma A' (Proved; flats inside a layer).** A flat $S\subseteq W_k\subseteq\mathbb F_2^v$ has
$\dim S\le k$, and $\dim S=k$ is attained exactly by the "boxes"
$S=\{a_1,b_1\}\times\cdots\times\{a_k,b_k\}$, i.e. $\Psi_S=\Psi_{K^{(k)}_{2,\dots,2}}=W_2^{\otimes k}$.
*Proof.* Let $b\in S$ and $U$ the direction space. For $u\in U$, $\lvert b+u\rvert=\lvert b\rvert=k$
forces $\lvert u\cap b\rvert=\lvert u\setminus b\rvert=\lvert u\rvert/2$. So the linear map
$\phi:U\to\mathbb F_2^{b}\cong\mathbb F_2^k$, $u\mapsto u\cap b$, has kernel $\{u:\lvert u\rvert=0\}=0$:
$\phi$ is injective and $\dim U\le k$. If $\dim U=k$ then $\phi$ is onto, so $U$ has a basis
$u_i=\{i,a_i\}$ with $a_i\notin b$ distinct (distinctness because $\lvert u_i+u_j\rvert=4$), and
$b+U$ is the box $\prod_i\{i,a_i\}$. $\square$
This generalises R5's "largest flat inside the edge set is a $2\times2$ block" ($k=2$) and gives
$$M_k(1)=2^k,\qquad \mathrm{eff}_k\ge2^k\ \text{at rank }1 .$$

**The mod-4 sieve ladder (Proved).** On the parity flat $A_p=\{x\in\mathbb F_2^p:\lvert x\rvert\equiv k\ (2)\}$
(dimension $p-1$) the quadratic $\binom{\lvert x\rvert}2$ splits the weights mod $4$, so
$$\mathbf 1_{\{\lvert x\rvert\equiv k\ (4)\}}=\tfrac12\big(\mathbf 1_{A_p}\pm(-1)^{\binom{\lvert x\rvert}2}\mathbf 1_{A_p}\big),
\qquad \chi\le2 .$$
Its support is the union of the layers $k,k+4,k+8,\dots$ of $\mathbb F_2^p$ (and $k-4,\dots$ if $k\ge4$).
Hence, and this is the whole ladder,
$$\chi(D^p_k)\ \le\ 2+\sum_{j\neq0}\chi\big(D^p_{k+4j}\big).$$

| $k$ | best $p$ | $T=\{\lvert x\rvert\equiv k\ (4)\}$ | junk | $\chi$ | $\lvert E\rvert$ | $\mathrm{eff}_k$ |
| --- | --- | --- | --- | --- | --- | --- |
| $2$ | $5$ | $W_2$ | $\emptyset$ | $2$ | $10$ | $5$ |
| $2$ | $6$ | $W_2\cup\{1^6\}$ | $1$ pt | $3$ | $15$ ($16$ with pendant) | $\mathbf{16/3}$ |
| $3$ | $6$ | $W_3$ | $\emptyset$ | $2$ | $20$ | $10$ |
| $3$ | $7$ | $W_3\cup\{1^7\}$ | $1$ pt | $3$ | $35$ ($36$ with pendant) | $\mathbf{12}$ |
| $4$ | $7$ | $\{0\}\cup W_4$ | $1$ pt | $3$ | $35$ | $35/3$ |
| $4$ | $8$ | $\{0\}\cup W_4\cup\{1^8\}$ | $2$ pts (a $1$-flat) | $3$ | $70$ | $\mathbf{70/3}$ |
| $5$ | $8$ | $W_1\cup W_5$ | $8$ pts $=W_8$ state | $6$ | $56$ | $28/3$ |
| $5$ | $9$ | $W_1\cup W_5\cup W_9$ | $10$ pts | $\le8$ | $126$ | $\ge63/4$ |

**Theorem T3 (Proved; new record for $k=3$).** Let $A=\{x\in\mathbb F_2^7:\lvert x\rvert\text{ odd}\}$,
$T=\{x\in A:\lvert x\rvert\equiv3\bmod4\}=W_3\cup\{1^7\}$, and let $f=\{1,2,8\}$ be a triple using a
fresh $8$-th vertex. Then, on $8$ qubits,
$$\mathbf 1_{E(K^{(3)}_7)\cup\{f\}}=\tfrac12\mathbf 1_A-\tfrac12(-1)^{\binom{\lvert x\rvert}2}\mathbf 1_A
+\big(\delta_f-\delta_{1^7}\big),$$
all three terms stabilizer states ($\{1^7,f\}$ is a $1$-flat), so $\chi\le3$; and restricting to
$\{x_8=0\}$ gives $D^7_3$, whose rank is $3$ (R5), so $\chi=3$ exactly. Hence
$$\mathrm{eff}_3=36/3=12,\qquad c^\ast_3\le1/12 .$$
(Bonus $3$ is impossible here: $f_1+f_2+f_3=1^7$ with $f_i\in W_3$ forces some $f_i\subseteq[7]$, which
is already in $T$.)

**Theorem T4 (Proved; $k=4$).** $\chi(D^8_4)=3$: $T=\{\lvert x\rvert\equiv0\bmod4\}\cap V_{\rm even}(8)
=\{0\}\cup W_4\cup\{1^8\}$ has $\chi(\mathbf 1_T)\le2$, and $\{0,1^8\}$ is a $1$-flat so
$\mathbf 1_T-\delta_0-\delta_{1^8}$ costs one more term; $\chi\ge\lceil(n-k+1)/2\rceil=3$.
Hence $\mathrm{eff}_4\ge70/3$ and $c^\ast_4\le3/70$. No pendant is available ($S\supseteq\{0,1^8\}$
with an extra $W_4$ point forces that point into $[8]$, i.e. into $E_1$).

### **The decisive pattern.** Let $M_k(r)=\max\{\lvert E\rvert:E\subseteq W_k,\ \chi(\mathbf 1_E)\le r\}$
($M_k$ is superadditive, so $\sup_r M_k(r)/r=\lim_r M_k(r)/r=1/c^\ast_k$).

| $r$ | $M_2(r)$ | $M_2(r)/r$ | $M_3(r)$ | $M_3(r)/r$ | $M_4(r)$ | $M_4(r)/r$ |
| --- | --- | --- | --- | --- | --- | --- |
| $1$ | $4$ | $4$ | $8$ | $8$ | $16$ | $16$ |
| $2$ | $10$ | $5$ | $20$ | $10$ | $\ge35$? | $\ge17.5$? |
| $3$ | $\ge16$ | $\ge16/3$ | $\ge36$ | $\ge12$ | $\ge70$ | $\ge70/3$ |
| $4$ | $\ge22$? | ? | $\ge56$ **iff $\chi(D^8_3)=4$** | $\ge14$ | ? | ? |

$M_2$ so far reads $4,10,16$ — arithmetic with difference $6$, i.e. $\mathrm{eff}_2\to6$ if it
continues, so **bounded**. $M_3$ so far reads $8,20,36$ — second difference $4$, i.e. $2r^2+6r$, i.e.
$\mathrm{eff}_3=2r+6\to\infty$ and $c^\ast_3=0$ if it continues. **The single decisive data point is
$\chi(D^8_3)$** (round 6 knows only $3\le\chi(D^8_3)\le6$): $\chi(D^8_3)=4$ gives
$\mathrm{eff}_3\ge56/4=14>12$ and continues the quadratic pattern, $\chi(D^8_3)\ge5$ breaks it.

## 5. Classification of rank-$2$ tiles in the layer $W_k$ (Proved, no vertex bound)

Let $E\subseteq W_k$ with $\mathbf 1_E=c_1s_1+c_2s_2$, $c_i\neq0$, **common support** a flat $A$ of
dimension $d$. Then $\mathbf 1_E=\tfrac12(\mathbf 1_A\pm(-1)^Q\mathbf 1_A)$ for a quadratic $Q$ on $A$,
so $E$ is a level set of $Q$. Let $R\le\vec A$ be the radical of the polar form of $Q$,
$\rho=\dim R$, $d=\rho+2h$. Then $Q$ descends to a nondegenerate form on $\mathbb F_2^{2h}$, so

$$E=\bigsqcup_{j=1}^N(b_j+R),\qquad N=2^{2h-1}\pm2^{h-1},\qquad \lvert E\rvert=N2^\rho .$$

Each $b_j+R$ is a flat inside $W_k$, so **$\rho\le k$ by Lemma A'**; and the affine hull of $E$ has
dimension $\le d$, so $\lvert E\rvert\le\binom{d+1}k$ (a $k$-uniform hypergraph with affine hull of
dimension $d$ lives on $\le d+1$ vertices).

**Lemma D (Proved).** If $\rho=k$ then $N=1$ (so $E$ is a single flat and $\chi=1$).
*Proof.* By Lemma A', $b_1+R$ is a box $\prod_{i\le k}\{a_i,b_i\}$ with direction basis
$u_i=\{a_i,b_i\}$. Any other base $b'$ needs $\lvert b'\cap u_i\rvert=\lvert u_i\rvert/2=1$ for all
$i$, i.e. $b'$ is a transversal of the $k$ disjoint pairs; since $\lvert b'\rvert=k$, $b'$ is exactly
such a transversal, i.e. $b'\in b_1+R$. $\square$

**Theorem E ($k=2$: $M_2(2)=10$, unconditionally).** A common-support rank-$2$ graph tile has
$\lvert E\rvert\le10$, with equality only for $K_5$.
*Proof.* $\rho\le2$; $\rho=2$ gives $N=1$ (Lemma D), a $4$-cycle, $\lvert E\rvert=4$.
$\rho=1$: $R=\{0,u\}$ with $b,b+u\in W_2$, so either $\lvert u\rvert=2$ — then $b=\{x,c\}$,
$b+u=\{y,c\}$ for $u=\{x,y\}$, i.e. $E=K_{2,N}$, whose affine hull has dimension $N$, forcing
$N=d=1+2h$; against $N=2^{2h-1}\pm2^{h-1}$ this leaves only $h=1$, $N=3$, $\lvert E\rvert=6$ — or
$\lvert u\rvert=4$, when $b\subseteq u$ and $b+u=u\setminus b$, so $N\le3$ and $\lvert E\rvert\le6$
(the case $N=3$ is $E=K_4$, $d=3$).
$\rho=0$: $\lvert E\rvert=N=2^{2h-1}\pm2^{h-1}\le\binom{2h+1}2$, which holds only for $h\le2$, giving
$\lvert E\rvert\le10$; $\lvert E\rvert=10$ forces $d=4$ and $10$ edges on $\le5$ vertices, i.e. $K_5$. $\square$
*(This upgrades R5's Result R2a, which was exhaustive only up to $9$ vertices, to a theorem on any
number of vertices — and it is exactly the input to Theorem C.)*

**Theorem F ($k=3$).** A common-support rank-$2$ $3$-uniform tile has $\lvert E\rvert\le28$, and
$\lvert E\rvert\in\{20,24,28,56\}$ are the only values above $16$; $56$ requires $\chi(D^8_3)=2$ and is
refuted by R5. The candidate $\lvert E\rvert=28$ ($\rho=0$, $h=3$, $d=6$: $28$ triples of $[7]$ forming
a quadratic level set inside $V_{\rm odd}(7)$, i.e. avoiding all $7$ singletons, all $21$ weight-$5$
points and $1^7$) would give $\mathrm{eff}_3=14$ **at rank $2$** and $c^\ast_3\le1/14$.
*Proof.* Enumerate $(\rho,h)$ against $N2^\rho\le\binom{\rho+2h+1}3$: $\rho=3\Rightarrow N=1$;
$\rho=2\Rightarrow h\le2$, $\lvert E\rvert\le24$; $\rho=1\Rightarrow h\le3$, $\lvert E\rvert\in\{12,20,56,72\}$
with $72>\binom83$; $\rho=0\Rightarrow h\le3$, $\lvert E\rvert\in\{6,10,28,36\}$ with $36>\binom73=35$. $\square$

## 6. A tooling defect in `bip_pursuit` (Verified, affects round 6)

`scripts/bip_pursuit.py`'s `greedy_stab` is documented as producing certified stabilizer states
("that criterion IS the stabilizer test, so every term produced is certified"). **It does not.**
`bip_pursuit.pauli_table` casts to `complex64` before the Walsh--Hadamard transform, so a Pauli with
$\lvert\langle P\rangle\rvert=1$ is read as $1-10^{-5}$, fails the test `A < 1 - 1e-7`, and the loop
spends all $n+2$ of its iterations re-projecting onto an already-stabilised Pauli; it then falls off
the end of the loop and **returns the non-stabilizer vector anyway**, which `run()` uses.

Demonstration (`scripts/r15_verify.py`, `logs/r15_d83_verify.log`, `logs/r15_d83_r4.log`):
`bip_pursuit` reported an exact rank-$4$ decomposition of $D^8_3$ (residual$^2=9\cdot10^{-28}$);
three of the four terms have non-constant modulus on their support and up to $32766$ Paulis with
$10^{-6}<\lvert\langle P\rangle\rvert<1-10^{-6}$. **Every `bip_pursuit` "FOUND"/residual-$0$ result
from round 6 must be re-verified**; the calibration runs that reproduce previously *known* identities
are of course still fine. `scripts/r15_stabpursuit.py` is a drop-in replacement: `complex128`,
tolerance $10^{-9}$, the loop runs until certified and returns `None` otherwise, and
`dicke_common.is_stabilizer` re-checks every term before it is reported.

**Theorem F1 (Proved; the $\mathrm{eff}_3=14$ rank-$2$ candidate is refuted).** No quadratic on
$A=V_{\rm odd}(7)$ has a nonempty level set contained in $W_3$. *Proof.* In the coordinates
$u_i=e_i+e_7$ ($i\le6$), $A\cap W_3=\{\lvert y\rvert\in\{2,3\}\}$ and $A\cap W_1=\{\lvert y\rvert\in\{0,1\}\}$,
$A\cap W_5=\{\lvert y\rvert\in\{4,5\}\}$, $A\cap W_7=\{\lvert y\rvert=6\}$. So $T\subseteq W_3$ forces
$Q=0$ on $\lvert y\rvert\in\{0,1\}$, i.e. $c_0=0$ and all $c_i=0$, hence $Q(y)=e_G(y)$ for a graph $G$
on $[6]$; and $Q=0$ on every $\lvert y\rvert=4$, i.e. $e_G(S)\equiv0$ for all $4$-sets $S$. Comparing
two $4$-sets sharing a $3$-set gives $\deg_T(a)\equiv e_G(T)$ for every $3$-set $T$ and every
$a\notin T$, and $Q=0$ at $\lvert y\rvert=5,6$ forces all degrees and $\lvert E(G)\rvert$ even; then
$e_G(S)=\lvert E\rvert-\deg(a)-\deg(b)+[ab\in G]\equiv[ab\in G]$ for the complementary pair
$\{a,b\}=[6]\setminus S$, so $G$ has no edge and $Q\equiv0$. $\square$
Since the affine hull of $28$ (or $24$) triples on $\le7$ vertices with hull dimension $6$ *is*
$V_{\rm odd}(7)$, Theorem F's candidates $\lvert E\rvert\in\{24,28\}$ die, leaving
$$M_3(2)=20\quad(\text{common support; }D^6_3\text{ optimal}).$$

**Computation 2 (Proved for the family).** `scripts/r15_klayer.py --p 8 --K 3 --v 11 --jmax 16
--mine 37 --kmax 1 --mono` (`logs/r15_klayer_p8K3.log`, $3$ s) sweeps all $2^{21}$ purely-quadratic
sieves $Q=e_G$ on $V_{\rm odd}(8)$ (dimension $7$; this slice is exactly the sieves with no junk in
the weight-$1$ layer, and it contains the mod-$4$ sieve) together with all merge flats: **no rank-$3$
$3$-uniform tile with $\lvert E\rvert\ge37$.** So T3's $\mathrm{eff}_3=12$ is not beaten at $p=8$ either.

**Computation 1 (Proved for the family).** `scripts/r15_klayer.py --p 7 --K 3 --v 10 --jmax 4 --mine 21`
(`logs/r15_klayer_p7K3.log`, $2$ s) sweeps **all $2^{22}$ quadratics** on $V_{\rm odd}(7)$ and all
merge flats with fresh vertices: the maximum is $\lvert E\rvert=36$ at rank $3$, i.e. exactly T3,
$\mathrm{eff}_3=12$. Runner-up: $\lvert E\rvert=28$ at rank $3$ ($\mathrm{eff}=9.33$).

## 7. Multiplicativity across layers (Proved) — and what it does to $c^\ast_k$

**Proposition T2 (Proved).** If $H_1$ is $k_1$-uniform on $V_1$ and $H_2$ is $k_2$-uniform on $V_2$
with $V_1\cap V_2=\emptyset$, then $H_1\ast H_2:=\{e_1\cup e_2\}$ is $(k_1+k_2)$-uniform with
$\Psi_{H_1\ast H_2}=\Psi_{H_1}\otimes\Psi_{H_2}$, so
$$\mathrm{eff}_{k_1+k_2}(H_1\ast H_2)\ \ge\ \mathrm{eff}_{k_1}(H_1)\,\mathrm{eff}_{k_2}(H_2),
\qquad\text{hence}\qquad c^\ast_{k_1+k_2}\le c^\ast_{k_1}c^\ast_{k_2}.$$
With $c^\ast_1=1/2$ ($\chi(W_n)=\lceil n/2\rceil$, R3) and $c^\ast_2\le3/16$ (T1) this gives
$c^\ast_k\le(3/16)^{\lfloor k/2\rfloor}2^{-(k\bmod 2)}$, i.e. $\mathrm{eff}_k\ge(16/3)^{\lfloor k/2\rfloor}2^{k\bmod2}$:
$\mathrm{eff}_3\ge32/3=10.67$, $\mathrm{eff}_4\ge(16/3)^2=256/9=28.44$, $\mathrm{eff}_6\ge(16/3)^3=151.7$.
**This beats the mod-$4$ sieve at $k=4$**: $T_1\ast T_1$ (two disjoint copies of $K_6+$pendant, on
$14$ vertices, $256$ quadruples, $\chi\le9$) gives $\mathrm{eff}_4\ge256/9$ and $c^\ast_4\le9/256$,
better than $3/70$. At $k=3$ the direct tile T3 ($\mathrm{eff}_3=12$) still wins over $32/3$.

**Corrected record table.**

| $k$ | best tile | $\lvert E\rvert$ | $\chi$ | $\mathrm{eff}_k$ | $c^\ast_k\le$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $W_n$ | $n$ | $\lceil n/2\rceil$ | $\to2$ | $1/2$ (exact, R3) |
| $2$ | $K_6+$pendant (T1) | $16$ | $3$ | $16/3$ | $3/16$ |
| $3$ | **$D^7_3+$pendant triple (T3)** | $36$ | $3$ | $\mathbf{12}$ | $\mathbf{1/12}$ |
| $4$ | $T_1\ast T_1$ | $256$ | $9$ | $256/9=28.4$ | $9/256$ |
| $5$ | $T_1\ast$T3 | $576$ | $9$ | $64$ | $1/64$ |
| $6$ | $T_1^{\ast3}$ | $4096$ | $27$ | $151.7$ | $27/4096$ |

**Relevance to R21.** The cubic transfer needs $\chi_{\delta}(D^n_3)=\Omega(n^3)$, i.e. $c^\ast_3>0$
(plus $\delta$-robustness). So R15's question *is* the gate on the cubic route.

## 8. Status of the decisive number $\chi(D^8_3)$

Round 6: $3\le\chi(D^8_3)\le6$ (upper bound from the mod-$4$ sieve: $T=W_3\cup W_7$ has $\chi\le2$ and
$\mathbf 1_{W_7}$ is a translate of the $W_8$ state, $\chi=4$).

* `bip_pursuit` reports an exact rank-$4$ decomposition — **refuted**: three of the four terms are not
  stabilizer states (§6, `logs/r15_d83_verify.log`). Do not believe it.
* `scripts/r15_stabpursuit.py` (certified) at $r=4$, `logs/r15_d83_r4c.log`: **two independent
  restarts both stall at exactly residual$^2=385/118=3.262711864407$** out of
  $\lVert D^8_3\rVert^2=56$. An identical rational residual at every restart is the programme's usual
  signature of a genuine obstruction (round 6 saw the same at $\chi(D^7_2)$, $\chi(W_4\otimes W_4)$).
  Label: **heuristic, negative** — $\chi(D^8_3)\ge5$ is *likely*. Calibrated on $\chi(D^6_3)=2$
  (found on iteration 1, all terms certified, `logs/r15_calib_d63.log`).
* Structural remarks (Proved): the $p=8$ mod-$4$ sieve's junk $W_7(8)=\{1^8+e_i\}$ cannot be absorbed
  by fewer than $4$ merge flats — the affine hull of any $\ge3$ of its points already contains a
  weight-$5$ point, and the hull of all $8$ is the whole flat. So the sieve route gives $\chi\le6$
  and nothing better; any $\chi(D^8_3)\le5$ must be genuinely non-sieve.

**Reading.** $\mathrm{eff}_3=56/\chi(D^8_3)$: $\chi=4\Rightarrow14$ (new record, and $M_3=8,20,36,56$
is exactly $2r^2+6r$, which would give $c^\ast_3=0$); $\chi=5\Rightarrow11.2$; $\chi=6\Rightarrow9.33$.
The last two leave T3's $12$ as the record and support $c^\ast_3>0$, i.e. they support R21's cubic
route rather than killing it.

## 9. Links: monotonicity and a two-sided comparison between layers (Proved)

**Lemma L (Proved).** For any $k$-uniform tile $E$ and any vertex $w$, the *link*
$E_w=\{e\setminus\{w\}:w\in e\in E\}$ is a $(k-1)$-uniform tile with
$\chi(\Psi_{E_w})\le\chi(\Psi_E)$, and the *deletion* $E-w$ likewise.
*Proof.* Restriction to the flat $\{x_w=1\}$ (resp. $\{x_w=0\}$) maps stabilizer states to
stabilizer states or $0$, so it cannot increase $\chi$; and $\Psi_E\!\restriction_{x_w=1}=\Psi_{E_w}$
(up to the Clifford that drops the $w$-th qubit). $\square$

**Corollary L1 (Proved).** $\chi(D^n_k)\ge\max\{\chi(D^{n-1}_{k-1}),\chi(D^{n-1}_k)\}$; in particular
$$\boxed{\chi(D^8_3)\ \ge\ \chi(D^7_2).}$$
Round 6 gives strong evidence (three independent searches) that $\chi(D^7_2)=5$; **if
$\chi(D^7_2)\ge5$ then $\chi(D^8_3)\ge5$, $\mathrm{eff}_3\le56/5=11.2<12$, the $2r^2+6r$ pattern
breaks, and T3's $12$ stands.** Conversely $\chi(D^8_3)=4$ would force $\chi(D^7_2)=4$ and hence
$c^\ast\le2/21$, improving the $k=2$ record as well — the two questions are one question.

**Corollary L2 (Proved).** Summing Lemma L over the $v$ vertices of a $k$-uniform tile $H$,
$k\lvert E\rvert=\sum_w\lvert E_w\rvert\le v\,M_{k-1}(\chi(\Psi_H))$, so
$$\mathrm{eff}_k(H)\ \le\ \frac{v(H)}{k}\,\sup\mathrm{eff}_{k-1}.$$
In the other direction $\sup\mathrm{eff}_k\ge2\sup\mathrm{eff}_{k-1}$ (tensor with a $2$-point flat,
Proposition T2). So the layer hierarchy at least doubles, and a bound on $\mathrm{eff}_k$ follows from
one on $\mathrm{eff}_{k-1}$ **as soon as the extremal tiles have $v=O(k)$** — which is exactly what
Corollary S3 (exponential junk growth) suggests but does not prove.

## 10. Explicit verification of the new tiles

`scripts/r15_checktiles.py` (`logs/r15_checktiles.log`) builds T1, T3, T4 term by term and checks
each term with `dicke_common.is_stabilizer` (the exact affine-support $+$ RM$(1)+2$RM$(2)$ phase test):

| tile | $k$ | qubits | $\lvert E\rvert$ | terms | all stabilizer | residual$^2$ | eff |
| --- | --- | --- | --- | --- | --- | --- | --- |
| T1 $=K_6+$pendant | $2$ | $7$ | $16$ | $3$ | yes | $0$ | $16/3$ |
| **T3 $=D^7_3+$pendant triple** | $3$ | $8$ | $36$ | $3$ | yes | $0$ | $\mathbf{12}$ |
| **T4 $=D^8_4$** | $4$ | $8$ | $70$ | $3$ | yes | $0$ | $70/3$ |

All three are exact identities. (T4 is superseded for $c^\ast_4$ by $T_1\ast T_1$, $\mathrm{eff}_4=256/9$.)

## 11. Open, in priority order

1. $\chi(D^8_3)$ and $\chi(D^7_2)$ — one question by Corollary L1. A *proof* of $\chi(D^7_2)\ge5$
   settles $\mathrm{eff}_3\le11.2$ at $n=8$ and is the single most valuable number left.
2. Is $\mathrm{eff}_k$ bounded for each fixed $k$? Corollary L2 reduces it to bounding the vertex
   count $v$ of extremal tiles by $O(k)$; Corollary S3 gives the mechanism (junk grows like $2^v$
   while the layer grows like $v^k$) but only inside the sieve family.
3. $M_2(4)$: is there a rank-$4$ graph tile with $\ge22$ edges? ($22$ would give $c^\ast\le1/11$ and,
   if the increment $6$ persisted, $\sup\mathrm{eff}_2=6$ and $c^\ast=1/12$.) Everything found so far
   at rank $4$ is $20$ ($K_5\sqcup K_5$, or T1 $\sqcup$ box).
4. $\gamma(4,5),\gamma(5,5)$ — **not attempted here**, and note that any `bip_pursuit` result about
   them must be re-verified because of the defect in §6.
