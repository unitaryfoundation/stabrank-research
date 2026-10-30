# Referee R06, round 35

Batch: S2720, S2721, S2722, S2723, S2724, S2725, S2726, S2727, S2728.
Proof file: `attacks/round31-argon/22-origin-containing-vs-avoiding-dichotomy.md`.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2720 | Correct | yes | Clauses 1-3 follow from S2560 and the block-parity map; the route's shaky "weight at least 4" tail of Thm 1.1(3) is not in the sealed text. |
| S2721 | Correct | yes | Classification, $Q_1(A)$ counts, matching independence and all three bounds on $N_2^{\mathrm{odd}}$ check; S2604(2) applied to $A_{\mathrm{rest}}$ rechecked independently. |
| S2722 | Minor | yes | Clause 3 invokes S1640(b) at layers $m > d - s_0$, outside its hypothesis $d \ge k$; there $|A_{\mathrm{rest}}| = 2^{d-s_0}$ already bounds the layer. |
| S2723 | Wrong | no | Clause 1 $|\Lambda_3^{(2)}(A)| = 0$ fails at $A = \{000,110,001,111\}$; clause 3 link $\le \frac38 s_{\max}\binom n2$ fails at $n=4$, $s_0=1$; route's algebra has a sign error. |
| S2724 | Minor | yes | Every clause holds from S2240(1), S2400(1),(3); the proof omits the one-line evaluation at $0$, the min-codimension line and the top-shell corollary, all supplied below. |
| S2725 | Minor | yes | Meet law and identities are correct double counts; the final inequality is asserted without argument, repaired by $\binom{a_i}{t} \le \frac{a_i}{t}\binom{a}{t-1}$. |
| S2726 | Overclaimed | unknown | (2): the $\frac38$ bound uses S2723(3) on $\mathcal{T}_3^{(1)}$, where $s_1 \ge 1$. (3): S2346 needs $k \ge 3$ and a rank-attaining decomposition; the card has neither. |
| S2727 | Correct | yes | Support bound plus Reed-Muller distance on $Q_0$, $Q_{1,i_*}$ is valid; degree $\le 3|T|$ comes from the route's own level-set argument, not from S2142(2) as cited. |
| S2728 | Overclaimed | no | Script tests only endpoints of the chain, and the $\frac38$ link is false at sampled $(n,s_0)$; conservation law is a tautology in the code; only two $t=3$ identities of S2725 run. |

Consequence for the coordinator: refuting S2723 taints S2726, S2728, S3242, S3480 through `uses`. The two boxed identities of S2723 and its code-dimension bound are true, so a successor is needed before those are read as dead. Not run: no script was executed; S2728 is judged by reading the code.

## Notes per card

### S2720

- Clause 1: $\ker\pi_A$ computed coordinatewise; $Mx = \bar M\pi_A(x)$ (S2560 proof) gives $\ker\pi_A \le \mathrm{dir}(A)$ and, with surjectivity of $\pi_A$, $\pi_A(\mathrm{dir}(A)) = \ker\bar M$. Dimension, distance, $d_{\mathrm{code}} \ge 0$ are S2560(1). $s_{\max}-1 \le d_{\mathrm{pair}}$ gives both inequalities.
- Clause 2: fibres, product form, minimum weight and generating functions all check. "Attained by $\prod s_v$ vectors" is right for $\min|x|$ only; the non-free minimum has $2^{s_0}$ times as many. Harmless.
- Clause 3: $C_0(A_T) \subseteq C_0(A_l)$ and each class of $A_T$ lies in $C_0(A_l)$ or one class of $A_l$ (S2560(2)); the second inclusion is $G_{\mathrm{sym}}(A_l) \le \mathrm{dir}(A_l)$.
- Warning for later citations: route Thm 1.1(3) also claims non-free weight $\ge 4$, while its proof gives $\ge 3$. That tail is not sealed; do not cite it.

### S2721

