# Referee Q13 (group P07)

Date 2026-10-31. Proof note `attacks/round38-prove/P07-note.md`. The prover's report was read only for the S3400 row and the flags. Cited cards rechecked clause by clause: S0100 (definition), S2462, S3401, S3402, S3403, S3788, S3789, S3791, all `refereed` or definitions. Nothing here rests on a new card outside the batch.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S3404 | Minor | yes | Clauses 1-3 follow from S3401(3),(4), S3403. Clause 4 is vacuous: S3789 excludes the profile. Six of the nine listed profiles are empty, so "realisable" is a false label on a hypothesis. |
| S3405 | Minor | yes | Lemmas 4.1, 4.2, 4.3 and all clauses check. Two slips: printed $R\subset\varpi^6R$ means $\varpi^5\alpha\in R\Rightarrow\varpi^6\alpha\in R$, and $A_6$ in clause 2 must have rows taken on $K$. |
| S4380 | Minor | yes | All 116 multisets re-enumerated, every disposition redone, 14 survivors rank 6, every $|Q_w|$ recounted. Only slip: S3401(2) is sealed for submatrices of $N^{\mathbb R}_{F_0}$; its proof covers any sign matrix. |
| S4381 | Correct | yes | Twelve exclusions (ten by density, two by S3789) and nine realisations rechecked entry by entry, with every parity column and rank. $21-12=9$. |
| S4382 | Minor | yes | Lemma 4.1 ($k\le3$) holds: adjugate formula, forest and tree minors, both cases. Then $v_2\det=5+v_2(k)$ with exponents $\ge1$ after the first. Same S3401 scope slip as S4380. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3400 | Orbit count false; six of 15 "realisable" fail; Class I closure rests on stated S2904(2); profile list and clause 2 true | yes | $(2,2,-1,-1,-1,-1,0)$, $(2,-2,1,1,-1,-1,0)$ are inequivalent in one profile, so at least 22 orbits. Six non-realisations checked. S2904 is `stated`. Clause 2 is true, inside S4381. |

## Notes

**All clauses stand on all five cards**, so there is no "clauses that stand" list.

**S4380.** Enumeration: six odd entries from $\{1,3,5\}$ with one even in $\{2,4\}$ gives $28+28$ multisets, four odd with even part $222,224,244,444$ gives $15$ each, total 116. I listed these six groups and found each string in exactly one list of the note: 14 survivors, 11 (F3), 18 (F1), 29 mod 3, 12 mod 5, 15 by row count, 12 + 5 by rows. Rechecked: every $\sum a_l^2>114$ and every $a_i+a_j>L/2$; each mod 3 and mod 5 forced relation (including $1235555$: $v_1+2v_2+3v_3=0$ is exact because the only multiple of 5 in $\pm1\pm2\pm3$ is 0); the 15 row counts as subset sums; the 12 solved row sets with kernel vectors; the 5 six-row cases with their relations. Rank 6 and $|Q_w|$ of all 14 survivors solved by hand; $|Q_w|$ doubling from S3788 is right. (F2): flipping $v_j$ alone changes $a_iv_i+a_jv_j$ by 2 mod 4, so $v_iv_j$ is constant. Cauchy-Binet: $7^6/1024=114.9$.

Repair of the one slip (also S4382, S3405 clause 1): S3401 reads "$M_0$ a submatrix of $N^{\mathbb R}_{F_0}$", but here $M_0$ is any six rows of $Q_w$. Row negation makes the first column ones; $32\mid\det$, Williamson $|\det|\le160$ and Cramer never use quadraticity, so S3401(1),(2) hold for every $6\times7$ sign matrix of rank 6.

**S4381.** Section 1 redone profile by profile: row lists, every indicator formula on every row, every kernel vector, every affine independence. $(1,1,1,1,2,2,4)$: $(1+u)(1+v)=D$ pointwise, so $uv=1+u+v+D$ has degree $\le2$ as a function. $(1,1,1,2,2,3,4)$ and $(1,1,2,2,2,3,3)$: three non-empty classes would need density $\frac34$ inside density $\frac12$, and two leave a six-row set with one relation. Section 2: all five 8-row tables written out, every bit column even, every kernel computed; $(0,1^6)$ is a 6-cycle with alternating kernel; padding adds exactly the new columns to the rank. Rows of $N$ lie in $Q_w$ up to global sign, the note's stated convention, since $q_1\equiv0$ is not assumed.

