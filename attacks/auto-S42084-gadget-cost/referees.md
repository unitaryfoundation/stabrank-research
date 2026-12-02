# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s42092

## Referee report: S42092

Fresh-context referee of the `## Statement` of S42092 (affine cost of supports of postselected-Clifford images of $|T\rangle^{\otimes k}$, $k\le5$). Read: the card, `README.md#01-gadget-cost` (Lemmas 1 to 3, Computation), `gadget_cost.py`, `gadget_cost5.py`, S0001, S42260 and the docstring of `attacks/auto-S42086-and-count-ball/stab_contract.py`. The scripts were read, not run.

### Check 1: Lemma 1 (parametrisation)

Start: $\psi(z)\propto\sum_x\omega^{|x|}S(x,z)$ with $S$ a stabilizer vector on $k+s$ qubits (Lemma 1 of S42260, refereed). Write $S=c\,i^{\lambda}(-1)^{Q}$ on its affine support $A$, $\lambda$ with $\mathbb Z_4$ coefficients, $Q$ quadratic over $\mathbb F_2$. This class is closed under affine changes of coordinates, because $i^{x\oplus y}=i^xi^y(-1)^{xy}$ turns $\mathbb Z_4$-linear terms of a substituted coordinate into $\mathbb Z_4$-linear plus quadratic terms. Correct.

$P'$ := projection of $A$ to $z$; fibres are $a(z)+D$ with $D=\{x:(x,0)\in A-A\}\subseteq\mathbb F_2^k$, so $d=\dim D\le k$, and $a$ can be taken affine (a section of the projection). With affine coordinates $p$ of $P'$, $(u,p)\mapsto(a(z(p))+Eu,z(p))$ is an affine bijection onto $A$. In these coordinates:
- $\lambda=\sum_j\lambda_ju_j+\mu\cdot p+\mathrm{const}$; write $\lambda_j=l_j+2m_j$, $l_j\in\{0,1\}$; then $i^{2m\cdot u}=(-1)^{m\cdot u}$ is a constant shift of $\nu$. So $l\in\{0,1\}^d$ loses nothing.
- $Q=q(u)+u^TMp+Q_2(p)+(\text{linear in }u)+(\text{linear in }p)$ with $q$ the purely quadratic part in $u$ (over $\mathbb F_2$, $u_j^2=u_j$, so any diagonal term is linear and goes into $\nu$). So $q$ without linear part loses nothing.
- $z$-only factors $c\,i^{\mu\cdot p}(-1)^{Q_2(p)+\dots}$ form $\kappa(z)$ of constant nonzero modulus; $\nu(z)=Mp+m_0$ is affine in $z$.

So $\psi=\kappa\cdot F\circ\varphi$ on $P'$, $\psi=0$ off $P'$, exactly as stated. The phrase "twice the linear part of $\lambda_1$" should read "the even part $2m$ of the coefficients of $\lambda_1$" (Minor, wording). The converse (every $F$ is an image) is right: $S(x,(a,\nu))$ has the linear support $\{(a+Eu,a,\nu)\}$ with coordinates $(u,a,\nu)$ and a phase of standard form.

