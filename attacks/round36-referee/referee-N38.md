# Referee N38 (round 36, top old cards)

Referee N38. Date 2026-10-30. Cards: S2100, S2101, S2122, S2160, S2162, S2342.

Independence: no referee file was opened, including `47-referee-round31-wave1-wave2-key-chains.md`, which my list gives as a pointer for S2342. A card file comes back whole on Read, so the History lines and the Referee Note on S2122 were on screen. They were not used. Bash is blocked, so no script was run.

## 1. Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2100 | Correct | yes | Moebius inversion both ways, Smith and Hadamard bounds, small values and (iii) all check; two-strand chains are real with $\mu\le3$ by S0562. |
| S2101 | Correct | yes | Subadditivity, flat/non-flat splitting and (iii) check; $\mu=4$ needs S0425 on flat cells and $s(3)\le3$ on non-flat cells, and both hold. |
| S2122 | Wrong | no | Explicit 1-qubit decompositions refute (2b), (2c) and $v(b_1)=v(b_2)$; a 2-qubit one refutes the phase clause of (2a). Route's (2c) has an algebra slip; sealed (2b) differs from the route. |
| S2160 | Correct | yes | The second-difference identity gives $B|_{K\times K}=0$, affineness and the $K_0$ factorisation; Lemma 1.1 gives invariance; monotonicity is row restriction. |
| S2162 | Correct | yes | Clauses 1, 2 by hand, $s_{\mathbb R}(7)=8$ attained by hand; $M=6$ re-derived by hand; $M=7$ hand-proved for $|P_z|\le8$; $|P_z|\le8$ rests on a script read, not run. |
| S2342 | Minor | yes | Bijection, anti-alignment and collapse hold; the card cites S2241 for $e_{l_1}=e_{l_2}$, which it does not say, and $e_{\mathcal K}$ is undefined; both repaired in two lines from the sealed hypothesis. |

## 2. Clauses that stand

**S2122.** These hold, and all are proved in the route except where noted.

- Item 1 entire: (1a), (1b), including $\epsilon_T(V,t)=0$.
- Opening of item 2: $C_T^{(1)}\ne\emptyset$, $\omega|_{C_T^{(0)}}$ takes at most one value, and $\tau_1|_{L_\zeta}\equiv(b_1+b_2\zeta)^{-1}$.
- (2a) minus its last sentence: $(b_1,b_2)=(\frac12,\frac12)$, $\epsilon_T(V,t)=2$, $(\tau_1,\tau_2)=(1,1)$ on $C_T^{(1)}$, $\tau_2=-\tau_1$ on $C_T^{(0)}$, $C_T^{(0)}\ne\emptyset$.
- (2b) with the route's phases in place of the sealed ones: $(b_1,b_2)=(\frac{1-i}2,\frac{1+i}2)$, $\epsilon_T(V,t)=1$, $(\tau_1,\tau_2)\in\{(1,1),(i,-i)\}$ on $C_T^{(1)}$, $\omega=i$ on $C_T^{(0)}$; the value $\omega=-i$ never occurs.
- $2b_1,2b_2\in R$; $\min(v(b_1),v(b_2))\in\{0,-1,-2\}$; if the minimum is negative then $v(b_1)=v(b_2)$. So no piece with $v\le-3$ sits in a rank-2 two-way cell.
- Real case: $|b_1|=|b_2|=\frac12$ (not $b_1=b_2$ without the sign normalisation).

Correct third family, replacing (2c), my derivation from the route's Case II: up to $\mu_4$ and swap, $(b_1,b_2)=(1,\varpi)$, with $C_T^{(0)}=\emptyset$, $\{(\tau_1,\tau_2)\}=\{(-i,1),(i,-i)\}$, $v=(0,1)$, $\epsilon_T(V,t)=0$. Every rank-2 cell is (2a), (2b) or this family.

## 3. `uses` corrections

| card | invoked, not listed | listed, never invoked |
|---|---|---|
| S2100 | S0562, S0662: clause (iii) needs chains real of multiplicity $\le3$ (S0663 is only in `related`) | none |
| S2101 | none | none |
| S2122 | none | S0001 |
| S2160 | none | S0420, S0423, S0424, S0710: only Prop 1.2, which is not sealed, uses S0423 and S0424; no $r$ or Smith bound enters |
| S2162 | none | S0741; S0425 enters only through S2100 and S2101 |
| S2342 | S2240: defines $H_{\rm deep}$, $U_{\le T_*}$, and the route cites its clause (1) | S0001, S0065, S2142, S2241 (cited for a claim it does not make) |

