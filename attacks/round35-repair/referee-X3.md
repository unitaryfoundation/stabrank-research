# Referee X3 (round 35): S2904, S2905, S2906, S3224

Read, not run. Hand checks only. Proof file: `attacks/round31-argon/31-single-flat-l1-m7-m8-s2108.md` (route 31), with `47-referee-round31-wave1-wave2-key-chains.md` (referee 47).

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2904 | Gap | unknown | (2) at $\varepsilon(A_{M-1})\ge6$ rests on S2900(3), false as sealed; the $\varpi^4$ claim at $M=8$ would force $a_{\max}\le4$ on real $M=7$, in no card. (3) has no proof. |
| S2905 | Wrong | no | Last sentence of (2): $K\le(2^k-1)2^{-(r-1)}$ fails for two independent hyperplanes at $d=6$ ($K=1$). (1) has no source, and its $k=1$ case is false as $\epsilon_T(V)$ (example E). |
| S2906 | Wrong | no | (2) parenthesis: $|H|>M2^{d_*}$ gives $\chi\le M<|H|2^{-d_*}$, the opposite of the claimed bound ($n=4$, $k=2$). (1) at $\mu_0=8$ and the display at $\mu_0=7,8$ are unproved. |
| S3224 | Wrong | no | (2), branch $k=1$: example E has $\mu=8$, $|T|=7$, $\epsilon_T(V)=8>6$. (1) rests on S2465, S2904(2),(3). (3): $e_{\mathbb R}\le2\mu_0-2$ has no source. |

## Example E (refutes S3224(2) branch $k=1$, and S2108 at $\mu=8$)

On $A=\mathbb F_2^3\ni(y_1,y_2,y_3)$ put $\tau_0=1$ and $\tau_g=(-1)^{g}$ for
$a_1=y_1+y_1y_3+y_2y_3$, $a_2=y_1y_3+y_2y_3$, $b_1=y_1+y_3+y_1y_3+y_2y_3$, $b_2=y_1+y_2+y_1y_2+y_2y_3$, $c_1=y_1+y_2+y_3+y_1y_3+y_2y_3$, $c_2=y_2+y_3+y_1y_3+y_2y_3$.
$B$ is these seven phases plus $\delta_{111}$. Then:

1. Every $x\ne111$ has $T(x)=T$ (the seven phases), $x=111$ has multiplicity 8: $\mu=8$, $\Omega_T=A\setminus\{111\}\subsetneq A_T$, one puncture, $|T|=7$.
2. Patterns $(a_1,a_2,b_1,b_2,c_1,c_2)$ at $000,001,010,011,100,101,110$ are $000000,001011,000111,110011,101110,011110,101101$. Each non-zero row has weighted sum 8 against $z=(1,1,2,2,3,3)$. The $6\times6$ block $P$ has $|\det P|=8$ (row-reduced by hand), so $N_T$ is invertible with 2-adic Smith form $(1,2,2,2,2,2,16)$.
3. Direct evaluation at all 8 points: $\frac1{16}(4+\tau_{a_1}+\tau_{a_2}+2\tau_{b_1}+2\tau_{b_2}+3\tau_{c_1}+3\tau_{c_2})=\delta_{000}+\frac12\delta_{111}$.
4. $B$ is a basis of $\mathbb Q(i)^8$, so $L_V=R^8\ni\delta_{000}$. By invertibility the coefficient of $\tau_{a_1}$ on $\Omega_T$ is $\frac1{16}$, so $\epsilon_T(V)=8$.
5. $a_{\max}(V_T)\le6$ by S2162(3). So every hypothesis of S3224(2), branch $k=1$, $\mu_0=8$, holds, and $\epsilon_T(V)\le6$ fails.

Why cheap: every even-weight Boolean function on $\mathbb F_2^3$ has degree at most 2, so the point $111$ carries a pattern $(1,0,0,0,1,0)\notin P_z$ that repairs parity and is then punctured. E is consistent with S2485(2): $\Phi$ is not affine, the set has 7 patterns.

