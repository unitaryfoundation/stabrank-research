# Route 18: towards $f(r)\le Cr$ by structural induction

Pure reasoning, no computation. Labels: **Proved** / **Sketch** / **Conjecture** / **False**. Notation as in route 5: $\mathbf 1_E=\sum_{l\le r}c_l\omega_l\mathbf 1_{A_l}$, $E\subseteq\Lambda_2$, $\omega_l$ a stabilizer phase ($U=\{\pm1,\pm i\}$-valued), $A_l$ a flat of dimension $d_l$. For $x\in\mathbb F_2^n$ put $S(x)=\{l:x\in A_l\}$ (its *depth* is $\lvert S(x)\rvert$). Atoms $R_S=\{x:S(x)=S\}$, and $B_S=\bigcap_{l\in S}A_l$ (a flat containing $R_S$). $M(d)=\max_{\dim F=d}\lvert F\cap\Lambda_2\rvert$ (route 5 Cor 1.2, $M(d)\approx d^2/2$).

## Plan

1. Local lemmas valid for every $r$: the shape of a flat's trace on $\Lambda_2$; free regions; the cutting lemma (a flat through an edge that lies in exactly the supports of its atom).
2. The local "$f$" for common-support $k$-term sums. Route 6 Lemma 5.1 gives hull dimension $\le k^2/2+O(\log k)$. Try to improve it with an $\mathbb F_2$-degree argument (the support of a common-support sum is a Boolean function of $k-1$ affine and $k-1$ quadratic forms).
3. The atom charging identity. What it proves (sparse arrangements), and the exact point where it stops.
4. Natural lemmas and precise counterexamples: per-term charge, per-atom charge, covering potentials, vertex deletion.
5. Two "pure" sub-problems inside the general one: cancellation-free (partition) decompositions, and common-support decompositions.
6. A reduction: which two statements would give $f(r)\le Cr$ by induction.

## 1. Local lemmas valid for every $r$

**Lemma 1.1 (traces of flats are cliques or bicliques). Proved.** Let $A$ be a flat.
- (a) If $A$ is linear ($0\in A$), let $i\sim j$ iff $e_i+e_j\in A$. This is an equivalence relation, and $A\cap\Lambda_2=\bigsqcup_{C}K_C$, a vertex-disjoint union of cliques on the classes $C$.
- (b) If $A=a+A_0$ with $a\notin A_0$, let $\sim$ be the relation of $A_0$. Then $A\cap\Lambda_2$ is a vertex-disjoint union of complete bipartite graphs $K_{C,C'}$, where $(C,C')$ runs over a matching of $\sim$-classes.

*Proof.* (a) Transitivity: $(e_i+e_j)+(e_j+e_k)=e_i+e_k$. (b) If $e_i+e_j\in A$ then $i\not\sim j$ (else $e_i+e_j\in A\cap A_0=\emptyset$). If $e_i+e_j\in A$ and $i'\sim i$, $i'\ne j$, then $e_{i'}+e_j=(e_i+e_j)+(e_i+e_{i'})\in A$, so edges are unions of full class pairs. If $e_i+e_j,e_i+e_k\in A$ then $e_j+e_k\in A_0$, so each class is joined to at most one class. $\square$

So each term "sees" a clique-union or a biclique-union $\Gamma_l=A_l\cap\Lambda_2$, and $E\subseteq\bigcup_l\Gamma_l$. This recovers route 5 Cor 1.2 and says in graph language what a single support can touch. (Edge-clique covers of $K_n$ by such $\Gamma_l$ are trivial, one clique, so this alone gives nothing; everything is in the cancellation.)

**Lemma 1.2 (free regions; route 5 Lemma 3.2 for all $r$). Proved.** If $R_l=A_l\setminus\bigcup_{m\ne l}A_m\ne\emptyset$ then $R_l\subseteq E$, $c_l\omega_l\equiv1$ on $R_l$, and $d_l\le j_l+2$, where $j_l=\#\{m\ne l:A_m\cap A_l\ne\emptyset\}$.
*Proof.* Take $x\in R_l$. For each $m$ with $A_m\cap A_l\ne\emptyset$ choose an affine functional $\mu_m$ on $A_l$ with $\mu_m=0$ on $A_m\cap A_l$ and $\mu_m(x)=1$ (possible since $x\notin A_m\cap A_l$). The flat $\{\mu_m=1\ \forall m\}\ni x$ has dimension $\ge d_l-j_l$ and lies in $R_l\subseteq\Lambda_2$, so its dimension is $\le2$. $\square$

