# Referee R09 (round 35): S2950 to S2959

Proof file: `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md`.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2950 | Overclaimed | unknown | At $m \in \{7,8\}$ the hypotheses omit the `S2902`/`S2904` regime (`S2107` open); "unconditional" depth $e_{\mathrm{sh}}+8$ misses punctured 8-cells ($s_{\mathbb{R}}(8)=10$); hybrid telescoping and codimension-$\le 3$ supports unproved. |
| S2951 | Overclaimed | unknown | Clause 1 correct. Clause 2 prunes every high coset hull, but the depth is shown only under clause 1's separating-subflat hypothesis, and $U_{T,a}$ are not compatible across levels, so no telescoping. |
| S2952 | Minor | yes | All clauses recomputed from `S2342`, `S2344`(1), `S2683`(3b). Repair: $\tilde{h}_{T,a}$ means the residual against $\widetilde{G}_H^{(2)}$ alone, not `S2941`'s high-hull object with 3-cell baseline. |
| S2953 | Wrong | no | Clause 2 fails at $\delta_m=2$: $\varpi^{-3}\cdot 1+\varpi^{-3}(-1)^{x_1}+\varpi^{-1}i\,\mathbf{1}_{x_1=0}=0$ has $\Omega_T^\circ\ne\emptyset$, $e=(3,3,1)$, $l_1\equiv_{\mathrm{sh}}l_2$. Clause 1 parenthetical also false. |
| S2954 | Wrong | no | Sealed closed form of $D_5$ is false: $D_5(6)=36$, not $31$. Also a gap: high 3-cell corrections need not vanish on paired $\delta=2$ 4-cells, so the "unpaired" exemption is unproved. |
| S2955 | Overclaimed | unknown | "$\Omega_\delta(n^{7/3}/\log n)=\Omega_\delta(n^{2.333\dots})$" drops a log the proof keeps. Clause 1 inequality correct (route 26 Thm 3.1(2)); clause 2 has S2954's paired-cell $\delta=2$ gap. |
| S2956 | Overclaimed | unknown | "Settling S0351" does not follow: `S0351` asks $\Omega(n^3)$, the conclusion is $\Omega_\delta(n^3/\log n)$. The display also has S2954's paired-cell $\delta=2$ gap. |
| S2957 | Minor | yes | Clause 1 is `S2345`(2) plus fibre dimension, reading $r_{\lambda,\mathrm{rel}}(T)$ as $\mathrm{rank}\,\Lambda_T^{\mathrm{rel}}$; clause 2 is `S2944`(3) at $m-1$. Both re-derived. |
| S2958 | Minor | yes | Route 17's proof of `S2623`(2) reruns on parity subflats via `S2945`(1), `S2940`(3). Clause 2 matches `S2942` only at $e_{\mathrm{sh}}=0$, $a_{N_{\mathrm{eff}}}=a_N$. |
| S2959 | Overclaimed | no | Script never tests $A_{T,a}\cap A_{S,b}=\emptyset$; containment only for $|S|=m-1$ keeping $T[0]$, on one seeded instance. Clauses 2 to 4 are tested; clause 4 values confirmed by hand. No run log in repository. |

## Notes per card

### S2950

Clause 1, $m \le 6$: follows from `S0425`, `S2161`, `S2465`, `S2905` for the coefficient bound. Clause 1, $m \in \{7, 8\}$: `S2902` needs $r_L = 0$ or a full-rank fibre; `S2904` adds only $\rho_{\max} = M - 1$ with a weight-2 or weight-4 relation, and $\rho_{\max} \le 5$. The cases $\rho_{\max} = M-1$ with another relation and $M = 8$, $\rho_{\max} = 6$ are uncovered, `S2107` is open, and `S2906`, `S2942` state the regime as a hypothesis. Hypothesis (a) does not.

"Only $1$ affine flat ... whenever $\dim F_*(T) > T_*(\mu_0) + 3$" rests on the proof's claim that supporting subflats have codimension $\le 3$. No card gives this and it fails as stated: the 8 phases $(-1)^{\sigma \cdot (x_1 x_2, x_3 x_4, x_5 x_6)}$ span $\mathbf{1}_B$ with $B$ of codimension 6.

The parenthetical "holds automatically at $m = \mu_0$" confuses $\Omega_T^\circ$ with its hull: one low point in $A_T$ gives $\Omega_T^\circ = A_T \setminus \{p\}$, hull $A_T \ni p$.