## 4. Notes

**S2100.** ($\le$) Non-realised $T\in\mathcal I(B)$ get $f=0$, and every $T'$ with $l\in T'\subseteq T$ stays in $\mathcal I(B)$, so the interval sums are complete at $U=T(x)$. ($\ge$) is restriction to $\Omega_U$.
(ii): $\epsilon_T\le\epsilon_{T'}\le v(d_\rho(N'))$; $v(d_j)\ge1$ (real: $2$) for $2\le j\le\rho-1$; Hadamard; real ratios reduce to a $\pm1$ matrix by unit row scaling. Upper $s(4)\le5$ also by hand: $|\det|^2=256$ means a complex Hadamard matrix, so $4N'^{-1}$ is integral; otherwise $v(\det)\le7$. Lower: $s_{\mathbb R}(5)\ge4$ from a $\{0,1\}$ matrix of det $2$ (Smith $(1,2,2,2,4)$); $s_{\mathbb R}(6)=6$ from $J-2I$, whose inverse has denominator $8$; $s(4)=5$ attainment taken from S0425.
$s,s_{\mathbb R}$ are not defined in the sealed text; route Lemma 1.4 defines them. No truth issue.

**S2101.** (i): $L_S(W)\subseteq L_W$ gives subadditivity; the sealed second clause drops "finite family of stabilizer-spanned $W_\alpha$", which $a_{\max}(W_\alpha)$ presupposes.
(ii): for flat $T$, $t\mathbf 1_{A_T}=\sum_{l\in T}c_l\tau_l\mathbf 1_{A_T}\in L_{V_T}$; flat cells are disjoint; the $t_0$ residual satisfies the hypotheses of the Moebius step.
(iii): $\mu=1,2,3$ by $\epsilon_T\le0,2,3$; $\mu=4$ as in the table; real by $s_{\mathbb R}$. At $\mu=5$ general and $\mu=7$ real, lower-rank flat cells are already under $6$, so only top dimension remains.

**S2122.** Attack on each example: the only moves are $\mu_4$-multiples and swap, and a move must land on the canonical $b$.
(2b): $n=1$, $s_1=(1,-i)$, $s_2=(1,1)$, $b=(\frac{1-i}2,\frac{1+i}2)$, $t=(1,0)$, $\omega=(1,i)$. Sealed: $t=1$ on $\{\omega=i\}$ with $(\tau_1,\tau_2)=(-i,1)$; but $\frac{1-i}2(-i)+\frac{1+i}2=0$. The only other normalisation, $(is_2,-is_1)$, has $\omega=(-1,i)$ and also fails.
(2c): $n=1$, $s_1=(1,-1)$, $s_2=(1,i)$, $t=(1,1)=i\,s_1+(1-i)s_2$. Then $\rho_T=2$, $v(b)=(0,1)$, and $\{|b_1|^2,|b_2|^2\}=\{1,2\}$ matches none of $\{\frac14\},\{\frac12\},\{2,5\}$. Route slip: $\frac{1-i}{-1-i}=i$ and $\frac{-2}{-1-i}=1-i$, not $-1+i$, $2-i$. Sealed (2c) is empty at rank 2: $|b_1+b_2\omega|=1$ only at $\omega=1$. Also $-1\pm i\notin R^\times$.
(2a): $n=2$, order $00,01,10,11$, $s_1=(1,1,-1,1)=(-1)^{x_1+x_1x_2}$, $s_2=(1,-1,1,-1)=(-1)^{x_2}$, $b=(\frac12,\frac12)$, $t=\mathbf 1_{\{00\}}$. Sealed: $\{\tau_1=1\}=C_T^{(1)}$; here $\{\tau_1=1\}$ has 3 points, swapped 2 points, and $C_T^{(1)}$ has 1.
Real parenthesis: $s_1=(1,1)$, $s_2=(1,-1)$, $t=(0,1)$ has $b=(\frac12,-\frac12)$; fine only after the sign normalisation.

**S2160.** $u(x\oplus y)=u(x)+u(y)+2B(x,y)$ with $B_l=\ell_l(x)\ell_l(y)+B_{q_l}(x,y)$, bilinear, diagonal $\ell_l$. Second difference at $x_{a_0}$ gives $2B(y_1,y_2)=0$ on $K$; subtraction gives the fibre formula; $K_0$-invariance holds on all of $A$ and $K_0$ does not depend on the $x_a$ because $B|_{K\times K}=0$. Multiplying by $\bar\tau_1$ preserves every lattice, and Lemma 1.1 needs only an affine section. In part 2, $i^{\alpha\cdot u}=\prod h_l^{\alpha_l}$ and $\bar s\circ L$ are Clifford with flat support. Test: $d=2$, $u_2=x_1+2x_1x_2$ matches the formula. $\Sigma(W)$ here means stabilizer states on $W$, not the S0100 symbol.

