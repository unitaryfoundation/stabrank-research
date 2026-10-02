# Route 07: an 8-term $\mathrm{cat}_9$ (or $\mathrm{cat}_{10}$) by hand

Started 2026-09-19. Pure hand work, no computation (round 18 rule).

**Target.** A decomposition $\mathrm{cat}_9=\sum_{k\le8}v_k$ with every $v_k$ a $\mu_8$-phased stabilizer vector. By Lemma P of `attacks/round16-ideas/23-cat-structure.md` this gives $c_{10}\le8$, $\alpha\le\log_28/8=0.375<0.3963$. Or any 8-term $\mathrm{cat}_{10}$.

**Necessary conditions already known.** No termwise-symmetric 4-block (Y4); no two intersecting 4/5-blocks covering all terms (M); $c_9\ge7$ (Theorem L); no transitive group (route 22).

## Plan

1. Read route 06 (laser, Thm 5.1 capping check-merging), route 22 (asym groups), the round-16 synthesis.
2. Set up the parity picture $g_8\cong\mathrm{cat}_9$ and the "non-cat_2 bra" gluing: contract several cats with a 3- or 4-qubit stabilizer bra.
3. Try mixed trees: terms from different gluing trees that coincide (sharing).
4. Log each attempt with the exact failure reason.

## Log

### 2026-09-19, entry 1: two quick attempts that die at once

Conventions as in route 23: $\mathrm{cat}_m=\sum_{\lvert x\rvert\ \mathrm{even}}i^{\lvert x\rvert/2}\ket x$, $\mathrm{cat}^o_m=\sum_{\lvert x\rvert\ \mathrm{odd}}i^{(\lvert x\rvert+1)/2}\ket x$, $\mathrm{cat}_m=\mathrm{cat}_2\otimes\mathrm{cat}_{m-2}+\Psi^+\otimes\mathrm{cat}^o_{m-2}$ with $\mathrm{cat}_2=\ket{00}+i\ket{11}$ (block splitting, route 23 entry 2, with $-i\,\mathrm{cat}^o_2=\Psi^+$).

**Attempt 1.1: one multi-qubit stabilizer bra merging several cats.** Cost is the product $\prod_ic_{m_i}$; value in, $\sum_i(m_i-2)$; value needed for $\mathrm{cat}_9$, $7$. Node menu (value, cost): $\mathrm{cat}_3(1,2)$, $\mathrm{cat}_4(2,2)$, $\mathrm{cat}_5(3,3)$, $\mathrm{cat}_6(4,3)$. Every multiset with value $\ge7$ has cost $\ge9$ ($\mathrm{cat}_6+\mathrm{cat}_5$: $9$; $\mathrm{cat}_6+\mathrm{cat}_4+\mathrm{cat}_3$: $12$; ...). By route 06 Thm 5.1 (determined bras) a bra can never *raise* the value, so **any contraction network of cat nodes with the product bound costs $\ge9$** (Proved for determined bras; non-determined bras = Conjecture 5.3). *Failure reason:* product bound + value conservation. So an 8-term decomposition must share terms between branches; it cannot be a product of node decompositions.

