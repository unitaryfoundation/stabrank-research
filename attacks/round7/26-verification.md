# R26 — adversarial verification of round 7

**Method.** Independent re-derivation wherever possible; exhaustive exact computation (integers,
Gaussian rationals, $\mathbb F_2$ linear algebra) wherever the claim is finite. No claim below is
called Confirmed on the strength of the author's own proof alone. My own scripts are `r26_*`.

## Verdict table (updated as I go)

| # | item | route | verdict |
|---|---|---|---|
| 1 | $\Xi(r)\ge r^{1.263}$ (round 6 R9 §13) | R9 | **Confirmed** (a theorem, not a sketch) |
| 2 | Lemma L / Corollary L1 (links, deletions) | R15 | **Confirmed** |
| 3 | Tile identities T1, T3, T4 ($c^\ast_3\le1/12$) | R15 | **Confirmed** (exact, every term certified) |
| 4 | Proposition T1 (`prop:hypertiling`) | R15 | **Confirmed** (design input is overkill; nibble suffices) |
| 5 | Proposition T2 (`prop:effmult`) + $c^\ast_4\le9/256$ chain | R15 | **Confirmed** |
| 6 | Lemma A' (`lem:flatlayer`) | R15 | **Confirmed** |
| 7 | Theorem E / `prop:rank2` ($M_2(2)=10$, any $v$) | R15/R20 | **Confirmed with a corrected proof** (one step false, conclusion survives) |
| 8 | Theorem F / `thm:rank2k3` ($M_3(2)=20$) | R15/R20 | **Gap** (same false step; conclusion verified exhaustively for $v\le9$) |
| 9 | `thm:desc`, `cor:desc`, `thm:etastar` | R19 | **Confirmed** |
| 10 | Theorem R5$'$ + Corollary R5$'$.1 | R19 | **Confirmed** |
| 11 | Prop 6$'$ / `prop:deletion` | R19 | **Confirmed** (paper's caveat is correct and necessary) |
| 12 | Theorem 12.3, path basis | R19 | **Confirmed with a corrected proof** (one step unjustified, conclusion holds) |
| 13 | Corollary 7.1 ($\kappa=1-2^{-1/2}$) | R23 | **Confirmed** |
| 14 | Theorem A ($\deg\ge\tfrac14(5^m-1)$) | R24 | **Confirmed**; but REPORT's "explains $6,{>}24,1500$" is **too strong** |
| 15 | Lemma 10.3, Theorem 10.4, Corollary 10.2 | R22 | **Confirmed** (incl. the $b$ caveat) |
| 16 | Proposition 19.1 / Corollary 19.3 | R22 | **Confirmed** (and consistent with the tile upper bounds) |
| 17 | dictionary-completeness sweep | all | see §7 |

---

## 1. R9's $\Xi(r)\ge r^{1.263}$ — **Confirmed; it is a theorem** (reported early, as asked)

Round 6 R12 recorded this as a *Sketch*; R23's Prop. 20 ($\Lambda^+(r)\le r/\Xi(r)\le r^{-0.263}$)
and the coordinator's instruction to two routes rest on it. **It holds.** Script `r26_xi2.py`,
log `logs/r26_xi2.log`.

Let $\psi=(\ket{000}+e^{3i\pi/4}\ket{+\!+\!+})/\sqrt{3/2}$.

1. **Dictionary completeness (the diagnostic the coordinator asked for).** I generated all $3$-qubit
   stabilizer states from first principles — every affine subspace of $\mathbb F_2^3$, every phase
   $i^{L(t)}(-1)^{Q(t)}$ — and deduped by ray: **exactly $1080$**, the known count
   $2^3\prod_{k=1}^{3}(2^k+1)=1080$. So the maximisation below is over the complete set.
2. $\lVert\ket{000}+e^{3i\pi/4}\ket{+^3}\rVert^2=3/2$ exactly (checked).
3. $F(\psi)=0.4166666666667=5/12$ **over all $1080$ states**, so $\xi(\psi)\ge1/F=12/5$.
   (This is the direction the dictionary matters for: an incomplete dictionary would have
   *under*-reported $F$ and *over*-reported the bound.)
4. $\xi(\psi)\le12/5$: complex-$\ell_1$ minimisation over the full dictionary with the phases
   restricted to the $K$-th roots of unity (a restriction, hence a valid upper bound):
   $K=16\to2.41212$, $K=64\to2.40178$, $K=256\to\mathbf{2.4000173}$. Converging to $12/5$ from above.
   With 3, $\xi(\psi)=12/5$ exactly and $\chi(\psi)\le2$, so $\Xi(2)\ge12/5$.
5. **The multiplicativity input is legitimate.** Bravyi--Browne--Calpin--Campbell--Gosset--Howard,
   arXiv:1808.00128, **Proposition 1**: $\xi(\bigotimes_j\psi_j)=\prod_j\xi(\psi_j)$ for *any*
   collection of states each on **at most three qubits** (`literature/sources/txt/1808.00128.txt`,
   lines 255--265 and 2371). $\psi$ is a $3$-qubit state, so the hypothesis is met exactly — this is
   the one place where a $4$-qubit witness would have failed, and it does not arise.
   (The later "stabilizer extent is not multiplicative" results concern larger factors and do not
   touch this.)
6. Hence $\Xi(2^m)\ge\xi(\psi^{\otimes m})=(12/5)^m=(2^m)^{\log_2(12/5)}$ and, by monotonicity of
   $\Xi$, $\Xi(r)\ge\tfrac5{12}r^{1.26303}$ for all $r$.

**Verdict: Confirmed, and it should be relabelled Proved.** The only correction is cosmetic: the
clean inequality $\Xi(r)\ge r^{1.263}$ holds on the nose only along $r=2^m$; in general there is the
constant $5/12$. So R23's Prop. 20 and the exclusion of a universal constant conditioning bound
**stand**; nothing reopens.

*Caveat not about $\Xi$:* Prop. 20's step $\Lambda^+(r)\le r/\Xi(r)$ needs the optimal decomposition
of the extremal $\psi$ to be an admissible configuration for $\Lambda^+$ (independent unit stabilizer
states with distinct supports). Independence is automatic; the distinct-support normalisation is
R23's Theorem 19, which I have not re-derived.

---

## 2. R15 (`15-tiles.md`), the tile material

### 2.1 Lemma L / Corollary L1 — **Confirmed**

Re-derived independently. Restriction to $\{x_w=1\}$ is the projector $\bra1_w\otimes I$ followed by
discarding qubit $w$; it sends stabilizer states to stabilizer states or $0$, so applying it to any
decomposition gives $\chi(\Pi\psi)\le\chi(\psi)$. And
$\Psi_E\!\restriction_{x_w=1}=\sum_{e\ni w}\delta_{\mathbf 1_{e\setminus w}}=\Psi_{E_w}$,
$\Psi_E\!\restriction_{x_w=0}=\Psi_{E-w}$. Link of $K^{(k)}_n$ is $K^{(k-1)}_{n-1}$, deletion is
$K^{(k)}_{n-1}$, giving $\chi(D^n_k)\ge\max\{\chi(D^{n-1}_{k-1}),\chi(D^{n-1}_k)\}$ and
$\chi(D^8_3)\ge\chi(D^7_2)$. No gap. This is the item most other things rest on and it is clean.

### 2.2 The tile identities T1, T3, T4 — **Confirmed exactly**

`scripts/r26_tiles.py tiles`, `logs/r26_tiles.log`. Built term by term in **exact Gaussian-rational
arithmetic** and checked against the target with an independently written stabilizer certificate
(support is an affine flat; modulus constant; phase ratios powers of $i$; the $\mathbb Z_4$ phase
function equals linear $+\,2\times$quadratic, i.e. all third derivatives vanish):

| tile | $k$ | qubits | $\lvert E\rvert$ | terms | all certified stabilizer | residual |
|---|---|---|---|---|---|---|
| T1 $=K_6+$pendant | 2 | 7 | 16 | 3 (dims 5,5,1) | yes | **exactly 0** |
| T3 $=D^7_3+$pendant triple | 3 | 8 | 36 | 3 (dims 6,6,1) | yes | **exactly 0** |
| T4 $=D^8_4$ | 4 | 8 | 70 | 3 (dims 7,7,1) | yes | **exactly 0** |

So $\mathrm{eff}_3\ge12$ and $c^\ast_3\le1/12$; $\mathrm{eff}_4\ge70/3$. (The *exact* value
$\mathrm{eff}_3=12$ needs $\chi(D^7_3)=3$, which is R5's and which I did not re-derive — R20's flag
[F-19] says the same. $\chi(D^8_4)=3$ needs only $\lceil(n-k+1)/2\rceil=3$, which is fine.)

### 2.3 Propositions T1 and T2 — **Confirmed**

