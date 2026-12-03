# Claim S43822: closed hyperplane lists

**Card.** [[S43822]] (Q IN-SPAN). By PR 165 (S45380, S45381) it is the same question as IN-FID [[S44540]] up to one degree. It reaches the goal S41800 through [[S43823]] $\to$ [[S42120]] $\to$ [[S42121]].

**Why closed hyperplanes.** On a closed list the only in-span basis is the list itself, so IN-SPAN there is a floor $\lambda_{\min}(G)\ge A^{-1}k^{-C}$ ([[S44220]]). The extremal witness of [[S44900]] is a closed list of $15$ states on $4$ qubits, so it spans a hyperplane $\omega^\perp$ of $\mathbb C^{16}$. A closed hyperplane is fixed by one unit vector $\omega$: the stabilizer states orthogonal to $\omega$ are exactly $2^n-1$ independent rays.

**Method.**
- Describe closed hyperplanes through $\omega$: the Gram matrix of the list, its near-null vector and the in-span fidelity, in terms of the overlaps of $\omega$ with stabilizer states.
- Read off the normal of the $k=15$ witness.
- Search for closed hyperplanes at $n=5$ ($k=31$), streaming the stabilizer states as the memory rules require.
- Aim: either a family with $\log(1/\lambda)/\log k\to\infty$ (refuting IN-SPAN and IN-FID), or a structural reason why hyperplane lists stay polynomially conditioned.

**Reserved ids.** S45500-S45539, above PR 167's block S45460-S45499. This PR first reserved S45460-S45499, which overlapped PR 167, opened earlier, so it re-reserved.

**Agent.** D, run 27, 2026-12-03.

## Log

- Run 27: claim opened.
- Run 27: the normal of the $k=15$ witness is generic (section 01). Switched to closed lists built level by level, certified by a closedness lemma that needs no enumeration (section 02). Searches up to $m=9$ (section 03): the residual weight $\delta$ stalls near $0.4$, so no exponential family yet.
- Run 28: dropped orthogonality and chased the residual (section 04). The relative gain decays and $\delta\approx0.27$ at $m=11$. Still no exponential family. Next: either prove the residual obstruction as a barrier, or close with attempt lines.
- Run 29: minimised the Gram floor directly over level lists (section 05). $\lambda_{\min}\approx0.094$ at $k=10$, so the exponent tends to about $1$. Level lists look well conditioned.
- Run 30: product hyperplanes (section 06). Closedness against products alone is misleading. The fully closed optima have exponent $1.40$ ($n=3$) and $2.66$ ($n=4$, IN-FID $3.61$). At $n=5$, none of 13640 product-closed random hyperplanes was closed. No trend can be read yet.
- Run 31: without closedness, level lists reach $\lambda\approx2^{-k}$ (explicit chain, section 05). So any barrier for level lists has to use closedness. Plan for run 32: one last method, otherwise close with attempt lines.

## 01 The normal of the $k=15$ witness

Computed from `../auto-S43822-product-in-span-bases/witness-k15.txt` (the script was removed when the round closed).
- The unit normal $\omega$ of the hyperplane spanned by the 15 states has stabilizer fidelity $F(\omega)=0.529$. Its amplitudes have no visible structure: no zero entries, many distinct moduli.
- Exactly 15 stabilizer rays are orthogonal to $\omega$, as closedness requires. The next smallest overlap of $\omega$ with a stabilizer state is $|\langle s|\omega\rangle|^2=3.8\times10^{-5}$.
- So the witness is closed only by a small margin, and its normal suggests no family. This route was dropped for the level construction below.

## 02 Level lemma

Notation. Index basis states of $m$ qubits by $x\in\mathbb F_2^m$. The face $F_d$ is the span of $|x\rangle$ with $x_i=0$ for $i>d$. For $f$ on $F_d$ write $f_0,f_1$ for its restrictions to $x_d=0$ and $x_d=1$, both read as functions on $\mathbb F_2^{d-1}$. Let $(T_tf)(x)=f(x+t)$ and $(Z^bf)(x)=(-1)^{b\cdot x}f(x)$.

