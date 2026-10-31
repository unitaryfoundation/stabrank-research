# Referee Q07, round 38, group P04

Independent referee of S4350-S4354 and of the rejections of S3335, S3337. Date 2026-10-31. Nothing was run. Verdict scale: `attacks/round36-referee/00-brief.md`. S4342 and S4343 are new P03 cards, taken as given.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4350 | Correct | yes | Each residual atom lies in $A_Z$ or in $\mathcal{J}$, so $E \subseteq U \cup B \cup \mathcal{J} \cup \mathcal{O}$. Lemma 0 is S3621 with S4342(1). Clause 2 is the definition of $\mathcal{R}_m$ with S4342(2). Clause 3 is two affine equations. |
| S4351 | Correct | yes | Clause 1 is S4343 at $h_{\mathcal{O}} = 0$; the identity $4\binom{m}{3} + 8\binom{m}{4} = \frac{1}{3}m(m-1)^2(m-2)$ checks. Clause 2 is S3621(2). Clause 3: S3920(a) forces $d = 0$, so all atoms are clean and $E = U$. |
| S4352 | Correct | yes | Ceilings $13, 18, 23$ check. Clauses are S4350(1) at $(t, -1)$, S4351(1), S4351(3). $H_{\mathrm{top}} = \emptyset$ at $e_{\mathrm{cut}} = 2$ is depth at most $4$. |
| S4353 | Correct | yes | Ceilings $18, 25, 32$ check. $t \ge T_* + 2$ is the hypothesis of S4350(3). $T^\flat = T_*$ gives the $J'$ term. $|L| + \binom{m}{3} \le M^3$ checks. |
| S4354 | Correct | yes | Clause 1 is pointwise, singletons have dimension $0 \le T'$, and $T^\flat(k, e') \ge k$ always. Clause 2 is Lemma 0 for that decomposition, then (H1), (H2), $E_0 \subseteq E_1$. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3335 | Outcome B: sealed text unprovable; six faults; true core S4351, S4350, S4342, S4343. | Yes, with two corrections | `the prior result`, $\mathcal{D}_k$, "Dicke-hierarchy state", $k_{\mathrm{eff}}$ have no definition; refuted S3330 is invoked. But $\mathcal{R}_\bullet^{\mathrm{hi}}$ is defined in S3331, and the Hadamard example refutes only phase-coefficient corrections. |
| S3337 | Outcome B: sealed text unprovable; inherits S3335; true core S4353, S4354, S4355, S4345, S4346. | Yes, with one correction | Jump 2 feeds a $k = 7$ web to a $k = 5$ card; $\Lambda_5^{\mathrm{eff}}$, $k_{\mathrm{eff}}$ undefined. But "no bound in any card" at levels 5, 6 is overclaimed: S3623, S3624, S2260(b). |

## Notes

**Lemma 0.** Piece condition: $\tilde{c}_l$ has depth at most $e_{\mathrm{sh}} + 2$ by S3920(a), (b), and $\dim A_l > T_* \ge T_\#(e_{\mathrm{sh}} + 2)$. Correction pieces clear $T_\#(e(Q,a)) \ge T_\#(e_\alpha)$ by the definition of $\mathcal{H}_m$. Strict $\dim > T_\#(e)$ is exactly $\dim \ge a_\# + \lceil\frac{k}{2}(e + 3)\rceil$. $|P| \le \binom{n}{k}$ gives the hypothesis on $a_\#$. The case $P = \emptyset$ needs (H3) and is handled. S3621(1) and (2) say what is claimed.

**(A).** S2940 cuts $A_{Q,a}$ out of $A_Q$ by $\lambda_l - \lambda_{l_1} = a_l - a_{l_1}$, which are $|Q| - 1$ equations, affine by the setting of S2260. Activity gives non-emptiness, which also gives $A_S \ne \emptyset$ in S4350(3).

**Ranges.** $k = 1$ is outside S3920. $k = 2$: $T^\flat = a_\# + e_{\mathrm{cut}} + 4$, nothing changes. $M = 1$ forces $n = k$, a low point, and every bound reads $1 \le D_k(\cdot)$ or better. $H_{\mathrm{deep}} = \emptyset$: $m = 0$, all sums vanish. $H = \emptyset$ (possible when $n \le T_*$): $U \supseteq \Lambda_k$, and Lemma 0 takes its first branch. $L = \emptyset$ in S4351(3): the bound is $\binom{n}{k} \le 0$, so the hypothesis cannot occur, which is right, since S3621 at $E = \emptyset$ is contradictory. $t_2$ or $t_3 = -1$: the family is empty, since $A_Z \ne \emptyset$ is required.

**Constants.** $T^\flat(5, 0) = a_\# + 12$, $T^\flat(5, 2) = T_\#(4) = a_\# + 17$, $T_\#(6) = a_\# + 22$ at $k = 5$. $T^\flat(7, 0) = a_\# + 17$, $T^\flat(7, 2) = T_\#(4) = a_\# + 24$, $T_\#(6) = a_\# + 31$ at $k = 7$. Unsealed: $a_\# = 5$ from $n = 7$, $a_\# = 7$ from $n = 10$; $d \ge 41$ of S3625 is right.

