# Referee U09: line M04 (S4574, S4575, S4576, S4577)

Independent referee, round 40. Proof note: `attacks/round40-conditioning/M04-note.md`. I did not write these proofs.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4574 | Overclaimed | unknown; yes if terms are counted with multiplicity | Clause 1 and "no $(8,m,8)$ map, $m\le12$" verified. "At least 14 terms" follows only for $m+1$: repeated coordinates give fewer phases, and $(8,13,8)$ with a repeat is not excluded. |
| S4575 | Correct | yes | Hadamard gives $N=8$, $\lvert n_j\rvert\le3$. Twelve patterns recounted, each kill rechecked. $h=6$ also follows from $h=5$ by restriction. Last clause rests on new card S4572. |
| S4576 | Correct | yes | Gram entries, cubic and least root recomputed. All four $(\tau,b)$ solutions and the equal-$\beta$ branch rechecked. $\mathbb F_4^*$-invariance gives reality. |
| S4577 | Minor | yes, with $s=\prod_is_i$ | All $h$ rechecked; the largest values are $2.211$ at $h=10$ and the bound $2.216$ at $h=12$. Repair: $s$ means $\prod_is_i$, the number of phases only when coordinates are distinct and nonzero. |

## Clauses that stand

S4574: all of clause 1, and "There is no $(8,m,8)$ map with $m\le12$". The last sentence stands in this form: every $(8,m,k)$ map has $m+1\ge14$, with $m$ counting coordinates with multiplicity, and $m\ge14$ if $m=2k$.

## `uses` corrections

- S4574: none needed for the proof. S0039 is context only.
- S4575: none. S4572 is needed only for the last clause. The $h=6$ case of $(2,2,1^4)$ follows from the $h=5$ argument by restricting to a hyperplane, so the rank claim does not need S4572.
- S4576: add S0039, which defines Clifford phase. The proof uses that definition on $\mathbb F_4$-lines.
- S4577: S4572 is not needed, since S4570 gives $m\ge6$ at $h=6$. Of S4574 only the exclusion of $m=11$ is needed: $8/\log_212=2.23$, while $8/\log_213=2.16$.

## Notes