**Lemma 02.1.** Let $V\subseteq F_{d-1}$ be spanned by a list $L$ of stabilizer states and suppose the only stabilizer rays in $V$ are those of $L$. Let $e\in F_d$ be a stabilizer state whose support $A$ meets both $x_d=0$ and $x_d=1$. Suppose
1. $e_0\notin V$, and
2. $uZ^bT_te_1-e_0\notin V$ for every $u\in\{\pm1,\pm i\}$ and $b,t\in\mathbb F_2^{d-1}$ for which this vector is nonzero.

Then the only stabilizer rays in $V+\mathbb Ce$ are those of $L$ and $e$.

*Proof.* Let $\psi=v+ce$ be a unit stabilizer state with $v\in V$. If $c=0$ then $\psi\in V$ and $\psi$ is on $L$'s list of rays. Let $c\ne0$. Since $V\subseteq F_{d-1}$, $\psi_1=ce_1$, so the support $S$ of $\psi$ meets $x_d=1$ exactly in $A_1=A\cap\{x_d=1\}$. The support of a stabilizer state is an affine subspace, so $S\cap\{x_d=0\}$ is empty or a translate $A_1+t$ with $t_d=1$.
- If it is empty, then $\psi=ce_1$ (as a vector of $F_d$) and $\psi-ce=-ce_0\in V$, so $e_0\in V$, against 1.
- Otherwise write $\psi=i^{\ell\cdot y}(-1)^{q(y)}$ in affine coordinates $y$ of $S$ with $y_r=x_d$. Shifting $y_r$ multiplies the phase by a constant in $\{\pm1,\pm i\}$ times $(-1)^{\lambda(y)}$ for a linear form $\lambda$. Hence there are $u,b$ with $\psi_0=c\,uZ^bT_te_1$ on $\mathbb F_2^{d-1}$, where $t$ now denotes the first $d-1$ coordinates of the shift. Then $\psi-ce=c(uZ^bT_te_1-e_0)\in V$. By 2 this vector is $0$, so $\psi=ce$. $\square$

**Remarks.**
- Both conditions depend on $e$ only through $e_0$ and $e_1$. They are a finite linear-algebra test on $V$: it is enough to take $t$ over coset representatives of $A_0$, because translating within $A_0$ only changes $u$ and $b$.
- Starting from $V=\mathbb C|0^m\rangle$ and adding one state per level $d=3,4,\dots$ gives closed lists on any number of qubits without enumerating stabilizer states. `greedy2.py` (argument `verify_max`) checks the lemma against full enumeration at $m\le5$: the counts agree.
- Lists of a closed $V\subseteq F_{d-1}$ stay closed when viewed on more qubits, since every stabilizer state in $V$ lies in $F_{d-1}$.

## 03 Orthonormal-plus-one lists: experiments

**Mechanism.** Let $s^*=|0^m\rangle$ and let $E$ be orthonormal stabilizer states with $s^*\notin\operatorname{span}E$. Put $\delta=1-\sum_{e\in E}|\langle e|s^*\rangle|^2$ and let $r=s^*-\sum_e\langle e|s^*\rangle e$, so $\|r\|^2=\delta$. The unit vector $r/\|r\|$ lies in $W=\operatorname{span}(E\cup\{s^*\})$, is orthogonal to $E$ and has fidelity $\delta$ with $s^*$. If the list $E\cup\{s^*\}$ is closed, then $F(W)\le\delta$, and the Gram matrix has $\lambda_{\min}=1-\sqrt{1-\delta}$. A closed family with $k=O(m)$ and $\delta=2^{-\Omega(m)}$ would refute IN-FID and IN-SPAN.

**Constraint on each level.** Add one state $e$ per level $d$ (lemma 02.1), with support of dimension $j$ through $0$, so $|\langle e|s^*\rangle|^2=2^{-j}$. Let $r_{d-1}$ be the residual before the step. Since $e_0$ carries half of $e$'s norm, $2^{-j}=|\langle e_0|r_{d-1}\rangle|^2\le\delta_{d-1}/2$. Equality would make $r_{d-1}$ a multiple of $e_0$, a stabilizer state in $W$ outside the list. So $\delta_d>\delta_{d-1}/2$, and a geometric decay needs states with $j_d\approx\log_2(1/\delta_{d-1})+O(1)$ at every level, all orthogonal to the earlier ones.