**S4382.** With $w=(0;\mathbf1_I-\mathbf1_J)$ the rows are $\mathbf1$ or $x_e$ up to negation (10 classes, matching $|Q_w|=20$ at $M=7$ with the free column). $\det M_{0,-l}=\pm\lambda\,(u\cdot z)$ checked from $\mathrm{adj}\,U=\lambda w'u^T$. (ii): rows of $\{\mathbf 1\}\cup T$ have left kernel $(-1;u^T)$, so $|\mathrm{minor}(T)||u^T_e|=16$ with $16\mid\mathrm{minor}(T)$. A set of five independent edges is acyclic since a cycle gives an alternating relation, so (i), (ii) cover every deleted-row case. If $\max|w_l|=1$, parity forces weight 2, 4 or 6, so the hypothesis leaves 6.

**S3404.** $L^1$ values $8,10,10,10,12,12,12,14,14$ correct; the case $(1,1,1,1,2,2,2)$ of S3401(3) I rederived: rows are a spanning tree of $K_{4,3}$, and the matrix determinant lemma gives $|\det|=32$ on weight-1 columns, 64 on weight-2. Clause 4 vacuous is a valid proof of an implication with empty hypothesis. Its printed identity $\varpi^6t=\varpi^4(2t')+\varpi^5(8\alpha)\psi$ is false as an identity (a unit on the first term, a factor $\varpi$ on the second), which does no harm for the same reason. Repair of the label: read "realisable" as the name of the list; $(0,1^5,3)$, $(0,1,1,1,2,2,3)$, $(1^4,2,2,4)$, $(1^4,2,3,3)$, $(1^3,2,2,3,4)$, $(1,1,2,2,2,3,3)$ have no family.

**S3405.** Repair of clause 2: "Whenever $\mathrm{snf}_2(A_6)=(0,1,1,1,1,1)$" means for $Q_0$ a set of rows of $N^{\mathbb R}_{F_0}$. For a rank-6 subset not taken on $K$ the condition says nothing about $t$, and that reading would assert the open $\epsilon_0=2$ case. The parenthesis ($\epsilon_0=1$) forces the first reading. Then a rectangular Smith form gives $2c'\in R^7$. Clause 3 needs no such reading, since clause 1 gives $4c'\in R^7$ from rows on $K$, which exist as $\rho_0=6$. Clause 1, more than six rows: exponents sum to at most $5+v_2(k)$ with five of them $\ge1$. Lemma 4.3 checked: $\dim E/K\le1$ via $\ell_1=0$; the eight rows and $D=u'+v'+u'v'$; each level set meets $K$ by a kernel vector; equal densities give flats by (D) on $E$; $T_1=\varepsilon g$ on $L_{00}$. $(1^6,2)$: (A) with active column 1 gives $x\in K$, so $m\le5$. Unit bookkeeping $\varpi^5(\varpi8\alpha)\psi$ is right in the note.

**`uses` corrections.** The note's proofs need these, otherwise both cards stay effective `stated`.
- S3404: remove S0425, S2904, S3400, S3402 (S3402 enters only through S3403); add S0100, S3789.
- S3405: remove S0425, S2904, S3400, S3402, S3404; add S0100, S3401, S3791.
- S4380, S4381, S4382: as listed. Lemma 4.1 lives in section 4 and is reached by S3405 and S4382 only through the note, so S3405 may instead use S4382.

## Flags outside the batch

- S3401 still lists S3400 in `uses`. Its proof never uses the table (seconding the prover). If S3400 is deprecated the edge must go, or S3401, S4380, S4382, S3404, S3405 all taint. Do not re-point it to S4380: that makes a cycle.
- S3401 clause 3 says "14 of the 15 Class II profiles", stale after S4381.
- S3400 Class I closure has no successor: weight 2 and 4 remain open at $\epsilon(A_6)=6$. S4382 makes no claim that exponent 3 occurs.
- Route 08 Table 1 column "Realisable" is wrong on six rows and should not be cited.
- New card S4383 is named in S4381's `related` and Description only; no proof here uses it, and I did not referee it.
- S3406 ($M=8$) may repeat the realisability language; not read.
