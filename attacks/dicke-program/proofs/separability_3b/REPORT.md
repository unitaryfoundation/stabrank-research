# Separability at the cells (3,b): data at (3,5) and (3,6), and the fixed-a form of S0336

Date: 2026-10-03. Private. Scope: question S0336 (is every optimal decomposition of $\psi_{a,b}$ $c$-separable for some fixed $c>0$) in the regime $a=3$, $b$ growing.

## 0. Summary

The lists at (3,5) and (3,6) are partial. Complete lists are not obtainable here: the complete (3,5) list needs case B1 of the one-up trichotomy, that is AllDec$(g_2\otimes g_3,5)$, which `structured_rank/DESIGN.md` (Section 5) estimates at $10^4$ to $6\cdot10^4$ CPU-hours, and the complete (3,6) list is the all-visible lift of the complete (3,5) list.

The question asked of the data (does the best $c$ stay at $1/3$ along $a=3$) is settled by two short propositions and needs no list. Every optimal decomposition of $\psi_{3,b}$, $b\ge2$, is $\frac13$-separable, because a single annihilated term under a projection of type (R) already gives drop $1=\frac13 a$ (Proposition 2). At (3,6) the largest $c$ is exactly $1/3$ for every optimal decomposition, because the drops are capped by differences of $\gamma$ (Proposition 1). So no decomposition at (3,6) fails $\frac13$-separability, and none exceeds it. The same two facts show that at $a=3$ the definition of S0337 is met for a trivial reason and carries no evidence for S0336.

For task 2 the outcome is (iii), a precisely stated missing lemma, together with a proved conditional bound of type (i). Theorem 5: for every decomposition $T$ of $\psi_{3,b}$ over the structured dictionary, $49\,|T|\ge 51\lceil b/2\rceil-2\,|T_E|$, where $T_E$ is the set of terms that are entangled across $L\mid R$ in the sense defined in Section 3. The missing lemma is a bound $|T_E|\le(\frac12-\varepsilon)b$ on optimal decompositions; it would give $\lambda(3)\ge\frac12+\frac{2\varepsilon}{49}$, the first slope above the additive bound. No construction of type (ii) was found.

## 1. Notation

Notation is that of `proofs/quadratic_weight2.tex` and cards S0301, S0337. $L=\{1,\dots,a\}$, $R=\{a+1,\dots,a+b\}$, $\psi_{a,b}=W_a\otimes W_b$, $\gamma(a,b)=\chi(\psi_{a,b})$, with the convention $\gamma(0,b)=0$. A decomposition $T$ of $\psi_{a,b}$ is a finite set of stabilizer states whose span contains $\psi_{a,b}$; it is optimal if $|T|=\gamma(a,b)$. $Q_{u,v}$ is the Hermitian Pauli operator with $X$-part $u$ and $Z$-part $v$, and $\mathcal L_s$ is the Lagrangian of a stabilizer state $s$, the set of $(u,v)$ with $Q_{u,v}s=\pm s$. For a triple $(u,v,\epsilon)$ with $\epsilon=\pm1$ and $\Pi=(\mathbb 1+\epsilon Q_{u,v})/2$, the drop on $T$ is $|T|-\dim\operatorname{span}\{\Pi s:s\in T\}$. Write $d_L(T)$ for the largest drop over triples with $|u_L|\ge2$ and $d_R(T)$ for the largest drop over triples with $|u_R|\ge2$. Then $T$ is $c$-separable exactly when $d_L(T)\ge cb$ or $d_R(T)\ge ca$, and the largest such $c$ is $c^*(T)=\max(d_L(T)/b,\ d_R(T)/a)$.

$\mathcal D(a,b)$ is the structured dictionary of S0326: the stabilizer states $s$ with $Z_Ls=-s$ and $Z_Rs=-s$. Every term of every optimal decomposition lies in it. The differences of $\gamma$ are $\Delta_L(a,b)=\gamma(a,b)-\gamma(a-2,b)$ and $\Delta_R(a,b)=\gamma(a,b)-\gamma(a,b-2)$. The slope is $\lambda(a)=\lim_b\gamma(a,b)/b$ (S0350).

## 2. Two general bounds on the drops