- Clause 1: $b \ne 0$ gives $e_i \in A \iff i \in C_b(A)$. $w_{\min}=1 \iff e_b \in \bar A \iff s_b \ge 1$; product structure of S2560 gives $w_{\min}=1 \iff A\cap\Lambda_1 \ne \emptyset$.
- Clause 2: $Q_1 = A \cap \{x_{\mathrm{other}} = 0\}$; layer sum, empty at $w=0$. For $u \ne e_b$, $c = u + e_b$ has $|c| \ge 3$, so $|u| \ge 4$ if $u_b = 1$, $|u| \ge 2$ if $u_b = 0$.
- Clause 3: pairs are the orbits of $v \mapsto v+b$, hence disjoint, and neither member is $b$. Both independence arguments and the counts $2t \le q_{\mathrm{nz}}-1$, $2t \le q_{\mathrm{nz}}$ check.
- Bounds: $s_vs_w \le s_{\max}(s_v+s_w)/2$ over disjoint pairs avoiding $C_b$; $s_{\max}^2 t$; S2604(2) on $A_{\mathrm{rest}}$. S2604 is only `proved`, so I rechecked it: $\sum(a_i+b_i-1) \le d+1$ from the rank count, and $\lfloor (x+1)^2/4\rfloor$ is superadditive.

### S2722

- Clause 1: S2560 product; $m=0,1$ cases; the $(m-1)$-subset completion count is right (a completion with $v_* = 0$ does not exist since $i_* \notin C_0$).
- Clause 2: Vandermonde and $1/m \le 1/2$ check. The second inequality uses $s_1 \le s_{\max}$ and $\binom{s_0}{k-1} \le \binom{n}{k-1}$. In the "moreover" part the case $w_{\min} > k$ gives $0 \le 0$.
- Clause 3: the route needs the first form of S1640(b), rewritten as $D_{m-1}(d_r) + c_m\sigma\binom{d_r}{m-1}$ with $d_r = d - s_0$ (the second form has the weaker constant $k/2 + 1/k$), and $c_m \le c_k$. The convolution $\sum_{j=0}^{k-2}\binom{s_0}{j}\binom{d_r}{\le k-1-j} = \binom{d}{\le k-1} - \binom{s_0}{k-1}$ is correct.
- Repair: S1640(b) requires dimension at least the layer. For $m > d_r$, $|A_{\mathrm{rest}}\cap\Lambda_m| \le 2^{d_r} = \binom{d_r}{\le m-1}$, so the same term bound holds. S2562's proof has the same omission.

### S2723

- Clause 1 is false as sealed. $\Lambda_3^{(2)}(A)$ is defined in S2722. Take $n=3$, $M=(1\ 1\ 0)$, $b=0$: $A=\{000,110,001,111\}$, $C_0=\{3\}$, $C_1=\{1,2\}$. Then $111 \in \Lambda_3^{(2)}(A)$, so the size is $1 = s_0P(A)$. The route's index is a slip for $\Lambda_3^{(1)}$; the identity itself holds.
- Clause 3 chain is false as sealed. Take $n=4$, $M=[I_3\,|\,0]$, $b=(1,1,0)^\top$: $A=\{1100,1101\}$, $s_0=s_{\max}=1$, $w_{\min}=2$. The middle term is $\frac52$ and $\frac38 s_{\max}\binom42 = \frac94$. The route writes $(n-4s_0)^2-(n-2s_0)+6s_0$; the true value of $9n(n-1)-8(n-s_0)(n+2s_0-1)$ is $(n-4s_0)^2-n-8s_0$, negative near $s_0 = n/4$.
- Outer bound survives: $|A\cap\Lambda_3| \le \frac38 s_{\max}\binom n2$ is true (see S2726 note), but not by the route's proof.
- "Completely independent of $d_{\mathrm{pair}}$" is loose: $N_3^{\mathrm{odd}}$ is a function of the $s_v$, which determine $d_{\mathrm{pair}}$.
- True and checked: both identities of clauses 1-2 (direct count of patterns 3, 2+1, 1+1+1), $|\Lambda_3^{(0)}|=0$ for $0\notin A$, $p=0$, $|A\cap\Lambda_3|=s_0N_2^{\mathrm{odd}}+N_3^{\mathrm{odd}}$, the first link, the code-dimension bound, the $w_{\min}\ge3$ equality.

