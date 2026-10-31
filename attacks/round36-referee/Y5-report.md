# Y5 report: successors and re-pointing for S0143, S0155, S0165, S0173, S0162

Round 36, second step. Agent Y5. Date 2026-10-31. Id block S4210-S4219; used S4210-S4215. Plan: `attacks/round36-referee/plan-Y5.jsonl`, 27 lines. Cards: `attacks/round36-referee/cards-Y5/`. Proofs not in a route: `attacks/round36-referee/Y5-note.md`. Referees: N61, N62. Step 4 skipped, per the list.

## Table

| root | clause used | user | action | target | reason, at most 25 words |
|---|---|---|---|---|---|
| S0143 | - | - | refuted | S4210 | Tail of size at least 2 in (4), no $\ell$ there; chain excluded with its coefficients, $L\ge1$. S0208, S0203, S0204, S0141 leave `uses`. |
| S0143 | (1)-(3) | S0440 | re-point | S4210 | Item (5) names (1)-(3), unchanged. Its stabilizer-sum sentence is S0142(b). Pass 4 Correct, no status. |
| S0155 | - | - | refuted | S4211 | First sentence with $\max(0,f)$, $t\ne0$, domain explicit; polynomial and log clauses kept; S0043 replaced by S0302; S0357 not listed. |
| S0155 | log clause | S0359 | re-point | S4211 | $f=C\log_2m+C$, nonnegative. Stands in full. |
| S0155 | definition of (E$^\ast_f$) | S0382 | re-point, deprecated | S4211, S4215 | Its own (3) fails at $f(1)<0$: $A(1)=0$. Y5-note N1. One word fix; 0 users. See `doubt`. |
| S0165 | - | - | refuted | S4212 | Integral $t$, $j<e$ for shadows; top-carry identity added; labels (1), (2) kept; S0203 replaced by S0141; S0060 added. |
| S0165 | (2) | S0166 | re-point | S4212 | Props 3.2, 3.3 cite Prop 3.1(3) only. |
| S0165 | (2) | S0169 | re-point | S4212 | Rank of carries only. Pass 4 Correct, no status. |
| S0165 | (1) shadow, (2) | S0174 | re-point, stated | S4212 | See the S0162 row. |
| S0165 | integrality, top carry | S0175 | re-point | S4212 | Top-carry identity was not in S0165; it is sealed in S4212 for integral $t$. |
| S0165 | (1) at $j=1$ | S0176 | re-point | S4212 | $\varpi c_1=c_0+\sum_{J_1}g'_hs_h$ and integrality. $\bar c_0$ is the digit formula, S0163. |
| S0165 | (1), (2) | S0480 | re-point | S4212 | $t=\mathbf 1_{\Lambda_5}$ integral, levels below $e$. Both stand. Flag 1. |
| S0165 | none | S1645 | drop | - | Proof is invariance of sub-sums; S0165 only in Description and route remark; round 30 referee says so. |
| S0165 | none | S2125 | drop | - | Route 23 Thm 2.2 never invokes it; N64 records it. No status. `doubt`: list said re-point. |
| S0165 | none | S2130 | drop | - | Proof splits $\sum g_ls_l=\varpi^et$; carry defined in S0164; "of S0165" is a label. |
| S0165 | (2) | S2131 | re-point | S4212 | Clause 3 cites S0165(2); same label. |
| S0165 | (2) | S2182 | re-point | S4212 | Clause 2 cites S0165(2); same label. Flag 3. |
| S0165 | none | S2183 | drop | - | N68: listed, never invoked; "S0165(1)" there is a wrong label for independence. Pass 4 Gap stays in History. |
| S0165 | none | S2206 | drop | - | Route 27 Thm 3.3 uses S2125 and Smith form; no carry. |
| S0173 | - | - | refuted | S4213 | Levels and classes below $e^\ast$; $a_{\max}(E_W)$ defined in Statement; extraness of $J_0$ cited through S4214; S0053 out. |
| S0173 | (1), (2) below $e^\ast$ | S0174 | re-point, stated | S4213 | See the S0162 row. |
| S0162 | - | - | deprecated | S4214 | One-line change: $k=5$, $\epsilon<5\epsilon'$, $n$ large; cyclic submodule; lemma part unchanged. |
| S0162 | Consequently | S0174 | re-point, stated | S4214 | Needs the relation it does not seal, and off-$U$ rank-attainment (old Gap). S0480 is the full-cube form. |

