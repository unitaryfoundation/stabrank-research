# Referee N08, round 36

Batch: S2740, S2741, S2742, S2743, S2744, S2745, S2746.
Proof file: `attacks/round31-argon/23-lower-weight-shells-pinning.md`.

Judged before opening any referee file or any card's History; neither was opened at all. All checks are by hand; no script was run. Scope of the search for repeated defects: none was run, because the coordinator withdrew Bash.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2740 | Correct | yes | All three clauses verified by direct coefficient expansion, including all three $m=5$ identities and the parity of $\binom{m+1}{2}$. |
| S2741 | Minor | yes | Route's branch $z'=-z$ is false ($c=(1,-(1-i),1)$ reaches it). The sealed classification still holds by a two-circles and cross-product repair; clauses 2 and 3 are correct. |
| S2742 | Wrong | no | Clause 3 has no bound on $k$ beyond $k\ge3$ and fails at $k=4$: explicit 13-flat decomposition on $\mathbb F_2^5$. The route proves $k=3,5$ only, and at those values every clause holds. |
| S2743 | Wrong | no | Weight-1 inequality fails: a low flat missing $0$ holds $\dim+1$ weight-1 points, giving $4\le3$ on $\mathbb F_2^5$. The $\log_2$ forcing also fails when $T$ has non-leaders. Kraft sum rule stands. |
| S2744 | Wrong | no | The "or at $k=5$" equivalence fails: a quadric can vanish on $\Lambda_1\cup\Lambda_2$ with $P(0)=1$. Explicit decomposition on $\mathbb F_2^6$. All other clauses hold. |
| S2745 | Correct | yes | Both clauses follow from the weight count on $Q_S$, double counting, and S2562(1) minus the cone term. |
| S2746 | Overclaimed | no | Clause 2's triples vanish by construction, so nothing is tested; clause 3 tests $k=3$ only when $P(0)=0$; S2742 has no $\mathbb F_2$ identity. No failure found; not rerun. |

## 2. Clauses that stand

- **S2742:** clause 1; clause 2 (both bullets); clause 3 at $k\in\{3,5\}$. The same proof gives clause 3 at every $k\equiv1,2\pmod 4$, and at every $k\ge3$ with $W_0^{\mathrm{ext}}=0$. The correct side condition is "$W_0^{\mathrm{ext}}=0$ if $k\equiv0,3\pmod 4$".
- **S2743:** clause 1 in full. In clause 2: the covering of $A_T\setminus U_{\le T_*}$ by $H_{\ge e_T}\setminus T$ (repaired in the notes); the Kraft sum inequality and its dichotomy. The weight-1 inequality holds with $|L|\cdot(T_*+1)$ in place of $|L|\cdot T_*$. The forcing bound holds with $|H_{\ge e_T}\setminus T|$ in place of $|H_{\ge e_T}|-|T|$; the two agree exactly when $T=T_{\max}(T)$, so the sealed form stands for every all-leader $T$.
- **S2744:** the preamble; the equivalence with $\Lambda_0\cup\Lambda_1\cup\Lambda_2$; both bullets of Branch 1; all three bullets of Branch 2. Only "or at $k=5$, $\mathcal Q_0(A_T)\cap(\Lambda_1\cup\Lambda_2)\subseteq Z_T^{\mathrm{mod}}$" fails.
- **S2746:** clause 1 agrees with the script as read (2048, 5000, 8 and the 4 shifted forms are all correct counts). Clause 2 stands only as a record of zero assertion failures. Clause 3 stands at $k=5$, and at $k=3$ on the trials with $P(0)=0$.

## 3. `uses` corrections

