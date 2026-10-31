# Referee Q12, group P06

Round 38. Referee independent of prover P06. Judged from the cards and `attacks/round38-prove/P06-note.md`; the prover's report was read only for the S3463 row.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4375 | Correct | yes | Value set, supports, $v(\kappa)\le1$ and rigidity of $\mu_4$ modulo $\varpi^3$ all check. Depth at least 5 forces $S_2=\varpi^j\xi S_1$. Sharp example recomputed: $\frac14(S_1-S_2)=gh$. |
| S4376 | Correct | yes | Hypothesis excludes alternative 2 of S3790; alternative 1 gives $2c'\in R^6$; S4375 applied to $(2c_{b_1},2c_{b_2})$ gives $\varpi^6c_{b_j}\in R$. Normalisation keeps $L_B$ and $\mu_4$ values. |
| S4377 | Correct | yes | $\phi_0,\phi_1\in\Sigma(V)$ with disjoint non-empty supports; $h=g_0\phi_0+g_1\phi_1$ integral forces $g_j\in R$. Checked at $M=2$, $e=0$. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3463 | Sealed tuple false at $m=3,5$; clause 3 at $M=6,7,8$ unproved; true core is S4371 | yes | Rechecked by hand: every rank-3 $\pm1$ matrix has $d_3=2$, and rank-5 has $v_\varpi(d_5)\le4$. Sealed values 4 and 6 are false. $M=6,7,8$ is S2107, still open. |

**Clauses of S3463 that stand:** clause 1 (with $\tau_l(0)=1$, so $\omega_l=1$; the sealed $D_a$ omits $\omega_l$); the real law in clause 2 (S2162(3), S4243(2)); clause 3 at $M\le5$ (S0425, S4241); the closure ceilings at $\mu_0\le7$ (S2260(b)). False: the tuple at $m=3,5$. Unproved: clause 3 at $M=6,7,8$; the ceiling 8 at $\mu_0=8$.

## `uses` corrections

None. S4375 and S4377 invoke only the conventions of S0100. S4376 invokes S0100, S2462(1), S3790, S4375, all listed.

## Notes

**S4375.** A difference of distinct elements of $\mu_4$ is $u_2(\zeta-1)$ with $\zeta\in\{i,-1,-i\}$, so it lies in $\varpi\mu_4$ or $\varpi^2\mu_4$. The negation of the conclusion is $n=\max(-v(\gamma_1),-v(\gamma_2))\ge5$. The swap is legal, as the hypothesis is symmetric. Then $v(\kappa)=v(\gamma_1)+n\ge0$, so $\kappa\in R$. The case $\kappa=0$ gives $S_2=0$, excluded. On $S_2(x)\ne0$: $v(S_2(x))\le2<5$ forces equal valuations of the two terms, so $S_1(x)\ne0$ and $j+v_1=v_2$, whence $j\le1$. On $S_1(x)\ne0$: $v(\kappa S_1(x))\le3<5$ forces $S_2(x)\ne0$. Then $u_2+\kappa_0u_1\equiv0$ modulo $\varpi^{5-v_2}$ with $5-v_2\ge3$, and two values of $u_2/u_1$ differing would have $v\le2$, a contradiction. So $S_2=\varpi^j\xi S_1$. Attacked with mixed valuations and with $\kappa\equiv\pm1$: no escape. No finiteness of $A$ is used. The case $A=\emptyset$ fails the hypothesis. Sharp example: $S_1=2h$, $S_2=2h-4gh$.

