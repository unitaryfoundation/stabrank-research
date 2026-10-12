# Route 19: integral rank, the division lemma, S0834 at m = 2, B3.5

**Status (2026-10-10): DONE.** (A) The division lemma is not proved in general. It is reduced to the unit case, proved in four special classes, shown to give S0832 at bounded depth but only constants for S0828, and its obstruction is identified. (B) S0834 at $m=2$: flat and integral rank are exactly multiplicative in all five computed cases up to 8 qubits; additive is excluded. (C) Route 11's B3.5 is refuted as stated, and replaced by a theorem: every sign chain has relaxed exponent $0$ at dimension $\le(nM)^3$. Cards S0980 to S0991 in `cards-19/`. One laptop job (`r29_19_cubes.py`, triple product, $r=7$) was still running at hand-back.

Round: attacks/round29-depth. Id block S0980-S0999. Cards in cards-19/.

## 0. Conventions and what was read

Notation of [[S0100]]: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $2=-i\varpi^2$. $\chi_R$ = integral rank ([[S0820]]), $\rho_2$ = $\mathbb F_2$ flat rank, $e^{(K)}$ = relaxed depth ([[S0741]]), with $e^{(K)}(t)\le e\iff\chi_R(\varpi^et)\le K$ ([[S0821]]). Ladder [[S0822]]: a level set of a quadric of half-rank $r$ on a flat has $\chi_R\in\{r,r+1\}$ (and $\chi_R(\mathbf 1_{\{q=1\}})\le r$ for $q=\sum_{j\le r}x_{2j-1}x_{2j}$, since the last ladder flat is empty). Read: brief, route 11 (`11-enlargement.md`) and cards S0820, S0825, S0827, S0828, S0832, S0833, S0834, route 18's verdict table, ledger S0741, S0163, S0164, S0165, S0562, S0581, S0125; scripts `r26_04_amax.py`, `r29_08_f2rank.py`, `r29_11_atoms.py`. (The other cards listed in the brief were not needed and are cited only through route 11.) Labels: Proved / Computed / Sketch / Conjecture / Refuted / Question.

## 1. (A) The division lemma

### 1.1 Statement and what it would give for S0828 / S0832

$\chi_R$ is the integral rank of [[S0820]] (route 11's $\chi_R$; the brief's $\rho_Z$). For a function $P(n)\ge1$:

**DL($P$).** If $f=\sum_{l\le K}r_ls_l$ ($r_l\in R$, $s_l$ stabilizer states on $n$ qubits) and $\varpi\mid f$, then $\chi_R(f/\varpi)\le P(n)K$. **wDL($C$)** (weak form): $\chi_R(f/\varpi)\le(nK)^C$.

**Lemma 1.1 (reductions). Proved.** (i) DL($P$) holds iff it holds for unit coefficients $r_l=1$ at the cost $P\mapsto P+1$. (ii) DL($P$) is equivalent to: for every stabilizer-spanned $V$ and every $t\in L_V$ with $e^{\min}(V,t)\le1$, $\chi_R(t)\le P(n)\dim V$ (up to $P\mapsto P+1$). So DL is exactly "relaxed depth $1$ can be removed at a factor $P(n)$". (iii) (single valuation class) In the carry notation of [[S0164]], [[S0165]], the deepest carry $c_0=\varpi^{-1}\sum_{J_0}g_hs_h$ is the unit case of DL; the carry recursion $\varpi c_j=c_{j-1}+\sum_{J_j}g'_hs_h$ makes each later level one more application of DL to $c_{j-1}+\sum_{J_j}g'_hs_h$.

*Proof.* (i) $r_l\equiv1$ or $0\pmod\varpi$; write $r_l=\alpha_l+\varpi\beta_l$, $\alpha_l\in\{0,1\}$; then $f/\varpi=h/\varpi+\sum_l\beta_ls_l$ with $h=\sum_{\alpha_l=1}s_l$, and $\varpi\mid h$. (ii) If $\varpi t=f\in L_S(V)$ then $f$ is an $R$-combination of a lattice-maximal basis of $L_S(V)$ ($\le\dim V$ states, [[S0101]]); conversely $f/\varpi\in L_{\mathrm{span}(s_l)}$ has depth $\le1$ there. (iii) is [[S0165]](1) read with $W_j$ in place of the whole family. $\square$

**Proposition 1.2 (what DL gives). Proved.** Assume DL($P$). Let $V$ be stabilizer-spanned of dimension $M$ and $t\in L_V$ with $e=e^{\min}(V,t)$. Then for $0\le j\le e$: $\chi_R(\varpi^{e-j}t)\le P(n)^jM$, i.e. $e^{(P(n)^jM)}(t)\le e-j$ (the *exchange rate*: one level of depth per factor $P(n)$ of dimension). Consequently:
1. ([[S0832]] at bounded depth) $\chi_R(t)\le P(n)^{e^{\min}(t)}\chi(t)$, with $e^{\min}(t)$ the least depth over rank-attaining spans; polynomial in $n\chi(t)$ whenever $e^{\min}(t)\le C\log(n\chi)/\log P(n)$.
2. (For [[S0828]]: only constants.) DL turns a span $V\ni t$ with $e^{\min}(V,t)\le C_0\log_2(2nM)+C_1\log(nM)/\log P(n)$ into a span of dimension $(nM)^{C_1+1}$ with depth $\le C_0\log_2(2nM)$. Since S0828 already tolerates $O(\log)$ depth, DL changes only the constants: it converts depth into dimension at an exponential rate and cannot lower a linear depth (two-strand chains, [[S0663]]) to a logarithmic one. The chains are handled by atoms (§3, [[S0826]]), not by division.
3. Under wDL($C$) the same iteration gives $\chi_R(t)\le(nM)^{C^{e}}$: polynomial for $e=O(1)$ only.

