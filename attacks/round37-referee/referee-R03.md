# Referee R03, round 37

Batch: S3643, S3646, S3648, S3649, S3651. Proof pointer for all: `attacks/round35-repair/succ-0203-note.md`. Verdicts written from the Statement, `uses` and the note, before any card History or referee file of the batch. No script run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3643 | Correct | yes | Parameters match S3641 at $e_{\mathrm{sh}}=0$; budget $2M^3(8\log_2n)^7$ rechecked; $6+3\epsilon<7$; S4170(2) puts a rank-attaining decomposition over $\mathbb Q(i)$. |
| S3646 | Correct | yes | $T=a_N+17$ matches S3644 at $d_2=T$; $(M+\binom M2)D_5(T)\le2M^2(6\log_2n)^5$ rechecked; $4+2\epsilon<5$; S4170(2) gives $\mathbb Q(i)$. |
| S3648 | Correct | yes | Restriction to the subcube gives the layer of $\mathbb F_2^C$; other pieces stay Clifford or vanish; S3647 kills $\mathcal D(C)$. No hypothesis on coefficients or minimality is needed. |
| S3649 | Correct | yes | Both double counts rederived: $\mathcal C_\mu$ forces $0\in W_y$; $\mathcal S_\mu$ forces $0\notin W_y$ and gives an injection $y\mapsto(l,j,z)$. |
| S3651 | Minor | yes | Empty 3-subcells, pair-web value and pairing at depth $e_{\mathrm{sh}}+4$ all check directly. Slip: S2952, S2682 need $\varpi^3$-normalization, absent from S3640's setting; repaired below, $\mathcal D$ only grows. |

## 2. Clauses that stand

Not applicable: every card is Correct or Minor.

## 3. `uses` corrections

- S3643: nothing to change. The Description cites S0052 for rationality; the listed S4170(2) is the right citation.
- S3646: nothing to change. Same remark on the Description.
- S3648: nothing to change.
- S3649: nothing to change. S2560(2) is invoked for $C_0(W_y)\subseteq C_0(W_l)$.
- S3651: add S2342 (clause 1), for the normalization repair. S2343 is rightly absent. S2462 is named only for the local step, and its sealed hypotheses (independent phases on a whole flat) are not those of a punctured fibre; the step is the Smith bound checked below, so S2462 could go. The note's S2344 is rightly replaced by S2400 in `uses`.

## 4. Notes

### S3643

- Threshold: $T=a_N-1+\lceil\frac72\cdot7\rceil=a_N+24$, $d_3=T+3$, the parameters sealed in S3642.
- $|L|,M_d\le M$ and $D_7(T)\le D_7(d_3)\le(d_3+1)^7$. Since $d_3+1=a_N+28\le7\log_2n+29$, this is at most $(8\log_2n)^7$ once $\log_2n\ge29$. Also $M+\binom M3\le2M^3$ for $M\ge1$.
- So $\delta\binom n7\le2n^{6+3\epsilon}(8\log_2n)^7$, false for large $n$ depending only on $\delta,\epsilon$, not on the decomposition.
- From $\chi$ to S3642's hypothesis: stabilizer states are scalars times $\tau\mathbf 1_A$ with $\tau\in\mu_4$ of the S2260 form, and S4170(2) gives coefficients in $\mathbb Q(i)$, independence not even needed.
- I rechecked S3641's absorption: $\mathcal R_3\subseteq B$ by codimension $\le2$, and $\mathcal R_4\subseteq B\cup\mathcal J_4(d_3)$.

### S3646

- Threshold: $T=a_N-1+\lceil\frac52\cdot7\rceil=a_N+17$, $d_2=T$, the parameters sealed in S3645.
- $|L|,M_d\le M$, $M+\binom M2\le M^2$, and $T+1\le5\log_2n+19\le6\log_2n$ once $\log_2n\ge19$, so the budget is at most $2n^{4+2\epsilon}(6\log_2n)^5$.
- Rationality as in S3643. S3644's absorption rechecked: a fibre with a low pair lies in that pair flat.

### S3648

- $\mathbf 1_{\Lambda_k}$ on $\mathcal Q=\mathbb F_2^C\times\{0\}$ is the layer indicator of $\mathbb F_2^C$, non-zero as $|C|\ge k$, proportional to $D^{|C|}_k$.
- For $l\notin\mathcal D(C)$ the restriction is $c_l\tau_l|_{A_l\cap\mathcal Q}\mathbf 1_{A_l\cap\mathcal Q}$: a Clifford phase on a flat of $\mathbb F_2^C$, or $0$. For $l\in\mathcal D(C)$ it is $0$ by S3647.
- So at most $M-|\mathcal D(C)|$ stabilizer terms remain. Small test: $n=2$, $k=1$, $A=\{x_1=1\}$, $C=\{2\}$: the piece drops out, as claimed.