**Attempt 1.2: lift through one qubit.** $\mathrm{cat}_9=\ket0_1\mathrm{cat}_8+\ket1_1\,\mathrm{cat}^o_8$ and $\mathrm{cat}^o_8=\lambda S_2X_2\,\mathrm{cat}_8$ (Clifford, not Pauli). Lift an $r$-term decomposition $\mathrm{cat}_8=\sum a_kt_k$ termwise: $t\ket0+\lambda S_2X_2t\ket1$ is one stabilizer state iff $S_2t\propto$ a Pauli image of $t$, iff $\pm Z_2$ stabilizes $t$ ($\lvert\langle t\vert S_2t\rangle\rvert=2^{-1/2}$ otherwise). Otherwise split $t$ into its two $Z_2$-parts: cost $2$. With $g_\pm$ good terms carrying $\pm Z_2$ and $b$ bad ones: $\Pi_{\mp Z_2}\mathrm{cat}_8$ is $\ket{0}\mathrm{cat}_7$ or $\ket1\mathrm{cat}^o_7$, rank $6$, and is carried by the $b+g_\mp$ terms not killed, so $b+g_\pm\ge6$ and the lift costs $g_++g_-+2b\ge12$. **Proved dead** (this is route 23's "linear lift is trivial", now with the exact count 12).

### 2026-09-19, entry 2: every nontrivial Pauli projection of $\mathrm{cat}_m$ has rank $\ge c_{m-2}$, and the "at most two per shared stabilizer" rule

**Lemma K' (Proved).** Let $Q$ be a Hermitian Pauli on $m\ge3$ qubits whose $X$-part has weight $\ge2$ (at least two sites carrying $X$ or $Y$). Then $\chi(\Pi_{\pm Q}\mathrm{cat}_m)\ge c_{m-2}$. This extends route 23 Lemma K(3) (weight *exactly* 2) and is the cat analogue of the round-18 $XX$-contraction (README Lemma 3.1).

*Proof.* Pick two $X/Y$ sites $j,k$ and write $Q=s\,Q_jQ_k\otimes Q_r$, $s=\pm1$, $Q_j,Q_k\in\{X,Y\}$, $Q_r$ Hermitian on the other $m-2$ sites. Use $\mathrm{cat}_m=\mathrm{cat}_2^{(jk)}\otimes\mathrm{cat}_{m-2}+\Psi^{+(jk)}\otimes\mathrm{cat}^o_{m-2}$ and $\langle0\rvert Y=-i\langle1\rvert$, $\langle1\rvert Y=i\langle0\rvert$.
- $\{Q_j,Q_k\}=\{X,X\}$ or $\{Y,Y\}$: $\langle00\rvert Q_jQ_k=\pm\langle11\rvert$, $\langle11\vert\mathrm{cat}_2\rangle=i$, $\langle11\vert\Psi^+\rangle=0$, $\langle00\vert\mathrm{cat}_2\rangle=1$, $\langle00\vert\Psi^+\rangle=0$. So $\langle00\rvert_{jk}\tfrac12(I+\sigma Q)\mathrm{cat}_m=\tfrac12(I\pm i\,Q_r)\,\mathrm{cat}_{m-2}$.
- $\{X,Y\}$: $\langle01\rvert X_jY_k=i\langle10\rvert$ (and $\langle01\rvert Y_jX_k=-i\langle10\rvert$), $\langle10\vert\Psi^+\rangle=\langle01\vert\Psi^+\rangle=1$, $\langle01\vert\mathrm{cat}_2\rangle=\langle10\vert\mathrm{cat}_2\rangle=0$. So $\langle01\rvert_{jk}\tfrac12(I+\sigma Q)\mathrm{cat}_m=\tfrac12(I\pm i\,Q_r)\,\mathrm{cat}^o_{m-2}$.

In both cases $I\pm iQ_r=\sqrt2\,e^{\pm i\pi Q_r/4}$ is $\sqrt2$ times a Clifford (also for $Q_r=\pm I$, where it is a scalar), and $\mathrm{cat}^o_{m-2}=S_1X_1\mathrm{cat}_{m-2}$ up to phase. A stabilizer bra does not raise rank. $\square$

**Corollary K'' (complete classification of cheap checks, Proved).** For a signed Pauli $\sigma Q\notin\{\pm I,\pm Z^{\otimes m}\}$: $\chi(\Pi_{\sigma Q}\mathrm{cat}_m)\ge c_{m-2}$. (Odd $X$-part: anticommutes with $Z^{\otimes m}$, bound $c_m$ by route 23 K(1). $X$-part $0$: $Q=Z^b$, $b$ proper, K(2). Even $X$-part $\ge2$: K'.) So for cats the *only* check that is cheap is $Z^{\otimes m}$ itself. Lemma V of route 23 becomes unnecessary: Theorem L follows from K'' in one line.

**Theorem S (sharing bound, Proved).** Let $\mathrm{cat}_m=\sum_{k\le r}c_kw_k$ with stabilizer $w_k$, and suppose a set $K$ of terms has a common signed stabilizer $\sigma Q\notin\{I,\pm Z^{\otimes m}\}$ (for $-Z^{\otimes m}$ the bound is $c_m$). Then $r-\lvert K\rvert\ge c_{m-2}$. *Proof:* $\Pi_{-\sigma Q}$ kills $K$, maps the other terms to stabilizer states or $0$, and $\Pi_{-\sigma Q}\mathrm{cat}_m$ has rank $\ge c_{m-2}$ by K''. $\square$

**Consequences for the targets.**
1. **8-term $\mathrm{cat}_9$ or 8-term $\mathrm{cat}_{10}$: no three terms share a signed stabilizer other than $+Z^{\otimes m}$** ($8-3=5<6=c_7=c_8$). Two terms may share one, and then the projection is **tight**: the other six terms, projected, are an optimal decomposition of a rank-exactly-6 vector.
2. **7-term $\mathrm{cat}_9$: no two terms share any signed stabilizer other than $+Z^{\otimes9}$** (WLOG all terms are even, via $\Pi_{+Z^{\otimes9}}$). This is the precise form of route 23's missing lemma (K2): $c_9\ge8$ is *equivalent* to "every 7-term family of pairwise stabilizer-disjoint even stabilizer states fails to span $\mathrm{cat}_9$".
3. **Gluing/mixed trees.** In any construction whose terms are contractions $\langle w\rvert(a_i\otimes b_j\otimes\cdots)$ of factor terms, the stabilizers of a factor term $a_i$ supported off the contracted qubits survive in every term built from $a_i$. For $a_i$ on $p\ge3$ qubits with one contracted qubit that subgroup has dimension $\ge p-2\ge1$. Hence **each factor term may be used in at most two final terms.** So a product-type block $\mathrm{glue}(\mathrm{cat}_p,\mathrm{cat}_q)$ expanded as $c_pc_q$ terms is allowed only if $c_p,c_q\le2$, i.e. $p,q\le4$. Every QPG-style row ($3$ terms sharing a $\mathrm{cat}_6$ term, or a $\mathrm{cat}_5$ term) is forbidden in a sub-9 decomposition. This kills, in one stroke, all heterogeneous cat patterns containing an image of $\mathrm{cat}_5$ or $\mathrm{cat}_6$: $\mathrm{cat}_9=F_1(\mathrm{cat}_5)+F_2(\mathrm{cat}_5)+F_3(\mathrm{cat}_4\text{ or }\mathrm{cat}_3)$ ($3+3+2$), and all $\{3,\dots\}$ mixtures. **Only pieces of rank $\le2$ survive: $\mathrm{cat}_9=\sum_jF_j(\mathrm{cat}_{m_j})$ with all $m_j\le4$.**
4. **Aligned terms.** Terms in $\mathrm{Rep}_P(B)\otimes\mathbb C^{2^{m-\lvert B\rvert}}$ with $\lvert B\rvert\ge2$ share the stabilizers $P_iP_j$ ($i,j\in B$, sign $+$). So **at most two terms are aligned with the same $P$ on the same block $B$.** In Young/grid models this gives $n_P\le2$ per block and code.
5. **Round 17 C cross-check.** In the edge-$D_5$ model every invariant ray is stabilized by one of $\pm Z_C,\pm X^{\otimes10},\pm Y'$, none equal to $\pm Z^{\otimes10}$. So an 8-term invariant $\mathrm{cat}_{10}$ has at most 2 terms in each of the 6 classes, i.e. at least 4 classes are used. (Same as their class lemma with $\rho_q\ge c_8=6$.)

The first version of consequence 3 is the key design rule for everything below: **an 8-term decomposition is "pair-structured": the terms group into pieces of rank $\le2$ at most.**

*Credit note (added after reading the other round-18 files).* Corollary K'' is the same statement as route 05's Cor 2.7 (`05-contraction-gadgets.md`), which was found independently with a singlet-bra gadget. My proof uses $\langle00\rvert$/$\langle01\rvert$ on two $X/Y$ sites instead. What this route adds is Theorem S and its consequences 1–5, which I have not seen stated elsewhere in the repo.

### 2026-09-19, entry 3: consequence for route 12 (terms that are product across one qubit)

Route 12 (`12-galois-sharing.md`, Cor 1.5) shows that $\chi(T^{\otimes8})\le8$ with all labels at stabilizer points gives an 8-term $\mathrm{cat}_9=\sum_j\ket{p_j}_0\otimes s_j$, where every term is a product across the fixed qubit $0$ and $p_j$ is one of the six stabilizer points.

**Corollary S1 (Proved).** An 8-term decomposition of $\mathrm{cat}_9$ with every term of the form $\ket{p_j}_0\otimes s_j$ exists only if $c_9=7$. It then uses exactly two terms each with $p=0$ and $p=1$, and exactly one term each with $p=\pm$ and $p=\pm i$.

*Proof.* Terms with the same $p$ share the signed stabilizer $\pm Z_0$, $\pm X_0$ or $\pm Y_0$.
- For $\pm Z_0$ ($Z$-type, proper): by Theorem S, $8-\lvert K\rvert\ge c_7=6$, so $\lvert K\rvert\le2$.
- For $\pm X_0$, $\pm Y_0$: these anticommute with $Z^{\otimes9}$, so $\Pi_{\mp}$ of the shared check has rank $\ge c_9$ (route 23 K(1)). So $8-\lvert K\rvert\ge c_9\ge7$ and $\lvert K\rvert\le1$. If $c_9\ge8$, then $\lvert K\rvert=0$.

So the total is at most $2+2+1+1+1+1=8$, with equality only as stated. If $c_9\ge8$ the total is at most $4<8$. $\square$

So **route 12's stabilizer-label form of $\chi(T^{\otimes8})\le8$ implies $c_9=7$** (it is even harder than $c_9\le8$). In it, each $X/Y$-type term is tight: after $\Pi_{-\sigma X_0}$ and then $\Pi_{+Z^{\otimes9}}$, the other seven terms form an optimal 7-term decomposition of $\mathrm{cat}_9$. This does not bear directly on my target, which is a general 8-term $\mathrm{cat}_9$.

### 2026-09-19, entry 4: 3-blocks are dead too (Theorem B3), so the $S_3^3$ model gives at least 9

Route 23 (3.3) left blocks of size $\le3$ as "the only symmetric place where copies can share", because 3-blocks have no kill functional. Theorem S closes 3-blocks without a functional.

**Theorem B3 (Proved).** Let $S$ be a set of $\ge3$ qubits and $m\ge4$. Every decomposition of $\mathrm{cat}_m$ whose terms are each $S_S$-symmetric has
$$r\ \ge\ \tfrac32\,c_{m-2}$$
terms. In particular $r\ge9$ for $\mathrm{cat}_9$ ($c_7=6$) and for $\mathrm{cat}_{10}$ ($c_8=6$).

*Proof.* By route 23, 3.1 (referee-checked), each term lies in $\mathrm{Rep}_P(S)\otimes\mathbb C^{2^{m-\lvert S\rvert}}$ for exactly one $P\in\{Z,X,Y\}$. All terms of type $P$ share the signed stabilizer $+P_aP_b$ ($a\ne b\in S$; check: $Z_aZ_b$ on $\ket{000},\ket{111}$, $X_aX_b$ on $\ket{\pm}^{\otimes3}$, $Y_aY_b$ on $\ket{\pm i}^{\otimes3}$, all eigenvalue $+1$). This element is neither $\pm I$ nor $\pm Z^{\otimes m}$ (as $m\ge3$). Theorem S gives $n_P\le r-c_{m-2}$ for each $P$. Summing over $P$: $r\le3(r-c_{m-2})$. $\square$

Sanity checks:
- $\mathrm{cat}_5$: $r\ge\tfrac32c_3=3$, tight.
- $\mathrm{cat}_6$: $\ge3$, tight.
- $\mathrm{cat}_7$ and $\mathrm{cat}_8$: $\ge4.5$ and $\ge4.5$, true values $6$.
- QPG $\mathrm{cat}_9$, $\mathrm{cat}_{10}$: $9\ge9$, tight.
- Round 15 had (computer) $\chi(\mathrm{cat}_9)\ge8$ in $S_5\times S_4$. B3 gives $\ge9$ in every model with a part $\ge3$.

**Consequences (Proved).**
1. **Every Young model with a part of size $\ge3$ gives $\ge9$ for $\mathrm{cat}_9$ and for $\mathrm{cat}_{10}$.** This includes $S_3^3$ on 9 qubits, which settles route 23's 3.6 Heuristic (60%) as a theorem, and $S_3^3\times S_1$ on 10 qubits. Route 23 had already reduced rank-8 Young candidates to parts $\le3$ (Y4). Now **only $S_2^a\times S_1^b$ (pair-swaps) remain**.
2. Combined with route 22 (no transitive group at $m=9$) and M/Y4: at rank 8, any termwise symmetry of a $\mathrm{cat}_9$ decomposition must be generated by transpositions of disjoint pairs or be intransitive of a non-Young kind.
3. The same argument applied to $T^{\otimes n}$ (aligned terms share *two* independent checks $P_aP_b,P_bP_c$, README Thm 3.3(1)) gives $r\ge\tfrac32\chi(n-2)$ for a termwise-symmetric 3-block. That is weaker than route 18's $S_3$ bounds, so there is nothing new for $T$.

**Where this leaves the "non-symmetric gluing" constructions of my brief.**
- *Disjoint $4\mid5$ mixed model.* Every term is symmetric on $B_1$ ($\lvert B_1\rvert=4$) or on $B_2=[9]\setminus B_1$. Theorem M does **not** cover it, since the blocks are disjoint. Reduction (Sketch): $Y:=\mathrm{cat}_9-X$ is $S_{B_1}\times S_{B_2}$-invariant. Writing everything in the $3\times3$ grid of code pairs $(P,P')$ ($P$ on $B_1$ with its one relation, $P'$ on $B_2$ direct), $X$ fills block-rows and $Y$ block-columns. The Y4 bras give only $\lvert X\rvert+\sum_{y\in Y}n_{B_1}(y)\ge9$ and its mirror, which allow 8 numerically. Theorem S adds: at most 2 terms per (block, code), so $\lvert X\rvert,\lvert Y\rvert\le6$. Hand attempts: (a) three rows plus one column with the $Z$-column subtracting the $\mathrm{Rep}_Z$ component of each row. The rows become $\chi(\mathrm{cat}_6+z)$ with $z\in\mathrm{Rep}_Z(6)$, which is $2$ only for the exact QPG choice. The $B_1$-relation shifts leave the column vector $T_Z$ unchanged, and $T_Z$ is a Clifford image of $\mathrm{cat}_5$ (rank 3). Total $2+2+2+3=9$. (b) Rows with a shifted glue ($\rho_P\otimes\xi$ via the 4-block relation) are 1-qubit maps on $\mathrm{cat}_6$, and every such row has rank $\ge3$ via $\langle0\rvert_{L_1}$ and the parity projection. **Failure reason:** each row/column is a one-qubit image of $\mathrm{cat}_6$ or $\mathrm{cat}_5$, rank $\ge3$, and sharing between a row and a column needs a term that is non-symmetric on the other block, which the grid bookkeeping does not provide. Open in full generality (non-symmetric individual terms whose sums are symmetric).
- *Four rank-2 pieces glued on different 3-sets.* $\mathrm{cat}_9=\sum_{j\le4}\langle\mathrm{cat}_2\rvert_{g_jg'_j}\big(a_j\otimes\mathrm{cat}_4(g'_j\cup S_j)\big)$ with $a_j$ 7-qubit stabilizer states and $\lvert S_j\rvert=3$. By hand, piece $j$ is $A_j(x_{\bar S_j},p_{S_j})\,h(x_{S_j})$ with $h(z)=i^{\lfloor\lvert z\rvert/2\rfloor}=\tfrac{\omega}{\sqrt2}\sum_z\ket z+\tfrac{\bar\omega}{\sqrt2}\sum_z(-1)^{e_2(z)}\ket z$ (checked on $w=0..3$: $(1,1,i,i)$). This is $\mu_8$-phased, so a solution would lift by Lemma P. Its $U$-term is $X$-aligned and its $V$-term is $Y$-aligned on $S_j$ ($(-1)^{e_2}$ on 3 bits $=\tfrac{1-i}2\ket{+i}^{\otimes3}+\tfrac{1+i}2\ket{-i}^{\otimes3}$, checked on $w=0..3$). Theorem S then forces: no qubit pair $\{a,b\}$ lies in three of the $S_j$, and no $S_j$ is used three times. If all $S_j$ coincide the identity reduces to $\sum_jA_j=\mathrm{cat}_7$ ($c_7=6>4$): dead. For distinct blocks, **undecided by hand**. This is the most concrete surviving hand ansatz: 4 pieces, 8 $\mu_8$-phased terms, a finite system in the unknowns $A_j$ (7-qubit stabilizer states) and the 3-sets $S_j$.

### 2026-09-19, entry 5: what a *sharing* 8-term $\mathrm{cat}_9$ must look like (tight lift equation)

By Theorem S, sharing among terms comes only in pairs, and every shared pair is tight. Take the most natural case: two terms share $-Z_1$, so they are $\ket1\otimes e_1$ and $\ket1\otimes e_2$. Then $\Pi_{+Z_1}$ leaves six terms carrying $\ket0\mathrm{cat}_8$, so their $x_1=0$ slices are an **optimal** decomposition $\mathrm{cat}_8=\sum_{k\le6}c_kt_k$. By the fibre lemma their $x_1=1$ slices are $c_k\lambda_kP_kt_k$ or $0$. **Reduction (Proved):** such an 8-term $\mathrm{cat}_9$ exists iff some optimal $\mathrm{cat}_8$ decomposition and some partners $(\lambda_k,P_k)$ (with $\lvert\lambda_k\rvert=1$, or the partner absent) satisfy
$$\chi\Big(\mathrm{cat}^o_8-\sum_kc_k\lambda_kP_kt_k\Big)\le2 .$$
Extra constraints from Theorem S:
- For $\lambda\in\mu_4$ the pair term is stabilized by $(\bar\lambda\ket0\bra1+\lambda\ket1\bra0)_1\otimes P_k$, a Hermitian Pauli. So **at most two $k$ share the same $(\lambda_k,P_k)$**, and a uniform lift is impossible. Directly: a uniform $P=X_r$ gives error $(I-S_r^\dagger)\mathrm{cat}^o_8$, which has rank 6.
- A stabilizer $g$ of $t_k$ that commutes with $P_k$ survives in the lifted term. So in QPG's $\mathrm{glue}(\mathrm{cat}_6,\mathrm{cat}_4)$ decomposition, the three terms of a column (sharing the $\ge2$-dimensional off-glue group $H_j$ of a $\mathrm{cat}_4$ term) must have $P_k$'s that do not all commute with any nontrivial element of $H_j$.

**Family tested by hand (Sketch, negative).** $\lambda_kP_k=\mu_kX_rZ_r^{e_k}$ (one $X$ site $r$, per-term $Z_r$ twist). Using $S_rX_r=iX_rS_r^\dagger$, the error is $X_r\sum_kc_k[(\alpha-\mu_k[e_k=0])t_k+(\beta-\mu_k[e_k=1])Z_rt_k]$ with $\alpha=\tfrac{1+i}2$, $\beta=\tfrac{i-1}2$. Project with $\Pi_{\pm Z_r}$: the coefficient of $c_k\Pi_\pm t_k$ is $i-\mu_k$ on the $+$ side and $1\mp\mu_k$ (by $e_k$) on the $-$ side. These cannot both vanish for $\lvert\mu_k\rvert=1$. So at least 3 of the 6 terms keep a nonzero coefficient on one side. When those coefficients are proportional to $c_k$ there, $\Pi_\pm\mathrm{cat}_8$ (rank 6) would be written with $\le2+3$ terms, which is a contradiction. For non-proportional coefficients I have no proof. **Failure reason:** a one-site Pauli partner cannot reproduce the $1/\sqrt2$-modulus parts of $S_r=\tfrac{1+i}2+\tfrac{1-i}2Z_r$, so the error keeps half of an optimal decomposition.

This is the same obstruction as entry 1.2 in disguise. The Clifford $S_rX_r$ relating $\mathrm{cat}_8$ and $\mathrm{cat}^o_8$ is not a Pauli on any term, because no optimal term has a single-qubit $Z$ stabilizer (Theorem S), and Pauli partners can only match it up to modulus $1/\sqrt2$ errors.

## Verdict

**No 8-term $\mathrm{cat}_9$ or $\mathrm{cat}_{10}$ was found.** The route instead produced a new structural theorem that removes most of the hand-constructible families.

1. **Theorem S (Proved, 95%).** In an $r$-term decomposition of $\mathrm{cat}_m$, any set of terms with a common signed stabilizer other than $I,\pm Z^{\otimes m}$ has size $\le r-c_{m-2}$. It rests on Cor K'': every Pauli projection except $\pm Z^{\otimes m}$ has rank $\ge c_{m-2}$ (= route 05 Cor 2.7, found independently).
   - At $r=8$ ($\mathrm{cat}_9$, $\mathrm{cat}_{10}$): **no three terms share a stabilizer**, and shared pairs are tight.
   - It kills every heterogeneous pattern containing an image of $\mathrm{cat}_5$ or $\mathrm{cat}_6$ (e.g. $3+3+2$), every gluing where a factor term feeds $\ge3$ final terms, and the $r=7$ case of any pairwise-sharing design. $c_9\ge8$ is equivalent to "7 pairwise stabilizer-disjoint even stabilizer states never span $\mathrm{cat}_9$".
2. **Theorem B3 (Proved, 92%).** A termwise-symmetric block of size $\ge3$ forces $r\ge\tfrac32c_{m-2}$, i.e. $\ge9$ for $\mathrm{cat}_9$ and $\mathrm{cat}_{10}$. The $S_3^3$ model is now proved $\ge9$ (was Heuristic). Only pair-swap Young groups remain.
3. **Cor S1 (Proved, 93%).** Route 12's stabilizer-label form of $\chi(T^{\otimes8})\le8$ forces $c_9=7$, with the exact label profile $(2,2,1,1,1,1)$.
4. **Attempts logged with failure reasons:**
   - multi-cat bras (value conservation);
   - lift through one qubit (exactly $\ge12$);
   - disjoint $4\mid5$ mixed model (rows/columns stay rank 3, Sketch);
   - tight $Z_1$-pair lift (modulus-$1/\sqrt2$ obstruction, Sketch).
   - **Surviving ansatz:** four $\mu_8$-phased rank-2 pieces $\mathrm{glue}(a_j,\mathrm{cat}_4)$ on distinct 3-sets, with no qubit pair in three blocks.

**Confidence.** Theorems S, B3 and S1 are correct: about 93%. That an 8-term $\mathrm{cat}_9$ exists: 15%. That anything here beats $0.3963$: 0%.

**Small computations that would settle things (not run).**
1. The 4-piece 3-set ansatz. It is a finite search over 3-set configurations and 7-qubit stabilizer states $a_j$, with a $\mu_8$ check.
2. The tight $Z_1$-lift equation over all optimal $\mathrm{cat}_8$ decompositions (R8 classification first).
3. Rank-8 $\mathrm{cat}_{10}$ in the pair-swap Young models $S_2^5$ and $S_2^4\times S_1^2$. These are the only Young models Theorems Y4/B3 leave open.
