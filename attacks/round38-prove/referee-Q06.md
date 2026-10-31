# Referee Q06 (round 38, group P03)

Referee of `attacks/round38-prove/P03-note.md`, sections S4345, S4346, S4347, S3331, S3323, S3333. Nothing was run.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4345 | Correct | yes | Partial sums, valuations down the chain, lock mod $\varpi^3$, table (4), and the mod $\varpi^2$ step at gap one all recomputed; hand test at depths $(5,5,4,3)$ gives four roots with four distinct parities, so $2^s$ is attained at coefficient level. |
| S4346 | Correct | yes | Clauses 1-2 are the slice definition and pair depths; clause 3 is reduction mod $\varpi$ after scaling by $\varpi^f$; clause 4 follows from $f_r \le e^{(r)} - 1$ with 3. Consistent with S3664 at $m = 2$. |
| S4347 | Correct | yes | Off $U$ only pieces of $Q$ are active, so the indicator is $C\tau_{l_0}$; non-zero means value $1$ everywhere. The 2-cell clause is S2342(2), and $l = l'$ is vacuous by S2240(2). |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3331 | Not provable as sealed: $c_0(x)$ undefined, layer points only, residuals omitted, telescoping not supplied. True core S4342, S4343. | yes, on the undefined terms | $c_0(x)$, $\dim W_\bullet$, $g_{P,b}$ have no definition in the card or its eight `uses`. The prover's Hadamard sentence does not refute the sealed depth: see note 5. |
| S3323 | Clause 1b false literally by example; sealed $\eta$ in wrong class; 1a overclaims. True core S4344, S3663. | yes | Example checked entry by entry: exact decomposition, $e_* = 2$, literal $\eta \in \{\pm i\}$, and $\Omega^\circ \cap \Lambda_k = \Lambda_k \ne \emptyset$. Clause 3's displayed equality also has a wrong sign. |
| S3333 | Item 1 true; barrier undefined; item 2 not provable. True core S4347, S3925, S3673, S4342. | yes | "$3(e-2)$" occurs in no other card. Item 2's $d_u \in R$ leaves depth $\ge 3$ under subtraction, $e_{\max} = k - 1$ is no hypothesis, and no residual is allowed for. |

## Cited cards

All cited cards rechecked at the clause used.

- S4345: S2240(1), S2342(1) and S2680 (the affine $\tilde\lambda_l$), all refereed; S3920, a definition card.
- S4346: S2240(1), S2342 normalization, S3920.
- S4347: S2240 setting, S2342(2), both refereed.
- The note's proof of S4345 points at S4340 case (ii) for one computation. I redid it here, so S4345 does not rest on S4340.
- `uses` corrections: none for the three cards.

## Notes

1. **S4345.** (3) by induction with $\tau_{l_{j-1}} = \overline{\xi_j}\tau_{l_j}$. Clause 1: $v(C_{p-1}) = -e_p$ from (0), then $\overline{\xi_j}C_{j-1} = C_j - c_{l_j}$ with $v(C_j) = -e_{j+1} > -e_j$, down to $C_2$; $e_2 > e_3$ is what makes this stop correctly.

   Clause 2: $\varpi^{e_p}M \subseteq \varpi^3 R$ needs $e_p \ge e_{\mathrm{sh}} + 3$, which is sealed. Clause 3: coefficient of $d_{l_i}$ is $\overline{\xi_{i+1}} \cdots \overline{\xi_p}$.

   Clause 4: at $j = 2$, $\xi_2^* = -1$, which reproduces S3750 ($\zeta = -1, +1, \pm i$ for gap $\ge 3$, $2$, $1$). At the first index where two realized roots differ, $\overline{\xi_j^*}\varpi^{e_j}C_{j-1} = -1 + \varpi^3 s_0$ gives $\varpi^{e_{j+1}}C_j = 1 + \varpi^2(r - is_0)$ and $-i + \varpi^2(r + is_0)$. I recomputed both, using $1 - i = -i\varpi$.

   $\xi_p$ is a function of $\xi_2, \dots, \xi_{p-1}$, so the first difference has $j \le p - 1$ and $j + 1 \le p$ exists. The flat equality uses clause 2 at $\xi'$ and injectivity. $A_{T,a}$ here is the card's own chain-indexed flat, not S2940's indexing, but it is defined in the card.

   Hand test, $e_{\mathrm{sh}} = 0$, depths $(5,5,4,3)$, $r = 0$: $(\xi_2, \xi_3, \xi_4)$ is $(i, 1, i)$, $(i, -1, -1)$, $(-i, i, i)$, $(-i, -i, -1)$, with $C_4 = 0$ each time and parities $(1,0,1)$, $(1,0,0)$, $(1,1,1)$, $(1,1,0)$.

2. **S4346.** Clause 3: terms with $f_r = f$ are units, the rest lie in $\varpi R$, and $\varpi^f M \subseteq \varpi R$ since $f > e_{\mathrm{sh}}$; $c^{(r)} = 0$ is handled by $f_r = -\infty$, and the hypothesis excludes all $f_r = -\infty$.

   Clause 4: $f_1 > e_{\mathrm{sh}}$ holds in both cases, since $e^{(1)} - 2 \ge e^{(2)} - 1 \ge e_{\mathrm{sh}} + 2$. The chain $e^{(1)} - 2 \le f_r \le e^{(r)} - 1 \le e^{(2)} - 1 \le e^{(1)} - 2$ is exact. The $m = 2$ example $(1,1,i,-1)$ at depths $(4,4,3,3)$ sums to $0$ and has $(\zeta_1, \zeta_2) = (+1, +i)$.

   The Description's example at depths $12, 10, 8, 6$ sums to $4\varpi^{-3} = -\varpi$, is normalized, and meets S3688.