### S2724

- Clause 1: $t(0) = 0$ since $k \ge 2$, which is the $M^{(0)}$ identity (absent from the route's proof, immediate). Membership in $\varpi^{-e_{\mathrm{sh}}}R$ is S2240(1). $0 \in C_T^{\mathrm{deep}}$ for $T = H_{\mathrm{deep}}^{(0)}$, so S2400(1) gives even size; non-empty $T$ gives $\ge 2$.
- Clause 2: intersecting S2400(3) with the subcube gives both covers. $0 \in Q_0(A_l) \setminus A_{l'}$ gives $c_0 \ge 1$. For $0 \in A_{l'}$, $Q_0 \subseteq A_{l'} \iff C_0(A_l) \subseteq C_0(A_{l'})$. Kraft: $2^{s_0} - |L|2^{T_*} \le \sum 2^{s_0-c_0}$, with $c_0 = \infty$ on empty traces.
- Min-codimension line (absent from the proof): the hypothesis gives $\sum 2^{-c_0} \ge \frac12$ over $|H_{\ge e}|-1$ terms. Same convention as S2400 at $|L|=0$.
- Clause 3: $e_i \in A_l$ splits by S2560, S2721(1). S2400(1) applies off $\Lambda_k$ because S2240(1) does. Top shell (absent from the proof): $T_{\max}(T_{\mathrm{deep}}(e_i)) = T_{\mathrm{deep}}(e_i) \cap H_{\max}$ when that is non-empty; empty is even.
- Notation not in the sealed text: $M^{(0)}$, $e_{\max}$, $H_{=e}^{(0)}$ are the obvious restrictions.

### S2725

- Clause 1: $A_T \cap \Lambda_1 = \bigcap_l (A_l \cap \Lambda_1)$; each factor is $C_0(A_l)$ or $S_1(A_l)$. The "in particular" sits inside the branch $T^{(\ne 0)} \ne \emptyset$, and there S2721(1) applies to $A_T$.
- Clause 2: identities are counts of pairs $(T,i)$ with $e_i \in A_T$. Flats in $K^{(\ge 2)}$ contain no $e_i$, so $\deg_{\mathcal F}(e_i)$ counts all flats through $e_i$. Empty $A_T$ contributes $0$.
- Repair of the last inequality: with $a_i = |\{l \in K^{(1)} : i \in S_1(A_l)\}|$ and $a = \max a_i$, $\binom{a_i}{t} = \frac{a_i}{t}\binom{a_i-1}{t-1} \le a_i\binom{a}{t-1}$, and $\sum_i a_i = \sum_l s_1(A_l)$.
- $\mathcal{T}_t^{(1)}$, $\mathcal{T}_t^{(\ge 2)}$, $K^{(1)}$, $K^{(\ge 2)}$ are not defined in the sealed text; the identities hold under the S2726 definitions.

### S2726

