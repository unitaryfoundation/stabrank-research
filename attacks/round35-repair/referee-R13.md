# Referee R13 (round 35): S3029, S3040-S3045, S3060-S3062

## Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3029 | Wrong | no | Preamble $D_k(T_*)=O_k(\log^{\lfloor k/2\rfloor}n)$ false: $D_k=\sum_{j\le k}\binom dj$ gives $\Theta_k(\log^k n)$; S2140 irrelevant. Every stated rate inherits it. Inequalities hold; only polylog exponents fail. |
| S3040 | Overclaimed | no | Clause 2: chain $2^{k-D}-1\ge2^{k-3(m-1)}-1\ge1$ false for $D<k\le3(m-1)$ (e.g. $m=2$, $k=3$, $D=2$). Only $2^{k-D}-1\ge1$ proved. Lucas bound true; route proof wrong, repaired. |
| S3041 | Minor | yes | All clauses re-derived, including both S2741 branches and the $k=7$ sign table. Only slip: "$k\ge1$" lists $k=1$, excluded by the preamble $k+1\ge4$. |
| S3042 | Minor | yes | Clauses 1, 3 correct. "Moreover" for $|T|\ge4$ has no proof in the route; top-monomial plus RM and S2545(3) on $Q^+$ repairs it in three lines. |
| S3043 | Correct | yes | Every identity, union bound and boundary count re-derived from S2560, S2721, S2725, S2743. |
| S3044 | Wrong | no | Clause 3(i), (iii) fail for cells with shallow pieces: explicit decomposition has $s_0=n$, $|\Omega|=1$, all $W_w=0$, right side $O_k(\log n)$. Clause 2's fc-bound and $O(\log nM)$ also unproved. Clause 1 fine. |
| S3045 | Minor | yes | Read, not run; no stored log. Script tests each clause at stated sizes; all asserts forced by hand. Weak: one $q^\star$ per $k$; clause 4 is an $\mathbb F_2$ proxy. Header "$<80$ KiB" is exactly 80. |
| S3060 | Overclaimed | unknown | Route Thm 1.1 is 2-adic locking mod $\varpi^{-e_{\rm sh}}R$; no card clause occurs there. S2861, S2863, S0425, S2340 say nothing attributed. Scalar equation drops a unit; signs are per cell. |
| S3061 | Overclaimed | unknown | Route proves congruences with two sign classes; card claims exact $\tilde c_3=\tilde c_4$ for all siblings. Signs on $A_{123}$, $A_{124}$ unrelated, so no cancellation. Sealed text contains "Wait:". |
| S3062 | Overclaimed | unknown | $\mathcal G_2(k)$, $\Delta_e$, path formula absent from S2621, S2622 and route; route Thm 2.2 is 2-adic on $\mathcal G_{2,3}$. Rests on S3060, S3061; two-value collapse ignores point-dependent phases. |

## Notes per card

### S3029

Checked Theorem 6.1 of route 37 against S3026(1), S3027(2), S3025(1) (the last referee-confirmed in the round-32 review). Threshold is consistent: $a_2=a_N$ (S3100).
- Fault (preamble, false): "$D_k(T_*)=O_k((\log n)^{\lfloor k/2\rfloor})$ ([[S2140]])". S2140 classifies flats inside $\Lambda_k$; it says nothing about slices. Route 37's $D_k$ is S2420's $\sum_{j\le k}\binom dj$ (its Thm 1.1 proof, and S0065 in Thm 2.1), so $D_k(T_*)\ge\binom{T_*}{k}=\Theta_k((\log n)^k)$ (S3100(3), S3220(1)).
- The other reading, S2345's formula $D_k(T)=\sum_j\binom{k}{2j}\binom{T-k+j}{j}$, does not rescue it: then $|A\cap\Lambda_k|\le D_k(\dim A)$ fails, since a $T$-dimensional coordinate subcube has $\binom Tk$ layer points ($k=3$, $T=6$: $20>13$). So the "exact flat-slice maximum" in S2345 and S2346 is false too (outside my batch, flagged for the coordinator; same error as review section 2, cause 2).
- Route §6 prose itself says $O(M^3(\log n)^7)$ and $\Omega((n/\log n)^{7/3})$, against the Theorem.
- What is proved: the inequalities $M\ge\delta\binom nk/((B_{\rm tot}+1)D_k(T_*))$, clause 2's bound (algebra checked), and clause 3's display (leaf terms taken from S3025(1) directly, not after the split in S3026(1)), all with S2420's $D_k$. Resulting rates: $n^{2+\epsilon_0}/(\log n)^k$ in (1), (2); $(n/\log n)^{7/3}$ at $k=7$, which still gives $\omega(n^{2.33})$; $(n/\log n)^{10/(5-2\epsilon_0)}$ at $k=5$. S0623 still applies.
- Second slip, $k=5$: even with the card's $D_5$, inverting gives $(\log n)^{4/(5-2\epsilon_0)}$, not $(\log n)^{4/5}$; also the step needs $\epsilon_0\le3/2$.
- Unstated: S2880 needs $\varpi^3$-normalized $\mathbb{Q}(i)$ coefficients, not "an optimal decomposition" as such (harmless, inherited from S2890); S2420 and S3100 are not in `uses`.