3. **S4347.** S2342(2) is used with only $l, l'$ normalized. That is harmless: its proof uses only those two, and rephasing other pieces changes no flat. Equal depth comes from the sealed hypothesis (as N38 repaired).

4. **Range checks.** The three statements are pointwise, so $k$ enters nowhere; $k = 1$ is allowed in S4347 (S2240 has no $k \ge 2$) and excluded by S3920 elsewhere. $M = 1$: S4345, S4346 are vacuous, S4347 reads $C = c_{l_0}$. Empty cells are excluded by "realized" or by $\Omega \ne \emptyset$. Zero targets: $C_p = 0$ and $C = 0$ are allowed, and the depths-$(5,5,4,3)$ test lands there.

5. **S3331.** I grepped `c_0(x)`: it occurs in S3331, S3322, the Description of S3673 and an unrelated S1325. I read all eight `uses` (S3325, S3669, S3670, S3671, S3672, S3929, S3930, S3931): none defines $c_0$ or $\dim W_\bullet$, and none defines $g_{P,b}$. Route 04 Theorem 4.2 has no $c_0$ and claims exact equality on all of $\mathbb{F}_2^n$ off the residual, as the note says.

   Three corrections to the note's reasons, none changing the outcome:

   - The left side at $c_0 = -\mathbf{1}_{\Lambda_k}$ is literally $-\Phi_{\mathrm{sub}}(x)$ off $U$, not $G(x) - \mathbf{1}_{\Lambda_k}(x)$. It matches $G$ only if the sealed $d_u \in M$ is read as $\tilde{c}_u$ of S3670 and boundary pieces are moved back.
   - $W_T$ is not wholly outside the ledger. S2940 has $\dim W_T = m - 1$, which makes the sealed families empty, and refuted S3334 has a "joint radical hull" built on non-ledger $W_l$. Neither is in `uses`.
   - The Hadamard sentence is no refutation. The sealed $g_\bullet$ are on "an affine subflat", not on $A_{Q,a}$ with the four phases, and the prover's own report calls hull corrections open.

6. **S3323.** Example rechecked: $\varpi^{-4}(1 + i) - (\varpi^{-3} - 1) = 1$ on $\mathbb{F}_2^n$; singletons of coefficient $-1$ are low; $U = \mathbb{F}_2^n \setminus \Lambda_k$. Sealed hypotheses hold: $e_1 = 4 \ge e_{\mathrm{sh}} + 4$, $e_3 = 3$, $c_{l_1} + ic_{l_2} = \varpi^{-3}$, $v_{b_1} = 1$. $u_{l_3} = 1 - \varpi^3 = 3 - 2i \equiv 1 \pmod 2$, so $\eta \equiv i \pmod 2$, $\eta = \pm i$. Then $\tilde{c} = \varpi^{-3}(1 \mp i) - 1$ has valuation $-2$, so $e_* = 2 \ge 1$.

   In general the sealed congruence selects $\{\pm i\eta^*\}$, so literally $e_* = e_3 - 1$ always: 1a is vacuous and 1b says no pure 3-cell is ever realized. Literal clause 2 also fails: here $i\eta \in \{\pm 1\}$, with $\tilde{c}$ of valuation $0$ or $-1$, not $-2$.

   Charitable reading ($\eta = \eta^*$): 1b holds (S4344(2)-(3)); only "realized" in 1a overclaims.

   Clause 3: with $\xi_{4,4'} = 1$ (S3663), $\tilde{c}(l_4) - \tilde{c}(l'_4) = c_{l_4} - c_{l'_4}$, so the displayed equality $c_{l'_4} - c_{l_4} = \tilde{c}(l_4) - \tilde{c}(l'_4)$ has a wrong sign unless $c_{l_4} = c_{l'_4}$. "Clause 3 is S3663" is right for the membership only.

7. **S3333.** Grep: `3(e-2)`, `deg_RM` and "degree barrier" occur only in S3333. S3925 and S3673 cover all deep 3-cells and 4-cells of the sealed ranges, since the top multiplicity of a cell is even (scale S2240(1) by the top depth and reduce mod $\varpi$). For 2-cells the last clause of S4347 applies at depth $\ge 3$, which is the sealed "effective valuation $\ge 3$"; at depth $\le 2$ only fixed-$\zeta$ slices are constant (first part of S4347). At depth $2$, $c = \varpi^{-2}(1,1)$, $\tau = i(1, (-1)^{x_1})$ gives the indicator of $x_1 = 0$ on one parity class.

   Item 2: at $e_{\mathrm{sh}} = 0$, $v(c_u - d_u) = v(c_u)$ for $d_u \in R$ and $e_u \ge 1$, so the sealed subtraction lowers no depth. S3670 requires $c_u - d_u \in M$. No hypothesis gives $e_{\max} = k - 1$: S3688 gives depth $12$ at any $k$.

## Flags outside the batch

- New cards cited and taken as given: S4342, S4343 (true core of S3331), S4344 (true core of S3323); S4341 (cited by the note in S3331 only). S4340 is cited for a computation I redid.
- S3920 is a definition card with status `stated`. The ledger README counts definitions as sound and refereed S3931 uses it too, so no action; the prover flags this as well.
- S3331 also uses undefined $\mathbf{1}_{H_u}$; read it as $\mathbf{1}_{A_u}$. Route 04 has no such symbol.
- S4345's `related` lists S3321, whose sealed text indexes branches by refuted S3320 (N73 notes this); the link is context only.
