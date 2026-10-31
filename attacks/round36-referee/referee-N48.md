# Referee N48

Batch N48: S2102, S2106, S2110, S2108, S2161, S2221. Date 2026-10-30. No script was run (Bash blocked); scripts were read. Every counterexample below is checked by hand and can be repeated on paper.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2102 | Wrong | no | $e_\mu(V,B)\le\bar e(\mu)$ fails at $\mu=4$: a cutoff allows a non-flat $\lvert T\rvert=4$ cell with $\epsilon_T(V)=5$. Explicit 3-qubit family in Notes. |
| S2106 | Minor | yes | Route rests on S2104 at $\bar e(4)=4$. With S4196 at $\mu_0=4$ the budget $L_4/2$ overshoots $L_5/2$; the slack in $(\mu_0+1)(M+1)^{\mu_0}$ repairs this for large $n$. |
| S2110 | Minor | yes | (a) wrongly says S1908 bounds $e_\mu$; repaired by $V_W^{\rm cell}\subseteq V_+$. (c) branch $e=2\mu$ needs a sharper count; repaired. (b) correct, "equivalently" is loose. |
| S2108 | Wrong | no | Conjecture false at real $\mu=8$: point states puncture a flat down to any $\pm1$ matrix; an explicit $7\times7$ matrix gives $\epsilon_T(V)=8>6=2\lceil\log_28\rceil$. |
| S2161 | Wrong | no | Consequence fails at $\mu_B=4$: explicit 2-qubit single-flat family has $\varpi^4L_V\not\subseteq L_{B^{\rm cell}}=L_B$. First display and $\mu_B\ne4$ stand, given the scripts. |
| S2221 | Overclaimed | unknown | Clause 3 at $\mu=8$: proof reads $2\lceil\log_28\rceil$ as 8, it is 6, so only $r\le8$ is proved. Clause 1 true after repair; clause 2 rests on the script, not the text. |

## Clauses that stand

**S2102.**
- (a), for every $\mu$: $V\subseteq V^{\rm cell,\le\mu}_+$, the dimension bound, and $r(V,V^{\rm cell,\le\mu}_+)\le e_\mu(V,B)$.
- $e_\mu(V,B)\le\bar e(\mu)$ for every $\mu\ne4$. At $\mu=4$: $e_4\le5$ always, and $e_4\le4$ when no realised non-flat $T$ has $\lvert T\rvert=4$ (for instance true multiplicity at most 4, or $H_4(B)=\emptyset$).
- (b): the first sentence and the dimension display for every $\mu$, at exponent $e_\mu(\mathrm{span}W,W)$. The last display for $\mu\ne4$, and at $\mu=4$ with $\varpi^5$ in place of $\varpi^4$.
- Unknown at $\mu=4$, no counterexample found: $r(V,V_+^{\rm cell,\le4})\le4$ and $\chi_R(\varpi^4t)\le\dots$. In my family $r=0$, so only the middle link fails.

**S2108.** No clause of the Statement. The Description's known cases stand: $\mu\le5$ with $\mu_4$ phases, $\mu\le7$ with real ratios.

**S2161.**
- First display: $a_{\max}(V)\le4$ and $e_B(V)\le6$ for rank-5 single-flat families, given the outputs of the scripts below.
- Consequence at $\mu_B\in\{1,2,3,5\}$, including $r(V,V^{\rm cell})\le e(V,B^{\rm cell})\le6$ at $\mu_B=5$.
- At $\mu_B=4$: $\varpi^5L_V\subseteq L_{B^{\rm cell}}$ (S2100) and $\varpi^4L_V\subseteq L_S(V^{\rm cell})$ (S2101(iii)). The second is the true form.

**S2221.**
- Clause 1, $s_{\mathbb R}(8)=10$, with the repair in Notes.
- Clause 2, given the output of `scripts/r30_28_real_M8.py`.
- Clause 3 for $\mu\le7$ (S2162, S2163). At $\mu=8$ both bullets hold with bound 8, not $2\lceil\log_28\rceil=6$.