### S3040

Clause 1: correct (S2621(1), S2741(2)). Clause 2 first bullet: correct (S2742(1), RM distance on $Q_S$).
- Fault, clause 2 second bullet: the chain $2^{k-D}-1\ge2^{k-3(m-1)}-1\ge1$ has a false last link for $D<k\le3(m-1)$: $m=2$, $k=3$, $D=2$ gives $0\ge1$, realized by $\frac12+\frac12(-1)^{y_1y_2}$ on $\mathbb F_2^n$ with the remainder in single points, at $x=\mathbf 1_{\{3,4,5\}}$. Only $2^{k-D}-1\ge1$ is proved. Deleting the middle term repairs it.
- Clause 3 true, but the route's proof of $w_{\max}\ge r-k$ is wrong ("$r-2^b+k>r-k$" fails at $k=3$, $r=31$; $w=2^b-1\notin[k,r]$ at $r=k=3$). Repair: $w:=(r-k)\vee k$ (bitwise) has $r-k\le w\le r$, contains the bits of $k$, so $\binom wk$ is odd by Lucas; and $\binom{2^b-1}{k}$ is odd when $k\le2^b-1$.

### S3041

All three clauses checked by hand.
- (1) identity correct; both S2741(1) branches go through ($\ell$ is $\mathbb{Z}_4$-quadratic: $\oplus y_r\equiv\sum y_r+2e_2(y)$).
- (2) identity correct. A form constant $q_0$ on $\Lambda_1\cup\Lambda_2$ has value $q_0+\alpha$ at weights $0,3,7$, $\alpha\in\{0,2\}$. Case-by-case on $(\alpha_{12},\alpha_{13})$ against $\mathcal Z$ confirms: $(0,0)$ gives $g=0$ at all three weights, otherwise $g\ne0$ at all three. The route's Theorem formula $q_0+\binom{|y|+1}{2}\alpha$ is wrong (its "Wait:"), but that formula is not on the card.
- (3) counting identical to the route; the $k=3$ indicator follows from S2741(2); $k=7$ from (2).
- Slip: the Statement lists $k=1$, where the stencil meets $\Lambda_k$ and has 2 points. The preamble $k+1\ge4$ excludes it, so nothing fails.

### S3042

Clauses 1, 3 correct, including the count $(M-m)2^{d^{\rm fc}_{\rm cut}(m+1)}$ and $T_*\le d^{\rm fc}_{\rm cut}(m+1)$.
- Clause 2 first display correct. On a coset, S2742(1) rests on S2741(1) only, so $0\in A_T$ is not needed.
- Clause 2 "Moreover" for $|T|\ge4$: the route gives no argument. Repair: $F:=P_T^{\ne0}|_Q$ has degree $\le3(|T|-1)<d$; take a top monomial $S_*$ and $i_*\notin S_*$; setting $u_{i_*}=1$ keeps $S_*$, so $g\not\equiv0$ on $Q^+$; RM and S2545(3) on $Q^+$ give $2^{d-1-D_{\rm fc}(T)}$.

