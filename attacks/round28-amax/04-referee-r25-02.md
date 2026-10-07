# Round 28 route 04: referee report on round 25 route 02 (rigid spans)

Status: DONE (2026-10-07). Referee: round 28 route 04 agent. Id block S0500-S0519 (used: S0500, S0501). Nine cards refereed Correct (S0122-S0127, S0130, S0133, S0136), two Wrong and deprecated with corrected replacements (S0128 -> S0500, S0129 -> S0501), two conjectures left alone (S0131, S0132).

Source: `attacks/round25-exchange/02-rigid-spans.md`. Cards: S0122-S0133, S0136 (S0134 question, S0135 deprecated: skipped).

Verdict scale: Correct / Correct after fixes / Gap / Wrong. Every verdict below rests on a re-derivation written in this file.

## Setup and definitions used

Notation of S0100: $R=\mathbb Z[i]_{(\varpi)}$, $\varpi=1+i$, $v=v_\varpi$ ($v(2)=2$); $\Sigma(V)$ the stabilizer rays of $V$; $L_V=V\cap R^{2^n}$; $L_S(V)=\sum_{s\in\Sigma(V)}Rs$; $a_{\max}(V)$ the largest elementary divisor exponent of $L_V/L_S(V)$; $e^{\min}(V,t)=\min\{e:\varpi^et\in L_S(V)\}$ (S0101). Rigid (S0120): $|\Sigma(V)|=\dim V$. Stabilizer distance $k(s,t)$ (S0121). A *Pauli pair* in $\Sigma(V)$ is $\{u,u'\}\subseteq\Sigma(V)$ with $u'\propto Pu$ for a Pauli $P$ (then $P\notin\pm S_u$ and $u\perp u'$).

Two facts used throughout, both standard: (F1) a stabilizer state on $n+n'$ qubits is, up to a local Clifford $C\otimes C'$, $|\Phi\rangle^{\otimes r}\otimes|0^{n-r}\rangle\otimes|0^{n'-r}\rangle$ (Fattal, Cubitt, Yamamoto, Bravyi, Chuang 2004); (F2) a 2-dimensional span $\mathrm{span}(u,Pu)$ with $u\perp Pu$ contains the six rays $u,Pu,u\pm Pu,u\pm iPu$ (S0205; also directly: $C$ with $Cu=|0\rangle|0^{n-1}\rangle$, $CPu\propto|1\rangle|0^{n-1}\rangle$).

Lattice facts (DVR $R$): a finitely generated torsion-free $R$-module is free; $L_V$ is saturated in $R^{2^n}$ ($R^{2^n}/L_V$ torsion-free), hence a direct summand; for free $R$-modules $L\subseteq F$, $L'\subseteq F'$ the natural map $L\otimes_RL'\to F\otimes_RF'$ is injective (flatness), so $L\otimes_RL'$ is identified with the $R$-span of the elementary tensors.

## S0123

**Statement.** $V\otimes V'$ rigid iff $V,V'$ rigid; then $\Sigma(V\otimes V')=\Sigma(V)\otimes\Sigma(V')$.

**Re-derivation.** *Only if.* $\{s\otimes s'\}$ for $s\in\Sigma(V)$, $s'\in\Sigma(V')$ are stabilizer states of $V\otimes V'$, pairwise non-proportional ($s\otimes s'\propto u\otimes u'$ forces $s\propto u$, $s'\propto u'$). So $|\Sigma(V)|\,|\Sigma(V')|\le|\Sigma(V\otimes V')|=MM'$ with $|\Sigma(V)|\ge M$, $|\Sigma(V')|\ge M'$: both are equalities.

*If.* Let $w\in\Sigma(V\otimes V')$. By (F1), $w=\sum_{j\in\{0,1\}^r}\alpha_j\otimes\beta_j$ with $\alpha_j=C^{-1}(|j\rangle|0^{n-r}\rangle)$, $\beta_j=C'^{-1}(|j\rangle|0^{n'-r}\rangle)$: Clifford images of computational basis states, so stabilizer states, pairwise orthogonal within each register. Write $w=\sum_k v_k\otimes v'_k$ with $v_k\in V$, $v'_k\in V'$ (possible since $w\in V\otimes V'$); then $(I\otimes\langle\beta_j|)w=\sum_k\langle\beta_j|v'_k\rangle v_k\in V_{\mathbb C}$ and also $=\|\beta_j\|^2\alpha_j$. A stabilizer state is a $\mathbb C$-multiple of a $\mathbb Q(i)$-vector, and $V_{\mathbb C}\cap\mathbb Q(i)^{2^n}=V$ ($V$ is defined over $\mathbb Q(i)$), so $\alpha_j\in\Sigma(V)$ up to a scalar; symmetrically $\beta_j\in\Sigma(V')$. If $r\ge1$ take $j=0\cdots0$ and $j'=10\cdots0$: $\alpha_{j'}=C^{-1}X_1C\,\alpha_j=P\alpha_j$ with $P$ a Pauli, $\alpha_j\perp\alpha_{j'}$, so $\{\alpha_j,\alpha_{j'}\}$ is a Pauli pair in $\Sigma(V)$ and by (F2) $\mathrm{span}(\alpha_j,\alpha_{j'})\subseteq V$ contains four further rays $\alpha_j\pm\alpha_{j'}$, $\alpha_j\pm i\alpha_{j'}$. Each of these is a stabilizer state of $V$ with two nonzero coefficients in the independent set $\Sigma(V)$, hence not proportional to any element of $\Sigma(V)$: $|\Sigma(V)|\ge M+4$, contradicting rigidity. (This does not even need S0136: it is the direct counting argument.) So $r=0$ and $w=\alpha\otimes\beta$ with $\alpha\in\Sigma(V)$, $\beta\in\Sigma(V')$; conversely every such product is a ray of $V\otimes V'$.

**Byproduct checked (needed for S0124).** The "if" argument uses rigidity of $V$ only through "$\Sigma(V)$ contains no Pauli pair": $r\ge1$ produces a Pauli pair $\{\alpha_j,\alpha_{j'}\}\subseteq\Sigma(V)$. So: if one factor is Pauli-pair-free, every stabilizer state of $V\otimes V'$ is a product $\alpha\otimes\beta$, $\alpha\in\Sigma(V)$, $\beta\in\Sigma(V')$.

**Adversaries.** $V=V'=\mathbb C^2$ (contains the Pauli pair $\delta_0,\delta_1$): $V\otimes V'$ contains Bell states, consistent (hypothesis fails). $V_1^{\otimes m}$ of S0105 (rigid by S0122: orthogonal pair with $k=1$): recovers S0105's ray count $2^m$. Sieve tower square (S0421, $M=4$): rigid with 4 rays, consistent with the machine count there. Numerical check of the Pauli-pair-free byproduct on a non-rigid factor (3-ray span, $k=2$): see `scripts/r28_04_product_rays.py` and the note under S0124.

**Verdict: Correct.** Statement as written; proof in route file Thm 3.1 is complete; `uses` (S0001, S0120, S0122, S0136) adequate (S0122/S0136 can be bypassed, as shown).

## S0124

**Statement.** If one of $V,V'$ is Pauli-pair-free: all stabilizer states of $V\otimes V'$ are products; $L_S(V\otimes V')=L_S(V)\otimes_RL_S(V')$; tensor products of lattice-rigid bases are lattice-rigid; $L_{V\otimes V'}/L_S(V\otimes V')\cong\bigoplus_{i,j}R/\varpi^{a_i(V)+a_j(V')}$; $a_{\max}$ adds. For rigid $V,V'$: $e^{\min}(V\otimes V',t\otimes t')=\max(0,-\min_sv(c_s)-\min_{s'}v(c'_{s'}))$.

**Re-derivation.** (1) Products: the byproduct under S0123. (2) Hence $L_S(V\otimes V')=\sum_{s,s'}R\,(s\otimes s')$, which is the image of $L_S(V)\otimes_RL_S(V')$ in $R^{2^{n+n'}}$ (injective by flatness, see Setup). (3) If $L_B=L_S(V)$ and $L_{B'}=L_S(V')$, then $L_{B\otimes B'}=\sum R\,(s\otimes s')$ over $s\in B,s'\in B'$ $=L_B\otimes L_{B'}=L_S(V)\otimes L_S(V')=L_S(V\otimes V')$, and $B\otimes B'$ is a stabilizer basis of $V\otimes V'$ (independence of elementary tensors of bases). (4) $L_{V\otimes V'}=L_V\otimes_RL_{V'}$: $R^{2^n}=L_V\oplus C$ and $R^{2^{n'}}=L_{V'}\oplus C'$ (saturation), so $R^{2^{n+n'}}=(L_V\otimes L_{V'})\oplus(L_V\otimes C')\oplus(C\otimes L_{V'})\oplus(C\otimes C')$; tensoring with $\mathbb Q(i)$ gives the analogous decomposition of $\mathbb Q(i)^{2^{n+n'}}$ with first summand $V\otimes V'$. An integral vector of $V\otimes V'$ has zero components in the last three summands and its first component is integral, i.e. lies in $L_V\otimes L_{V'}$. (This is also S0104's ingredient, round 25 route 01 Prop 2.2; I re-derived it rather than cite it.) (5) Smith bases: $L_V=\bigoplus_iRu_i$ with $L_S(V)=\bigoplus_i\varpi^{a_i}Ru_i$ (elementary divisor theorem over the DVR $R$ for the full-rank sublattice $L_S(V)\subseteq L_V$; full rank because $\Sigma(V)$ spans $V$), likewise $u'_j,a'_j$. Then $L_V\otimes L_{V'}=\bigoplus_{i,j}R\,(u_i\otimes u'_j)$ and $L_S(V)\otimes L_S(V')=\bigoplus_{i,j}\varpi^{a_i+a'_j}R\,(u_i\otimes u'_j)$, so the quotient is $\bigoplus_{i,j}R/\varpi^{a_i+a'_j}$ and $a_{\max}(V\otimes V')=\max_{i,j}(a_i+a'_j)=a_{\max}(V)+a_{\max}(V')$. (6) Depth formula: for rigid $V,V'$ the unique bases $B,B'$ are lattice-rigid (S0120, $\Sigma=B$), so by (3) $L_S(V\otimes V')=L_{B\otimes B'}$ and by S0101 $e^{\min}(V\otimes V',t\otimes t')=\min\{e:\varpi^e(t\otimes t')\in L_{B\otimes B'}\}$. The coefficients of $t\otimes t'$ in the basis $B\otimes B'$ are the products $c_sc'_{s'}$; $\varpi^e(t\otimes t')\in L_{B\otimes B'}$ iff $e+v(c_s)+v(c'_{s'})\ge0$ for all $s,s'$, iff $e\ge-\min_sv(c_s)-\min_{s'}v(c'_{s'})$. With $e\ge0$ this is the stated formula. (The formula holds verbatim for any pair of lattice-rigid bases of Pauli-pair-free factors, but the card restricts to rigid factors, which is fine.)

**Adversaries.** Both factors with Pauli pairs: $\mathbb C^2\otimes\mathbb C^2$ contains the Bell state, $L_S$ is not the tensor product of the factors' $L_S$ (both are $L_V$ here, and $|\Phi\rangle\notin R^2\otimes R^2$? It is: $\delta_{00}+\delta_{11}\in L_V\otimes L_{V'}$; here $L_S(V\otimes V')=L_S\otimes L_S$ anyway, no drop visible, as the route notes). The hypothesis is used exactly once, in (1); the rest is linear algebra over $R$. Mod-4 sieve span (S0242, twelve rays incl. Pauli pairs): the card makes no claim about its square, correctly leaving it as a Question in the route.

**Computational check.** `scripts/r28_04_product_rays.py` enumerates all stabilizer states on 4 qubits and lists $\Sigma(V\otimes V')$ for (a) $V=V'=\mathrm{span}(\delta_{00},\mathbf 1)$ on 2 qubits (3 rays, Pauli-pair-free, non-rigid) and (b) $V=\mathbb C^2\otimes|0\rangle$-type spans with a Pauli pair in both factors; (a) must give exactly $9$ product rays, (b) must give non-product rays. Result recorded below.

*Result of `scripts/r28_04_product_rays.py` (own enumerator `scripts/r28_04_lib.py`, all 36720 four-qubit stabilizer states):* $W=\mathrm{span}(\mathbf 1,\delta_{00})$ has 3 rays, no Pauli pair; $W\otimes W$ has exactly $9=3\cdot3$ rays, all products, $a_{\max}=0=0+0$. $V_1\otimes V_1$: $4$ rays, all products, $a_{\max}=2=1+1$. $V_1\otimes W$: $6$ rays, all products, $a_{\max}=1=1+0$. Control with Pauli pairs in both factors, $P=\mathrm{span}(\mathbf 1_{x_1=0},\mathbf 1_{x_1=1})$ (6 rays): $P\otimes P$ has $60$ rays, of which $36$ products, i.e. $24$ entangled rays appear exactly when the hypothesis fails. All as predicted.

**Verdict: Correct.**

## S0125

**Statement.** $V_2=\mathrm{span}(\mathbf 1_{\mathrm{odd}},(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$ on $n_0\ge4$ qubits, $t_2=\mathbf 1_{\{|x|\equiv1(4)\}}=\frac12(\mathbf 1_{\mathrm{odd}}+(-1)^{e_2}\mathbf 1_{\mathrm{odd}})$; $V_2^{\otimes m}$ rigid, $\dim 2^m$, $a_{\max}=2m$, $e^{\min}(V_2^{\otimes m},t_2^{\otimes m})=2m$.

**Re-derivation.** (i) $e_2(x)=\binom{|x|}2$, even iff $|x|\equiv0,1\pmod4$; on odd $x$ this gives $(-1)^{e_2}=+1$ iff $|x|\equiv1\pmod 4$, so $t_2$ is as stated and $t_2\in L_{V_2}$ (0/1 vector). $(-1)^{e_2}\mathbf 1_{\mathrm{odd}}$ is a stabilizer state (quadratic phase on an affine hyperplane). (ii) Both pieces share the flat $A=\{|x|\ \mathrm{odd}\}$ with ratio $(-1)^q$, $q=e_2|_A$. Level sets $\{q=0\}=\{|x|\equiv1(4)\}\ni e_1,e_2,e_3$ but not $e_1+e_2+e_3$; $\{q=1\}=\{|x|\equiv3(4)\}\ni e_1+e_2+e_3,e_1+e_2+e_4,e_1+e_3+e_4$ whose sum $e_1$ is not in it ($n_0\ge4$ needed for four coordinates). Neither level set is a flat, so $q$ is non-affine and neither $q$ nor $q+1$ is a product of two affine functions; by S0110(iii) (refereed) $\Sigma(V_2)=B$ (rigid) and $L_{V_2}/L_B\cong R/\varpi^2$, so $a_{\max}(V_2)=2$. Directly: $c_1s_1+c_2s_2$ is integral iff $c_1\pm c_2\in R$ (both level sets nonempty), so $L_{V_2}=R^2+R(\tfrac12,\tfrac12)$ in coordinates and $L_{V_2}/L_B\cong R/2R=R/\varpi^2$, generated by the class of $t_2$ itself. (iii) Induction on $m$ with S0123 (rigid $\otimes$ rigid is rigid, dimension multiplies) and S0124 ($a_{\max}$ adds; depth formula): the coefficient vector of $t_2^{\otimes(m-1)}$ in the unique basis has minimum valuation $-2(m-1)$ (all coefficients are $2^{-(m-1)}$), that of $t_2$ has $-2$, so $e^{\min}(V_2^{\otimes m},t_2^{\otimes m})=2m$, and $a_{\max}(V_2^{\otimes m})=2m=2\log_2M$. Consistency: $e^{\min}\le a_{\max}$ with equality here.

**Adversaries.** $n_0=3$ is correctly excluded: on 3 qubits $\{|x|\equiv1(4)\}=\{e_1,e_2,e_3\}$ is not a flat but $\{|x|\equiv3(4)\}=\{e_1+e_2+e_3\}$ is a point, so $q+1$ is a product of affine functions, an extra ray appears and $L_S=L_V$ ($a_{\max}=0$). The sieve tower square ($m=2$, $M=4$, $a_{\max}=4$) agrees with the machine-verified value in S0421. Rigid tower $V_1^{\otimes m}$ of S0105 has ratio $\log_2M$, as the card says it doubles.

**Computation.** `scripts/r28_04_product_rays.py`: $V_2$ on $n_0=4$ has exactly 2 rays among all 36720 four-qubit stabilizer states and $a_{\max}=2$ by my own Smith routine.

**Verdict: Correct.**

## S0122

**Statement.** $|\Sigma(\mathrm{span}(s,t))|=6$ if $k=0$ or ($k=1$, $\langle s,t\rangle\ne0$); $=3$ if $k=2$, $\langle s,t\rangle\ne0$; $=2$ otherwise, i.e. rigid iff $|\langle s,t\rangle|\le2^{-3/2}$ and $t\not\propto Ps$.

**Re-derivation.** Cliffords permute stabilizer rays and preserve $k$ and overlaps, so normalise $s=\delta_0$ ($S_s=\langle Z_1,\dots,Z_n\rangle$).

*Non-orthogonal.* $t=\tau\mathbf 1_{L}$ with $0\in L$, $\dim L=d$. A CNOT circuit (fixes $\delta_0$) moves $L$ to $\langle e_1,\dots,e_d\rangle$; the phase $i^{\lambda\cdot y+2q(y)}$ in the coordinates $y=x_{\le d}$ is removed by $S_i^{\lambda_i}$, $CZ_{ij}^{q_{ij}}$ (fix $\delta_0$). So $t=\mathbf 1_{\langle e_1..e_d\rangle}$, $S_t=\langle X_1..X_d,Z_{d+1}..Z_n\rangle$, common unsigned part $\langle Z_{d+1}..Z_n\rangle$, hence $k=d$ and $|\langle s,t\rangle|=2^{-d/2}$ normalised. Rays $u=c_1\delta_0+c_2\mathbf 1_L$, $c_1c_2\ne0$: values $c_1+c_2$ at $0$, $c_2$ on $L\setminus0$. If $c_1+c_2=0$ the support $L\setminus0$ ($2^d-1$ points) is a flat iff $d=1$ (then $u=\delta_{e_1}$). If $c_1+c_2\ne0$ the support is $L$ and $u/c_2$ is a Clifford phase equal to $1$ on $L\setminus0$ and $\zeta=1+c_1/c_2\in\mu_4\setminus\{1\}$ at $0$; normalising at $0$: a phase $i^{Q(y)}$, $Q(0)=0$, $Q\equiv c\ne0$ on $L\setminus0$. $d=1$: $c=\lambda_1$ free, three rays ($\zeta=-1,\pm i$); with $\delta_{e_1}$ this gives $6$. $d=2$: $\lambda_1=\lambda_2=c$ and $Q(e_1+e_2)=2c+2q_{12}=c$ forces $c=2q_{12}=2$: exactly one extra ray $\mathbf 1_L-2\delta_0=(-1)^{1+(1+y_1)(1+y_2)}\mathbf 1_L$, total $3$. $d\ge3$: $c=2$, all $q_{ij}=1$, but $Q(e_1+e_2+e_3)=3c+6\equiv0\ne2$: no extra ray, total $2$.

*Orthogonal.* $t=\tau\mathbf 1_{a+L}$, $a\notin L$, $\dim L=k'$. CNOTs send $L\to\langle e_1..e_{k'}\rangle$, $a\to e_{k'+1}$; diagonal gates on qubits $\le k'$ remove $\tau$. $S_t=\langle X_1..X_{k'},-Z_{k'+1},Z_{k'+2}..Z_n\rangle$, common unsigned part $\langle Z_{k'+1}..Z_n\rangle$: $k=k'$. A combination with both coefficients nonzero has support $\{0\}\sqcup(e_{k+1}+\langle e_1..e_k\rangle)$; for $k\ge1$ it contains $0,e_{k+1},e_{k+1}+e_1$ but not their sum $e_1$: not a flat, so $2$ rays. For $k=0$: $\mathrm{span}(\delta_0,\delta_{e_1})$, $6$ rays. $k=0$ means $S_t=\pm S_s$ elementwise, i.e. $t\propto Ps$ (same unsigned stabilizer group), and conversely.

*Iff clause.* Overlap $2^{-k/2}\le2^{-3/2}$ iff $k\ge3$ (non-orthogonal); orthogonal pairs are rigid iff $k\ge1$ iff not a Pauli pair. Matches.

**Adversaries / computation.** `scripts/r28_04_product_rays.py` recomputes the ray counts by exhaustive enumeration: $(\delta_{00},\delta_{01})$: 6; $(\mathbf 1_{x_1=0},\delta_{00})$: 6; $(\mathbf 1,\delta_{00})$ on 2 qubits: 3; $(\mathbf 1,\delta_{000})$ on 3 qubits: 2; $V_1$ (orthogonal, $k=1$): 2. All agree. The sieve pair of round 26 (orthogonal at $n_0=4$ with $k=2$) is rigid, as the card predicts.

**Verdict: Correct.**

## S0136

**Statement.** Rigid $V$, $W\subseteq B$: $V_W$ rigid with $\Sigma(V_W)=W$, $a_{\max}(V_W)\le a_{\max}(V)$; $B$ has no Pauli-related pair, no pair with $k\in\{1,2\}$ and nonzero overlap, and no $u\in\Sigma(V)$ with $Pu\in V$, $P\notin\pm S_u$.

**Re-derivation.** A stabilizer state $u\in V_W\subseteq V$ is proportional to some $s\in B$; $s\in V_W$ and independence of $B$ force $s\in W$. So $\Sigma(V_W)=W$, $|W|=\dim V_W$. Lattices: $L_S(V_W)=L_W$ and $L_S(V)=L_B$. The map $L_{V_W}/L_W\to L_V/L_B$ is injective: an element of $L_B\cap V_W$ has $B$-coefficients supported on $W$ (unique coefficients), so lies in $L_W$. A submodule of $\bigoplus R/\varpi^{a_i}$ is killed by $\varpi^{a_{\max}}$, so $a_{\max}(V_W)\le a_{\max}(V)$ (this is also S0101's last clause). Pairs: for $s\ne s'\in B$, $\mathrm{span}(s,s')$ is rigid by the first part, so by S0122 the pair is neither Pauli-related nor non-orthogonal with $k\in\{1,2\}$. Last clause: $Pu$ is a stabilizer state in $V$, hence $Pu\propto s'\in B$ with $s'\ne u$ (as $P\notin\pm S_u$), a Pauli-related pair in $B$, excluded.

**Verdict: Correct.** (`uses` should contain S0122 and S0101; checked below and added to History if missing.)

## S0136

## S0126

**Statement.** $\varpi^et=\sum_lg_ls_l$, $t\in R^{2^n}$, $g_l\in R$, pieces valued in $\mu_4\cup\{0\}$. If $s_j$ exclusively separates $x,x'$ then $v(g_j)\ge e-v(s_j(x)-s_j(x'))$, i.e. $\ge e-2$ (ratio $-1$), $\ge e-1$ (ratio $\pm i$), $\ge e$ (one value $0$).

**Re-derivation.** Evaluate at $x$ and $x'$ and subtract: $\varpi^e(t(x)-t(x'))=\sum_lg_l(s_l(x)-s_l(x'))=g_j(s_j(x)-s_j(x'))$ because every other piece takes equal values. The left side lies in $\varpi^eR$ (if it is $0$ then $g_j=0$ and the bound is vacuous). So $v(g_j)+v(s_j(x)-s_j(x'))\ge e$. Differences of two distinct elements of $\mu_4\cup\{0\}$: $\zeta-(-\zeta)=2\zeta$ has $v=2$; $\zeta-(\pm i\zeta)=\zeta(1\mp i)$ has $v=1$; $\zeta-0$ has $v=0$. The "in particular": a unit coefficient ($v(g_j)=0$) is incompatible with $0\ge e-2$ when $e\ge3$. Correct and elementary; the statement's hypotheses (integral $t$, integral $g$) are exactly what is used.

**Adversaries.** Deep chain of S0055: the unit pieces $P_L,Q_L$ share their support and the other pieces vanish on $Y_L$; $Q_L$ alone separates no pair because $P_L$ takes equal values wherever $Q_L$ does not... (on $x\in X_L$, $x'\in Y_L$: $P_L$ equal, $Q_L$ differs, but $P_{L-1}$ differs too: $P_{L-1}(x)\ne0=P_{L-1}(x')$). Consistent. Hadamard web ($\delta_0=2^{-d}\sum\chi$, $e=2d$): every character is a function of the others on $\mathbb F_2^d$ (they are all determined by $x$ and the characters span the dual), so no character exclusively separates; consistent.

**Verdict: Correct.**

## S0127

**Statement.** Single flat $A$, $s_l=i^{Q_l}\mathbf 1_A$. If $Q_j$ is not a function of $(Q_l)_{l\ne j}$ on $A$ then $v(g_j)\ge e-2$ in every relation $\varpi^et=\sum g_ls_l$ with $t$ integral; if this holds for all $j$, every integral $t$ has depth $\le2$ in the basis, and $a_{\max}(V)\le2$ when the basis is lattice-rigid.

**Re-derivation.** Non-functionality gives $x,x'\in A$ with $Q_l(x)=Q_l(x')$ for all $l\ne j$ and $Q_j(x)\ne Q_j(x')$: $s_j$ exclusively separates $x,x'$ with both values nonzero, so S0126 gives $v(g_j)\ge e-v(\cdot)\ge e-2$. For integral $t=\sum c_ls_l$ let $e=e(B,t)$; if $e>0$ then $g_l=\varpi^ec_l\in R$ with $\min_lv(g_l)=0$, and $0\ge e-2$. So $e(B,t)\le2$. If $L_B=L_S(V)$ then $e^{\min}(V,t)=e(B,t)$ (S0101), and $a_{\max}(V)=\max_{t\in L_V}e^{\min}(V,t)$ (the exponent of $\bigoplus R/\varpi^{a_i}$ is the largest order of an element) is $\le2$. Correct.

**Adversaries.** Sieve tower square $V_2^{\otimes2}$ in single-flat form (four phases $1,(-1)^{e_2(x)},(-1)^{e_2(y)},(-1)^{e_2(x)+e_2(y)}$ on $A\times A$): the fourth is a function of the second and third, so the hypothesis fails for $j=4$ (and for every $j$), and indeed $a_{\max}=4>2$. Mod-4 sieve span (S0242): $i^{j|x|}$, $j=0..3$: each is a function of $|x|\bmod4$, which is determined by $i^{|x|}$ alone, so hypothesis fails; consistent with $a_{\max}=2$ there. The lemma bites exactly where it should.

**Verdict: Correct.**

## S0128

**Statement (clauses).** Coherent independent $B$ with $|\mathcal A(B)|=|B|=M$: (a) $V=\rho\,\mathbb Q(i)^{\mathcal A}$, $L_V=\rho R^{\mathcal A}$; (b) $\Sigma(V)=\{\rho\mathbf 1_F:F$ a flat union of atoms, $\rho|_F$ Clifford$\}$; (c) every flat atom is a ray; (d) $V$ rigid iff the only such $F$ are the supports; (e) $a_{\max}(V)$ = largest elementary divisor exponent of the square $0/1$ incidence matrix atoms $\times$ pieces.

**Re-derivation.** (a) Each $s=\rho f_s$ with $f_s$ atom-constant, so $V\subseteq\rho\,\mathbb Q(i)^{\mathcal A}$, of dimension $M$; $B$ is independent with $M$ elements, so equality. $\rho$ is unimodular on $\bigcup A_s$, so $\rho f$ integral iff $f\in R^{\mathcal A}$. Correct. (c) An atom $a$ lies in some $A_s$ and $s|_a=\rho|_a f_s(a)$ with $f_s(a)\in\mu_4$, so $\rho|_a$ is the restriction of the Clifford phase $\tau_s$ to the sub-flat $a$ (if $a$ is a flat), hence Clifford, and $\rho\mathbf 1_a\in V$ is a stabilizer state. Intersections of flats are flats. Correct.

(b) is **false**. A stabilizer state $u\in V$ is $\rho f$ with $f$ atom-constant, $|f|$ constant on a flat $F$ and $0$ off $F$, values in $c\mu_4$: so $u=c\,\rho\phi\mathbf 1_F$ with $\phi$ a $\mu_4$-valued atom-constant function on $F$, and the condition is that $\rho\phi|_F$ be Clifford. The route's proof (Prop 4.4, "i.e. a multiple of $\rho\mathbf 1_F$") drops $\phi$. Counterexample: $B=\{\mathbf 1,(-1)^{x_1}\}$ on one qubit, coherent with $\rho=1$, atoms $\{0\},\{1\}$, $|\mathcal A|=|B|=2$. Then $\Sigma(V)$ is all six one-qubit rays, but $\{\rho\mathbf 1_F\}=\{\delta_0,\delta_1,\mathbf 1\}$ misses $(-1)^{x_1}$ (a basis element!) and $i^{\pm x_1}$. The same happens for any single-flat pair $\{\mathbf 1_A,(-1)^q\mathbf 1_A\}$: the formula returns $\{\mathbf 1_A\}$ (plus flat cells), omitting the basis element $(-1)^q\mathbf 1_A$. (d) rests on (b) and is unproved as stated (it happens to hold in these examples). (e) is **false** twice: the atom-value matrix $N_{a,s}=\bar\rho s|_a$ has entries in $\mu_4\cup\{0\}$, not $0/1$ (the example has $N=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$); and its largest elementary divisor is the exponent of $L_V/L_B$, which equals $a_{\max}(V)$ (the exponent of $L_V/L_S(V)$) only when $B$ is lattice-rigid. In the example $N$ has invariant factors $(1,2)$, exponent $2$, while $a_{\max}(V)=0$ ($\delta_0,\delta_1\in\Sigma(V)$, $L_S=L_V$).

**Impact.** S0129 uses only (a) and (c) (flat atoms $X_t$ are rays). S0544 (round 28 route 01) cites (a) and (c). S0135 (deprecated, superseded by S0420) used the Smith reformulation with a correctly $\mu_4$-valued $N$ and the lattice-rigid hypothesis, so the error did not propagate there.

**Verdict: Wrong** (statement at fault in (b), (d), (e); (a), (c) correct). Action: S0128 set to `deprecated`, `superseded_by: S0500` (corrected card: (a), (c), the correct description of $\Sigma(V)$ with the twist $\phi$, and $L_V/L_B\cong R^{\mathcal A}/NR^B$ with $a_{\max}(V)\le$ its exponent, equality under lattice-rigidity). Counterexample recorded in S0128 Evidence. S0129's `uses` repointed to S0500.

## S0129

**Statement (clauses).** Halving chain $P_0,Q_1,P_1,\dots,Q_L,P_L$ ($Q_t\subseteq P_t$, $X_t=P_{t-1}\cap P_t\subseteq Q_t$, three-term relation on $X_t$, two-term on $Q_t\setminus X_t$, $v(g_{P_{t-1}})=v(g_{P_t})+2=v(g_{Q_t})+2$): (i) phase ratios constant on $X_t$ and on $Q_t\setminus X_t$; (ii) coherent with $2L+1$ atoms; (iii) contains the rays $\rho\mathbf 1_{X_t}$, never rigid; (iv) supports and phases can be chosen so that every pair is rigid while the depth is still $2L$.

**Re-derivation.** (i) On $Q_t\setminus X_t$: $\bar\tau_{P_t}\tau_{Q_t}=-g_{P_t}/g_{Q_t}$, constant. On $X_t$, dividing by $g_{P_t}\tau_{P_t}$: $2u\alpha(x)+1+u'\beta(x)=0$ with units $u,u'$ ($g_{P_{t-1}}/g_{P_t}$ has valuation $2$, so equals $2u$), $\alpha=\bar\tau_{P_t}\tau_{P_{t-1}}$, $\beta=\bar\tau_{P_t}\tau_{Q_t}$. For $x,x'\in X_t$: $2u(\alpha(x)-\alpha(x'))=-u'(\beta(x)-\beta(x'))$; the left side is $0$ or has valuation $\ge3$, the right side has valuation $1$ or $2$ unless $\beta(x)=\beta(x')$. So $\beta$, then $\alpha$, is constant on $X_t$. Correct. (ii)-(iii) The card's hypotheses do not list the cover structure; it is implicit in "the mechanism of S0055": $P_0=H\sqcup X_1$, $P_t=Q_t\sqcup X_{t+1}$ ($t<L$), $P_L=Q_L$, no other overlaps. With it, the cells $H$, $X_t$, $Q_t\setminus X_t$ ($2L+1$ cells) each carry a constant ratio pattern, so they are the atoms; $\rho:=\tau_{P_t}$ on $Q_t$, $\tau_{P_0}$ on $H$ makes the family coherent. Then S0500(a),(c) (the surviving part of S0128): $V=\rho\,\mathbb Q(i)^{\mathcal A}$ and the flat atoms $X_t$ (intersections of flats) give rays $\rho\mathbf 1_{X_t}\notin\mathbb Q(i)B$, so $V$ has $\ge3L+1$ rays. Correct, given the cover structure (the corrected card states it explicitly).

(iv) is **false**. For depth $2L$ with integral target, $P_L$ has no private points: at a point covered only by $P_L$, $\varpi^et=g_{P_L}\tau_{P_L}$ gives $v(g_{P_L})\ge e$, and then all $v(g_s)\ge e$ by the valuation hypotheses, so $e=0$. Hence $P_L=Q_L$ as sets. The ratio $r=\bar\tau_{P_L}\tau_{Q_L}$ takes the constant value $\beta$ on $X_L$ and $\beta'$ on $Q_L\setminus X_L$ with $\beta\ne\beta'$ (else $Q_L\propto P_L$). So $\tau_{Q_L}-\beta'\tau_{P_L}=(\beta-\beta')\tau_{P_L}\mathbf 1_{X_L}$ lies in $\mathrm{span}(P_L,Q_L)$: the **top pair is never rigid** ($X_L$ is a flat). The route's overlap computation $|\langle P_t,Q_t\rangle|=2^{-3/2}$ assumes $\dim P_t=\dim Q_t+1$, valid for $t<L$ only; at $t=L$ the overlap is $|1/4\cdot\beta+3/4\cdot\beta'|=1/2$ for the codim-2 phase ($k=2$, three rays) and $0$ with a Pauli pair for S0055's codim-1 phase. All other pairs are rigid in the route's construction: $(P_t,Q_t)$, $t<L$: $2^{-3/2}$, $k=3$; $(P_{t-1},Q_t)$: $|X_t|/\sqrt{2|X_t|\cdot4|X_t|}=2^{-3/2}$; $(P_{t-1},P_t)$: $2^{-2}$; non-adjacent pairs are disjoint and the piece dimensions $\dim P_0+0,+1,+2,\dots$ are all distinct, so none is a Pauli pair. So the correct form of (iv) is "all pairs except $(P_L,Q_L)$ can be made rigid; $(P_L,Q_L)$ never is".

**Computation** (`scripts/r28_04_chain_atoms.py`, $L=1$, codim-2 phase, 4 qubits): $t=i\mathbf 1_H$ integral, $\mathbf 1_{X_1}\in V$; pair ray counts $(P_0,Q_1)$: 2, $(P_0,P_1)$: 2, top pair $(P_1,Q_1)$: 3; full span: 8 rays (S0500's description predicts exactly 8: $H$, $X_1$, four twists on $P_0$, two on $Q_1$; S0128's formula would predict 4).

**Verdict: Wrong** in (iv) (statement at fault), (i)-(iii) Correct with the cover structure made explicit. Action: `deprecated`, `superseded_by: S0501`.

## S0130

**Statement.** Three real phases $\mathbf 1_A,(-1)^{q_2}\mathbf 1_A,(-1)^{q_3}\mathbf 1_A$, cells $C_{\epsilon\eta}$. (1) All four cells nonempty: rigid iff the three pairs are rigid (iff no level set of $q_2,q_3,q_2+q_3$ is a flat); no fourth full-support ray ever. (2) A cell empty: exactly three cells, $V$ = cell-constant functions, rigid iff the only cell-constant stabilizer states are the three.

**Re-derivation.** A full ray $u=\sum c_js_j$ ($c_j\ne0$) is cell-constant with $v_{\epsilon\eta}=c_1+(-1)^\epsilon c_2+(-1)^\eta c_3$; inversely $2c_1=v_{00}+v_{11}=v_{01}+v_{10}$, $4c_2=v_{00}+v_{01}-v_{10}-v_{11}$, $4c_3=v_{00}-v_{01}+v_{10}-v_{11}$. (1a) Support $A$: the nonzero values of a stabilizer state have ratios in $\mu_4$, so $v=(r,r\beta,r\gamma,r\alpha)$ in the order $(00,01,10,11)$ with $1+\alpha=\beta+\gamma$ and $\alpha\ne-1$ ($c_1\ne0$). $\alpha=1$ forces $\beta=\gamma=1$ and $c_2=c_3=0$. $\alpha=i$ forces $\{\beta,\gamma\}=\{1,i\}$: $(\beta,\gamma)=(1,i)$ gives $4c_3=r-r+ir-ir=0$; $(i,1)$ gives $4c_2=0$. $\alpha=-i$ symmetric. No full-support full ray, with no hypothesis on the pairs: this is the "in particular". (1b) Support $F\subsetneq A$: two zero cells force some $c_j=0$ (the pairs $\{00,11\}$,$\{01,10\}$ kill $c_1$; $\{00,01\}$,$\{10,11\}$ kill $c_3$; $\{00,10\}$,$\{01,11\}$ kill $c_2$), so exactly one zero cell $C_{\epsilon\eta}$ and $F=A\setminus C_{\epsilon\eta}$ is a flat; a flat whose complement in $A$ is a flat is a hyperplane (sizes $2^d$ and $2^k-2^d$ both powers of two), so $C_{\epsilon\eta}=\{\ell=1\}$. Then $q_2+\epsilon$ vanishes on $\{\ell=1\}$; writing the multilinear polynomial as $(1+\ell)f(0,x')+\ell f(1,x')$ with $f(1,\cdot)=0$ gives $q_2+\epsilon=(1+\ell)g$, $\deg g\le1$ (else degree 3). So $q_2+\epsilon$ is affine or a product of two affine functions, and $\{q_2=\epsilon+1\}=\{\ell=0,g=1\}$ (or both level sets, if $g$ is constant) is a flat: the pair $(s_1,s_2)$ is not rigid (S0110(iii)). Hence pairwise rigid implies no full ray, i.e. rigid; the converse is S0136. The pair criterion "no level set is a flat" is S0110(iii) ($q$ non-affine, neither $q$ nor $q+1$ a product of two affine functions). (2) Two empty cells would make $q_3\in\{q_2,q_2+1\}$ or constant, contradicting independence; three independent cell-constant functions span the 3-dimensional space of cell-constant functions; the rest is the definition of rigidity.

**Computation.** `scripts/r28_04_chain_atoms.py`: for all 1953 independent triples $(1,q_2,q_3)$ of quadratic functions on $A=\mathbb F_2^3$ (630 with an empty cell), the predicate "$|\Sigma(V)|=3$" agrees with "all three pairs have 2 rays" in every four-cell case, and in every three-cell case the span equals the cell-constant functions. Zero mismatches.

**Verdict: Correct.**

## S0131, S0132 (conjectures)

Nothing to referee: `stated`/`claimed` conjecture cards. Checked well-posedness and consistency with the data: S0131 ($a_{\max}\le2\log_2M$ for rigid $V$) is sharp on the sieve tower (S0125) and holds at $M=2$ (S0110: $a_{\max}\le2$), $M=4$ (S0421: $A(4)=4$). S0132 ($a_{\max}\le C\log_2M$ in general) is now carded more sharply as S0426 ($C=2$) and is equivalent, via S0380/S0381, to the universal exchange law; its "equivalently" clause is the identity $a_{\max}(V)=\max_{t\in L_V}e^{\min}(V,t)$. Statuses left alone. Note: with S0501, the route's evidence item "pairwise rigid chains" for S0131 disappears (chains fail the pair test at the top pair), which if anything strengthens the conjecture's case.

## S0133

**Statement.** $V$ rigid, $W\subseteq B$, $P$ Hermitian Pauli with $PV_W=V_W$: then $P\in\pm S_s$ for all $s\in W$, $\Pi_{\pm P}V_W=\mathrm{span}W_\pm$, $\Pi_{\pm P}\sum_Wb_ss=\sum_{W_\pm}b_ss$; no (D)/(H)/(T) Pauli of S0201 leaves a sub-web invariant; S0203's projection exchange on a rigid rank-attaining span is the sub-sum exchange, coefficients unchanged, no depth increase.

**Re-derivation.** $V_W$ is rigid with $\Sigma(V_W)=W$ (S0136). $P$ is a Clifford unitary with $PV_W=V_W$, so it maps stabilizer states of $V_W$ to stabilizer states of $V_W$ bijectively: it permutes $W$ up to scalars. A non-trivial orbit $Ps\propto s'\ne s$ is a Pauli pair inside $W\subseteq B$, excluded by S0136. So $Ps=\lambda s$ with $\lambda=\pm1$ ($P$ Hermitian, $P^2=I$), i.e. $\lambda P\in S_s$. Then $\Pi_{\pm P}=\frac12(I\pm P)$ fixes the $s$ with $Ps=\pm s$ and kills the others, giving the two displayed formulas. S0201's types (D), (H), (T) are defined for $P\notin\pm S_s$, so none of them can be an invariant Pauli of a sub-web containing $s$. In S0203, $\Pi_{\pm P}w_W=\sum_{W_\pm}b_ss=t_{W_\pm}$: the induced decompositions are the sub-sums with the original coefficients (depth $\le e_W$, no $+2$), S0203 says they are rank-attaining, and the replacement step is exactly "replace $W_\pm$ by rank-attaining decompositions of $t_{W_\pm}$". Correct; `uses` (S0122, S0136, S0201, S0203) match the ingredients.

**Adversaries.** Sieve pair / sieve tower (rigid): the common Paulis act factorwise and fix each product ray up to sign, as the card predicts; the deep chain is not rigid, so the card does not apply to it (its halving Paulis do leave sub-webs invariant, consistent with S0208's different route).

**Verdict: Correct.**

## Verdict table

| card | verdict | action | one-line reason |
|---|---|---|---|
| S0123 | Correct | refereed | Schmidt argument re-derived; Pauli pair from $r\ge1$ gives $M+4$ rays; product ray counts re-enumerated on 4 qubits |
| S0124 | Correct | refereed | product property needs only one Pauli-pair-free factor; $L_{V\otimes V'}=L_V\otimes L_{V'}$ by saturation; Smith bases; depth formula; additivity verified on $V_1\otimes V_1$, $V_1\otimes W$, $W\otimes W$ |
| S0125 | Correct | refereed | level sets of $e_2$ on the odd hyperplane are non-flats for $n_0\ge4$ (S0110(iii)); tower by S0123/S0124; $n_0=4$ values recomputed |
| S0122 | Correct | refereed | normal forms re-derived; $d\ge3$ excluded by $Q(e_1+e_2+e_3)$; orthogonal case by the three-point test; counts 6/6/3/2/2 re-enumerated |
| S0136 | Correct | refereed | sub-span rays are the sub-basis; lattice injection; pair clauses from S0122 (added to `uses`) |
| S0126 | Correct | refereed | two-point difference of the web relation |
| S0127 | Correct | refereed | S0126 plus lattice-rigidity; bites exactly where it should on the tower square and the mod-4 sieve |
| S0128 | Wrong | deprecated, superseded by S0500 | $\Sigma(V)$ formula drops the atom-constant $\mu_4$ twist (misses basis elements); matrix is not $0/1$; Smith exponent only bounds $a_{\max}$ (one-qubit counterexample: exponent 2, $a_{\max}=0$) |
| S0129 | Wrong (last clause) | deprecated, superseded by S0501 | (i)-(iii) correct given the chain cover structure; "every pair can be made rigid" false: the top pair $(P_L,Q_L)$ always contains $\tau_{P_L}\mathbf 1_{X_L}$ (verified at $L=1$) |
| S0130 | Correct | refereed | cell-value algebra re-derived; hyperplane cell forces a non-rigid pair; exhaustive on $\mathbb F_2^3$ (1953 triples, 0 mismatches) |
| S0131 | conjecture | none | well-posed, consistent with S0110, S0125, S0421 |
| S0132 | conjecture | none | well-posed; sharper form is S0426 |
| S0133 | Correct | refereed | invariant Pauli permutes the unique basis, non-trivial orbit would be a Pauli pair; projections become sub-sums |

**New cards (block S0500-S0519):** S0500 (corrected atom count), S0501 (corrected chain proposition). **For the coordinator:** S0544 (round 28 route 01) has `uses: [S0100, S0128]` and will show tainted after the rebuild; it only needs S0500(a),(c), so repoint it to S0500. S0131's `related` still lists S0129 (harmless). Scripts: `scripts/r28_04_lib.py`, `scripts/r28_04_product_rays.py`, `scripts/r28_04_chain_atoms.py` (all run locally in under a minute).
