# Referee R10 (round 35): S2960-S2965, S2927

## Verdict table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2960 | Minor | yes | Rank formula, sandwich and disjointness all check. Inclusion $\mathrm{Ref}_H(A_T,x_0)\subseteq\mathrm{Ref}_H(A_T)$ is unargued but follows from clause 2's class count. |
| S2961 | Wrong | no | Clause 2 and the 3(b) Kraft lines are false: $E_{T'}$ can meet pieces outside $\mathrm{Ref}_H(A_{T'},x_0)$. Counterexample $n=2$, $k=1$ gives $0\ge\tfrac14$. Clauses 1 and 3(a) hold. |
| S2962 | Minor | yes | Main bound needs only S2961(1), which holds. Branch (ii) of the parenthetical cites false S2961(2); repaired by summing over $H\setminus T'$. Needs re-pointing or it is tainted. |
| S2963 | Minor | yes | All three clauses check. $b^*(T,W)\le b^*(T,E_0)$ is unargued; repaired by restricting degree. Needs only S2961(1); same re-pointing. |
| S2964 | Minor | yes | Follows from S2962(2), S2821, S2842. (2c) for $\Omega_T^\circ$ needs cases $r_1^*\ge1$, repaired; $1/(k-r_1)$ undefined at $r_1=k$. Rests on S2962 only. |
| S2965 | Overclaimed | no | Clause 1: external flats contain $x_0$ and $c_{E_0}\ge1$ is never asserted. Clause 2: tautology, no decomposition. Clauses 3 and 4 are tested as claimed. |
| S2927 | Correct | yes | Script tests the card: $5{,}400$ trials confirmed by count, zero avoidance and density bound asserted, minima printed in the table. Read, not run. |

## Notes by card

### S2960