### S3043

Every clause re-derived: the $\mathrm{Ov}_{t+1}$ equivalence, the $w=1,2$ decompositions (S2743(1), S2725(1), S2721), the bound on $P_{\mathcal Q_0}$, both exact double counts, the union bound with factor $t+1$, and the boundary count by inclusion-exclusion. The route's side bounds $\le|L|T_*$ and $\le|L|D_2(T_*)$ are not on the card.

### S3044

Clause 1 correct (S2820(2), S2821(1)). Clause 3(ii) correct (S2821(3)). Clause 2 main bounds correct (S2763(2), S2821(3); the proof of S2763 needs only $T'$ meeting $E^{(0)}_{\ker}(x_0)\setminus\{x_0\}$).
- Counterexample to 3(i), 3(iii): $k\in\{3,5,7\}$, $x_0=\mathbf 1_{[k]}$, $A_s=x_0+\mathrm{Even}([n]\setminus[k])$, telescoping partition $A_s\setminus\{x_0\}=\bigsqcup_jF_j$. On $\mathbb F_2^n$ put $\tau_1=1$, $\tau_2=(-1)^{y_n}$, $\tau_3=i^{y_n}$; then $\frac12\tau_1-\frac i2\tau_2-\varpi^{-1}\tau_3\equiv0$. So
$\mathbf 1_{\Lambda_k}=\sum_{x\ne x_0}\mathbf 1_{\{x\}}+\mathbf 1_{A_s}-\sum_j\mathbf 1_{F_j}+\frac12\tau_1-\frac i2\tau_2-\varpi^{-1}\tau_3$.
- Here $H_{\rm deep}=T$ with $e=(2,2,1)$, $s_0=n$, $M\le2\binom nk$, $x_0\notin U_{\le T_*}$, so $\Omega_T^{\rm cone}(k)=\{x_0\}$, with $x_0$ on the shallow $A_s$. For (i) add a zero-sum deep triple on an $F_j$ of dimension $T_*+1$: the right side is $O_k(\log n)$, the left is $n$.
- For (iii): all punctures lie in $\Lambda_k\cup A_s$, weights $k+2\mathbb Z_{\ge0}$, so $W_1=W_2=W_{k+1}=0$ ($W_3=0$ at $k=7$): every polynomial is $0$ but $|\Omega|=1$.
- Cause: S3041, S3042 need $x_0\in C_T^H$; deep cells allow shallow pieces at $x_0$ and on $Q^{(0)}_{\rm fc}$, and (i) also drops the $T_*$ term. For optimal decompositions (i), (iii) remain unproved.
- Clause 2 also overclaims: "$O_{k,\mu_0}(\log(nM))$" needs $T_*=O(\log(nM))$; and $s_0\le d^{\rm fc}_{\rm cut}(|T|)+k$ does not follow, because the hypothesis bounds $\dim(E^{(0)}_{\ker}\cap A_{T'})$ by $d_{\rm cut}(|T|+1)\ge d^{\rm fc}_{\rm cut}(|T|+1)$. Degenerate $r_1=k$ gives $D_{-1}$ (inherited from S2821(3)).

### S3045

Read, not run; no stored log. Does the script test what the card claims? Clause by clause, yes, at the stated sample sizes; I checked every `assert` by hand and all are forced, so a run exits 0.
- Clause 1: the 1,500 "Case-2" sums use one fixed $q^\star$ per $k$; $g/\tau_1$ is $0$ where $q^\star=0$ and $2$ where $q^\star=2$, whatever $q_1$, $\ell$ are, so $g(\mathbf 1_S)=0$ is just the asserted $q^\star(\mathbf 1_S)=0$. An example, not a search; 2-term and Case 1 are not tested (not claimed).
- Clause 4: tests an $\mathbb F_2$ proxy $W_w:=|\mathrm{supp}\,P\cap\Lambda_w|$ for random degree-2 $P$, not cells; no indicator $\mathbf 1_{0\in U\cup U_T^H}$; right sides are huge for random $P$, so nearly vacuous. Hull rank is run only at $(k,s_0)=(3,6),(5,7),(7,8)$, and "collapsing" is by hand.
- Slip in the sealed header: `(1024,10)` int64 is exactly $80$ KiB, not $<80$; that line is a hard-coded print, and peak RSS is sampled by `run_capped`. Clause 4 tests S3044(1) only, the correct clause of S3044.

### S3060

The pointer proves a different theorem. Route Thm 1.1 is 2-adic: on deep 3-cells, locks $c_{l_3}$ modulo $\varpi^{-e_{\rm sh}}R$, with $\delta=E-e_3$ a valuation gap and $c_l$ unnormalized. The card's $d_{\max}\ge8$, $r=d_{\max}-\delta$, $\Omega$, $\varepsilon_a$, $\tilde c_a$ occur nowhere in §1; $\delta$ there is a dimension deficit. Thm 1.1 rests on S2401, which is not in `uses`.
- (1): S2861(3), S2863 say Ov$_4$-avoiding 3-cells are isotropic for the relative form $B_{\beta_{12}}$. They give no phase equality, and they need $r_{12}\ge1$, while the card's hypothesis $q_1|=q_2|$ makes the relative form trivial; the card's $\Omega$ is the absolute form of $q_1$.
- (2): evaluating (1) gives $(-1)^{q_{12}(x)}i^{\ell_0(x)}\sum_a\tilde c_a=\binom nk^{-1/2}$, and the unit is dropped. S0425 ($a_{\max}$) and S2340 (code merging) contain no 2-cell locking. $\varepsilon_a$ are per 3-cell and need not hold at a pure 2-cell point; route Regime B has $\tau_2=+\tau_1$ on the 3-cell against $\tau_2=-\tau_1$ on pure deep 2-cells ($\zeta_{12}=-1$, S2861). The conclusion omits $A_{12}^\circ\ne\emptyset$, yet S3061(2) lets pure 3-cells exist without it.
- (3): contradicts the preamble ($A_{123}\subsetneq A_{12}$ against $\dim A_{123}=r$); S2522 has no "shift vector"; S2861 forbids no hyperplane rank.

### S3061

Route Thm 2.1 proves congruences modulo $\varpi^{-e_{\rm sh}}R$ for a fixed leader pair: one class at gap 2, two classes $S_\pm$ at gap 1, then a single value on a 2-cell component.
- (1): rests on S3060(1) (see above).
- (2): the card claims exact equality $\tilde c_3=\tilde c_4$, for all siblings, across dimensions. Unproved: the $\varepsilon$ of $A_{123}$ and of $A_{124}$ are unrelated, so $\tilde c_1+\tilde c_2$ need not cancel, and the route's own two classes $S_\pm$ show the sign matters. The sealed text contains "Wait:" and its hypothesis ($A_{12}^\circ\ne\emptyset$) empties the clause by S3060(2); "more generally" leaves the stated hypotheses.
- (3): same sign assumption at $x$, $y$, $z$.

### S3062

Route Thm 2.2 is 2-adic: the component graph $\mathcal G_{2,3}$ of $\widehat\Gamma_2^{\rm deep}$, shallow holonomy, and $\Delta_T=(d_{\mathcal K_3}-\varpi^\delta d_{\mathcal K})\tau_{l_3}=0$ for chosen roots.
- The card's $\mathcal G_2(k)$, $\mathcal G_3^{\rm symp}(k)$, $\Delta_{e_s}$ and path formula are in neither S2621 (zero-vanishing) nor S2622 (Kraft, induction, phantom cancellation), nor in route §2.
- (1): rests on S3060(2), S3061(2). "$\tilde c_m=0$" is a contradiction in S3060, so pure exchange cells do not exist there and the clause is vacuous if S3060 holds.
- (2): reduces to 2-cell edges, where $c_u\tau_u(x)+c_v\tau_v(x)=1$ has point-dependent phases: $\tau_2(x)=1$, $\tau_2(y)=-1$ gives $c_2$, $1-c_2$, $1+c_2$, three values. The two-value law needs a global sign coherence that nothing proves.