E′: $A=\mathbb F_2^3\times\mathbb F_2^3$, phases pulled back, punctures $\{111\}\times\mathbb F_2^3$ and a point of $\{001\}\times\mathbb F_2^3$. Then $\mu=8$, $k=2$, $\dim A-k=4$, $K<1$, no full-rank unpunctured flat, $\epsilon_T(V)=8$. So "including all $k\in\{2,3\}$" in S3224(2) fails too.

S1908 is not touched: $r(V,V^{\rm cell})=0$ on E, since $V$ is everything.

## Per-card notes

### S2904

- W2-A's claims confirmed. Weight-4 proof: $S$ can have $\min v=3$ (value $2+2i$), which the stated dichotomy skips; "$\frac14S\in S(V)$" is the false step of S2465 Subcase 2c (R02). S3795 repairs it when $\varpi^4c'\in R^M$; Lemma 9.1 of W2-A-note checked line by line, correct.
- The gap is wider than W2-A says. The step needs rays on $K$ to lift to $A$, by S2900(3). S2900(3) is false as sealed: $M=2$, $A=\mathbb F_2^2$, $\tau_1=1$, $\tau_2=i^x(-1)^y$, $K=\{x=0\}$, $v=(\frac12,\frac12)$ has $v_1\tilde\tau_1+v_2\tilde\tau_2=\mathbf 1_{\{0\}}$ on $K$, but $\frac12(\tau_1+\tau_2)(1,0)=\frac{1+i}2\notin R$. The route's own proof adds "when $F'$ is an atom of $u$ on $A$", which S2904 does not assume. So $M=7$ at $\varepsilon(A_6)=6$ is uncovered as well as $M=8$ at $\varepsilon(A_7)=6$; the $\varepsilon(A_7)=8$ case is empty given S2901(1) (note L).
- Padding test. $V_7$ real on $K$, $A=K\times\mathbb F_2$, $\tau_8=i^x\tau_1$, $w_0=e_1-e_8$, $l_*=8$: all hypotheses of (2) hold, $c'=c$ for $t\in L_{V_7}$, and restricting to $x=0$ turns $\varpi^4c'\in L_S(V)$ into $\varpi^4L_{V_7}\subseteq L_S(V_7)$. So (2) at $M=8$ implies $a_{\max}\le4$ for all real 7-dim families; S2162(3) gives 6. Not refuted; I found no such family.
- (3): route Theorem 3.2(2) is a reduction to cross-fibre glue, not a bound. S2461(2), S2466(1),(3) are refuted. S3786 needs a local exponent $\le6$ on $H_b$, which nothing supplies. "$2\overline\Lambda_a\subseteq\Lambda_a$ on non-$H_4$ fibres" is proved at $\rho_a\le4$ only (S3790); S2464(1) is about $M=6$, corank 1.
- (1) is S2902. Case C there is short of a proof: from $\varpi^3\beta\in R$ the route concludes $\varpi^2(4c)\in R^M$, one power short, and $4\beta\in R$ in the last branch gains nothing. Mod-$\varpi$ reduction repairs $m=3$. The last branch at $M=8$ is excepted by referee 47 itself (scope list, item 3). The route's formula for $v_\varpi(a+ib)$ is also wrong at $v_2(a)=v_2(b)$.

### S2905

- N5 confirmed: $d=6$, $k=2$, two independent hyperplanes, $K=1>\frac38$. Hull reduction does not save it: $c_j=2$ gives $K=\frac12$. The route's "$2^k-1$ linear combinations of subflats" has no meaning. S2485(2) is real-phase and already at $|T|\le7$, so "extends from $M_0\le6$" names nothing.
- W2-B's claim on (1) confirmed. S2485(1) is the $\frac14$-Kraft bound at $|T|\le5$. Route 10 has no Theorem 3.3, and grep finds the ceiling in no other card. At $|T|=5$, $k=1$, $c=2$ the Kraft sum is $\frac14$, excluded even there.
- $a_{\max}(V_{T,C})$ is defined nowhere. With flat supports inside $C$ it is infinite for $M_0=1$, non-flat $C$. The route ("S2108 holds for all $k=1$") and S3224(2) read it as $\epsilon_T(V)$; then (1) is false by E.
- W2-B credits the full-rank restriction to S2481(1). That gives $\epsilon_T(V)\le e_B(V_{F^*})$, not $a_{\max}$: stabilizer rays on $F^*$ do not lift to $C$. And "$c_1(M_0)\le6$, $\forall M_0\le8$" is S2107 at $M=6,7,8$, which S2902, S2904 do not give.