- **S2740:** the proof invokes no card. Never invoked: S0047, S2560, S2562, S2568 (the last two only set up $\mathcal Q_0$ in prose; the card lives on $\mathbb F_2^m$).
- **S2741:** invokes S2740 only. Never invoked: S0047, S2241, S2402, S2560, S2562.
- **S2742:** invokes S2741, S2562, and S2740 through S2741; S2560 and S2568 give $\mathcal Q_0(A_T)\subseteq A_T$; S2142 gives the phase form. Never invoked: S0047, S2421. Unlisted, notation only: S2402 for $C_T^H$.
- **S2743:** invokes S2400, S2540, S2560; S2568 gives $\mathcal Q_0(A_T)\subseteq A_T$. Never invoked: S0047, S1640, S2561. S2240 supplies notation only.
- **S2744:** invokes S2242, S2401, S2742, S2740; S2568 gives $\mathcal Q_0(A_T)\subseteq A_T$. Never invoked: S2403, S2560, S2562, S2566, S2741.
- **S2745:** invokes S2562; S2560 gives the $T_{\mathrm{cone}}$ equality (the route cites S2562 for it). Never invoked: S0047, S1640.
- **S2746:** no correction. `uses` names the cards it tests, not proof dependencies.

## 4. Notes

**S2740.** Clause 1: the coefficients of $c_0$ and $\sum a_r$ on the right are $\binom{m-1}{2}-m(m-2)+\binom m2=1$ and $-(m-2)+(m-1)=1$. Clause 2: with $S_w=\binom5wc_0+\binom4{w-1}\sum a+\binom3{w-2}\sum2b$, both origin-free combinations give coefficients $(5,1,-1)$ and $(5,5,5)$, each $\equiv(1,1,1)$ modulo 4 after $-2b\equiv2b$. Clause 3: $\alpha\in\{0,2\}$ and $\binom{m+1}{2}$ is odd for $m\equiv1,2\pmod 4$.

