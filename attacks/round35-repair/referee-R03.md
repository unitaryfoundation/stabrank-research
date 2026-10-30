# Referee R03, round 35

Batch: S2480, S2481, S2483, S2484, S2485, S2486. Proof file: `attacks/round31-argon/10-punctured-cell-l2-kraft.md`.

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2480 | Minor | yes | Clauses 1-2 correct. Route gets clause 3 for one variable at a time; sealed text wants one $W$ for both. Repair: $X(W)=\sum_l|W\cap B_l|$ dominates both and has mean $<K$. |
| S2481 | Minor | yes | All three clauses hold. Repairs: $I(T)$ is a basis on $\Omega_T$ via the separating functionals; `S2220` applied by restriction to $W$. "Separating" is per-$j_0$ in (2), pairwise in (3). |
| S2483 | Overclaimed | no | Slicing conclusion correct. Three side clauses fail with explicit examples: $r_{\mathrm{low}}\le$ distinct $B_l$ (free choices), $c_l(F)\le c_l$ at $c_l(F)=\infty$, $c_l(F)\ge1$ for the alternative anchor. |
| S2484 | Wrong | no | Rank clause false: $\tau_1=1$, $\tau_2=(-1)^{x_1x_2}$ on a plane punctured at $11$ have rank $1$ on $\Omega_T$, $2$ on $F_*$. Also $<\mu-|T|$ fails at $|T|=\mu$. Other clauses proved. |
| S2485 | Minor | yes | Holds given computed data of `S2161`, `S2162`. Route's $|W|=8$ step is unsound and its 3-flat check is not in the script; repaired by hull-size cases and minimum-weight words of $RM(2,m)$. |
| S2486 | Minor | yes | Both branches verified. The count $|W\cap\Lambda_k|\le\binom{d_0}{\le k}$ is not in `S2140` as cited; one-line pivot proof. `S2484`, `S2481` are not invoked and should leave `uses`. |

## Notes

### S2480

- Clause 1: $|\pi_U(B_l)|=2^{d-c_l-s_l}$ checked. Since $\dim(U+V_l)\le d$ the exponent $d_0-c_l-s_l$ is $\le0$, so the $\min$ is redundant and the law is exact.
- Clause 2: union bound. $2^{d-d_0}(1-2^{d_0}\sum_l2^{-c_l})$ is an integer because $c_l\le d$, hence $\ge1$ when positive.
- Clause 3, the slip: the route averages $K_{\mathrm{hit}}$ and $N_{\mathrm{punc}}$ separately, which gives two possibly different cosets. Its inequality $\mathbb E[K_{\mathrm{hit}}]\le\mathbb E[N_{\mathrm{punc}}]$ is false ($B_1=B_2$ a point), though it is not sealed.
- Repair: $X(W):=\sum_l|W\cap B_l|$ has $\mathbb E[X]=2^{d_0}\sum_l2^{-c_l}<K$ and dominates both $K_{\mathrm{hit}}$ and $N_{\mathrm{punc}}$, so one $W$ has $X(W)\le K-1$.

### S2481