**Searches** (`nested.py`; the orthogonal one-state-per-level searches used scripts removed when the round closed, and `greedy2.py` supersedes them; closedness by streaming all stabilizer states at $m\le5$, by lemma 02.1 above):

| list | $m$ | $k$ | closed? | $\delta$ | $\lambda_{\min}$ |
|---|---|---|---|---|---|
| level 3: 4 states, level 4: 4 states | 4 | 9 | yes | $1/4$ | $0.134$ |
| levels 3, 4: patterns $(6,3)$, $(5,5)$ | 4 | 10, 11 | never (over 1000 extra states) | | |
| levels 3, 4, 5: $(4,4,4)$ | 5 | 13 | never (18 to 78 extra states) | | |
| greedy, one state per level, general phases | 8 | 7 | yes | $0.406$ | $0.229$ |
| greedy, one state per level, real linear phases | 9 | 8 | yes | $0.344$ | $0.190$ |

- In the greedy runs, $j=3$ states exist up to level 6 ($\delta=1/2$). After that, no state with $j=3$ or $4$ was orthogonal to the earlier ones in $30000$ random draws per level. The search takes $j=5$, which lowers $\delta$ by only $1/32$.
- The closed $(4,4)$ base admits no orthogonal state with $j=3$ at level 5: zero of 20000 draws were orthogonal.
- The bottleneck is orthogonality, not closedness. Whenever a greedy level found an orthogonal candidate, it also found an admissible one. Every failed level failed because no candidate was orthogonal.

**Kraft obstruction for a natural design.** Take real linear-phase states $e_d=2^{-j_d/2}\sum_{x\in A_d}(-1)^{\ell_d\cdot x}|x\rangle$ whose supports share a flag of directions, $A_d\supseteq\operatorname{span}(a_1,\dots,a_{j_d-1})$. Suppose orthogonality comes only from those directions. Then pairwise orthogonality makes the patterns $(\ell_d\cdot a_i)_{i<j_d}$ a prefix-free code. By Kraft, $\sum_d2^{-(j_d-1)}\le1$, so $\delta\ge1/2$. A construction must therefore get orthogonality from the new directions as well.

**Next.** Build orthogonality in by design rather than by random draws, for example by pairing each new direction with an earlier state so that the phases cancel on the intersection. Then recheck the level constraint above.

## 04 Dropping orthogonality: residual chasing (run 28)

Orthogonality is not needed. Let $E$ be the list without $s^*$, $r=s^*-P_Es^*$ and $\delta=\|r\|^2$; the bound $F(W)\le\delta$ of section 03 holds for any $E$. Add $e=(g\otimes|0\rangle_d+g\otimes|1\rangle_d)/\sqrt2$, with $g$ a unit stabilizer state on qubits $1,\dots,d-1$ of any support. Let $g_\perp=g-P_Eg$. Since the half $x_d=1$ is orthogonal to everything before,
$$\delta_{\rm new}=\delta-\frac{|\langle g|r\rangle|^2}{1+\|g_\perp\|^2}.$$
Because $\|g_\perp\|^2\ge|\langle g|\hat r\rangle|^2$, each step removes at most half of $\delta$, as in section 03. A geometric decay needs, at every level, a stabilizer state $g$ with fidelity bounded below with the current normalised residual $\hat r$ that passes lemma 02.1.

`greedy2.py` hill-climbs over $(\text{support},\ell,Q)$ to maximise this gain, then takes the best candidate that passes lemma 02.1. Closedness agreed with the streaming check at $m=4,5$. Run with seed 2, 40 restarts of 3000 steps:

| $d$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|
| $\delta$ | 0.875 | 0.667 | 0.542 | 0.453 | 0.370 | 0.325 | 0.294 | 0.274 |
| gain$/\delta_{\rm prev}$ | 0.125 | 0.238 | 0.188 | 0.163 | 0.184 | 0.121 | 0.096 | 0.067 |

