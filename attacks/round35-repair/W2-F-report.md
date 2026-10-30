# Round 35, wave 2, agent W2-F: report

## Table

Cards: `attacks/round35-repair/cards-W2-F/` (S3880-S3899, all 20 ids used, all `status: proved`). Proofs not in a route: `attacks/round35-repair/W2-F-note.md`. No row of the table needs a script; nothing was run.

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3023 | Gap | S3880, S3881, S3882 | deprecated, `superseded_by` S3881 | S3024 | (a) re-point to S3881 | Slicing uses only rank at most 3 rays; the depth display is S0100, no support dimension. |
| S3023 | Gap | same | same | S3025 | (c) demote to stated | Hub-regular admits S3023(2b); missing step: slicing at the (2b) threshold. S3885 holds the proved regimes. See note below. |
| S3023 | Gap | same | same | S3026, S3027, S3028, S3029 | none | Each is rejected itself; successors do not use S3023. |
| S3023 | Gap | same | same | S3541 | (b) drop entry | Range citation only; clause 4 is on 4-cells, not in S3020-S3029. Stays stated. |
| S3026 | Wrong | S3883, S3884 | refuted, `superseded_by` S3883 | S3029 | none | Rejected itself; S3891, S3894 use S3883. |
| S3026 | Wrong | same | same | S3541 | (b) drop entry | Range citation only. |
| S3027 | Overclaimed | S3886, S3887 | deprecated, `superseded_by` S3886 | S3029 | none | Rejected itself; S3892 uses S3887. |
| S3027 | Overclaimed | same | same | S3541 | (b) drop entry | Range citation only. |
| S3028 | Wrong | S3888, S3889, S3890 | refuted, `superseded_by` S3889 | S3029 | none | Rejected itself; route Theorem 6.1 never invoked S3028. |
| S3028 | Wrong | same | same | S3541 | (b) drop entry | Range citation only. |
| S3029 | Wrong | S3891, S3892, S3893, S3894 | refuted, `superseded_by` S3891 | S3541 | (b) drop entry | Range citation only. |
| S3040 | Overclaimed | S3895, S3896, S3897 | deprecated, `superseded_by` S3896 | S3041 | (b) drop entry | Route Theorem 2.1 rests on S2740, S2741, S2742; Lemma 1.1 is not invoked. |
| S3040 | Overclaimed | same | same | S3045 | (a) re-point to S3896, S3897 | Clause 3 tests the degree-2 Reed-Muller bound and the Lucas formula, both true. |
| S3040 | Overclaimed | same | same | S3485 | none | Already refuted on its own. |
| S3040 | Overclaimed | same | same | S3543 | (b) drop entry | Range citation only; the hull drop of clause 1 is in none of S3040-S3045. Stays stated. |
| S3044 | Wrong | S3898, S3899 | refuted, `superseded_by` S3899 | S3045 | (a) re-point to S3898 | Clause 4 tests clause 1 of S3044 only, the correct one. |
| S3044 | Wrong | same | same | S3485 | none | Already refuted on its own. |
| S3044 | Wrong | same | same | S3543 | (b) drop entry | Range citation only. |

S3045 is the only dependent the brief assigned. Its verdict stands: Minor, holds as sealed. The other rows are the remaining `uses` edges into these seven cards, listed so that deprecating them taints nothing by accident.

## Wrong cards

**S3026.** Clause (3) is false (R12 counterexample): $g_J\equiv0$ does not remove web discrepancy. It gets no successor. Clause (1) becomes S3883, with the route's root convention restored and "hub-regular" replaced by the inequality the proof uses. Clause (2) becomes S3884, for non-root nodes.

**S3028.** Clause (2) is false as sealed: $\Delta F_1$ omitted $F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_0)$ (R12: $\binom{n_1}{k}\le0$). S3889 takes $\Delta F_1:=F_{\mathrm{full}}^{\mathrm{deep}}(\mathcal{Q}_1)$ and handles phantom steps through one index $j_0$, the last phantom step. Clauses (1), (3) become S3888, S3890, with $s_{\mathrm{full}}\ge1$, $M=\chi(D^n_k)$ and $s_v-1>T_*$ made explicit.

**S3029.** The preamble $D_k(T_*)=O_k((\log n)^{\lfloor k/2\rfloor})$ is false: $D_k(T_*)=\Theta_k((\log n)^k)$. Every inequality survives; only polylog exponents change.

| clause | sealed rate | successor rate |
|---|---|---|
| (1), (2) | $n^{2+\epsilon_0}/(\log n)^{\lfloor k/2\rfloor}$ | $n^{2+\epsilon_0}/(\log n)^k$, $\epsilon_0\le k-2$ |
| (3), $k=7$ | $n^{7/3}/\log n$ | $(n/\log n)^{7/3}$, still $\omega(n^{2.33})$ |
| (3), $k=5$ | $n^{2+\frac{4\epsilon_0}{5-2\epsilon_0}}/(\log n)^{4/5}$ | $(n/\log n)^{10/(5-2\epsilon_0)}$, $\epsilon_0\le3/2$ |

All four successors are conditional: the tree or residual hypothesis is open, so none settles S0622 or S0023. S0623 moves to the Descriptions.