**S4376.** $\tau_l/\tau_{l'}$ constant on $F$ is the meaning of equal columns in the S2462 normalisation, so "exactly four distinct columns" depends neither on $x_a$ nor on the base phase; a change of base point only relabels rows and flips column signs, which keeps the Hadamard property. After normalising, $N$ has the row $z=0$ all ones and $\tau_1=1$ constant, which is the condition of the last sentence of S3790(2). Alternative 2 then gives four distinct columns Hadamard on exactly four rows, and the hypothesis excludes that on either reading of it ("on exactly four rows" or "on some four rows"). Alternative 1 has $\rho=4$, $|\det B|=8$, $2B^{-1}$ integral. $B$ nonsingular makes $I$ a set of representatives, so $|[6]\setminus I|=2$. The case $p_1=p_2$ is allowed. $S_1,S_2$ are independent because $b_1\ne b_2$ lie outside $I$. $t'|_F=t|_F$, so $c'_I=B^{-1}t|_Z$. $2t-2t'\in R^A$ and the $\tau_l$ stay $\mu_4$-valued, so S4375 applies with $\gamma=(2c_{b_1},2c_{b_2})$, and $v(2)=2$ gives $\varpi^6c_{b_j}\in R$. $e_B(V)$ is read as $\min\{e:\varpi^eL_V\subseteq L_B\}$, as in S2462(3). Multiplying by $\bar\tau_1$ is an automorphism of $R^A$ preserving stabilizer states supported in $A$.

**S4377.** $\phi_0=\frac12(\tau_a+\bar\zeta\tau_b)$, $\phi_1=\frac12(\tau_a-\bar\zeta\tau_b)$ lie in $V$, and each is a Clifford phase on the flat $H_j$, non-empty as $\mu$ is non-constant. $e\ge0$ is what makes $\varpi^et$ integral. $h(x)=g_j\phi_j(x)$ on $H_j$ with $\phi_j(x)$ a unit. So $\varpi^et=\sum_{l\ne a,b}\varpi^ec_l\tau_l+g_0\phi_0+g_1\phi_1\in L_S(V)$. At $M=2$ the sum is empty, $e=0$, $a_{\max}=0$, as it should be. S3786's hypothesis implies this one, as the Description says.

**S3463.** Sealed tuple at $m=1,\dots,8$: $0,2,4,4,6,6,8,10$. All $k\times k$ minors of a $\pm1$ matrix are divisible by $2^{k-1}$. For rank 3 on any shape: $3\times3$ minors lie in $\{0,\pm4\}$ (normalise, then $4$ times a $2\times2$ $\{0,1\}$ determinant), and $2\times2$ minors in $\{0,\pm2\}$, so $\Delta_3=4$, $\Delta_2=2$, $d_3=2$, $v_\varpi(d_3)=2\ne4$. For rank 5: $8\mid\Delta_4$, and $\Delta_5$ has $2$-part at most $32$ since Hadamard gives $|\det|\le5^{5/2}<64$, so $v_2(d_5)\le2$ and $v_\varpi(d_5)\le4\ne6$. This does not need S2100(ii), which agrees. The definition is the invariant factor (S2100, S2162). Reading $d_m$ as the determinantal divisor would match $m=3$ but give $8$ at $m=4$ (Hadamard), against the sealed $4$, so no reading rescues the tuple. Clause 3 at $M=6,7,8$ is S2107 for $\mu_4$ phases: S2107 and S2465 are `stated`, the pointer was withdrawn. Mapping to S4371: clauses 1, 2 (true tuple), 3, 4 each match a cited `refereed` card. The only user in `uses` is S3464, already `deprecated`, so `deprecated` with `superseded_by: S4371` taints nothing.

## Flags

- S4375 is a new card of this round, cited by S4376. Referee Q12 confirms it here; S4376 holds only with it.
- S4376 Description: "the first case of $\rho_{\max}\le4$ with a proof" overstates. S3793 (`refereed`) has no rank restriction and covers some families with $\rho_{\max}\le4$. Description only, nothing sealed.
- S4377 Description cites S4374(2), a new card outside `uses`. It is context only; the proof does not rest on it.
- S4371 is in Q11. My check of it here is the clause mapping only.
- S3463 superseded by S4371: the character sub-ray wording stays in S2162(2), S4243(2), and the ceilings in S2260(b), S4104. The sealed ceiling 8 at $\mu_0=8$ has no successor and stays unproved.