*Proof.* Iterate DL from $\varpi^et\in L_S(V)$, an $R$-combination of $\le M$ states ([[S0101]]); route 11 Lemma 0.2(i) ([[S0821]]) translates states into dimension. Item 2 is the iteration with $j=\lceil C_1\log(nM)/\log P\rceil$, $P^j\le(nM)^{C_1}P$. $\square$

**Proposition 1.3 (the additive form is excluded if S0834 holds). Proved.** If $\chi_R(\mathbf 1_{Q_1}\otimes\cdots\otimes\mathbf 1_{Q_m})\ge(cr)^m$ ([[S0834]], half-ranks $r$), then no bound $\chi_R(f/\varpi)\le\chi_R(f)+P(n)$ holds, and DL($P$) forces $P(n)\ge(cr/2)^{1/2}$ along that family. *Proof.* $\varpi^{2m}\mathbf 1_{Q_1\times\cdots}=\pm\prod_j(1-(-1)^{q_j})$ up to a unit is a sum of $2^m$ states; $2m$ additive divisions give $\le2^m+2mP$, and $2m$ multiplicative ones $\le P^{2m}2^m$. $\square$ Tensoring ladders shows the opposite inequality is attained level by level: $\chi_R(\varpi^{2m-2j}\mathbf 1_{\prod Q})\le2^{m-j}(r+1)^j$ and $\chi_R(\varpi^{2m-2j-1}\mathbf 1_{\prod Q})\le2^{m-j-1}(r+1)^{j+1}$ (route 11 Lemma 0.2(iv) with $\chi_R(\varpi\mathbf 1_Q)\le r+1$, $\chi_R(2\mathbf 1_Q)\le2$), so on these vectors DL holds with $P\le(r+1)/2+1$.

### 1.2 Single valuation class: the cases that are proved

By Lemma 1.1(i),(iii) the single-class case is the unit case: $h=\sum_{l\in I}s_l$, $s_l=\tau_l\mathbf 1_{A_l}$, $\sum_l\mathbf 1_{A_l}\equiv0\pmod2$ (an $\mathbb F_2$-dependency $D$ of flats), and the question is $\chi_R(h/\varpi)$.

**Lemma 1.4 (one same-flat pair). Proved.** For a flat $A$ and Clifford phases $\tau,\tau'$ on $A$: $\chi_R((\tau+\tau')\mathbf 1_A/\varpi)\le3(\lfloor\dim A/2\rfloor+1)$. *Proof.* $\omega=-\tau'/\tau=\kappa i^\lambda(-1)^q$ ($\kappa\in\mu_4$). Pointwise $(1-\zeta)/\varpi\in\{0,-i,1-i,1\}$ for $\zeta=1,i,-1,-i$, so $(\tau+\tau')\mathbf 1_A/\varpi=\tau\big(-i\mathbf 1_{\{\omega=i\}}+(1-i)\mathbf 1_{\{\omega=-1\}}+\mathbf 1_{\{\omega=-i\}}\big)$; each $\{\omega=\zeta\}=A\cap\{\lambda=a\}\cap\{q=b\}$ is a quadric level set on a flat, and $\tau$ times its ladder ([[S0822]]) is a sum of $\le\lfloor\dim A/2\rfloor+1$ states. $\square$ (Route 11 Cor B5.2 gets $r+2$ by a finer count; $3(n/2+1)$ is enough here.)

**Proposition 1.5 (DL for refinable dependencies). Proved.** Suppose there are flats ("cells") $C_1,\dots,C_p$ such that every $A_l$ ($l\in I$) is a disjoint union of cells and every cell lies in an even number of the $A_l$; let $\iota=\#\{(l,C):C\subseteq A_l\}$. Then $\chi_R(h/\varpi)\le\frac32\iota(\lfloor n/2\rfloor+1)$. In particular DL holds with $P=\frac32(n/2+1)\cdot\iota/|I|$; for supports that pair up exactly ($A_{\sigma(l)}=A_l$, $\sigma$ a fixed-point-free involution) $\iota=|I|$.
*Proof.* $s_l=\sum_{C\subseteq A_l}\tau_l\mathbf 1_C$ exactly, and $\tau_l\mathbf 1_C$ is a stabilizer state. Group the $\iota$ terms by cell and pair them inside each cell; Lemma 1.4 on each pair. $\square$

**Proposition 1.6 (real dependencies with affine traces). Proved.** If all $\tau_l=1$ and, in some order, every $A_{l'}\cap A_l$ ($l'>l$) is empty, a hyperplane of $A_l$, or $A_l$, then $c=\sum_l\mathbf 1_{A_l}$ is even, $h/\varpi=-i\varpi\cdot c/2$ and $\chi_R(c/2)\le|I|$.
*Proof.* For $0/1$ functions $b_l$ with even sum and $S_{>l}=\sum_{l'>l}b_{l'}\bmod2$: $b_l(1-(-1)^{S_{>l}})=2b_l[S_{>l}=1]$ and $\sum_lb_l(-1)^{S_{>l}}=\sum_l\frac{(-1)^{S_{>l}}-(-1)^{S_{\ge l}}}2=\frac{1-(-1)^{c}}2=0$ (telescoping, as in [[S0822]]). Hence $c/2=\sum_l\mathbf 1_{A_l\cap\{S_{>l}=1\}}$, an identity over $\mathbb Z$. Under the hypothesis $S_{>l}$ is affine on $A_l$, so each set is a flat (or empty). $2=-i\varpi^2$ gives the rest. $\square$