T1. ($\le$) is subadditivity plus an $H$-decomposition of $K^{(k)}_n$ with $o(\binom nk)$ leftover,
and $\chi(\Psi_{H'})=\chi(\Psi_H)$ under relabelling and $\ket0$-padding. **Note the citation is
stronger than needed**: only an *approximate* decomposition is used, which is the Frankl--Rödl /
Pippenger--Spencer nibble, not Keevash. Nothing wrong, but the paper should cite the nibble as the
operative input (it already lists `\cite{Rodl}`). ($\ge$) is $H=K^{(k)}_n$; the two bounds squeeze,
so the limit exists and equals $1/\sup_H\mathrm{eff}_k$.

T2. $\Psi_{H_1\ast H_2}=\Psi_{H_1}\otimes\Psi_{H_2}$ (disjoint vertex sets; $e_1,e_2\mapsto
e_1\cup e_2$ is a bijection onto $E(H_1\ast H_2)$), $\chi$ submultiplicative, so
$\mathrm{eff}_{k_1+k_2}\ge\mathrm{eff}_{k_1}\mathrm{eff}_{k_2}$ and $\sup$ of the product is at most
the $\sup$, giving $c^\ast_{k_1+k_2}\le c^\ast_{k_1}c^\ast_{k_2}$. Arithmetic re-checked:
$c^\ast_1=1/2$ ($\sup_n n/\lceil n/2\rceil=2$), $c^\ast_2\le3/16$, hence
$c^\ast_4\le9/256$ ($T_1\ast T_1$: $|E|=256$, $\chi\le9$, $\mathrm{eff}=256/9=28.\overline4$),
$c^\ast_5\le1/64$ ($T_1\ast$T3: $576/9=64$), $c^\ast_6\le27/4096$ ($4096/27=151.7$). All correct.

### 2.4 Lemma A' — **Confirmed**

Re-derived: for $b\in S$ and $u$ in the direction space, $\lvert b+u\rvert=\lvert b\rvert=k$ forces
$\lvert u\wedge b\rvert=\lvert u\rvert/2$, so $u\mapsto u\wedge b$ is injective on $U$ and
$\dim U\le k$; at $\dim U=k$ it is onto and the basis is $k$ disjoint transpositions, i.e. a box.
(Sanity check on the converse direction: the "obvious" $4$-dimensional flat
$\{a_1,b_1\}\times\{a_2,b_2\}\times\{a_3,b_3,c_3,d_3\}$ inside $W_3$ is *not* a flat — $u_3+u_4$
leaves the layer — so the lemma is not vacuously escaped.)

### 2.5 Theorem E / `prop:rank2` — **Confirmed with a corrected proof**

**A step of the published proof is false.** Dicke paper line 871 (and R15 §5):

> "Since $E$ lives on at most $d+1$ vertices, also $\lvert E\rvert\le\binom{d+1}k$."

A $k$-uniform hypergraph whose affine hull has dimension $d$ need **not** live on $\le d+1$ vertices.
Counterexamples: the $4$-cycle ($k=2$, $d=2$, $4$ vertices, $4>\binom32=3$ edges); $K_{2,3}$
($k=2$, $d=3$, $5$ vertices); the box $W_2^{\otimes3}\subseteq W_3$ ($k=3$, $d=3$, $6$ vertices,
$8>\binom43=4$ edges). The correct statement for graphs is: a connected graph on $v$ vertices has
affine-hull dimension $v-2$ (bipartite) or $v-1$ (non-bipartite), and with $c$ components
$d=\sum_id_i+(c-1)$, so $v\le d+c+1$.

**Theorem E survives**, and I re-ran its case analysis with the corrected bound:
$\rho=0$ needs $N=2^{2h-1}\pm2^{h-1}$ edges with hull dimension $2h$; at $h=3$ the surviving value
$N=28$ would need $c=1$, $v=8$, i.e. $K_8$, whose hull dimension is $7\ne6$ — excluded; at $h=2$ the
only solution is $K_5$ ($v=6$ bipartite gives at most $9<10$ edges). $\rho=1,2$ unchanged.

**The "common support" hypothesis can also be dropped, which is what the paper claims but does not
prove.** R15 §5 and the paper's `eq:rank2shape` both assume $s_1,s_2$ have the same support flat $A$;
the statement "$M_2(2)=10$ on any number of vertices" needs the general case. I closed it:

* Write $A_1,A_2$ for the two supports and $B=A_1\cap A_2$. On $A_1\setminus A_2$ the value is
  $c_1s_1$, of constant modulus and equal to $0$ or $1$, hence $\equiv1$; so
  $A_1\setminus B\subseteq W_2$ and $\lvert c_1\rvert=1$ (symmetrically for $A_2$).
* Every $\vec B$-coset in $A_1\setminus B$ is a flat inside $W_2$, and the union of any two of them
  is again a flat; with Lemma A this forces $\dim A_i\le3$, so $\lvert A_i\rvert\le8$.
* **On $B$ the value is all-or-nothing.** $u+v=1$ with $\lvert u\rvert=\lvert v\rvert=1$ forces
  $u=e^{\pm i\pi/3}$, while $u+v=0$ forces $v=-u$; stabilizer amplitude ratios are powers of $i$ and
  $-e^{2i\pi/3}$ is not one, so the two cannot coexist on $B$. If $B\subseteq E$ then
  $A_1\subseteq W_2$, $\dim A_1\le2$ and $\lvert E\rvert\le7$.
* So $\lvert E\rvert=16-2\lvert B\rvert$, and $\lvert E\rvert\ge11$ forces $\lvert B\rvert\in\{1,2\}$.
  $\lvert B\rvert=1$ needs a $3$-flat with $7$ weight-$2$ points: impossible, both by a degree count
  ($\mathbf 1_{\{x_0\}}$ has degree $3$ on $\mathbb F_2^3$, but a stabilizer phase is
  linear $+\,2\cdot$quadratic) and by exhaustion below.
  $\lvert B\rvert=2$ needs two *distinct* $3$-flats, each with exactly $6$ weight-$2$ points, with
  the same junk pair $B$ and meeting only in $B$.
* **Exhaustion** (`r26_tiles.py thmE`, `logs/r26_thmE.log`): over all $3$-flats spanned by weight-$2$
  points on $\le8$ vertices — and $8$ suffices, since each $A_i\setminus B$ lies on $\le5$ vertices
  and $B$'s support is shared — the weight-$2$ counts are $4$ ($7665$ flats), $5$ ($1260$), $6$
  ($630$); **never $7$**, and the $630$ split into junk type $\{0,4\}$ ($70$) and $\{4,4\}$ ($560$).
  **Zero admissible pairs.** Hence $\lvert E\rvert\le10$ unconditionally, with $K_5$ the unique
  extremal (the other splittings of $10$ need a $3$-flat with $7$ edges).

**Verdict: the theorem is true as stated; the proof in `writeup/dicke/main.tex` has one false lemma
and one missing case.** Both should be repaired before circulation.

### 2.6 Theorem F / `thm:rank2k3` ($M_3(2)=20$) — **Gap**

The same false vertex bound is load-bearing here, and here it is *not* repairable by the same trick.
The paper's proof runs $\lvert E\rvert=N2^\rho\le\binom{\rho+2h+1}3$ over $(\rho,h)$; with the bound
withdrawn, **nothing excludes $h\ge4$** ($\rho=0$, $h=4$, $d=8$, $\lvert E\rvert\in\{120,136\}$;
$\rho=1$, $h=4$, $\lvert E\rvert\in\{240,272\}$; etc.), and the two surviving candidates $24$ and $28$
are excluded only after the assertion "both have $d=6$ and live on at most seven vertices", which is
exactly the false step (R20's flag [F-16] repaired the $56$ case but kept this one).

**The conclusion is nevertheless right for $v\le9$, which I checked exhaustively.** Script
`r26_m3.py`, logs `r26_m3_v8.log`, `r26_m3_v9.log`. The reduction I used: a common-support rank-$2$
tile is $E=\{x\in A:Q(x)=1\}$ and one may take $A=\mathrm{hull}(E)$, so $\vec A\le V_{\rm even}(v)$
and $A=x_0+U$ with $x_0\in W_k$. Enumerating every subspace $U\le V_{\rm even}(v)$ and every coset,
and solving over $\mathbb F_2$ for the quadratics vanishing off $A\cap W_3$ (then enumerating that
nullspace exactly):

* $v=8$, $d=4,\dots,7$, **all $105\,411$ flats**: maximum $\lvert E\rvert=\mathbf{20}$, attained by
  $D^6_3$ ($d=5$).
* $v=9$, $d=5,\dots,8$, **all $820\,931$ flats**: nothing with $\lvert E\rvert\ge21$ at all.

So $M_3(2)=20$ for $v\le9$, and the paper's *statement* is very likely correct; but as written it is
proved only modulo a false lemma. Either restore a correct vertex bound or state the theorem for
bounded $v$ with the computation attributed.

---

*(sections 3--5 below: R19, R23, R24, R22 — see the verdict table)*

---

## 3. R19 (`19-eta-vs-eps.md`)

### 3.1 `thm:desc`, `cor:desc`, `thm:etastar` (Theorems 3, 5, 4) — **Confirmed**

Re-derived all three independently; I found no gap.

* **Theorem 3 (greedy, the lower bound).** $\dim V_i\ge n-(i-1)$ because each $q_j^\perp$ cuts
  codimension $\le1$ out of the Lagrangian $L_i$ (dimension $n$); $q_i\notin\langle q_1,\dots,
  q_{i-1}\rangle$ is possible as soon as $\dim V_i>i-1$, i.e. $i\le\lceil n/2\rceil$. $M$ is isotropic
  by construction ($q_j\in q_i^\perp$ for $i<j$) and $q_1,\dots,q_t$ is a basis, so $\varepsilon$ may
  be set freely on it. Correct.
* **Theorem 5 (description length, the upper bound).** Kill half: $\Pr[L\cap M\ne0]\le(2^t-1)/(2^n+1)$
  — I re-derived the underlying count, $\#\{\text{Lagrangians}\ni q\}/\#\{\text{Lagrangians}\}
  =N_{n-1}/N_n=1/(2^n+1)$ with $N_n=\prod_{k\le n}(2^k+1)$ — then $\binom rkp_0^k$ and a union bound.
  Merge half: $1/N_{n-t}\le2^{-(n-t)^2/2}$ since $N_m\ge2^{m(m+1)/2}$, and the condition
  $(1-\epsilon)^2/2>2\epsilon$ is exactly $\epsilon<3-2\sqrt2=0.1716$, so $\epsilon\le1/6$ is inside it
  with room. The pushforward-is-uniform step is right (the stabiliser of $M$ surjects onto
  $\mathrm{Sp}_{2(n-t)}$ by Witt, which is transitive on Lagrangians), and only an *upper* bound on
  the merge probability is needed, so conditioning on survival is harmless.
* **Theorem 4 / `thm:etastar`.** The two bounds combine as claimed. The "$\iff$" should be read as a
  threshold: $r<n\Rightarrow\eta^\ast>\epsilon$, and $\eta^\ast>\epsilon\Rightarrow r<2n/(1-\epsilon)$;
  in the window between there is no statement. The paper's $\Theta$-phrasing is fine.
* The one thing to keep in view (R19 states it, §(C)): the adversary is a *random* configuration, so
  the barrier is about configuration-universal families, not about the configurations that actually
  arise as optimal decompositions of $D^n_k$. That caveat is in the file and in the paper.

### 3.2 Theorem R5$'$ and Corollary R5$'$.1 — **Confirmed**

$\nu^2=\langle\hat\psi,\Pi\hat\psi\rangle=2^{-t}\sum_{q\in M}\pm\widehat\psi(q)$ for a projector;
$|\widehat\psi(q)|\le1$ on $M\cap L_Z$ gives $2^{d_Z-t}$. For $q=(a,b)$, $a\ne0$: $|y+a|=|y|=k$
forces $|y\wedge a|=|a|/2$, so $|a|=2m$ is even with $m\le k$ and
$|S_k\cap(S_k+a)|=\binom{2m}m\binom{n-2m}{k-m}$; the ratio to $\binom nk$ is
$\binom{2m}m\frac{k!}{(k-m)!}n^{-m}(1+o(1))$, **maximised at $m=1$** with value $2k(n-k)/(n(n-1))
\to2k/n$. I checked $m=2$ gives $\Theta(k^2/n^2)$, so the maximum really is at $m=1$ and $c_k\to2k$.
The corollary's two implications are immediate. The replacement is correct and the withdrawn
clause (ii) is indeed false.

### 3.3 Proposition 6$'$ / `prop:deletion` — **Confirmed** (with one wording flag on R19's own file)

$\pi_S\delta_x=\delta_{x|_{S^c}}$; $\pi_SW_m=W_{m-t_A}+t_A\delta_0$; rays
$(m-t_A+1)(m-t_B+1)$; $\eta=1-(1-\epsilon)^2+O(1/m)$; restriction to $\{|x_A|,|x_B|$ odd$\}$ is a
stabilizer-preserving projection killing both $\delta_0$'s and leaving $W_{m-t_A}\otimes W_{m-t_B}$,
so the fractional cost is exactly $\epsilon$ and $\alpha=2$. All correct, including part (ii) for
$D^n_k$ ($\pi_SD^n_k=\sum_j\binom t{k-j}D^{n-t}_j$, $\sum_{j\le k}\binom{n-t}j$ rays).

**Flag (R19's file only, not the paper).** R19's summary calls this "$\alpha=2$ *against an
optimal-length decomposition*", which contradicts its own parenthetical two lines later
($r=m^2$ is the one-point length, not the record $\lceil m/2\rceil^2$) and would, if true, prove
$\chi(W_m\otimes W_m)=\Omega(m^2)$. **The Dicke paper states it correctly** (`prop:deletion` plus the
paragraph at line 1046: it is *not* a proof, because `cor:selfdefeat`(i) asks for the loss fraction
against *every* decomposition). Only R19's own summary sentence needs fixing.

### 3.4 Theorem 12.3 / the path basis — **Confirmed with a corrected proof**

* The $v_i=\tfrac1{\sqrt2}(\delta_{x_i}+\delta_{x_{i+1}})$ **are** unit stabilizer states (indicator
  of a $2$-point flat, equal phases — certified by the same test as §2.2), they **are** independent
  (triangular in the $\delta_{x_i}$) and they span $\mathcal B^n_2$, so this is an optimal-length
  decomposition of a generic $\psi$. $\xi(\psi)\le d$ is right: the point-mass decomposition has
  $\lVert c\rVert_1^2\le d\lVert c\rVert_2^2=d$.
* **The one unjustified step** is in `writeup/dicke/main.tex` line 804: "altering one entry by a
  bounded amount changes this only by a constant factor". Weyl's inequality gives only an *additive*
  $|2^{-1/2}-\tfrac12|\cdot2\approx0.41$, which is useless against $\Theta(d^{-2})$.
  **The conclusion is nevertheless true**, and here is the missing argument (upper bound is all that
  is needed): the eigenvector of $I+\tfrac12A(P_d)$ for the least eigenvalue is
  $u_j=(-1)^j\sin\frac{j\pi}{d+1}$, with $u_{d-1},u_d=O(1/d)$ and $\lVert u\rVert^2=(d+1)/2$, so the
  rank-$2$ perturbation contributes $u^{\!\top}\Delta u/\lVert u\rVert^2=O(d^{-3})$ and
  $\lambda_{\min}(G)\le(1-\cos\tfrac\pi{d+1})+O(d^{-3})=\Theta(d^{-2})$.
  Numerically (`r26_misc.py`, `logs/r26_misc.log`): $\lambda_{\min}(G)/(1-\cos\frac\pi{d+1})\to1/4$,
  and $\lambda_{\min}(G)\cdot d\to0$ ($0.0015$ at $d=800$), so $\lambda_{\min}\xi\le\lambda_{\min}d
  =o(1)$ and R23's Theorem 1 is genuinely vacuous here. Verdict: true, proof to be repaired.

---

## 4. R23's Corollary 7.1 — **Confirmed**

Two things to check and both hold.

1. **"Distinct stabilizer rays overlap at most $2^{-1/2}$", unconditionally.** True: two stabilizer
   states have $|\langle s,t\rangle|^2\in\{0\}\cup\{2^{-j}\}_{j\ge0}$ and $j=0$ only for equal rays.
   Verified exhaustively on $3$ qubits over the complete $1080$-ray set: the only values are
   $0,\ 2^{-3/2},\ 2^{-1},\ 2^{-1/2}$, maximum exactly $2^{-1/2}$ (`logs/r26_misc.log`). Hence a
   Gram matrix whose overlap graph has components of size $\le2$ is block diagonal with
   $\lambda_{\min}\ge1-2^{-1/2}$, i.e. $\kappa=1-2^{-1/2}$, and it is attained.
2. **The robustness factor.** The route is through the *extent*, not through $F$ of the approximant
   — which matters, because $F(\hat\phi)\le(\sqrt{F(\psi)}+\delta)^2/(1-\delta)^2$ is useless
   ($\delta$ dominates $\sqrt F\to0$). The correct chain is
   $\lVert\phi\rVert_{\mathrm{St}}\ge|\langle\psi,\phi\rangle|/\max_s|\langle s,\psi\rangle|
   \ge(1-\delta)/\sqrt{F(\psi)}$ by duality, then normalising by $\lVert\phi\rVert\le1+\delta$:
   $\xi(\hat\phi)\ge\big(\frac{1-\delta}{1+\delta}\big)^2/F(\psi)$. Combined with
   $r\ge\lambda_{\min}(G)\xi$ this is exactly the stated bound. Correct.

Independence of the terms is automatic in the $2$-clustered class ($\lambda_{\min}\ge1-2^{-1/2}>0$),
so Theorem 1's hypothesis is not an extra assumption. No gap.

---

## 5. R24's Theorem A — **Confirmed; but the REPORT's word "explains" is too strong**

**The theorem is correct.** I re-derived it. For $c\in\{0,\pm1,\pm i\}^m\setminus0$ the hyperplane
$H_c=\{a\in L:\sum_ic_ia_i=0\}$ is spanned by $\{s_j:j\notin\mathrm{supp}\,c\}$ together with
$\{c_{i_1}^{-1}\}$-scalings of $s_{i_1}+i^ts_{i_2}$ for consecutive elements of $\mathrm{supp}\,c$ —
exactly $m-1$ stabilizer states, using the pencil property and the fact that
$-c_{i}/c_{j}\in\{\pm1,\pm i\}$ — so $H_c\subseteq\Sigma_{m-1}$. Any $F$ vanishing on $\Sigma_{m-1}$
therefore has $F|_L$ divisible by the irreducible linear form $\ell_c$; two $c$'s give proportional
forms iff they differ by a scalar, which must lie in $\{\pm1,\pm i\}$, i.e. iff they are in the same
$i^{\mathbb Z}$-orbit. There are $(5^m-1)/4$ orbits, $F|_L\ne0$ because $F(\psi)\ne0$, hence
$\deg F\ge\deg F|_L\ge\tfrac14(5^m-1)$. Also checked: $m$ computational basis states are a pencil
family ($e_x+i^te_y$ is a stabilizer state, support a $1$-flat).

**The arithmetic of the correspondence, which is what the coordinator asked about.** Theorem A at
rank $m$ bounds the certificate degree for $\Sigma_{m-1}$, so it should be read against
$\beta_{m-1}$, not $\beta_m$:

| $m$ | $\tfrac14(5^m-1)$ | R18's measurement | relation |
|---|---|---|---|
| $2$ | $6$ | $\beta_1=6$ | **exact match** |
| $3$ | $31$ | $24<\beta_2(2)\le101$ | consistent, and *improves* R18's lower bound $24\to31$ |
| $4$ | $156$ | $\beta_3(2)=1500$ | consistent, but a factor $9.6$ short |

So the indexing is right and nothing is wrong, but $6,31,156$ does **not** explain $6,>24,1500$: it
explains the first entry, sharpens the second, and is far from the third. R24's own file says this
("the bound is correct but not tight once $L$ carries stabilizer states beyond the pencils"; the
$156$ pencil hyperplanes are a subset of the $1500$). **`REPORT.md`'s sentence "$\tfrac14(5^m-1)=
6,31,156$ **explains** R18's measured explosion $6,>24,1500$" should be weakened** to "matches at
$m=2$, sharpens $m=3$, and is a valid but loose lower bound at $m=4$".
(Cor. A.2's "$\rho\ge500$ at $m=4$" comes from R18's measured $1500$, not from Theorem A, which
would give only $\rho\ge52$; R24 attributes this correctly but the two numbers sit in one sentence.)

---

## 6. R22 (`22-robust-dicke.md`)

### 6.1 Corollary 10.2 — **Confirmed, and the caveat is stated correctly**

$\lVert P_S\psi\rVert^2\le\lVert\Pi_U\psi\rVert^2=|L\cap U|/N$ for flat $\psi$; with R22's own
Theorem 1 ($\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$) this gives $|L\cap U|\ge N(1-\delta^2)$,
and then $|L\cap U|\le Mb$ with $b=\max_l|A_l\cap L|$. The hypothesis I was asked to check *is*
stated with the right variable and **the caveat that $b$ is not automatically bounded is present and
explicit** (the even-weight subspace contains all of $W_2$, so $b$ can be $\binom n2$).

### 6.2 Lemma 10.3 and Theorem 10.4 — **Confirmed**

Lemma 10.3: $|\langle s,\mathbf 1_{E_n}\rangle|\le b2^{-d/2}\le b2^{-(b-1)/2}=h(b)$ with
$h=1,\sqrt2,\tfrac32,\sqrt2,\tfrac54,\tfrac3{4}\sqrt2,\dots$; the maximum is $3/2$ at $b=3$ only, so
$d=2$ and $A$ is the odd-weight plane on $I$; the three phases must agree, and an affine
$\mathbb Z_4$ function on $\mathbb F_2^2$ vanishing at $00,10,01$ has zero linear part, leaving only
$\epsilon=\pm1$ at $11$. Correct. $A_I\cap A_J=\{e_i:i\in I\cap J\}$ (as $|p_I|=3$ and $p_I=p_J
\Rightarrow I=J$) with value $+\tfrac12$ on both, so the signs drop out; $G=\tfrac14(I+H)$, $v=\tfrac32
\mathbf 1$. Correct.

Theorem 10.4: $G\succeq\tfrac14I$ so $G^{-1}$ exists for every family (no independence hypothesis
needed). $v^{\!\top}G^{-1}v=9S$ with $S=\mathbf 1^{\!\top}(I+H)^{-1}\mathbf 1>0$, and
$S=\lVert x\rVert^2+\lVert\Gamma x\rVert^2$ is an identity, not an inequality. **Both Cauchy--Schwarz
steps are right**: $S\le\sqrt M\lVert x\rVert$; and $\sum_{i\in U}(\Gamma x)_i=\sum_l|I_l|x_l=3S$
with $|U|\le3M$ gives $\lVert\Gamma x\rVert^2\ge9S^2/|U|\ge3S^2/M$. Hence $S\le M/4$ and
$\lVert P_V\mathbf 1_{E_n}\rVert^2\le\tfrac94M$. **The equality analysis is also right**: equality in
the first forces $x\propto\mathbf 1$, in the second forces $\Gamma x$ constant on $U$ *and*
$|U|=3M$, i.e. the $I_l$ pairwise disjoint; conversely disjointness gives $H=3I$, $x=\tfrac14\mathbf1$,
$S=M/4$. No gap.

### 6.3 Proposition 19.1 / Corollary 19.3 — **Confirmed**

Both ingredients check out. Lemma 4.1 in the form $|A\cap L_k|\le\sqrt{\rho_k}2^{\dim A/2}$ is the
definition of $\rho_k=\max_A|A\cap L_k|^22^{-\dim A}$, and I recomputed $\rho_k$ exactly
(`r26_misc.py`): $\rho_2=225/32$ at $m=6$, $\rho_3=225/8$ at $m=10$, $\rho_4=511225/4096$ at $m=13$
— matching R22's numbers, including $\sqrt{\rho_2}=15/\sqrt{32}=2.65165$ and $0.37712$. The chain
$\binom nk(1-\delta^2)\le|L_k\cap U|\le\sum_l|A_l\cap L_k|\le\sqrt{\rho_k}\sum_l2^{d_l/2}\le
\sqrt{\rho_k}M2^{\bar d/2}$ is correct.

**Consistency check against the known upper bounds** (this is the test that would have caught a
constant error): at $\delta=0$ the bound must not exceed the tile construction.
$k=2$: R15's T1 gives $\chi(D^n_2)/\binom n2\to3/16=0.1875$ with $\bar d\le5$, against Prop. 19.1's
$1/(\sqrt{\rho_2}2^{5/2})=0.0667$ — consistent, factor $2.8$ of room.
$k=3$: T3 gives $1/12=0.0833$ with $\bar d\le6$, against $1/(\sqrt{\rho_3}2^3)=0.0236$ — consistent,
factor $3.5$. Neither is violated, and the margins are small enough that a wrong constant would have
shown up.

**And the claim that $\bar d=O(1)$ covers the programme's tables is right**, for a reason worth
stating: padding a tile with $\ket0$'s does not raise the affine dimension of its terms, so the
tiled decompositions of $D^n_k$ have $\bar d\le6$ or $7$ *uniformly in $n$*, even though each term's
support looks large inside its own tile.

---

## 7. The "incomplete dictionary" sweep (per the coordinator's second message)

The diagnostic — *does the search reproduce a value that is known analytically?* — applied to the
searches this round relies on:

* **My own $\Xi(2)$ computation:** the dictionary is provably complete ($1080=$ the exact $3$-qubit
  stabilizer count), and the LP reproduces $12/5$ from above. Passes.
* **R15's negatives are exhaustions, not local searches** (`r15_klayer.py` sweeps all $2^{22}$
  quadratics on $V_{\rm odd}(7)$ and all $2^{21}$ on $V_{\rm odd}(8)$), so the failure mode does not
  apply; and my own independent exhaustion above reproduces $M_3(2)=20$ and T3's $\mathrm{eff}_3=12$.
* **R15's $\chi(D^8_3)\ge5$ *is* a local search** (`r15_stabpursuit.py`), and R15 applied exactly the
  right diagnostic: it calibrated on $\chi(D^6_3)=2$ and found it on iteration 1 with all terms
  certified. It is labelled heuristic and nothing depends on it. Passes, at the strength claimed.
* **R15's `bip_pursuit` bug** (round 6) is the same failure mode in its most dangerous form —
  a search returning an *uncertified* answer — and it is correctly logged and quarantined.
* **R22's §7 and §11 annealing tables** are flagged by R22 itself (§16.5) and by the coordinator; I
  did not re-run them. **They should be treated as unverified until re-run with the Lemma 14.1
  dictionary**, since the failure mode there under-reports the quantity being maximised, which is
  exactly the direction that fakes a "no violation" result.
* **Not checked by me:** R16's $S(10)$ certificates, R23's Theorem 19 (straightening) and R22's
  Lemma 16.1 (the Dickson cross-class $2^{-r}$ bound, where $r$ must be read as *half* the rank of
  the polar form of $Q-Q'$ for "$\le\tfrac12$" to be right — it is, but I did not re-derive the
  Gauss-sum step).

---

# Second sweep

| # | item | route | verdict |
|---|---|---|---|
| 18 | Theorem 19 (straightening), exact case | R23 | **Confirmed** |
| 19 | Theorem 19, the $\xi(\psi)$ factor at $\delta>0$ | R23 | **Gap** — proof gives only $1/F(\psi)$ |
| 20 | Corollary 19.1 (path basis repaired) | R23 | **Confirmed** ($\delta=0$) |
| 21 | Proposition 20 ($\Xi\le r/\Lambda^+$, $\Lambda^+\le r^{-0.263}$) | R23 | **Confirmed with a corrected statement** (holds along $r=2^t$) |
| 22 | Theorem 26 (pair straightening) | R23 | **Confirmed with a corrected proof** (one lossy step) |
| 23 | Theorem 27, Corollary 27.1, $\Lambda^+(2)=\tfrac12$ | R23 | **Confirmed** (exhaustive at $n=2$) |
| 24 | Lemma 16.1 (the Dickson step) | R22 | **Confirmed** |
| 25 | Corollary 16.2, "single class $\Rightarrow P_j\le M_j\rho$ exactly" | R22 | **Gap** (off by one term) |
| 26 | R16 $S(10)\le24$ and $\le27$ certificates | R16 | **Confirmed** |

## 8. R23's Theorem 19 (straightening)

### 8.1 Non-circularity, and the exact case — **Confirmed**

The quantifier order is right. $\Lambda^+(r)=\inf_V\max_{\mathcal S}\lambda_{\min}(G_{\mathcal S})$ is
a property of the stabilizer variety with no $\psi$ in it; the proof produces a *particular*
$r$-dimensional stabilizer-spanned $V$ (the span of an optimal decomposition of $\phi$, which is
independent, so $\dim V=r$ and $\phi\in V$) and then uses $\max_{\mathcal S}\lambda_{\min}\ge
\Lambda^+(r)$ for that $V$. No circularity. The resulting implicit inequality
$r\ge\Lambda^+(r)\cdot C$ is usable exactly as Prop. 20 uses it ($\Lambda^+(r)\ge\Lambda_0r^{-\beta}
\Rightarrow r\ge(\Lambda_0C)^{1/(1+\beta)}$).

**The passage from $\chi$ to $\chi_\delta$ is sound**, and the coordinator's worry about "optimal
decompositions all have the same length" does not bite: the proof never needs that for $\chi_\delta$.
It takes an optimal $\delta$-approximant $\phi$ (so $\chi(\phi)=\chi_\delta(\psi)=r$ *by definition*)
and then uses the *exact* statement for $\phi$, where "every optimal decomposition has length
$\chi(\phi)$ and is linearly independent" is trivially true.

### 8.2 **The $\xi(\psi)$ factor is a Gap at $\delta>0$**

Theorem 19 is stated as
$\chi_\delta(\psi)\ge\Lambda^+(\chi_\delta(\psi))\big(\frac{1-\delta}{1+\delta}\big)^2\xi(\psi)$
and proved by "apply Theorem 2". **But Theorem 2 delivers $1/F(\psi)$, not $\xi(\psi)$**, and since
$\xi\ge1/F$ the $\xi$-form is strictly stronger. Theorem 2's step (1) works because the dual witness
can be taken to be $y=\psi/\sqrt{F(\psi)}$, which has the *controlled* $2$-norm $1/\sqrt F$; for the
extent the optimal dual witness $y$ (with $\max_s|\langle s,y\rangle|\le1$ and
$\langle y,\psi\rangle=\sqrt{\xi(\psi)}$) satisfies only $\lVert y\rVert_2\le2^{n/2}$, and
$\lVert\phi\rVert_{\mathrm{St}}\ge\sqrt{\xi(\psi)}-\lVert y\rVert_2\delta$ is then vacuous at
constant $\delta$. The crude alternative $\lVert\psi-\phi\rVert_{\mathrm{St}}\le2^{n/2}\delta$ is
vacuous for the same reason.

**Corrected statement.**
$$\chi(\psi)\ \ge\ \Lambda^+\big(\chi(\psi)\big)\,\xi(\psi)\quad(\delta=0),\qquad
\chi_\delta(\psi)\ \ge\ \Lambda^+\big(\chi_\delta(\psi)\big)\Big(\tfrac{1-\delta}{1+\delta}\Big)^2
\frac1{F(\psi)}\quad(\delta>0).$$
Prop. 20's display must be corrected the same way ($\xi(\psi)^{1/(1+\beta)}\to F(\psi)^{-1/(1+\beta)}$).

**How much damage:** almost none where the programme uses it, and that should be said. On the Dicke
family $\xi(D^n_k)=\Theta_k(\binom nk)$ and $1/F(D^n_k)=\binom nk/c_k$ differ by a constant, so the
$\Omega_k(n^{k/(1+\beta)})$ conclusions are unaffected; $\ket T^{\otimes n}$ has
$\xi=1/F=2^{0.2284n}$ exactly (both multiplicative on one-qubit factors), so it too is unaffected.
**The one target where the two differ by a growing factor is the generic radius-$2$ ball state**
($\xi=\Theta(n^2)$ versus $1/F=\tilde\Theta(n)$) — and that is precisely where Corollary 19.1 is
applied. Fortunately Cor. 19.1 is an **exact-rank** statement ($\delta=0$), where the $\xi$ form is
proved, so **Corollary 19.1 survives intact**: $\mathcal V_n$ is a coordinate subspace, the point
masses are an orthonormal stabilizer basis of it, R19's Prop. 7 says every optimal decomposition
spans exactly $\mathcal V_n$, so $\lambda_{\min}=1$ and $\chi\ge\xi=\Theta(n^2)$. The path-basis
objection really is repaired.

### 8.3 Proposition 20 — **Confirmed with a corrected statement**

$\Xi(r)\le r/\Lambda^+(r)$ and $\Lambda^+(r)\le r^{-0.263}$: the derivation applies Theorem 19 at
$\delta=0$ to $\psi_\ast^{\otimes t}$, giving $\Lambda^+(r_t)\le r_t/\xi\le2^t/(12/5)^t=(2^t)^{-0.263}
\le r_t^{-0.263}$ where $r_t=\chi(\psi_\ast^{\otimes t})\le2^t$. **This proves the bound only along
the sequence $r_t$, not for every $r$**, because $\Lambda^+$ is not known to be monotone (extending
$V$ by an orthogonal stabilizer state does not obviously preserve the *best* conditioning, since a
basis of the larger space need not split). That is enough for the use the programme makes of it —
refuting a constant lower bound on $\Lambda^+$ — but "$\Lambda^+(r)\le r^{-0.263}$ for all $r$"
should be written "for infinitely many $r$", or monotonicity should be proved.
**My earlier caveat about distinct supports was mistaken and I withdraw it:** $\Lambda^+$ as defined
quantifies over stabilizer *bases*, with no distinct-support condition, so Theorem 19 needs nothing
of the sort.

## 9. R23's Theorems 26/27, $\Lambda^+(2)=\tfrac12$, and the shared Dickson step

### 9.1 The Dickson/Gauss-sum step (shared with R22's Lemma 16.1) — **Confirmed**

Both files state it with **$r$ (resp. $\rho$) equal to HALF the rank of the polar form**
(R23: "$2\rho=\mathrm{rank}$"; R22: "its bilinear form has rank $2r$"), and that reading is the
correct one. I re-derived it: split $\mathbb F_2^d=\mathrm{rad}\oplus W$ with $\dim W=2\rho$; over
the radical $R$ is affine and the character sum is $2^{d-2\rho}$ or $0$; over $W$ the level sets of a
nondegenerate quadratic have sizes $2^{2\rho-1}\pm2^{\rho-1}$, so the sum is $\pm2^{\rho}$. Total
$2^{d-\rho}$ or $0$, i.e. normalised overlap $2^{-\rho}$, and $\rho\ge1$ unless $R$ is affine (a
quadratic with vanishing polar form *is* affine over $\mathbb F_2$). **So neither route breaks**, and
the "$\le\tfrac12$" is right.

*One bookkeeping slip in R23's case (b),* harmless: with $s=2^{-d/2}i^{\ell}(-1)^{Q}$ and
$\ell,\ell'$ $\mathbb F_2$-valued, $i^{\ell'-\ell}=i^{a}(-1)^{\ell a}$ with $a=\ell\oplus\ell'$, so
the $R$ in the Gauss sum is $Q'-Q+\ell a$, not $Q'-Q$. Still quadratic, so nothing changes.

### 9.2 Theorem 26 — **Confirmed, with one lossy step that must be tightened**

Case (a) ($A\subsetneq A'$) is correct as written: $|A\cap A'|\le2^{d-1}$ when $A\not\subseteq A'$
gives $\le2^{(d-d')/2-1}\le\tfrac12$; equality at $2^{-1/2}$ forces $A\subseteq A'$ with $d'=d+1$ and
$q'-q$ constant on $A$; then $\langle s,s'\rangle=2^{-1/2}i^c$ and $w=s'-\langle s,s'\rangle s$ is
exactly $s'$ restricted to the coset $A'\setminus A$, which is a flat of dimension $d$ — a stabilizer
state orthogonal to $s$. I checked the constant: $\langle s,s'\rangle s(x)=s'(x)$ on $A$ exactly.

Case (b): **the displayed bound $|\langle s,s'\rangle|\le\sqrt2\,2^{-\rho}$ does not force $\rho=0$**
— at $\rho=1$ it reads $\sqrt2/2=2^{-1/2}$, i.e. equality is not excluded. The conclusion is
nevertheless right, and the fix is one line: $S_0$ and $S_m$ are **real** (sums of $\pm1$) and
$\tfrac{1+i}2,\tfrac{1-i}2$ are orthogonal directions in $\mathbb C$, so
$$|\langle s,s'\rangle|^2=\tfrac12S_0^2+\tfrac12S_m^2\ \le\ 2^{-2\rho},$$
whence $|\langle s,s'\rangle|\le2^{-\rho}$ and $2^{-\rho}\ge2^{-1/2}$ forces $\rho=0$. (Check: at
$\rho=1$ the true value is exactly $\tfrac12$, not $2^{-1/2}$.) Everything after that — $R$ affine,
$S_u=\pm\delta_{u,m'}$, $m'\in\{0,m\}$, $s'/s$ a function of $m\cdot z$, and the splitting
$\mathrm{span}(s,s')=\mathrm{span}(s|_H,s|_{A\setminus H})$ into two orthogonal stabilizer states —
is correct.

### 9.3 Theorem 27 and $\Lambda^+(2)=\tfrac12$ — **Confirmed**

The $\det G$ factorisation $\det G=\mathrm{vol}_2(s,s')^2\cdot\det G(\Pi_{V_2^\perp}s_3,\dots)$ is
standard and the second factor depends only on $V_2$, so the move multiplies $\det G$ by
$1/(1-\tfrac12)=2$; $0<\det G\le1$ by Hadamard bounds the number of moves. Corollary 27.1's
two-case lower bound is correct.

**Exhaustive verification of the value** (`r26_sweep2.py A`, `logs/r26_lambda2.log`). Over the
complete $2$-qubit dictionary (**60** rays, the exact count $2^2(2+1)(4+1)=60$), I enumerated **all
710 distinct $2$-dimensional stabilizer-spanned subspaces**, listed every stabilizer ray in each, and
maximised $\lambda_{\min}=1-|g|$ over bases: the minimum over subspaces is **exactly $0.5000000000$**.
The witness is as claimed: $\mathrm{span}(\delta_{00},\ket{+\!+})$ contains **exactly three**
stabilizer rays — $\ket{+\!+}$, $\tfrac12(-1,1,1,1)$, $\delta_{00}$ — with all six pairwise overlaps
$\tfrac12$. This is also the "reproduce a known optimum" check: the analytic value and the exhaustion
agree to all printed digits.

## 10. R22's Corollary 16.2 — **Gap (off by one term)**

Lemma 16.1(1)--(3) are correct (real reduction; $\{e_{Q,\ell}\}_\ell$ orthonormal for fixed $Q$;
cross-class overlap $2^{-r}$). **But the clause "a cluster with a single quadratic class is
*orthonormal*, so Theorem 2.2 applies and $P_j\le M_j\rho$ exactly" does not follow.** The original
(non-real) states of one class are *not* pairwise orthogonal: writing $\alpha_l=\ell_l\cdot z+c_l$,
$s_l=\tfrac{1+i}2e_{Q,0}+\tfrac{1-i}2(-1)^{c_l}e_{Q,\ell_l}$, so
$\langle s_l,s_{l'}\rangle=\tfrac12$ for $\ell_l\ne\ell_{l'}$ (both nonzero), and $2^{-1/2}$ against
$e_{Q,0}$ itself. Concretely at $d=1$, $Q=0$: $(1,1)/\sqrt2$ and $(1,i)/\sqrt2$ are in the same class
with overlap $2^{-1/2}$.

What the real reduction *does* give is $V_j\subseteq\mathrm{span}\{e_{Q,\ell}:\ell\in L\}$ with
$|L|\le M_j+1$ (all the states share $e_{Q,0}$), the latter orthonormal, hence
$$P_j\ \le\ (M_j+1)\,\rho\qquad\text{(single class)},\qquad P_j\le2M_j\rho\ \text{ in general.}$$
So the corrected clause is $(M_j+1)\rho$, not "$M_j\rho$ exactly". **Corollary 16.3 is unaffected**:
its sieve clusters consist of two genuinely *real* states $\mathbf 1_A$ and $(-1)^Q\mathbf 1_A$, for
which the Gram is what R22 computes, so the $D^6_2$ calibration $P=M\rho$ exactly is right. And the
conditional headline needs only $\mu=\Omega(1)$, so an off-by-one is not structural — but the word
"exactly" should go.

## 11. R16's $S(10)$ certificates — **Confirmed**

`r26_sweep2.py B`, `logs/r26_r16cert.log`. I expanded the block-weight kernels to full $2^{10}$
vectors myself ($S_5\times S_3\times S_2$ profile $(5,3,2)$, grid $6\times4\times3=72$, matching the
stored shape) and then checked, with my own structural stabilizer certificate rather than R16's:

| certificate | terms | non-stabilizer | rank | max Dicke-layer rel. residual | control |
|---|---|---|---|---|---|
| `r16_g5-3-2.npz` ($S(10)\le24$) | 24 | **0** | **24** | $2.2\cdot10^{-14}$ | $0.9885$ |
| `r16_g55.npz` ($\le27$) | 27 | 0 | 27 | $1.6\cdot10^{-14}$ | $0.9873$ |
| `r16_m10_27.npz` ($\le27$) | 27 | 0 | 27 | $5.8\cdot10^{-15}$ | $0.9891$ |

**On the coordinator's specific worry:** the fitted space *is* the whole symmetric subspace. I fitted
all **eleven** Dicke layers $D^{10}_0,\dots,D^{10}_{10}$, and separately confirmed that they are
linearly independent (rank $11=m+1=\dim\mathrm{Sym}_{10}$), so "all the Dicke layers" and "the whole
symmetric subspace" are the same condition here — that is the definition of $S(m)$. A random
non-symmetric control vector is *not* fitted (residual $0.99$), so the span is not trivially
everything. Hence $S(10)\le24$ and $c_{\rm sym}\le\tfrac1{10}\log_224=0.4584963$.
(I did not attempt to verify $S(15)\le147$ or the other values.)

## 12. Completeness of my own enumerations (as requested)

For the record, what was enumerated and why it is exhaustive.

* **`r26_xi2.py` (3-qubit dictionary).** Every affine subspace $A\le\mathbb F_2^3$ (built as span of
  every subset of $\mathbb F_2^3$, then every coset), and on each, every phase $i^{L(t)}(-1)^{Q(t)}$
  with $L\in\mathbb Z_4^k$, $Q\in\mathbb F_2^{\binom k2}$; deduped by ray (divide by the first nonzero
  entry). Every vector produced is a stabilizer state *by construction*, and the number of distinct
  rays is **exactly $1080=2^3\prod_{k=1}^3(2^k+1)$**, the known count — so the family is complete and
  duplicate-free. Same construction at $n=2$ gives exactly $60$.
* **`r26_tiles.py thmE` (Theorem E).** All $\binom{28}4=20475$ quadruples of weight-$2$ points on
  $8$ vertices, keeping those spanning a $3$-flat, deduped by the point set of the flat: $9555$
  flats. Completeness at $v\le8$ is forced by the structure, not assumed: a $3$-flat with $\ge6$
  weight-$2$ points is spanned by four of them, each $A_i\setminus B$ is a $6$-edge graph whose
  affine hull has dimension $3$ and therefore lives on $\le5$ vertices (connected: $d=v-2$ or $v-1$;
  a $2$-component split cannot reach $6$ edges at $d=3$), and $A_1,A_2$ share the support of $B$,
  which for the two junk types occupies $4$ vertices — so the union lies on $\le6$ vertices.
* **`r26_m3.py` (Theorem F's value).** A common-support rank-$2$ tile is a quadratic level set on
  $\mathrm{hull}(E)$, so its direction space is a subspace of $V_{\rm even}(v)$ and its base point may
  be taken in $W_k$. I enumerated **every** subspace $U\le V_{\rm even}(v)$ of each dimension $d$ by
  RREF (counts verified against the Gaussian binomials: $127,2667,11811,11811,2667,127,1$ for
  $d=1,\dots,7$ at $v=8$), **every** coset $x_0+U$ with $x_0\in W_3$ (deduped within each subspace by
  the minimal element — a flat determines its direction space, so there are no cross-subspace
  duplicates; an earlier run used a global key and undercounted, which is why the totals below are
  the corrected ones), and for each flat solved the $\mathbb F_2$ system {quadratics vanishing off
  $A\cap W_3$} exactly and enumerated its whole nullspace. Totals: **$105\,411$ flats at $v=8$
  ($d=4..7$)** and **$820\,931$ at $v=9$ ($d=5..8$)**. Maximum $|E|=20$ at $v=8$; nothing with
  $|E|\ge21$ at $v=9$. Dimensions $d\le3$ are excluded a priori ($|E|\le2^d\le8$). **This does not
  cover $v\ge10$**, which is exactly why item 8 stays a Gap rather than becoming a theorem.
* **`r26_sweep2.py A`.** All $\binom{60}2$ pairs of $2$-qubit stabilizer rays, deduped by the
  orthogonal projector onto their span: $710$ distinct $2$-dimensional subspaces, and for each, all
  $60$ rays tested for membership.

---

# Third sweep

| # | item | route | verdict |
|---|---|---|---|
| 27 | Theorem 4: $I(\Sigma_r(X_n))_d=0$ for $d\le2r$ | R29 | **Confirmed** |
| 28 | $\S1.2$, the refutation of $\Sigma_r\cap L=\Sigma^{\rm int}_r(L)$ | R29 | **Confirmed** |
| 29 | Theorem A ($G_3$, Kronecker, $\beta_{\mathcal A}\ge3.0759$) | R30 | **Confirmed** |
| 30 | Theorem C (top-scale $\Omega(r^{-2})$) | R30 | **Not checkable — the proof is not in the file** |
| 31 | Theorem 35 (monotonicity of $\Lambda^+$) | R23 | **Confirmed** (and it closes my $\S8.3$ caveat) |
| 32 | Proposition 39, Theorem 33 / Cor 33.1 | R23 | **Confirmed** |
| 33 | R27's measurement table, calibration | R27 | **Passes the diagnostic** |

## 13. R29's Theorem 4 — **Confirmed**, and the two flagged steps are both sound

I re-derived the whole proof. The two places the coordinator asked about are fine.

**(a) The count is exact, not off by one.** With $|K|=k$, $\deg\alpha=d$ and $p=k-r$:
$\sum_{j\in K}(\alpha_j-1)=d-k$ with all terms $\ge0$, so at most $d-k$ coordinates have
$\alpha_j\ge2$, hence at least $k-(d-k)=2k-d$ have $\alpha_j=1$; and
$2k-d\ge2k-2r=2p$ **is** exactly the hypothesis $d\le2r$, with equality iff $d=2r$. One also needs
$2p\le k$, i.e. $2(k-r)\le k$, which is $k\le2r$ — also available. The extreme case
$d=k=2r$ (squarefree top degree) has $2k-d=2r=2p=k$ and $R=\emptyset$: tight, and consistent.
$|R|=k-2p=2r-k\ge0$, and $C_\mu$ is spanned by $p+|R|=(k-r)+(2r-k)=r$ stabilizer states — exactly
$r$, not $r+1$.

**(b) The character argument isolates a single monomial, not a coset — and in fact it does not even
need the characters.** With the choice $\beta_{a_u}=2$ for all $u$ and $\beta_j=\alpha_j$ on $R$, the
fibre $\{\alpha':\alpha'\mapsto\beta,\ \mathrm{supp}\,\alpha'=K\}$ is already a **singleton**:
support $K$ forces $\alpha'_{a_u},\alpha'_{b_u}\ge1$, and $\alpha'_{a_u}+\alpha'_{b_u}=2$ then forces
both $=1$; on $R$ the exponents are read off directly. So the mod-$4$ reduction is never asked to
separate $\alpha'_{b_u}=1$ from $\alpha'_{b_u}=5$, which is the only way the coset could bite. (The
character step is still correct — characters of $(\mathbb Z/4)^p$ are independent — it is simply not
load-bearing at the $\beta$ that is used.)

Also checked: the base case ($\mathbb C^A\subseteq\Sigma_r$ for $|A|=r$, since it is spanned by $r$
basis states) is right; $e_x+i^te_y\in X_n$ for every $t$ is right (support a $1$-flat, on which a
$\mathbb Z_4$-linear phase realises all four values); the inductive hypothesis correctly kills every
monomial of support $\subsetneq K$; and the passage from "$I(\Sigma_r)_d=0$ for all $d\le2r$" to
"$\mathrm{cdeg}_r\ge2r+1$" is legitimate because $\Sigma_r$ is a cone, so an inhomogeneous $F$
vanishing on it has every homogeneous component vanishing on it.

**Independent computational spot-check** (`r26_sweep3.py A`, `logs/r26_r29thm4.log`). Rather than
trusting the argument alone I certified $I_d=0$ directly: over $\mathbb F_p$ with $p=65537$ and
$i\equiv256$ ($256^2=-1$), I built the full stabilizer dictionaries ($60$ rays at $n=2$, $1080$ at
$n=3$ — the exact counts, so complete), sampled honest points of $\Sigma_r$ as $\mathbb F_p$-random
combinations of $r$ stabilizer states, and computed the rank of the degree-$d$ Veronese:

| $(n,r,d)$ | monomials | rank mod $p$ | verdict |
|---|---|---|---|
| $(2,1,2)$ | $10$ | $10$ | $I_d=0$ |
| $(2,2,4)$ | $35$ | $35$ | $I_d=0$ |
| $(3,1,2)$ | $36$ | $36$ | $I_d=0$ |
| $(3,2,4)$ | $330$ | $330$ | $I_d=0$ |

Full column rank mod $p$ forces full rank over $\mathbb Q(i)$, so these are proofs, and they are
proofs in the direction the theorem claims.

**$\S1.2$ is also right, and it is exactly the failure mode the coordinator names.** R24 assumed
$\Sigma_r(X_n)\cap L=\Sigma^{\rm int}_r(L)$ — a statement about the ambient variety replaced by one
about an internal model. The counterexample is clean: for a quadratic $q$ with $q(0)=0$,
$\ket+^{\otimes n}-((-1)^{q(x)})_x=2\cdot\mathbf 1_{\{q=1\}}$ has $\chi\le2$ and lies in $L_S$ for
$S=\{q=1\}$, while neither summand lies in $L_S$. And R29 scopes the damage correctly: Theorem 4 is a
*lower* bound and enlarging $\Sigma_r$ only shrinks $I(\Sigma_r)$, so it is untouched; what dies is
any *upper* bound on $\mathrm{cdeg}_r(\psi;L)$.

## 14. R30's Theorem A — **Confirmed**; Theorem C — **not yet checkable**

**Theorem A (`r26_sweep3.py B`, `logs/r26_r30A.log`).** Every clause verified.
* $G_3$ is Hermitian, all three off-diagonal entries have modulus exactly $\tfrac12$ (scale $j=2\ge2$)
  and $2G_{ll'}$ is an $8$th root of unity, so $G_3\in\mathcal A_3$ genuinely.
* The characteristic polynomial step is right: for a gain $3$-cycle
  $\chi_A(\lambda)=\lambda^3-3\lambda-2\mathrm{Re}(\text{gain})$ (I re-derived the determinant), and
  $\lambda=2\cos\theta$ turns it into $\cos3\theta=\cos\phi$. Measured
  $\mathrm{eig}(A)=(-1.93185165,\,0.51763809,\,1.41421356)$, matching
  $2\cos\frac{\phi+2\pi t}3$ to all printed digits.
* $\lambda_{\min}(G_3)=0.034074173711=1-\cos\frac\pi{12}=1-\frac{\sqrt6+\sqrt2}4$ exactly, and
  $G_3\succ0$ (spectrum $0.0341,\ 1.2588,\ 1.7071$). Genuinely positive definite.
* Kronecker closure and multiplicativity: I verified both numerically *and* structurally —
  $G_3^{\otimes2}$ and $G_3^{\otimes3}$ have off-diagonal scales $\{2,4\}$ and $\{2,4,6\}$, all
  $\ge2$, all phases $8$th roots, so they remain in $\mathcal A$; and
  $\lambda_{\min}(G_3^{\otimes k})=\lambda_{\min}(G_3)^k$ to $10^{-12}$ ($1.161\cdot10^{-3}$ at
  $r=9$, $3.956\cdot10^{-5}$ at $r=27$), equal to $r^{-\beta_0}$ with
  $\beta_0=\log_3(1/\lambda_{\min})=3.075895$. (Multiplicativity is immediate anyway: the spectrum of
  a Kronecker product is the set of products, and both factors are positive.)
* **And the scoping is right.** The cycle gain is $e^{3i\pi/4}\notin\mu_4$ while $\sum_ej_e=6$ is
  even, so Proposition 1's parity rule is violated and $G_3$ is **not** a stabilizer Gram. R30 says
  this in the same breath as the theorem. So this refutes the *matrix* relaxation only — precisely
  the pattern to watch for, correctly flagged by its own author.

**Theorem C: I cannot check it.** `attacks/round7/30-zeta8.md` is 150 lines and ends at $\S4$ with
the sentence "That is what $\S5$ is for"; **$\S5$ does not exist yet**. Theorem C is asserted in the
summary (item 4) with the ingredients named — realification of the Hermitian $\mathbb Z[i]$-lattice
to an even $\mathbb Z$-lattice generated by $2r$ roots, then "even + generated by roots $\Rightarrow$
root lattice", then Fiedler plus an unbalanced-cycle lemma — but there is no proof in the file to
audit. The two steps you singled out (that the realification is an isometry with the right scaling,
and that the root-lattice classification is applied to a lattice that is genuinely even and genuinely
root-generated) are exactly where I would look, and I will look as soon as $\S5$ is written.
**Until then Theorem C should be labelled Sketch in `REPORT.md`, not Proved.**

## 15. R23's Theorem 35 and Proposition 39 — **Confirmed**

**Theorem 35 (monotonicity).** The padding argument is correct, and I note it **closes the caveat I
raised in $\S8.3$** (R23 has already recorded that). Two steps, both sound: (i) a stabilizer state of
$V\otimes\ket0$ is supported in $\mathbb F_2^n\times\{0\}$, and restricting to that hyperplane is a
stabilizer state of $V$, so $\Lambda^+(V\otimes\ket0)=\Lambda^+(V)$; (ii) in
$V'=(\tilde V\otimes\ket0)\oplus\mathbb C(\ket{+^{n+1}}\otimes\ket1)$, a stabilizer state with both
components nonzero has a support on which the last coordinate is a non-constant affine functional,
hence balanced, forcing $|\mathrm{supp}(u)|=2^{n+1}$ against $|\mathrm{supp}(u)|\le2^n$ — a genuine
contradiction. So every stabilizer basis of $V'$ is a stabilizer basis of $V$ plus the one extra ray,
which is **orthogonal** to all of them, giving $G'=G\oplus(1)$ and
$\lambda_{\min}(G')=\lambda_{\min}(G)$ (using $\lambda_{\min}(G)\le1$, which holds since
$\mathrm{tr}\,G=r$). Hence $\Lambda^+(r+1)\le\Lambda^+(r)$.

**Proposition 39.** Verified (`scratchpad/rig.py`, output in this file's log trail). $D_r$: the $r$
vectors $e_i-e_{i+1}$ ($i<r$) and $e_{r-1}+e_r$ have rank $r$ in $\mathbb C^r$ — the first $r-1$ span
the sum-zero hyperplane and the last has coordinate sum $2\ne0$ — so the span is the whole coordinate
space and the point masses are an orthonormal stabilizer basis, $\Lambda^+=1$. $A_r$: rank $r$ on
$r+1$ points, i.e. a hyperplane. Checked at $r=3,4,5,6,8,12,20$: ranks $r$ with $N=r$ and $N=r+1$
respectively, matching `r23_dynkin.log`. The straightening of $A_r$'s hyperplane to a "star"
$v_j=\tfrac1{\sqrt2}(\delta_{x_1}-\delta_{x_{j+1}})$ has $G=\tfrac12(I+J)$, spectrum
$\{\tfrac{r+1}2,\ \tfrac12^{(r-1)}\}$, so $\lambda_{\min}=\tfrac12$ exactly, as claimed. So both
Dynkin extremisers really do fail to be realisable — the admissibility/realisability gap is real.

**Theorem 33 and Corollary 33.1** also check out. The Schmidt step is right (a stabilizer state's
Schmidt vectors across any cut are stabilizer states and orthonormal, by Fattal et al., so Schmidt
rank $\ge2$ would put an orthogonal stabilizer pair in $V_1$). And the witness is genuine: over the
complete $1080$-ray $3$-qubit dictionary, $\mathrm{span}(\ket{000},\ket{+\!+\!+})$ contains
**exactly two** stabilizer rays, at overlap $2^{-3/2}=0.353553$, so it is rigid with
$\Lambda^+(V_\ast)=1-2^{-3/2}=0.6464466094$ and $\beta\ge\log_2(1/0.6464466)=0.6293969$.

## 16. R27's table — **the calibration diagnostic passes**

The check you asked for: R27's $r=2$ entry is $\Lambda^+(2)=0.500000$, labelled "exhaustive
$n=2,3,4$; Proved $=\tfrac12$", and its $r=3$ entry is exhaustive over all $561\,235$ spans at $n=3$.
So the search **does** reproduce the analytically known optimum, and it agrees to six digits with my
own independent exhaustion over all $710$ two-dimensional stabilizer-spanned subspaces at $n=2$
($\S9.3$). A further consistency check that the two routes pass together: R30's $G_3$ has
$\lambda_{\min}=0.0341\ll0.3170=\Lambda^+(3)$, and the reason is precisely that $G_3$ fails the
parity rule — so R27's exhaustive $r=3$ value and R30's matrix counterexample are compatible, and
their ratio is a measure of what realisability buys.

**One caveat on $r\ge4$, which I do not think is stated sharply enough.** $\Lambda^+$ is
$\inf_V\max_{\mathcal S}$. A heuristic outer search over $V$ gives an **upper** bound only; a
heuristic *inner* maximisation over bases gives a **lower** bound on $\max_{\mathcal S}$ for that
$V$, hence pushes the reported number **down**. At $r=4,5,6$ both loops are annealed, so the reported
values are not one-sided and "$\Lambda^+(r)r^2$ is increasing ($2.00,2.85,2.79,3.35,3.93$)" is a
statement about the search, not about $\Lambda^+$. It is fine as evidence — and the $r=2,3$ anchors
are exact — but the two papers quoting the table should say which entries are exhaustive ($r=2,3$)
and which are annealed ($r=4,5,6$, the last on a single seed).

---

# Fourth sweep

| # | item | route | verdict |
|---|---|---|---|
| 34 | Theorem C (top-scale $\Omega(r^{-2})$), Lemma 5 | R30 | **Confirmed** (one numerical slip, in the safe direction) |
| 35 | Theorem 9 (2-design cap on diagonal flattenings) | R24 | **Confirmed** |
| 36 | The unsoundness example at $S=W_2(5)$ | R24 | **Confirmed** |
| 37 | Theorem 20.1 (Bargmann quantisation) + the $n=4$ reduction | R22 | **Confirmed** |
| 38 | Theorem 20.3 (bad triangles straighten) | R22 | **Gap in the label** — sampled, not proved |
| 39 | Theorem D, Observation E | R30 | **Confirmed in substance; the witness is misdescribed** |

## 17. R30's Theorem C — **Confirmed**

I audited the two steps and then the passage to the constant. All correct.

**(a) The realification is an isometry with no rescaling.** $b(x,y)=\mathrm{Re}\,h(x,y)$ is symmetric,
$\mathbb R$-bilinear, positive definite, and $\mathbb Z$-valued on the basis
($b(v_l,v_{l'})=\mathrm{Re}\,M_{ll'}$, $b(iv_l,iv_{l'})=\mathrm{Re}(\bar i\,i\,M_{ll'})=\mathrm{Re}\,M_{ll'}$,
$b(v_l,iv_{l'})=-\mathrm{Im}\,M_{ll'}$). Evenness: for $x=\sum a_lv_l$,
$h(x,x)=\sum_l|a_l|^2M_{ll}+2\mathrm{Re}\sum_{l<l'}\bar a_la_{l'}M_{ll'}$, using $M_{l'l}=\overline{M_{ll'}}$;
both terms are in $2\mathbb Z$ because $M_{ll}=2$ and $\bar a_la_{l'}M_{ll'}\in\mathbb Z[i]$. So $L$ is
even, and $q(v_l)=q(iv_l)=2$: **all $2r$ basis vectors are genuinely roots, with no factor of $2$ or
$\tfrac12$ anywhere.** I also checked the spectral claim directly: if $Mz=\lambda z$ with $z=u+iw$
then both $\binom uw$ and $\binom{-w}u$ are $\lambda$-eigenvectors of
$\widetilde M=\binom{\mathrm{Re}M\ \ -\mathrm{Im}M}{\mathrm{Im}M\ \ \ \ \mathrm{Re}M}$, and
$\widetilde M$ is symmetric because $M$ Hermitian gives $(\mathrm{Im}M)^{\!\top}=-\mathrm{Im}M$.
Spectrum doubled, $\lambda_{\min}$ unchanged.

**(b) The root-lattice step is applied correctly.** $L$ is even, positive definite, integral, and
generated by roots (its own basis consists of roots), so it *equals* its root sublattice and Witt's
classification applies — that is the right hypothesis, and it is met on the nose. The component
argument is right: $q(x)=2$ with $q(x_i)$ non-negative even forces exactly one nonzero $x_i$; the
$2r$ roots are $\mathbb Z$-independent so at most $n_i$ land in $L_i$, and $\sum n_i=2r$ forces
exactly $n_i$, giving block diagonality.

**The three block estimates.** $A_n$: $\ker B$ is the cycle space, so independence forces a forest,
and $N-c=n$ with $N\le n+1$ forces $c=1$, a tree on $N=n+1$; $\lambda_{\min}(B^{\!\top}B)=\lambda_2(L(H))
\ge2(1-\cos\frac\pi N)\ge4/N^2$ (Fiedler) — and $2(1-\cos\frac\pi N)\ge4/N^2$ does hold for every
$N\ge2$. $D_n$: Zaslavsky's rank $N-b$, independence forces $N=n$, $b=0$, every component unbalanced
with $E_i=N_i$, i.e. unbalanced unicyclic; Lemma 5 with $|1-g|=2$ gives $4/(9N_i^2)$. **Lemma 5 itself
is correct** — I re-derived the telescoping $(1-g)x_{u_0}=\sum_t(\prod_{s<t}\phi_s)\delta_t$, the
Cauchy--Schwarz $|1-g||x_{u_0}|\le\sqrt{m\epsilon}$, the path bound
$\big||x_w|-|x_{u_0}|\big|\le\sqrt{t\epsilon}$, and the final $1\le N(\cdot)^2$; the simplification
uses $m\le N$, which is available.

**One numerical slip, and it is in the safe direction.** $(16/7)^7=268435456/823543=325.95$, not the
$330.2$ printed. The maximisation is right — $(2n/(n-1))^{n-1}$ over $n\in\{6,7,8\}$ is largest at
$n=8$, and $2n\le16$, $n-1\le7$ are attained together there — so the true $E$-constant is
$1/325.95=3.068\cdot10^{-3}$ and the stated $3.02\cdot10^{-3}$ is **conservative**. The theorem is
unaffected; the constant can be quoted slightly better.

**Hypotheses:** as stated, and they really are all that is used — positive definiteness, unit
diagonal, all off-diagonal moduli in $\{0,\tfrac12\}$, and the parity rule (via Proposition 2, to put
$M=2G$ over $\mathbb Z[i]$). No Greaves, no realisability, no bound on $r$.

## 18. R24's Theorem 9 — **Confirmed**, and the 2-design really is enough

The step the coordinator flagged is sound. $Y=|\langle\ell,s\rangle|^2$; $\mathbb EY^2$ is the
*fourth* moment of the overlap, which a projective **2**-design determines exactly
($\mathbb EY=1/d$, $\mathbb EY^2=2/(d(d+1))$), so no appeal to the $3$-design is needed and the
cited Kueng--Gross/Webb $3$-design is more than enough. The Paley--Zygmund step is the
Cauchy--Schwarz $\mathbb EY=\mathbb E[Y\mathbf 1_{Y>0}]\le(\mathbb EY^2)^{1/2}\Pr[Y>0]^{1/2}$, giving
$\Pr[Y>0]\ge(\mathbb EY)^2/\mathbb EY^2=(d+1)/(2d)$. For a **diagonal** flattening
$\mathrm{rank}\,A_{\mathcal L}(s)=\#\{\ell:\ell(s)\ne0\}$ exactly, so
$\rho=\max_s\mathrm{rank}\ge\mathbb E_s\mathrm{rank}\ge\frac{d+1}{2d}|\mathcal L|$, while
$\mathrm{rank}\,A_{\mathcal L}(\psi)\le|\mathcal L|$: ratio $\le\frac{2d}{d+1}<2$. (Scaling of $\ell$
is irrelevant, so "nonzero linear functionals" is the right hypothesis.)

**And it is R7's barrier in determinantal form.** R7: "stabilizer states are a $2$-design, so one
functional kills at most half of them" is $\Pr[\ell(s)=0]\le1-\frac{d+1}{2d}=\frac{d-1}{2d}<\tfrac12$
— literally the same inequality, read as a bound on a fibre rather than on a rank. The
identification is correct, not a loose analogy.

## 19. R24's unsoundness example — **Confirmed, and it is clean**

`r26_sweep4.py A`, `logs/r26_d52.log`. Exact rational arithmetic.
* $\chi(D^5_2)=2$: with $A=V_{\rm even}(5)$ and $Q=\binom{|x|}2$, the two terms
  $\tfrac12\mathbf 1_A$ and $-\tfrac12(-1)^Q\mathbf 1_A$ are **both certified stabilizer states**
  (dim $4$ each, by my own structural test) and their sum is **exactly** $\mathbf 1_{W_2(5)}$ —
  support equal to $W_2(5)$ and every value exactly $1$. $D^5_2$ is not a stabilizer state, so
  $\chi=2$ exactly.
* The certificate: the largest flat inside $W_2(5)$ has $4$ points (verified by enumeration; it is a
  $4$-cycle, and Lemma A caps the dimension at $2$), so $c(S)=4$ and every point of
  $\Sigma^{\rm int}_2(L_S)$ has support $\le8$. Ten coordinates, so **any product of $9$ of them
  vanishes on $\Sigma^{\rm int}_2(L_S)$** (a support of size $\le8$ misses $\ge2$ coordinates, and
  $9$ chosen out of $10$ must hit one), while it equals $1$ at $D^5_2$.

So there is an admissible degree-$9$ "certificate" that $\chi(D^5_2)>2$, and $\chi(D^5_2)=2$. **The
internal relaxation is unsound, not merely lossy.** This is the sharpest instance of the round's
recurring failure mode and it deserves the prominence it is being given.

## 20. R22's Theorem 20.1 — **Confirmed**; Theorem 20.3's label — **Gap**

**Theorem 20.1.** Re-derived. $\Delta\in2^{-D}\mathbb Z[i]$ with $D=\sum_ad_a$ an integer because
each $d_a$ occurs twice around the cycle ($\tfrac12\sum_a(d_a+d_{a+1})=\sum_ad_a$); $|w|^2=2^{2D-J}$;
in $\mathbb Z[i]$ the only prime above $2$ is $(1+i)$ (with $\overline{1+i}=-i(1+i)$ an associate), so
norm $2^k$ forces $w=u(1+i)^k$, $u\in\mu_4$; $\arg(1+i)=\pi/4$ gives
$\arg\Delta\in\frac\pi4(2D-J)+\frac\pi2\mathbb Z=-\frac\pi4J+\frac\pi2\mathbb Z$. Correct, and it is
genuinely stronger than an alphabet analysis: every cycle length, every scale profile.

**The $n=4$ reduction is correct.** Clifford transitivity puts $s_1=\delta_0$; then
$\langle s_1,s_l\rangle=\overline{s_l(0)}$ has modulus $2^{-d_l/2}$ or $0$, so
$|\langle s_1,s_l\rangle|=\tfrac12$ forces $\dim A_l=2$ **and** $0\in A_l$; hence $A_2,A_3$ are
$2$-dimensional *linear* subspaces and everything lives in $\mathrm{span}_{\mathbb F_2}(A_2\cup A_3)$,
of dimension $\le4$, which a further Clifford carries to $\mathbb F_2^4\times\{0\}$ without changing
the Gram. **$n=4$ really does decide.** The enumeration is validated the right way ($1080$ at $n=3$,
$36\,720$ at $n=4$ — the exact counts; I reproduced both independently), and I reproduced the
candidate count $1120$ exactly. The measured gain distribution ($85\,680+2\,240+560+1\,120=89\,600$,
no eighth roots) matches Theorem 20.1, and the three $\lambda_{\min}$ values are the closed forms
$1-\tfrac12=\tfrac12$ (gain $1$), $1-\tfrac{\sqrt3}2=0.133975$ (gain $\pm i$) and $0$ (gain $-1$,
dependent), which I checked from $\lambda^3-3\lambda-2\cos\phi$.

**Theorem 20.3 is labelled "Proved at $n=4$, sampled".** That label is self-contradictory, and after
the round's history it should not stand: $120$ spans per gain class out of $2\,240$ and $1\,120$ is
$5$--$11\%$ coverage, and the conclusion drawn from it ("the only two classes with small
$\lambda_{\min}$ are exactly the two that always straighten to $\Lambda^+(V)=1$") is what makes
rigidity the sharp hypothesis. The classes are small enough to enumerate outright
($2\,240+1\,120=3\,360$ triangles); **it should be exhausted, and then the label is earned.**
Until then: Measured, not Proved.

## 21. R30's Theorem D and Observation E — **Confirmed in substance; the $r=4$ witness is misdescribed**

`r26_sweep4.py B`, `logs/r26_thmD.log`.

* **$r=3$, exhaustive at $n=3$: I reproduce it exactly.** Over all $582\,660$ pairs with
  $s_1=\delta_0$ fixed by Clifford transitivity, the minimum of $\lambda_{\min}$ over *independent*
  triples is $0.1339745962=1-\cos\frac\pi6$, attained with all three overlaps of modulus $\tfrac12$
  — the top-scale $\mu_4$ triangle, as R30 says. $r^2\lambda_{\min}=1.206>1$.
* **$r=4$: I found a genuine stabilizer $4$-tuple with $\lambda_{\min}=0.0340741737=1-\cos\frac\pi{12}$
  independently**, so $r^2\lambda_{\min}=0.5452<1$ and Theorem D's substantive claim — constraints
  (i)--(iv) are jointly insufficient — **is confirmed**.
* **But the witness is misdescribed in R30's parenthetical.** It says "support dimensions
  $d=(0,1,1,2)$ at $r=4$; entries all of modulus $\tfrac12$; gains $\zeta^{-2},\zeta^3,\zeta^3$".
  These are mutually inconsistent: with $d_1=0$ and $d_2=1$ one has
  $|\langle s_1,s_2\rangle|\in\{0,2^{-1/2}\}$, never $\tfrac12$. My witness has $d=(0,2,2,2)$, and its
  overlap profile is $|G|=(\tfrac12,\tfrac12,\tfrac12,\tfrac12,0,0)$ — i.e. the overlap graph is a
  **triangle with one pendant vertex**, not a complete graph and not a $4$-cycle. It therefore has a
  single independent cycle, so "three gains" is also wrong (a $K_4$ would have three; this shape has
  one). *Everything else is right*, including the constant-scale claim of $\S8$ (all nonzero entries
  at $j=2$) and R30's own structural handle that the counterexamples are **sparse** — which is
  precisely why rigidity (complete overlap graph) is the sharp hypothesis.
* **Observation E** is consistent with R22's independent $n=4$ table ($15$ stabilizer rays in the
  span, straightened $\Lambda^+(V)=1$). Two routes agreeing by different methods.
* **A scope caveat both R30 and I inherit:** "exhaustive at $r=3$" is exhaustive at $r=3$ **and
  $n\le3$**. Three stabilizer states with $d_2=d_3=3$ can span up to $6$ qubits, so $n=3$ does not
  decide $r=3$ in general — unlike the top-scale case, where R22's reduction genuinely gives $n=4$.
  It should be stated as "$n\le3$".
* **A calibration datum for the round's search-adequacy problem.** With the *same* budget
  ($4\cdot10^5$ samples), a search restricted to the $1120$ top-scale candidates found the optimum
  $1-\cos\frac\pi{12}$ exactly, while an unstructured search over all $36\,720$ states reached only
  $0.1021$ — a factor of $3$ away. Unstructured sampling at $r=4$ is simply not adequate, and any
  $r\ge5$ figure obtained that way should be treated as an upper bound with unknown slack.

---

# Fifth sweep

| # | item | route | verdict |
|---|---|---|---|
| 40 | $S(13)\le54$, $c_{\rm sym}\le0.4426837$ | R16 | **Confirmed** (exact, no floating point in the verdict) |
| 41 | the block-grid reduction and its weighting | R16 | **Confirmed** |
| 42 | Theorem F (the determinant route closes) | R30 | **Confirmed** |
| 43 | the scale-3 tower: realisable, rigid, extremal at $r=3$ | R30/R23 | **Confirmed** |
| 44 | Conjecture R30.2 as an **identity** | R30 | **Refuted at $r=2$, contradicted at $r=4,5,6$** |
| 45 | round 6's "decreasing envelope" inference | R16 | **Withdrawal is right; one archival occurrence left** |

## 22. R16's $S(13)\le54$ — **Confirmed**

`scripts/r26_s13.py`, `logs/r26_s13.log`. I took nothing from R16's pipeline but the raw kernels in
`data/r16_g5-5-3.npz`, and there is **no floating point in the verdict**.

1. **The block-grid reduction, checked first.** Profile $(5,5,3)$, $m=13$, grid $6\times6\times4=144$.
   An $S_{B_1}\times\cdots\times S_{B_t}$-invariant vector is constant on each block-weight fibre
   (the group is transitive on strings of a given weight profile), so it *is* a function of the block
   weights. I verified the fibre sizes equal $\prod_j\binom{b_j}{n_j}$ for all $144$ profiles, which
   is exactly what makes $\langle v,v'\rangle=\sum_n\prod_j\binom{b_j}{n_j}\overline{K(n)}K'(n)$ and
   hence makes $K\mapsto\big(\sqrt{\prod_j\binom{b_j}{n_j}}\,K(n)\big)_n$ an isometry onto
   $\mathbb C^{144}$. **The weighting is right.** (My own check does not use it: a span question is
   weight-independent, and I work in the full $\mathbb C^{8192}$, which is an independent route to
   the same conclusion.)
2. **All $54$ terms certified stabilizer states**, $54/54$, by my own structural test (affine support
   built by span construction, constant modulus, phase exponent $\ell+2q$ verified by third-derivative
   vanishing). From the same pass I extracted each term's support $A_l$ and exact $\mathbb Z_4$
   exponent $e_l$.
3. **Independence:** rank $54$ over $\mathbb F_{65537}$, which is a lower bound for the rank over
   $\mathbb Q(i)$, hence rank $54$ there too.
4. **Span membership, exactly.** I rebuilt the $8192\times54$ matrix over $\mathbb Z[i]$ as
   $i^{e_l}$ on $A_l$ (scalars are irrelevant to a span question), located an invertible $54\times54$
   minor mod $p$, solved it **exactly over $\mathbb Q(i)$ with Fractions**, and then verified the
   solution against **all $8192$ coordinates in exact Gaussian-rational arithmetic**. All fourteen
   Dicke layers $D^{13}_0,\dots,D^{13}_{13}$ pass. Since those fourteen are independent and
   $\dim\mathrm{Sym}_{13}=m+1=14$, the span contains the whole symmetric subspace.
5. **Control:** a random $0/1$ vector fails at $4211$ of $8192$ coordinates.

Hence $S(13)\le54$ and $c_{\rm sym}\le\tfrac1{13}\log_254=0.4426837$. The propagation
$0.45850\to0.44269$ in both papers is justified.

## 23. R30's Theorem F — **Confirmed**

`scripts/r26_sweep5.py`, `logs/r26_thmF.log`. Every number checks.
* The scale-$3$ triangle (all overlaps of modulus $2^{-3/2}$, cycle gain $e^{3i\pi/4}$) has spectrum
  exactly $\{\tfrac32,\ 1+2^{-1/2}\cos\tfrac{5\pi}{12}\cdot2,\ 1-\tfrac1{\sqrt2}\cos\tfrac\pi{12}\}
  =\{1.5,\ 1.1830127,\ 0.3169873\}$, matching the claimed closed form to $10$ digits, with
  $\det G_3=0.562500000000=\tfrac9{16}$ and $\beta_V=\log_3(1/\lambda_{\min})=1.045768$.
  *And the gain is parity-legal precisely because the scale is odd:* $J=9$, so R22's Theorem 20.1
  puts $\arg\Delta\in\tfrac{3\pi}4+\tfrac\pi2\mathbb Z$ — the eighth root that is illegal at scale $2$
  (R30's $G_3$ of Theorem A) is legal at scale $3$. The two theorems fit together exactly.
* The tensor-determinant identity: $\det(G_3^{\otimes k})=(\tfrac9{16})^{k3^{k-1}}$ verified to full
  precision at $k=1,2,3$ (the recursion $f_k=3f_{k-1}+3^{k-1}$ gives $f_k=k3^{k-1}$), and
  $\log_2(1/\det)=0.8301\,k3^{k-1}=0.27669\,r\log_3r$ reproduces the measured $0.8301$, $4.9804$,
  $22.4120$.
* $\lambda_{\min}(G_3^{\otimes k})=r^{-1.0458}$ to four digits at $r=3,9,27$.
* **The crossover is at $r=9$, as claimed, and not before:** $\det G$ versus $e\,r^{-2}$ is
  $0.5625$ vs $0.3020$ at $r=3$ (bound still fine) and $0.031676$ vs $0.033559$ at $r=9$ (bound
  fails) — R30's "$0.0317$ against $0.0336$" is right. So $\lambda_{\min}\ge\det G/e$, which follows
  from $\det G\le\lambda_{\min}\big(\tfrac{r-\lambda_{\min}}{r-1}\big)^{r-1}\le e\lambda_{\min}$,
  cannot prove $\lambda_{\min}\ge r^{-2}$: **the determinant route is closed.**

## 24. The scale-3 tower is genuinely realisable **and** rigid — **Confirmed**

This is the foundation of both Corollary 33.2 and Conjecture R30.2, and it had not been checked
end-to-end. Over the **complete** $1080$-ray $3$-qubit dictionary, with $s_1=\delta_0$ fixed by
Clifford transitivity, there are $512$ states at $|\langle\delta_0,s\rangle|=2^{-3/2}$ and
$57\,344$ triples with all three overlaps at scale $3$. The minimum of $\lambda_{\min}$ over them is
**exactly $0.3169872981$**, the cycle gain of the minimiser is $e^{3i\pi/4}$ (arg$/\pi=0.750000$),
and **the span of the minimiser contains exactly $3$ stabilizer rays — it is rigid.** So
$\Lambda^+(V)=\lambda_{\min}(G_V)=0.3169873$ with no straightening freedom, and R23's Theorem 33
(which I checked in $\S15$) legitimately gives $\Lambda^+(3^k)\le0.3169873^k$.

## 25. Conjecture R30.2 — my read, as asked: **do not state it as an identity**

**As an identity, $\Lambda^+(r)=r^{-1.0458}$ is already false, and the round's own numbers say so.**
* **At $r=2$ it is provably false.** $\Lambda^+(2)=\tfrac12$ exactly (R23 Cor. 27.1, which I verified
  exhaustively over all $710$ two-dimensional stabilizer-spanned subspaces at $n=2$), whereas
  $2^{-1.0458}=0.4846$. Not equal.
* **At $r=4,5,6$ the round's own upper bounds lie *below* the curve**, which is the direction that
  contradicts an equality: $\Lambda^+(4)\le0.174660$ against $4^{-1.0458}=0.2346$;
  $\Lambda^+(5)\le0.133975$ against $0.1824$; $\Lambda^+(6)\le0.109288$ against $0.1489$.
  Equivalently the measured local exponents are $1.000,\ 1.0458,\ 1.2583,\ 1.2489,\ 1.2354$ — they
  agree with $1.0458$ at $r=3$ (by construction, since that is where the constant was calibrated)
  and sit near $1.25$ thereafter.

So the only defensible form is a statement about the **exponent**, $\beta=1.0458$ — and even that is
in tension with the $r=4,5,6$ local exponents unless those witnesses are non-rigid (R23's rigid
table stops at $r=3$; the $r\ge4$ entries are not marked rigid). Since $\beta$ inherits a sup-form
only along *rigid* spans (Theorem 33), the tension is resolvable, but it has not been resolved.

**And the data are exactly the kind I found inadequate.** In sweep 4 I showed that at $r=4$ an
unstructured search with $4\cdot10^5$ samples reaches only $0.1021$ where a structured search over
the $1120$ top-scale candidates finds the true optimum $1-\cos\frac\pi{12}=0.0341$ — a factor of $3$.
And $\Lambda^+=\inf_V\max_{\mathcal S}$ is two-sided: a heuristic outer loop over-reports, a heuristic
inner loop under-reports, so an annealed $\Lambda^+(4)$ is not even a one-sided bound. The $r=4$
entry is simultaneously the one that contradicts the conjecture and the one whose status is least
secure.

**Recommendation.** State in the papers only what is proved — $\Lambda^+(r)\le3^{1.0458}r^{-1.0458}$
for all $r$ (Cor. 33.2 plus Theorem 35), with the tower's rigidity now independently confirmed — and
record $\Lambda^+(2)=\tfrac12$ and $\Lambda^+(3)=0.3169873$ as the two exact values, with the
$r\ge4$ figures as annealed measurements carrying two-sided error. If a conjecture is wanted, the
honest one is "$\beta\in[1.0458,\,2)$", not an identity. **The cheap way to settle it is to redo
$r=4$ as a structured exhaustion** ($n\le4$, restricted by overlap scale as in R22's $1120$-candidate
reduction), which sweep 4 shows is both feasible and decisive where annealing is not. Until that is
done I would not put Dicke layer $5$ forward as "live" on the strength of $\beta=1.0458$.

## 26. The withdrawn envelope inference — **one archival occurrence left**

The withdrawal is right and is already propagated where it matters: `16-generic-rank.md` $\S$
("the envelope is still decreasing, so maybe $S(m)=2^{o(m)}$ reasoning is not usable evidence"),
`REPORT.md` line 1669, and `writeup/dicke/main.tex` line 344, which states it well and says why.
`writeup/wstate/main.tex` does not contain the inference at all. The one remaining occurrence is
archival: **`attacks/round6/05-computation.md`, the "Verdict on (iii)" paragraph**, which still reads
"still decreasing, with no sign of a floor --- which is the evidence one wants for $S(m)=2^{o(m)}$
(hence $\chi(D^n_{n/2})=2^{o(n)}$, hence a refutation of Conjecture H)". Its own last sentence already
hedges ("the numbers are upper bounds that have not converged"), so the fix is a one-line
superseded-note pointing at the withdrawal, not a rewrite of the round-6 record.

---

# Sixth sweep

| # | item | route | verdict |
|---|---|---|---|
| 46 | R27's three rigid witnesses ($r=9,10,11$), $\beta\ge1.7512$ | R27 | **Confirmed** — but see the file mix-up |
| 47 | the saved `data/r27_ext_n4_r*.npz` files | R27 | **Not the witnesses** — one of them is not even rigid |
| 48 | Observation H (rigid $\Rightarrow$ no maximisation) | R30 | **Confirmed** |
| 49 | Theorem H$'$: $\Lambda^+(4)\le0.194314174$ | R30 | **Confirmed** |
| 50 | Theorem H$'$'s $\beta\ge1.1818$ | R30 | **Gap** — Theorem 33's hypothesis fails on that witness |
| 51 | Theorem 26.1 (scales collapse to metricity) | R22 | **Confirmed** |
| 52 | Theorem 26.2 (the flatness dictionary) | R22 | **Confirmed with a corrected statement** (one link is one-way) |
| 53 | $M_2(3)=16$ is not proved | R25 | **Confirmed — and the paper already says so** |

## 27. R27's three rigid witnesses — **Confirmed**, and they are the real thing

`scripts/r26_r27rigid.py`, `logs/r26_r27rigid.log`. I regenerated the complete $36\,720$-ray
dictionary from first principles and checked each witness end to end:

| $r$ | terms certified stab. | rank | rays in span (of $36\,720$) | orth. pairs | $\lvert X(V)\rvert$ | $\Lambda^+(V)$ exact | $\beta(V)$ | $<r^{-3/2}$ |
|---|---|---|---|---|---|---|---|---|
| $9$ | $9/9$ | $9$ | **$9$** | **$0$** | $9$ | $0.034888290$ | $1.5272$ | yes |
| $10$ | $10/10$ | $10$ | **$10$** | **$0$** | $10$ | $0.021416257$ | $1.6693$ | yes |
| $11$ | $11/11$ | $11$ | **$11$** | **$0$** | $11$ | $0.015009221$ | $1.7512$ | yes |

Every number reproduces. Notes on the four things I was asked to check:
1. **Ray counts are exactly $r$** — verified against the complete dictionary, not a sample.
2. **The maximisation is trivial, not merely finite.** $|X(V)|=r$ in all three, so
   $\binom{|X(V)|}{r}=1$: there is exactly one stabilizer basis and $\Lambda^+(V)=\lambda_{\min}(G_V)$
   with nothing to maximise. (The "$|X(V)|\le r+2$" brute force is a safety net that never fires here.)
3. **The two notions of rigidity agree on these witnesses**, which is the point that matters.
   R23's Definition is "exactly $\dim V$ rays **and no two orthogonal**"; R30's Problem R30.1 says
   only "exactly $\dim V$ rays". Theorem 33(i) needs the *no-orthogonal-pair* half. All three
   witnesses have **zero** orthogonal pairs (I checked every one of the $\binom r2$ entries; the only
   moduli occurring are $2^{-2}$ and $2^{-3/2}$), so they are rigid in both senses and Theorem 33
   applies.
4. **The tensor powers are rigid in the full sense.** By Theorem 33(i)+(ii) $V^{\otimes k}$ has
   exactly $r^k$ rays with the product basis, and its Gram is $G^{\otimes k}$, which has **no zero
   entries** because $G$ has none — so no orthogonal pair appears and the induction closes. That is
   exactly why R27's cautionary example ($V_0^{\otimes2}$ with $9$ rays and
   $\Lambda^+=0.286475>\tfrac14$) does not apply: that $V_0$ is not rigid.

**So $\beta\ge1.7512$ stands, and layers $2,3,4,5$ are excluded.** I also note this fully answers my
own sweep-5 objection: these are not annealed numbers with two-sided error, they are exact values on
verified rigid spans, and annealing enters only as a way of *finding* the witness.

### 27.1 **A reproducibility defect that must be fixed before circulation**

The three witnesses that back the headline are stored **only in `$TMPDIR`**
(`/var/folders/.../T/r27_ids_n4_r{9,10,11}.npz`), which macOS clears. What *is* in the repository,
`attacks/round7/data/r27_ext_n4_r{9,10,11}.npz`, is a **different and weaker set of objects**, and I
verified them before spotting the discrepancy:

| file | $\lambda_{\min}$ | rays | orth. pairs | rigid? | $\Lambda^+(V)$ (exact over all bases) | $<r^{-3/2}$ |
|---|---|---|---|---|---|---|
| `r27_ext_n4_r9` | $0.041143$ | **$10$** | $10$ | **no** | $0.043090$ | **no** ($9^{-3/2}=0.037$) |
| `r27_ext_n4_r10` | $0.023109$ | $10$ | $13$ | yes (ray count) | $0.023109$ | yes |
| `r27_ext_n4_r11` | $0.016030$ | $11$ | $18$ | yes (ray count) | $0.016030$ | yes |

Anyone reproducing from the repository would therefore get $\beta\ge1.7237$ rather than $1.7512$,
would find the $r=9$ entry **above** $r^{-3/2}$, and — because these spans have $10$, $13$ and $18$
orthogonal pairs — would find Theorem 33 inapplicable and the tensorisation blocked. **R27 should
copy the `r27_ids_*` files into `attacks/round7/data/` and rename or remove the `r27_ext_*` ones.**
The result is right; the artefact in the repository is not the result.

## 28. R30's Observation H — **Confirmed**; but Theorem H$'$'s $\beta$ does not follow

**Observation H is correct and is worth the weight being put on it.** If $V$ is stabilizer-spanned
and contains exactly $r=\dim V$ stabilizer rays, those rays span $V$, and $r$ spanning vectors in an
$r$-dimensional space are independent — so they are the unique stabilizer basis. Rescaling
$s_l\mapsto e^{i\theta_l}s_l$ conjugates $G$ by a diagonal unitary and leaves the spectrum alone, so
$\lambda_{\min}(G_V)$ is well defined and equals $\Lambda^+(V)$. Since $\Lambda^+(r)=\inf_V\Lambda^+(V)$,
any single rigid witness gives a **rigorous** upper bound. This does dissolve the two-sidedness
objection I raised in sweep 3 — *for rigid witnesses*. It does nothing for annealed non-rigid values,
where the inner maximisation is still heuristic.

**Theorem H$'$'s bound is right** (`r26_sweep6.py`, `logs/r26_obsH.log`): the stated Gram
($j=3,3,4,4,3$ with $\langle s_2,s_3\rangle=0$, gains $k=0,0,0,4,4$) has spectrum
$(0.194314174,\,0.971903,\,1.381651,\,1.452132)$, so $\lambda_{\min}=0.194314174$ exactly as claimed,
and both independent cycles satisfy the parity rule ($\sum j=10$ even, $\sum k=4$ even). I then
realised it independently at $n=4$: sampling $4\cdot10^5$ triples above $s_0=\delta_0$ gave $13\,073$
tuples with the claimed scale pattern, the smallest $\lambda_{\min}$ among them is
$0.194314174$, and **its span contains exactly $4$ stabilizer rays out of all $36\,720$** — so it is
ray-count rigid and Observation H applies. $\Lambda^+(4)\le0.194314174$ is a theorem.

**But the step to $\beta\ge1.1818$ is not justified.** R30 writes that the bound is
"unconditional --- R23's Theorem 33 ... and the witness is verified rigid by ray count, so the
tensorisation applies". Theorem 33(i) requires $V$ to contain **no two orthogonal** stabilizer
states, and this witness has an orthogonal pair by construction ($\langle s_2,s_3\rangle=0$, which I
confirmed: the sixth scale is $\infty$). Ray-count rigidity does not imply the no-orthogonal-pair
condition — R30 itself observed as much — so the hypothesis fails and the Schmidt argument does not
run. The bound $\Lambda^+(4)\le0.194314174$ survives; the exponent claim from *this* witness does not.
(It is moot: R27's $r=9,10,11$ witnesses have zero orthogonal pairs and give $\beta\ge1.7512$.)
**Recommendation: fix the definition clash by using R23's "rigid" (exactly $\dim V$ rays *and* no
orthogonal pair) everywhere, and call R30's weaker notion something else — "ray-rigid", say.** The
two have different consequences: ray-rigidity gives Observation H, full rigidity gives Theorem 33.

## 29. R22's Theorems 26.1 and 26.2

**26.1 — Confirmed.** With $s_a=\delta_0$ one has $j_{al}=d_l$; $j_{ll'}=d_l+d_{l'}-k_{ll'}$ with
$k=2\log_2|\Sigma_{ll'}|$; $k\ge0$ gives $j_{ll'}\le j_{al}+j_{al'}$ and $k\le2e\le2\min(d_l,d_{l'})$
gives $j_{ll'}\ge|j_{al}-j_{al'}|$, for every base $a$ — so $j$ (hence $\tfrac12j$) is a metric.
I also checked the modular-law step line by line: $\dim(A\cap B)+\dim(A\cap C)\le\dim A+\dim(B\cap C)$
is correct, substituting $e_{ll'}\ge\tfrac12(j_{al}+j_{al'}-j_{ll'})$ and $e_{l'l''}\le\min(d_{l'},d_{l''})$
gives exactly $|j_{al'}-j_{al''}|\le j_{ll'}+j_{ll''}$, and that is implied by two applications of the
triangle inequality. **The modular law really does add nothing.**

**26.2 — Confirmed with a corrected statement.** The chain is
$$\text{all pairs flat}\ \Rightarrow\ j_{ll'}\equiv d_l+d_{l'}\ (2)\ \Rightarrow\ \text{parity potential}
\ \iff\ \text{every cycle has }J\text{ even}\ \iff\ \text{all gains in }\mu_4,$$
and the last two equivalences are right (cut space $=$ cycle space$^\perp$ over $\mathbb F_2$; then
Theorem 20.1 in both directions). **The first link is one-way, not an equivalence.** Flatness is
$|\Sigma|=2^e$, i.e. $\rho=0$ *and* no $\sqrt2$ loss; even $k$ only gives $k=2(e-\rho)$, which equals
$2e$ iff $\rho=0$. Counterexample: two stabilizer states on a common $2$-dimensional support with
phase difference $t_1t_2$ have $\Sigma=\sum_{t\in\mathbb F_2^2}(-1)^{t_1t_2}=2$, so $k=2$, $j=2$,
$j\equiv d_l+d_{l'}\pmod2$ holds — yet the pair is not flat ($|\Sigma|=2\ne4$).
**Every use in the file is via the valid direction**: the tower has a triangle with $J=9$ odd, hence
no parity potential, hence (contrapositive of the forward implications) not all pairs flat and, by
Theorem 20.1, eighth-root gains. So the application stands; only the biconditional should be written
as an implication.

## 30. $M_2(3)=16$ — **Confirmed as not proved, and the paper already says so**

R25 is right: round 6 established only $M_2(3)\ge16$ (the tile T1), with the upper side verified
inside the sieve-and-merge family and for $v\le8$. `writeup/dicke/main.tex` already states this
explicitly in the $M_k(r)$ remark — "at $r=3$ both entries are *records* ... the value $16$ has been
verified only inside the sieve-and-merge family and only for $v\le8$", and it draws the right
conclusion ("the contrast between the two second differences rests on one proved value and two
records"). **No change needed**; the reading R25 was worried about is already disclaimed.