### S2906

- (2), parenthesis. $\chi\le M$, so $|H|>M2^{d_*}$ gives $\chi<|H|2^{-d_*}$. Explicit: $n=4$, $k=2$, $\mathbf 1_{\Lambda_2}=\frac14\sum_{j=0}^3(-1)^ji^{j|x|}$, four independent product states, all deep, $|H_3|=6>4\cdot2^{d_*}$ at $d_*=0$; the card claims $\chi\ge6$, while $\chi\le4$. Same at $(n,k,d_*)=(5,2,1),(6,3,2)$. $d_*$ is defined nowhere.
- (2), display. S2102(b) is truncated, so $T$ with $|T|=\mu_0$ can be non-flat (punctured at $H_{\mu_0}$), and $\epsilon_T\le s_{\mathbb R}(\mu_0)$, as S2580 itself uses. That is 8 at $\mu_0=7$ and 10 at $\mu_0=8$, not 6. The card's "non-flat phase-cells have $|T|\le7$" is false here; referee 47's patch to $\log_2n+13/2$ is also short at $\mu_0=8$.
- (1), bullet 1, $\mu_0=8$: the proof says "$s_{\mathbb R}(7)=8$, ... at most 6". Source slip: S2221(3) writes "$8=2\lceil\log_28\rceil$". R08 already flagged it. Not refuted: E has $r=0$.
- (1), bullet 2. Real $\mu_0=8$: same slip. $\mu_4$, $\mu_0=6$: needs S2465 (Gap) and also non-flat $|T|=5$, where $s(5)\le8$ and S2108's own card lists the case as open; W2-A names only the first. $\mu_0\in\{7,8\}$: omits $|T|=5$ cells, and the S2905 criteria give no $\epsilon_T$ bound.

### S3224

- (2) refuted by E; E′ refutes the "including" parenthesis. Fault: $a_{\max}(V_T)$ controls $L_V$ modulo $L_S$, while $\epsilon_T(V)$ is a coefficient depth. W2-A and W2-B's "demote to stated" is too weak for this clause.
- (1), M = 6 is S2465; (ii), (iv) are S2904(2),(3): W2-A confirmed. (iii) "any family admitting" a split or decoupling overclaims: S3786 needs the local exponent, S3787 needs (H) and $s\le2$, $|I_\alpha|\le4$. (iv) "coupled $H_4$-fibre glue" is undefined.
- (3): no card has $s_{\mathbb R}(|T|)\le2|T|-2$. S2100(ii) implies $s_{\mathbb R}(\rho)\le2\rho$ only to $\rho=14$. For $\mu_0\ge9$, flat cells of size $\mu_0$ have ceiling $s_{\mathbb R}(\mu_0)$ or need real S2107, and $e_{\mathbb R}(\mu_0)$ uses neither. Values at $\mu_0\le8$ check.

## Clauses that stand

**S2904.**
- (1): at $M=7$, given S2901(1) (Case C empty, note L). At $M=8$ only for $r_L=0$ or a full-rank fibre with $\epsilon\le6$.
- (2): the setup, and, when $\varepsilon(A_{M-1})\le4$: $\varpi^4c'\in R^M$, $\varpi^4c_{l_*}S\in R^A$, and $a_{\max}\le6$ for weight 2 (S3794) and weight 4 (S3795).
- (3): $4\overline\Lambda_a\subseteq\Lambda_a$ at $\rho_a\le5$ (S2903(1)); $2\overline\Lambda_a\subseteq\Lambda_a$ on non-$H_4$ fibres at $\rho_a\le4$ (S3790). The final "$a_{\max}\le6$" does not stand.

**S2905.**
- (3): whole.
- (2): first sentence (needs only $C\ne\emptyset$, S3805). The separating isotropic coset case, as $\epsilon_T(V)\le2\lceil\log_2\rho_T\rceil$ (S2481(1), S2165(1)). The full-rank case only as $\epsilon_T(V)\le e_B(V_{F^*})$.
- (1): nothing, beyond $C$ a flat.

