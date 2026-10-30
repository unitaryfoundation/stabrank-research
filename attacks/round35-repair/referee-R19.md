# Referee R19 (round 35): S3184-S3188, S3200-S3204

Referee: R19, round 35. Date 2026-10-30. No script was run; S3188 is judged by reading the script.
Proof files: `attacks/round31-argon/45-free-cone-subcube-self-reduction-induction.md` (route 45), `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md` (route 46).

## Verdicts

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S3184 | Overclaimed | no | Proof is sound for $n_R > T_*$. The card dropped the $n_{j+1} > T_*$ of S2886; at $n_R \le T_*$ the second display of clause 1 fails (30-piece example). Clauses 2, 3 hold. |
| S3185 | Wrong | no | $\langle 0_J \vert X^{\mathbf{1}_J} \vert D^n_k\rangle = 0$, not $\vert 0\rangle$, since $\vert J\vert = k+1$. Clause 3 dichotomy fails ($\tau_l \equiv 1$, $\varepsilon = 1$ stays full support). Route Thm 6.1 is a different text. |
| S3186 | Wrong | no | Route Thm 7.1 is a different theorem. $\binom{5}{5} = 1 \ne 0$; the bound $n_r\binom{s_*-1}{k-1}$ fails for origin-avoiding $l_*$ ($k=3$, $n_r=6$: $10 > 6$); S3180(5), S3183(3) do not exist. |
| S3187 | Overclaimed | unknown | Route Thm 8.1 assumes core-regularity and bounds the outside-layer shadow; the card drops both and adds termination at $r \le R$, which nothing proves. S3115 is not a card. |
| S3188 | Wrong | no | Script exists, no log; output only quoted in route 45 section 9. Test 3 absent, parameters of Tests 1, 2, 4 differ, several bullets never computed, and line 329 asserts the opposite of the Test 4 identity. |
| S3200 | Wrong | no | Clause 4 fails at $k=1$, $n=5$, $T$ = full cube, singleton punctures: a hitting $U$ need not have $\dim(U \cap L_l) \ge c_l$, and punctures with $c_l > d_0$ are dropped. Clauses 1-3 need $W \subseteq C_T^H$. |
| S3201 | Wrong | no | Clause 2: an unpunctured $(k+2)$-flat inside $F_*(T)$ of a 2-cell (E1), Kraft sums empty. $d_{\mathrm{tr}}$ is defined nowhere. Clause 4 flat has the wrong codimension. Clauses 1, 3 are correct. |
| S3202 | Wrong | no | $\delta = 2$ Branch B: $P \equiv 1$ is false ($T$ = 1/4, 1/4, $-\frac12(-1)^Q$, $P = Q$). $\delta = 1$ formula for $P\vert_F$ false. Thresholds $k+3$, $k+2$ contradict route and E1. Route degree bounds hold. |
| S3203 | Wrong | no | Clause 2: sealed $\Phi_T$ is not the route's and fails at $e = (4,4,2,1)$. Clause 1 even weight contradicts its own "Moreover". Clause 3: $\mathrm{Ov}_5(H) = \emptyset$ example, threshold $k+4$ fails (E2). $b_{\mathrm{deep}}^* \le 6$ holds. |
| S3204 | Wrong | no | Clause 1 "contradicting $\Lambda_k$-capture" is false: survivors may lie in $U_{\le T_*}$ (explicit decomposition). Clause 2 sums are right given the route's $b_{\mathrm{deep}}^*$; S2783(4) does not exist; $\mu_0 \in \{2,3,4\}$ is an unstated hypothesis. |

## Shared constructions

Both are exact decompositions with every correction term a singleton, so $H = T$ and $U_{\le T_*}$ is a set of points. Take $T_* = k$. Nothing in the batch assumes a decomposition is optimal, and the phantom copies are allowed by the sealed texts.

