# Round 22: junk-relaxed rank of $T^{\otimes m}$ (step 1)

Started 2026-09-26. The plan is in memory `project-junk-relaxed-t-search`.

## Setup
- For a set $W$ of Hamming weights, the junk space is $V_W=\{f:\operatorname{supp}f\subseteq\{x:\lvert x\rvert\in W\}\}$.
- The quantity computed is $\chi(T^m\bmod V_W)$, the rank of $T^{\otimes m}$ restricted to $U=\{x:\lvert x\rvert\notin W\}$.
- Tensor-structured junk ($J$ = Clifford image of $T^f\otimes$ stab) is excluded on purpose, since it is exactly the heterogeneous recursions of rounds 18–20.

Code: `junkrank.py`. It enumerates every stabilizer state, restricts to $U$, and deduplicates projectively. The rank tests are exact for $r\le3$:
- $r\le2$: collisions after projecting off $t$;
- $r=3$: $S_m$-orbit representatives for $d_1$, project off $\operatorname{span}(t,d_1)$, collide.

Every hit is re-verified by least squares. The stabilizer counts are checked: 60, 1080, 36720.

## Results ($m=2,3,4$; logs in `m4.log`)
Baseline: $\chi(T^m)=2,3,4$.

**$m=3$:**
- one class dropped: 3 for every $w$, so the saving is 0;
- two classes dropped: 2;
- three classes dropped: 1.

**$m=4$ (baseline 4):**

| $W$ | rank | saving |
|---|---|---|
| $\{0\}$, $\{4\}$ | 4 | 0 |
| $\{1\}$, $\{2\}$, $\{3\}$ | 3 | 1 |
| $\{1,2\}$, $\{2,3\}$, $\{1,3\}$ | 2 | 2 |
| other pairs | 3 | 1 |
| any triple | $\le2$ | $\ge2$ |

$\{1,3\}$ is the even-parity projection (the cat mechanism, already known). $\{1,2\}$ and $\{2,3\}$ drop 10 of 16 points.

