# Referee N07, round 36

Batch: S2680-S2686 (proof file `attacks/round31-argon/20-top-shell-4overlap-parity-hyperplane.md`), S2800 (proof file `attacks/round31-argon/26-point-anchored-hyperplane-ov3.md`).

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2680 | Correct | yes | (1.1) and the parity law are direct from the decomposition off $U$; the three transition cases match valuations 1, 2, $\infty$ of $\tau_1+\tau_2$. |
| S2681 | Minor | yes | All clauses proved; at $e_1=e_{\mathrm{sh}}+2$ the citation of S2342(2) in (4) does not apply, repaired in one line by the mod $\varpi^2$ congruence. |
| S2682 | Correct | yes | Confinement needs only $e_1\ge3$; subtraction on $Q_{12}(-1)$ and S2401(2) give all extinctions. |
| S2683 | Wrong | no | (3b) last sentence fails on $C_T^{\ge e_1-2}$: a piece of depth $e_3-1$ makes $\tau_3+\tau_4$ of valuation 1. Explicit example in Notes. True on $C_T^{\mathrm{deep}}$. |
| S2684 | Correct | yes | Cases $|T_{\max}|\in\{0,2\}$ and S2680(2a-c) force $x\in Q_{12}(-1)$ off $\mathcal E_{\mathrm{top}}$. |
| S2685 | Wrong | no | (1) second conjunct uses S2681(4c), which needs $H_{\ge e_1-2}$, but $d_4$ bounds only $H_{\ge e_3}$; (3) fails at $\delta=3$ with empty 2-cell. Examples E1, E2. |
| S2686 | Minor | yes | Direct from S2683 and Lemma 4.1; the hyperplane parenthetical needs $B_{q}$ read as polar form of $\tilde q$ (ledger convention). |
| S2800 | Wrong | no | Setting is not the route's; deep chain for $\delta_{0^n}$ gives a gap-1 3-cell flat with $f\equiv0$ meeting $\Lambda_k\setminus\{0^n\}$, against (2) and (3). Example E4. |

Read-only caveat: after the coordinator's order every search, even bare grep, was denied by the permission system. Cards were opened by name with Read. "Normalized 2-adic tower form" (S2800) is defined in no card I could open, so E4 was built to need no property of it beyond what the sealed text states: it is a linearly independent family with integral target.

## Clauses that stand