**S3044.** Clauses (3)(i), (iii) are false for cells with shallow pieces (R13). They get no successor. (3)(ii) is S2821(3) and needs no card. Clause (1) becomes S3898. Clause (2) becomes S3899, without the $O(\log nM)$ rate, the $d_{\mathrm{cut}}^{\mathrm{fc}}$ bound and the degenerate $D_{k-1-r_1}$ form.

## Overclaimed or Gap cards

**S3023 (Gap).** Clauses (1), (2a), (2c) hold and become S3880, S3881, S3882. (2b) gets no successor: nobody needs it, it has no proof, and (2c) covers every $\rho\le8$ with full-support rays on fibres, at the cost of $r_{\lambda,\mathrm{rel}}$ in the threshold. The sealed (2b) is not refuted; it stays unproved.

One new hypothesis: the unsplit branch of (2a) and all of (2c) now say $k\ge3$. Their thresholds are one below S0052's proof; integrality of valuations rescues this only for $k\ge3$ (R12). The note, Lemma 1.1, proves this. All uses have $k\ge3$. The branches $\rho\le2$ and $\rho=3$, $d\ge T_*+3$ hold at $k=2$.

The unsplit branch of (2a) cited S0425, whose Statement does not give full-support depth 3. The note replaces the citation by R12's Smith-form count (Hadamard).

**S3027 (Overclaimed).** The threshold formula in $a_{\mathrm{full}}(\Delta\rho_i)$ is dropped. S3886 states the parenthetical thresholds only, which are the proved ones. Clause (2) becomes S3887. The first bullet of clause (1) is S3021(3) read on tree nodes and gets no card.

**S3040 (Overclaimed).** The sealed chain $2^{k-D}-1\ge2^{k-3(m-1)}-1\ge1$ has a false last link for $D<k\le3(m-1)$, so the Statement is false as sealed. S3896 deletes the middle term. The clauses become S3895, S3896, S3897. The route's proof of the Lucas lower bound is wrong, so S3897 points at the note (R13's repair, written out).

## Dependents

**S3045 (assigned).** Clause 3 needs the $|T|\in\{2,3\}$ bound of S3040(2) in its Reed-Muller form and S3040(3). Clause 4 needs S3044(1). All three survive: re-point `uses` from S3040 to S3896, S3897 and from S3044 to S3898. The sealed text names the old ids; that is history, not a defect.

**S3025 (not assigned; W2-A also lists it).** It defines hub-regular through "$d$ satisfies S3023(2) or S3024(2)", which admits (2b). So once S3023 is deprecated, its `uses` can be re-pointed to S3881, S3882 for every regime except (2b), and that one has no proof. I recommend `stated`, missing step: slicing at the (2b) threshold. S3885 is not a full successor. It gives the slicing inequality and the $\operatorname{Ov}_{s+3}$ containment on the proved regimes, for any flat. It does not restate the cell-elimination sentences of S3025(1), (2) or the dichotomy S3025(3). Those are correct on the proved regimes, and a successor would need three more ids. S3026 and S3029 no longer need S3025. Its other users are S3267, S3367, S3369, S3541: check whether they need only the inequality, in which case S3885 serves.

**S3024 (not assigned).** R12: Correct. Re-point S3023 to S3881. Its `uses` still lists S2465, S2902, S2904 for the depth display, which is W2-A's concern. S3885 is built on S3886, not on S3024, so it does not inherit them.

## Notes

**What is lost.** S3026(3); S3044(3)(i), (iii); the polylog exponents of S3029; S3023(2b) and the $a_{\mathrm{full}}$ threshold of S3027 as proved statements. No exponent of $n$ in any conditional criterion changes.

**Beyond the brief.** S3885 replaces no single sealed card. I wrote it so that S3883, S3887, S3891-S3894 have proved sufficient conditions without S3025 or S3023(2b). I gave it one of the 20 ids instead of a card for the first bullet of S3027(1), which is S3021(3).

**Successors take the slicing inequality as a hypothesis.** S3883, S3887 and S3891-S3893 assume the inequality (or a regime of S3885) rather than "hub-regular". This is weaker than the sealed hypothesis and is exactly what the proofs use.

**For the coordinator.**

- `superseded_by` takes one id (`build.py`), so each root names one successor; the others are in this table and in each successor's `related`.
- Refuted cards need the counterexample in `## Evidence`: S3026 and S3028 from `referee-R12.md`; S3029 and S3044 from `referee-R13.md`.
- S3881, S3882 and S3886 rest on S2883 for definitions and clause (1), and on S2880 transferred to a flat, a step R12 accepts. They do not use the replacement step of S2883(2). If W2-A taints S2883 through S2363, they inherit it through that `uses` edge only.

**Findings outside my group, already in R12, R13.** The R12 example also refutes S2889(3). S2883(2) has the same flaw as S3023(2b) and the same off-by-one at $k=2$; S2884(3) and S2886(3) repeat its threshold. If W2-A keeps S2883(2) as refereed, the treatment of S3025 above should be revisited, as the two are the same step.

**Checks.** Read, not run. I re-derived Lemma 1.1, the Lucas bounds, the block and cascade arguments and all rates by hand. I took from R12, R13 without re-deriving: the transfer of S2880 to a flat, the real Smith ceilings behind (2c), and the hypothesis weakening in S2763's proof.
