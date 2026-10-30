# Round 35, wave 2, agent W2-K: report

Agent W2-K, 2026-10-30. Id block S3990-S4009, used S3990-S4007. Cards: `attacks/round35-repair/cards-W2-K/` (18 files). Proofs not in the route: `attacks/round35-repair/W2-K-note.md`. Nothing was run. Route: `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md`.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S3181 | Overclaimed | S3990, S3991 | deprecated, `superseded_by` S3990 | - | - | $M$ in place of $\chi(D^n_k)$; containment replaces $|F_{\mathrm{full}}^H(\mathcal{Q}')| \ge r+1$. Clause 1 is S3020(1), no new card. |
| S3182 | Wrong | S3992, S3993, S3994 | refuted, `superseded_by` S3994 | - | - | Regime III first term false (R18 example); dropped. Everything else kept, with $U$ arbitrary. |
| S3183 | Wrong | S3995, S3996 | refuted, `superseded_by` S3996 | - | - | Deep-web case of $r_{\mathrm{eff}} = 0$ false ($n = 30$ example); dropped. No deep successor. |
| S3184 | Overclaimed | S3997, S3998, S3999 | deprecated, `superseded_by` S3998 | - | - | $n_R > T_*$ added to clause 1. Construction made a definition. Clauses 2, 3 restated for subfamilies. |
| S3185 | Wrong | S4000, S4001, S4002, S4003 | refuted, `superseded_by` S4001 | - | - | Carded route Thm 6.1, a different text. $\langle 0_J|X^g|D\rangle = 0$, not $|0\rangle$. Clause 3 dichotomy false. |
| S3186 | Wrong | S4004, S4005 | refuted, `superseded_by` S4004 | - | - | Carded route Thm 7.1, a different text. Sealed branches false, cite S3180(5), S3183(3), which do not exist. |
| S3187 | Overclaimed | S4006, S4007 | deprecated, `superseded_by` S4007 | - | - | Carded route Thm 8.1(1),(2) with core-regularity and shadow term. "Terminates at $r \le R$" dropped: unproved. |
| S3188 | Wrong | none | refuted | - | - | Test 4 identity false; script has no log. No valid use, nothing to carry. |
| S3181, S3182 | - | - | - | S3184 | superseded (not re-pointed) | Deprecated itself; S3998, S3999 rest on S3993, not on S3181 or S3182. |
| S3181-S3184, S3186 | - | - | - | S3187 | superseded (not re-pointed) | Deprecated itself; S4006, S4007 rest on S3993, S3997, S3999. Route 8.1(1),(2) never used S3183, S3186. |
| S3182 | - | - | - | S3562 | (a) re-point S3182 to S3992 | Needs only clause 1 at $S = [n]$: meet identity and $R_k$ bound. S3992(4) defines the $R_k$ the card left undefined. |
| S3182 | - | - | - | S3563 | (a) re-point S3182 to S3992 | Item 1 audits clause 1 identities only. Stays `proved`. |

Effect on S3562, S3563 of other roots: S2981 is with recard-35 (S3761-S3763), S3164 with W2-J. Unchanged here.

## Wrong cards

**S3182** (R18). Clause 1, Regimes I, II and the other two terms of Regime III are proved. The term $\frac1\mu\sum_l|\Lambda_k^{(\ge1)}(W_l)|$ is false and has no proof. Successors: S3992 (clause 1), S3993 (partition, Regime I), S3994 (Regimes II, III). The families the root left undefined ($\mathcal{A}_{\mathrm{act}}$, $U_{\le T_*}$ in a bare family) are written out; $U$ is arbitrary.

**S3183** (R18). Clause 1 and the cases $g \equiv 0$, $r_{\mathrm{eff}} = r$ of clause 2 are proved. Successors: S3995, S3996. The last clause of the root ($O(d^k)$ when $\dim W_{T'} \le d$) is S2420(1), so it needs no card. S3996 has a slightly weaker hypothesis than the root, and needs no flat-closedness: a non-empty cell forces it.

**S3185** (R19). Three false items: the $|0\rangle$ identity, the multi-piece clause with $\ell = |L_{\mathrm{code}}|$, the clause 3 dichotomy. I checked route Thm 6.1 line by line, since R19 did not certify it. It holds except for: "unique" in 6.1(1), false on proper pieces and dropped; the displays $\chi(D^{s_0}_k) \ge \dots$, which are for $|I|$; the $\gamma$ set, which leaned on S2362(1). Successors: S4000 (engine), S4001 (6.1(1),(2a)), S4002 (6.1(2b)), S4003 (6.1(3)).

**S3186** (R19). Successors: S4004 (route 7.1(1)), S4005 (route 7.1(2)). Neither sealed branch survives as a statement. The one true sealed clause, the direct count of $|\Lambda_k^{(\ge1)}(W_l)|$, has no use and gets no card. S4004 is a statement about a sequence of moves; it supplies no moves.

**S3188** (R19). `refuted`, no successor. The sealed Test 4 identity is false, the script asserts its opposite at lines 328-329, Test 3 does not exist, and the recorded evidence is five quoted lines. Any card that cited it is refuted or had no valid use (see Dependents). If someone wants a computation card, the script must be run first; that is outside this agent's rules.

## Overclaimed or Gap cards

**S3181** (R18). Sealed text false as written ($M = 93 > 91 \ge \chi$ example). Corrected: S3990, S3991. Clause 1 is S3020(1) at $F = \mathcal{Q}$, rated Correct by R12, so `superseded_by` S3990 loses nothing. S3020 has $D_k(d)$ in its hypothesis and S3990 has $\binom{s_0}{k}$, which is why S3990 is a card at all.

A second fault R18 did not list: B1, B2 assert $|F_{\mathrm{full}}^H(\cdot)| \ge r+1$ on a cube that may have dimension $\le T_*$, where the class is undefined. It is the same slip as S3184. S3991 states containment instead.

**S3184** (R19). Sealed text false at $n_R \le T_*$. Corrected: S3997 (definition), S3998 (clause 1 with $n_R > T_*$), S3999 (clauses 2, 3). Domain of $s_1$ removed, since the root's constraint could not be met. S3999 is proved for every subfamily of $F_{\mathrm{prop}}^H(\mathcal{Q}_R)$, because $\mathrm{Ov}^{\mathrm{cone}}$ is not monotone in the family and S4007 needs the deep sub-web. The route overlooked this.

**S3187** (R19, "unknown"). Not refuted; the hypothesis may be vacuous. The route's Thm 8.1 is a different and weaker text. Successors: S4006 (8.1(1)), S4007 (8.1(2)). Corrections to the route: S2883(2) in place of S2884(3); $a_N$ for $a_2$; explicit $(1 - \frac{k-1}{n_R})^k$ for $1 - o(1)$; $n_R > T_*$ added, without which S3999 says nothing. Route 8.1(3) is not carded: its $O((\log n)^k)$ is off by $(\log\log n)^{k/2}$ at $r_{\mathrm{eff}} = O(\log^2 n)$, and no card uses it.

## Dependents

- **S3184**: invokes S3182(2) Regime I only, and S3181(2A) only for the exact vanishing, which is direct. S3993 covers it, and S3998, S3999 are its successors. Deprecated above, so nothing to re-point.
- **S3187**: route 8.1 invokes the partition and Regime I of S3182(2), and S3184(3). S3993, S3999(2) cover them. S3183, S3186 are not invoked in 8.1(1),(2). Deprecated above, so nothing to re-point.
- **S3562**: clause 1 cites S3182 only for the meet identity and $|\Lambda_k^{(\ge2)}(A_T)| \le R_k(A_T)$; route 16, Lemma 2.1 proves the rest itself. S3992(1),(4) at $S = [n]$ cover both. The sealed text names S3182: suggested History line, "S3182 here means S3182(1), now S3992".
- **S3563**: same. Item 1 audits only those identities; none touches the false Regime III term.

Outside my list, for the coordinator. S3304, S3481, S3483, S3485, S3546, S3550 use cards of this batch but are `refuted`, so nothing changes. S3540 (`uses` S3186, S3187, S3188) and S3549 (`uses` S3188) are `stated`. The review rates S3540 Unverifiable, with cited ranges on unrelated topics. Proposed action (b): drop those `uses` entries, or they will show tainted. succ-13-15 holds these cards; I did not edit their verdicts.

## Notes on what was lost

Real losses, as the brief asks:
- The bound $\frac1\mu\sum_l|\Lambda_k^{(\ge1)}(W_l)|$ on Regime III. It was the only Regime III term with $M$ summands; the rest have $\binom{M}{\mu}$ or active-cell counts. So the "elimination of $\binom{M}{3}$" holds for the cone and the shifted cone only.
- $r_{\mathrm{eff}} = 0$ on the deep web. No deep swap-dimension cap survives in S3996.
- Any unconditional claim of S3187. S4007 is conditional on three things nobody has: core-regularity at $\mathcal{Q}_R$, the rest bound including the shadow $h_{\Delta_3^{\mathrm{out}}}(k)$, and a bound on $R$.
- Uniform $\chi$-recurrences. All of S3990, S3991, S4001, S4002, S4004 bound the size of the given decomposition, which is $\chi$ only if it is optimal.

Points for the coordinator:
1. S4000 overlaps W2-A's holding of S2362. W2-A had no output when I finished. If its successor covers S4000's clauses in the same generality, replace S4000 by it. S4001, S4002 cite clause numbers.
2. S4002 cites no S2764, on purpose: S2764 `uses` S2362, so its status depends on W2-A. The count is in the card.
3. Cards cited in `uses` that are `proved`, not `refereed`: S3020 (R12 Correct), S2721 (R06 Correct), S2722, S2725 (R06 Minor, yes), S3180 (R18 Correct). All have passing rows, so S3990-S4007 stay effectively `proved`. All other `uses` are refereed or definitions.
4. The ids S4008, S4009 are unused.
5. Route file sections cited as `#thm-61`, `#thm-71`, `#thm-81` exist as anchors. Note sections are `#sec-1` to `#sec-7`.
