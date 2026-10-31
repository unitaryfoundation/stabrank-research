# Referee Q20: batch P11 (S4420, S4421, S4422; roots S2364, S2544)

Round 38, 2026-10-31. Read by hand; nothing was run. The prover's report was read only at its rows for the two roots and its flags.

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4420 | Correct | yes | Clause 1 by S3807 or a point count; ordered subtraction keeps integrality, vanishing on cleared cells and the column form; Moebius of S2100 closes clause 3; every case of clause 4 checked against $s$, $s_{\mathbb R}$, $f(\mu)$. |
| S4421 | Correct | yes | S2243 at $T_1\ge k$; pair pieces lie on $A_P$; S3621(1) at $X=U^{\mathrm{pair}}\cup E$ with $a\ge\min(k,\lceil\log_2\lvert P\rvert\rceil)$; direct count if $\Lambda_k\subseteq X$. Clauses 2, 3 are arithmetic, rechecked. |
| S4422 | Correct | yes | S3620 on $W=F\cap W_y$: $T_*+1-k\ge\frac k2(e_{\mathrm{sh}}+5)$ by $a_N\ge k$, rays by $\tau^\sharp_A$. $G=\mathbf 1_S$ off $E'$ as in S4041's proof. Clauses 2 to 4 sum correctly; $T^\sharp_A=T_*$ claim checked. |

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S2364 | Clause 1 second bullet false in its ring; hypotheses undefined; true core S2242(2),(3), S2880 | yes | Example $c(1+(-1)^{x_1})$, $c=\varpi'^{-4}$, $H=\emptyset$ checked entry by entry: locus is all of $A_P$, half-flat has $2^{n-1}>N$ points. Conditional only on reading undefined hypotheses by their own sentence. |
| S2544 | $\delta_l(\cdot)$ undefined, hull capacity unproved, not refuted; true core S4421 | yes, one correction | $\delta_l(\cdot)$ and $C$ have no definition in the card or `uses`. $U_{\le T_*}$ does: S2243 to S2240, ambient (route 13 hedges). S4421 holds, with sealed thresholds as $T_a$. |

No clause of a batch card fails, so there is no "clauses that stand" list. Cards cited: S0041, S0100, S0710, S3797 are definitions; S0047, S2100, S2101, S2243, S2880, S3620, S3621, S3807, S4041, S4160 are `refereed`. No new card of this round is cited.

## `uses` corrections

- S4420, S4421: none.
- S4422: clause 2 takes its tree from S4043 (setting S3887), which is only in `related`. Add S4043 to `uses`; it is notation only, and `refereed`.

## Notes

**S4420.** Clause 1: $U$ is a complement of $\mathrm{dir}(F)\cap K_0$ in $\mathrm{dir}(F)$, so $\dim U=d\le\dim F$ and S3807 applies with $A=A_T$, $d_0=d$. At $d=0$ the sum is $<1$, so no term equals $1$, and the proper subflats cover less than $F$. A point of $W$ on $A_l$, $l\notin T$, would lie on $B_l$, excluded for both $S_{\mathrm{low}}$ and $S_{\mathrm{high}}$. So $W\subseteq\Omega_T$.

Clause 2: at $x'\in\Omega_T$ with the same pattern, $t(x')=\sum_{j\in T}c_j\tau_j(x')$, so $g_T(x)$ is a unit times $t(x')$. The pattern set fixes the rank.

Clause 3, the invariant. $T\not\subseteq U$ gives $\Omega_U\cap A_T=\emptyset$. $T\subseteq U$ keeps the column form. $T_{i+1}\not\subseteq T_e$ for $e\le i$ by size and distinctness. On type (i) cells, $r_m$ is integral in the column span, so $\varpi^{\epsilon_U}r_m\in\Lambda_U$ whichever way $d_\rho$ is read: $\epsilon_U$ bounds the torsion exponent. For $T'\subseteq T\in\mathcal I(B)$ one has $A_{T'}\ne\emptyset$, so the Moebius sum is defined, also where $\phi=0$. No independence of $B$ is used, and the card does not ask it.

Clause 4, by $\lvert T\rvert$, with $\mu\ge\lvert T\rvert+1$ (S2101):

- General phases: $\epsilon\le0,2,3,5$ for $\lvert T\rvert=1,2,3,4$, against $f\ge2,4,4,6$.
- Real phases: $s_{\mathbb R}\le2,2,4,4,6$ for $\lvert T\rvert=2,\dots,6$, against $f\ge4,4,6,6,6$.
- $\lvert T\rvert=5$, $\mu\ge9$: $s(5)\le11-3=8=f(9)$.

$\mu=1$: every cell is flat, $f=0$. $V\subseteq V^{\mathrm{cell}}$ since $T=\{l\}$ gives $s_l\in B^{\mathrm{cell}}$. I reran the $n=2$ check of the note: it is right.

**S4421.** $T_1\ge\lceil7k/2\rceil\ge k$ as $a\ge0$, so S2243 applies. Route 29, Theorem 2.4, confirms that the replaced pair pieces are supported on all of $A_P$: Cramer on atoms with $2\times2$ minors of valuation $\le2$, or one piece if the ratio is constant on the cell. So dropping by $\dim A_P$ is right. $x\notin X$ gives $x\notin\mathrm{Ov}_3(H)$, since $E\supseteq\mathrm{Ov}_3(H)\setminus U^{\mathrm{pair}}$.

