# Referee Q11 (round 38, batch Q11, group P06)

Judged from the cards and `attacks/round38-prove/P06-note.md`. Every step below was recomputed by hand. No scripts were run.

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4370 | Correct | yes | (1): $\tilde z$ gives top exponent at least 4, Williamson gives exponent sum at most 9, row lattices pass this to $N$. (2): independence on $K$ gives $2^{\epsilon_0}c'\in R^8$, then S3403(1),(2); valuations check. |
| S4371 | Correct | yes | (1) is $\ell_l\equiv a_l$ on $F_a$. (2) is S2100(ii), S2162(1), S4243(1). (3), (4) are S0425, S2162(3), S4243(2), S4241, rechecked at each $M\le8$ including $M=1,2,3$. |
| S4372 | Correct | yes | Smith form on $K$ gives $\varpi^4c'\in R^M$; $\gamma w_0=c_a(e_a-e_b)$ is S3794's $t'$; relabelling gives S3795's hypotheses exactly; $S\vert_K=0$ since $x_0=0$. |
| S4373 | Correct | yes | Ratio shift law gives $\xi_l^2=1$. Mixed signs: (H) of S3787 with $s=2$, classes of size at most 5. All $+$: $\pi^*$ maps onto $L_V$ and into $L_S(V)$; $u\in K$ keeps ranks. |
| S4374 | Correct | yes | Expansion over pairs $(S,G)$ with $S\cup V(G)=[k]$ recomputed, $k=1,2,3$ by hand; involution numbers are even for $s\ge2$. Clause 2 recomputed with $\varpi\eta=-2$ and tested on $(1,(-1)^x,i^x)$. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3406 | Clause 2 false, since $\mathbf 1_Kt'\notin V$ on an explicit family; clauses 1, 3 true, now S4370 | yes | Every entry checks: $\rho_0=\rho_1=7$, independence, $t=\tau_1$, $c'=c$, $\mathbf 1_{s=0}\notin V$. The clause's premise holds there too: $\varepsilon(A_7)\le4$. Literal text fails. |
| S2904 | Clause 3 false at rank 5; clause 2 undefined lattice, false lift; core S2902, S3794, S3795, S4372 | yes, qualified | Family checks and breaks the literal text, but $F_0$ contains an $H_4$ block, the case route Lemma 3.1 excepts and the card dropped. Clause 2 claim confirmed. S2902 carries N14's Gap. |

## Notes

**S4370(1).** $N\tilde z=-2\sum p_lz_l\equiv0$ mod 16 on $P_z$; $\tilde z$ is primitive, so $a_j\ge4$ at a coordinate $j$ where $W\tilde z$ is odd. $|\det N'|=2^6|D|$ after sign normalisation, $0<|D|\le9$. $\mathbb Z_{(2)}^7/\mathrm{Row}(N)$ is a quotient of $\mathbb Z_{(2)}^7/\mathrm{Row}(N')$, so $a_j\le a_j'$ termwise. Sum $\ge0+5+4=9$ forces all values. No gap.

**S4370(2).** $\alpha$ as in S3403; both cited clauses reproved: $t'(0)=t(0)$ since $S(0)=0$, and $\tau_l(x_a+y)-\tau_l(x_a+y')\in2R$ on a fibre. $2\epsilon_0-1+m\le6$ and $2\epsilon_0-2+m'\le6$ are the two thresholds. $\alpha$ varies with $t$ but the valuations of $S$ do not, so $e_B(V)\le6$ is uniform.

**S4371.** $N^{\mathbb R}_{F_a}$ here is $((-1)^{q_l(x)})$, which differs from S2462's matrix by column signs; harmless. $m=6$ value is attained: $z=(1,1,1,1,2)$, six rows of $P_z$ modulo 4 give $|D|=4$, exponents $(0,1,1,1,1,3)$. $M=2$ in clause 4 uses the sentence "$a_{\max}\le2\log_2\dim V$" of S0425.

**S4372.** Range: $M=2$ gives $\epsilon_0=0$, allowed. If $l_*$ is $b$ or lies in the $-$ pair, swap names; the coefficient vector keeps its sign. Hypothesis not vacuous: the S3406 family has $w_0=e_7-e_8$, $\epsilon_0=2$.