**Lemma 1.3 (cutting lemma). Proved.** Let $x\in E$, $S=S(x)$, $k=\lvert S\rvert$, $B=B_S$, and $j_S=\#\{m\notin S:A_m\cap B\ne\emptyset\}$. Then there is a flat $F$ with $x\in F\subseteq R_S$ and $\dim F\ge\dim B-j_S$. On $F$ all $k$ terms of $S$ have full support and no other term lives, so $\mathbf 1_{E\cap F}$ is a *common-support $k$-term function on $F$*, nonzero at $x$.
*Proof.* As in 1.2, one functional per $m\notin S$ meeting $B$. $\square$

So every edge sits in a flat carrying a common-support tile, and the price of shrinking the atom's flat $B_S$ is one term per unit of codimension. Everything below is about how large such common-support pieces can be, and how the carving terms are paid for.

## 2. Common support: a degree bound linear in $k$

**Theorem 2.1 (support of a common-support sum). Proved.** Let $P\cong\mathbb F_2^p$ be a flat and $F=\sum_{j=1}^kc_j\omega_j$ with every $\omega_j$ a stabilizer phase of full support $P$. Write $\omega_j/\omega_1=\kappa_j\,i^{\lambda_j}(-1)^{q_j}$ ($j\ge2$) with $\lambda_j$ affine $\{0,1\}$-valued and $q_j$ quadratic (route 5, (S1)), and let $\rho$ be the rank of the linear parts of $\lambda_2,\dots,\lambda_k$. Then
$$\deg_{\mathbb F_2}\mathbf 1_{\mathrm{supp}F}\ \le\ \rho+2(k-1)\ \le\ 3(k-1).$$
Hence either $F\equiv0$ or $\lvert\mathrm{supp}F\rvert\ge2^{p-\rho-2(k-1)}\ge2^{p-3(k-1)}$.

*Proof.* $F=c_1\omega_1\,V(\lambda(x),q(x))$ with $V(\epsilon,z)=1+\sum_{j\ge2}\tfrac{c_j\kappa_j}{c_1}i^{\epsilon_j}(-1)^{z_j}$, a fixed function on $\mathbb F_2^{k-1}\times\mathbb F_2^{k-1}$. As $c_1\omega_1$ never vanishes, $\mathrm{supp}F=\{x:(\lambda(x),q(x))\in N\}$ with $N=\{V\ne0\}$, so over $\mathbb F_2$
$$\mathbf 1_{\mathrm{supp}F}=\sum_{(\epsilon,z)\in N}\mathbf 1[\lambda=\epsilon]\prod_{j\ge2}(1+q_j+z_j).$$
Each level set $\{\lambda=\epsilon\}$ is empty or cut out by $\rho$ independent affine equations (degree $\le\rho$), and the product has degree $\le2(k-1)$. The weight bound is the minimum distance of $\mathrm{RM}(D,p)$: a nonzero Boolean function of degree $\le D$ has $\ge2^{p-D}$ ones. $\square$

Nothing about the values is used, only that the support pattern is a function of the $2(k-1)$ forms. So it covers the weighted problem ($\sigma$) too.

*Comparison.* Route 6's Lemma 5.1 has exponent $(k-1)(k+2)/2$. The two agree at $k=4$ (both $9$). Theorem 2.1 is better for $k\ge5$ and linear instead of quadratic in $k$; Lemma 5.1 is better for $k=2,3$ (exponents $2,5$ against $3,6$).

**Corollary 2.2 (the local $f$ is quadratic, not quartic). Proved.** Put $\gamma(k)=\max\{p:2^{p-\min(3(k-1),\,(k-1)(k+2)/2)}\le M(p)\}$; the $3(k-1)$ branch is Proved, the other one uses route 6's Lemma 5.1 (Plausible). Then:
- (a) every common-support $k$-term tile $E$ has $\dim\mathrm{aff}(E)\le\gamma(k)$, and so $\lvert E\rvert\le M(\gamma(k))$;
- (b) (vanishing) a flat of dimension $>\gamma(k)$ lying in exactly $k$ supports and missing the others carries no edges;
- (c) $\gamma(k)\le3k+2\log_2k+O(1)$, hence $\lvert E\rvert\le\tfrac92k^2+O(k\log k)$ in (a). Before this, the bound was $M(k^2/2)\approx k^4/8$.

