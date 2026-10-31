# Referee N26

Batch N26: S3840, S3846, S3855. Round 36, 2026-10-30. Each verdict below was written before any referee file was opened. Proof pointers read: `attacks/round35-repair/W2-D-note.md` sections 0, 1, 3, 6; route 33 Theorems 2.2, 5.3; route 04 Lemma 4.1, Theorem 4.2. After the verdicts I read the table rows and matching lines of R08, R09 and R10 on the root cards: they agree, and nothing changed.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3840 | Minor | yes | (R), the $s_{\mathbb R}$ table and clauses 1-3 re-derived. One slip: $T_*$ misses sealed S0052's threshold; clause 3 rests on route 04 Theorem 4.2, which is S4060. |
| S3846 | Minor | yes | Pointwise formula and the absorb/jump partition re-derived, so $G=\mathbf 1_{\Lambda_k}$ off $E'$. Same single repair: the closure step is S4060, not sealed S0052. |
| S3855 | Correct | yes | Every clause follows from S2761(3), S2621(1) and the support bound; the two-piece bound with complex coefficients re-derived. Nothing rests on $\mathrm{Ref}_H$. |

## 2. Clauses that stand

Not needed: all three cards hold as sealed.

## 3. `uses` corrections

- **S3840.** Add S2952: the sealed text names S2952(1) as a source of $\tilde c_l$, and clauses 1, 2 invoke it on that branch; it is only in `related`. Add S4060: it is exactly the step of clause 3. No cycle on the chains traced (S2952 through S2941, S2943, S4060, S4122, S4163; S4060 to S0052, S0620). With S4060 added, S0620 is redundant here: its sealed text has no exception set, and the note cites it only for the threshold.
- **S3846.** Add S4060, for the same reason. S0052 is then reached through S4060. S2343 and S2952 need not be added: the case $m_0\le2$ is S3840(2).
- **S3855.** S2781 is named and then replaced: its clause 3 is sealed for $\mathbb Q(i)$, the setting here has $c_l\in\mathbb C$, and the repair is self-contained. Listed, not really invoked. S3854 is used for definitions only ($E_0$, $b^*$), not for its theorem.

## 4. Notes

**S3840.**
- (R). On $\Omega_{T,a}^\circ$ the deep set is $T$, so $\overline{\tau_{l_1}}t_{\mathrm{deep}}=\sum_lc_l\eta_l(-1)^{\tilde q_l}$, entrywise in $\varpi^{-e_{\mathrm{sh}}}R$. Take $\rho$ independent columns and rows, giving a nonsingular $M_0$; $d_\rho(M_0)M_0^{-1}$ is integral, so $\varpi^{e_{\mathrm{sh}}+s_{\mathbb R}(\rho)}z\in R^J$. Then $f_l=\bar\eta_lz_l$ works. Only present rows are used.
- Table, by hand. Normalize row 1: $M_0\sim(1)\oplus2B$ with $B$ a $0/1$ matrix of size $\rho-1$, so $d_\rho(M_0)=2d_{\rho-1}(B)$. Maximal determinants $1,1,2,3,5,9,32$ give $v_2(d_\rho)\le1,1,2,2,3,4,6$ for $\rho=2,\dots,8$. At $\rho=8$, value $6$ forces $|\det B|=32$, so $M_0$ is Hadamard and $d_8\mid8$, a contradiction; so $\le5$. This gives $2,2,4,4,6,8,10$, monotone.
- Clause 1: ultrametric, with $\bar e\ge2$ for $\tilde c_l$. Clause 2: the coefficient of $\tau_l(x)$ in $G(x)$ is $\widehat c_{l,T_0,a_0}$ plus the top term; every $S\subsetneq T_0$ has $|S|<\mu_0$, so its support is $A_{S,b}\ni x$.
- Clause 3: all pieces of $G$ lie above $T_*$ with valuation $\ge-e_*$; point pieces are low. Sealed S0052 asks $T\ge\log_2N+\frac k2(e+3)$, which $T_*$ can miss. Route 04 Theorem 4.2 asks only $T\ge a_N-1+\frac k2(e+3)$. Re-derived: each high term has valuation $\ge2(T+1-a)/k-2\ge e+1$. S4060 states this step.

**S3846.**
- Take $x\notin E'$. Then $m_0\le\mu_0$. For $m_0\le2$ it is S3840(2). For $m_0\ge3$ every correction at $x$ has $S\subseteq T_0$, $b=a_0|_S$, which gives the note's formula for high and low fibres alike. High and zero-residual fibres are exact.
- A non-zero-residual low fibre has a low $S$, so $x\in A_S\subseteq\bigcup\mathcal P_{|S|}$ with $|S|\le\mu_0-1$, or it is counted in $\mathcal J_{m_0}$. Either contradicts $x\notin E'$.
- The count uses subadditivity of $h$ and $h_F(k)=D_k(\dim F)$. Monotonicity of $d_j^*$ is never used.

**S3855.**
- $E_0\cap\Lambda_k=\{x_0\}$ and $x_0\notin A_{T'}$ since $x_0\in C_T^H$. S2621(1) at $T'$ gives the vanishing, and the support inclusion is its contrapositive.
- $|E_{T'}\cap U_{\le T_*}|\le|L|2^{\min(d_{T'},T_*)}$. S2620(3) and S2303(2) give $2^{d-b^*}$ for $|T'|\ge3$.
- $|T'|=2$: the zero set is one level of $\overline{\tau_1}\tau_2$. If $\lambda$ varies it lies in a hyperplane; otherwise it is a proper level of a quadratic, density $\le\frac34$. So $b^*=2$ holds for complex $c_l\ne0$.
- Test: $n=2$, $k=1$, $T_*=0$, pieces $\mathbb F_2^2,\{00,11\},\{00,11\}$, $T=\{1\}$, $x_0=10$, $T'=\{1,2\}$: $E_{T'}=\{11\}$, sum $1\ge\frac14$.

## 5. Flags outside the batch

- S2221(1): the prose proof of $v_2(d_8)\le5$ is an unproved "one checks"; the Hadamard argument in the S3840 note above proves $s_{\mathbb R}(8)\le10$ in two lines.
- S2343: the proof cites S2241(2) for common depth on a component; that clause is the mixed-layer cap. The ultrametric inequality on a 2-cell gives it directly.
- S3854: $r_{\lambda,\mathrm{rel}}(S,F)$ is not defined on the card; it is S2620 with $A=F$ and depends on a choice of basis. The bound holds for each choice.
- S3855's effective status is capped by S3854, though it needs only that card's definitions.