**S4373.** Direct check of the mixed case: $t(x+u)=t_+(x)-t_-(x)$, so $2t_\pm\in R^A$, then S0425 or S4241 on each class. Fibres: $\pi(F_a)=F_a\cap A'$, since $x+u\in F_a$; rows of $N_{F_a}$ are those of $N_{\pi(F_a)}$ doubled. Hypothesis needs $d\ge3$ to be non-empty, fine.

**S4374.** Ranges: $e=1$ gives only $|I|$ even; $z=0$ gives $I=\emptyset$; $x_1=0$ and $x_1=x_2$ agree on both sides at $k=2,3$. Every residue class of $R/\varpi^2$ has the form in clause 2, so that hypothesis only names $I'$. Worked test: $z=(-i,-1,1+i)$, $I'=\{1,3\}$, $q_1\oplus q_2=x_1=\ell_1\oplus\ell_3$.

**S3406.** $\chi_l\equiv\chi_8$ mod 2 gives $\sum_xa_x\chi_l(x)\equiv0$ mod 2 for $a$ orthogonal to the missing character, so $4c_l\in R$ and $\varepsilon(A_7)\le4$. So the failure is the projection $\mathbf 1_K$, not the exponent. Clause 1 needs an odd entry of $z$: S2901 has $z_2=1$.

**S2904, clause 3.** $r_1,\dots,r_5$ recomputed from the eight values of $y$ (multiplicities 3, 1, 2, 1, 1). $w_0$, minor $\pm32$, $D_5=32$ via $m_l=\pm32(w_0)_l$, exponents $(0,1,1,1,2)$, $\rho_1=5$, independence all check. $\Lambda_a,\overline\Lambda_a$ are as in S4163, so $2\overline\Lambda_0\not\subseteq\Lambda_0$. $H_4$-fibre in S2464(2), S3790(2) means rank 4, so the literal sub-claim fails.

Qualification. Rows $r_1,r_2,r_4,r_5$ on columns $1,3,5,6$ are $(++++),(++--),(+-+-),(+--+)$, a Hadamard block. Route 31 Lemma 3.1 excepts an "$H_4$-extended block (at $\rho_a=5$)", and Theorem 3.2(2) reads "no fibre contains an $H_4$-block". So the example shows a dropped exception, not a false route lemma. That form looks true at rank 5: if $|\det A|=32$ with an all-ones row $r$, then $Y=4A^{-1}$ has entries in $\{0,\pm1,\pm2\}$, mod-2 rank 1, and $\mathbf 1^TY=4e_r^T$, so some row is even. Without an entry $\pm2$ that row is zero, absurd. So a $4\times4$ minor is $\pm16$.

**S2904, clause 2 and rest.** $L_{\rm char}$ is defined on real patterns only (route 25, $\mathcal C(Q)$; S2162, S4243; S2902 uses it only at $r_L=0$). Its $\mu_4$ use is S2900(3), which is `refuted`: $\frac12(1+i^x(-1)^y)$ at $(1,0)$ is $\varpi/2$. No counterexample to clause 2 is given, so it is unproved, not false. The last sentence of clause 3 rests on S2460, S2461, S2466, all `refuted`. Status `deprecated`, as planned, fits; `refuted` would not.

## `uses` corrections

None needed. S4371 cites S2462, S4070 for comparison only; harmless. S4370(1) cites Williamson as literature. Every cited card is `refereed`, and S0100 is a definition. No proof cites a new card; only S4371's Description names S4373, S4376.

## Independence

Read returns whole files, so the Histories of S2904, S3406 and the cited cards were on screen, and the prover's report was read whole. Plan lines 1-3 were read to see the proposed status. I grepped `attacks/round35-repair/referee-X3.md` for S2904 after my check of it was done; it agrees that the sub-claim is proved at rank at most 4 only.

## Flags

- S4372's Description and the plan note for S2904 say clause 3 "fails at rank 5". They should say the sealed wording fails through the dropped $H_4$-extended exception.
- "True core" overstates clause 1: S2902 carries N14's Gap in Case C. S4372 does not use it.
- `superseded_by: S4372` is partial: $\epsilon_0=3$ and all of clause 3 have no successor. Users S3024, S3400, S3404, S3405, S3564, S3565 still need the prover's re-pointing.
- Not checked, unsealed: S4374's Description on $V_4$ of S0940, and S4371's Description on S2260(b) ceilings and S3463 (not in this list).