Checked (1) by recomputing $M'z$ on $V_{\ker}^{(0)}$: surjectivity of $\Pi$, $\ker\Pi = V_{\ker}^{(0)}(x_0;A_T\cap A')$, rank-nullity, the quotient identity. Checked (2): $x_0\notin A'$ gives $c\ge1$; the class count $|\mathcal V_{nz}(A_T\cap A')|-|\mathcal V_{nz}(A_T)| = r_0+\sum(r_v-1)$ on full classes dominates the zero-support sum. Checked (3): the formula for $M'z$ is unconditional, so the appeal to (1) is harmless.
Slip: the sealed inclusion $\mathrm{Ref}_H(A_T,x_0)\subseteq\mathrm{Ref}_H(A_T)$ is not argued in the proof. Repair: a non-empty $C_0^{(0)}\not\subseteq C_0(A_{l'})$ gives $r_0\ge1$ and a split gives $r_v\ge2$, so the class count of (2) rises. When $A_T\cap A_{l'}=\emptyset$ read $\mathcal V_{nz}(A_{T\cup\{l'\}})$ from the stacked parity matrix.

### S2961

Clause 1 holds. $g_T^H(x_0)=1$ by S2621(1); S2960(3) gives the cover; the $|T|\ge3$ bounds are S2620(3) and S2303(2) (the latter for any complex combination of $\rho$ phases, no dimension condition). Slip: S2781 is sealed for $c_l\in\mathbb Q(i)$ while S2961 has complex $c_l$. Repair: the zero locus is a level set of $\kappa i^{\lambda}(-1)^{q}$, inside a hyperplane if $\lambda$ varies, else a quadric level, so density $\le 3/4$.
Clause 2 is false. The proof's step "$V_{\ker}^{(0)}(x_0;A_T)\cap\mathrm{dir}(A_{T'})\subseteq\mathrm{dir}(A_{l''})$ for $l''\notin\mathrm{Ref}_H(A_{T'},x_0)$" is wrong: $\mathrm{dir}(E_{T'})$ may strictly contain $V_{\ker}^{(0)}(x_0;A_{T'})$ (the quotient of S2960(1)). It also needs $x_0\in E_{T'}$ to turn "parallel" into "disjoint", and $x_0\notin E_{T'}$.
Counterexample 1 (Kraft fails, $L=\emptyset$): $n=2$, $k=1$, $T_*=0$, all $\tau=1$, $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathbb F_2^2}-\tfrac12\mathbf 1_{\{00,11\}}-\tfrac12\mathbf 1_{\{00,11\}}$, $T=\{1\}$, $x_0=10$, $E_0=\{10,11\}$, $T'=\{1,2\}$, $E_{T'}=\{11\}$, $g_{T'}^H(11)=\tfrac12$. $\mathrm{Ref}_H(A_{T'},x_0)=\emptyset$, so the sum is $0$ against the claimed $\ge 2^{-2}$.
Counterexample 2 (distinct pieces, flat-closed $T'$, support inclusion fails): $n=3$, $k=1$, $T_*=0$, pieces $\mathbb F_2^3$ ($+1$), $\{000,111\}$, $\{110,111\}$, $\{000\}$, $\{110\}$ (each $-\tfrac12$), $\{101\}$, $\{011\}$ (each $-1$). $T=\{1\}$, $x_0=100$, $T'=\{1,2\}$, $E_{T'}=\{111\}$, $g_{T'}^H(111)=\tfrac12$, $111\notin U$, column classes of $A_{T'}$ are singletons so $\mathrm{Ref}_H(A_{T'},x_0)=\emptyset$; yet $111$ is in the support and $|\mathrm{supp}|=1\not\le 0$.
Clause 3(a) and the identity $g_{T''}^H=g_{T''\setminus T'}^H$ in 3(b) hold. The Kraft lines of 3(b) fail the same way: on $\{00,11\}$ take coefficients $-1,\tfrac12,-\tfrac12$; $T'=\{1,2\}$, $T''=\{1,2,3\}$, sum $0$ against $\ge 1$. Correct form: sum over all $l''\in H\setminus T'$ meeting $E_{T'}$.

Any $k$: take $A_1=\mathbb F_2^n$, $y=x_0+e_j$ with $j\notin\mathrm{supp}(x_0)$, $y'\notin\Lambda_k$ missing a coordinate of $\mathrm{supp}(x_0)$ with $|y+y'|\ge3$, two copies of $\{y,y'\}$ with coefficient $-\tfrac12$, the rest as point pieces. Then $E_{T'}=\{y\}$ and the support inclusion fails the same way.

### S2962

Recursion, explicit formula, and the lists $0,2,8,17,29,83$ and $3,9,18,30,45,108$ recomputed by hand: all match. Clauses (1) and (2) rest only on S2961(1), S2960(3), S2761(1) and the count $1+|L|+|\mathrm{Ref}|\le M$, which are sound.
Slip 1: branch (ii) of the parenthetical is "proved" with S2961(2), which is false. Repair: induct down on $m=|T'|$ for flat-closed $T'$ meeting $E_0\setminus U$. A point of $E_{T'}\setminus U$ off the exact cell lies in some $A_{l''}$, $l''\in H\setminus T'$, whose closure has $\dim\le d_{\mathrm{cut}}(m+1)-1$ by induction. So the support (or all of $E_{T'}$ if the exact cell misses $E_0\setminus U$) has size $\le(|L|+|H\setminus T'|)2^{d_{\mathrm{cut}}(m+1)}<M2^{d_{\mathrm{cut}}(m+1)}$, giving $\dim E_{T'}\le d_{\mathrm{cut}}(m)-1$; $m=\mu_0$ has no such $l''$ by the $\mathrm{Ov}_{\mu_0+1}$ hypothesis.
Slip 2: $x_0$ is bound twice; the hypothesis is at one $x_0$, clause (1) says "every". Read: every $x_0$ satisfying the hypothesis. The word "unconditional" means no $\mu_0$ cap and no $D_k$ threshold; the dimension hypothesis stays.
Ledger: `uses` holds S2961, so this card is tainted if S2961 is refuted until it is re-pointed at a successor carrying S2961(1).

### S2963

Clause (1): $W\cap\Lambda_k=\{x_0\}$ from S2761(2); the support and Kraft chain recomputed, $\lfloor b\rfloor+2\ge b+1$ gives the last step. Clause (2): the two sums are each $<2^{-b^*-3}$, so the total is below $2^{-b^*-1}$, contradiction with (1); $S_{\mathrm{low}}=\emptyset$ included. Clause (3): independent hyperplanes, S2761(3), S2960(2) with $A'=A_{T'}$.
Slip: the step $b^*(T,W)\le b^*(T,E_0)$ is unargued and $r_{\lambda,\mathrm{rel}}$ depends on the basis. Repair: restricting the polynomial of $E_0$ to $W$ does not raise degree and $P\ne0$ at $x_0$; on the other branch $\rho_T(W)\le\rho_T(E_0)$ and the bound is monotone.
The list $1,3,7,10$ / $2,4,8,11$ is the upper bound $\lfloor b^*(|T|)\rfloor+1$, not the value of $d^{(0)}_{\mathrm{SL-RM}}(T)$ when $\rho_T(E_0)$ is small.
Ledger: needs only S2961(1); same re-pointing note as S2962.

### S2964

Clause (1): $e_i+e_j\in\mathrm{dir}(A_T^{(k)})\subseteq\mathrm{dir}(A_T)$ gives both containments; subspace and coset inclusions, dimensions and $s_{\max}$ chain all check. (2a) from (1) and S2962(2). (2b) from S2821(3) applied to $A_T$ and to $F_*(T)$, which is its own $k$-hull; codimension $\ge2$ from S2842(2) with $\mathcal I=[M]\setminus T$. (2c) first term: $P^{(3)}=\sum_w\binom{s_w}{2}\le\binom{d_{\mathrm{pair}}^{(3)}+1}{2}$ (route 27).
Slip 1: in (2c) the $\Omega_T^\circ$ bound is proved only if $r_1^*=0$, while $r_1=0$ allows $r_1^*\ge1$. Repair: $r_1^*=1$ gives at most $\binom{d_{\mathrm{pair}}+1}{2}+s_{\max}^2(d_{\mathrm{code}}+1)$ by S2821(2), $r_1^*=2$ at most $s_{\max}$, $r_1^*=3$ one point; all below the stated bound.
Slip 2: at $r_1=k$ (or $r_1^*=k$, e.g. $|\Omega_T^\circ|=1$) the factor $1/(k-r_1)$ is undefined, inherited from S2821(3). The set has one point and the last bound in the chain holds.
Ledger: rests on S2962(2) only; re-point with S2962.

### S2965

Read, not run. Recorded output is in route 34 Section 6.
Clause 1 is not what the script does. Line 117 sets $b'=M'x_0$, so the "external flat" contains $x_0$, and $b'$ is never used. $1\le c_{E_0}$ is never asserted (line 164 starts at `c_E0 <=`), and $c_{E_0}=0$ is possible. The rank formula and the upper chain are genuinely tested. The non-refining test asserts only $M_{\mathrm{nonref}}B^T=0$, true by construction; $E_0$ is not enumerated and `b_nonref` is unused.
Clause 2: one hyperplane per trial, not every $T'$. The weight check is immediate from the line 214 assertion. The phantom part sets `tau_lprime = -tau_T` and checks $|0+\tfrac12\tau|=\tfrac12$: a tautology, with no decomposition of $\mathbf 1_{\Lambda_k}$ and no flat for $l''$.
Clause 3: arithmetic correct and tested; values match my hand computation. Clause 4: tested as claimed (hull classes, $s_{\max}$, $d_{\mathrm{pair}}$, bound without $\binom{s_0}{k}$), origin-containing flats only, as the card says.
Nothing tests the Kraft lines of S2961, so the false clause passed unseen. `uses` holds S2961.

### S2927

Read, not run. Recorded output is the route 32 Section 4.2 table.
Count: $c<r_{12}$ gives $720,720,1980,1980$ trials for $d=4,5,6,7$, total $5{,}400$. Lines 925-926 assert zero avoidance and zero density violations, so a clean exit is exactly those clauses. The form is canonical rank $2r_{12}$ under a random $\mathrm{GL}_d$, with random linear and constant parts; subflats are correctly indexed; $c=0$ is the whole space.
The minima $0.25,0.375,0.4375$ are printed, not asserted; the table records them and they equal $\tfrac12-2^{-(r_{12}-c+1)}$.
Avoidance at $c=r_{12}$ is planted in the first 50 trials, using `q_iso` (linear part zeroed) rather than `q_vals`. That is still a rank-$2r_{12}$ form, so the sentence holds as a sharpness example.
Route errors, not sealed: it says $4{,}200$ subflats at $c=r_{12}$ (the script runs $10\times600=6{,}000$), and its table omits rows.
