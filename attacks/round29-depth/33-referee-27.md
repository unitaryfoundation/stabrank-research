# Route 33: referee of route 27 (deep layer decompositions)

Status: DONE (2026-10-10). All five cards pass: S1140, S1141, S1143 Correct; S1142, S1144 Correct after small fixes (applied). Cards set to `status: refereed`, `referees: [attacks/round29-depth/33-referee-27.md]`. Ids S1260 to S1279: none used.

Read: brief, `ledger/README.md`, `ledger/TEMPLATE.md`, route file `27-cheap-deep-layers.md` in full, the five cards, route 27's scripts (`r29_27_lib/tiles/glue/verify/deep.py`; `r29_27_cf.py` only through `deep.py`'s use of it), log `logs/r29_27_tiles.log`, box logs `r29_27_deep_n6F/n7E/n8E.log`, the ledger cards listed in the task, plus S0624, S0740, S0940, S0183, S0314, S0371 and referee 12's Section 2 (S0663 proof).

## Verdict table

| card | verdict | notes |
|---|---|---|
| S1140 | **Correct** | tiles and products recomputed with independent code; layer 6 by S0123/S0124 |
| S1141 | **Correct** | hypothesis "off $R$" is the right one; mixed rays harmless; Description sharpened (equality clause), `uses` + S0373 |
| S1142 | **Correct after fix** | construction, embedding, coding (S0663 is coding-free), independence, $O_k(n^{k-1})$ all re-derived; Statement fix: $L_{\max}$ was a max over an empty set at $n=6$ |
| S1143 | **Correct** | limit and both directions of the equivalence with $c^*_2>0$ re-derived |
| S1144 | **Correct after fixes** | $n=5,6,7,8$ instances recomputed exactly; Description: "cost 3 more" was an overstatement (only the best found), rank-attainment at $n=7$ comes from $\dim V=6$, not rigidity |

The random-flat runs `t8R`, `n5R` (record-drift bug) are used by none of the five cards: every instance I checked comes from fixed-flat modes F, E or from explicit constructions.

## S1141 re-derivation

Conventions S0100 (unnormalised states $\tau\mathbf 1_A$, $R=\mathbb Z[i]_{(\varpi)}$, $v(2)=2$), S0101.