**E1** ($k = 1$, $n = 6$). $Q(x) := (1 \oplus x_3)(1 \oplus x_5) \oplus (x_3 \oplus x_4)x_3 \oplus (x_5 \oplus x_6)x_5$. Direct check: $Q = 1$ on all of $\Lambda_1$. A 2-cell $T$ with pieces $\frac12$, $-\frac12(-1)^Q$ on $\mathbb{F}_2^6$ has $g_T = Q$. Add the singletons $-\mathbf{1}_{\{y\}}$ for $Q(y) = 1$, $|y| \ne 1$. Then $\Omega_T^\circ = \Lambda_1$, $F_*(T)$ is the odd-weight hyperplane ($d_* = 5$), and $W := e_1 + \langle e_1+e_2,\, e_3+e_4,\, e_5+e_6\rangle \subset F_*(T)$ has $Q|_W = (1 \oplus y_1)(1 \oplus y_2)$, so $Q = 1$ on $W$ exactly at $e_1, e_2$ and $W$ carries no singleton. So $W$ is unpunctured of dimension $3 = k + 2$. General $k$, $n = 2k + 4$: add core pairs, $x_0$ one end of each. $\Lambda_k \cap \{Q = 1\}$ contains every weight-$k$ vector with at most one coordinate among $x_3, \dots, x_6$, so $W \subset F_*(T)$ again, with $\dim W = k + 2$, $Q|_W = (1\oplus y_1)(1\oplus y_2)$ and $|x| = k + 2(y_1 + y_2)$ on $W$.

**E2** ($k = 1$, $n = 10$). $Q_1 := Q$, and $Q_2$ the same polynomial on the pairs $(7,8), (9,10)$. Both equal $1$ on $\Lambda_1$. The four pieces $\frac14(1 - (-1)^{Q_1} - (-1)^{Q_2} + (-1)^{Q_1 \oplus Q_2})$ sum to $Q_1Q_2$: Type $4+0$, $e = 4$, deep. Add singletons as in E1. $F_*(T)$ is the odd-weight hyperplane; $W := e_1 + \langle e_1+e_2, e_3+e_4, e_5+e_6, e_7+e_8, e_9+e_{10}\rangle$ is unpunctured of dimension $5 = k + 4$. General $k$: $n = 2k + 8$, as in E1.

## Notes per card

### S3184

- Checked Thm 5.1. Exactness on $\mathcal{Q}_j$, banking, and $n_R \ge \alpha^R n$ hold. Promoted sets are disjoint: a piece of $F_{\mathrm{prop}}^H(\mathcal{Q}_{i-1})$ is not full on $\mathcal{Q}_{i-1}$, while a piece promoted earlier is. $\mathrm{cl}_{\mathrm{fc}}$ (S2884) gives $T_i \subseteq$ the promoted set, hence $\ge tR$.
- Fault: the step only asks $n_j > T_*$, not $n_{j+1} > T_*$ (S2886 asks it). S2882 defines $L, F_{\mathrm{full}}^H, F_{\mathrm{prop}}^H$ only for $d > T_*$; the proof silently needs it ("remains in $F_{\mathrm{full}}^H(\mathcal{Q}_R)$").
- Example: $k=2$, $T_*=3$, $t=1$, $n=6$, $s_1 \equiv 2$. $A = \{x_4+x_5+x_6=0\}$, $A_b = A \cap \{x_1=b\}$. Pieces: 13 copies of $\frac{1}{13}\mathbf{1}_A$, $-\mathbf{1}_{A_0}$, $-\mathbf{1}_{A_1}$, and $\mathbf{1}_{\{y\}}$ for $y \in \Lambda_2^6$; $M = 30$. Step along a copy of $A$: $\mathcal{Q}_1 = \mathbb{F}_2^{\{1,2,3\}}$, $n_1 = 3 \le T_*$, $g_{\mathrm{full}} = 1$, so $R = 1$, $M_{\mathrm{del}} = 0$, $s_{\mathrm{full},1}^{\mathrm{act}} = 13$. Then $|L| + |F_{\mathrm{prop}}^H| = 18 > 17 = M - M_{\mathrm{del}} - s_{\mathrm{full},1}^{\mathrm{act}}$. If instead $F_{\mathrm{full}}^H$ counts only dimensions $> T_*$, then $s_{\mathrm{full}}^{\mathrm{act}} = 0$ and the first display fails.
- Smaller: $k \le s_1(m) < m$ is unsatisfiable at $m = k$, so the domain must start at $k+1$; clause 3's $\lfloor \alpha m \rfloor$ leaves that class, which the proof does not need. $\alpha \ge 1$ and $M < t$ are outside the proof; $\alpha \ge 1$ still holds directly. S3182(2) is stated minus $U_{\le T_*}$ and for $\mu \ge 2$; the double count covers the sealed form in one line.
- Repair: add $n_R > T_*$ to the second display, or $n_{j+1} > T_*$ to the step. Then every clause is proved.

