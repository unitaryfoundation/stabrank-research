# Round 35 successor report: routes 10, 11, 12 (agent succ-10-12)

Id block S3750-S3759, used S3750-S3752. Cards in `attacks/round35-repair/cards-succ-10-12/`. Proofs and counterexamples E1-E4 in `attacks/round35-repair/succ-10-12-note.md`.

## Report table

| root | successor id(s) | root verdict | dependent | action | reason, at most 30 words |
|---|---|---|---|---|---|
| S3441 | none; `superseded_by` S2360 | refuted | none | - | Right $C_m$ is S2360(3). Recurrence dominated by S2360(2), exponent by S3442. |
| S3461 | S3750; `superseded_by` S3750 | refuted | S3462 | (c) refute; `superseded_by` S2940 | Parity claim false at $\delta=1$ (E1); last clause of 3 false (E2); clause 2 proved only for $\mu_0\le6$. |
| S3461 | as above | refuted | S3464 | (d) deprecate; `superseded_by` S2942 | Restates S2942(3), S3105, S3106; sources Overclaimed; re-pointing gives no proof; already `stated`. |
| S3480 | none; `superseded_by` S2560 | refuted | none | - | True clauses: S2560, S2720, S2722, S2564 proof. Coset Parseval true but unused. |
| S3481 | none; `superseded_by` S2821 | refuted | none | - | True clauses: S2820, S2821, S2824. "Moreover" dropped. |
| S3482 | S3751, S3752; `superseded_by` S3751 | refuted | none | - | S3140, S3141 are Wrong elsewhere, so their true clauses get cards. Steiner clause: S3142. |
| S3483 | none; `superseded_by` S2761 | refuted | none | - | True clauses: S2761, S2960, S2764. Pauli expectation and $E_{\ker}$ pruning dropped. |
| S3484 | none; `superseded_by` S3244 | refuted | none | - | True clauses: S3244, S2840, S2842, S3120-S3124 clauses on $C_T^H$. |
| S3485 | none; `superseded_by` S2722 | refuted | none | - | Parts 1, 3 are S2722(1), S2740(1). Part 4: S3041. Part 2 unproved. |

No root is `deprecated`: each has a false clause. Dependents of S3441, S3480-S3485: none in the ledger.

## Roots

### S3441

`refuted`, stays. No successor. `superseded_by` S2360.
- Clause 1: the right constant is $C_m$ of S2360(3) (R-verdict Minor, yes). S3441's $\sum_j2^{-j/2}/\sqrt j$ is a different number, and $C_1^2=1/2$ against S2360's $C_1=1$.
- The conditional $2^{t_*}$ form (route Thm 2.1) gets no card. Its constant is not an improvement: S2360(2), with its hypothesis on all $Q_g$ instead of a flag, has factor $2-2^{1-m}$, and $C_m^2\ge2-2^{1-m}$ for all $m$, with equality at $m=1$. The flag's gain, fewer branches, does not enter an extent recursion. I did not re-derive the route's healing step at $t_*>0$.
- Clause 2: any repair gives exponent constant $4\sqrt{2\log_2(1+\sqrt2)}\approx6.38$ under a hypothesis. S3442 has $4\sqrt2\approx5.66$ unconditionally. No use. No card uses S3441.

### S3461