- **S2683:** (1); (2) both parts; (3a) both parts; (3b) first sentence (vacuous for $\delta\ge3$, since then $T\not\subseteq H_{\ge e_1-2}$); (3b) last sentence at $x\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, for all $\delta\ge2$: there $\tau_1+\tau_2\equiv0$ and $c_3\tau_3+c_4\tau_4\in\varpi^{-e_{\mathrm{sh}}}R$ with nothing else active. Only the domain $C_T^{\ge e_1-2}$ fails.
- **S2685:** (1) first bullet; (1) second bullet, first conjunct $\ell_{12}|_{A_{123}}\equiv1$; (2) both bullets, including $r_{12}(A_{123})=0$ and $\rho_T\le2$; (3) for $l_3$ with $\delta\in\{1,2\}$, and for every $l_3$ when the hypothesis is the non-empty 2-cell (then S2682(2) excludes $\delta\ge3$). Successor for the failed conjunct: take $d_4$ over $H_{\ge e_1-2}\setminus T$ and flat-closure in $H_{\ge e_1-2}$; then Reed-Muller gives $\hat q_{12}\equiv\ell_{13}$. The parenthetical $\rho_T\le2$ needs its own proof even then.
- **S2800:** (1) the sets $W_{\mathrm{par}},W_a$ are affine with the stated dimension bounds, and the ratios $\tilde\phi_{l_r}/\tilde\phi_{l_1}$ are real up to constants on $W_a$; the parity lock holds pointwise at $W\cap\Lambda_k$, where values lie in $\varpi^{-e_{\mathrm{sh}}}R$. (3) the degree bounds on $P_T^{\ne0}|_{W_{\mathrm{par}}}$ hold, and in fact $\le5$ for every $\delta$: it is a Boolean function of $(q_{12},L_3,q_{13}')$ of degrees $2,1,2$. Successor, from route 26 Thm 1.1(2)-(3): target $\mathbf 1_{\Lambda_k}$, $\varpi$-adic depth, $D_k=\sum_{j\le k}\binom dj$, conclusion $W\cap\Lambda_k=\emptyset$ when $2^{d_0-5}>D_k(d_0)$.

## uses corrections

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S2680 | none | S0052, S2140, S2240, S2242, S2400, S2401 |
| S2681 | none | S2240, S2242, S2340, S2400, S2401, S2403 |
| S2682 | none | S2241, S2242, S2402, S2403, S2681 |
| S2683 | none | S2401, S2501; S2400, S2404 only in route context, no clause rests on them |
| S2684 | none | S0052, S2240, S2343, S2400, S2681, S2682 |
| S2685 | S2340 ($r_{ll'}$ form, by S2341) | S2240, S2242, S2401, S2421; S2420 only for the word flat-closed |
| S2686 | none | S2142, S2240, S2342, S2400, S2404 |
| S2800 | S2240, S2420, S2142, S2421, S2481, S2161, S0420, S2260 (route section 1) | S0001, S0052, S0065, S0425, S2241, S2343, S2400, S2403; S0047 cited for $s_{\mathbb R}(3)=2$ but is the closure lemma |

## Notes

Common device for E1-E3: pieces are chosen freely. Any list of high pieces plus singletons on the defect (or on $\Lambda_k$, when the high pieces sum to 0) is a legal decomposition. Take $e_{\mathrm{sh}}=0$, $c_l=\varpi^{-e_l}$ unless stated, and $\Lambda_k$ as in S0041. All flats below have dimension above $T_*$.

**S2680.** Rechecked (1.1) term by term, the equality $C^{H_{\max}}_{\{l_1,l_2\}}\setminus U=A_{12}\setminus(U\cup\mathrm{Ov}_4(H_{\max}))$ by parity, and (2a-c) mod $\varpi^2$, $\varpi^3$. Zero coefficients are assumed away, harmlessly. S2342(1) normalizes $H_{\mathrm{deep}}$ only; the extension to $H$ is the same line.

**S2681.** (1) needs only $e_1\ge2$. (3) Kraft: $\sum 2^{-c_4}\ge\tfrac12$ over $N=|H_{\ge e_1-1}|-3$ terms gives $c_4\le\lceil\log_2N\rceil+1$; read $\log_2 0$ as absent when $L=\emptyset$. (4c) rechecked by cases: ratio $i(-1)^{\hat q}$, $1+i(-1)^{\hat q}\equiv\varpi i^{\hat q}$ mod $\varpi^3$.
Repair of (4), second bullet, at $e_1=e_{\mathrm{sh}}+2$, where S2342(2) does not apply: $\ell_{12}\equiv1$ gives $v_\varpi(c_{l_1}\tau_{l_1}+c_{l_2}\tau_{l_2})=1-e_1<-e_{\mathrm{sh}}$ on $A_{12}$, so the 2-cell is empty. $\ell_{13}$ and $H_{123}^{\mathrm{odd}}$ are undefined in the card but clear from S2680 and the route.

**S2682.** The stronger hypothesis $e_1\ge e_{\mathrm{sh}}+4$ is unused: $e_1\ge3$ suffices at every $x$ off $U$. (1a) mod $\varpi^2$ forces a piece of $H_{\ge e_1-1}\setminus\{l_1,l_2\}$, and $l_3$ is not in it, so four distinct pieces. (2): S2400(1) is not literally applied, since $T'(x)$ is not an active set, but the residue argument in the route is complete. $\zeta_{12}=-1$ under normalization, so S2401(2) gives $Q_{12}(-1)$.

**S2683, counterexample E3 to (3b) last sentence.** $k=2$, $n=5$, $T_*=2$, $x_0=0^5\notin\Lambda_2$. Five pieces on $\mathbb F_2^5$: $\tau_1=1$, $\tau_2=-(-1)^{x_1}$, $\tau_3=(-1)^{x_2}$, $\tau_4=i(-1)^{x_3}$, $\tau_5=-(-1)^{x_4}$, depths $5,5,3,3,2$. At $x_0$ the sum is $\varpi^{-5}(1-1)+\varpi^{-3}(1+i)-\varpi^{-2}=0$. Singletons fix every other point, so $x_0\notin U$.
Then $T_{\ge3}(x_0)=\{l_1,\dots,l_4\}$, so $x_0\in C_T^{\ge e_1-2}\setminus U$; $\delta=2$, $e_1\ge3$, $c_{l_1}-c_{l_2}=0\in R$, $e_3=3\ge3$. All hypotheses hold, yet $\tau_4(x_0)=i\ne-1=-\tau_3(x_0)$. The cause: a piece of depth $e_3-1$ is allowed at $x$, and the route's "effective 2-cell" needs $T_{\mathrm{deep}}(x)=T$. Attack: the sealed sentence names no domain but $C_T^{\ge e_1-2}$; on the route's reading $C_T^{\mathrm{deep}}$ the sentence is true, which is why this is a domain error and not a false theorem.

**S2684.** The proof uses only S2680 and $c_l=\varpi^{-E_{\max}}+\tilde c_l$. All cases of (2a-c) checked against $\mathcal E_{\delta=1},\mathcal E_{\delta=2}$.

**S2685, counterexample E1 to (1), second bullet, second conjunct.** $k=2$, $n=10$, $T_*=2$. On $\mathbb F_2^{10}$: $\tau_1=1$, $\tau_2=i(-1)^{x_1}$, $\tau_3=-(-i)^{x_2}$, depths $3,3,2$. Fourth piece on $\{x_1+x_2=1\}$: $\tau_5=-(-1)^{x_1}$, depth 1. Identity $\tau_1+\tau_2+\varpi\tau_3+\varpi^2\tau_5\mathbf 1=0$ checked at $(x_1,x_2)=(0,0),(1,0),(0,1),(1,1)$. With 45 singletons on $\Lambda_2$: $M=49$, threshold $2+6+2=10=\dim A_{123}$; $H_{\ge2}=T$ so $d_4=-1$ and $T$ is flat-closed; deep cell $\{x_1=x_2\}\setminus\Lambda_2\ne\emptyset$. Here $\ell_{12}\equiv1$, $\hat q_{12}=x_1$, $\ell_{13}=x_2$, so $\hat q_{12}\not\equiv\ell_{13}$, and $\rho_T=3$. With $g=x_1x_2$, $\tau_3=-1$, $\tau_5=1$ on $\{x_1=x_2=1\}$, also $r_{12}=2$.

**S2685, counterexample E2 to (3).** $k=2$, $n=14$, $T_*=2$, $F_{ab}=\{x_1=a,x_2=b\}$. Pieces: $(\{x_1=0\},1,\varpi^{-5})$, $(\{x_2=0\},-1,\varpi^{-5}(1+\varpi^3))$, $(\{x_1=x_2\},1,\varpi^{-2})$, and cancellers $(F_{01},-1,\varpi^{-5})$, $(F_{10},1,\varpi^{-5}(1+\varpi^3))$, $(F_{11},-1,\varpi^{-2})$. Sum is 0 on all four $F_{ab}$. Add 91 singletons: $M=97$. $A_{12}=A_{123}=F_{00}$, $\dim=12\ge2+7+3$, $d_4=-1$, $Q_{12}(-1)=F_{00}\ne\emptyset$, deep 3-cell non-empty, $\delta=3$. Then $A_{123}\cap Q_{12}(-1)\ne\emptyset$ and codim 0. No clash with S2682(2): $c_{l_1}-c_{l_2}=-\varpi^{-2}\notin R$ and the 2-cell is empty. The route's step "implies $\delta\in\{1,2\}$" needs the 2-cell, not $Q_{12}(-1)\ne\emptyset$. Attack: the header's $\delta\in\{1,2\}$ is overridden by the clause's bold "every $l_3\in H_{\mathrm{deep}}$" and by the route's own attempt to derive it.
S2341(1) is stated on $A_l\cap A_{l'}$ but used on $A_{123}$; the density bound holds there by the same proof (parity hyperplane or degree-2 support).

**S2686.** Clause 3 parenthetical: $\sum_jB_{q_{l_j}}=0$ gives a hyperplane only if $B_q$ is the polar form of $\tilde q$, the convention of S2340, S2460. Then it is the polar form of $Q_T$ and $\deg Q_T\le1$. If $B_q$ meant the $\mathbb Z_4$ form of S2680's $q_l$, it fails: $q=x_1,x_2,x_1+x_2,0$ have zero sum of forms and $Q_T=x_1x_2$. The route proves only "when $\deg Q_T=1$".

**S2800, counterexample E4.** Deep chain: $\delta_{0^n}=2^{-n}\mathbf 1+\sum_{j=1}^n2^{-(n-j+1)}(-1)^{x_j}\mathbf 1_{\{x_1=\dots=x_{j-1}=0\}}$, identically on $\mathbb F_2^n$, by iterating $\mathbf 1_{A}=\tfrac12\mathbf 1_{A'}+\tfrac12(-1)^{x_j}\mathbf 1_{A'}$; hand-checked at $n=2$. The family is linearly independent and $f=\delta_{0^n}$ everywhere, so $f|_{\Lambda_k}=\delta_{0^n}$ for any $\Lambda_k$. Take $k=3$, $n=18$, $T_*=3$, $T$ the top three pieces: $\mathbf 1$, $(-1)^{x_1}$, $(-1)^{x_2}\mathbf 1_{x_1=0}$; entry depths $18,18,17$, so $\delta=1$, $e_3>T_*$, $e_{\mathrm{sh}}=0$. $W=\{x_1=0,x_2=1\}$, $d_0=16$, lies in the deep 3-cell, misses $U\subseteq\{x_2=0\}$, and $f=2^{-18}(1+1-2)=0$ on it. Thresholds hold: $2^{12}>D_3(14)$, $2^{10}>D_3(16)$ under either definition of $D_3$. But $|W\cap\Lambda_3|=\binom{16}2\ne0$. So (2) and (3) fail. Attack: if $\phi_l$ is unit-entry, $e_l$ gives gap $3/2$, and the hypotheses still hold.
Other sealed errors: $f$ vanishes on the layer, so the route's use of value 1 is inverted; $v_2$ replaces $v_\varpi$; $D_k$ uses $j\le k-1$ against S0041, S2420; $e_{\mathrm{sh}}=\max(0,T_*-e_3)$ is not in S2343; the S2403 single-parity claim and $\theta_{12},a_2$ have no source; $\zeta_a^{-1}\tilde\phi_{l_r}$ is not real when $\lambda_{l_1}$ varies on $W_a$; display (3) has $2^{-\delta}$ where the depths give $2^{+\delta}$, and $(-1)^{L_3}$ where the phase is $i^{L_3}$ (at $L_3=1$ the norm is $8$ for $u_j=1$, $\delta=1$, not a square).

## Flags outside the batch

- S2687 (route 20 section 8) leans on S2685 and S2683: recheck it against the failed clauses. I did not read its card.
- Users of S2683(3b) last sentence and of S2685 (1) second conjunct or (3): recheck. No search was possible, so none is named here.
- S2801-S2805 share route 26 and may share S2800's sealed setting ($\delta_{0^n}$, $v_2$, $D_k$ with $j\le k-1$).
- S2342 Part 2 cites S2241 for $e_{l_1}=e_{l_2}$; the right card is S2242(1). S2343's proof cites S2241 likewise, and for 1-cell emptiness, which is S2240(2).
- S2342(1) normalizes $H_{\mathrm{deep}}$ only, while S2680 needs all of $H$. Same proof; the citation is loose.
- S2341(1) is stated on $A_l\cap A_{l'}$ but round 31 uses it on subflats such as $A_{123}$.
- Method for other referees: a pointwise claim off $U$ can be tested at one point, because singletons repair every other point. Only clauses that count flats constrain $M$.
- `S2681` (4c) sets $H_{\ge e_1-2}$ deliberately; other cards that bound dimensions with $H_{\ge e_3}$ at $\delta=1$ may repeat the S2685 slip.