**S2741.** The route writes $-2=z+z'$, but $z'=-z$ gives $z+z'=0$, so $\beta(\omega+\omega')=-2$, which is not a contradiction. Example: $c=(1,-(1-i),1)$ has $\mathcal Z=\{(-i,1),(i,i)\}$ with $z=-i$, $z'=i$. Repair: solutions are distinct common points of the circles $|w|=|\alpha|$ and $|w+1|=|\beta|$, whose centres differ, so $|\mathcal Z|\le2$. Scaling two solutions to $(1,1,1)$ and $(1,a,b)$ gives $c\propto(b-a,1-b,a-1)$ with $1,a,b$ distinct in $\mu_4$, so the ratios lie in $\mu_4$ and $(1\pm i)\mu_4$. Solving $1-u=(1-s_0i)v$ gives $(u,v)=(s_0i,1),(-s_0i,s_0i)$, which is the sealed $i^{s_0+2s},i^{s_0s}$. Clauses 2 and 3 pass, including $\ell\equiv\ell_0+(1-2\ell_0)N+2\sum\ell_r\ell_{r'}y_ry_{r'}\pmod4$ from $N^2\equiv N\bmod2$. The sets $Q_S$ are taken as downward, as the title says; the sealed clause 2 omits the word.

**S2742.** Counterexample ($k=4$, $n=5$, $T_*=4$). Let $\tau(y)=(-1)^{\sum y_r+\sum_{r<s}y_ry_s}$, which equals $+,-,-,+,+,-$ on weights $0,\dots,5$. Then
$$\mathbf 1_{\Lambda_4}=\tfrac12\mathbf 1_{\mathbb F_2^5}+\tfrac12\tau\mathbf 1_{\mathbb F_2^5}-\mathbf 1_{\{0\}}-\sum_{x\in\Lambda_3}\mathbf 1_{\{x\}},$$
since the first two terms give $1,0,0,1,1,0$ by weight. Take $T$ to be the two full-cube flats: $H=T$, $U_{\le T_*}=\{0\}\cup\Lambda_3$, $W_1^{\mathrm{ext}}=W_2^{\mathrm{ext}}=0$, and $k\ne3$ imposes nothing on $W_0^{\mathrm{ext}}$. The clause says the cell meets $\Lambda_4^{\mathrm{cone}}$ nowhere; in fact the intersection is all 5 points of $\Lambda_4$, and $5\le|\Lambda_4^{\mathrm{rest}}(\mathbb F_2^5)|=0$ fails. **Reading dependence:** the unsealed title names only $\Lambda_3,\Lambda_5$. If clause 3 is read as restricted to $k\in\{3,5\}$, the card is Minor (yes), not Wrong. The sealed preamble says $k\ge3$, so I record Wrong.
Separate slip in clause 1, $|T|=3$, one solution: the route has four equations and its reduction to three covers only dependent $\ell_1,\ell_2$. Repair: $\ell_1=\ell_2=0$ iff $\ell_1+\ell_2+\ell_1\ell_2=0$, of degree 2, so $r=3$. Unsealed Description: "sharpens $3|T|$ to degree 2" compares a system of quadrics with S2142's single polynomial.

**S2743.** False step: "$|A_{l'}\cap\Lambda_1|\le T_*$ for $l'\in L$". For $0\notin A_{l'}$ the weight-1 points are affinely independent, so the bound is $\dim A_{l'}+1$. The route itself writes the $+1$ in its Theorem 4.1(1), then loses it.
Counterexample A ($k=3$, $n=5$, $T_*=3$, $e_{\mathrm{sh}}=10$). Put $p=x_1+x_2+x_3+x_4$, $\mathcal Q=\{x_5=0\}$, $O=\{x_5=0,p=1\}$, $B=\{p=0\}$. Take the Fourier expansion $\mathbf 1_{\Lambda_3}=\sum_a\hat f(a)\chi_a$ (full-cube flats, $\hat f(a)\in2^{-5}\mathbb Z$, so $v_\varpi\ge-10$: shallow) and add the zero function
$$\varpi^{-11}\Big[\mathbf 1_{\mathcal Q}-\mathbf 1_O-\tfrac{i}{i-1}\mathbf 1_B+\tfrac{1}{i-1}\,i^{x_5}\mathbf 1_B\Big].$$
On $(x_5,p)=(0,0),(0,1),(1,0),(1,1)$ the bracket is $1-0-1$, $1-1-0$, $0-0-0$, $0$. Take $T=\{\mathcal Q\}$: $\dim4$, depth $11=e_{\mathrm{sh}}+1$, one leader, $0\in\mathcal Q$, $s_0=4$. Then $L=\{O\}$ ($\dim3$), $H_{\ge11}\setminus T$ is the two copies of $B$ (depth 12), and $C_0(\mathcal Q)\cap C_0(B)=\{1,2,3,4\}\cap\{5\}=\emptyset$. The sealed inequality reads $4\le0+0+3$. Non-minimal, which the card allows.
Counterexample B, forcing ($k=3$, $n=6$, $T_*=3$, $e_{\mathrm{sh}}=12$). Fourier expansion on $\mathbb F_2^6$ plus the zero function $\varpi^{-14}\mathbf 1+\varpi^{-13}\mathbf 1-\varpi^{-13}\mathbf 1-\varpi^{-14}(\mathbf 1_{Q_{00}}+\mathbf 1_{Q_{01}}+\mathbf 1_{Q_{10}}+\mathbf 1_{Q_{110}}+\mathbf 1_{Q_{111}})$, where $Q_{ab}=\{x_1=a,x_2=b\}$ ($\dim4$) and $Q_{11c}$ also fixes $x_3=c$ ($\dim3$, so $|L|=2$). Let $T$ be the three full-cube terms: depths $14,13,13$, one leader, the case the route names. Then $|H_{\ge14}|-|T|=1$, $s_0=6\ge5$, all $c_0=2$; the sealed bound says $\min c_0\le1$.
Citation: S2400(3) is sealed for single flats only. The covering by $H_{\ge e_T}\setminus T$ still holds: apply S2400(1) to $T(x)=\{l\in H_{\mathrm{deep}}:x\in A_l\}$, whose leader count is even, so either a deeper flat or a further flat at depth $e_T$ passes through $x$. Also $c_0$ needs the convention $2^{-c_0}=0$ when $\mathcal Q_0(A_T)\cap A_{l'}=\emptyset$.

**S2744.** $Z_T^{\mathrm{mod}}$ is defined only in the route; the failure below does not depend on that. Counterexample ($k=5$, $n=6$, $T_*=5$, $e_{\mathrm{sh}}=0$). Let $f=1+\sum x_r+\sum_{r<s}x_rx_s$, equal to $1,0,0,1,1,0,0$ on weights $0,\dots,6$. Then
$$\mathbf 1_{\Lambda_5}=\varpi^{-3}-\varpi^{-3}(-1)^f-2\varpi^{-3}\sum_{f(x)=1}\mathbf 1_{\{x\}}+\sum_{x\in\Lambda_5}\mathbf 1_{\{x\}}.$$
Take $T$ to be the two full-cube flats: $e_1=e_2=3=e_{\mathrm{sh}}+3$, $\zeta_{12}=1$, and $U_{\le T_*}$ is weights $0,3,4,5$. The cell off $U_{\le T_*}$ is weights $1,2,6$, so any admissible $Z_T^{\mathrm{mod}}$ contains $\Lambda_1\cup\Lambda_2$. The equivalence then forces Branch 1, but $\bar\tau_1\tau_2=(-1)^f$ is not constant. The route's one-way "if" fails too: Lemma 1.1(3) pins only the top of a subset of size $\equiv1,2\pmod4$, not $0$.
Checked and passing: $r\le2$ in all regimes, including $\delta=1$ (one linear and one quadratic equation from the $\varpi^3$ congruence); the $|T|=2$ collapse (a cell point gives $c_{l_1}+c_{l_2}\zeta_{12}\in\varpi^{-e_{\mathrm{sh}}}R$, wherever it lies); locking $g\in\varpi^{3-e_1}R$ on $Z_T^{\mathrm{mod}}$; the Kraft inequality and forcing.

**S2745.** $T(x)$ and $\Lambda_k^{\mathrm{rest}}$ are undefined in the sealed text but unambiguous. The bound is S2562(1) minus $|\Lambda_k^{\mathrm{cone}}(A)|=\binom{s_0(A)}{k}\mathbf 1_{0\in A}$.

**S2746.** The script and the logged output in the route's §6 exist, and `scripts/run_capped.py` accepts `--gib` and `--floor`; I did not run it, as the brief requires. In `verify_3term_vanishing_pinning`, $q_2,q_3$ are built from $q_1$ so that $g\equiv0$ on the whole cube at $k=3$, and at $k=5$ only $\phi_5$ is added, which vanishes at weight 5 by inspection. So no triple is ever tested for an implication: "confirming S2741" is not earned, and Case 1 is untested. In `verify_degree2_incidence_bounds` the $k=3$ block runs only under `if c0 == 0`, while the card says all 500; the bound does fail for $P(0)=1$ (the polynomial $f$ above on 8 variables has $w_1=w_2=0$ and 56 triples). The "$\mathbb F_2$ reconstruction identities of S2742" are route Theorem 3.1(2), which is not in that card.

## 5. Flags outside the batch

- Any card bounding $|A\cap\Lambda_1|$ by $\dim A$ for $0\notin A$ has the off-by-one of S2743. Not searched.
- Any card citing S2400(3) for a cell $T$ rather than a single flat has the same citation slip; the fix is S2400(1) on $T(x)$.
- Any card with $|H_{\ge e}|-|T|$ for a $T$ containing non-leaders has the forcing defect of S2743. Not searched.
- S2562's proof applies S1640(b) to $A_{\mathrm{rest}}$ where $d_{\mathrm{rest}}<m$ is possible, outside its range $d\ge k$. Harmless: then $|A_{\mathrm{rest}}\cap\Lambda_m|\le2^{d_{\mathrm{rest}}}=D_{m-1}(d_{\mathrm{rest}})$.
- `scripts/r31_23_lower_shells_check.py`: comments say $4^7=16384$ forms (the loop gives 2048) and claim Case 1 is tested (it is not).
- The route's §0 $k=3$ alternative "after shifting the base point" is an unproved route-only remark, not in any batch card.
- The route's line 3 points at `attacks/round31-argon/cards-23/`, which no longer exists.