- Clause 1 holds: double count over non-empty tuples, S2722(2),(3) termwise, then S2725(2) with $K = H_{\mathrm{deep}}$, $\deg_{\mathcal F}(e_i) = |T_{\mathrm{deep}}(e_i)|$ by S2724(3), and $\binom{s_0}{k-1} \le \binom{n}{k-1}$.
- Clause 2 display holds: it uses only the true identities of S2723. The route's $s_1\binom{s_1-1}{2}/3$ equals the card's $\binom{s_1}{3}$.
- Clause 2 last sentence: unproved. S2723(3) assumes $s_1 = 0$, the route gives nothing on $\mathcal{T}_3^{(1)}$, and its link is false anyway. It is true: with $\sigma = s_{\max}$, $Q = n-s_0$, pairs counted by $N_2^{\mathrm{odd}}$ lie in no rainbow triple, so $3N_3^{\mathrm{odd}} \le \sigma(\binom Q2 - N_2^{\mathrm{odd}})$. With $N_2^{\mathrm{odd}} \le \sigma Q/2$ this gives, for $s_0 \ge \sigma/3$, at most $\sigma(\frac{s_0Q}{2} + \frac{Q(Q-2)}{6})$, and $48(\frac38\binom{Q+s_0}{2} - \frac{s_0Q}{2} - \frac{Q(Q-2)}{6}) = (Q-3s_0)^2 + 7Q - 9s_0 > 0$; for $s_0 < \sigma/3$, at most $\frac\sigma3\binom Q2$.
- Clause 3: S2346 and S2345 require $k \ge 3$ (S2345: $n > 2k \ge 6$); the card's header has $k \ge 2$. $D_k^{\mathrm{slice}}$ is defined nowhere; it is S2346's $D_k$.
- Clause 3 quantifier: the bound on $\chi$ needs the hypothesis at a rank-attaining decomposition (S2346's proof) or at all of them (S2346's statement). The card has one unnamed decomposition. Read literally, the decomposition into points has $H_{\mathrm{deep}} = \emptyset$, right side $0$, $\delta = 1$, and would give $\chi(D^n_k) \ge \binom nk / D_k^{\mathrm{slice}}(T_*)$ with no hypothesis, which is open (compare S0351).
- Repaired form, for a successor: clause 3 with $k \ge 3$, $n > 2k$, hypothesis at a rank-attaining decomposition. Then $h_{\mathrm{Ov}_3 \setminus U}(k) = |Y|$ (S2345) and clause 1 at $\mu = t = 3$ give S2346's input.

### S2727

- Clause 1: on $Q_0$ the indicator $P = \mathbf{1}\{g_T^H \ne 0\}$ is a function of the phase tuple $(\tau_l)_{l \in T}$; level-set indicators are products of $|T|$ factors of degree $\le 3$. S2142(2) as cited gives $B_T^W$, not $P$; the route's parenthesis carries the step.
- Off $U_{\le T_*}$ and off $\bigcup_{l' \in H\setminus T} A_{l'}$, $g_T^H = \mathbf{1}_{\Lambda_k}$ exactly, so $\mathrm{supp}\,P|_{Q_0}$ lies in the union counted by the hypothesis. Reed-Muller distance on $\mathbb{F}_2^{s_0}$ gives $P|_{Q_0} \equiv 0$; then the cell claim follows from $1 = g_T^H = 0$.
- The "i.e." in clause 1 is a true equivalence: $0 \notin A_{l'}$ forces $Q_0 \not\subseteq A_{l'}$.
- Clause 2: same proof; $|Q_{1,i_*} \cap \Lambda_k| = \binom{s_0}{k-1}$ needs $i_* \notin C_0(A_T)$, which is S2721(1).

### S2728

Read only, not run. Seeded and runnable, so the counts are reproducible by the coordinator; $1556 = 627 + 929$, $929 = 430 + 499$ agree with the route's output.

- Clause 1: `d_pair` and `d_code` are defined so that the conservation assert (lines 75-77) cannot fail: it is $n - c = d$. $d_{\mathrm{code}}$ is never measured as $\dim\ker\bar M$. The free-swap assert is real but follows from the same definitions.
- Clause 2: real tests. `in_Q1` is exactly $Q_1(A)$; the $N_2$ pairing matches S2721(3).
- Clause 3: real tests, $k = 2,\dots,5$, both bounds.
- Clause 4: identities are real tests. The chain is not: lines 242-244 compare $|A\cap\Lambda_3|$ with each end, never the two bounds with each other. The middle link is false whenever $(n-4s_0)^2 < n+8s_0$, e.g. $(n,s_0) = (7,2), (8,2), (9,3), (10,3)$, which is the range the generator targets. So the sealed "0 failures" cannot hold for the chain. I did not exhibit a sampled flat: that needs a run.
- Clause 5: meet law real, on $T^{(\ne 0)} \ne \emptyset$. Double counting: only the first two identities, $t = 3$, 25 flats per $n$. The pure origin-avoiding identity and its bound are not tested.
- Not tested at all, though title and comment (line 153) suggest it: the $G_{\mathrm{sym}}$ coset partition and the generating function of S2720(2). S2720's Evidence line overstates. S2724, S2726, S2727 have no computation.