`refuted`, stays. Successor S3750, `superseded_by` S3750.
- Clause 1: S2342(2)-(3), S2343 (refereed).
- Clause 2 has three false items, two beyond the review; counterexamples E1, E3 in `succ-10-12-note.md`. (a) $\delta=2$ atom: the truth is $\tau_{l_2}=+\tau_{l_1}$ (S2401 Regime B, S2682(1)). (b) "$\tilde\lambda_{l_2}\oplus\tilde\lambda_{l_1}=0$ on both atoms" fails at $\delta=1$ (S2681(1); the card's own split-twin atom has ratio $\pm i$). (c) "$\delta\in\{1,2\}$ on every active deep 3-cell" needs the co-lock of S2402(2), S2682(2); E3 has $\delta=3$.
- The phase classification alone is S2401. The coefficient lock lived only on S3081(3), and S3081 is Wrong as sealed (R14), so S3750 carries it.
- Clause 3: S3085 (R14 Minor, yes), S3086 (R15 Minor, yes). The "6-step gain cycle" and "$2M/3$" have no proof; dropped.

### S3480

`refuted`, stays. No successor. `superseded_by` S2560.
- Clause 1: S2560(1). Notation clash: S3480's $C_0$ is the fixed-zero set, S2560's is the free cone. The identical-generator-column quotient is elementary and unused.
- Clause 2: S2720(2) (R06 Correct) is the carded coset law. S2720's $G_{\mathrm{sym}}$ is the subgroup $\ker\pi_A\le\mathrm{dir}(A)$; S3480's is a different space containing $A$. "$B_\alpha\in V^\perp$" is false for odd classes. The split $M_k=\sum_j\binom rjM_{k-j}(A_{\mathrm{rest}})$ is S2722(1).
- Clause 3: the Poisson identity is the first line of the proof of S2564(2) (route 14). The coset Parseval identity is true (Plancherel, rechecked), but nothing uses it, so no card. Rigidity "iff" false; S2566 is unrelated to it.
- Clause 4: the first sentence is garbled. The rest is elementary and true, unused. S2721(1) classifies $w_{\min}$.

### S3481

`refuted`, stays. No successor. `superseded_by` S2821.
- Clause 1: immediate from $A^{(k)}\subseteq A$, S2820.
- Clause 2: S2820(2), S2821(1). The "Moreover" cites S3187, which is another theorem; the source is S3140(3), whose second bullet fails (R17, and E4). Hull classes inside or disjoint from the free cone: S2821(1). Dropped.
- Clause 3: S2821(2), for the block-parity quotient. S2825 is a Kraft card, so the citation was wrong too.
- Clause 4: S2824(1).

### S3482

`refuted`, stays. Successors S3751, S3752, `superseded_by` S3751.
- Clause 1: S3751 (S3140(1)-(2)). The "Moreover" is false (review).
- Clause 2: S3142(1) (R17 Minor, yes), cross-layer at $r-2$, not $r-1$.
- Clause 3: S3752 (S3141(1) and the two true outer bounds). $k=3$ triple system: S3242 (Minor, yes).
- Successors are needed because S3140 and S3141 are Wrong on other clauses (R17), which would taint S3142 and leave these laws on refuted cards.

### S3483

`refuted`, stays. No successor. `superseded_by` S2761.
- Clause 1: S2761(2)-(3) (refereed).
- Clause 2: bullet 1's "strict drop iff $\gamma_t$ in the column span" is false as well (three independent columns, $\gamma_t$ their sum: nothing merges). The refinement law is S2960 (R10 Minor, yes). Bullet 2: the projection identity is S2761(2); the degree bound is plain restriction, unused; S3185, which it cites, is Wrong (R19).
- Clause 3: true on $E_{\mathrm{pair}}^{(0)}$, a one-line consequence of S2761(2). S3143, S3144 are Wrong on their cutoffs (R17), not on this.
- Clause 4: S2764 (refereed). The expectation claim is false for $n>k+1$. Dropped.

### S3484

`refuted`, stays. No successor. `superseded_by` S3244 (Correct, yes).
- Clause 1: S2840(1), S2842(2).
- Clause 2: S3244(1). S3120(1) too (R16: (1), (2) correct, card Overclaimed on its deep branch).
- Clause 3: S3121(2)-(3), S3120(2), S3123(2), S2844(1). The sealed citations are off by one. R16: S3121, S3123 hold on the $C_T^H$ branch.
- Clause 4: S3124(1) (R16: (1), (3) correct), Erdos-Rado.

### S3485

`refuted`, stays. No successor. `superseded_by` S2722.
- Clause 1: S2722(1) (R06 Minor, yes) applied to $A_T$ on $[n]\setminus T$: the three regimes are $\Lambda_k^{(0)},\Lambda_k^{(1)},\Lambda_k^{(\ge2)}$ with the same counts.
- Clause 2: "collapses to a single full-support product state" has no proof. Dropped. Cascade cards: S3181, S3184 (Overclaimed), S3182 (Wrong).
- Clause 3: S2740(1) (refereed) applied to the subcube on $\mathrm{supp}(u)$. The exponents agree: $\binom{m-1}2$ and $-(m-2)$.
- Clause 4: S3041(1)-(2) (R13 Minor, yes). The sealed pairing identity lacks a factor $\Delta(0)$. Corrected form is one line and unused. S3187 is miscited.

## Dependents

### S3462

Action (c), refute. `superseded_by` S2940 (R08 Correct, yes). This overturns the review's Minor. The manuscript (Thm 4.1) has the right $b_\delta$; the error is in the card's rewording.
- Clause 1: "since $\tilde\lambda_{l_2}\oplus\tilde\lambda_{l_1}=0$ on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$" is false at $\delta=1$: E1 is an exact canonical decomposition with $e=(4,4,3)$ on which it equals 1. The rest of clause 1 is S2940(1)-(2), S3000.
- Clause 2: S2942, proved for $\mu_0\le6$ only (R08 Overclaimed).
- Clause 3: S2952 (R09 Minor, yes) for the upgrade. The last sentence is false: E2 has $l_1\equiv_{\mathrm{sh}}l_2$, $e=(5,5,3)$ and a non-empty 3-cell. This is S2953(2), R09 Wrong, with S2953's gap hypothesis dropped as well.
- The step invoking S3461 is the parity claim, so no re-pointing rescues it.

### S3464

Action (d), deprecate. `superseded_by` S2942. Status already `stated`, tainted by S3461, and it also rests on S3463 (`stated`).
- It restates S2942(3) (clause 1), S3220 (the $D_k(T_*)$ scale) and S3105, S3106 (clause 2). Its clause 2 "iff" is arithmetic on $M^{\mu_0}$, not a theorem on ranks.
- Re-pointing S3461, S3462 to S3750, S2940 would not give a proof: sources S3101 (R15), S3105, S3106 (R16) are Overclaimed, S3104 has a Gap, and S2942 stops at $\mu_0=6$. The $k=9$ bullet drops the hypothesis of S3105(3) (review).
- If a fixed-$k$ hierarchy is wanted later, write it fresh from S2942(3) at $\mu_0\le6$.

## Re-pointing for the coordinator

- S3085, S3086: replace S3081, S3084, S3080 by S3750, S2342 (R14, R15). Both then escape the taint of S3081.
- S3083: clause 1 needs only S3750. It stays Wrong on clause 2.
- Other users of S3081 (S3082, S3084, S3087-S3093, S3320, S3321, S3327, S3357, S3545, S3564): check per card; S3750 has no $\eta$ table, so anything using S3081(2)'s formulas needs route 40 Thm 2.1 instead.
- S3142: replace S3140, S3141 by S3751, S3752. It then stands (R17 Minor, yes).
- S3144, S3145, S3146, S3542: same replacement where they use only those clauses. S3144, S3145 are Wrong on their own account.

## Referee cross-checks

Files read 2026-10-30: R01-R20 as they stood, including the late tables of R16, R19.

| target | used for | state |
|---|---|---|
| S2360 | S3441 | proved; R Minor, yes |
| S2342, S2343, S2401, S2681, S2682 | S3461, S3750 | refereed |
| S3085, S3086 | S3461 clause 3 | R14, R15 Minor, yes; needs re-point |
| S2560, S2564 | S3480 | refereed |
| S2720, S2721 | S3480 | R06 Correct, yes |
| S2722 | S3480, S3485 | R06 Minor, yes |
| S2820, S2821, S2824 | S3481, S3751, S3752 | refereed |
| S3142, S3242 | S3482 | R17, R Minor, yes; S3142 needs re-point |
| S2761, S2764 | S3483 | refereed |
| S2960 | S3483 | R10 Minor, yes |
| S2840, S2842, S2844 | S3484 | refereed |
| S3244 | S3484 | Correct, yes |
| S3120, S3121, S3123, S3124 | S3484 | R16: Overclaimed or Minor "no"; named clauses hold on $C_T^H$ |
| S2740 | S3485 | refereed |
| S3041 | S3485 | R13 Minor, yes |
| S2940 | S3462 | R08 Correct, yes |
| S2942 | S3464 | R08 Overclaimed, $\mu_0\le6$ proved |

Avoided as pointers: S3081, S3082, S3083, S3140, S3141, S3143, S3144, S3182, S3183, S3185, S2953, S2723 (Wrong), S3187, S3184 (Overclaimed).

New for the referees: E4 in the note refutes S3140(3) second bullet in a second way, past R17's note that the singleton split is true.

Process note: one `mkdir -p` for `cards-succ-10-12/` went beyond the read-only Bash rule. It touched nothing else. No script, build or git command was run.
