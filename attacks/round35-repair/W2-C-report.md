# W2-C report (round 35, wave 2)

Id block S3820-S3839. Used S3820-S3822, S3825-S3834: 13 cards in `attacks/round35-repair/cards-W2-C/`, all `status: proved`. Proofs not in a route: `attacks/round35-repair/W2-C-note.md`.

**Skip two files.** `S3823-*.md` and `S3824-*.md` in `cards-W2-C/` are withdrawn stubs, not cards, and have no frontmatter. Their identities turned out to be S2700(1),(2), found after writing. Agents may not delete files, so please delete these two. Ids S3823, S3824 stay unused.

## Report table

| card | verdict | successor id(s) or none | action on the card | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|---|
| S2602 | Wrong | S3820 | refuted, `superseded_by` S3820 | S2784 | (b) drop entry | Route 25 names it once, beside S2344(3), for the profile; the gap-1 lock is proved directly. S2344 is already in `uses`. |
| S2602 | same | same | same | S2922 | (b) drop entry | Route 32 never cites S2602. Proof is S2240(1) and the normalization (R07). |
| S2602 | same | same | same | S2923 | (b) drop entry | Computation on S2922, not on S2602. Stays Overclaimed with its History note; no successor. |
| S2706 | Wrong | S3821, S3822 | refuted, `superseded_by` S3822 | none | - | No card uses it. Chain to $\frac1{16}$ false; sum bound $\frac14-\lvert L\rvert2^{T_*-\dim Q}$ proved with no layer term. |
| S2723 | Wrong | S3825, S3826, S3827, S3828; identities are S2700 | refuted, `superseded_by` S3825 | S2726 | (a) re-point to S2700, S3828, S3829 | S2726 is itself deprecated; its successors S3829-S3831 carry what it took from S2723. |
| S2723 | same | same | same | S2728 | (a) re-point to S2700, S3825, S3826, S3828 | Script tests the identities and each end of the chain. No successor; middle link false, History note stays. |
| S2723 | same | same | same | S3242 | (b) drop entry | Step (3) is S2605 with $m_0=0$, already in `uses`. The route's "S2723(1)" is a mis-citation for the case $0\notin A$. |
| S2723 | same | same | same | S3480 | none | Already refuted on its own (succ-10-12). |
| S2707 | Gap | S3832, S3833 | deprecated, `superseded_by` S3832 | none | - | No card uses it. Threshold now $\lceil\log_2\binom nk\rceil$, inequality carded for the first time. Clause 2 is S2702(2), last line. |
| S2708 | Gap | S3834 | deprecated, `superseded_by` S3834 | S3145 | none | S3145 refuted by W2-I. Its "Consequently" plugs into S3834 once $h_{E_{\mathrm{off}}}(3)$ is added. |
| S2726 | Overclaimed | S3829, S3830, S3831; last sentence of clause 2 is S3828 | deprecated, `superseded_by` S3829 | S3044 | none | Refuted by W2-F; route 38 names S2726 only in its introduction. No wave-2 card uses S2726. |
| S2726 | same | same | same | S3182 | none | Refuted by W2-K; route 45 names S2726 only in its introduction. |

Order for the coordinator: drop or re-point the S2602 and S2723 edges of S2784 (refereed), S2922, S3242 before refuting, or they taint.

`superseded_by` takes one id; the other successors carry the root in `related`.

## Wrong cards

**S2602** (R07). Clause 1 is false: $\Delta=1$ forces $\zeta_{12}\in\{\pm i\zeta_0\}$, the complement of the sealed set. S3820 states all three gaps for general units, with a new short proof in the note, since the route's $\Delta=1$ bullet is the slip.
- No card for the rest: unit sums mod $\varpi$ and even top multiplicity are S2400(1), S2344(1); the profile is S2401(1).
- S3820 is not a duplicate of S2401: clause 2 holds at $e=e_{\mathrm{sh}}+3$, where S2401(3) gives only two atoms.

**S2706** (R05). Second bullets of clauses 1, 2 fail. I rechecked R05's counterexample: $k=3$, $n=9$, $T_*=6$, $|L|=1$, $s_0=9$, middle term $-\frac5{128}$, while the sum is $\frac12$. Both rules hold on any subflat, so one successor each and not four:
- S3821: subflat of $A_l$, carries the first bullets, which were true as sealed.
- S3822: subflat of $A_{12}$, right side $\ge\frac18$ under the sealed dimension hypothesis.

Nobody uses S2706, but these have proofs and S2724(2) only covers $Q_0(A_l)$.

**S2723** (R06). Clause 1 has a false index, and the second link of the chain in clause 3 is false. Split:
- Identities of clauses 1, 2: S2700(1),(2), no new card. $N_2^{\mathrm{odd}}=P_b$ of S2700.
- S3825: $p=0$ and the identity at $s_1=0$, with the tail at $w_{\min}\ge3$.
- S3826: first link. S3827: code-dimension bound.
- S3828: the outer cap $\frac38s_{\max}\binom n2$, for every flat with $0\notin A$. New proof in the note, from R06's sketch. The route's proof is invalid, and I checked the last algebra step. It covers $s_1\ge1$, which S2726(2) needs and the route never treated.

The phrase "completely independent of $s_0(A)$ and $d_{\mathrm{pair}}(A)$" is dropped as loose.

## Overclaimed or Gap cards