1. *Hypothesis.* The card asks $\mathrm{supp}\,V_0\cap R=\emptyset$ ("off $R$"), which is the right one. "Not inside $R$" would not do: a piece of $V_0$ meeting $R$ restricts to a nonzero vector that need not lie in $V_R$, and $t\mathbf 1_R\in V_R$ fails. With disjoint supports $V_0\cap V_R=0$, so the sum is direct automatically; and for $t=t_0+t_R$, $t\mathbf 1_R=t_R\in V_R$.
2. *Mixed rays are harmless.* A ray $u\in\Sigma(V)$ may have support meeting both $R$ and its complement ($u=v_0+v_R$, both nonzero); nothing excludes this and the proof does not need to. Only $u\mathbf 1_R=v_R$ is used: $\mathrm{supp}\,u\cap R=A\cap R$ is empty or a flat, and the restriction of a Clifford phase to a sub-flat is a Clifford phase (restrict the quadratic form; same fact as S0422, S0586, S0688), so $u\mathbf 1_R\in\{0\}\cup\mu_4\Sigma(V_R)$, and it lies in $V_R$ because $v_0\mathbf 1_R=0$. Hence $\rho_R(L_S(V))\subseteq L_S(V_R)$.
3. *Depth.* Take a lattice-maximal basis $B$ of $V$ (S0101), $t=\sum_Bc_ss$, $e=e(B,t)$. Then $\varpi^et\in L_B=L_S(V)$, so $\varpi^et\mathbf 1_R\in L_S(V_R)$; writing it in a lattice-maximal basis of $V_R$ gives $e^{\min}(V_R,t\mathbf 1_R)\le e$. S0101 is stated for $t\in L_V$; for a general $t\in V$ the identity $e^{\min}(V,t)=\min\{e\ge0:\varpi^et\in L_S(V)\}$ holds by the same two lines (for a lattice-maximal $B$, $\varpi^et\in L_B$ iff all $v(c_s)\ge-e$; any other basis has $L_{B'}\subseteq L_S$). So the card's "for every $t\in V$" is fine. **Correct.**
4. *Comparison.* S0586: same restriction map, but S0586 restricts *every* rank-attaining span of $t$ and needs $\chi(t|_F)=\chi(t)$ to keep injectivity and rank-attainment; S1141 needs neither, because it is a statement about one span with a prescribed block structure, and it does not claim $\rho_R$ injective (it is not: it kills $V_0$). S0688: restriction to a flat meeting every atom is injective on $V$ and controls the whole lattice; here $R$ misses every atom of $V_0$, and the atoms of $V$ inside $R$ are exactly those of $V_R$ (since $V_0$ vanishes on $R$). S0543: the special case $R$ a coordinate (or affine) hyperplane, where moreover $u\mathbf 1_{R^c}$ is also a ray, so $L_S(V)=L_S(V_0)\oplus L_S(V_R)$ and equality holds. For $\mathrm{codim}\,R\ge2$ the complement is not a flat, $u\mathbf 1_{R^c}$ need not be a ray, and only $\ge$ is available in general.
5. *Description remark.* "When the parts are separated by nested affine hyperplanes, equality $e^{\min}=\max$ over the parts holds ([[S0543]] after an affine change of coordinates)." True when $V_0$ itself splits along the same nested hyperplanes (as in S1142: $V_0=V_{\{x_{n-1}=0\}}\oplus V_{\rm pairs}$), by S0543 applied twice, giving $L_S(V)=\bigoplus L_S(\text{parts})$ and $e^{\min}(V,t)=\max_{\rm parts}e^{\min}$. S0543 is stated for $a_{\max}$; the $e^{\min}$ version follows from its lattice equality. Wording tightened in the card (see Fixes).

## S1142 re-derivation

*The flat.* $R=\{x_{n-1}=\dots=x_{n-k+1}=1,\ x_0+x_1+x_2+x_3=1\}$ needs $\{0,1,2,3\}$ disjoint from the top $k-1$ coordinates ($n\ge k+3$, implied by $a(L)\ge5$ and $a(L)\le n-k$); $\dim R=n-(k-1)-1=n-k$. A weight-$k$ point of $R$ has the $k-1$ top ones and exactly one more coordinate $i\le n-k$, and the parity condition forces $i\in\{0,1,2,3\}$: $R\cap\Lambda_k=\{e_S+e_i:i\le3\}$, $S$ the top block. Their sum is $e_0+e_1+e_2+e_3\ne0$, so the four points are affinely independent. **Checked.**

*The gadget and the level coding.* S0662's example: $m=L+3$ base coordinates, labels $0,\dots,L$ in $r$ label coordinates, $M=4L+2$ independent pieces (referee 12, Section 2.2: $\dim V=M=K-1$), target $t_L=\epsilon_L\mathbf 1_{Z_L\times L}$ with $|H^L_a|=2^{m-2-L}=2$, so $Z_L\times L$ is $4$ points, not a flat (ND), hence affinely independent ("two non-coplanar lines"). S0662/S0562 only require *some* injective coding of the levels in $\mathbb F_2^r$ ("level $k$ encoded in the last $r$ coordinates"), and the S0663 proof (referee 12, Section 2.3 (a), (c)) is coding-free: all non-empty level slices of a flat support are cosets of one subspace, hence of equal size, and the available slice sizes ($2^{m-2},2^m$ at level $0$; $2^{m-2-k},2^{m-1-k}$ at level $k$) force at most two levels, consecutive; any two labels form a line, so no property of the coding is used. Binary coding with $r=\lceil\log_2(L+1)\rceil$ is what `scripts/r29_03_halving.py` and route 27's `chain_gadget` (`r = L.bit_length()`, which equals $\lceil\log_2(L+1)\rceil$ for $L\ge1$) use, and referee 12 checked $L=1,\dots,5$ exactly with it. So $a(L)=m+r=L+3+\lceil\log_2(L+1)\rceil$ and $e^{\min}(V_{\rm ch},t_L)=2L+2$ hold as stated. **Route 27's question answered: S0663 covers the binary coding.**

*Embedding.* An affine injection $\phi:\mathbb F_2^{a}\to R$ sending the four target points (an affine basis of their $3$-flat) to the four points of $R\cap\Lambda_k$ exists iff $a\le\dim R=n-k$: extend the three differences to a basis of $\mathbb F_2^a$ and send the extra basis vectors to vectors of $\mathrm{dir}R$ independent of the three image differences. Push-forward: $\phi_*(\tau\mathbf 1_A)=(\tau\circ\phi^{-1})\mathbf 1_{\phi(A)}$ is a stabilizer state; conversely a stabilizer state in $\phi_*V_{\rm ch}$ is supported in the flat $\phi(\mathbb F_2^a)$ and pulls back to one. So $\phi_*$ is an isomorphism of $V_{\rm ch}$ onto its image carrying $\Sigma$, $L_S$ and $L_V$, and $e^{\min}(\phi_*V_{\rm ch},\mathbf 1_{R\cap\Lambda_k})=e^{\min}(V_{\rm ch},t_L)$ (the sign $\epsilon_L=\pm1$ is a unit). **Checked.**

*The rest, off $R$.* $\Lambda_k\setminus R$ splits by the first top coordinate that is $0$: fibre $j$ ($0\le j\le k-2$) is $\{x_{n-1}=\dots=x_{n-j}=1,\ x_{n-1-j}=0\}$, whose layer points are $\Lambda_{k-j}$ on the $n-1-j$ low coordinates, decomposed with $\chi(D^{n-1-j}_{k-j})$ pieces tensored with the fixed bits (supported in the fibre, which misses $R$ since $R$ has $x_{n-1-j}=1$ for $j\le k-2$). The last fibre (all $k-1$ top bits $1$) has $n-k+1$ layer points $e_S+e_i$, $0\le i\le n-k$; four are in $R$, the other $n-k-3$ have $x_0+\dots+x_3=0$ and go into $\lceil(n-k-3)/2\rceil$ two-point (one-point) states with support off $R$. The total is $\mathbf 1_{\Lambda_k}$; the families have pairwise disjoint supports (fibres, $R$, and pairs in the last fibre off $R$), so with independent pieces in each (optimal decompositions are independent) the whole family is independent and $\dim V$ is the sum. S1141 with $V_R=\phi_*V_{\rm ch}$ gives $e^{\min}(V,\mathbf 1_{\Lambda_k})\ge2L+2$. **The displayed bound is Correct.**

*$O_k(n^{k-1})$.* $\chi(D^{n-1}_k)\le\chi(D^n_k)$ by S0314 (stated for every layer; I rely on the card) and $\chi(D^{n-1-j}_{k-j})\le\binom{n-1-j}{k-j}=O_k(n^{k-1})$ for $j\ge1$; the pairs add $O(n)$. **Correct** (the card puts this in the Description only).

*$V_4$ form.* $V_4$ (S0940, refereed): $\dim4$, cell $(1,1)$ has $5$ points of affine rank $4$, i.e. an affine basis of $\mathbb F_2^4$; $e^{\min}(V_4,\mathbf 1_{\rm cell})=4$ (Computed below). $R=\{\text{top}=1,\ x_0+\dots+x_4=1\}$ has $\dim n-k\ge4$ and meets $\Lambda_k$ in $e_S+e_i$, $i\le4$: affinely independent (no even subset sums to $0$). The affine map sending one affine basis to another is unique and injective. Leftover points $n-k+1-5$. So $f^{(k)}_4(n)\le\sum_j\chi(D^{n-1-j}_{k-j})+\lceil(n-k-4)/2\rceil+4$ for $n\ge k+4$. **Correct.**

*$k=2$ form.* $e=2L+2$: $f_e\le\chi(D^{n-1}_2)+\lceil(n-5)/2\rceil+2e-2\le\chi(D^n_2)+n/2+2e$; $e=4$: $\le\chi+\lceil(n-6)/2\rceil+4$. Monotonicity $f_e\le f_{e'}$ for $e\le e'$ is immediate from the definition, so every even $e$ with $4\le e\le2L_{\max}+2$ is covered with $L=e/2-1$. $L_{\max}(n)=n-5-\log_2n+O(1)$: correct. Wording: $L_{\max}$ is defined as a max over $L\ge0$ with the convention $a(0)=+\infty$ (a true $a(0)=3$ would be wrong here, since there is no $L=0$ gadget, S0662). For $n=6$ the set is empty and the max is undefined; the intent is $L_{\max}(6)=0$. Fixed in the Statement (see Fixes).

## S1143 re-derivation

*Definition.* $f^{(k)}_e(n)$ (S1142) is a minimum of $\dim V$; a stabilizer basis of an optimal $V$ is a decomposition with $f_e$ pieces whose span is $V$, and any decomposition (independent or not) of depth-$\ge e$ span $V$ has $\ge\dim V\ge f_e$ pieces. $f_0=\chi(D^n_k)$ (every span has $e^{\min}\ge0$; a decomposition with $\chi$ pieces spans a $V\ni t$ of dimension $\le\chi$, and a stabilizer basis of any $V\ni t$ is a decomposition). $f_e$ is nondecreasing in $e$.

*Limit.* Lower: $f_e\ge\chi(D^n_k)\ge c^*_k\binom nk$ (S0309). Upper: for $e\le4$, $f_e\le f_4$; for $e>4$, $f_e\le f_{2L+2}$ with $L=\lceil e/2\rceil-1$, valid once $a(L)\le n-k$. By S1142 both are $\le\chi(D^{n-1}_k)+\sum_{j\ge1}\binom{n-1-j}{k-j}+O(n)+4L+2$, and $\chi(D^{n-1}_k)/\binom nk\to c^*_k$ (S0309 and $\binom{n-1}k/\binom nk\to1$), the rest is $O_k(n^{k-1}+e)=o(\binom nk)$ for fixed $e$. So $\lim f_e/\binom nk=c^*_k$. **Correct.**

*$k=2$ inequality.* $f_4\le\chi(D^{n-1}_2)+\lceil(n-6)/2\rceil+4\le\chi(D^n_2)+n/2+8$ for $n\ge6$ (S1142, S0314). **Correct** (even with $+4$).

*Equivalence.* ($\Leftarrow$) If $c^*_2>0$: every decomposition has $\ge\chi(D^n_2)\ge c^*_2\binom n2\ge\frac{c^*_2}4n^2$ pieces for $n\ge2$, deep or not. ($\Rightarrow$) If every decomposition whose span has $e^{\min}\ge4$ has $\ge Cn^2$ pieces for $n\ge n_0$, then $f_4(n)\ge Cn^2$, so $\chi(D^n_2)\ge Cn^2-n/2-8$ and $c^*_2=\lim\chi/\binom n2\ge2C>0$. Both directions hold. **Correct.** The reading in the Description (S0338 at $k=2$, S0351 at $k=3$, S0352 for the goal) matches those cards. One caution worth keeping in mind (not an error): the limit statement is about near-optimal spans; it says nothing about rank-attaining spans, so S0624 and S0727 (both over rank-attaining spans) are untouched, but any proof of S0624 must fail for spans of dimension $\chi(D^n_k)+O_k(n^{k-1})$.

## S1140 computation

Rebuilt $G_{16}$, $G_{36}$ from the private tile records (`attacks/dicke-program/proofs/tile_hit_ctrl_G16=K6+pend.json`, `..._T36=K7^3+f.json`, read locally only; my parser takes support $x_0+\mathrm{span}W$ and phase $i^{\ell\cdot y+2y^TQy}$ from the files, nothing quoted here). They agree with S0312's formula ($\frac12\mathbf 1_A-\frac12(-1)^{\binom{|x|}2}\mathbf 1_A+(|f\rangle-|1^70\rangle)$ for $G_{36}$, and the analogue on the even-weight flat of $6$ coordinates with pendant $e_5+e_6$ for $G_{16}$) and with route 27's `r29_27_tiles.py`. Own code: identity at every point (exact Fractions), $\Sigma$ by the atom-flat enumerator `r29_02_rays.sigma_amax_rays` (route 27 used the $5^M$ routine), $e^{\min}$ by brute force over all bases inside $\Sigma$ (the definition S0100, no Nakayama test).

| span | $n$ | pieces | target pts | mismatches | $K$ | $\lvert\Sigma\rvert$ | exps | $e^{\min}$ |
|---|---|---|---|---|---|---|---|---|
| $G_{16}$ | 7 | 3 | 16 | 0 | 5 | 3 | $[0,0,2]$ | 2 |
| $G_{36}$ | 8 | 3 | 36 | 0 | 5 | 3 | $[0,0,2]$ | 2 |
| $G_{16}\otimes G_{16}$ | 14 | 9 | 256 | 0 | 17 | 9 | $[0^4,2^4,4]$ | 4 |
| $G_{16}\otimes G_{36}$ | 15 | 9 | 576 | 0 | 17 | 9 | $[0^4,2^4,4]$ | 4 |

Theory agrees: $V_{16}$, $V_{36}$ rigid ($|\Sigma|=M$), so by S0123 every product is rigid with product rays, by S0124 the exponents add ($[0,0,2]\oplus[0,0,2]$ sorted is $[0^4,2^4,4]$) and $e^{\min}(V\otimes V',t\otimes t')=-\min v(c)-\min v(c')=2+2$. Iterating once more (the product is rigid with unique basis): $G_{16}^{\otimes3}$ has $e^{\min}=4+2=6$. **S1140 Correct.**

## S1144 computation

Own builders (`scripts/r29_33_build.py`, `r29_33_deep.py`): pieces $(-1)^{\sigma\cdot(q_1,q_2)}\mathbf 1_A$ with coefficients $\frac14\sum_{c\in C}(-1)^{\sigma\cdot c}$, residual of $\mathbf 1_{\Lambda_2}$ checked to be $\pm1$ and paired into two-point (one-point) states. $n=5$ from the polynomials in the route file / S1144; $n=6,7,8$ from the first DEEP line of route 27's box logs `r29_27_deep_n6F.log`, `_n7E.log`, `_n8E.log` (read with `ssh ... cat`). Every piece is a stabilizer state by construction (real quadratic phase on a flat; two-point sets are lines) and is re-tested by `is_stabilizer` inside the enumerator.

| $n$ | flat $A$ | cell | edges in cell / extras | pieces | mismatches | $K$ | $\lvert\Sigma\rvert$ | exps | $e^{\min}$ (bases) |
|---|---|---|---|---|---|---|---|---|---|
| 5 | $\mathbb F_2^5$ | $(0,1)$ | 8/10, 0 | 5 | 0 | 5 | 5 | $[0,0,2,2,4]$ | 4 (1) |
| 6 | $\mathbb F_2^6$ | $(1,0)$ | 14/15, 2 | 6 | 0 | 7 | 6 | $[0^3,2,2,4]$ | 4 (1) |
| 7 | $E_7$ | $(1,0)$ | 18/21, 0 | 6 | 0 | 7 | 6 | $[0^3,2,2,4]$ | 4 (1) |
| 8 | $E_8$ | $(1,0)$ | 25/28, 3 | 7 | 0 | 11 | 11 | $[0^4,2,2,4]$ | 4 (15) |

All as claimed in S1144's Statement. Small discrepancy in the route file (not in the card): it says of `n6F` "32 with $e^{\min}=4$ at $M=6$, one rigid"; the log shows all $32$ deep candidates with `"nsigma": 6`, i.e. rigid.

## S1140 computation

## S1144 computation

*Lower bounds.* A span of dimension $\le3$ has $e^{\min}(V,t)\le2$ for integral $t$ (S0183, refereed), so $f_4(n)\ge4$ always; at $n=7,8$, $f_4\ge\chi\ge5$ (S0371). So $f_4(5)\in\{4,5\}$, $f_4(6)\in\{4,5,6\}$, $f_4(7)\in\{5,6\}$, $f_4(8)\in\{5,6,7\}$. **Correct.**

*The $n=7$ conditional.* $\dim V=6$, so if $\chi(D^7_2)=6$ the span is rank-attaining (dimension $=\chi$; rigidity plays no role in this, the card's "Its span is rigid, so" is a non-sequitur, fixed). Then $e^{\min}(V,t)=4$ for one rank-attaining span, while the six-term witness span of S0726 at $(7,2)$ has $e^{\min}=2$; since $e^{\min}(t)$ is the minimum over rank-attaining spans (S0100), $e^{\min}(t)\le2$ is unaffected and S0727 is not contradicted. If $\chi(D^7_2)=5$ the span is not rank-attaining and says nothing. **Correct as stated in the route file**; the card's Description gets the wording fix.

*Glued instances (S1142, S1141), own construction* (`scripts/r29_33_glue.py`: chain $L=1$ built from S0662's example by hand, $V_4$ from S0940's quadrics, own affine embedding, own shallow part; asserts that the gadget lands in $R$, that $R\cap\Lambda_2$ is the gadget's target, and that all leftover pairs miss $R$):

| instance | $n$ | pieces | mismatches | $K$ | $\lvert\Sigma\rvert$ | exps | $e^{\min}$ (bases) |
|---|---|---|---|---|---|---|---|
| chain $L=1$ alone | 5 | 6 | 0 | 8 | 6 | $[0^5,4]$ | 4 (1) |
| $V_4$, cell $(1,1)$ alone | 4 | 4 | 0 | 4 | 4 | $[0,2,2,4]$ | 4 (1) |
| $D^5_2$ + $V_4$ in $R$ | 6 | 6 | 0 | 7 | 10 | $[0,0,2,2,2,4]$ | 4 (15) |
| $D^6_2$ + chain $L=1$ in $R$ + 1 pair | 7 | 10 | 0 | 12 | 10 | $[0^8,2,4]$ | 4 (1) |

Matches route 27's Computed 3.3 and 4.1, and the piece counts $r'+\lceil(n-6)/2\rceil+4=6$ and $r'+\lceil(n-5)/2\rceil+4L+2=10$ of S1142. Note the $n=6$ span has $|\Sigma|=10>M$ (not rigid), yet $e^{\min}=4$ exactly: the parts have $4+2$ rays, so (S0543, halves across $x_5$ are rays or $0$) the four extra rays are mixed sums $s'+s''$ across $R$ and $\{x_5=0\}$, the case of item 2 above, and they do not help, as S1141 predicts.

## Frontmatter hygiene and fixes applied

- All `uses`/`related` ids exist in `ledger/cards/` (checked against a listing). Titles ASCII. `assumes`/`concludes` omitted (not reductions), as TEMPLATE allows.
- S1140: `uses` + S0120 (rigidity). History line.
- S1141: `uses` + S0373 (restriction of a ray to a flat), `related` + S0688, S0422; Description: equality clause now says it needs $V_0$ to split along the same nested hyperplanes; mixed rays and the "off $R$" hypothesis spelled out. Statement unchanged.
- S1142: **Statement** old: "where $L_{\max}(n)=\max\{L\ge0:a(L)\le n-2\}=n-5-\log_2n+O(1)$ (with $a(0)=+\infty$)." New: "where $L_{\max}(n)=\max\{L\ge1:a(L)\le n-2\}=n-5-\log_2n+O(1)$ for $n\ge7$ and $L_{\max}(6)=0$." (Same intended content; the old max is over an empty set at $n=6$.) `related` + S0667, S0624; Evidence: coding-freeness of S0663, referee recomputation, the rank-attaining caveat.
- S1143: `related` + S0624. No text change.
- S1144: `uses` + S0101; Description: "deep decompositions cost $3$ more" to "the best deep decompositions found cost $3$ more ... proved extra cost only $\ge2$ and $\ge1$"; "Its span is rigid, so if" to "Its span is rigid and has dimension $6$, so if ..., and S0727 is unaffected". Statement unchanged.
- Route file (not a card, not edited): `n6F` "one rigid" should read "all 32 rigid".

## Commands and outputs

Scripts (mine): `scripts/r29_33_core.py` (exact sums, valuation, brute-force $e^{\min}$ over all bases in $\Sigma$, wrapper of `r29_02_rays.sigma_amax_rays`), `r29_33_tiles.py`, `r29_33_build.py`, `r29_33_glue.py`, `r29_33_deep.py`. Commands from the repo root:
- `uv run --with numpy python scripts/r29_33_tiles.py g16 g36` (output in the S1140 table, first two rows)
- `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_33_tiles.py p44 p45 > attacks/round29-depth/logs/r29_33_tiles.log 2>&1 &` (peak RSS 0.04 GiB; log has the product rows)
- `uv run --with numpy python scripts/r29_33_deep.py n5 chain1 v4cell`, `... n7 v4n6 chain1n7`, `... n6 n8` (outputs in the S1144 and glued tables)
- `ssh stabrank-r28 'cat ~/stabrank-research/logs/r29_27_deep_n7E.log'` (and `_n6F`, `_n8E`): first DEEP lines copied into `r29_33_deep.py`.
- Protocol note: one early command was mistakenly sent as `ssh ... cat ... | head -c 0; echo` (a pipe, outside the allowed forms); it failed harmlessly with no output. All other commands are of the allowed forms.

## Hand-back

1. **S1140 Correct.** Own rebuild of $G_{16}$, $G_{36}$ from the S0312 tile records (local read only): rigid, $[0,0,2]$, $e^{\min}=2$; $G_{16}\otimes G_{16}$, $G_{16}\otimes G_{36}$: $K=17$, $|\Sigma|=9$, $[0^4,2^4,4]$, $e^{\min}=4$ with a different ray enumerator and brute-force $e^{\min}$; layer 6 ($e^{\min}=6$) by S0123/S0124.
2. **S1141 Correct.** "Off $R$" is the needed hypothesis; mixed rays harmless (only $u\mathbf 1_R$ is used); valid for every $t\in V$. Weaker than S0543 (no lattice splitting for $\mathrm{codim}\ge2$), hypothesis-free compared with S0586, and complementary to S0688.
3. **S1142 Correct after a well-definedness fix of $L_{\max}$.** Construction checked line by line; route 27's open question answered: S0663's proof is coding-free, so the binary level coding is covered. Own glued instances: $e^{\min}=4$ at $(n,M)=(6,6),(7,10)$.
4. **S1143 Correct.** Limit $f_e/\binom nk\to c^*_k$ for each fixed $e$ and the equivalence "deep forces $Cn^2$" iff $c^*_2>0$, both directions.
5. **S1144 Correct after Description fixes.** $n=5,6,7,8$: $5,6,6,7$ pieces, exact identity, profiles $[0,0,2,2,4]$, $[0^3,2,2,4]$ (twice, rigid), $[0^4,2,2,4]$ ($|\Sigma|=11$), $e^{\min}=4$ by brute force. The $n=7$ conditional is consistent with S0727 (minimum over rank-attaining spans; S0726's witness has depth 2).
6. **For the dichotomy:** these cards constrain only spans of dimension $\chi+O_k(n^{k-1})$. Any proof of S0624 or S0727 has to use exact rank-attainment (or a dimension gap larger than $O_k(n^{k-1})$); a robust-in-dimension depth bound is refuted by S1142.
7. Nothing for the coordinator to settle; no new ids.