Proposition 1 (cap). Let $a\ge2$, $b\ge1$, let $T$ be a decomposition of $\psi_{a,b}$, not necessarily optimal, and let $(u,v,\epsilon)$ have $|u_L|\ge2$. Then the drop of $(u,v,\epsilon)$ on $T$ is at most $|T|-\gamma(a-2,b)$. In particular $d_L(T)\le\Delta_L(a,b)$ for every optimal $T$, and symmetrically $d_R(T)\le\Delta_R(a,b)$.

Proof. This is the computation inside the proof of S0337, read as an upper bound. Pick $p\ne q$ in the support of $u_L$ and restrict to $x_p=x_q=0$. The vector $Q_{u,v}\psi_{a,b}$ is supported on the strings $x+u$ with $x$ of bidegree $(1,1)$, and $(x+u)_p=(x+u)_q=0$ would force $x_p=x_q=1$, so its restriction vanishes and the restriction of $\Pi\psi_{a,b}$ is $\frac12\psi_{a-2,b}$ (zero when $a=2$). The restrictions of the vectors $\Pi s$ are stabilizer states or zero and span a space of dimension at most $|T|-\text{drop}$ containing $\frac12\psi_{a-2,b}$. Hence $\gamma(a-2,b)\le|T|-\text{drop}$. $\square$

Proposition 2 (floor). Let $a\ge1$, $b\ge2$, and let $T$ be an optimal decomposition of $\psi_{a,b}$. Then some term $s\in T$ has an element $(u,v)\in\mathcal L_s$ with $|u_R|\ge2$, and $d_R(T)\ge1$. Symmetrically $d_L(T)\ge1$ when $a\ge2$, $b\ge1$.

Proof. Suppose every element of every $\mathcal L_s$, $s\in T$, has $u_R=0$. The projection of $\mathcal L_s$ to the $X$-part is the direction space of the support of $s$, so the support of $s$ has a single $R$-part $y_s$ and $s=t_s\otimes|y_s\rangle$ with $t_s$ a stabilizer state on $L$. Write $\psi_{a,b}=\sum_sc_ss$. Applying $\mathbb 1\otimes\langle f_j|$ for a unit string $f_j$ gives $W_a=\sum_{s:\,y_s=f_j}c_st_s$, so at least $\chi(W_a)=\lceil a/2\rceil$ terms have $y_s=f_j$ (S0030). These sets are disjoint for distinct $j$, so $|T|\ge b\lceil a/2\rceil>\lceil a/2\rceil\lceil b/2\rceil\ge\gamma(a,b)$ for $b\ge2$ (S0318), a contradiction. So some $s$ and $(u,v)\in\mathcal L_s$ have $u_R\ne0$. By S0316, $(0,\mathbf 1_R)\in\mathcal L_s$, and $\mathcal L_s$ is isotropic, so $\langle u,\mathbf 1_R\rangle=|u_R|\bmod 2=0$ and $|u_R|\ge2$. With $\eta$ the eigenvalue of $Q_{u,v}$ on $s$, the projection $(\mathbb 1-\eta Q_{u,v})/2$ annihilates $s$, so its drop is at least $1$. $\square$

Corollary 3. For $a,b\ge2$ every optimal decomposition $T$ of $\psi_{a,b}$ satisfies
$$\frac1{\min(a,b)}\ \le\ c^*(T)\ \le\ \max\Bigl(\frac{\Delta_L(a,b)}b,\ \frac{\Delta_R(a,b)}a\Bigr).$$
In particular every optimal decomposition of $\psi_{3,b}$, $b\ge3$, is $\frac13$-separable. Also, the proof of S0337 uses its hypothesis only through the cap: it needs only that for all $a,b\ge a_0$, $\Delta_L(a,b)\ge cb$ or $\Delta_R(a,b)\ge ca$, a property of the function $\gamma$ alone, which S0336 implies and which already gives the quadratic bound.