**S2906.**
- (1), bullet 1: for $\mu_0\le7$, and the dimension bound.
- (1), bullet 2: real $\mu_0\le7$; $\mu_4$ $\mu_0\le5$.
- (2): without the parenthesis, for $\mu_0\le6$ with any $d_*\ge0$, and for $\mu_0=7,8$ with exponent $s_{\mathbb R}(\mu_0)=8,10$ in place of $2\lceil\log_2\mu_0\rceil$. The final sentence (degree $O(M^{\mu_0})$, threshold $k>2\mu_0$, exponent of S2106) stands for all $\mu_0\le8$: only a constant moves.

**S3224.**
- (1): $M\le5$; $M\in\{7,8\}$ real, including the S2901(1) sentence; (i) as S2904(1); (ii) as S2904(2); (iii) as S3786 with local exponent $\le6$, and S3787 with (H), $s\le2$, $|I_\alpha|\le4$; (iv) as the implication: no $H_4$ fibre and $4R^M\subseteq\sum_a\overline\Lambda_a$ give $e_B\le6$.
- (2): the third branch ($|T|=7$, singleton or odd-multiplicity puncture). The Kraft branch for real phases only: $\epsilon_T(V)\le e_B(V_{F^*})\le6$ (S2481(1), and note L at $\rho_T=7$).
- (3): values of $e_{\mathbb R}$ at $\mu_0\le8$; $\le2\mu_0-2$ for $\mu_0\le15$; the last sentence as S2580(3) with $e_{\rm acell}=e_{\rm sh}+s_{\mathbb R}(\mu_0)$, not with $e_{\mathbb R}$.

## Note L (new, not needed for the verdicts)

Claim: a rank-7 real family on $\mathbb F_2^3$ has $\epsilon\le6$. Columns have even weight, so $R_0=\frac12N\mathbb Z^7$ is a root lattice of rank 7. $\epsilon=8$ forces Smith $(0,1,1,1,1,1,4)$ (a $7\times7$ determinant has $v_2\le9$), hence $\mathrm{disc}\,R_0=16|g|^2$ with $g$ the left null vector, $|g|^2\in\{2,4,6,8\}$. So $R_0$ is one of $D_4+3A_1$, $2A_3+A_1$ ($|g|^2=2$, two equal rows), $A_3+4A_1$, $A_2+5A_1$, $7A_1$. Set one column to $\mathbf 1$. The first two admit no such columns with two equal rows. $A_2+5A_1$ needs five 3-subsets of a 6-set pairwise meeting once (pairs counted: $10<12$). $7A_1$ is $H_8$ minus a column, $\epsilon\le6$. $A_3+4A_1$ is unique up to symmetry and its congruences force $z$ even. With S2901(1) ($\bar m=3$), $\epsilon=8$ never occurs at rank 7 on a flat, so S2902 Case C is empty at $M=7$. Caveat: S2901(1) writes "factors through $\bar K$", which skips forms non-zero on $K_{\rm rad}$.

## For the coordinator, outside this batch

- S2900(3) is false as sealed (counterexample under S2904). Clauses 1, 2, 4 were not at issue.
- S2108 is false at $\mu=8$ (E). It is `stated`; S2109's forward direction loses its use at $\mu\ge8$. The same device may refute $\mu=6$, $|T|=5$; not checked.
- S2221(3): "$8=2\lceil\log_28\rceil$" is an arithmetic slip; at $\mu=8$ the proof gives 8, not $2\lceil\log_2\mu\rceil=6$.
- S2902: needs its own referee at $M=8$, Case C.
- Direct users to recheck. S2905: S2906, S2942, S2950, S3105, S3125, S3202, S3369, S3463. S3224: S3400, S3406, S3564, S3565. S2906: S2942, S2950, S2985, S3105, S3166, S3167, S3203, S3369, S3383, S3463. S2900: S2902, S2904, S2940, S2950, S3023, S3024, S3402, S3403, S3463, S3564. I did not read which clause each one invokes.