- Clause 1: rank equality makes $\ker N_T=\ker N_T|_W$, so a lift on $W$ is a lift on $\Omega_T$; this gives $\epsilon_T\le\epsilon(N_T|_W)$. "Moreover" checked: $g_T(x)=t(w)$ for $w\in\Omega_T$ with the same phase tuple.
- Clause 2, reading: "common isotropic" must mean the ratios on $F_{\mathrm{iso}}$ are $\gamma_j(-1)^{\alpha_j}$, which is what the proof uses. Threshold: $\mathrm{codim}_{F_{\mathrm{iso}}}(B_l\cap F_{\mathrm{iso}})\ge c_l-c_{\mathrm{iso}}$ checked.
- Clause 2, slip: $I(T)$ is chosen on $F_{\mathrm{iso}}$, but $\epsilon_T\le\epsilon_{I(T)}$ needs a basis on $\Omega_T$. Repair: $\psi_{j_0}(f)=\sum_{x\in W_{j_0}}\overline{\tau_{j_0}(x)}f(x)$, with $W_{j_0}\subseteq\Omega_T$, shows independence on $\Omega_T$, and gives $2^ka_{j_0}=\psi_{j_0}(y)\in R$ for integral $y=\sum_{I(T)}a_j\tau_j$.
- $W$ depends on $j_0$. One $W$ of dimension $\le d_0$ separating all pairs need not exist, so "separating" in (2) is the per-$l$ notion of `S0423`. In (3) it must be pairwise, the hypothesis of `S2165`(2) and `S2220`; then $|T|=\rho_T$ is automatic.
- Clause 3: `S2480`(3) with $K=2$ gives $|S|\le1$, so the transversality the route asks for is not needed, and $c'_S=k$ when $S\ne\emptyset$ ($k=0$ is trivial, as in (2)).
- `S2220` is sealed for one puncture $H_1$. Apply it to the family restricted to $W$, then use row monotonicity ($W\setminus S\subseteq\Omega_T$, same rank). If $m_S(\psi)=2^{c'_S}$ the bound is vacuous.

### S2483

- Clause 1 and the slicing conclusion of clause 3 are correct: functional count, $F\ni x_*$, $F\cap B_l=\emptyset$ for low $l$, and `S2480`(2) inside $F$. The bounds on $c_l(F)$ hold when $B_l\cap F\ne\emptyset$ and $x_*\in\Omega_T$.
- Fault 1, clause 2: $r_{\mathrm{low}}\le|\{B_l:l\in S_{\mathrm{low}}\}|$ is unproved (the route shows only $\le|S_{\mathrm{low}}|$) and false for free choices. $n=3$: $s_1=\mathbf 1_{x_3=0}$, $s_2=\delta_{000}$, $s_3=\mathbf 1_{x_1=x_2=0}$, $T=\{1\}$, $B_2=B_3=\{000\}$, $x_*=110$, $\alpha_2=x_1$, $\alpha_3=x_2$: $F=\{110\}$, $r_{\mathrm{low}}=2>1$.
- Fault 2, clause 3: the route's qualifier "with $B_l\cap F\ne\emptyset$" was dropped in the card. On $\mathbb F_2^2$: $s_1=\mathbf 1$, $s_2=\mathbf 1_{x_1=0}$, $s_3=\delta_{00}$, $T=\{1\}$, $x_*=11$, $\alpha_2=x_1$: $c_3(F)=\infty>c_3=2$.
- Fault 3, clause 3: $c_l(F)\ge1$ fails for the alternative anchor of clause 2. On $\mathbb F_2^2$: $s_1=\mathbf 1$, $s_2=\delta_{00}$, $s_3=\mathbf 1_{x_1=1}$, $T=\{1\}$, $S_{\mathrm{low}}=\{2\}$, $x_*=10$, $\alpha_2=x_1$: $F=B_3$, $c_3(F)=0$.
- Successor: use one functional per distinct subflat (or drop that inequality), restrict the bounds to $B_l\cap F\ne\emptyset$, and take $x_*\in\Omega_T$ for the lower bound $1$. No use in `S2486` touches a faulty clause.

### S2484

- Clause at fault, (1): $\mathrm{rank}_K(N_T|_{F_*})=\mathrm{rank}_K(N_T|_{\Omega_T})$. The route never proves it, and it is false when $\rho_T<|T|$.
- Counterexample ($n=3$, an independent family): $s_1=\mathbf 1_{x_3=0}$, $s_2=(-1)^{x_1x_2}\mathbf 1_{x_3=0}$, $s_3=\mathbf 1_{x_1=x_2=1}$, $T=\{1,2\}$, $B_3=\{110\}$. Then $\Omega_T=\{000,100,010\}$, $F_*=A_T$; columns $1,2$ agree on $\Omega_T$ ($\rho_T=1$) and differ at $110$ (rank $2$ on $F_*$).
- Second fault, (2): $<\mu-|T|$ and $k_{\mathrm{low}}(F,c_*)<(\mu-|T|)2^{c_*}$ read $0<0$ when $|T|=\mu$, e.g. $B=\{s_1\}$, $T=\{1\}$, $F=A_1$. The card has no hypothesis $|T|<\mu$.
- Proved as sealed: the rest of (1) including $c^*_l\ge2$ and $\Omega_T=F_*\setminus\bigcup_l(B_l\cap F_*)$; the identity and $\le$ in (2); all of (3). The direction clause in (3) is one line: two flats with $\mathrm{dir}+\mathrm{dir}=\mathrm{dir}(A_T)$ meet.
- Successor: drop the rank clause (or assume $\rho_T=|T|$), and assume $|T|<\mu$ for the strict bounds. Neither `S2485` nor `S2486` uses the rank clause: `S2485` needs only $c^*_l\ge2$ and takes rank as a hypothesis.

### S2485

- Clause (1), slip: the route takes $|W|=8$ from data on $P_z$, but $P$ may be a proper subset. Route 10 (16,440 sets, $|P_z\bmod2|\in\{4,5,6\}$, hull $8$) also contradicts Route 25 Theorem 1.4 (692 sets, $\{3,5,6\}$), both from `scan_depth(7)`. These figures sit in the card's Description; rerun and correct them.
- Repair: let $a=|L(\Omega'_T)|$, $h=|L(F'_*)|$. `S2161`'s "0 pairs" gives $a\ne h$ (so $h\ge4$) and $|P_z|\le6$ gives $a\le6$, hence $a/h\le3/4$ and $|\Omega'_T|/|F'_*|\le3/4$. Changing $j_0$ is a linear bijection on $\mathbb F_2^4$, and $\rho_T\le4$ is `S2100`(ii).
- Clause (2a): $|Q|\le8$ rests on Route 25 Prop 1.8 (`scripts/r30_25_real_M7.py`). Route 10's script loops only over $r\in\{7,8\}$ with no assertion, so it cannot detect $|Q|\ge9$.
- Hull $32$ needs no computation: a rank-7 $Q\subseteq P_z$ has torsion exponent $\ge8$ in $(1,Q)$, and Williamson bounds nonzero minors by $9$, so all are $\pm8$, the $\mathbb F_2$-rank is $6$ and $\dim\mathrm{aff}(Q)=5$.
- Clause (2b): the fibre count is correct. The count arguments for $\le2$ and $\le3$ punctures are correct.
- The route's "exhaustive check" (three 3-flats cover at most 22 points) is not in `scripts/r31_10_kraft_slicing_verify.py`. Repair: three pairwise-disjoint codim-2 flats filling $F_*\setminus\Omega_T$ make $\mathbf 1_{\Omega_T}$ a weight-$2^{m-2}$ word of $RM(2,m)$, hence a flat, contradicting $F_*=\mathrm{aff}(\Omega_T)$. So the clause holds, even without injectivity.
- If `S2484` is refuted, re-point `S2485` to its successor; only $c^*_l\ge2$ is needed.

### S2486

- Branch A: $\mathrm{codim}_F(B_l\cap F)>d_0+\lceil\log_2(2M_{\mathrm{deep}})\rceil$, $\mathrm{codim}_F(D_m\cap F)\ge d_0+\lceil\log_2(2|L|+1)\rceil$, and $\dim F\ge d_0$ checked; each sum is $<\frac122^{-d_0}$. `S2483`(3) has no $D_m$, so apply `S2480`(2) inside $F$ directly.
- Integrality: on $W\subseteq C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, $t_{\mathrm{deep}}=g_T^{\mathrm{deep}}$, then `S2240`(1).
- Slip: `S2140` as sealed has no count. Repair: choose $\dim W$ pivot coordinates on which $W$ projects bijectively; a point of weight $\le k$ has pivot weight $\le k$, so $|W\cap\Lambda_k|\le\binom{\dim W}{\le k}$. The same line covers $A_T$ in Branch B.
- Branch B: averaging checked. The denominator is positive because $k_{\mathrm{low}}\ge2\sum_l2^{-c_l}>2(\mu_0-|T|)$.
- The Statement seals two conditional clauses, not the "one of two branches holds" of the route, which is not exhaustive.
- The proof invokes neither `S2484` nor `S2481`; remove both from `uses` so the refutation of `S2484` does not taint this card.