Choice of basis: the code takes one basis $E$ per subspace $D$. Another basis $EC$ ($C$ invertible) gives, after $u=Cu'$, again $i^{l'\cdot u'}(-1)^{q'(u')+\nu'\cdot u'}$ with $\nu'=C^T\nu+$const, i.e. the same family up to an affine bijection of $\nu$, which preserves zero sets up to affine equivalence and hence cost. So one basis per $D$ suffices. Correct.

### Check 2: Lemmas 2 and 3

Lemma 2: $\mathrm{supp}\,\psi=\varphi^{-1}(\mathrm{supp}\,F)\subseteq P'$. For $g'$ in it and $B\ni\varphi(g')$ affine inside $\mathrm{supp}\,F$, $\varphi^{-1}(B)$ is affine, nonempty, inside $\mathrm{supp}\,\psi$, with codimension in $P'$ at most $\mathrm{codim}\,B$. Correct.

Lemma 3: $B=g+\bigcap_i\ker f_i$ (codimension $\le c$) avoids $Z$ iff every $w\in Z+g$ has some $f_i(w)=1$. Correct, and dependent or repeated $f_i$ only lower the codimension, so "$\le c$" is right. $R\ne\emptyset$ lies in some $\{f=1\}$ iff $0\notin\mathrm{aff}(R)$: an affine subspace $v+U$ with $v\notin U$ is cut out by an $f$ with $f(U)=0$, $f(v)=1$. Correct. Cost $\le1$ everywhere iff $Z$ empty or affine: if $Z$ is affine and $g\notin Z$ then $0\notin Z+g$; if not, some $g\in\mathrm{aff}(Z)\setminus Z$ has $0\in\mathrm{aff}(Z+g)$, so $c_g\ge2$. Correct. The test for $c_g\le2$ (some nonzero $f$, then $0\notin\mathrm{aff}$ of the points of $Z+g$ with $f(w)=0$, or that set empty) is exact; $f=0$ is the case $c\le1$, tried first.

### Check 3: the code

`subspaces(k,d)`: runs over all unordered $d$-sets of distinct nonzero vectors, keeps independent ones (span of size $2^d$) and deduplicates by span; every $d$-dimensional $D$ has such a basis, and $d=0$ yields the empty basis. All subspaces are covered, $d=0,\dots,k$. `l` runs over $\{0,1\}^d$, `qm` over all subsets of pairs $i<j$, i.e. all quadratic forms without linear part.

`zero_set`: exponent $|a\oplus Eu|+2\,l\cdot u+4q(u)+4(\nu\cdot u\bmod2)\bmod8$, where `lu` is the integer $\sum_jl_ju_j$ (not reduced mod 2), as $i^{l\cdot u}=\omega^{2l\cdot u}$ requires. Zero test $c_e=c_{e+4}$ for $e<4$ is exact ($\omega^{e+4}=-\omega^e$, and $1,\omega,\omega^2,\omega^3$ is a $\mathbb Q$-basis of $\mathbb Q(\zeta_8)$). Encoding $a\,|\,(\nu\ll k)$ in $n=k+d$ bits.

`gadget_cost5.py`: `W[a,u]` $=|a\oplus Eu|$, `NU[nu,u]` $=4(\nu\cdot u\bmod2)$, `base[l,q,u]` $=2|u\wedge l|+4q(u)$, summed mod 8 in shape $(q,a,\nu,u)$; int8 is safe (values $\le14$). The coefficient test and the encoding are the same as in `gadget_cost.py`. Same exponent, same enumeration. The function count $\sum_d\binom kd_2 2^d2^{\binom d2}$ gives $3,15,135,2295,75735$ (checked by hand).

`zero_in_aff(R)`: $0\in\mathrm{aff}(R)$ iff $r_0\in\mathrm{span}\{r+r_0\}$; the echelon basis keeps distinct leading bits (reduction in descending pivot order clears every pivot bit), so `reduce(r0)==0` is exact span membership. Correct.

`cost_at`: `ok(R,1)` is the hyperplane test of Lemma 3; `ok(R,2)` loops over all nonzero $f$ and calls `ok` on the points with $f(w)=0$; `ok(R,3)` likewise. So `cost_at` returns the exact $c_g$ when it is $\le$ `cmax`, else `cmax+1`. With `cmax=2` in `gadget_cost5.py`, a return of 3 flags cost $\ge3$; the reported maximum 2 rules that out. The maximum is taken over all $g\notin Z$, i.e. over all of $\mathrm{supp}\,F$. Correct.

Skips: $Z=\mathbb F_2^n$ never occurs (Parseval in $\nu$: $\sum_\nu|F(a,\nu)|^2=2^d\cdot2^d\ne0$), so skipping it is harmless; $Z=\emptyset$ has cost 0; affine nonempty $Z$ has cost exactly 1 by Lemma 3. In `gadget_cost5.py` the affine cases are skipped rather than counted as 1, which does not change a maximum of 2. Correct.

Hand check of the $k=2$ row: $d=0$ and $d=1$ with $E=01,10$ have no zeros ($\omega$ to an odd power is never $-1$); $E=11$ gives $Z=\{(01,1),(10,1)\}$ for $l=0$ and $Z=\{(00,0),(11,1)\}$ for $l=1$; $d=2$ has no zeros (for $q=u_1u_2$ the four roots would have to cancel in the pairs $\{00,11\},\{01,10\}$, and the two exponent differences are never both $4$ mod 8; for $q=0$, $F$ is a product of nonzero factors). That is 5 distinct $(n,Z)$, all affine, matching the table.

Not verified: the outputs for $k=3,4,5$ (not run). The code is correct as read, and `gadget_cost5.py 4` reproducing the $k=4$ row of `gadget_cost.py` is a cross-check by the author.

### Check 4: hull $P$ versus $P'$; exact values

Upper bound transfer: for $g\in\mathrm{supp}\,\psi$, Lemma 2 gives $B\ni g$ affine, $B\subseteq\mathrm{supp}\,\psi\subseteq P\subseteq P'$, with $\dim P'-\dim B\le c^*$; then $\dim P-\dim B\le\dim P'-\dim B$. So the computed maxima bound the Statement's $c_g$ (hull definition). Correct.

Lower bounds with the hull definition:
- $k=1$: $c^*(1)=0$ is trivial from below; from above, $F$ has no zeros for $k=1$, so every support equals $P'$.
- $k=2$: the slice $\nu=0$ of $E=11$, $l=1$ (postselect $\nu$ on $\langle0|$) has support $\{01,10,11\}$ in $\mathbb F_2^2$ (the check up to an $X\otimes X$), hull $\mathbb F_2^2$. A non-affine support has $c_g\ge1$ at every point. So $c^*(2)\ge1$, also via S42261.
- $k=4$: the ball state $|000\rangle+|001\rangle+|010\rangle+|100\rangle$ is an image of $|T\rangle^{\otimes4}$ by S42260 (refereed, in `uses`). Its hull is $\mathbb F_2^3$; a plane through $000$ inside $\{000,e_1,e_2,e_3\}$ would need $e_i+e_j=e_l$, impossible, so $c_{000}=2$. So $c^*(4)\ge2$.
- $k=3$ and $k=5$: images of $|T\rangle^{\otimes k}$ are images of $|T\rangle^{\otimes(k+1)}$ (S42260, Lemma 1; postselect the extra $T$ on $\langle0|$, amplitude 1), so $c^*$ is nondecreasing and $c^*(3)\ge1$, $c^*(5)\ge2$.

All five exact values hold with the hull definition. The proof file credits the $k=4$ value to S42265, which is not in `uses`; S42260 suffices and is (Minor, citation). The monotonicity step and the two-line cost computation for the ball are not written in the proof file (Minor).

### Check 5: zero set inside $P$ for $k\le3$

For $k\le3$ the computation finds every zero set of $F$ empty or affine (all $\le3$-rows have 0 non-affine; checked by hand for $k\le2$). The zero set of $\psi$ inside $P$ is $P\cap\varphi^{-1}(Z)$, an intersection of affine sets, hence empty or affine. Correct; the proof file states it only for $F$ (Minor: the one-line transfer to $P$ is missing).

### Issues

1. Minor (wording). Lemma 1 proof: "twice the linear part of $\lambda_1$" should be "the even part $2m$ of the $\mathbb Z_4$ coefficients of $\lambda_1$, contributing $(-1)^{m\cdot u}$".
2. Minor (notation). The proof file calls Lemma 1's set $P$, the Statement calls the hull $P$; the card's Description uses $P'$. The proof file should use $P'$ in Lemma 1.
3. Minor (citation). The $k=4$ lower bound should cite S42260 (uniform ball state, refereed, in `uses`) and give the two-line cost computation; S42265 is not in `uses`.
4. Minor (missing lines). Monotonicity in $k$ (padding) for the lower bounds at $k=3,5$, and the transfer of the $k\le3$ zero-set claim from $F$ to $P$, are one line each and should be written.
5. Minor (not reproduced). The referee could not run the scripts; the $k=3,4,5$ counts and maxima rest on the author's runs. The code was checked line by line and the $k=2$ row and all function counts by hand.

No missing case in the enumeration was found: every subspace $D$, every $l\in\{0,1\}^d$, every purely quadratic $q$, and all $(a,\nu)$ are covered, and the omitted parameters (basis choice, even part of $\lambda$, linear part of $Q$, $z$-only factors) only act by affine bijections of $\nu$ or by a nonzero factor.

Verdict: Correct

# 03-referee-s42093

## Referee report on S42093

Card: `ledger/cards/S42093-rank-bound-for-T-gadget-circuits-accepting-ball-subsets.md` (Statement only).
Proof: `attacks/auto-S42084-gadget-cost/README.md#01-gadget-cost`, sections Gadget circuits, Theorem, Corollary; Lemma A, Lemma B, Theorem of `attacks/auto-S42262-rank-bound/README.md#01-rank-bound`. S42092 taken as given ($c^*(k)\le\lfloor k/2\rfloor$ for $k\le5$, cost within the affine hull $P_i$ of $\mathrm{supp}\,\psi_i$). Fresh referee, no computation run.

### Check 1: extension of Lemma B

- Domain conditions. $P_i$ is affine, so "$L_i(\text{wires})\in P_i$" is a finite list of affine conditions in $(x,y,z)$, and every accepted pair satisfies them because $\mathrm{supp}\,\psi_i\subseteq P_i$. Adding them to the condition list leaves Steps 1 and 2 of Lemma B unchanged: the gadget circuit has no checks ($c=0$, every product gate is in $N$), the coefficient matrix $(\lambda_{jk})$ still has $m$ columns, so $r\le m$ whatever the number of rows. The $z$-free combinations $Q_i$ hold at every pair satisfying all affine conditions, in particular at every accepted pair of the gadget circuit, so $W$ contains all accepted pairs and $S\subseteq V=\mathrm{proj}_xW$. Correct.
- Gadget step. On $\Pi'$ every gate value is affine, so $L_i$ is affine on $\Pi'$ with values in $P_i$ (the domain conditions hold on $\Pi'$). At the base point $w_i\in\mathrm{supp}\,\psi_i$; S42092 gives an affine $B_i$ with $w_i\in B_i\subseteq\mathrm{supp}\,\psi_i$ and $\mathrm{codim}_{P_i}B_i\le c^*(k_i)$. Since $B_i=P_i\cap\{h_1=\dots=h_c\}$ for $c=\mathrm{codim}_{P_i}B_i$ affine functionals, "$L_i\in B_i$" is at most $c^*(k_i)$ affine conditions on $\Pi'$. $\Pi''\ni(x_0,y_0)$ is nonempty.
- Acceptance. Every point of $\Pi''$ satisfies all affine conditions with its actual gate values (as on $\Pi'$) and has $L_i(\text{actual wires})\in B_i\subseteq\mathrm{supp}\,\psi_i$ for every $i$; so it is accepted and $\mathrm{proj}_x\Pi''\subseteq S$. Correct.
- Kernel count. $\Pi''\subseteq W$, $\dim\Pi''\ge\dim W-m-r-\sum_ic^*(k_i)$; the zero-$x$ directions of $W$ have dimension $g-q+q_x$; hence $\dim\mathrm{proj}_x\Pi''\ge K-m-r-\sum_ic^*(k_i)-q_x\ge K-2m-\sum_ic^*(k_i)-q_x$. The guessed count $g$ cancels as before. With S42088 (1) ($\dim\le t$) and Lemma A ($q_x\le\log_2(1/\mu_\lambda(S))/\log_2(1/(1-\lambda))$, using $\mu_\lambda(S)\le\mu_\lambda(V)$) the first display of the Theorem follows. Correct.
- Cost in $P_i$ versus Lemma 1's $P$: the proof's remark is right ($\dim P_i-\dim B\le\dim P-\dim B$), and in any case S42092's Statement already measures cost in the affine hull, which is exactly what the step uses.

Minor (1a): if $S=\emptyset$ there is no base point; then $\mu_\lambda(S)=0$ and the right side is $-\infty$ under the usual convention. Same convention as S42091; harmless.

### Check 2: T-count inequality

$4m+\sum_ik_i\ge2(2m+\sum_ic^*(k_i))$ is equivalent to $\sum_ik_i\ge2\sum_ic^*(k_i)$, which holds termwise since $c^*(k)\le\lfloor k/2\rfloor\le k/2$ for $1\le k\le5$. Combined with the Theorem this gives the Statement's display for every $0<\lambda\le\frac12$.

Minor (2a): "every $k_i\le5$" formally admits $k_i=0$, which S42092 does not tabulate. An image of $|T\rangle^{\otimes0}$ is a postselected stabilizer vector, whose support is empty or affine, so its cost is $0$ and the inequality still holds termwise.

### Check 3: asymptotic consequence and threshold

- $\lambda=t_K/K=\rho+O(1/K)\le\frac12$, $1\le t_K\le K/2$ for large $K$; $\mu_\lambda(S)\ge2^{-\varepsilon K-o(K)}\binom K{t_K}\lambda^{t_K}(1-\lambda)^{K-t_K}\ge2^{-\varepsilon K-o(K)}/(K+1)$ (binomial mode). So the $T$-count is at least $2(1-\rho)K-2\varepsilon K/\log_2(1/(1-\rho))-o(K)$. Correct.
- $\rho=0.42895\cdot0.46010=0.197359895$ exactly, so $2(1-\rho)=1.60528021$ exactly.
- By hand: $\ln(1-\rho)=\ln0.8+\ln1.00330013125=-0.2231435513+0.0032946978=-0.2198488535$; $\log_2(1/(1-\rho))=0.3171748507$; $2/\log_2(1/(1-\rho))=6.3056701856\ldots$. The printed $6.3056702$ is rounded up, the safe direction for a lower bound with $\varepsilon\ge0$. Correct.
- Threshold. S42084 needs $\tau<(0.02298134-\varepsilon)/0.014=1.6415242857\ldots-71.4285714\ldots\varepsilon$. Together with $\tau\ge1.60528021-c\varepsilon$, $c=6.30567019$: $(71.42857143-c)\varepsilon<0.03624407571$, i.e. $\varepsilon<0.03624407571/65.12290124=0.000556548\ldots$ (same value $0.00055654885$ as in S42091, as it must be: $\tau=2(2a+b)$ maps one inequality onto the other). With the rounded $6.3056702$ the value agrees to all printed digits. Since $0.0005565489<0.00055655$, "forces $\varepsilon<0.00055655$" is correct (strict, as the lower bound must lie strictly below the strict upper bound).

### Check 4: model and scope

- Wires are affine in $(x,y,z)$ as in S42086; $L_i$ is affine in the wires, hence in $(x,y,z)$; gadget constraints produce no outputs, so no wire depends on a gadget and the circuit is well defined. $\mathrm{supp}\,\psi_i$ is the computational-basis support on $s_i$ qubits. "Postselected-Clifford image" is the notion of S42260 used by S42092; the Statement does not name S42260 (Minor 4a, wording only).
- The $T$-count $4m+\sum k_i$ is a definition of the model; the Statement does not claim that gadget circuits realise S42084 states (that gluing, via S42263 and positive amplitudes, is only in the Description). The corollary is phrased for gadget circuits ("in that model"), so it claims no more than the proof gives. The hypotheses $t\le K/2$ and "$k_i\le5$" are used or harmless; nothing stronger is asserted.

### Counterexample attempts

1. $B(K,1)$ by the $K-1$ checks $x_i(x_{i+1}+\dots+x_K)=0$ as $k=2$ gadgets: $T$-count $2(K-1)$; bound as $\lambda\to0$ is $2(K-1)$. Tight, no violation.
2. One $k=4$ gadget with $\mathrm{supp}=B(3,1)$ and $L=\mathrm{id}$, $K=3$, $t=1$: $\mu_\lambda=(1-\lambda)^2(1+2\lambda)$, the ratio term tends to $0$ as $\lambda\to0$, bound $\to4$, $T$-count $4$. Tight. At $\lambda=\frac12$ bound $2$.
3. Gadgets sharing wires with products (e.g. $L_i$ reading gate outputs): the argument linearises gate outputs before the gadget step, so shared wires cost nothing extra; no violation possible without breaking Lemma B.
4. Domain conditions that make $V$ small (gadget hull $P_i$ a proper subspace, e.g. $\{x_1=0\}$): they enter $q_x$, paid for by Lemma A through $\mu_\lambda(S)$; no violation.
5. A gadget whose support needs more than $\lfloor k/2\rfloor$ conditions would break the bound, but that is excluded by S42092 for $k\le5$ (taken as given). The Statement is exactly as strong as S42092.

### Summary of issues

No Major issue. Minor: (1a) empty $S$ convention; (2a) $k_i=0$ not covered by S42092 but trivially cost $0$; (4a) the Statement could cite S42260 for "postselected-Clifford image". None affects correctness. The card's status depends on S42092 (currently proved, unrefereed).

Verdict: Correct