- The relative gain falls steadily after $d=8$, so $\delta$ looks like it levels off near $1/4$ rather than decaying geometrically. At $k=9$ the exponent $\log(1/\delta)/\log k$ is $0.59$, far below the $3.46$ of [[S44900]].
- Interpretation, not proved: each step removes the part of $\hat r$ that a stabilizer state captures. The residual becomes less stabilizer-like, and its best stabilizer fidelity decays. This is the obstruction to look at.
- **Not shown:** that no better choice exists. The hill climb is heuristic, and the scheme allows one new qubit per state. A barrier would say: in every one-qubit-per-state closed list, the residual's best stabilizer fidelity tends to $0$. No proof is known.

## 05 Level lists minimising the Gram floor (run 29)

Call a list a *level list* if its $d$-th state lies in $F_d$ and meets the half $x_d=1$; all lists in sections 02-04 are of this kind. `greedy3.py` drops $s^*$ as a target. Starting from $|00\rangle$, at each level it hill-climbs over $g$ to minimise $\lambda_{\min}$ of the enlarged Gram matrix, among the $g$ that pass lemma 02.1. Run with seed 2, 40 restarts of 3000 steps:

| $k$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| $\lambda_{\min}$ | 0.646 | 0.360 | 0.235 | 0.178 | 0.136 | 0.117 | 0.105 | 0.100 | 0.094 |
| $\log(1/\lambda)/\log k$ | 0.63 | 0.93 | 1.04 | 1.07 | 1.12 | 1.10 | 1.08 | 1.05 | 1.03 |

The floor behaves like $c/k$: the exponent peaks at $1.12$ and then falls. Earlier, `closed_search.py` without the level structure reached $k^{-1.6}$ at $k=8$ ([[S43460]] attempts), and [[S44900]] reached $k^{-2.55}$ at $k=15$. So level lists look *better* conditioned than general closed lists.

**Why: a triangular structure.** Order the points of $\mathbb F_2^m$ by their level $\max\{i:x_i=1\}$. Then the matrix whose rows are the list states is block lower-triangular. Its diagonal blocks are the halves $b_d$ on $x_d=1$, with $\|b_d\|^2\ge\frac12$. Write $v=\sum_dc_ds_d$ and $s_m=a_m+b_m$. Then
$$\|v\|^2=\tfrac12|c_m|^2+\Big\|\sum_{d<m}c_ds_d+c_ma_m\Big\|^2 .$$
The floor can halve at level $m$ only if $a_m$ nearly cancels a near-null vector of the earlier span. That needs $g_m$ to have fidelity bounded below with a worst vector of $W_{m-1}$. This is the same self-similarity that section 04 failed to find.

**Closedness is what keeps level lists conditioned (run 31).** `greedy3.py ... nocheck` runs the same greedy without lemma 02.1, so non-closed level lists are allowed. The first steps then halve $\lambda$: $0.293, 0.134, 0.065, 0.032, 0.016$, i.e. $1-\sqrt{1-2^{-j}}$. This is the orthonormal-plus-one chain of section 03 with weights $\frac12,\frac14,\dots$, as in $|0^m\rangle$ together with $|{-}\rangle^{\otimes(j-1)}|{+}\rangle|0\cdots0\rangle$, $j=1,\dots,m$. That explicit chain is a non-closed level list with $\lambda=1-\sqrt{1-2^{-m}}\approx2^{-k}$. So no Gram floor holds for level lists as such. The greedy loses the chain after 5 steps ($\lambda=0.0075$ at $k=10$), but the chain exists for every $m$. Its span holds many other stabilizer states: $|0\rangle,|{+}\rangle$ spans $\mathbb C^2$ ([[S43821]], $j=1$). Any level-list barrier must therefore use closedness, which is the substance of IN-SPAN itself.

**Question this suggests (not carded).** Do *closed* level lists satisfy $\lambda_{\min}\ge c/k$? A proof would close the level-list route to refuting IN-SPAN. Lemma 02.1 shows level lists are easy to certify closed, so they are the natural large-$n$ test bed.

