# P11 report: reductions to the goal

Round 38, group P11, 2026-10-31. Ids used S4420-S4422; S4423-S4429 free. Proofs: `attacks/round38-prove/P11-note.md`. Cards: `attacks/round38-prove/cards-P11/`. Plan: `attacks/round38-prove/plan-P11.jsonl`, 9 lines.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S2150 | D | S4093 holds the Hilbert form | S2149 bounds layer points only. S4104(3) leaves one term, the Hilbert function of the overlap above the layer. |
| S2364 | B | S2880, with S2242 | Clause 1 second bullet false at $v(2)=4$; hypotheses undefined. True content is S2242(2),(3) and S2880(1)-(3). |
| S2488 | D | S4420, partial | Clauses 1, 2 proved. Clause 3 proved by ordered subtraction except at $\lvert T\rvert=5$, $\mu\in\{6,7,8\}$, and two hypothesis readings. |
| S2544 | B | S4421, new | $\delta_l$ undefined, hull capacity unproved. S4421 gives the bounds for valuation-deep pieces, at any $a\ge\min(k,a_N)$, so constant thresholds work. |
| S2890 | D | S4422, partial | Node bound proved up to $a_{\mathrm{full}}\le\frac2ka_N$, not 2. Rates follow from S2107. Display beyond that and $\sum r_i$ stay open. |
| S3225 | D | S4065, S2687(2), S4422 | Route B proved, Route A has an undefined family, Routes C, D carry S2890's gap and follow from S2107. |

## New cards

| id | content | for |
|---|---|---|
| S4420 | Patterns complete on $A_T$ are cleared in order of $\lvert T\rvert$; cell-closure exponent with non-flat cells | S2488 |
| S4421 | S3832 with $a_N$ replaced by any $a\ge\min(k,a_N)$; $k=2,3$ bounds, constant $T$ allowed | S2544 |
| S4422 | S4041 with ray threshold at $k$; tree, hub and subcube bounds at $D_k(T^\sharp_A)$ | S2890, S3225 |

All three are `proved`, none refereed.

## Findings worth a look

1. **The log in $a_N$ was not an obstacle for S2544.** W3-D's first missing step dissolves by S3621: closure at depth 4 works at $k+\lceil7k/2\rceil$. The second, hull capacity, stands.
2. **S2107 now reaches S2890's rates.** S4041 paid rays above $a_N+\frac k2(e+3)$. By S3620 on the subcube above $y$, $k$ suffices. So $a_{\mathrm{full}}=O(\log n)$ gives the rates, and S2107 gives that, as $\rho\le\chi\le N$. So the hub, tree and cascade routes reduce to the single-flat log law for the rate.
3. **S4420 corrects route 10's proof shape.** S2481(1) subtracts one cell. Several overlapping cells need an order, or $g_T$ damages $\Omega_U$ for $U\supsetneq T$.

## Outcome D details

**S2150.** Let $Y=\mathrm{Ov}_{\mu_0+1}(H_{\mathrm{deep}})\setminus U_{\le T_*(\mu_0)}$ at a threshold $\ge T_0$, as S4104 allows, and $Y^+=\{x\in Y:|x|>k\}$. Missing lemma: for an optimal decomposition, after the modification of S2149, $h_{Y^+}(k)\le(\delta-\delta')N$ for a constant $\delta'>0$. Tried: subcube isolation, higher-degree test polynomials, restriction to subcubes, S2149 at other $n$, linear independence. None moves information off the layer. Closure cannot avoid it: $Y^+\supseteq\{|x|>k\}$ has $h\ge N$.

**S2488.** With $f=2\lceil\log_2\mu\rceil$:
- (a) $\mu\in\{6,7,8\}$, non-real non-flat $|T|=5$: if $r\in R^{2^n}$ is supported on $\Omega_T$ and $r|_{\Omega_T}$ is in the column span of $N_T$, then $\varpi^6r\in L_S(V^{\mathrm{cell}})$. At $\mu=6$ sealed clause 3 is "S2107 implies S1908".
- (b) cells complete only on $F_*\subsetneq A_T$: $V_{F_*}\not\subseteq V^{\mathrm{cell}}$; need a bound on $\epsilon_T$ or a transfer into $L_S(V^{\mathrm{cell}})$.
- (c) cells with only the hypothesis of S2481(3): its bound exceeds $f$ outside the odd branch.

Not refuted: a refutation needs S2107, which is open.

**S2890.** For the sealed displays: every flat $F$ with $\dim F>T_*$, $g_{\mathrm{full},F}^{\mathrm{deep}}$ congruent on $F$, $a_{\mathrm{full}}(F)>\frac2ka_N$, in an optimal decomposition, has $|F\cap\Lambda_k|\le MD_k(T_*)+h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k)$. For (3) also a way to add $\sum r_i$, since $|L(\mathcal Q_R)|+\rho$ may use all full pieces. For the rate alone: $a_{\mathrm{full}}(F)=O_k(\log n)$ on those flats. Tried: the $\mathbb F_2$-degree of $g$ mod $\varpi$ ($\le3\rho$), useful only at bounded $\rho$; large rays, unavailable since rays can be points.

**S3225.** Routes C, D: the lemma of S2890, rate form suffices. Route A: a definition of $\mathcal F_4^{\mathrm{hull}}$, and a bound on the off-layer part (S4066). Proved parts: Route B is S4065; Route A in ambient form is the proof of S2687(2) at any $d\ge T_*+2$.

## Flags not chased

1. S2364 is outcome B, not C, because its hypotheses are undefined. If the coordinator reads them as I did, with $H=\emptyset$, the note's example is a counterexample to clause 1.
2. S2544: neither reading is refuted. Both would need $M\ll N/\mathrm{polylog}$, and the only upper bound is $(c_k^*+o(1))N$ (S0310).
3. S3225 Route A: the sealed family has $e_3\ge3$, but S2687 has $e_3\ge1$. The cutoff-2 exchange closes at this $T_*$ for large $n$ by S3621; S4143's remark that it closes only at $a_N-1+\lceil7k/2\rceil$ is true of S2880(3), not of the method. Cells of S4143(1) with $\delta\ge3$ and $c_{l_1}-c_{l_2}\notin\varpi^{-2}R$ are outside the sealed family and were not treated.
4. S3631's remark applies more widely: S2880(3), S4117(3), S4093(2), S4104(3) should all hold at $a=k$. I carded only S3832's and S4041's forms. With $D_k$ constant, this removes $\log^kn$ from those rates.
5. S3548, S3553 use S3225; not checked.
6. S4422 cites two steps inside S4041's proof, not its Statement. N15 checked them.
7. S2150's sealed S2149 has $W$ undefined and ring $\mathbb Z[\zeta_8]_{(\varpi)}$; read as route 24's $W$ over $\mathbb Q(i)$.
8. S2109 keeps its refuted hypothesis (Y8 flag). S4420(4) is a sounder route from S2107 to S1908 where it applies.

## Checks

Each cited card was read at the clause used. New statements tested: S4420 on two-cell examples, S4421 at small $n$ (trivial range) and against the all-character decomposition, S4422 against X2's Example E. JSON written by hand, not machine-validated. No file under `ledger/` was touched, and `attacks/dicke-program/`, `writeup/dicke-proxy/` were not opened.