**Proposition 1.6' (real dependencies of bounded multiplicity: a polynomial division). Proved.** If all $\tau_l=1$ and every point lies in at most $\mu$ of the $A_l$, then
$$\frac c2=\sum_{k=2}^{\mu}(-2)^{k-2}\sum_{|T|=k}\mathbf 1_{A_T},\qquad A_T=\bigcap_{l\in T}A_l,$$
so $\chi_R(c/2)\le\sum_{k=2}^{\mu}N_k\le\sum_{k=2}^{\mu}\binom{|I|}k$, $N_k$ the number of nonempty $k$-fold intersections. Thus wDL holds with exponent $\mu$ on real dependencies of multiplicity $\le\mu$.
*Proof.* $f(c)=\lfloor c/2\rfloor$ is integer-valued, so on $\{0,\dots,\mu\}$ it equals its Newton series $\sum_{k\le\mu}\Delta^kf(0)\binom ck$ with integer coefficients; $\Delta f(0)=0$ and $\Delta^kf(0)=(-2)^{k-2}$ for $k\ge2$ (the differences of $0,0,1,1,2,2,\dots$ are $0,1,0,1,\dots$, then $1,-1,1,\dots$, each further difference doubling and alternating). Since $c(x)\le\mu$ is even, $c/2=f(c)$, and $\binom{c(x)}k=\sum_{|T|=k}\mathbf 1_{A_T}(x)$. $\square$ The $k=2$ term is $e_2$, matching the lower bound of Prop 1.7. With phases the same expansion runs over intersections of quadric level sets $A_l\cap\{\tau_l=\zeta_l\}$, which are products of quadric level sets in general (two phases $(-1)^{q_1(x)}$, $(-1)^{q_2(y)}$ give $Q_1\times Q_2$), so the phased case is entangled with Section 2.

*Example.* $A_l=\{x_l=1\}$ ($l\le K$) and $A_{K+1}=\{x_1+\dots+x_K=1\}$: $c=|x|+(|x|\bmod2)$ and $c/2=\lceil|x|/2\rceil$ is a sum of $K+1$ flats by 1.6, while every common refinement as in 1.5 needs $2^K$ cells (a cell must fix every $x_l$). So 1.5 and 1.6 are incomparable, and neither covers the general case.

### 1.3 Where the general case stands: the obstruction

**Proposition 1.7 (the halving obstruction). Proved.** For a real dependency ($\tau_l=1$), $\chi_R(h/\varpi)\ge\frac12\rho_2(e_2(D))$ and $\chi_R(h/\varpi^2)=\chi_R(c/2)\ge\rho_2(e_2(D))$, where $e_2(D)=\sum_{l<l'}\mathbf 1_{A_l\cap A_{l'}}\bmod2$. *Proof.* By Lucas, $(c/2)\bmod2$ is bit $1$ of $c$, which is $\binom c2\bmod2=e_2(D)$; $c/2$ is integer-valued, so its reduction mod $\varpi$ is $e_2(D)$; route 11 Lemma 0.2(ii),(iii) ([[S0821]]) with $h/\varpi=-i\varpi(c/2)$. $\square$

So the digit-$1$ shadow of a halved dependency is its second elementary symmetric function, a sum of at most $\binom{|I|}2$ flats. This is the only lower bound I have, and it is at most quadratic, so it can refute the linear DL($P$) but never wDL or [[S0832]].

**Question 1.8.** Is there a family of dependencies $D$ of $K$ flats on $n$ bits with $K=n^{\omega(1)}$ and $\rho_2(e_2(D))\ge K^{1+\delta}$? A yes refutes DL($P$) for every polynomial $P$ (Prop 1.7), leaving wDL open. I found no candidate. Random dependencies are not available (a dependency is two representations of one function), and the structured ones I tried have small $e_2$: hyperplane families (quadratic, $\rho_2\le n/2+1$), refinements, and two ladders $P,P'$ of one quadric $q$, where $e_2(P\cup P')=e_2(P)+e_2(P')+(q+c+1)$ and the degree-$4$ parts of $e_2(P)$, $e_2(P')$ cancel (both are the divided square $\beta^{[2]}$ of the polar form $\beta$, well defined mod $2$ since $(\tilde\beta\wedge\tilde\beta)/2\bmod2$ does not depend on the integral lift $\tilde\beta$), leaving a cubic ($\rho_2=O(n^3)$). All of these have $K\le\mathrm{poly}(n)$, so they do not test the question.

*Heuristic (no claim).* The $k$-th digit of $c/2$ is bit $k+1$ of $c$, i.e. $e_{2^{k+1}}(D)\bmod2$, a sum of $2^{k+1}$-fold intersections. An integral representation by $K'$ states produces, at digit $k$, sums of $2^k$-fold intersections of its own supports, plus phase terms. Matching the two suggests $K'\approx K^2$ rather than $K'\approx K$: a quadratic DL is plausible, and the linear one doubtful. Either form gives Prop 1.2(1),(3) at bounded depth.