## 06 Product hyperplanes (run 30)

The $k=15$ witness of [[S44900]] is a hyperplane list of product states: $2^n-1$ words over the six one-qubit stabilizer rays, at $n=4$. Question: for the best *closed* such list, does $\log(1/\lambda)/\log k$ grow with $n$?

**Warning: closedness against product states is not enough.** `inspan_search.py` in its product mode (`prod closed`) checks closedness only against the $6^n$ product states. Its best lists are not closed once entangled stabilizer states are counted (`verify_product.py`, all stabilizer states streamed):

| $n$ | $k$ | $\log_2(1/\lambda)$ of the list | closed against products | stabilizer states in span | best in-span basis, $\log_2(1/\lambda)$ |
|---|---|---|---|---|---|
| 3 | 7 | 5.61 | yes | 20 | 1.66 (max-det), exponent 0.59 |
| 5 | 31 | 18.29 | yes | 66 | 6.14 (max-det), exponent 1.24 |

Product-only closedness gives the misleading fit $\log_2(1/\lambda)\approx0.6n^2$. With the extra entangled states the exponent collapses. So every search must test all stabilizer states.

**Full closedness at low cost.** An independent list of $2^n-1$ states spans $\omega^\perp$. It is closed iff exactly $2^n-1$ stabilizer states are orthogonal to $\omega$. That is one inner product per stabilizer state. `hyper_anneal.py` caches the 2451 supports at $n=5$ and streams the phases, so a full check costs about a second.

**Fully closed results** (`hyper_anneal.py`, annealing on $\log\lambda$; every accepted list checked against all stabilizer states):

| $n$ | $k$ | best $\log_2(1/\lambda)$ | IN-SPAN exponent | IN-FID exponent ($\log R/\log k$) | run |
|---|---|---|---|---|---|
| 3 | 7 | 3.93 | 1.40 | | 6 restarts × 3000 steps |
| 4 | 15 | 10.40 | 2.66 | 3.61 | 4 restarts × 3000 steps; list in `hyper-n4.txt`, re-verified closed by `verify_product.py` (margin $0.0077$) |
| 5 | 31 | none found | | | no closed start: see below |

- At $n=4$ this slightly beats the [[S44900]] witness (2.55 and 3.46). That is a constant, not the point; it will not be carded on its own.
- What matters is the trend: $\log_2(1/\lambda)$ rose by $6.5$ from $n=3$ to $n=4$. If the closed optimum grew like $cn^2$, the exponent would diverge and IN-SPAN would fail. Two points cannot tell $cn^2$ from $cn$ with a constant offset. The $n=5$ point is needed.
- **At $n=5$, product hyperplanes are almost never closed.** I drew random sets of 31 product states. About 1 in 5.6 independent draws was closed against product states, and 13640 such draws were tested against all stabilizer states: **none** was closed. Every hyperplane spanned by them contained an entangled stabilizer state. At $n=3$ and $n=4$ a closed random start turned up within a few draws. Observation, not proved: entangled stabilizer states fill $n=5$ hyperplanes of product type. A hyperplane $\omega^\perp$ contains roughly $|\{s\}|\cdot\Pr[\langle s|\omega\rangle=0]$ stabilizer states; the number of stabilizer states grows like $2^{n^2/2}$, while a product hyperplane fixes only $2^n-1$ of them.
- So the $n=5$ comparison needs non-hyperplane closed lists, with closedness tested through the orthogonal complement (script removed at close). Its first start, `hyper-n4.txt` $\otimes\{|0\rangle,|{+}\rangle\}$, is **not** closed: the pair $\{|0\rangle,|{+}\rangle\}$ spans $\mathbb C^2$ ([[S43821]], $j=1$), and the span holds 90 stabilizer states. [[S44220]] needs both factors closed. The smallest closed one-qubit extension is trivial ($\otimes|0\rangle$, same $k$). A closed pair needs overlap at most $2^{-3/2}$, so three extra qubits ($\otimes\{|000\rangle,|{+}{+}{+}\rangle\}$ at $n=7$). The $n=5$ point is therefore still open.