## `uses` corrections

- **S2102:** none.
- **S2106:** none. S2102 enters only through S4196 and the numbers $\bar e$ in S2105.
- **S2110:** none.
- **S2108:** none.
- **S2161:** S0741 listed, never invoked. S0500 is cited in route 25 for "$a_{\max}\le3$ on 3 qubits", which S0500 does not state; it sits in `related` and should stay there. The step is carried by `scripts/r30_28_check_M5_30.py`, which S2161's Evidence omits.
- **S2221:** drop S2109: the "single-ray character factoring" cited under that id is not in S2109. Add S0425 and S0420 for $M\le5$: S2162(3) covers $M=6,7$ only. "S2160(3)" does not exist; S2160 has clauses 1 and 2, and no card is needed for that step once the proof is read as dual enumeration.

## Notes

**The family $G$, used for S2161 and S2102.** On $\mathbb F_2^2\ni(x,y)$ take the four product stabilizer states $g_1=1$, $g_2=i^x(-1)^y$, $g_3=(-i)^x(-1)^y$, $g_4=(-1)^x(-i)^y$. Rows at $(0,0),(1,0),(0,1),(1,1)$:
$$(1,1,1,1),\quad(1,i,-i,-1),\quad(1,-1,-1,-i),\quad(1,-i,i,i).$$
Identity, checked at all four points: $\mathbf 1_{(0,0)}=\frac14g_1+\frac{3-i}8g_2+\frac{1-i}8g_3+\frac{1+i}4g_4$. Subtracting row 1 and dividing by $\varpi$ gives a $3\times3$ matrix of determinant $-4i$, so $\det=-4i\varpi^3\ne0$ and the expansion is unique. $v(3-i)=1$, so $v(c_2)=-5$, and Smith is $(0,1,1,5)$. Patterns $(1,3,2),(2,2,3),(3,1,1)$ reduce mod 2 to the subspace $\{000,110,001,111\}$ injectively: this is one of the 48 sets of S0425, with $a_{\max}=0$.

**S2102.** Theorem 2.1 is correct up to $r\le e_\mu$: Moebius truncation, flat cells, $h\in L_\Delta$ and $V\subseteq V_+$ all check, as does Corollary 2.2. The error is "$\le\bar e(\mu)$ by Corollary 1.7", which uses "non-flat implies $\lvert T\rvert\le\mu-1$" for the true multiplicity, while $\mu$ here is a cutoff.
- Counterexample, $n=3$, coordinates $(x,y,w)$, $\mu=4$: $s_l=g_l(x,y)$ on $\mathbb F_2^3$ for $l\le4$, and $s_5=\mathbf 1_{\{w=0\}}$. Then $T=\{1,2,3,4\}\in\mathcal I_{\le4}(B)$, $A_T=\mathbb F_2^3$, $\Omega_T=\{w=1\}$, so $T$ is non-flat.
- $t=\mathbf 1_{\{x=y=0\}}=\sum_{l\le4}c_ls_l\in L_V$. On $\Omega_T$ the matrix $N_T$ is the invertible table above, so $\varpi^et|_{\Omega_T}\in\Lambda_T$ iff $\varpi^ec\in R^4$ iff $e\ge5$. Thus $e_4(V,B)\ge5>4=\bar e(4)$.
- Attack: $B$ need not be independent or minimal, and here it is independent anyway. Legal as sealed. The defect is one link, and only at $\mu=4$; $\mu\ne4$ uses $s(\mu)$ directly.