Corollary 4 (the row $a=3$). For $b\ge3$: $\Delta_R(3,b)\in\{1,2\}$ and $d_R(T)\in\{1,2\}$ for every optimal decomposition $T$ of $\psi_{3,b}$; $d_L(T)\le\gamma(3,b)-\lceil b/2\rceil$; and $\lambda(3)=\frac12+\frac12\delta$, where $\delta$ is the density of $\{k:\Delta_R(3,2k)=2\}$, which exists and is at most $2/3$ (the same holds along odd $b$). At $b=6k$, $d_L(T)\le b/3$, so $c^*(T)\in\{1/3,2/3\}$, with $c^*(T)=2/3$ only if $\Delta_R(3,6k)=2$. At (3,6): every optimal decomposition has $d_R(T)=1$, $d_L(T)\in\{1,2\}$ and $c^*(T)=1/3$ exactly.

Proof. $\Delta_R(3,b)\ge d_R(T)\ge1$ by Propositions 1 and 2, and $\Delta_R(3,b)\le\gamma(3,2)=2$ by subadditivity in $b$ (S0350). The cap on $d_L$ is Proposition 1 with $\gamma(1,b)=\lceil b/2\rceil$. Telescoping, $\gamma(3,2k)=2+(k-1)+|\{2\le j\le k:\Delta_R(3,2j)=2\}|$, and $\gamma(3,2k)/2k\to\lambda(3)$, so the density exists and equals $2\lambda(3)-1\le2/3$ (S0350). $\gamma(3,6k)\le k\gamma(3,6)=5k$ gives $d_L\le 5k-3k=b/3$. At (3,6), $\Delta_R=5-4=1$ and $\Delta_L=5-3=2$ (S0323, S0322). $\square$

Consequence for the trend along $b$ at $a=3$. The best $c$ never goes below $1/3$ and equals $1/3$ on a set of $b$ of positive density, but both facts are forced: the (R) criterion at $a=3$ asks for drop $3c$, which is one annihilated term when $c=1/3$. The informative quantity in this regime is $d_L(T)/b$, which is at most $(\gamma(3,b)-\lceil b/2\rceil)/b$, equal to $1/3,\ 1/2,\ 2/5,\ 1/3$ at $b=3,4,5,6$ and tending to $\lambda(3)-\frac12\in[0,\frac13]$. A linear lower bound $d_L(T)\ge cb$ on all optimal decompositions of $\psi_{3,b}$ would give $\lambda(3)\ge\frac12+c$, which is open; conversely if $\lambda(3)=\frac12$ then $d_L(T)=o(b)$ for every optimal decomposition, which is alternative (ii) at $a=3$. For general fixed $a$: $d_L(T)\ge cb$ on all optimal decompositions gives $\lambda(a)\ge\lambda(a-2)+c$.

## 3. A conditional bound at $a=3$ and the missing lemma

For a stabilizer state $s$ on $L\cup R$, the $L$-support of $s$ is the set of $x_L$ over the support of $s$, and an $L$-local symmetry is an element $(u,v)\in\mathcal L_s$ with $u_R=0$ and $v_R=0$. For a decomposition $T\subseteq\mathcal D(a,b)$ put

- $T_{pt}$: the terms whose $L$-support is a single point;
- $T_X$: the terms with an $L$-local symmetry with $u\ne0$ (their $L$-support is not a point);
- $T_E=T\setminus(T_{pt}\cup T_X)$: the terms with $L$-support of at least two points whose $L$-local symmetries are all of $Z$-type. Every product term $t\otimes r$ with $t$ not a basis state lies in $T_X$, so the terms of $T_E$ are entangled across $L\mid R$.

Proposition 4 (pigeonhole). Let $a\ge2$ and $T\subseteq\mathcal D(a,b)$ a decomposition of $\psi_{a,b}$. Then $d_L(T)\ge|T_X|/K_a$ with $K_a=(2^{a-1}-1)2^a$; $K_3=24$.

Proof. For $s\in T\subseteq\mathcal D(a,b)$, $(0,\mathbf 1_L)\in\mathcal L_s$ with eigenvalue $-1$, so every $X$-part in $\mathcal L_s$ has even weight on $L$. The $L$-local pairs $(u,v)$ with $u\ne0$ of even weight number $(2^{a-1}-1)2^a$ and fall into $(2^{a-1}-1)2^{a-1}$ classes $\{(u,v),(u,v+\mathbf 1_L)\}$; fix a representative of each. If $s\in T_X$, some class meets $\mathcal L_s$, hence its representative lies in $\mathcal L_s$, with an eigenvalue $\eta\in\{\pm1\}$. There are $K_a$ pairs (class, sign), so some pair is shared by at least $|T_X|/K_a$ terms, and the projection $(\mathbb 1-\eta Q)/2$ of that representative annihilates all of them. Its $X$-part has $|u_L|\ge2$. $\square$