**S2707** (R05, Gap). Deprecate. A one-line change fixes it: use $a_N=\lceil\log_2\binom nk\rceil$. S3832 is the inequality of route 14 Theorem 5.1, at general $k$, which sealed S2565 does not contain.
- The proof in the note reduces the exception set to sealed S0052: write $\mathbf 1_{\Lambda_k}-W$ as point pieces, whose coefficients S0052 leaves free. So it does not rest on "S0052 verbatim with an exception set".
- The result is stated with Hilbert $h$ and needs a cover in $\mathbb F_2^n$. The term $D_{k-1}(n)$ is not needed.
- S3833 is the $k=3$ forcing. Its substantive output is $h_{E_{\mathrm{ov}}}(3)\ge\frac34\binom n3$.

**S2708** (R05, Gap). Deprecate. S3834 keeps the cover on $\Lambda_3$ and adds one term, $h_{E_{\mathrm{off}}}(3)$, to the hypothesis, where $E_{\mathrm{off}}$ is the off-layer part of the uncovered 3-overlap. If $E\subseteq\Lambda_3$ the term vanishes and the sealed sum remains. Whether that term can be controlled is open. So S3834 is true, but this is a real loss in strength against what S2708 appeared to say.

**S2726** (R06, Overclaimed). Deprecate; holds as sealed: unknown.
- Clause 1 is true: S3829, with empty intersections excluded and the restricted form added.
- Clause 2 display is true: S3830. Its last sentence is S3828.
- Clause 3: S3831, **which differs from R06's repair**. See below.

**S3831 against R06's repair.** R06 proposed $k\ge3$, $n>2k$, a rank-attaining decomposition, and $h_{\mathrm{Ov}_3\setminus U}(k)=|Y|$ from S2345. I did not adopt the last item. S2345's proof passes from S0052 to "$W_k\subseteq U\cup E$", while S0047 and S0052 give only closure, so what is proved is $N\le h_{U\cup E}(k)$ with Hilbert $h$. R05, R11 and R16 all reject bounding this by in-layer counts. Clause 1 bounds only $|Y|$. So S3831:
- adds $h_{E_{\mathrm{off}}}(k)$ to the hypothesis;
- uses refereed S2880(3), which holds at $k\ge2$, $n\ge k$, so no range restriction is needed;
- states a decomposition, and needs it rank-attaining for the bound on $\chi$;
- concludes $\Omega_{k,\delta}((n/\log n)^k)$, not $n^k/(\log n)^{\lfloor k/2\rfloor}$. The root's slice constant is not supported by closure.

This is a real loss: S2726(3) as read before is not recovered.

## Dependents

- **S2784** (refereed). Route 25 section 5 cites "S2344(3) (and S2602)" in its introduction, for the profile. Theorem 5.1(2) cites S2344(3) only and derives the gap locks itself. The first sentence of S2344(3) suffices.
- **S2922** (R07 Correct). Grep confirms route 32 does not mention S2602. If the edge stays, a correct card taints.
- **S2923** (R07 Overclaimed). Same. No successor, by rule 4 of the brief.
- **S3242** (R20 Minor, yes). Route 48 Prop 2.1(3) cites "S2723(1) (and S2605)", but the flat has $0\notin A^{(3)}$. The display is S2605 with $m_0=0$, so S2723 is not needed, and S2605 is already in `uses` (R07 Correct).
- **S2728** (R06 Overclaimed). Lines 242-244 of the script compare $|A\cap\Lambda_3|$ with each end of the chain, never the ends with each other. Those two comparisons are S3826, S3828. The chain as sealed stays false; History note only.
- **S2726**. See above.

## Notes

1. **S2344(3), refereed, has a false "Furthermore" at gaps 1, 2.** It says $\tau_{l_2}/\tau_{l_1}\in\{\pm1\}$ at gap 1 and $=-1$ at gap 2. At normalized units, $1+\zeta+\varpi^\delta\zeta_{13}\in\varpi^3R$ gives $\pm i$ at gap 1 and $+1$ at gap 2. This contradicts refereed S2401(3),(4) and S2922(2), S2784(2). I did not check its users beyond S2784, which needs only the first sentence. Outside my batch.
2. **S2345(1) and S2346, refereed, have the closure-to-containment step** (see above), plus a slice $D_k$ for low pieces. Same finding as W2-I note 1. S3831 and S3834 avoid it: S3831 goes through S2880(3), S3834 through S2705(1) read with Hilbert $h$, as R05 reads it. The exponent $\lfloor k/2\rfloor$ in S2346 is not supported by closure.
3. **S2244, refereed, has the threshold R05 found in S2707:** $a_N\le\lceil\log_2(M+\binom M2)\rceil$ can lie below the S0052 threshold when $M$ is small. Outside my batch; not checked further.
4. Status of proof pointers: S3820, S3821, S3822, S3828, S3831, S3832, S3834 point at the note. S3825, S3826, S3827, S3829, S3830, S3833 point at route files, with any route slips named in their Descriptions.
5. W2-I (S3145) asked for a repaired S2708: that is S3834, with the extra term. W2-E's S2802 is unrelated to these cards.
6. No script was run, nothing in `ledger/` was touched, and no private directory was opened. One limit: S3834, S3831 rest on S2705(1), S2880(3) as carded; I did not re-referee those two.
7. The final `SubagentHandback` call was refused by the harness ("Only the auto-mode classifier can allow SubagentHandback: the session is not in auto mode"), as it was for W2-I. The harness then kept asking for the call, and every retry was refused with the same error (four refusals when this line was written). I used no other channel. This file is the delivered report, and the table above is the message that could not be sent.