Clause 2: `S2942`'s telescoping needs constant-coefficient $\tau_l$-corrections on all of $A_{S,b}$ below the top level; a full-hull replacement on $F_*(S)$ with subflat rays is not of that form, and no hybrid recursion is given. "Depth $\le e_{\mathrm{sh}} + 8$ unconditionally for all $\mu_0 \le 8$" cites `S2221`(3), whose hypothesis is global multiplicity $\le 8$; a punctured 8-cell fibre (hull meeting $U_{\le T_*} \cup \mathrm{Ov}_9$) has only $s_{\mathbb{R}}(8) = 10$. Compare `S2262`(1), which assumes $A_{T,a} \cap H_8(W) = \emptyset$.

### S2951

Clause 1 correct. On a coset of $U_{T,a}$ the relative phases are $\mu_4$ constants times $(-1)^{\text{affine}}$, since a quadratic form with zero polar form is additive and $\lambda_l - \lambda_{l_1}$ is constant on $A_{T,a}$. On an unpunctured separating subflat $W \subseteq \Omega$ of dimension $d$ the $\tau_l$ are orthogonal, so the solution is unique and $f_l = 2^{-d}\sum_W \bar\tau_l t_{\mathrm{deep}}$; `S2165`(3) handles the odd single-point case.

Clause 2, disjointness: correct (`S2940`(2) plus disjoint cosets). Clause 2, "every high-dimension isotropic coset hull ... is pruned at zero closure cost": not proved. The proof shows disjointness only. Depth $e_{\mathrm{sh}} + 2\lceil\log_2\mu_0\rceil$ is available only for hulls satisfying the hypothesis of clause 1; for punctured hulls without it the available bound is $s_{\mathbb{R}}(m)$, which already exceeds it at $m = 7$. A web across levels also needs vertical compatibility: $U_{T,a}$ and $U_{S,a|_S}$ are unrelated, so lower corrections are not constant on $\Omega_{T,a,\beta}^\circ$, and `S2940`(3) has no coset analogue.

### S2952

Clause 1: $\equiv_{\mathrm{sh}}$ refines nothing it should not: a class has constant $e_l$, contains every 2-cell edge of depth $\ge e_{\mathrm{sh}} + 3$ (`S2342`(2)), and shallower edges keep $\tilde{c} = c$ with $e_{l_1} = e_{l_2}$ by `S2344`(1). The `S2343` argument runs verbatim.

Clause 2 recomputed: $\tau_1 + \tau_2 + \varpi^\delta(\tau_3 + \tau_4) \equiv 0 \pmod{\varpi^3}$ with $\tau_3 + \tau_4 \in \varpi R$ gives $\tau_2 = -\tau_1$; then the lower pair is in $\varpi^{-e_{\mathrm{sh}}}R$, and either $e_3 \ge e_{\mathrm{sh}} + 3$ (`S2683`(3b)) or $\tilde{c} = c$. Clause 3 is the same identity.

Repair: "$\tilde{h}_{T,a}$" must mean the residual against $\widetilde{G}_H^{(2)}$ alone, i.e. baseline $\widehat{c} = \tilde{c}$, $f = \tilde{c}$. `S2941` defines its $\tilde{h}_{T,a}$ only on high hulls and with a 3-cell baseline, against which the residual on $\Omega_T^\circ$ is $-\sum_S \tilde{h}_{S,a|_S}$, not zero in general. The sealed claim concerns the pair-web only and holds; the consequence is felt in S2954 to S2956.

### S2953

Clause 2 is false at $\delta_m = 2$. Take $e_{\mathrm{sh}} = 0$, $k \le T_* < n - 1$, $\varpi = 1 + i$, and
$\mathbf{1}_{\Lambda_k} = \sum_{y \in \Lambda_k} \mathbf{1}_{\{y\}} + c_1 s_1 + c_2 s_2 + c_3 s_3$ with $c_1 = c_2 = \varpi^{-3}$, $s_1 = 1$, $s_2 = (-1)^{x_1}$ on $\mathbb{F}_2^n$, $c_3 = \varpi^{-1}$, $s_3 = i\,\mathbf{1}_{\{x_1 = 0\}}$.
On $x_1 = 0$: $2\varpi^{-3} + i\varpi^{-1} = \varpi^{-3}(2 + i \cdot 2i) = 0$. On $x_1 = 1$: $c_1 - c_2 = 0$. So the identity holds, all $c_l$ are $\varpi^3$-normalized, $e = (3, 3, 1)$, $l_1 \equiv_{\mathrm{sh}} l_2$, $\delta_1 = 2$, $m = 1$, yet $\Omega_T^\circ = \{x_1 = 0\} \setminus \Lambda_k \ne \emptyset$.
The proof's step fails: with a single piece below, $\tau_{2m-1} + \tau_{2m} + \varpi^2 \tau_{2m+1} \equiv 0 \pmod{\varpi^3}$ forces $\tau_{2m} = +\tau_{2m-1}$ (`S2682`(1), the atom $Q_{123}(+1)$), not anti-alignment. `S2682`(2) and `S2943`(3) need gap $\ge 3$. The same holds for the "two bottom pieces" variant.