**S4574.** Lemma 5.1 rechecked: $\sum t=38$, $a\in\{8,9,10\}$, and each branch ($45<63$, $16$-point support, $31<63$, and the $(1,1)$ branch forcing $l\le1$ and $b=b'$). The count $\lvert\mathcal M\rvert=28$ is right. Existence rechecked: $w=1,2,3$ give zeros $3$, $1+2$, $3$, so $\lvert F\rvert=8$. The nine points are on the Hermitian curve, and $\mathcal M\setminus0$ is an elliptic quadric, as in the title.

Theorem 5.2 rechecked: $\beta$ odd; $m=11$ deficit $9$ is a single $9$; $m=12$ gives $\beta=1$; reduction mod 64, extension to $u=0$ by degree, $n_3\ge4$, $a=7$, $n_3=4$, $n=0$; $21>13$. All of this allows repeated coordinates.

The overclaim. Route 53 Lemma 2.2 gives the upper bound $E(h)\le m+1$. Note Corollary 1.2 turns it into "that is, $m+1$", and this fails when coordinates repeat. The $(6,11,8)$ map of clause 1 has 11 phases, not 12. Gadget tensor $\{1,(-1)^{x+y+xy}\}$ is an $(8,14,8)$ map, with coordinates $f'$ twice, $f_j$, $f_j+f'$. I checked $\lvert F\rvert=8$ and $\sum t=31$. It has 14 phases, not 15. So $m\ge13$ does not give 14 phases. Thirteen phases would come from an $(8,13,8)$ map with one repeat, pattern $(3,2,1^{11})$, or an $(8,14,8)$ map with two repeats, pattern $(2,2,2,1^{10})$, or heavier patterns at larger $N$. Theorem 5.2 excludes none of these. They are real decompositions with at most one negative coefficient after a base change, so there is no short repair. The title and Description ("cannot improve $E(8)\le14$") need the phase count.

Counterexample attempt: none found. Forms depending only on the support of $x\in\mathbb F_4^4$ reduce to constant-weight linear codes, hence $m=15$.

**S4575.** $6\times6$ determinant $32D$, $\lvert D\rvert\le6$; $5\times5$ cofactors $16C_j$, $\lvert C_j\rvert\le3$. $n$ primitive gives $N=\sum n_j$ an integer with $N\mid2D$, and $8\mid N$, so $\lvert D\rvert=4$, $N=8$, $n_j=\pm C_j$. Parity identity rechecked with base in and out of $O$. The list of ten signed patterns is complete by my own enumeration. Cases 1-10 recomputed one by one, including the parity tables in cases 5-9 and the kills (a), (b), (c). Positive patterns: $(5,5,4)$ fails since $124>120$. The $h=5$ argument for $(2,2,1^4)$ is right: $\sum u=7$, $u_i\le1$, $u_a=2$, then $1+\delta_0$ on $W_a$. Last clause: $(2,1^6)$ is the only partition.

**S4576.** Inner products rechecked by direct count on $z=0,1,2,3$: $\mathbb E\psi_i\phi_\lambda=-\frac18$. Determinant formula gives Hermitian rank 3 for $E_i+H_\lambda$. Symmetric block has trace $\frac{13}4$, second invariant $\frac{39}{16}$, determinant $\frac{27}{128}$. Cubic confirmed. Least root $\nu\approx0.7942$, so $0.0993$, and $7/0.0993=70.5$. Trace total is 7. The solutions $(\tau,b)$ give $\pm\phi_\lambda$ and $\pm(\phi_\lambda-2\delta_0)$, each checked with S4532. Odd weight on the pattern cube passes to $\mathbb F_2^6$ since each pattern has an odd number of points. The card speaks of the phases of S4532 and the note works with $\omega_6$ times them, $\omega_6=\psi_1$. This is a phase factor and changes nothing.

**S4577.** Mediant inequality fine. By $h$: at most 2 for $h\le5$ ($s\ge2,2,4,4,7$); $6/\log_27=2.137$; $h=8$: $2.101$; $h=10$: $k\ge16$, $m\ge22$, $s\ge23$, $2.2106$; $h=12$: $12/5.415=2.216$; odd $h\ge7$: below $2.05$. Decreasing for larger even $h$. Then $0.4h$ follows. Description numbers rechecked: $\max\lvert n_j\rvert\ge2^{0.1h}$, and the $A(p)$ exponents $2.137$, $2.101$, $2.05$, $2.01$, $2.008$, $1.98$.

Repair, written out: "Here $s:=\prod_is_i$. This is the number of phases when the $m_i$ coordinates of each factor are distinct and nonzero." The proof bounds this $s$ only. The factor $(2,4,4)$, four copies of the OR function, has $s_i=5$ and 2 phases. So the title and "any decomposition with $s\le2^{0.4h}$ must be outside the class" fail to cover maps with repeated coordinates. A zero coordinate does no harm, since it can be deleted. Repeats are the only issue.

## Flags outside the batch

- New cards taken as given: S4570 (I reread its proof; it holds), S4571 (one point checked against S4532, and the determinant formula), S4572 (only distinctness and the classification are used), S4573 ($A=B$ checked at $z=0,1,2,3$).
- M04-note Corollary 1.2: "that is, $m+1$" should be "at most $m+1$". Its bold sentence, "no constant-weight map at any $h$", has the same repeated-coordinate limit, as does item (1) of "What $E(h)\le2^{0.4h}$ would take".
- M04-note section 7: "$A(16)>376$" should read $A(16)>374.5$. Not sealed.
- S4572 Description, class B: quartic rechecked from the inner products ($p=r=-\frac18$), roots agree, $\lambda_{\min}\approx0.0993$.