**S2106.** Put $L_e=\big(\frac{n-k+1}{k(\log_2n+(e+5)/2)}\big)^k$. For $\mu_0\ne4$ the proof is S4196 plus the arithmetic, all checked: $\sum_{j\le\mu}\binom Mj\le(M+1)^\mu-1$, and $k/\mu_0\ge2+1/\mu_0>2+1/(3\mu_0)$.
- At $\mu_0=4$ ($k\ge9$), S2105 gives $\lvert H_4\rvert\le L_4/2$ but S4196 has $L_5$ on the left.
- Repair: $M+4\sum_{j\le4}\binom Mj\le(M+1)^4$, so $(M+1)^4\ge L_5-L_4/2\ge L_4/10$ once $L_5\ge\frac35L_4$, true for large $n$. That is the sealed inequality, $\frac1{2\cdot5}L_4$.

**S2110.**
- (a): "under S1908, $e_\mu(V_W,W)\le2\lceil\log_2\mu\rceil$" is unjustified: S1908 bounds $r$, not the local $\epsilon_T(V)$, and S2108's counterexample shows the local bound fails. Repair: for $\lvert T\rvert>\mu$, $A_T\subseteq H_\mu(W)$, so $V_W^{\rm cell}\subseteq V_+$. S1908 for the independent family $W$ then gives $\varpi^et_W\in L_S(V_+)$ with $e=2\lceil\log_2\lvert W\rvert\rceil\le2k\log_2n+2$. The rest (S0620, S1620's second inequality, which is valid for every $e$; exponent arithmetic) checks.
- (b): S0986(ii) at $e^{\min}\le e$, with monotonicity for $j\le e-e^{\min}$. "Equivalently $\mathrm{HL}(P_0)$" overstates S1720, which gives $\mathrm{HL}(P_0)\Rightarrow\mathrm{DL}(P)$ and $\mathrm{DL}(P)\Rightarrow\mathrm{HL}(P^2)$; only the first is needed.
- (c): the route's dimension $\mu2^\mu\binom K{\le\mu}$ covers the branch $e=s_{\mathbb R}(\mu)$, and always $s_{\mathbb R}\le\bar e$. Branch $e=2\mu<s_{\mathbb R}(\mu)$ forces $\mu\ge9$. There S1902 with $N\le\mu(K+1)^\mu/\mu!$ gives $5^\mu N\le(\mu+1)(2K+2)^\mu$. S1906, the forcing at $m=2,3,4$, and the S1908 clause (pass to a sub-basis) check. $\bar e(4)=4$ is valid here because $\mu$ is the true multiplicity.

**S2108.** Any $\rho\times\rho$ $\pm1$ matrix with first row and column 1 is the pattern of a non-flat cell of a multiplicity-$(\rho+1)$ basis, so (L2) is exactly $s_{\mathbb R}(\mu-1)\le2\lceil\log_2\mu\rceil$.
- Counterexample, $n=6$, $\mu=8$: $s_0=1$, $s_l=(-1)^{x_l}$ for $l\le6$, and $\mathbf 1_{\{x\}}$ for each of the 57 points outside $\Omega=\{0,a,b,c,d,e,f\}$, where $a=000101$, $b=000011$, $c=111001$, $d=110110$, $e=101110$, $f=011110$.
- With $z=(1,1,1,3,3,5)$ each nonzero point has $z\cdot x=8$, so $\frac1{16}(2s_0+\sum_lz_ls_l)$ equals $1$ at $0$ and $0$ at the other six points. The $6\times6$ matrix of $a,\dots,f$ has determinant $8$ ($d+e+f-2c-3a-3b=-8e_6$), so the $7\times7$ matrix is invertible, the 64 states form a basis, and $T=\{0,\dots,6\}$ has $\Omega_T=\Omega\subsetneq A_T$.
- $t=\mathbf 1_{\{0\}}\in L_V$ forces coefficient $\frac1{16}$, so $\epsilon_T(V)\ge8>6$. Here $r(V,V^{\rm cell})=0$, so S1908 is untouched.
- $\mu_4$ phases: the same construction with $u_l=\ell_l+2q_l$ makes (L2) at $\mu=6$ equivalent to $s(5)\le6$, and route 25's rank-5 sets at $e=7$ would refute that too.