**`uses`.** No correction needed. $|W_Q| = 2^{|Q| - 1}$ in S4351 comes from S2940, which enters through S4342. In S4354, "Clifford phase" must mean $\mu_4$-valued, as in S2240 and S2260; otherwise "as in S3920" fails. S0041 leaves it implicit.

**S3335, Hadamard example, entry by entry.** Rows at $(x_1, x_2) = 00, 10, 01, 11$ are $(1,1,1,1)$, $(1,-1,1,-1)$, $(1,1,-1,-1)$, $(1,-1,-1,1)$, sums $4, 0, 0, 0$. $\varpi^4 = -4$, so the value is $-\varpi^{4-e}$, of depth at most $e_{\mathrm{sh}}$ for $e \le e_{\mathrm{sh}} + 4$. S3688 applies for $n - 2 > T_*$. Each block has points off $\Lambda_k$, so all four rows occur, and the matrix is Hadamard. By rank $4$, $f = c$ is unique, of depth $e > e_{\mathrm{sh}} + 2$.

This does not refute sealed clause 1, which allows any rank-one pieces of depth at most $e_{\mathrm{sh}} + 2$. One piece on $\{x_1 = x_2 = 0\}$ does it here, as the note says. The report row "depth fails at Hadamard atoms" is shorthand. It should not be recorded as a counterexample.

**S3335, undefined terms.** Grep of `ledger/cards`: $\mathcal{D}_k$, $\mathcal{D}_5$, $\mathcal{D}_7$, "Dicke-hierarchy state", $k_{\mathrm{eff}}$ occur only in S3335-S3337, with no definition. Against the note's "no other card with a meaning":

- $\mathcal{R}_2^{\mathrm{hi}}, \mathcal{R}_3^{\mathrm{hi}}, \mathcal{R}_4^{\mathrm{hi}}$ are defined in S3331, which is in `uses` of S3335. That definition rests on undefined $\dim W_\bullet$ and on $\mathcal{F}_{234}$ of refuted S3330, and S3331 is `stated`.
- $\dim W_T$ and $H_l$ have a meaning in S3334 (joint radical hull, $d_T = n - \dim I_T$). S3334 is not in `uses`, and S3672 says these are not ledger objects.

So fault 1 is true of four terms and the placeholder, and false as written of two. The outcome does not change: the placeholder alone blocks a proof. S2683 is not only "not a solver": it is now `refuted`, successor S4122. Faults 2, 3, 5, 6 read correctly against the sealed text. The mapping sealed $e_{\mathrm{sh}}$ = $e_{\mathrm{cut}}$ of S3920 fits: sealed deep shells $e \ge e_{\mathrm{sh}} + 3$ are $H_{\mathrm{top}}$, and sealed $H_{\ge e_{\mathrm{sh}}+1}$ is $H_{\mathrm{deep}}$. S4350 does generalize route Theorem 5.1(4), and S4353 route Theorem 5.3, with Hadamard atoms costing more than the route says.

**S3337.** $(6,6,6,6)$, $(5,5,5,5)$ at $e_{\mathrm{sh}} = 2$ are depths $e_{\mathrm{sh}} + 4$, $e_{\mathrm{sh}} + 3$: the example above applies with the same caveat. Sealed Jump 2 does cite S3336 with $\Lambda_5^{\mathrm{eff}}$, and $\Lambda_5 \cap \Lambda_7 = \emptyset$. Sealed clause 2 has the on-layer hypothesis, so its true form is S4351(2) as well as S4353; the note's "is S4353 at $e_{\mathrm{sh}} = 0$" rests on fault 5.

Clause 3 reason, corrected. S3622 has numeric bounds only at $m \le 4$, true. But $\epsilon(Q,a)$ exists at every $m \ge 3$; S3623, S3624 (refereed) give a web at every $\mu_0 \ge 3$ with per-atom thresholds and residual $\mathrm{Ov}_{\mu_0+1}$, on the unshifted base; S2260(b) gives $\bar{e}_{\mathrm{acell}}(5) = 4$, $\bar{e}_{\mathrm{acell}}(6) = 6$. So a level 5, 6 web exists. What is missing is the shifted web, which stops at level 4, and depth $e_{\mathrm{sh}} + 2$ there. The note's $m = 4$ example from S4346 is an 8-cell; sealed clause 3 speaks of 6-cells. Neither point rescues the clause: it rests on `stated` S3332, and its "collapse" has no defined meaning.

## Flags

1. S4350-S4353 and S4354(2) rest on S4342, S4343, new P03 cards not refereed here. If either falls, these fall.
2. The S3337 row also names new cards S4345, S4346, S4355, not refereed here.
3. `P04-note.md`, section S3335, fault 1 and section S3337, "Clause 3", want the two corrections above before the text is quoted in History.
4. P04 flag 1 stands: S3339 uses S3335-S3337, so its edges need re-pointing when these are deprecated.
