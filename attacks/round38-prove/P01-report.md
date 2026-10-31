# P01 report: hub absorption chain

Agent P01, round 38, 2026-10-31. Id block S4320-S4329; used S4320-S4325. Proofs: `attacks/round38-prove/P01-note.md`. Plan: `attacks/round38-prove/plan-P01.jsonl`. Cards: `attacks/round38-prove/cards-P01/`. Nothing was run.

| card | outcome | target | reason, at most 25 words |
|---|---|---|---|
| S3025 | B | S4320, S4321 (with S3885) | Hub-regular via S3024(2) reads false (66 <= 0) or admits unproved S3023(2b). Cells and dichotomy proved on S3885's regimes. |
| S3267 | B | S4323 (clause 2), S3625 (clause 1) | $D_k(d)\le\binom dk$ is false. Non-empty sectors have equal dimension, so promotion is empty. Web undefined. |
| S3269 | B | S4324 | Coset decomposition exists only in codimension 1, where $E_j$ is already high. Sound form: a high core excludes residual 4-atoms. |
| S3275 | B | S3625 at $k=9$ | $e_{\mathrm{sh}}=0$ and $H_{\ge3}$ conflict, thresholds differ by reading; $\chi_{\mathrm{odd}}$, subcomplete undefined. Hilbert rates follow from S3625. |
| S3278 | B | S3644 at $k=7$ | Prose hypotheses on withdrawn webs; capacity $\binom d7$ too small. S3644 with empty high-pair residual gives the rate. |
| S3303 | B | S3967 under S3966; S3626 | $m_2$, $\Delta_{\mathrm{hub}}$ undefined, no $\sigma_2$ step. Explicit decomposition breaks the chain under the route's reading of remaining. |

New cards, all `proved`, none refereed:

| card | content | root |
|---|---|---|
| S4320 | Cells on a flat with congruent full sector: one proper piece empty, two cancel; pair and triple hub jumps | S3025(1), (2) |
| S4321 | Leader pair with realized third piece: regular hub or low-codimension proper piece; bad locus empty or $\ge2^{d-3}$ | S3025(3) |
| S4322 | Slicing at every rank when $2(d-a_N)>(k+A)(e_{\mathrm{sh}}+2)$, by digit degree | new, bears on S3023(2b) |
| S4323 | Sectors of equal dimension, jump bound, selected hub | S3267(2) |
| S4324 | High core excludes residual 4-atoms; diagonal indicator identity | S3269 |
| S4325 | Slicing at $d\ge A+\tau_a$ | R12's repair of S3023(2b) |

## Main findings

**S3025.** The inequality was already in S3885. Two things are new. The cell sentences need only the congruence on $F$: no rank bound, no threshold. And clause (3) is proved in full, including $s_{\mathrm{deep}}=3$, where the route's argument did not match the sealed (b).

**A new closure regime, S4322.** The S3881/S3882 route expands $g$ into rays and pays for depth. S4322 does not expand $g$: its $\varpi$-adic digits have degree $\le A$, and the closure pairing sees only that. At $e_{\mathrm{sh}}=0$ the condition is $d\ge a_N+k+A+1$, with no bound on $\rho$. So at $k=7$, $e_{\mathrm{sh}}=0$, rank $\le4$ slicing holds at every $d>T_*$; at $k=5$, rank $\le3$ does. S3882 needed $d\ge a_N+24+r$ at $k=7$, rank 4. This is the one result here that is not a repair, and it should get an independent referee first.

**S4324.** The review's verdict on S3269 was that absorption into $\mathrm{Ov}_5$ is unproved. It is true in the sound web, and for a simple reason: an unselected atom forces $\dim E\le T_4+1$, so a core above $T_4$ is all of $E$, which then lies in five pieces.

**S3275, S3278: rates without logarithms.** At $k=9$, S3625 gives $M\ge cn^{9/4}$ and $M\ge cn^3$ under Hilbert hypotheses, no log, since $a_\#=k$. These remain conditional. The hypotheses are not known for any decomposition, and the remark on S3627 applies: they may be as hard as the rank bound.

## Still open

No card in the list is outcome D. One missing statement remains behind S3025.

**Missing lemma (reading R2 of S3025).** Let $F$ have $d>T_*$, $g_{\mathrm{full},F}^{\mathrm{deep}}\in\varpi^{-e_{\mathrm{sh}}}R$, $\rho\le8$, $a=a_{\max}(V)$, and $d\ge a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+a+3)\rceil$. Then (SI) holds with no ray cost. Also, at $k=2$: the same for $\rho=3$ at $d\in\{T_*+1,T_*+2\}$, and in the threshold of S3882.

- Tried: rays of $\Sigma(V)$ may be proper subflats, which is R12's fault. S4325 pays for it with $A+1$ dimensions. S4322 handles $e_{\mathrm{sh}}=0$ at every $d>T_*$ when $k+A+1\le\lceil\frac{5k}2\rceil$, and small $e_{\mathrm{sh}}$ at higher $d$.
- Why it stops: at larger $e_{\mathrm{sh}}$ the slope $\frac{k+A}2$ of S4322 loses to the slope $\frac k2$ of the threshold. At $k=2$, $\rho=3$ the pairing has valuation exactly $0$ at the boundary, with odd parity not excluded by the bit structure.
- Counterexample attempts: at $e_{\mathrm{sh}}=0$ S4322 rules out much of the range. At $k=2$, $\rho=3$, $n=12$, $e_{\mathrm{sh}}=0$: $D_2(11)=67>66$ forces $L(F)=\emptyset$, and then $\deg\mathbf 1_{\Lambda_2}=11$ against degree $\le6$ excludes it. A general counterexample needs large $e_{\mathrm{sh}}$, and I found none.

Under the brief this is not a blocker: the two readings differ, and R1 is false.

## Flags not chased

1. **Edges to re-point.** S3369 (`stated`) has S3025 in `uses`; deprecating S3025 turns it tainted. Use S4320 or S3885. S3282, S3283 have `superseded_by: S3025`; point them at S4320. S3268's History leaves the source of $c_j\ge c_{\min}$ open: S4323(2) supplies it.
2. **S3024 sealed text** still names S3023(2) in clause (2), and its bare depth display has no threshold. That is what makes reading R1 possible. It stands as a depth statement, per R12.
3. **Extending S4322.** It should combine with S3886 block by block, since digits of each block have degree $\le3(\Delta\rho_i-1)$, and could give slicing along chains at larger total rank. Not attempted. Users S3883, S3887, S3891-S3894 take a regime of S3885 as hypothesis and would gain from adding S4322, S4325 as regimes (e), (f).
4. **S3266.** The 3-cell single-flat cover $\dim H_S^{\mathrm{lock}}\le T_3+1$ appears true in the sound web: S4080(5) locks one parity on $\Omega_S^\circ$, and an unselected atom has $\dim\le T_3$. S3625 does not need it, so I did not card it. It would save a factor 2 only.
5. **S3303 example.** It meets the route's parenthetical for "remaining", not the stricter reading that also removes high parity hulls. On that reading the chain is unproved, not refuted. A version with a low hull seems possible by covering $Q$ off a small flat with null triples of deep pieces; not written out.
6. **Definitions.** $\chi_{\mathrm{odd}}$ or "subcomplete" appear undefined in the Statements of other cards too; a grep finds S3105, S3276, S3464 among them. Same fault as S3275, S3278 wherever they are sealed.
7. **`uses` of S4320** lists S3885, S3886 and reaches S3881, S3882 through S3885. A strict reading of regime (b), (c) may want them listed directly.