Theorem 5. Let $b\ge1$ and let $T\subseteq\mathcal D(3,b)$ be a decomposition of $\psi_{3,b}$, with $x=|T_X|$, $y=|T_E|$, $B=\lceil b/2\rceil$. Then
(i) $|T|\ge3B-2(x+y)$;
(ii) $|T|\ge B+x/24$;
(iii) $49\,|T|\ge51B-2y$.
In particular a decomposition with $T_E=\emptyset$ (for instance one whose terms are all products across $L\mid R$) has at least $\frac{51}{49}\lceil b/2\rceil$ terms.

Proof. (i) Restricting $\psi_{3,b}$ to $x_L=e_i$ gives $W_b$, of rank $B$, and the restriction of a term is a stabilizer state or zero, nonzero exactly when $e_i$ is in its $L$-support; so each of the three rows $e_1,e_2,e_3$ contains at least $B$ terms (Corollary 3 of `quadratic_weight2.tex`). A term of $T_{pt}$ lies in at most one row and any term in at most three, so $(|T|-x-y)+3(x+y)\ge3B$. (ii) By Proposition 4 some triple with $|u_L|\ge2$ has drop at least $x/24$, and by Proposition 1 that drop is at most $|T|-\gamma(1,b)=|T|-B$. (iii) From (i), $x\ge(3B-|T|)/2-y$; substituting in (ii), $48|T|\ge48B+3B-|T|-2y$. $\square$

Remarks. For product terms each term of $T_X$ meets at least two classes, which improves $24$ to $12$ and $\frac{51}{49}$ to $\frac{27}{25}$. The best known product-term decompositions (the block decomposition, $2l+\lceil l/2\rceil$ terms at $b=3l$) have slope $5/6$, so within the class $T_E=\emptyset$ the slope lies in $[\frac{51}{98},\frac56]$. For optimal $T$, (i) and $\gamma(3,b)\le\frac56b+O(1)$ give $x+y\ge b/3-O(1)$: at least a third of $b$ terms have $L$-support larger than a point. For general $a$ the same argument gives $|T|\ge a\lceil b/2\rceil-(a-1)(x+y)$ and $|T|\ge\gamma(a-2,b)+x/K_a$.

Missing lemma (not proved). There are $\varepsilon>0$ and $b_0$ such that every optimal decomposition $T$ of $\psi_{3,b}$ with $b\ge b_0$ has $|T_E|\le(\frac12-\varepsilon)\,b$.

By Theorem 5 (iii) it implies $\gamma(3,b)\ge(\frac12+\frac{2\varepsilon}{49})b$, that is $\lambda(3)\ge\frac12+\frac{2\varepsilon}{49}$. The stronger form $|T_E|\le(\frac13-\varepsilon)b$ implies, through (i) and Proposition 4, $d_L(T)\ge\varepsilon b/24-O(1)$ for every optimal $T$: linear drops of type (L) at $a=3$ with an explicit constant. What the lemma has to exclude is an optimal decomposition in which more than half of $b$ terms are entangled across the cut with no $L$-local $X$-symmetry. Sector counting cannot do this (such a term is present in every sector of every $L$-local group, Proposition 2 of `quadratic_weight2.tex`), and Pauli counting cannot either: two entangled terms with the same $L$-direction generically share a Pauli with that $X$-part on $L$ (two affine Lagrangian cosets in complementary position meet), but three do not.

Status of the lemma on the data: $|T_E|/b$ is $0$ at (3,3); at (3,4) it reaches $2/4$ on $2{,}100$ of the $11{,}208$ optimal decompositions (so there is no slack at $b=4$); on the partial lists it is at most $1/5$ at (3,5) and $0$ at (3,6). Every optimal decomposition at (3,3), (3,4), (4,4) has $|T_X|\ge1$.