**S2162.** Clause 1: $N\sim1\oplus2B$, Williamson $|\det B|\le9$ (literature, no card), rectangular $N$ by S0420 monotonicity. Attained: $z=(1,1,2,2,3,3)$ mod $8$, $B$ with row supports $\{2,3,4,6\},\{2,3,4,5\},\{1,3,4,6\},\{1,2,5,6\},\{4,5,6\},\{3,5,6\}$; $Bz=8\mathbf 1$, $\det B=\pm8$, Smith of $N$ is $(1,2^5,16)$.
Clause 3 logic: real and imaginary parts split; $h_l\in L_{\rm char}$ covers lower depth; $P\subseteq P_z$ with $z$ scaled and sorted loses nothing. `scripts/r30_25_real_M7_char.py` and `snf_2_exponents` read line by line: correct.
$M=6$ by hand: $z$ has no zero entry ($s_{\mathbb R}(5)=4$). Types (#1,#3,#2) of rank 6: (5,0,0), (4,1,0), (1,4,0), (4,0,1), (2,2,1), (3,0,2), (2,1,2), (1,2,2), exactly the 8 quoted. Translation by $p_0\in P_z$ flips signs of $z$, leaving 3 classes; $4\overline\Lambda\subseteq L_{\rm char}$ checked on each.
$M=7$ by hand: $k=4$ forces Smith $(0,1^5,4)$, all nonzero minors $\pm512$. For primitive $w$ with $wN\equiv0$ mod $16$, $w\cdot\chi_\alpha\equiv4\sum_{\{l,m\}\subseteq\alpha}\sum_pw_pp_lp_m$ mod $8$. If all those sums are even, the odd support of $w$ is a nonzero word of $RM(3,6)$, so weight $\ge8$. Hence for $|P_z|=7$ some character has depth $\ge2$, which gives $8\overline\Lambda\subseteq L_{\rm char}$. For $|P_z|=8$ the relation has weight $4$ or $6$ (weight $8$ gives an order-8 Hadamard matrix, $k\le3$), and $RM(2,6)$ minimum weight $16$ finishes. Not re-derived: $|P_z|\in\{7,8\}$, the script's output (Prop 1.8).
Pointer slip: Evidence says route 22 Theorem 1.5; the theorem is 1.6.

**S2342.** Repair: if $e_{l_1}>e_{l_2}$ then $v(t_{\rm deep}(x))=-e_{l_1}<-e_{\rm sh}$ on the 2-cell, contradiction; this holds for every deep pair, since $e_l\ge e_{\rm sh}+1$. So $e$ is constant on components of $G_2$ and $e_{\mathcal K}$ is well defined. The sealed $\max$ hypothesis, stronger than the route's $\min$, is therefore fine, and the card's own proof then runs: $1+\zeta\in\varpi^3R$ leaves only $\zeta=-1$, since $v(2)=2$ and $v(1\pm i)=1$. The sealed setting is more general than $\mathbf 1_{\Lambda_k}$, so S2240, S2242 are not needed beyond definitions. Parts 1 and 3 check directly.

## 5. Flags outside the batch

- S2161 sealed clause $\varpi^{2\lceil\log_2\mu_B\rceil}L_V\subseteq L_{B^{\rm cell}}$ for $\mu_B\le5$ contradicts S2100's Description and route 22 Corollary 1.5(c) at $\mu_B=4$: $e=5>4$ on the realisable $\mu_4$ sets of S0425. $L_S(V^{\rm cell})$ is what holds.
- Same slip in `attacks/round30-structure/25-single-flat-thin-cells.md` Theorem 1.4(3).
- Route 23 Theorem 2.3(1): the parenthesis $v(x_p)=v(y_p)\in\{0,-1,-2\}$ inherits the false equal-valuation claim at depth $0$; S2126's sealed text not checked.
- S2122 users: the lines seen in S2126 and S2204 need only item 1 or depth $\le2$; S2201, S2203, S2205, S2243 not checked.
- S2122 Statement uses $\epsilon_T(V,t)$, defined only in route 23, not in S2100.
