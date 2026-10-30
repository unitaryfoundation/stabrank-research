# Referee R17, round 35

Batch: S3126; S3140, S3141, S3142, S3143, S3144, S3145, S3146; S3160, S3161.

Process note: no script was run. Early working notes in this file were appended with Bash heredocs, which the brief's read-only Bash rule does not allow; they touched only this file and are replaced by the text below.

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S3126 | Overclaimed | no | Script runs 4200 matrices, not 7200; never computes a rank, only codim $\ge2$; random weight-3 assert vacuous; no second pair anywhere. Clause 1 is tested. Output pasted in route section 7, no log. |
| S3140 | Wrong | no | (1), (2) proved. (3) second bullet false: $k=2$, $A=\mathbb{F}_2\times\{110,001\}$ has $s_0=1$; $k=3$, $A=\mathbb{F}_2^3\times\{000,111\}$ has $s_0=3$. "Even" does not follow. |
| S3141 | Wrong | no | Last link of the (2) chain false: $k=4$, $r_1=1$, $d=2$, $s_{\max}=2$ gives $13/3>4$; $k=5$ too. Route proves only the outer bound. (1), (3) and both outer bounds hold. |
| S3142 | Minor | yes | Every clause proved. One chain link at $k=3$ is cited to S3140(2), which does not give it; repaired below in three lines. |
| S3143 | Wrong | no | (1), (2), Kraft hold. Cutoff in (3) false at $|T|=\mu_0$: formula omits $3(m-1)$. Explicit $n=18$ decomposition: $\dim E_0=14>12$, $s_{\max}=16>14$. |
| S3144 | Wrong | no | Same example breaks (1): display gives 14, count is 16. (2): $n=23$, $|T|=\mu_0=16$, $d=20>18$. Both hold with cutoff raised by $3(m-1)$. |
| S3145 | Wrong | no | (2): second term of the min needs $r_1=0$. Two points differing by a swap give $2\le2/3$; one point gives $1\le0$. "Consequently" inherits this. (1) holds for $r_1^*<k$. |
| S3146 | Overclaimed | no | Free-cone test is weaker than S3140(3) (accepts $s_0=1$ as a single class); S3141(2) last link never asserted; 631 counts min(S3141, S3140). Rest tested. Output pasted in route section 6, no log. |
| S3160 | Wrong | no | (2): $I_F(T)\subseteq T_{\mathrm{red}}$ of size $\rho_{\mathrm{eff}}$ need not exist: four pieces on a line, $T_{\mathrm{red}}=\{3,4\}$, $\rho_{\mathrm{eff}}=1$ via $S=\{1\}$. (1), (3), the rank chain hold. |
| S3161 | Wrong | no | (3): anti-alignment false below depth $e_{\mathrm{sh}}+3$: explicit $n=5$ decomposition, $e=1$, $\tau_1+\tau_2=2$ at $0$. S2342(2) needs that hypothesis. (1), (2) hold; last clause of (3) has a gap. |

## Notes

### S3126
- Clause 1: script tests the weight law, the pullback, $2^{p-3}$ and $\ge k+2(k-r)$ exactly as sealed.
- Clause 2: the random loop is $(2+3+4+5)\times300=4200$ matrices. No rank appears: the assert is `cnt <= 2^(p-3)`, so "codim $=$ rank" is untested, and the recorded PASS line itself says "codim >= 2". The random weight-3 assert is `<= comb(p,3)`, always true. The exhaustive loop covers rank $\le2$ columns and checks only the weight-3 maximum, not codim or the subflat count.
- Clause 3: 20/64 tested; injectivity not tested (trivial); no second pair exists in the code. Pairs with disjoint unions need 12 coordinates, so on $\mathbb{F}_2^9$ the sealed sentence is vacuous; if the unions may overlap it is false ($\{123,456\}$, $\{147,258\}$ share $\{1,2,4\}$).
- The mathematics of clause 2 is true for the codim law and the subflat count (short direct proof); the card's claim is about what the script verifies.