*Proof.* (a) Restrict to $P=\mathrm{aff}(E)$. The sum is nonzero with support $E$, so $2^{p-3(k-1)}\le\lvert E\rvert\le M(p)$. (b) Same on the flat. (c) $M(p)<p^2$ for $p\ge2$, so $p-3(k-1)<2\log_2p$. This forces $p\le4k$ for large $k$, and then $2\log_2p\le2\log_2k+4$. $\square$

The exact values $\gamma(1)=2$, $\gamma(2)=4$, $\gamma(3)=5$ are route 5's Lemma 3.1(a), Lemma 3.1(b) and Thm 3.3. The general bound is crude at small $k$ but has the right *order*: it is linear in $k$.

**Corollary 2.3 (common-support rank of $K_n$ is linear). Proved.** If $\mathbf 1_{K_n}=\sum_{j\le k}c_j\omega_j$ with all supports equal to one flat (necessarily $\supseteq\mathrm{Even}(n)$), then $k\ge n/3$.
*Proof.* Restrict to $\mathrm{Even}(n)$ with coordinates $y=(x_1,\dots,x_{n-1})$. There $\lvert x\rvert=2\iff\lvert y\rvert\in\{1,2\}$. The ANF coefficient of $y_T$ is $\#\{z\subseteq T:\lvert z\rvert\in\{1,2\}\}=\binom{\lvert T\rvert+1}2\bmod2$, which is odd iff $\lvert T\rvert\equiv1,2\pmod4$. Among $n-1,n-2,n-3$ one is $\equiv1,2\pmod 4$, so $\deg\ge n-3$. Theorem 2.1 gives $3(k-1)\ge n-3$. $\square$

Route 6 gave $k\gtrsim\sqrt{2n}$ here. The same proof gives $k\ge\deg_A(\mathbf 1_E)/3+1$ for any graph and any common support $A$.

## 3. The atom charging identity

For an edge $x$ with atom $S=S(x)$ define its **cut rank** $\kappa(x)$: the least number of affine functionals $\mu_1,\dots,\mu_t$ on $B_S$ with $\mu_i(x)=1$ such that every carving flat $A_m\cap B_S$ ($m\notin S$) lies in some $\{\mu_i=0\}$. Then $\kappa(x)\le j_S$, and it can be much smaller: all supports through $0$ are carved away by one functional.

**Theorem 3.1 (atom sum). Proved.** Let $\mathcal A$ be the set of atoms $S$ with $E\cap R_S\ne\emptyset$, and $\kappa_S=\min_{x\in E\cap R_S}\kappa(x)$. Then
$$\lvert E\rvert=\sum_{S\in\mathcal A}\lvert E\cap R_S\rvert\ \le\ \sum_{S\in\mathcal A}M\big(\gamma(\lvert S\rvert)+\kappa_S\big),$$
and for each $S\in\mathcal A$ also $\lvert E\cap R_S\rvert\ge2^{\dim B_S-\kappa_S-3(\lvert S\rvert-1)}$.
*Proof.* For $x\in E\cap R_S$ with $\kappa(x)=\kappa_S$, the flat $\{y\in B_S:\mu_i(y)=1\ \forall i\}$ contains $x$, lies in exactly the supports of $S$, and has dimension $\ge\dim B_S-\kappa_S$. Theorem 2.1 on it gives both claims, and $E\cap R_S\subseteq B_S\cap\Lambda_2$. $\square$

**Corollary 3.2 (bounded local complexity is linear). Proved.** If every edge has depth $\le K$ and cut rank $\le\kappa$, then $\lvert E\rvert\le\lvert\mathcal A\rvert\,M(\gamma(K)+\kappa)$. If moreover every support contains edges of at most $a$ atoms, then $\lvert E\rvert\le a\,M(\gamma(K)+\kappa)\,r$.