Clause 1 main implication is correct once the slip is repaired: the proof says "modulo $\varpi^{-e_{2j}+2}R$", which leaves $\tau_{2j} = \pm\tau_{2j-1}$; one needs modulo $\varpi^{-e_{2j}+3}R$ with $\tau + \tau' \in \varpi R$ on each lower pair (as in `S2683`(3b)), and $e_{2j} \ge e_{\mathrm{sh}} + 3$.

Clause 1 parenthetical ("for $\delta_j \ge 3$ forced inductively by $l_1 \equiv_{\mathrm{sh}} l_2$ alone") has no proof and is false. Six pieces on one flat, phases $(1, -1, 1, -1, 1, 1)$, $c_1 = c_2 = \varpi^{-9}$, $c_3 = \varpi^{-6}$, $c_4 = \varpi^{-6} + 2\varpi^{-3}$, $c_5 = c_6 = \varpi^{-3}$ sum to zero; $\delta_1 = \delta_2 = 3$, $l_1 \equiv_{\mathrm{sh}} l_2$, but $c_3 - c_4 = -2\varpi^{-3} \notin R$. (Repeated-flat pieces; $e_{\mathrm{sh}} = 0$.)

### S2954

False identity in the sealed text: $D_5(T) = 1 + 10(T-4) + 5\binom{T-3}{2}$ equals $\frac52 T^2 - \frac{15}{2}T - 9$, not $\frac52 T^2 - \frac{25}{2}T + 16$. At $T = 6$ the first is $36$, the sealed closed form $31$. Only $\Theta(T^2)$ is used, so the arithmetic of clause 2 survives.

Gap in clause 1 (and every use of "unpaired"). `S2952` absorbs a paired fibre into $\widetilde{G}_H^{(2)}$ alone. The web that reaches `S0052` is $\widetilde{G}_H^{(2)} + \sum_{\mathcal{H}_3}\tilde{h}_{S,b} + \sum_{\mathcal{H}_4}\tilde{h}_{T,a}$, with $\tilde{h}_{S,b}$ supported on all of $A_{S,b}$ (`S2942`(1), needed for the telescoping). At $x \in \Omega_{T,a}^\circ$ low and paired, the web equals $\mathbf{1}_{\Lambda_5}(x) + \sum_{S \subset T,\,(S,a|_S) \in \mathcal{H}_3} \tilde{h}_{S,a|_S}(x)$. Type (4): no realized 3-subcell (`S2344`(2)). Type (2+2), $\delta \ge 3$: no realized 3-subcell (`S2682`(2), `S2344`(1)). Type (2+2), $\delta = 2$: $\{l_1, l_2, l_3\}$ can be realized (`S2682`(1), atom $\tau_{l_2} = +\tau_{l_1}$, same parity as $\tau_{l_2} = -\tau_{l_1}$), so $x$ lies in a high $A_{S,b}$ and nothing shows the correction vanishes. The one-line proof does not address this.

### S2955

Clause 1 inequality: correct from route 26 Thm 3.1(2) at $k = 7$ ($\lceil 35/2 \rceil = 18$, $a_2 = a_N$ per `S3100`), with the bound $\le 2\binom{M}{3}$ on hulls (leader parity constant, route 26 Thm 2.1(1)). The sealed card `S2802` is phrased for $f|_{\Lambda_k} = \delta_{0^n}$; the step really rests on the route theorem, or `S2942` at $\mu_0 = 3$, which is not in `uses`.

Clause 1 conclusion overclaims: the sealed chain "$\Omega_\delta(n^{7/3}/\log n) = \Omega_\delta(n^{2.333\dots})$" is not what is proved. The inequality gives $M \gtrsim_\delta n^{7/3}/\log n$ and no more; the log factor does not disappear.