### S3185

- Clause 1 is trivial and true.
- Clause 2 first bullet false. $(\langle 0_J|X^{\mathbf{1}_J}f)(z) = f(1_J, z)$, and for $f = \mathbf{1}_{\Lambda_k}$ the weight is $\ge k+1$, so the value is $0$. At $k=3$, $n=8$: the card says $\mathcal{K}_{J,g}|D^8_3\rangle = |D^4_3\rangle - |0000\rangle$; the truth is $|D^4_3\rangle$. The card's own Proof Sketch computes $0$; route Thm 6.1(2a) has the correct identity.
- The sign-flip sentence uses $X^g$ with no $Z$ part. With $\tau = i^{x_1}(-1)^{x_1x_5}$, $1 \in J$, $5 \notin J$, the ratio is $i(-1)^{z_5}$ and $1 + \varepsilon i(-1)^{z_5}$ is nowhere zero, so "reduces to a hyperplane when $\Delta_g q \not\equiv 0$" fails. The route uses $g_{l'}(\mathbf{1}_J) = \epsilon i^{\cdot} X^{\mathbf{1}_J}Z^u$.
- Clause 2 multi-piece: the route's $\ell$ is the logical dimension of a code holding the pieces (S2764); the card sets $\ell = |L_{\mathrm{code}}|$ and drops the code. $k=3$, $\ell=1$, $s=6$, $C = \{c_i\}$, $Y = \{y_i\}$ disjoint, $W = \{\sum_C x = 0\}$, $q = \sum_i x_{c_i}x_{y_i}$: $g \mapsto (\Delta_g q)|_{x_C=0} = \sum_i g_i x_{y_i}$ is injective, so the joint kernel is $0$, not $\ge 4$.
- Clause 3 false: $\tau_l \equiv 1$, $\varepsilon = 1$ gives $2\tau_l$, full support; $\tau_l = i^{x_1}$, $1 \in J$ gives $1 + \varepsilon i \ne 0$, and it is not of the form $(-1)^{\text{affine}}$. Route Thm 6.1(3) lists this third outcome.
- Route Thm 6.1 is not certified here, since it is not the sealed text; a successor should state it, not this card.

### S3186

- Route Thm 7.1 proves a recurrence and a trigger. Neither branch of the card is in the route; the Proof Sketch is the only source.
- Clause "0 for $k \in \{5,7\}$": $\binom{5}{5} = 1$. Also a $d$-flat may hold more than $\binom{d}{k}$ weight-$k$ points: the odd-weight vectors of $\mathbb{F}_2^6$ are a 5-flat with $20 > \binom{5}{3}$; the correct cap is $D_k(5)$.
- "S2422 vanishes identically on every cell of dimension $\ge 6$": false and unsupported, S2422(2) needs $d \ge d_{\mathrm{cut}}(|T|+1) + 3|T| + \lceil\log_2 M\rceil + 2$. Example: $k=3$, $W = \{x_1+\dots+x_{n-1} = 0\}$, three copies of $\frac13\mathbf{1}_W$ plus singletons: $y = e_1+e_2+e_n$ lies in $\mathrm{Ov}_3^{(\ge 2)}$, $s_0(W) = 1$, and $g_T(y) = 1$.
- Shifted bound: the hypothesis covers only origin-containing $W_l$. $k=3$, $n_r=6$, $s_*=3$, $T_*=3$, three copies of $\frac13\mathbf{1}_{\{x_1=1\}}$ plus singletons: $y = e_1+e_2+e_3 \in \mathrm{Ov}_3^{(1)}$, $|\Lambda_3^{(1)}(W)| = \binom{5}{2} = 10 > 6 = n_r\binom{2}{2}$.
- Branch B: $c_0$ is undefined; S3180(5) and S3183(3) do not exist (S3180(2) gives the class bound, nothing gives "swap-pair pruning"); "$|D^{n_r-(k+1)}_k\rangle - |0\rangle$" repeats the S3185 error. Setting $x_u = x_v = 0$ eliminates no piece. The clause "$|\Lambda_k^{(\ge 1)}(W_l)| \le \dots$" is true by a direct count.

### S3187

- Clause 1: "terminates at $r \le R$" for a fixed arbitrary $R$ has no proof. Route Thm 8.1 calls the actual terminal step $R$; the cascade can run up to $\min(M, n)$ steps, e.g. along padded nested hyperplanes. Not refuted: the hypothesis $M \le 3\delta_0(n/k)^{k/(R+1)}$ may be empty, and no decomposition that small is known.
- "Full-support pieces eliminated up to a phantom defect" is unproved: S3184 deletes $D_j$ only if $g_{\mathrm{full}} \equiv 0$. "$s_0 < \alpha n_r$" needs $\le$ when $\alpha n_r \in \mathbb{Z}$. S3182(3) does not exist; (2) is meant. The cone bound itself holds.
- Clause 2: the route's hypotheses are core-regularity ($g_{\mathrm{full}}^{\mathrm{deep}} \in R$, $n_R \ge a_N - 1 + \lceil\frac{k}{2}(a_{\mathrm{full}}+3)\rceil$) and a bound on $h_{\Delta_3^{\mathrm{out}}}(k)$. The card drops both. It also ignores $L(\mathcal{Q}_r)$ in "total coverage multiplicity". The engine "S3115" is not a card, and S2889 (used by the route) is not in `uses`.
- $R \ge 1$ is fixed, yet the card concludes for $R = 0$. Route has $\delta_0 \le 1/4$, the card $\delta_0 < 1/2$.

### S3188

- Evidence: `scripts/r31_45_subcube_self_reduction_check.py` exists. Recorded output: only the five lines quoted in route 45 section 9; no log file in the repository; the runtime $0.15$s appears nowhere but the card; Test 3 has no output line.
- Test 1: card says linear flats, $s_0 \in \{6..10\}$, $c \le 4$, "direct enumeration". Script lines 88-95: $s_0 \in [5,17]$, $c \le 5$, random $b$, no enumeration. Lines 100-103 are partition identities on the same data.
- Test 2: card says $M \in \{6,8\}$, $s_0 \in \{6,7,8\}$, $k \in \{3,5\}$. Script lines 119-129: $n \in \{8,9,10\}$, $k = 3$, $M = 6$. The counts 120, 2400 match. The inequality $|\mathrm{Ov}_3^{\mathrm{cone}}| \le \frac13\sum\binom{s_0}{k}$ is never computed. The shifted-subcube bullet is tested only on single flats at weight 1, and as written it is meaningless ($2^{s_0}$ points cannot biject onto a layer).
- Test 3: no such code. S3183 and $G_{\mathrm{sym}}^{\mathcal{Q}}(W) = G_{\mathrm{sym}}(A) \cap \mathcal{Q}$ (true) are untested.
- Test 4: card says $(k,s_0) = (3,7), (5,8)$ with a piece $W_2$. Line 297: $(9,3), (10,3), (11,5)$, no $W_2$. Lines 328-329 assert $\langle 0_J|(I-g)\mathbf{1}_{\Lambda_k} = \mathbf{1}_{\Lambda_k}$ on the rest, without $-|0\rangle$; the card's identity is false (S3185), and the script would fail on it at $z = 0$.
- What the script does test, if run: S3180 arithmetic, S3182 slice identities on 6 flats at $k = 3$, the $(k+1)$-contraction, affine ratios. The sealed text is not that.

### S3200

- Setting: "gap-free canonical hyperplane realization over $\mathbb{Q}(\zeta_8)$" is not in S0052 or any earlier card, and $H_{\le T_*}$ occurs only in S3200, S3201. Route 46 section 1 works with any exact decomposition; I read the card that way.
- Clause 4 counterexample: $k = 1$, $n = 5$, $T_* = 1$, $\mathbf{1}_{\Lambda_1} = \mathbf{1}_{\mathbb{F}_2^5} - \sum_{|y| \ne 1}\mathbf{1}_{\{y\}}$, $T$ = the cube, $x_0 = e_1$, $E = e_1 + \langle e_2+e_3, e_4+e_5\rangle$, so $E \cap \Lambda_1 = \{e_1\}$, $d_E = 2$, $b^* = 0$, $d_0^* = 1$. The three other points of $E$ are singletons, $c_l^E = 2$. For $d_0 = 1$ the variety $\mathcal{H}_1(L_l^E)$ is empty, so $\mathrm{Gr}(1, V_E)$ is not covered; the $q$-sum is $0$, and $\sum_{c_l \le 1}2^{-c_l} = 0 \not> \frac12$. If $L_{\mathrm{act}}$ means high pieces only, it is empty and the sums are still $0$.
- The Schubert condition is wrong in general: $U$ hits $B_l$ iff $\dim(U \cap L_l) = \dim(U \cap W_l) + 1$ (S2780(1)), not $\dim(U \cap L_l) \ge c_l$. Punctures with $c_l > d_0$ also hit; S2780(3) gives only $\sum_l 2^{-c_l} > 2^{-d_0}$ over all $l$.
- Same example: "forcing $x_0 + u \in \mathrm{Ov}_{|T|+1}(H)$" in clause 2 is false, since $H = T$.
- Clauses 1-3: $U_{\le T_*}$ is the union over $L$ (S2782, route). The card asks only $W \cap U_{\le T_*} = \emptyset$; the route asks $W \subseteq C_T^H \setminus U_{\le T_*}$. With a high puncture $b$ and no low piece on $W$, clauses 1-3 fail as printed ($P_T^{\ne 0}$ stays $1$ on $W \cap A_b$ for $|T| = 1$). With the route's hypothesis, and punctures $\bigcup_{H \setminus T}A_l \cup U_{\le T_*}$, route Thm 1.1(1)-(3) proves them.
- "Algebraic degree $\le b^*(T)$" is false at $|T| = 2$: relative phase $i^{x_1}(-1)^{x_2x_3}$ gives $P = 1 \oplus (1 \oplus x_1)(1 \oplus x_2x_3)$ of degree 3. $b^* = 2$ there is a support exponent (S2781(3)), which is all the route uses.

### S3201

- Clause 1: correct and proved (route Thm 2.1(1), S2842(2)). The codimension drop on $H_\alpha(x_0)$ is a one-line count.
- Clause 2: $d_{\mathrm{tr}}$ is not in S2783 or the route, which has $d^+_{\mathrm{SL-RM}}$ ($(10,11)$ at $|T|=2$, $k=3$), not $k+2$. E1 refutes "every $U \in \mathrm{Gr}(d_0, V_*)$ meets $U_{\le T_*} - x_0$" at $d_0 = k+2$: $W - x_0$ avoids every puncture. In E1 all punctures on $F_*$ are singletons, $c_l^* = 5 > d_0 \in \{3, 4\}$, so both displayed sums are empty, against $\ge 1$ and $> 2^{-3}$. Covering by $\mathcal{H}_{d_0}$ fails as in S3200.
- Clause 3: bounds on $c^{*,(0)}_l$ are correct by dimension count. The last sentence rests on S3200 (clause 4 of it fails).
- Clause 4: $E_*^{(0)}(x_0) + (x_{\mathrm{piv}} - x_0)$ is a translate, of codimension $r_*$, not $r_* + 1$. S2824 pins $k - r_1 + 1$ coordinates, and route Thm 2.1(3) has codimension $k - r_1 + 1$. The hypothesis uses $b^*$ where S2824(2) needs $\deg P$, which exceeds $b^*$ at $|T| = 2$. Not what the route proves.

### S3202

- Set-up: "by S2783(2)" should be S2784(2). The sealed $\overline{\tau_{l_1}}\tau_{l_2} = -i(-1)^{\tilde q_{12}}$ has no solution for $\delta \ge 2$, where the ratio is $\pm 1$ (S2784(2b)). I use the S2784 convention; I checked $\Phi_{123}$ there by hand, and it is the correct one. The route's $\varpi^3$-normalization is omitted but is without loss (units mod $\varpi^3$ are $\mu_4$).
- Clause 1 first sentence needs $x \in C_T^H$ (route); on $F_* \setminus U_{\le T_*}$ a high puncture can hold a point with $\Phi = 1$.
- Branch A: degree $0$ occurs ($e_1 = 2$, $\delta = 1$, $F = \{x_0\}$ gives $\Phi \equiv 1$), so $\{1,2\}$ should be $\{0,1,2\}$. Harmless.
- Branch B, $\delta \ge 2$ false. On E1 take $T$: $\frac14, \frac14, -\frac12(-1)^Q$ ($e = (4,4,2)$, $\delta = 2$; to avoid equal pieces multiply the second phase by $-(-1)^{|x|}$, which is $1$ on $F_*$). $\tilde\lambda_{12} = \tilde q_{12} = 0$, so $\Phi_{123} \equiv 0$ on $F_*$ and $g_T = Q$. At $y = e_1+e_3+e_4 \in F_*$, $g_T(y) = 0$: not $P \equiv 1$, and $b_{\mathrm{eff}} = 2$. The "valuation $e_3 + 1$" is wrong: at $\delta = 2$ the pair sum has valuation exactly that of $c_{l_3}$. The route has only the two-phase quarter-support bound, which holds.
- Branch B, $\delta = 1$: the exact formula is false. $c = (\varpi^{-3}, \varpi^{-3}, \varpi^{-2})$, $\tau_1 = i^{1+x_1}$, $\tau_2 = \tau_1 i(-1)^{x_1}$, $\tau_3 = \tau_1 i^{x_1}(-1)^{s}$, $s = x_1 \oplus 1 \oplus Q$. Then $g_T = Q$ on E1, $\Phi_{123} \equiv 0$, $P = 1 \oplus x_1 \oplus s$; at the anchor $e_2$, $P = 1$ and the card's formula gives $0$. The degree bound 3 and support bound hold (route: Boolean function of two bits).
- Clause 3: $d_{0,\mathrm{deep}}^* = 4, 3$ are proved. $k+3$, $k+2$ are not in the route (it has $(11,13)$, $(10,11)$ at $k=3$). The $\delta = 2$ cell above with E1's $W$ has an unpunctured flat of dimension $k+2$ inside $F_*$; at $k = 3$, $n = 10$ this refutes the value 5.

### S3203

- Clause 1: "every $x \in \Omega_T^\circ$ has even weight" contradicts the "Moreover" at $e = 1$. Four pieces $\varpi^{-1}\cdot(1, i, 1, -1)$ sum to $1$ with $a = (0,1,0,0)$, odd. Route Thm 4.2(1) has the lock $\mathbf{1}_{e=1 \wedge e_{\mathrm{sh}}=0}$.
- Clause 2: the sealed $\Phi_T$ differs from route Thm 4.2(2) in all three types. Type $2+1+1$, $e = (4,4,2,1)$: on E1 take $\frac14$, $\frac{-1+2i}{4}$, $-\frac12(-1)^Q$, $\frac{1-i}{2}$; they sum to $Q$, and $-1+2i = 1+\varpi^3$, so $\overline{\tau_{l_1}}\tau_{l_2} = 1$, $\tilde q_{12} = 0$. Then $\Phi_T \equiv 1$ while $g_T(e_1+e_3+e_4) = 0$. The route's $\mathbf{1}_{e_1-e_3 \ge 3}$ is right here; the card's $\ge 2$ contradicts S3202.
- Type $2+2$: the card's $\tilde\lambda_{34} \oplus \mathbf{1}_{\delta=1}$ is linear, so Branch B removes no quadratic bit and "$2+2+2$" does not follow. Type $4+0$: the card adds $\tilde\lambda_{12}\vee\tilde\lambda_{13}$; zeros $(1,1,-1,-1)$ and $(1,i,-1,-i)$ show it does not vanish on zeros. Route: $\tilde q_{12} \oplus \tilde q_{13} \oplus \tilde q_{14}$.
- "Pair sum valuation $e_1 - 1$" is wrong: for $e_1 - e_3 \ge 2$ the ratio is $\pm 1$ and the valuation is $\ge 2 - e_1$.
- Clause 3: on E2 with $E = e_1 + \mathrm{Even}(\{2,\dots,10\})$, $\dim E = 8$, $H = T$: $\mathrm{Ov}_5(H) = \emptyset$, and all punctures have $c_l = 8$, so "$W \cap \mathrm{Ov}_5(H) \ne \emptyset$" and the Kraft sum over $c_l \le 7$ both fail. E2's $W$ refutes $d_{\mathrm{tr}}^* = k+4$ ($n = 14$ for the value 7). The route has $(16,17)$ at $k = 3$.
- Survives, checked by hand with corrected constants (route's proof adds $\oplus\mathbf{1}_{e_1-e_4=2}$; Hierarchy II needs $\oplus 1$ for $\delta \le 2$, as its proof line shows): $b_{\mathrm{deep}}^*(4) \le 6$, and $\le 5$ for $e_1 - e_3 \ge 2$ by a second linear lock on $\Omega_T^\circ$.

### S3204

- Clause 1, bullets 1, 2: true by direct linear algebra (S2842(2); $x_0 \notin B^E_l$), though route Thm 5.1 states Stage 1 on $A_T$, not on $E$. $\mathrm{Ov}_{|T|+s}(H)$ needs $l_j \in H$, which the undefined $H_{\le T_*}$ does not ensure.
- Bullet 3 counterexample: $k=1$, $n=9$, $T_*=1$; $Q$ of E1 ignoring $x_7, x_8, x_9$; $T$: $\frac12$, $-\frac12(-1)^Q$; one more deep piece $b$: $\frac{1-i}{2}\mathbf{1}_{A_b}$, $A_b = \{x_1 = 1,\ x_2 \oplus x_3 = 1\}$, which misses $\Lambda_1$; singletons elsewhere. $\Omega_T^\circ = \Lambda_1$, $E = e_1 + \mathrm{Even}(\{2,\dots,9\})$, $\dim E = 7$, $E \cap A_b$ has codimension 1, $\mathrm{Ov}_4(H_{\mathrm{deep}}) = \emptyset$. $g_{T \cup \{b\}} = Q + \frac{1-i}{2} \ne 0$ on all of $B^E_b$, yet the decomposition is exact: every survivor lies in $U_{\le T_*}$. No contradiction arises. The step needs $B \cap U_{\le T_*} = \emptyset$ and no shallow high piece. "Chevalley-Warning" should be Reed-Muller distance. This bullet is not in the route.
- Clause 2 arithmetic checked: $2$; $5$ or $4$; $11$ or $9$; the comparison values $(9,18,30)$ and $(2,8,17)$ agree with S2422, S2783. It rests on route Thm 3.1, 4.2, not on S3202, S3203 as sealed. S2783(4) does not exist. $\mu_0 \in \{2,3,4\}$ is false in general (six pieces $\pm\frac12$ on one flat, four plus, two minus, make a realized deep 6-cell).
- Terminal-cell bounds: if no puncture of any kind meets $F_*(T)$, then $1 \ge 2^{\dim E - b_{\mathrm{deep}}^*}$ gives the first, $r_* \le k - r_1$ the second, and $|\Omega_T^\circ| \le D_k(d_*)$ the third. Printed with $U_{\le T_*}$ alone, high punctures are not excluded. Not in route Thm 5.1, whose cuts carry $T_*$.