### S3649

- $T(y)\ne\emptyset$ as $\mu\ge1$, so $y\in W_y$ and $\mathrm{dir}(W_y)=\bigcap_{T(y)}\mathrm{dir}(W_l)$.
- $\mathcal C_\mu$: $y\in\mathrm{dir}(W_y)$ and $y\in W_y$ give $0\in W_y$, so each $l\in T(y)$ has $0\in W_l$ and $\mathrm{supp}(y)\subseteq C_0(W_l)$. Double count pairs $(y,l)$.
- $\mathcal S_\mu$: $y=e_j+z$, $z\in\mathrm{dir}(W_y)$, so $e_j\in W_y$. If $0\in W_y$ then $j\in C_0(W_y)$, a contradiction. So some $l\in T(y)$ has $0\notin W_l$, with $j\in S_1(W_l)$, $\mathrm{supp}(z)\subseteq C_0(W_l)$, $|z|=k-1$. The triple $(l,j,z)$ determines $y$.
- Test: $m=k=2$, $W_1=\mathbb F_2^2$, $W_2=e_1+\langle e_2\rangle$, $y=(1,1)$: $W_y=W_2$, $y\in\mathcal S_2$, right side $1$. The Description's corollaries also check.

### S3651

- Repair (normalization). Absorb $\omega_l$ of S2342(1) into $\kappa_l$: $H_{\mathrm{deep}},\Omega^\circ_{S,a},A_{S,a},\mathcal R_m$ do not change. If $l\equiv_{\mathrm{sh}}l'$ before normalizing, then $c_l/c_{l'}\in1+\varpi^3R$, so $\omega_l=\omega_{l'}$, and the relation and each $\tau_{l'}=-\tau_l$ survive. So $\mathcal D$ can only grow, and the normalized theorem gives the unnormalized reading.
- 3-subcells, checked by hand. (A): $e_1\ge e_{\mathrm{sh}}+4$. $\{l_i,l_3,l_4\}$ has one leader, against S2400. On $\{l_1,l_2,l_j\}$, multiplying by $\varpi^{e_1}$ gives $\tau_1+\tau_2\in\varpi^3R$, so $\tau_2=-\tau_1$, so $c_j\tau_j\in\varpi^{-e_{\mathrm{sh}}}R$, impossible. (B): three leaders. So no $(S,b)\in\mathcal H_3$ has $S\subset Q$, since $\Omega_S^\circ$ is the exact cell.
- Pair web, by hand. (A): $\tau_2=-\tau_1$ as above, so $(c_1-c_2)\tau_1$ is shallow, and $c_3\tau_3+c_4\tau_4$ is shallow. If $e_3\ge e_{\mathrm{sh}}+3$ then likewise $\tau_4=-\tau_3$, $l_3\equiv_{\mathrm{sh}}l_4$; otherwise $\tilde c=c$ there. Either way $\sum_Q\tilde c_l\tau_l=\sum_Qc_l\tau_l$. (B) is immediate.
- Identity off $E$: at $x\in\mathcal R_4\cap\mathcal D$ only $(T_0,a_0)$ could act, and it is not in $\mathcal H_4$. Fibres of $\mathcal D$ with $\dim A_{Q,a}>T$ go through the usual telescoping, which never uses the value of $\tilde c_l$.
- Step 1: on a fibre the system has a $\pm1$ matrix of rank $\rho\le4$ with a solution; its last invariant has valuation $\le4$, so $f\in\varpi^{-(e_{\mathrm{sh}}+4)}R$.
- Pairing: S4170(3), $a=a_N$, $e=e_{\mathrm{sh}}+4$, flats of dimension $>T$, and $T=a_N-1+\lceil\frac k2(e+3)\rceil$. $\Lambda_k\cap E\subseteq\mathrm{cl}_k(E)$ is trivial.
- The Description's extension to S3641, S3644 also holds: their sets $E$ contain the set above after removing $\mathcal D$.

## 5. Flags outside the batch

- S3643, S3646 Descriptions and note section 0 cite S0052 for rationality; S0052 was found Wrong in round 36. The citation should read S4170(2).
- S3651 Description and note section 3 cite refuted S2344; the clauses used are true and are S2400(1),(2).
- Any other card importing $\equiv_{\mathrm{sh}}$ or a hypothesis $\tau_{l'}=-\tau_l$ into the unnormalized setting of S3640 needs the same normalization remark.