Clause 2 counting is right (each triple contributes one flat $A_{123}$ of capacity $D_7(d_3^*)$ or at most two hulls of capacity $D_7(T_*^{(4)})$, hence $2\binom{M}{3}$), but "all domino-paired ... 4-cells are eliminated at zero closure cost" has the same $\delta = 2$ gap as S2954: high 3-cell corrections are nonzero on those fibres.

### S2956

Parenthetical "settling S0351" is false as a deduction: `S0351` asks $\chi(D^n_3) = \Omega(n^3)$, and the conclusion is $\Omega_\delta(n^3/\log n)$. Only `S0622` and `S0023` follow (given the hypothesis at all large $n$).

Thresholds check: $\lceil 15/2 \rceil = 8$, $\lceil 21/2 \rceil = 11$, so $a_2 + 7$ and $a_3 + 10$; $D_3(T) = 3T - 5$ is right. The "in particular" is not a specialization of the display (different cutoff); it comes directly from route 26 Thm 3.1(2) at $T_*^{(3)}$, which is fine. The display itself carries the S2954 $\delta = 2$ gap in "unpaired".

### S2957

Clause 1: `S2345`(2) gives the drop (re-derived: intersecting with $A_v$ inside $A_u$ loses at most the edge codimension, using $A_T \ne \emptyset$). Repair: $r_{\lambda,\mathrm{rel}}(T)$ must be $\mathrm{rank}\,\Lambda_T^{\mathrm{rel}}$ on $A_T$, so that $\dim A_{T,a} = \dim A_T - r_{\lambda,\mathrm{rel}}(T)$. The `S2620` definition via a basis subset $I(T)$ can be smaller (e.g. $1$, $(-1)^{x_1}$, $i^{x_1}$).

Clause 2: `S2944`(3) with $m - 1$ in place of $m$, $F = F_*(T_{m-1})$. Re-derived: a codimension-1 puncture would confine $\Omega$ to a hyperplane, contradicting the hull; two punctures meet only in $\mathrm{Ov}_{m+1}$; each piece of codimension $\le c_*$ has weight $\ge 2^{-c_*}$ and the disjoint total is $< 1$. The cap "$\le 3$" concerns codimension-2 children only, as sealed.

### S2958

Clause 1: the route gives one line; I reran route 17 Thm 4.1(2). With $\widetilde{B}_{T,b} = P_T^{\ne 0}$ on $A_{T,b}$ for active $T$ and $0$ otherwise: `S2945`(1) gives degree $\le 2(|T|-1)$ on $A_{T',a'} \subseteq A_{T,a'|_T}$ (`S2940`(3a)); at $x$ with active set $T_0$ exactly one $a'$ occurs per $T' \subseteq T_0$, with compatible restrictions, so Möbius inversion mod 2 returns $\mathbf{1}_{\Lambda_k}(x)$; terms on flats of dimension $> T_0^{\mathrm{par}}$ are orthogonal to $\mathrm{RM}(k + a_N, n)$. Singletons have degree 0. Conclusion holds.

Repair in clause 2: the quoted threshold omits $e_{\mathrm{sh}}$ and writes $a_{N_{\mathrm{eff}}}$; it matches `S2942` at $e_{\mathrm{sh}} = 0$ with $a_{N_{\mathrm{eff}}} = a_N$ (`S3100`). The rest restates `S2942`.

### S2959

Read, not run. Clause 1: `verify_functorial_telescoping` checks containment only for $S$ of size $m - 1$ that keep $T[0]$ (`idx_drop` from 1), not all $S \subset T$; it never tests $A_{T,a} \cap A_{S,b} = \emptyset$ for $b \ne a|_S$; it uses one seeded instance ($n = M = 7$, coordinate hyperplanes), not "lattices". The horizontal bound is tested. Despite its name it does not test telescoping.

Clause 2: tested on all 16 phase pairs, one numeric coefficient set; the identity is algebraic. Only the 4-cell case, so nothing of `S2953`.

Clause 3: tested exactly as sealed; the 64-pattern loop is sound and the count 4 agrees with `S2683`(1). The Type (2+*) line in the script is a tautology, not a test.

Clause 4: printed only, no assertion. I recomputed all nine thresholds by hand from `S2140`; all correct and minimal.

The run data (`run_capped`, peak RSS, exit 0) appear only on the card; no log is in the repository. The mathematical content of clause 1 is true by `S2940`.