Clause 2: $l+\binom h2$ with $l+h\le M$ is convex in $h$, with end values $M$ and $\binom M2$, so it is at most $\binom{M+1}2\le M^2$ ($M\ge1$ since $N\ge1$). Clause 3: $\binom{\lvert H\rvert}2D_2(T)\le\frac14\eta n^2$, and $n^2/4\le\frac34N$ iff $n\ge3$.

$T_1,T_2$ are integers by context (S3832 says so). Checked: $E=\emptyset$; $M=1$; $n\le T$ (all low, trivial); the all-character decomposition ($E=\mathbb F_2^n$, $h=D_k(n)\ge N$); $a_N<k$ ($n=2,k=2$; $n=3,4$, $k=3$: $T_a>n$). $D_3(14)=470$, $D_2(9)=46$.

**S4422.** Clause 1: pieces lie in $F$, and a nonempty $F_\alpha\cap W$ has dimension $\ge\dim F_\alpha-k$. For $x\in W\setminus E'$, $G(x)=\delta_{x,y}$, since $x\supseteq y$ has weight $k$ only at $y$. Depths: $\le e_{\mathrm{sh}}+2$ on shallow and replaced pieces, $\le e_{\mathrm{sh}}+A$ on rays. $G=\mathbf 1_S$ off $E'$ is the step of W3-B note section 1 and W2-A note section 11; I rederived it: the partition of pieces on $F$ into $L(F)$, shallow, full deep and proper deep is exhaustive, and off $\mathrm{Ov}_3$ the discrepancy of S2880(2) vanishes by S2240(2), S2242(1),(2) and normalization. $\rho=0$ is fine.

Claim on $T^\sharp_A$: $A\le\frac2ka_N$ gives $\frac k2(A-2)\le a_N-k$, an integer, and $\lceil\cdot\rceil$ is subadditive on all reals. Boundary: $k=2$, $a_N=7$, $e_{\mathrm{sh}}=0$: $T_*=11$; $A=7$ gives $\tau^\sharp_A-1=11$, $A=8$ gives $12$.

Clause 3: S2880(3), then $h_{\Delta^{\mathrm{in}}}(k)=\lvert\Delta^{\mathrm{in}}\rvert\le\lvert\Delta^{\mathrm{in}}_{\mathrm{rem}}\rvert+\sum_b\lvert F_b\cap\Lambda_k\rvert$, and $\lvert L\rvert\le M$. X2's Example E at $n=12$, $k=2$ obeys clause 1 with $\rho=4096$.

**S2364.** $v'(2)=4$ in $\mathbb Z[\zeta_8]$. The identity holds. Pieces: two on $\mathbb F_2^n$ at depth 4; $-u\mathbf 1_{\{x_1=0\}}$ and the points at depth 0. $U_{\le T_*}=\Lambda_k$ as $n-1>T_*$. $S_P\in\{u,0\}$, so the locus $\{v'(S_P)\ge-1\}$ is $A_P$. $2^{n-1}>\binom nk$ for all $n\ge3$. $k\le T_*\le n-2$ forces $k\le n-2$; $n=3$, $k=T_*=1$ is the smallest case. The proof's error is as the prover says.

The second example, over $\mathbb Z_{(2)}[i]$, checks too, but only with $e_{\mathrm{sh}}$ read on high pieces, as $H_{\mathrm{sh}}$ of S2240: its point pieces have depth 1. Hypotheses: trapping core, $Q_H$, $F_{\mathrm{sh}}$, H-surv, H-pair, $\widetilde G_H^{\mathrm{red}}$, $\widetilde M_H$ occur only on S2364 (grep). Correction: $d_{\max}$ does occur elsewhere (S2565, S3060, S3543, others), though in no card of S2364's `uses`, so the point stands. No card has S2364 in `uses`; the Grep hits on S2362 and S2363 are `related`.

**S2544.** S4102 has "any reals $\delta_l$", S2243 has no $\delta_l$; the argument form is only in refuted S2543 and route 13. Both readings lead to the unproved $N\le MD_k(T_*)+D_{k-1}(n)$ when $H_{\mathrm{deep}}=\emptyset$, as the note says. A further fault: the sealed identity $D_3(T_*)=\binom{T_*+3}3$ contradicts S0041, reached through S4102 ($T=1$: $2\ne4$). The rate is not affected. Users S2707 (deprecated) and S2826 (refuted) confirmed. The first History objection is indeed dissolved by S3621.

## Flags outside the batch

- S2243 says two pieces; route 29 Theorem 2.4 displays a third term $\tilde c_{P,0}$ that its proof never uses. Harmless: any such term is on $A_P$.
- S2880 carries clause 3 of S2364 and clause 2, but the lead of clause 1 is S2242(2),(3). The plan line adds only S2880 to `related`; add S2242.
- Route 13's $D_2(n)=1+\lfloor(n+2)^2/4\rfloor$ is not S0041's $D_2$. Any card copying its values needs a look.
- S4422's Description, "S2107 implies the rates of S2890 and Routes C, D of S3225", is not sealed and I did not judge it: it belongs to S2890's batch.
- Prover's flag 4 (S2880(3), S4117(3), S4093(2), S4104(3) at $a=k$) was not checked.