## 2. (B) S0834 at m = 2: integral rank of products of quadric indicators

Blocks: `B:c` is the level set $\{q=c\}$ of $q=x_0x_1+x_2x_3+\cdots(+x_{B-1}$ if $B$ odd$)$ on $B$ bits, half-rank $\lfloor B/2\rfloor$. Products are on disjoint blocks. Since $\chi_R\ge\rho_2$ ([[S0821]](ii)) and $\chi_R(\otimes\mathbf 1_{Q_j})\le\prod\chi_R(\mathbf 1_{Q_j})$ ([[S0821]](iv)), an exact $\rho_2$ equal to the product of the ladder costs ([[S0822]]) determines $\chi_R$.

### 2.1 Search method and completeness

Three independent exact methods.
1. **SAT, plain** (`scripts/r29_19_f2prod.py`, `scripts/r29_19_batch.py`, route 08's encoder `scripts/r29_08_f2rank.py`, solver kissat): "$g$ is a sum of exactly $r$ distinct flats", flats in reduced row echelon form, lex-ordered. Minimal decompositions have distinct flats, so UNSAT for all $r'\le r$ proves $\rho_2>r$; SAT witnesses are decoded and re-verified pointwise.
2. **SAT, cube split** (`scripts/r29_19_cubes.py`): flat $0$ is forced through $x_0=\min\mathrm{supp}\,g$ (every decomposition has a flat through $x_0$, as $x_0$ is covered an odd number of times), the other $r-1$ flats get a prescribed non-increasing codimension profile, lex order within equal codimensions; all (codim of flat $0$) $\times$ (profile) cubes are solved. Complete by the same argument. Validated on `2:0 2:0` ($\rho_2=4$).
3. **Meet in the middle** (box, `scripts/r29_19_mitm.py`, numpy only, $n\le6$): all $26387$ flats of $\mathbb F_2^6$ as 64-bit masks, $S_2=\{0\}\cup\{\text{flats}\}\cup\{F\oplus F'\}$ sorted ($|S_2|=290112400$); $\rho_2\le3$: $(g\oplus\text{flats})\cap S_2$; $\le4$: $(g\oplus S_2)\cap S_2$; $\le5$: $(g\oplus F_1\oplus S_2)\cap S_2$ for $F_1$ over orbit representatives of flats under $H=\prod_b\mathrm{Aut}(\text{block }b)$ (affine automorphisms of each block's level set, found by brute force over $\mathrm{AGL}(B,2)$ and asserted to fix $g$), complete because $H$ maps decompositions to decompositions. Hash-table filter, exact verification of candidates.

### 2.2 Results

**Computed 2.1 (single blocks).** $\rho_2$(`2:0`)$=2$, $\rho_2$(`4:0`)$=3$, $\rho_2$(`4:1`)$=2$, $\rho_2$(`3:0`)$=2$, $\rho_2$(`6:0`)$=4$, $\rho_2$(`6:1`)$=3$: level $0$ gives $r+1$, level $1$ gives $r$, matching the ladder ([[S0822]]) exactly, so $\chi_R=\rho_2$ for each block. (`6:0`, `6:1`: plain SAT in the batch log; the others: `uv run --with numpy python scripts/r29_19_cubes.py 1 3 4 25 B:c`, each under 1 s.)

**Computed 2.2 (products, $m=2$ and $m=3$).** $u\otimes v$ means the product of the two block indicators on disjoint blocks; "product" is $\rho_2(u)\rho_2(v)$, "additive" is $\rho_2(u)+\rho_2(v)-1$.

| target | $n$ | $\lvert\mathrm{supp}\rvert$ | exact $\rho_2$ | product | additive | method (all UNSAT below, SAT/construction at the value) |
|---|---|---|---|---|---|---|
| `2:0 2:0` | 4 | 9 | **4** | 4 | 3 | SAT plain $r\le3$, cubes $r\le3$, MITM $r\le3$; witness at $4$ |
| `2:0 4:1` | 6 | 18 | **4** | 4 | 3 | SAT plain $r=3$, cubes $r\le3$ |
| `3:0 3:0` | 6 | 16 | **4** | 4 | 3 | SAT plain $r=3$, cubes $r\le3$, witness at $4$ |
| `2:0 4:0` | 6 | 30 | **6** | 6 | 4 | SAT plain $r\le5$ ($r=5$: 495 s); MITM $r\le5$ independently (132 orbit reps, $|H|=4320$, 906 s) |
| `4:1 4:1` | 8 | 36 | **4** | 4 | 3 | SAT plain $r=3$ (3 s), cubes $r\le3$ (405 cubes) |
| `2:0 2:0 2:0` | 6 | 27 | $\ge6$ | 8 | 4 | SAT plain $r\le5$ ($r=5$: 494 s); MITM $r\le5$ independently (612 reps, $|H|=216$, 4229 s); plain SAT $r=6$ timed out (3000 s); cubes $r=6$: $3233$ of $3234$ cubes UNSAT, cube (codim $2$; $4,4,3,3,3$) TIMEOUT at 900 s (6944 s total), so $r=6$ is undecided; $r=7$ still running at hand-back (`logs/r29_19_cubes_triple.log`) |

In every case the value is the product, so $\chi_R$ of the product equals the product of the blocks' integral ranks (upper bound by tensoring ladders, [[S0821]](iv)): **integral rank and flat rank are multiplicative on every quadric product computed.** The "additive-like" alternative ($\rho_2(u)+\rho_2(v)-1$, which a single ladder on $q_1+q_2$ would suggest) is excluded in all five discriminating cases.

### 2.3 Larger blocks by restriction, and what it means

**Lemma 2.4 (restriction). Proved.** For a flat $A$: $\rho_2(g|_A)\le\rho_2(g)$ and $\chi_R(t|_A)\le\chi_R(t)$ (a flat, or a stabilizer state, restricted to $A$ is one or vanishes). A quadric $q=\sum_{j\le r}x_{2j-1}x_{2j}$ restricted to $\{x_{2j-1}=x_{2j}=0,\ j>r'\}$ is the same form of half-rank $r'$, same level.

**Corollary 2.5 (Proved, from 2.2 and 2.4).** The half-rank-$(2,2)$ level-$0$ square `4:0 4:0` on $8$ qubits ($\chi\le4$) has $6\le\rho_2\le\chi_R\le9$ (restriction to `2:0 4:0`), above the additive value $5$; likewise `2:0 6:0` has $6\le\rho_2\le\chi_R\le8$ (additive $5$). For `4:0 4:1`, `2:0 6:1` the restriction bound is $4$ (= additive), upper $6$; exact values not computed (n = 8 SAT at $r\ge5$ was not attempted within this route's budget, see Hand-back).

**Conjecture 2.6 (multiplicativity on quadric products).** For quadric level sets $Q_1,\dots,Q_m$ on disjoint blocks, $\rho_2(\otimes_j\mathbf 1_{Q_j})=\prod_j\rho_2(\mathbf 1_{Q_j})$, hence (ladder) $\chi_R(\otimes_j\mathbf 1_{Q_j})=\prod_j\chi_R(\mathbf 1_{Q_j})\in\big[\prod r_j,\prod(r_j+1)\big]$. Evidence: Computed 2.2 (all five $m=2$ cases exact and equal to the product; $m=3$, $r=1$: $\ge6$ of the predicted $8$). This is S0834 with $c=1$.

*Consequences (Proved implications, route 11 B5.6 / S0834).* Conjecture 2.6, or any $(cr)^m$ version, refutes [[S0832]]: with $m=r=\sqrt{n/2}$ level-$0$ blocks, $\chi\le2^m$ while $\chi_R\ge r^m=2^{\frac12\sqrt{n/2}\log_2(n/2)}$, superpolynomial in $n\chi$. It leaves [[S0828]] untouched (presented depth $2m\le2\log_2\chi$, [[S0125]]-type towers). So the data say: **the depth-$0$ law is very probably false, and the logarithm in S0828 is needed** (it is exactly the depth of the tensor tower). By Prop 1.3 they also say that a division lemma can only be multiplicative.

## 3. (C) Conjecture B3.5: atoms of one-strand sign chains

Notation of [[S0562]]. For $1\le k\le L$ put $E=T^k_a\cap(F^{k-1}_j+c_j)$ (a flat, possibly empty), for $k=0$ put $E=T^0_a$; on $E$ the sign $\epsilon_k$ is constant ($=e_j$, resp. $=1$), call it $\epsilon_E$. "Free" is route 11's notion ([[S0825]](b)): a non-flat atom $N$ is free if some flat $C\supseteq N$ is a union of atoms all flat except $N$.

**Theorem 3.1 (the atoms of a sign chain). Proved.** The atoms of $V=\mathrm{span}$(pieces) are exactly the nonempty sets among
- (i) $k<L$: the *Z-atoms* $(E\cap F^k_{j'})\times k$ (flats) and the *non-Z atom* $N_E=(E\setminus Z_k)\times k=\{x\in E:(-1)^{q^k_a(x)}=-\epsilon_E\}\times k$;
- (ii) $k=L$: the two level sets $(E\cap\{(-1)^{q^L_a}=\pm\epsilon_E\})\times L$ of $q^L_a$ on $E$.

*Proof.* At a point $(x,k)$, $x\in G_k$, the nonzero entries of the signature are: $u'^k_a(x)=(-1)^{q^k_a(x)}$ for the $a$ with $x\in T^k_a$ (and $u^0_a(x)=1$ if $k=0$); $B^{k-1}_j=e_j$ for the $j$ with $x\in F^{k-1}_j+c_j$ ($k\ge1$); $B^k_{j'}=\epsilon_k(F^k_{j'})$ for the $j'$ with $x\in F^k_{j'}$, which exists iff $k<L$ and $x\in Z_k$. Points off $\bigcup_kG_k\times k$ have zero signature. The pieces $u'^k_a$ are nonzero only at level $k$, so a signature determines $k$, then $a$, $j$, the value $(-1)^{q^k_a(x)}$ and $j'$ (if any), and conversely these data determine it. For $k<L$, $x\in Z_k$ iff $(-1)^{q^k_a(x)}=\epsilon_E$ iff $x$ lies in some $F^k_{j'}$; so $E\cap Z_k$ splits by $j'$ into the sets $E\cap F^k_{j'}$ (on which the value is $\epsilon_E$), and $E\setminus Z_k$ is one class. For $k=L$ there is no $j'$. $\square$

**Corollary 3.2 (which atoms are free). Proved.** (a) Every non-flat atom at a level $k<L$ is free: $C=E\times k$ is a flat, and $C=N_E\sqcup\bigsqcup_{j'}(E\cap F^k_{j'})\times k$. (b) At the top level, $E$ carries a non-free atom iff both level sets of $q^L_a|_E$ are non-flat, iff $q^L_a|_E$ has half-rank $\ge2$, or half-rank $1$ and is balanced ($q=\ell_1\ell_2+\ell_0$ with the linear part of $\ell_0$ outside $\mathrm{span}(\ell_1,\ell_2)$). Then **neither** top atom of $E$ is free.

*Proof.* (b) If $N$ is one top atom of $E$ and $C\supseteq N$ is a flat that is a union of atoms, then $C\cap(E\times L)$ is a flat that is a union of atoms of $E\times L$ containing $N$: it is $N$ (so $N$ is flat) or all of $E\times L$ (so it contains the other top atom). Hence $N$ is free iff it is a flat or the other top atom is a flat. Level sets of a quadratic $q$ of half-rank $r\ge1$ on a $d$-flat have sizes $2^{d-1}\pm2^{d-1-r}$ (unbalanced) or $2^{d-1}$ (balanced). A power of $2$ occurs only for the small set at $r=1$ unbalanced ($\{\ell_1\ell_2=1\}$ after a change of basis: a codim-$2$ flat), or for a balanced set of size $2^{d-1}$, which would be a hyperplane coset $H$ with $q|_H$ constant; then $B_q$ vanishes on $\mathrm{dir}H$, forcing $r=1$ and $\mathrm{dir}H=\ker\lambda$ with $\lambda\in\{\ell_1,\ell_2,\ell_1+\ell_2\}$, and $q|_H$ is $\ell_0$ plus a multiple of $\ell_2$ (or $\ell_1$), non-constant since $\ell_0$ is independent: contradiction. For $r=0$ both level sets are flats. $\square$

**Refuted: Conjecture B3.5 in route 11's form ("every non-flat atom of a sign chain is free, so $V^{\rm at}$ gives relaxed exponent $0$ at dimension $|\mathcal A|\le2M$").** Two independent failures.

**Example 3.3 (non-free atoms; Computed).** $m=4$, $L=1$, $n=5$, $M=6$: $T^0=\mathbb F_2^4$, $q^0=x_1x_4$, $Z_0=F^0_1\sqcup F^0_2$ with $F^0_1=\{x_1=0\}$, $F^0_2=\{x_1=1,x_4=0\}$, $c_j=0$, $e_j=+1$; $T^1_1=\{x_1=0\}$ with $q^1_1=x_2x_3+x_4$ (half-rank $1$, balanced), $T^1_2=F^0_2$ with $q^1_2=0$. `uv run --with numpy python scripts/r29_19_chain.py` (1 s): the chain sum is $-\mathbf 1_{Z_1\times1}$; $6$ nonzero atoms, so $V=V^{\rm at}$; two non-flat atoms, neither free; $\Sigma(V)$ has $38$ rays, exps $[0,0,0,0,0,2]$, $a_{\max}(V)=2$ and $e^{\min}(V,t)=2$. So the atom closure gives nothing here. Adding the single ladder state $\mathbf 1_{\{x_1=0,x_4=1\}\times1}$ ([[S0822]]: $\mathbf 1_{\{q=1\}}=(-1)^{x_4}\mathbf 1_{\{x_2=x_3=1\}}+\mathbf 1_{\{x_4=1\}}$ on $E$) gives $V'$ of dimension $7$ with $96$ rays and $a_{\max}(V')=0$.

**Example 3.4 (cubically many atoms; Proved by construction).** $m=3s+2$, coordinates $(y^1,y^2,y^3,z)\in(\mathbb F_2^s)^3\times\mathbb F_2^2$, $L=2$, $p=2^s$. Level 0: $T^0=\mathbb F_2^m$, $q^0=z_1z_2$; $F^0$: the $p$ flats $\{z_1=0,y^1=v\}$ and $\{z_1=1,z_2=0\}$; all $c=0$, $e=+1$. Level 1: $T^1$: $\{z_1=0,y^2=w\}$ ($p$ flats) and $\{z_1=1,z_2=0\}$, $q^1=0$, so $Z_1=G_1$; $F^1$: $\{z_1=0,y^3=u\}$ ($p$ flats) and $\{z_1=1,z_2=0\}$, $c=0$, $e=+1$. Level 2: $T^2=\{z_1=0\},\{z_1=1,z_2=0\}$, $q^2=0$. Then $M=3p+7$ and by Theorem 3.1 the level-$1$ Z-atoms $\{z_1=0,y=(v,w,u)\}\times1$ are $p^3$ distinct atoms: $|\mathcal A|\ge((M-7)/3)^3$.

**Theorem 3.5 (every sign chain has relaxed exponent 0 at polynomial dimension). Proved.** Let $V$ be the span of a sign chain ([[S0562]]) with $M$ pieces on $\mathbb F_2^m\times\mathbb F_2^r$. Let $V'$ be spanned by: the indicators of the flat atoms; $\mathbf 1_{E\times k}$ for every nonempty $E$ at a level $k<L$; and for every nonempty top $E$ the state $\mathbf 1_{E\times L}$ and the ladder states ([[S0822]]) of one top atom $(E\cap\{q^L_a=c\})\times L$. Then $V\subseteq V'$, $L_V\subseteq L_S(V')$, and
$$\dim V'\le|\mathcal A|+\#\{E\}+\textstyle\sum_{E\ \rm top}(r_E+1)\le 2M^3+(\lfloor m/2\rfloor+2)M^2,$$
$r_E\le\lfloor m/2\rfloor$ the half-rank of $q^L_a|_E$. Hence every $t\in L_V$ has $e^{(K)}(t)=0$ with $K\le2M^3+(m/2+2)M^2\le(nM)^3$ ($n=m+r\ge2$, $M\ge2$): sign chains satisfy [[S0828]] with exponent $0$ and $C=3$.

*Proof.* Every vector of $V$ is atom-constant, so $L_V\subseteq\bigoplus_aR\mathbf 1_a$ ([[S0825]]). Each $\mathbf 1_a$ lies in $L_S(V')$: flat atoms are states of $V'$; for $k<L$, $\mathbf 1_{N_E}=\mathbf 1_{E\times k}-\sum_{j'}\mathbf 1_{(E\cap F^k_{j'})\times k}$ (Corollary 3.2(a)); at the top, the ladder writes $\mathbf 1_{E\cap\{q=c\}}$ as a sum with coefficients $1$ of at most $r_E+1$ stabilizer states (Theorem B5.1 of route 11, [[S0822]]; restricted to the flat $E\times L$), and the other atom is $\mathbf 1_{E\times L}$ minus it. So $V^{\rm at}\subseteq V'$ and $\bigoplus_aR\mathbf 1_a\subseteq L_S(V')$. Counting (Theorem 3.1): at level $k$ the sets $E$ number at most $|T^k|\,|F^{k-1}|$ (at most $|T^0|$ at $k=0$), and each carries at most $|F^k|+1$ atoms ($|F^L|:=1$), so $\#\{E\}\le M^2$ and $|\mathcal A|\le\sum_k|T^k||F^{k-1}|(|F^k|+1)\le2M^3$. $\square$

*Remarks.* (1) Example 3.4 shows the cubic count of atoms is attained up to constants, so the atom closure itself is not linear in $M$; whether a **linear** $V'$ exists for all sign chains (route 11's quantitative B3.5, $\dim V'\le CM(n/2+1)$) is left open (**Question 3.6**); it does not matter for [[S0828]]. (2) With route 11's [[S0826]] (two-strand chains, dimension $M+1$) every sign-chain family built so far is relaxed-depth $0$ at dimension $\le(nM)^3$. (3) What the sign chains really are: depth carried by atoms that are flats or flat-complements, plus at most one quadric level set per top cell; the ladder removes the latter at linear cost.

## 4. Claims table

| claim | label | card |
|---|---|---|
| Lemma 1.1 (DL reductions: unit case = deepest carry; DL = removing relaxed depth 1) | Proved | S0986(i) |
| Prop 1.2 (exchange rate $\chi_R(\varpi^{e-j}t)\le P^jM$; S0832 at bounded depth; S0828 only constants) | Proved | S0986(ii),(iii) |
| Prop 1.3 (S0834 excludes an additive DL) | Proved | S0986(iv) |
| Lemma 1.4, Props 1.5, 1.6, 1.6' (DL for same-flat pairs, refinable, affine-trace real dependencies; wDL with exponent $\mu$ for real multiplicity $\le\mu$) | Proved | S0987 |
| Prop 1.7 (halving obstruction $\chi_R(c/2)\ge\rho_2(e_2)$) | Proved | S0988 |
| DL in general; linear vs quadratic form | Question | S0985, S0989 |
| digit heuristic "quadratic DL" | heuristic, no claim | -- |
| Computed 2.1, 2.2 (exact $\rho_2$, hence $\chi_R$, multiplicative on all computed quadric products) | Computed | S0990 |
| Lemma 2.4, Cor 2.5 (restriction; `4:0 4:0` and `2:0 6:0` have $\rho_2\ge6$, super-additive) | Proved | S0990 |
| Conjecture 2.6 (multiplicativity of $\rho_2$ on quadric products) | Conjecture | S0991 |
| Theorem 3.1, Cor 3.2 (atoms of a sign chain; which are free) | Proved | S0980 |
| Route 11's B3.5 ("all non-flat atoms free", "$|\mathcal A|\le2M$") | Refuted | S0981, S0982 |
| Theorem 3.5 (sign chains: exponent $0$ at dimension $\le(nM)^3$) | Proved | S0983 |
| Question 3.6 (linear dimension for sign chains) | Question | S0984 |

## 5. Commands

- `uv run --with numpy python scripts/r29_19_chain.py` (1 s): Example 3.3.
- `uv run --with numpy python scripts/r29_19_cubic.py` (2 s): Example 3.4 at $s=2$.
- `uv run --with numpy python scripts/r29_19_f2prod.py 1 4 2:0 2:0 --timeout 20`; `... 1 6 2:0 4:0 --timeout 25` (plain SAT, $r\le4$).
- Background: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_19_batch.py 3000 5,5,2:0,4:0 3,3,2:0,4:1 3,3,3:0,3:0 3,3,4:1,4:1 2,4,6:1 3,5,6:0 5,8,2:0,2:0,2:0 > attacks/round29-depth/logs/r29_19_batch.log 2>&1 &`.
- `uv run --with numpy python scripts/r29_19_cubes.py 1 3 6 25 4:1 4:1` (23 s); `... 1 3 6 25 2:0 4:1`; `... 1 4 6 25 3:0 3:0`; `... 1 4 6 60 2:0 2:0`; singles `... 1 3 4 25 B:c`.
- Background: `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_19_cubes.py 6 7 6 900 2:0 2:0 2:0 > attacks/round29-depth/logs/r29_19_cubes_triple.log 2>&1 &` (r = 6 took 6944 s; r = 7 still running at hand-back).
- Box: `ssh stabrank-r28 'cd ~/stabrank-research && nohup python3 -u scripts/r29_19_mitm.py 5 3 2:0 4:0 > logs/r29_19_mitm_a.log 2>&1 < /dev/null &'` and the same with `2:0 2:0 2:0` (`logs/r29_19_mitm_b.log`); test run `python3 -u scripts/r29_19_mitm.py 5 2 2:0 2:0`.

## Hand-back

**Status: DONE** (theory plus exact computations; laptop SAT and box meet-in-the-middle; no ledger edits, no git). Cards S0980 to S0991 in `cards-19/`.

**(A) Division lemma.** Not proved in general; not refuted.
1. *What it is* (Proved, S0986(i)): DL($P$) ⟺ "relaxed depth 1 is removable at a factor $P(n)$". It reduces to unit coefficients, i.e. to the deepest carry of one valuation class.
2. *What it gives* (Proved, S0986(ii),(iii)): an exchange rate, $\chi_R(\varpi^{e-j}t)\le P(n)^jM$. Hence $\chi_R(t)\le P^{e}\chi(t)$, i.e. **S0832 at bounded depth**. For **S0828 it gives only constants**: division converts depth into dimension exponentially, so it removes $O(\log(nM)/\log P)$ levels, which S0828's $O(\log)$ already allows. It cannot lower linear depth; the sign chains' linear depth is removed by atoms (C), not by division.
3. *Additive form is dead if S0834 holds* (Proved, S0986(iv)). On quadric towers the levels are realised at factor about $(r+1)/2$ per level.
4. *Proved cases* (S0987): same-flat pairs ($\le3(n/2+1)$ states); flat-refinable dependencies; real dependencies with affine traces ($\le K$; the refinement there would need $2^K$ cells); **real dependencies of multiplicity $\le\mu$: $\chi_R(c/2)\le\sum_{k\le\mu}\binom Kk$**, via the Newton series $c/2=\sum_{k\ge2}(-2)^{k-2}\binom ck$.
5. *Where it fails to go through.* (a) With phases, the intersections $A_l\cap\{\tau_l=\zeta\}$ are products of quadric level sets, so the general case contains (B). (b) The only lower bound is $\chi_R(c/2)\ge\rho_2(e_2)\le\binom K2$ (S0988). This can kill the linear DL (Question S0989), never the weak one. A digit heuristic suggests that the true form is quadratic.

**(B) S0834 at m = 2: multiplicative in every computed case** (Computed, S0990). Exact $\rho_2$, hence $\chi_R$:
- `2:0⊗2:0` is $4$; `2:0⊗4:1` is $4$; `3:0⊗3:0` is $4$; `2:0⊗4:0` is $6$; `4:1⊗4:1` is $4$ (8 qubits).
- Each value equals the product of the factors' ladder costs. The additive-like value is excluded in all five discriminating cases.
- `2:0⊗2:0⊗2:0` is $\ge6$ (product $8$).
- By restriction, `4:0⊗4:0` and `2:0⊗6:0` (8 qubits) have $\rho_2\ge6$, above additive.

This is completeness-checked by three methods: plain SAT, cube-split SAT, and meet in the middle. Conjecture S0991 states exact multiplicativity. With it, **S0832 (depth-0 law) is false**, and the $\log$ in S0828 is necessary: it is exactly the presented depth of the tensor tower.

**(C) B3.5. Refuted as stated; replaced by a theorem.**
- *Atom classification* (Proved, S0980). Below the top, every non-flat atom is a flat-complement inside a flat cell, hence free. At the top, a cell carries two quadric level sets, non-free iff the top quadric there has half-rank $\ge2$ or is balanced of half-rank $1$.
- *Counterexample* (S0981, $M=6$, 5 qubits). Here $V^{\rm at}=V$ and $a_{\max}=2$. One ladder state gives $a_{\max}=0$.
- *Atom count* (S0982). Atoms can number about $(M/3)^3$.
- *Replacement* (Proved, S0983). **Every sign chain has $L_V\subseteq L_S(V')$ with $\dim V'\le2M^3+(m/2+2)M^2\le(nM)^3$**: exponent $0$, so S0828 holds on all sign chains. A linear bound is Question S0984.

**What S0828 now rests on.** S0828 is still a conjecture.
- *Verified families:* sign chains (one-strand S0983, two-strand S0826), sieve pairs and rank-2 spans (S0824, S0823), towers (presented depth $2\log_2M$).
- *Shape the data imposes on any proof:* S0990/S0991 make an exponent-$0$ law (S0832) very unlikely, so a proof must keep tensor depth. It must be additive over factors at about $2$ per factor, and it must remove chain-type depth by atoms and ladders at polynomial cost.
- *What would refute it:* a family with depth $\omega(\log nM)$ that survives every polynomial enlargement. The only robust lower-bound mechanism is S0740's counting.

**Next.**
1. Exact $\rho_2$ of `4:0⊗4:0`, $r=6..8$ (SAT cubes, 8 qubits, many hours).
2. Prove even $\rho_2(g\otimes\mathbf 1_{\{x_1x_2=0\}})=2\rho_2(g)$; it holds in the three exact cases $g\in\{$`2:0`, `4:1`, `4:0`$\}$. For $g=$`2:0 2:0` only $\ge6$ of $8$ is known; at $r=6$ one cube is undecided.
3. The phased DL for multiplicity $2$.