The tiling-type constructions have bounded $(K,\kappa,a)$. In the efficiency-6 tile and in $S(2,6,n)$-packings, sieve edges have depth $2$ and cut rank $\le2$. The only carving points inside $B_S=\mathrm{Even}(S)$ are $0$, where all sieve supports meet (blocks share $\le1$ vertex), and the junk point $1_S$. In fact one functional $x_{\{a,c\}}$ separates the edge $ab$ from both, so $\kappa=1$. So Corollary 3.2 recovers "linear" for them. The crude form with $j_S$ in place of $\kappa$ fails already there, since all sieve supports pass through $0$ and $j_S\approx n/5$.

**What a superlinear family must do.** By Theorem 3.1, $f(r)\ne O(r)$ needs, along a sequence of decompositions, one of:
- (i) unbounded depth of edges;
- (ii) unbounded cut rank of edges;
- (iii) more than $O(r)$ edge-carrying atoms.

The single-sieve decomposition of $K_n$ realises (ii). The sieve on $\mathrm{Even}(n)$ puts $\binom n2$ edges in one depth-2 atom whose junk (weights $\equiv2\bmod 4$, $\ge6$) is carved by other supports, and Theorem 3.1 forces $\kappa\ge(n-1)-\gamma(2)=n-5$.

**Where the method stops (the dimension barrier).** Theorem 3.1 and everything in §§1–2 bound *dimensions*: $\dim B_S\le\gamma(k)+\kappa_S$, i.e. every unit of dimension of an edge-carrying flat is paid for by a term of $S$ or by a carving functional. But one unit of dimension is worth up to about $d$ edges ($M(d)\approx d^2/2$). So any argument whose output is "$\dim\le\alpha\cdot(\#\text{terms})+\beta$", for any sets, can give at best $\lvert E\rvert\le M(\alpha r+\beta)=O(r^2)$. That is the known bound $12r^2$ up to the constant.

This is not a defect of the bookkeeping. $K_m$ has dimension $m-1$ and $\binom m2$ edges, so a statement that is linear in $r$ must say that **a carving functional or term can pay for $O(1)$ edges, not for one dimension**. In Theorem 3.1 the loss is $M(\gamma+\kappa)$ against $\gamma+\kappa$. A proof of $f(r)=O(r)$ must replace $M(\cdot)$ by a linear function, i.e. prove $\lvert E\cap R_S\rvert=O(\lvert S\rvert+\kappa_S)$ *after* amortising the carving terms over all atoms they carve. The next section shows that the natural per-term and per-atom versions of this are false.

## 4. Natural lemmas and counterexamples

Throughout, $\sigma_\pm=\tfrac12\mathbf 1_A$, $-\tfrac12(-1)^{e_2}\mathbf 1_A$ on $A=\mathrm{Even}(m)$, so $\sigma_++\sigma_-=\mathbf 1_{\{\lvert x\rvert\equiv2\ (4)\}\cap A}$, and $J_m=\{y\in A:\lvert y\rvert\equiv2\ (4),\ \lvert y\rvert\ge6\}$.

**N1 (bounded fractional charge per term). False.** With $w_l=\sum_{x\in E\cap A_l}1/\lvert S(x)\rvert$ one has $\lvert E\rvert=\sum_lw_l$ exactly. The natural lemma "$w_l\le C$ for every term" fails on the valid decomposition
$$\mathbf 1_{K_m}=\sigma_++\sigma_--\sum_{y\in J_m}\delta_y .$$
Here every edge has depth exactly $2$, so $w_{\sigma_\pm}=\binom m2/2$. Single points are stabilizer states. So a per-term potential must charge the junk-cancelling terms for the edges of the terms they cancel against. The efficient tiles do exactly this at a bounded ratio: in the 30-edge tile $w=7.5$ for each sieve term and $w=0$ for the junk line, average $6$.