## Reading
- Dropping one weight class saves at most 1 at $m=3,4$. That is below the "saving $\ge2$" threshold from the plan.
- A saving of 2 needs junk on about 2/3 of the cube, or the parity projection (QPG's own mechanism).

## Side result (2026-09-27): $\chi(T^{\otimes m})\le2\,\chi(D^{2m}_m)$ for $m=2^d-1$

This improves the $(m+1)$ of `writeup/dicke/main.tex` Cor. `cor:magic`(ii).

**Construction.**
- Split $2m$ qubits as $A\sqcup B$ with $\lvert A\rvert=\lvert B\rvert=m=2^d-1$, and partition $B$ into blocks of sizes $1,2,4,\dots,2^{d-1}$.
- $A'=\{y\in\F_2^B:\ y \text{ constant on each block}\}$ is a $d$-dimensional subspace. Its point $c$ has weight $\sum_jc_j2^j$, so every weight $0,\dots,m$ occurs exactly once.
- Put $s(c)=\omega^{c_0}\,i^{c_1}(-1)^{c_2}$ on $A'$. Here $i^{c_1}(-1)^{c_2}$ is a stabilizer phase, and $\omega^{c_0}=\tfrac{1+\omega}2+\tfrac{1-\omega}2(-1)^{c_0}$, so $s=\alpha s_1+\beta s_2$ with $s_1,s_2$ stabilizer states.

**Identity.**
- Since $D^{2m}_m=\sum_iD^A_{m-i}\otimes D^B_i$ and $\langle s|D^B_i\rangle=\overline{s(y_i)}$ for the unique $y_i\in A'$ of weight $i$,
$$\langle s|_B\,D^{2m}_m=\kappa\,T^{\otimes m}.$$
- A stabilizer bra contracted with a stabilizer state gives a stabilizer state or 0. Hence $\chi(T^{\otimes m})\le2\,\chi(D^{2m}_m)$.
- Checked numerically for $m=3,7,15$ (`dicke_contract.py`, error $\le1.3\cdot10^{-15}$).

**Variants.**
- **General $m$:** with $b=2^{\lceil\log_2(m+1)\rceil}-1$, $\chi(T^{\otimes m})\le2\,\chi(D^{m+b}_m)$. Weights $i>m$ hit $D^A_{m-i}=0$.
- **Any symmetric $\psi=\sum_ka_kD^m_k$:** $\chi(\psi)\le\chi(f_a)\,\chi(D^{m+b}_m)$, where $f_a(c)=\overline{a_{m-\sum c_j2^j}}$ is a state on $d$ qubits. For $T$, $\chi(f_a)=2$.
  - For a product state $\phi_z^{\otimes m}$, $f$ is a product of $d$ single-qubit states. That gives $S(m)\le S(d)\,\chi(D^{m+b}_m)\approx(m+1)^{0.44}\chi(D^{m+b}_m)$.
- **Limit of the scheme:** $b\ge m$ is forced, since the maximum weight on $B$ is $b$. So $D^n_{n/2}$ yields at most $T^{\otimes n/2}$.

**Consequences.**
- **Construction route:** beating QPG through this needs $\chi(D^n_{n/2})\le2^{0.198n}$, against the current $c_{\rm sym}\le0.4427$.
- **Lower-bound route:** $\chi(D^{2m}_m)\ge\chi(T^m)/2$, e.g. $\chi(D^6_3)\ge2$ (tight) and $\chi(D^{14}_7)\ge4$.

## $m=5$ (2026-09-27; $\chi(T^5)=6$)

**Tools:**
- `junkrank.cpp` is the exact $r\le3$ test (C++ port). It matches the Python results at $m=4$; $m=5$ has 24,612 orbit representatives and takes about 14 min.
- `junksearch.cpp` is exchange descent plus perturbation over the full restricted dictionary. Validation: it finds $\chi(T^4)=4$ and the $m=4$ junk ranks instantly, and $\chi(T^5)=6$ in 23 s.

**Lower bounds:**
- Face bounds (restricting to $x_j=0,1$ gives $T^4$ with junk $\{w\}$ or $\{w-1\}$): $\ge4$ for $w\in\{0,1,4,5\}$, $\ge3$ for $w\in\{2,3\}$.
- The exact test gives rank $>3$ for $W=\{2\}$ and $W=\{3\}$ (`m5_w2.log`, `m5_w3.log`).
- Symmetry $w\mapsto5-w$: flip all bits, then complex-conjugate.

**Results:**

| $W$ | rank | saving | evidence |
|---|---|---|---|
| $\{2\}$, $\{3\}$ | **exactly 4** | **2** | 4-term solution found (`search_m5_w2_r4.log`), relative residual $10^{-17}$; $\{3\}$ by symmetry |
| $\{1\}$, $\{4\}$ | $\ge4$; 4 not found | $\le2$ | 600 s, 2491 descents, best relative residual $5.5\times10^{-3}$ |
| $\{0\}$, $\{5\}$ | $\ge4$; 4 not found | $\le2$ | 600 s, 1942 descents, best relative residual $2.1\times10^{-2}$ |

**The $W=\{2\}$ solution** (codes on the 22 coordinates of $U$, where $c\mapsto i^{c-1}$ and 0 means 0):
```
1 2 1 1 2 2 3 3 2 3 1 2 2 1 2 3 2 3 2 3 2 3
1 2 3 3 4 2 3 3 4 3 3 4 4 1 4 3 4 3 4 3 4 1
0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0
1 0 0 0 0 0 0 0 0 3 0 0 0 0 3 0 0 3 0 3 3 0
```
So 4 stabilizer states reproduce $\omega^{\lvert x\rvert}$ on all 22 strings of weight $\ne2$, with the 10 weight-2 strings free. This is the first single-class saving of 2 (at $m\le4$ the maximum was 1).

**Junk collection (2026-09-27, brev `junk-sa`, 2 h plus 30 min; `sols_m5_w2_remote.txt`, `analyze_junk.py`):**
- 296 distinct 4-term solutions in 65 $S_5$-orbits; the orbit hit counts are not saturated.
- Two extension patterns:
  - two terms fixed on weight 2, the other two with 32 and 41 extensions (48 orbits);
  - three terms fixed, one with 32 extensions (17 orbits).
- 12,773 distinct junk edge-functions (on $K_5$, in units of $-\omega^2$).
- **Every achievable junk vector has full support, 10 of 10 edges, in every orbit.** $D_2$-type junk (cluster $=0$ on weight 2) never occurs.
- The junk vectors span the full 10-dimensional edge space.

Verdict: the $m=5$ weight-2 tile exists, but its junk is dense and structureless. No cheap additive cancellation is visible, so the junk-relaxed $T$ route is parked.

**Caveat for packing:** in a tensor product the junk does not help. For example, $T^{10}=(C-J)^{\otimes2}$ costs $\ge16+10\chi(J)$, and $\chi(J)\ge2$ because $\chi(T^5)=6$. Using it needs additive (non-tensor) cancellation of weight-2 junk, as with the $D_2$ tiles.