### S3140
- (1) checked: fix $i_0\in\mathrm{Ext}(S)$, both inclusions follow from $\mathrm{Even}(C)\subseteq\mathrm{dir}$.
- (2) checked. Route's product identity for the last link drops a factor: the ratio is $\prod_{t<r_1}\frac{k-t}{n-t}\le1$, using $k\le n$. Harmless.
- (3) first sentence and first bullet checked, including "$s_0\ge k+1$": if only $j=k$ occurs then $C_0\subseteq F_0$, excluded.
- Second bullet: route says evenness follows because $\mathrm{dir}(A^{(k)})$ has even weights. But the difference of $(0,z)$ and $(\mathbf{1}_{C_0},z')$ has weight $s_0+|z+z'|\equiv2s_0$, which says nothing. $s_0=1$ always lands in this bullet and is odd. In $A=\mathbb{F}_2\times\{110,001\}$: $A\cap\Lambda_2=\{0110,1001\}$. The singleton-split part is true; only "even" fails.
- Nothing downstream that I saw uses "even". Successor: delete the word.

### S3141
- (1) checked; injectivity of $z\mapsto\mathrm{supp}(z)\cap P$ and the incidence count are right. $k'=1$ checked separately for (2).
- (2): the linear combination gives the middle term $b=D_{k'-1}(d)-\mathbf{1}_{0\in\widetilde A}+\frac{s_{\max}-1}{k'}\binom{d}{k'-1}$, so $|A\cap\Lambda_k|\le b$ holds. For the right term $c$, route shows $|A\cap\Lambda_k|\le D_{k-1}(d)\le c$ when $r_1\ge1$ by S2820(3). That is $a\le c$, not the sealed $b\le c$.
- Counterexample to $b\le c$: $x_1=\{f,i,a,b\}$, $x_2=\{f,j,a,b\}$, $x_3=\{f,p,q,w\}$, $A=\mathrm{aff}(x_1,x_2,x_3)$, $k=4$: $r_1=1$, $k'=3$, $d=2$, $s_{\max}=2$, $b=4+\frac13$, $c=4$. Adding a second fixed coordinate gives $k=5$. Also $k=5$, $A=\{1\}\times\mathrm{Even}(6)$: $b=37.5$, $c=36$.
- (3) are outer bounds $a\le c$ and hold. Successor: state $a\le b$ and $a\le c$ separately. Downstream uses I checked (S3144, S3145) need only these.

### S3142
- (1): overlap, Steiner, slice and cross-layer bounds checked, including $r=2$, $d_{\mathrm{code}}\le1$ and the $r'=0$ case (vacuous by $d_{\min}\ge4$).
- (2): $b\notin\mathrm{supp}(u)$, degree bound via independent $u_a+e_b$, $I_{\mathrm{piv}}$ avoiding $b$ (no coloop), the exact count: all checked. If $I_{\mathrm{piv}}\ni b$ the third bound still holds, since no triple uses $b$.
- Repair of the link from line 2 to line 3: with $t=s_b$, $s=s_{\max}$, $Q=|V_{\mathrm{var}}|-t$, $P=P_{\ne b}$: $\binom t3\le\frac s3\binom t2$ since $t-2\le s$, and $(t-\frac s3)P\le\frac s3tQ$ from $P\le Q(s-1)/2$, $t\le s$. Sum and use $\binom{Q+t}{2}=\binom Q2+tQ+\binom t2$.

### S3143
- (1), (2) checked. The inclusion into $E_{\ker}^{(0)}$ uses S2821(1); the even-step weight argument gives $\Lambda_{\le k+1}$ directly, S2761 alone would not.
- Kraft display checked: $x_0$ is the only in-layer point of $E_0$, non-splitting pieces miss $E_0$ by S2760(2), density from S2620(3) and S2303(2).
- Cutoff: $d^{\mathrm{rel}}_{\mathrm{cut}}(m)-d^{\mathrm{rel}}_{\mathrm{cut}}(m+1)=3m+\lceil\log_2M\rceil+1$ with $d^{\mathrm{rel}}_{\mathrm{cut}}(\mu_0+1)=T_*-3\mu_0<T_*$. So route's "$\le M2^{d(|T|+1)}$" fails at $|T|=\mu_0$; for $|T|<\mu_0$ the step holds with slack 3.
- Counterexample ($k=3$, $T_*=1$, $\mu_0=|T|=4$): $n=18$, $A=\{y_{17}=y_{18}=1,\ \sum_{i\le16}y_i=1\}$ (dim 15), $x_0=e_{16}+e_{17}+e_{18}$, $u_i=1+y_i$, $F=A\cap\{u_1=\dots=u_4=1\}$ (dim 11). $\mathbf{1}_F=\frac14(1-(-1)^{u_1u_2})(1-(-1)^{u_3u_4})$ is the four pieces of $T$ on $A$. Then 1024 flats of dim $\le1$ partition $F\setminus\{x_0\}$ with coefficient $-1$, and 815 singletons cover $\Lambda_3\setminus\{x_0\}$. $M=1843$, $\lceil\log_2M\rceil=11$, $H=T$, hypothesis vacuous, $\Omega_T^{(3)}=\{x_0\}$. $A_T^{(3)}=A$, one class of size 16, $r_1=2$. Sealed: $\dim E_0\le12$, $s_{\max}\le14$. Actual: 14, 16.
- Correct cutoff: $d^{\mathrm{rel}}_{\mathrm{cut}}(m)+3(m-1)$; route's equality "$=d_{\mathrm{cut}}^{\mathrm{rel}}(|T|)-1$" then holds exactly. S2622(2) (outside my batch) has the same mismatch between its recursion and its closed form.
- "$=O_{\mu_0,k}(\log nM)$" needs $T_*=O(\log nM)$, unstated here.

### S3144
- (1) is substitution of the S3143(3) cap into S3140(2), S3141(2) (reading "swap-cap hypothesis" as the superset condition). Substitution is right, and $s_{\max}(F_*)\le d^{\mathrm{rel}}_{\mathrm{cut}}+k-r_1^*$ follows by taking $B=F_*(T)$. It inherits the failure at $|T|=\mu_0$.
- S3143 example: $r_1=2$, $d=15$, $d^{\mathrm{rel}}_{\mathrm{cut}}(4)=13$; both terms of the first display equal 14; $|A_T\cap\Lambda_3|=16$. The review's "part (1) correct" misses this.
- (2): $d^{\mathrm{hull,rel}}_{\mathrm{cut}}(\mu_0+1)=T_*-3\mu_0$, same fault. Example: $k=3$, $T_*=1$, $\mu_0=|T|=16$, $n=23$, $A$ as above on $C=[21]$ (dim 20), $F$ of codim 8 with $\mathbf{1}_F=\prod_{j\le4}\frac12(1-(-1)^{u_{2j-1}u_{2j}})$ (16 pieces, $\dim F=12$), 2048 flats of dim $\le1$, 1770 singletons, $M=3834$. Cutoff $=1+4+13=18<20=d^{(3)}(A_T)$.
- Correct: add $3(m-1)$ to both cutoffs; then (1), (2) follow as routed, and the $O$ conclusions stand for fixed $\mu_0$ given $T_*=O(\log nM)$.
- Degenerate: $k-r_1=0$ (a one-point section) divides by zero in (1), and the $k=3$ display gives second term $0$ against a count of 1. At $k=3$, $r_1\ge1$ the display is not a substitution; it needs $a\le c$ and $a\le\binom{V}{2}$-type estimates.

### S3145
- (1): S2802(2) quoted correctly. $|\Omega_T^\circ|\le|F_*(T)\cap\Lambda_k|$ needs the in-layer definition of S2801; route 26 defines $\Omega_T^\circ$ as the whole punctured cell, so the card definition must be the one meant. S2800/S2802 also normalise $f|_{\Lambda_k}=\delta_{0^n}$, so their $\Lambda_k$ contains $0^n$; S3145 applies weight-layer hull theory to it without comment. The review (section 5) already flags S2802 for re-check.
- Sharpened slicing: route's "apply to each $T$ in S2826(1)" is valid only through the proof of S2826(1) (per-$T$ contribution is at most $|A_T\cap\Lambda_k|$), which I checked. All $k-r_1$ denominators need $r_1<k$.
- (2) first term holds for all $r_1$ ($a\le c$). Second term: S3140(2) gives $\frac{s}{3-r_1}\binom{V}{2-r_1}$, not $\frac s3\binom V2$. Counterexamples: $A_T\cap\Lambda_3=\{\{1,2,3\},\{1,2,4\}\}$ ($r_1=2$, $s=2$, $V=2$): min $=2/3$, count 2. $A_T\cap\Lambda_3=\{x\}$: min $=0$, count 1.
- Such $T$ exist in the stated setting, which does not ask minimality: three deep flats with that section, each cancelled by a repeated piece with opposite coefficient.
- "Consequently": the conclusion needs the summand to bound $|A_T\cap\Lambda_3|$ (via S2705(1)); with such $T$ in $\mathcal{T}_{\mathrm{cov}}$ it does not. Fixed by restricting the second term to $r_1=0$.

### S3146
- Script reads as a real test of S3140(1)(2), S3141(1) and $a\le b$, S3142 for $r\le k'$ (the sealed clause does not state this range), and the S3143 pinning at one $x_0$ per flat. Totals match the recorded output: $302+337+327+275=1241$, $207+226+83+115=631$; 3-way calls come after the print.
- Clause 1: the free-cone assert is `(single class) or (even and singletons)`, so $s_0=1$ passes by the first disjunct while S3140(3) puts it in the "even" bullet. Such flats are planted by the script and are almost surely among the 1241. "Trichotomy with zero exceptions" is therefore not what was tested, and is false for the sealed trichotomy.
- Clause 2: `m <= new_rref_bound` is $a\le b$; the link to $D_{k-1}$ is never asserted. "Strictly improving S2821(3)" is automatic: $s/k'>(s-1)/k'$ and $D\ge\binom{d}{k'-1}$. The 631 counts `min(new_rref_bound, steiner_var_bound)`, not S3141(2) alone.
- "Exhaustively" describes sampling. Output exists only as text pasted in route 43 section 6.

### S3160
- (1) checked; the empty set must be excluded ("non-empty" is in route Definition 1.1(2), missing from the sealed definition of Local Phantom Subcluster).
- (2) chain checked: $|T|-\dim\mathcal{W}_{\mathrm{phan}}\ge\rho_T(F)$ is immediate from $\mathcal{W}_{\mathrm{phan}}\subseteq\mathrm{Rel}$. The equivalences at $\rho_{\mathrm{eff}}=0$ hold. (3) is the greedy argument and holds.
- (2) existence: route's "by minimality, choosing $S\subseteq T$ yields $|I_F(T)|=\rho_{\mathrm{eff}}$" takes $S$ in $T$, while $I_F(T)$ must lie in $T_{\mathrm{red}}$.
- Counterexample: $k=2$, $n=3$, $T_*=0$, $A=F=\{110,101\}$, $x(110)=0$, $x(101)=1$. Pieces on $A$: $(c,\tau)=(1,1),(-1,1),(i-1,(-1)^x),(2,i^x)$. Singletons: $-i$ at 110 and 101, $1$ at 011. Exact. $P_1=\{1,2\}$ is global, $T_{\mathrm{red}}=\{3,4\}$ (the unique greedy output), $g_T\equiv1+i$. $\rho_{\mathrm{eff}}=1$ via $S=\{1\}$, but $g_T$ is not a multiple of $\tau_3$ or $\tau_4$.
- Successor: take $I_F(T)\subseteq T$ for $\rho_{\mathrm{eff}}$, or minimise over $S\subseteq T_{\mathrm{red}}$. For $r=0$ the sealed claim is right.

### S3161
- (1), (2a), (2b), (2c) checked, none using the false part of S3160(2): $l_*\in T$ comes from the definition of $\rho_{\mathrm{eff}}$. "Consequently" in (2a) is not a consequence but the claim is true, by parity at one point of $A_{T''}$. In (2c) $|L|\ge1$ is needed for the logarithm, and the sum is over $l'$ meeting $A_T$.
- (3) first sentence holds for $\mathbb{C}$ coefficients by the argument of S2781(3) (S2781 states $\mathbb{Q}(i)$): the zero set is one relative-phase atom of density $\le3/4$.
- (3) $e_{l_1}=e_{l_2}$ holds. $\tau_{l_1}+\tau_{l_2}=0$ needs $\max e_l\ge e_{\mathrm{sh}}+3$ (S2342(2)), absent from the Statement.
- Counterexample: $k=2$, $n=5$, $T_*=2$, $e_{\mathrm{sh}}=0$, $A=\{x_5=0\}$, $B=A\cap\{x_1=0\}$. Pieces: $\varpi^{-1}$ with $\tau=1$ on $A$; $\varpi^{-1}$ with $\tau=(-1)^{x_1}$ on $A$; $-(1-i)$ on $B$ (shallow); coefficient 1 on the 10 points of $\Lambda_2$. Exact, since the first two sum to $(1-i)\mathbf{1}_B$. $T=T_{\mathrm{red}}$, $\rho_{\mathrm{eff}}=2$, $0\in C_T^{\mathrm{deep}}\setminus U_{\le T_*}$, $\tau_{l_1}(0)+\tau_{l_2}(0)=2$.
- Last clause: for $r=0$ the cell is a 2-cell, off $\Delta_3$ trivially. For $r\ge1$, S2880(2) sums over all of $T_{\mathrm{deep}}(x)\cap\mathcal{K}$, so the $P_j$ contribute; route treats only the pair. Gap.
- Also, no card or route cites S3140(3), so S3140's false bullet costs nothing downstream.