What was not reached. (i) unconditionally would be $\lambda(3)>\frac12$, not proved. (ii) No family of optimal or near-optimal decompositions with $d_L=o(b)$ was constructed; the entangled variant of the pairing decomposition (terms $|e_1f_j\rangle+|e_2f_{j'}\rangle$) has $T_X=\emptyset$ but $\frac32b$ terms and $d_L=b/2$.

## 4. Data

### 4.1 What is complete and what is partial

| cell | list | status |
|---|---|---|
| (3,3) | 2 decompositions | complete (S0325) |
| (3,4) | 11,208 decompositions, 483 orbits | complete (S0325) |
| (4,4) | 39,453 decompositions, 597 orbits | complete (S0325) |
| (3,5) | 3,792 decompositions, 124 orbits under $S_3\times S_5$ | partial |
| (3,6) | 40 decompositions, 3 orbits under $S_3\times S_6$ | partial |

How the partial lists were produced (`build_lists.py`, `oneup_caseA_35.py`). Seeds at (3,5): (a) case A of the one-up trichotomy from the complete (3,4) list, exhaustive over all 483 orbit representatives: 644 five-term decompositions consisting of a lift of an optimal decomposition of $\psi_{3,4}$ plus one term invisible in the slice (this sub-enumeration is complete for case A along the sliced qubit, given the (3,4) list); (b) sums of an optimal decomposition of $\psi_{3,3}$ and one of $\psi_{3,2}$ on disjoint columns; (c) restrictions of the block decomposition of $\psi_{3,6}$. All seeds are closed under $S^{\otimes3}$ on $L$, $S^{\otimes b}$ on $R$ and complex conjugation. Then every one of the 124 orbits at (3,5) was lifted to (3,6) by the complete all-visible lift ($1.39\cdot10^{14}$ patterns, meet in the middle with exact verification), and the (3,6) decompositions were restricted back; the closure under lift and restriction was reached. Missing from (3,5): cases B1 and B2 of the trichotomy. Missing from (3,6): the lifts of the missing (3,5) decompositions. None of the 116 case-A orbits lifts to (3,6): the three (3,6) orbits are the block decomposition, its image under the local symmetries, and one further lift of a restriction of the block decomposition.

The stored annealed witness `ww_3_6_r5_seed1.npz` is not in this checkout (no `.npz` file is); the block decomposition $\frac12\sum_{j=1,2}(u\otimes u_{B_j}+w\otimes w_{B_j})-|111\rangle\otimes(|111\,000\rangle+|000\,111\rangle)$ was rebuilt and verified exactly.

Controls. `sep.drops_compressed` reproduces the stored drops of all 2 + 483 + 597 orbit representatives of `analysis_psi33/34/44.json` with no mismatch, and agrees with `sr.separability_drops` on direct comparisons at every cell including (3,5) and (3,6). The case-A routine, run one level down, returns exactly the 114 case-A decompositions recorded in `oneup_gg_2_3.json`, and recovers five planted decompositions, two with an invisible term of full support.

### 4.2 Separability table

$d_L$, $d_R$ as in Section 1; caps from Proposition 1; counts are decompositions.

| cell | $\gamma$ | caps $(\Delta_L,\Delta_R)$ | forced range of $c^*$ | observed $(d_L,d_R)$: count | observed $c^*$ | list |
|---|---|---|---|---|---|---|
| (3,3) | 3 | (1,1) | $\{1/3\}$ | (1,1): 2 | 1/3 | complete |
| (3,4) | 4 | (2,2) | $[1/3,2/3]$ | (2,2): 7,114; (1,2): 3,370; (2,1): 532; (1,1): 192 | 2/3: 10,484; 1/2: 532; 1/3: 192 | complete |
| (4,4) | 4 | (2,2) | $[1/4,1/2]$ | (2,2): 35,785; (2,1): 1,834; (1,2): 1,834 | 1/2: 39,453 | complete |
| (3,5) | 5 | (2,2) | $\{1/3,2/5,2/3\}$ | (2,2): 3,280; (2,1): 512 | 2/3: 3,280; 2/5: 512 | partial |
| (3,6) | 5 | (2,1) | $\{1/3\}$ | (2,1): 40 | 1/3: 40 | partial |

On both partial lists every maximal drop is realised by annihilation alone (drop equals the number of annihilated terms; no merging). At (3,5) no decomposition with $d_L=1$ was found, so the value $c^*=1/3$ is not attained on the partial list; whether it is attained on the complete list is open. At (3,6) the value $1/3$ and $d_R=1$ are forced by Corollary 4 for the complete list, whatever it is; $d_L=2=b/3$ on all 40 (on the block decomposition it is attained by $X_pX_q$ on two qubits of $L$, which annihilates the two terms $u\otimes u_{B_j}$).

The only entries of this table not forced by Propositions 1 and 2 are: the distribution at (3,4), the fact that at least one of $d_L$, $d_R$ equals 2 at every decomposition of (4,4) (the floor only gives 1), and $d_L=2$ at (3,5) and (3,6).

### 4.3 Term structure across the cut

Counts of decompositions by $(|T_{pt}|,|T_X|,|T_E|)$ (`structure_complete_cells.json`, `analysis_psi35.json`, `analysis_psi36.json`).

| cell | profiles $(|T_{pt}|,|T_X|,|T_E|)$: count | all terms products |
|---|---|---|
| (3,3) | (1,2,0): 2 | 2 |
| (3,4) | (2,2,0): 3,637; (1,3,0): 2,894; (0,4,0): 393; (1,2,1): 1,680; (0,3,1): 168; (2,1,1): 336; (1,1,2): 1,344; (0,2,2): 756 | 2,220 |
| (4,4) | (0,4,0): 36,989; (0,3,1): 1,792; (0,2,2): 672 | 6,525 |
| (3,5), partial | (1,4,0): 2,732; (2,3,0): 820; (1,3,1): 240 | 3,072 |
| (3,6), partial | (1,4,0): 40 | 40 |

## 5. What bears on existing cards

Nothing here contradicts a statement of a card. Two descriptions need qualification.

- S0336, Description: "every optimal decomposition at (3,3), (3,4), (4,4) is $\frac13$-separable ... Consistent with $c=1/3$ for every cell". At $a=3$ this is forced by Proposition 2 for every $b$ and is not evidence; "1/3 attained and not improvable at both decompositions of $\psi_{3,3}$" is forced by Proposition 1; "largest $c$ exactly 1/2 at every decomposition of $\psi_{4,4}$" is an upper bound forced by Proposition 1 and a lower bound that is real data. The refutation criterion in that Description (drops below $b/3$ and $a/3$) cannot be met at any cell with $\min(a,b)\le3$.
- S0337: the hypothesis can be weakened to the difference condition of Corollary 3 with the same proof.

Operational note: `scripts/run_capped.py` reads free memory through `vm_stat`, which does not exist on this Linux machine, so the `--floor` guard is inactive here; the RSS cap works. Peak RSS of every job in this directory was below 0.7 GiB.

## 6. Files

- `sep.py`: fast drops in the compressed picture, term structure, orbit canonical form.
- `validate_and_stats.py`, `logs/validate_and_stats.log`, `structure_complete_cells.json`: validation against the stored analyses and the structure statistics of the complete lists.
- `oneup_caseA_35.py`, `test_caseA.py`, `seeds35_caseA.json` (sha256 591a0235f7989fb7), logs.
- `build_lists.py`, `list_psi35_partial.json` (sha256 0ad6dd2ca53cde27), `list_psi36_partial.json` (sha256 23a3ed592b9c3dcc), `logs/build_lists.log`.
- `analyze_3b.py`, `analysis_psi35.json` (sha256 d5ea9a41f6ec11f2), `analysis_psi36.json` (sha256 482dd07f9abdd1a4), logs.
- `check_props.py`, `check_props.json`: Propositions 1 and 4 and Theorem 5 on the block decomposition at $b=3,6,9,12$, the pairing decomposition at $b\le10$, and its entangled variant at $b\le8$. The cap of Proposition 1 is attained by the block decomposition ($d_L=l=|T|-\lceil b/2\rceil$ for even $l$).

## 7. Ledger cards

The results are carded as S0363 (drop cap), S0364 (drop floor), S0365 ($\psi_{3,6}$), S0366 (differences of $\gamma(3,\cdot)$), S0367 (entangled-term inequality), S0368 (the missing lemma, open), S0369 (partial lists).