**N2 (per-atom, linear in the carving). False in the cut-rank form, open in the term-count form.** The statement "$\lvert E\cap R_S\rvert\le C(\lvert S\rvert+\kappa_S)$" is exactly what would turn Theorem 3.1 into a linear bound. It fails on the same decomposition: one atom $S=\{\sigma_+,\sigma_-\}$ carries $\binom m2$ edges, and there $\kappa_S\le m-1$ (the carving points are $0$ and $J_m$, and $\dim B_S=m-1$). In the form "$\lvert E\cap R_S\rvert\le C(\lvert S\rvert+j_S)$", with $j_S$ the number of carving *terms*, it is not refuted: here $j_S=\lvert J_m\rvert+\dots$ is exponential. But it is essentially the whole problem ("junk costs at least as much as it enables", route 4's self-similarity). It is also not sufficient alone, because one carving term may carve many atoms.

**N3 (covering potentials). False; a precise cap.** A tempting weakening of "the junk must be cancelled" is "the non-edge points of every support must be *covered* by other supports that avoid $E$", with the cost counted as the number of covering flats. It caps at linear:

**Proposition 4.1. Proved.** For $n\ge4$, the set $\mathrm{Even}(n)\setminus(\Lambda_2\cup\{0\})$ is covered by at most $\lceil7.05(n-1)\rceil$ flats, each of codimension $4$ in $\mathbb F_2^n$ and disjoint from $\Lambda_2\cup\{0\}$.
*Proof.* For a partition $[n]=P_1\sqcup\dots\sqcup P_4$ let $F_P=\{x:\lvert x\cap P_i\rvert\ \text{odd},\ i=1..4\}$. It is a codimension-4 flat, its points have weight $\ge4$, and it lies in $\mathrm{Even}(n)$. For a fixed $x$ of even weight $w$ and a uniformly random partition,
$$\Pr[x\in F_P]=\tfrac1{16}\sum_{s\in\mathbb F_2^4}(-1)^{\lvert s\rvert}\Big(\tfrac14\sum_i(-1)^{s_i}\Big)^w=\tfrac18\big(1-4\cdot2^{-w}\big)\ \ge\ \tfrac3{32}\qquad(w\ge4).$$
The terms $\lvert s\rvert=0,4$ give $1$, $\lvert s\rvert=1,3$ give $-4\cdot2^{-w}$ each, and $\lvert s\rvert=2$ gives $0$. With $t$ independent partitions, the union bound over the $<2^{n-1}$ even $x$ gives failure probability $<2^{n-1}(29/32)^t<1$ once $t>(n-1)\ln2/\ln(32/29)\approx7.04(n-1)$. $\square$

So in the relaxed model (one big support $\mathrm{Even}(n)$ and covering flats that avoid edges) $K_n$ costs $O(n)$. Any lower-bound argument that only uses covering, or only which supports contain which points (and not the exact inclusion–exclusion that cancellation forces), is capped at linear. This is the "carving" half of Theorem 3.1 made precise. The point sets are what route 4 calls the junk: its cost comes from *cancellation* (a signed sum of stabilizer terms must equal $-\mathbf 1_{J}$ exactly), not from covering.

**N4 (vertex induction). False.** The weakest vertex-induction statement, "every nonempty graph has a vertex $v$ with $\chi(G-v)\le\chi(G)-1$", fails for $G=K_{2,m}$, $m$ even. **Proved:**
- $\chi(K_{2,m})=m/2$. Upper bound: $\Psi=W_2\otimes W_m$, and $W_2=\lvert01\rangle+\lvert10\rangle$ is a stabilizer state. Lower bound: restricting to $x_{\rm hub}=1$ gives the star $W_m$.
- Deleting a hub gives $K_{1,m}\cong W_m$, of rank $m/2$ (round 3-W).
- Deleting a leaf gives $K_{2,m-1}$, of rank $\ge\lceil(m-1)/2\rceil=m/2$ (star restriction).

So every vertex deletion keeps the rank. An induction on vertices must remove at least two vertices per step. In $K_{2,m}$, two leaves cost $4$ edges and drop the rank by $1$, consistent with efficiency $4$. More generally, "$\chi(G-I)\le\chi(G)-e(I)/C$ for some $\lvert I\rvert\le t$" with $t$ bounded would imply $f(r)\le Cr$ by iteration.

## 5. Two pure sub-problems contained in $f(r)\le Cr$

The known efficient tiles mix two mechanisms: **common-support blocks** (the $K_6$ sieve pair, $k=2$, $7.5$ edges per term) and **cancellation-free cleanup** (junk lines with constant amplitudes on disjoint supports). Each mechanism alone gives a sub-problem that the linear bound must solve.

**5.1 Cancellation-free (ply-2) decompositions.** Let $P(n)$ be the least number of flats partitioning $\mathrm{Even}(n)\setminus\Lambda_2$. Then
$$\mathbf 1_{K_n}=\mathbf 1_{\mathrm{Even}(n)}-\sum_{i\le P(n)}\mathbf 1_{F_i}$$
is a decomposition in which every point lies in at most two supports and all amplitudes are $\pm1$. Hence **(Proved)** $\chi(D^n_2)\le1+P(n)$. Any proof of $f(r)\le Cr$, even restricted to ply-2 decompositions with trivial phases, must prove $P(n)\ge\binom n2/C-1$.

What I can say about $P(n)$ (hand arguments; **Proved** unless marked):
- Lower bound $P(n)\ge n-O(\log n)$. Part sizes are powers of $2$ summing to $2^{n-1}-\binom n2$, and this number has about $n-2\log_2n$ binary ones. This is the Alon–Füredi / "popcount" level, i.e. linear.
- The $\Lambda_1$ analogue is cheap. Let $Q'(d)$ be the least number of flats partitioning $\mathbb F_2^d$ minus an affine basis $\{0,e_1,\dots,e_d\}$. Then $d-\log_2(d+1)\le Q'(d)$, and $Q'(d)\le2d-3+Q'(p-1)+Q'(q-1)$ for $p+q=d$, so $Q'(d)=O(d\log d)$.
  - The recursion splits $[d]=P\sqcup Q$ by the parities of $x_P,x_Q$. The (odd, odd) class is one flat. The (even, even) class minus $0$ is $\cong\mathbb F_2^{d-2}\setminus0$, which takes $d-2$ flats. The (odd, even) class splits as $\mathrm{Odd}(P)\times(\mathrm{Even}(Q)\setminus0)$ ($q-1$ product flats) plus $(\mathrm{Odd}(P)\setminus\Lambda_1)\times0$ (recursion); (even, odd) is symmetric.
  - So for $W_m$ the cancellation-free model is within a $\log$ factor of $\chi(W_m)=\lceil m/2\rceil$.
- For $\Lambda_2$ the same splitting gives $P(n)=O(n^2)$ (**Sketch**). The bottleneck class is (odd, odd) with bad set $\Lambda_1(L)\times\Lambda_1(R)$, i.e. the **grid-complement problem**: let $B(p,q)$ be the least number of flats partitioning $\mathbb F_2^{p-1}\times\mathbb F_2^{q-1}$ minus $X\times Y$, with $X,Y$ affine bases. Splitting both factors gives $B(m,m)\le4m+4B(m/2,m/2)$, so $B(m,m)=O(m^2)$. And $\gamma(p,q)=\chi(W_p\otimes W_q)\le1+B(p,q)$.

  So $B$ is the cancellation-free shadow of $\gamma(m,m)$, the quantity that governs the exponent of $\chi(D^n_2)$ (brief, "Reduction").

**Question 5.1.** Is $B(m,m)=\Omega(m^2)$? This is a Graham–Pollak / Alon–Füredi-type partition problem with no stabilizer phases in it. By Lemma 1.1, every flat meets $\Lambda_2$ in bicliques, so it is close in spirit to biclique partitions, where Graham–Pollak gives only $n-1$. A quadratic lower bound for $B$ would be the first super-linear bound in *any* model that contains the known constructions' cleanup step. I could not prove it. Diagonal flats $\{(a,\phi(a)+K)\}$ with $\phi$ affine can avoid $X\times Y$ while projecting onto everything, which defeats fibre-counting.

**5.2 Common-support decompositions.** Corollary 2.3: the common-support rank of $K_n$ is $\ge n/3$ (previously $\sqrt{2n}$). Any common-support decomposition of $K_n$ with $o(n^2)$ terms would refute $c^\ast>0$. The upper bound I know is exponential (Fourier). By round 15, symmetric stabilizer phases see only $\lvert x\rvert\bmod4$, so such a decomposition must break the $S_n$-symmetry drastically. Theorem 2.1 says more than the degree: $K_n$ must be a union of *full cells* $\{\lambda=\epsilon,\,q=z\}$ of a map $\mathrm{Even}(n)\to\mathbb F_2^{2(k-1)}$ (a cell meeting $E$ lies inside $E$). So: **how many edges can a variety cut out by $a$ affine and $b$ quadratic equations contain, if it lies inside $\Lambda_2$?** If the answer is $O(a+b)$, a cell count gives the common-support case of $f(r)\le Cr$... but only if the number of edge-carrying cells is $O(k)$, which is not clear. I record this as the cleanest algebraic form of the common-support problem.

## 6. A reduction: two statements that give $f(r)\le Cr$

Restrict everything to $V=\mathrm{aff}(E)$; supports then become flats of $V$ (terms missing $V$ vanish). Call a decomposition *common-support* if all $A_l\cap V=V$.

- **(CS$_C$)** Every common-support $k$-term tile has $\le Ck$ edges.
- **(HS$_C$)** For every graph and every *optimal* ($r=\chi$) decomposition that is not common-support, there is an affine hyperplane $H$ of $V$ such that the set $T$ of terms with support inside $V\setminus H$ is nonempty and $\lvert E\setminus H\rvert\le C\lvert T\rvert$.

**Proposition 6.1. Proved.** (CS$_C$) and (HS$_C$) together imply $f(r)\le Cr$.
*Proof.* Induction on $r$. Take an optimal decomposition of a graph with $\chi=r$. If it is common-support, (CS$_C$) applies. Otherwise restricting to $H$ kills the terms of $T$, so $\chi(E\cap H)\le r-\lvert T\rvert$ and $\lvert E\rvert\le f(r-\lvert T\rvert)+C\lvert T\rvert\le Cr$. $\square$

Status:
- (CS): only $\tfrac92k^2+O(k\log k)$ is known (Cor 2.2), and $n/3$ for $K_n$ (Cor 2.3). This is §5.2.
- (HS) is a hyperplane statement ("a restriction kills $\lvert T\rvert$ terms at a cost of $C\lvert T\rvert$ edges"). It is not a vertex statement, so it is not the one-term-per-step Lemma-A setting of the brief's barrier. I checked it by hand on the known tiles:
  - $K_6$ ($\sigma_++\sigma_--\delta_{1_S}$): the half $\{x_1=1\}$ contains the point term and $5$ edges, ratio $5$.
  - The 16-tile (junk line $\{1_S,e_{67}\}$): the half $\{x_6=1\}$ has $6$ edges, ratio $6$.
  - The 30-tile (optimal if $\chi=5$ there, which is expected but unproved): a junk line $\{1_{S_1},1_{S_2}\}$ lies in $\{x_v=1\}$ ($v\in S_1\cap S_2$) or in $\{x_a+x_b=1\}$ ($a\in S_1,b\in S_2$), each with $10$ edges, ratio $10$. The half $\{\lvert x_{S_1}\rvert\ \text{even}\}$ (disjoint blocks) contains all five terms and all $30$ edges, ratio $6$.
  - $K_{2,m}$ as $\sum W_2\otimes(\delta_{e_i}+\delta_{e_j})$: the half $\{x_i+x_j=1\}$ contains one term and $4$ edges, ratio $4$.

  **Conjecture 6.2:** (HS$_{10}$) holds.
- The optimality hypothesis in (HS) is essential. Adding a cancelling pair $\pm\delta_y$ with $y\in V$ makes every half containing a new support carry $\ge n-1$ edges of $K_n$.

**Where (HS) could fail.** Optimal decompositions in which every support is "spanning", i.e. not inside any half of $V$ with few edges. Example shape: all supports linear subspaces in general position. Then the only halves containing supports are $\{x_T\ \text{even}\}$, with $\ge\binom{\lvert T\rvert}2+\binom{n-\lvert T\rvert}2\ge n^2/4-O(n)$ edges of $K_n$. So (HS) would need a constant fraction of all terms inside one hyperplane through $0$. The $S(2,6,n)$ packing still satisfies this: the half $\{\lvert x_T\rvert\ \text{even}\}$ contains $\mathrm{Even}(S_i)$ iff $T\cap S_i\in\{\emptyset,S_i\}$, For random $T$ that is about a $2^{-5}$ fraction of the blocks, plus about a quarter of the junk lines. The ratio is about $(n^2/4)/(n^2/160)=40$, still bounded, and the star halves $\{x_v=1\}$ do better, $\approx10$. A decomposition of $K_n$ into $O(n^2)$ terms whose supports avoid every such concentration would refute (HS) without refuting $f(r)\le Cr$. I do not know one.

## Summary

**Goal not reached:** neither $f(r)\le Cr$ nor $f(r)=O(r^{2-\epsilon})$ is proved. What was obtained:

**Proved.**
1. *Traces (Lemma 1.1).* A flat meets $\Lambda_2$ in a disjoint union of cliques (linear flat) or of bicliques between matched classes (affine flat off $0$).
2. *Degree theorem (Thm 2.1, new).* A sum of $k$ stabilizer terms with common support $P$ has a support indicator of $\mathbb F_2$-degree $\le\rho+2(k-1)\le3(k-1)$. It is a Boolean function of $k-1$ affine and $k-1$ quadratic forms. So a nonzero sum has support $\ge2^{p-3(k-1)}$. This improves route 6's exponent $(k-1)(k+2)/2$ for $k\ge5$. Consequences:
   - the local vanishing dimension is $\gamma(k)\le3k+2\log_2k+O(1)$, not $k^2/2$;
   - common-support $k$-term tiles have $\le\tfrac92k^2+O(k\log k)$ edges, not $O(k^4)$ (Cor 2.2);
   - **the common-support rank of $K_n$ is $\ge n/3$**, previously $\sqrt{2n}$ (Cor 2.3), via $\deg\mathbf 1_{\Lambda_2}\vert_{\mathrm{Even}(n)}\ge n-3$.
3. *Atom sum (Thm 3.1).* $\lvert E\rvert\le\sum_{S\in\mathcal A}M(\gamma(\lvert S\rvert)+\kappa_S)$ over edge-carrying atoms, with $\kappa_S$ the cut rank. Bounded depth, cut rank and atoms-per-term give a linear bound (Cor 3.2). This covers all tiling/sieve-packing constructions. Superlinear families need unbounded depth, unbounded cut rank, or superlinearly many edge atoms.
4. *Counterexamples to natural lemmas (§4):*
   - per-term fractional charge is unbounded (sieve plus point cancellers);
   - the per-atom bound linear in cut rank is false;
   - covering potentials cap at linear: $\mathrm{Even}(n)\setminus(\Lambda_2\cup0)$ is covered by $\le7.05(n-1)+1$ edge-free codimension-4 flats (Prop 4.1, parity-transversal flats plus a union bound);
   - single-vertex induction fails: for $K_{2,m}$, $m$ even, no vertex deletion lowers $\chi=m/2$.
5. *Reductions:*
   - $\chi(D^n_2)\le1+P(n)$ (partition number), so even the ply-2, trivial-phase case of $f(r)\le Cr$ needs $P(n)=\Omega(n^2)$. The $\Lambda_1$ analogue is $O(d\log d)$, while the $\Lambda_2$ bottleneck is the grid-complement partition number $B(m,m)$, the cancellation-free shadow of $\gamma(m,m)$, with $B=O(m^2)$ (§5.1).
   - Prop 6.1: (CS$_C$) + (HS$_C$) imply $f(r)\le Cr$.

**Why the induction breaks (diagnosis).** Every local lemma available bounds *dimensions*: each unit of dimension of an edge-carrying flat is paid for by one term or one carving functional. One unit of dimension can carry $\Theta(d)$ edges, so every such argument caps at $f(r)=O(r^2)$ (the "dimension barrier", §3). Linear needs "one term pays for $O(1)$ edges after amortising the junk cancellers", and §4 shows the per-term and per-atom forms are false. The cost of junk lies in exact cancellation, not in covering (Prop 4.1).

**Conjectures:**
- (HS$_{10}$) (Conj 6.2): checked on $K_6$, the 16-tile, the 30-tile and $K_{2,m}$.
- Question 5.1: $B(m,m)=\Omega(m^2)$.
- The cell question in §5.2.

**Most promising next steps.**
- (a) Question 5.1, a purely combinatorial partition problem, is the most tractable place to get a first quadratic bound in a model containing the constructions' cleanup step.
- (b) Sharpen Thm 2.1 for sets inside $\Lambda_2$: bound the number of edges in a single cell $\{\lambda=\epsilon,q=z\}\subseteq\Lambda_2$. With that and a count of edge-carrying cells, (CS) might become linear.
- (c) A small computer search (not done here, per rules) for optimal decompositions violating (HS) on $\le8$ vertices.

*Follow-up:* Question 5.1 is continued as route 31 in `31-flat-partition.md`. It gives $P(4..6)=1,3,5$, a Graham–Pollak/Kneser-inertia reformulation (quadratic for profile flats, i.e. hypergraph Graham–Pollak with $r=4$), an explicit obstruction flat with $p=3n/4$, and the exact reason the method fails once stabilizer phases are allowed.
 $K_{2,m}$ shows $t\ge2$ is needed. I found no counterexample for $t=2$.