Not acted on, since they are refuted or deprecated: S0156, S0157 (list S0155); S0168, S0171, S0172, S2506 (list S0165). S0173 lists S0165 and is refuted; S4213 uses S4212.

## What the successors keep

- S4210: (1), (2), (3) verbatim; (4) and "Consequently" as N61 says.
- S4211: all of S0155 at $f\ge0$; at any nondecreasing $f$ when $e^{\min}(t)>0$. Log clause for every sign of $C'$, as N61 checks through $\max(0,\cdot)$. Polynomial form written with $C>0$, $0\le\theta$, where $f$ is nondecreasing and nonnegative; $\theta<0$ with $C>0$ is decreasing, so outside the sealed first sentence anyway.
- S4212: N62's (a), (b), (c), plus the top-carry identity N62 gives. The stated range covers every user above.
- S4213: N62's clauses. Added $r\ge0$ and $e^\ast\ge1$. (2) now says which matrix "extra" refers to; that was only in the Description of S0173.
- S4214: N62's clauses.
- S4215: S0382 with $f\ge0$ in (3). The bound at general $f$ is $A(M)\le\max(0,f(M))$; not sealed, no user needs it.

Reduction fields of S4211 are copied from S0155: `assumes: [S0156]`, `concludes: [S0112, S0045]`. S0156 is refuted but is `kind: conjecture`, so `build.py` accepts it. Reduction fields do not affect effective status.

Lines checked by hand: JSON in each line; each `uses_remove` is in the card's current `uses`; all ids exist or are new in this block; no cycle (new cards point only down to rounds 24-27 and to each other: S4213 to S4212, S4214; S4215 to S4211).

## Real losses

None in use.

- S0174 drops to `stated`. It needs two things no card supplies as sealed (Y5-note N2). It has 0 users, and S0480 carries the full-cube content.
- S0382(3) loses only $f$ with a negative value. 0 users; S4215 is the drop-in.
- S0143 "Consequently" is narrowed to the chain with its coefficients. The reading of the piece family was never true (S0383). S0440 does not use it.

## Flags not chased

1. S0480(i): sealed with unrelated $\epsilon,\epsilon'$, as S0162 was. Its proof goes through route 10 Cor 10.6(1), so it needs $\epsilon<5\epsilon'$ and $n$ large; (iv), (v) lean on (i). Line carries a `doubt`.
2. S0175, last clause: $\rho_2(\mathbf 1_{\Lambda_5})-M=\Omega((n/\log n)^5)$ needs $\epsilon<3$; sealed text leaves $\epsilon$ free.
3. S2182: $\chi(\tilde c_j)=|\tilde W_j|$ is sealed for $j\le e$, while S4212(2) stops at $j<e$; $j=e$ follows from S0141. Carries are sealed in $\mathbb Z[i]^{2^n}$, while S0164 gives only $R$-integrality (odd denominators).
4. S0164: $t$ free in the Statement, integrality only in its Description. S4212 now states it; other cards citing S0164's Description (S2182) do not.
5. S0174's dichotomy is vacuous at the last nonempty level (round 28 route 05); if S0480 is repaired per flag 1, deprecating S0174 in its favour is cleaner than `stated`.
6. S0359 and the two "in particular" clauses of S4211 have refuted hypotheses at the listed $f$ (S0156, S0157, S0664): true, vacuous as universal laws. The live route is S0112 with S0111.