**S2161.** Consequence at $\mu_B=4$: take $B=\{g_1,\dots,g_4\}$ on $\mathbb F_2^2$. All $A_T=\mathbb F_2^2$, so $B^{\rm cell}=B$; $V=K^4$, $L_V=R^4$, $\mu_B=4$. If $\varpi^4\mathbf 1_{(0,0)}\in L_B$ then by uniqueness $\varpi^4c\in R^4$, but $\varpi^4c_2=-\frac{3-i}2\notin R$. Route 25 Theorem 1.4(3) writes the $\mu\le5$ claim while checking only $\mu=5$; route 22 Corollary 1.5(c) and S2100's Description already state $e=5$ at $\mu=4$.
- First display, read through the scripts: dual reduction complete, including $e>7$ via $\varpi^{e-7}c$; `div_varpi_e` correct; $W$ scan correct; Lemma 1.6 sound.
- `is_stab_on_W` tests only one 3-flat at full support 16, but $\dim W=4$ cannot occur: the set $S$ of odd $z_l$, $l\ge2$, has odd size and is orthogonal to $W$.
- Theorem 1.7's "contradicting minimality" should read: directly $\varpi^mc_z\in L_S(V)$ with $m\le4$, so $\varpi^4t\in L_S(V)$.
- The $\beta$ argument for the 30 orbits checks. Numerical outputs are quoted, not re-run.

**S2221.**
- Clause 1: "$4\mid d_j$ for $j\ge3$" is false (bordering the S2108 matrix gives order 8 with Smith $(1,2,2,2,2,2,2,16)$). Repair: $N\sim\mathrm{diag}(1,-2B)$ with $B$ a $7\times7$ $\{0,1\}$ matrix and $\lvert\det B\rvert\le32$. If $\lvert\det B\rvert=32$, $N$ is Hadamard and $d_8\mid8$; otherwise $v_2(d_8)\le1+4=5$.
- Attained: $z=(1,2,3,4,5,6,7,4)$, rows all-ones and $1-2\mathbf 1_S$ for $S=\{3,6,7\},\{4,5,7\},\{1,3,5,7\},\{1,4,5,6\},\{2,3,5,6\},\{1,2,6,7\},\{2,3,4,7\}$, each of sum 16. These have rank 8 and $Nz=32e_0$.
- Clause 2: the text treats patterns as a coset of a linear image, which ignores quadratic $q_l$, and speaks of $2{,}667$ $\mathrm{GL}(7,2)$-orbits, which do not exist. The script does something else and correct: the dual enumeration of S2162 over sorted $z\in(\mathbb Z/2^{k-1})^7$. Its "rk-8" count includes rank-deficient sets, harmless. Output not re-run.
- Clause 3: "$s_{\mathbb R}(7)=8=2\lceil\log_28\rceil$" is arithmetically false. S2108's family shows non-flat cells really reach 8, but there $r=0$; I found no real basis with $r>6$, and a search needs punctures that kill the character rays.

## Flags outside the batch

- S2109 assumes S2108, which is false, so its forward implication is vacuous and (L2) is no route to S1908. Its converse clause is unaffected.
- S2105 `uses` S2102 only for the numbers $\bar e$. If S2102 is refuted, re-point it at the successor, or it taints S2105 and everything through it.
- S4196 needs only the first sentence of S2102(b), which stands.
- `attacks/round30-structure/28-referee25-general-mu-cells.md` audits statements that do not match route 25's S2160-S2165: its titles differ, and it cites "S2160(3)". It is the only referee of S2163.
- 18 cards `use` S2221 directly. Any that reads clause 3 as $r\le6$ at $\mu=8$ relies on the overclaim: check S2906, S3224, S2950, S2485 first.
- Cards citing (L2) at $\mu=6$ or real $\mu=8$ with bound 6 on $\epsilon_T(V)$ need the S2108 counterexample applied; those with bound 8 are fine.
- Route 25 cites S0500 for "$a_{\max}\le3$ on 3 qubits". No such clause there; check other uses of that citation.
