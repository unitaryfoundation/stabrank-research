# Referee N46

Round 36, batch N46. Cards: S0013, S0221, S3763, S3956, S3992, S4133, S4151. Pure reading; no script was run. Verdicts below were written before any referee file was opened.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0013 | Correct | yes | S0014 at $n=3$ with $\chi(T^{\otimes3})\le3$ (S0005) gives $9$. Glue identity and cat$_6$ expansion rechecked by hand on all weights. |
| S0221 | Minor | yes | Identity, sum bound, exponential equivalence follow from Thm 4.1 and Lemma 1.4. $c_T$, $c_{\mathrm{sym}}$ are undefined in the sealed text; with S0300 the sandwich holds in one line. |
| S3763 | Correct | yes | Solve S3762 for the sum, substitute $g_T^H=\mathbf 1_{\Lambda_k}$ from S2621(1). Right side lies in $\mu_4\cup\{0\}-\mu_4\subset\mathbb Z[i]\subset R$. |
| S3956 | Minor | yes | Every clause proved for $k\ge1$. The sealed text does not state $k\ge1$; the route uses it for disjoint cores. It arrives only through S3360 in S3950. |
| S3992 | Correct | yes | All four clauses rechecked from $e_i\in\mathrm{dir}$ characterisation of $C_0$. Both terms of $R_k^{\mathcal Q}$ are S2722(2), (3) minus exact slices $m=0,1$. |
| S4133 | Correct | yes | Clause 1 atom degree, RM distance, union bound; clause 2 needs only depth arguments, no $T_*\ge k$; density $\frac14$ by linear or quadric case; clause 3 threshold gives $2^{-3|T|-2}$. |
| S4151 | Minor | yes | Clauses 1, 2 hold on both branches. Clause 3 uses $e_j$ undefined in the sealed text and needs $c_{l_j}\ne0$ on 3-cells, as S4081 assumes. |

## 2. Clauses that stand

No card is Gap, Overclaimed, Wrong or Unverifiable, so nothing is listed. The Minor cards hold in full under the one-line readings in section 4.

## 3. `uses` corrections

| id | invoked, not listed | listed, never invoked |
|---|---|---|
| S0013 | none | none |
| S0221 | S0300 (defines $c_T$, $c_{\mathrm{sym}}$) | none. The pointer proves the transfer itself; S0302 stands in for the deprecated S0220 named in the Statement, so keep it. |
| S3763 | none | none |
| S3956 | S0047 ($h_E(k)$; the proof needs $h$ monotone, subadditive, and $D_k(\dim G)$ on a flat $G$) | S4151: not needed, and its $T_*\ge k$ is not available under the $T_*\ge0$ of S3950. S2840(3) and S4156(2) do the work. |
| S3992 | none | none |
| S4133 | none | none |
| S4151 | S0041 ($D_k$), cosmetic | none |

## 4. Notes

**S0013.** Sealed text is one inequality. Hand check, amplitudes by weight $0,2,4,6$: $\frac{-1+i}2E_6+\frac{-1-i}2K_6+2(\ket{0^6}-i\ket{1^6})$ gives $1,i,-1,-i$, which is $\omega^{|x|}$ on even weight. $K_6$ is $S^{\otimes6}E_6$, so all three terms are stabilizer. Glue: with $\mathrm{cat}_6=\ket0a+\ket1b$, $a=\sum_{|y|\text{ even}}\omega^{|y|}\ket y$, $b=\sum_{|y|\text{ odd}}\omega^{|y|+1}\ket y$, the bra $\bra{00}-i\bra{11}$ on $\ket T$ and the first qubit gives $a+(-i)\omega b=\sum_y\omega^{|y|}\ket y$, since $(-i)\omega\cdot\omega=1$. So S0014 holds at $n=3$, and $\chi(T^{\otimes3})\le3$ is S0005 (classical; `pair_recursion.py` finds a rank-3 form by search, not run here). Second proof, spot check only: in `T7_rank9_exact.json` indices 0 and 127 sum to $1$ and $\omega^7$ by hand over $\mathbb Z[\omega]$.

**S0221.** $T^{\otimes n}$ expansion is S0001. $\chi(T^{\otimes n})\le\sum_k\chi(D^n_k)$ is subadditivity. Pointer Theorem 4.1 re-read: adder counts ($n-c'$ FA, $\le c'-1$ HA), $m_A=14t_U<28n$, gadget of Lemma 2.1, ancilla removal Lemma 1.2, monotonicity Lemma 1.4; S0302 gives the same with $4n-4$. The iff: $\max_k\chi(D^n_k)\ge\chi(T^{\otimes n})/(n+1)$; conversely $\chi(T^{\otimes m})\ge\chi(T^{\otimes28\lfloor m/28\rfloor})$. "Layer" means $k=k(n)$. Repair: $c_T$, $c_{\mathrm{sym}}$ are not defined on the card, and the pointer takes $S(n)=\max_{\psi\in\mathrm{Sym}_n}\chi(\psi)$ from the private draft, while S0300 takes the spanning number. Both work: $T^{\otimes n}\in\mathrm{Sym}_n$ gives $c_T\le c_{\mathrm{sym}}$, and the union of layer decompositions spans $\mathrm{Sym}_n$, so $S(n)\le\sum_k\chi(D^n_k)\le(n+1)\chi(T^{\otimes28n})$, hence $c_{\mathrm{sym}}\le28c_T$.

**S3763.** S3762 reads $2\sum_j\hat q_{1j}c_{l_j}\zeta_{1j}^*=\eta_0-\overline{\tau_{l_1}(x)}g_T^H(x)$ on $F_*(T,a)$. On the cell, only pieces of $T$ are active, so $g_T^H=\mathbf 1_{\Lambda_k}$ (S2621(1)). $\tau_{l_1}$ is $\mu_4$-valued by S3760, so the value lies in $\mathbb Z[i]$ for any complex $c_l$.

**S3956.** For $x\in E$ outside one core, S2840(3) gives weight $\ge k+2$ for $y=u+x$, and $y\in F\subseteq A_T$. In both branches $\Omega=A_T\setminus\bigcup_{l'\in\mathcal E}A_{l'}$, so $y\in(\Omega\cap F)\setminus\Lambda_k$ or $y\in A_{l'}\cap F$. $A_{l'}\cap F$ avoids $E$, so it has codimension $\ge2$ in $F$ (S4156(2)). The last display: $h$ subadditive, translation invariant, monotone $D_k$. Repair: add $k\ge1$. At $k=0$ the text fails trivially: $n=1$, $\mathbf 1_{\Lambda_0}=\frac12\cdot1+\frac12(-1)^x$, $T_*=0$, $T=H$, all $x_s=0$, both cores $\{0\}$. The route has $k\ge1$, and S3950 brings it in only through S3360 ($1\le k\le n$), so I read this as a dropped word, not a counterexample.

**S3992.** Key fact: $i\in C_0(W)\iff e_i\in\mathrm{dir}(W)$, so $\mathrm{supp}(y)\subseteq C_0(W)$, $y\in W$ forces $0\in W$. (1), (2) follow from $\mathrm{dir}(W_T)=\bigcap\mathrm{dir}(W_l)$ and $m\in\{0,\dots,k\}$. (3): for $y=e_{i_*}+z\in\Lambda_k^{(1)}(W_T)$, $z\in\mathrm{dir}(W_T)$ gives $e_{i_*}\in W_T$; then split on $0\in W_l$. Equality at $|T^{(\ne0)}|=1$: non-free coordinates of $y$ for $W_T$ are the union over $l$. (4): $\Lambda_k^{(0)}(W_T)\subseteq\mathcal U_{\mathrm{cone}}$ with $T\subseteq K^{(0)}$; on $\Lambda_k^{(1)}$, a piece of $K^{(\ge2)}$ is excluded. Bound: S2722(1) gives the slices $m=0,1$ exactly, so S2722(2), (3) are bounds on $\sum_{m\ge2}$. First term rechecked: $\frac1m\le\frac12$ and Vandermonde with $n=s_0$. Second term: the identity $\sum_{j\le k-2}\binom{s}{j}\binom{d-s}{\le k-1-j}=\binom d{\le k-1}-\binom s{k-1}$ rechecked; the input S1640(b) taken from its card. Edge cases $W=\mathcal Q$ and $\dim W=0$ fine.

**S4133.** (1) Non-split $l'$: $\mathrm{Even}(C_v)\subseteq\mathrm{dir}(A_{l'})$ for all $v$, so $E_0$ is inside $A_{l'}$ or disjoint, and $x_0\notin A_{l'}$. Degree: $\mathbf 1_{g\ne0}$ is a Boolean function of $\rho$ quadrics and $r_\lambda$ affine forms. $|E_0\cap\Lambda_k|=1$ (S2761(2)); $|E\cap\Lambda_k|=\binom{s_v}{r_0}$ direct. (2) First bullet: S2240(2), whose proof is valuation only. Second: $e_1=e_2$, single atom and third-flat cover are valuation arguments that do not use $T_*\ge k$ (rederived: $R/\varpi^3$ has unit group $\mu_4$). Density: $\bar\tau_1\tau_2=\kappa i^{a}(-1)^{q_1+q_2+a\lambda_1}$ with $a=\lambda_1\oplus\lambda_2$; $a$ non-constant gives level set in a hyperplane, else a non-constant quadric, complement density $\ge\frac14$. Split: S2760(2) on $C$. (3) $1+|L|2^{T_*}\le2^{T_*}(|L|+1)$ gives error $\le2^{-3|T|-2}$, sum $\ge3\cdot2^{-3|T|-2}$, then average. Tested on N09's $n=6$ decomposition: $E\cap\{x_1=0\}$ has codimension 1, $\frac12\ge\frac1{16}$. N09 section 4, read after the verdict, agrees.

**S4151.** Case 1 includes $x=x_1$ since $k\ge1$; delete coordinate $i$, S4090(1), $h_{E_T}(k)\le|E_T|$. Case 2 as for S3956, with $\Omega=A_T\setminus\bigcup_{\mathcal E}A_{l'}$ on both branches. Clause 2: $\Omega\subseteq\Lambda_k$ gives $F\setminus\Lambda_k\subseteq F\setminus\Omega$; the size bound is S2841(3) as sealed, hypothesis restored. S2841 introduces $Y_{\mathrm{sf}}$ inside that size clause, but the set makes sense for every $E$. Clause 3: S2241(3) in-layer and outside point give $v_\varpi\in\{-1,-2\}$; S4081(2), (3) rederived with $1-\bar\zeta_{12}\omega_{12}$ and $c_{l_3}$ (bracket valuation $\le4$ at $\delta=2$, $\le3$ at $\delta=1$, so $e_3\le2$). Repair: read $e_j:=-v_\varpi(c_{l_j})$, $c_{l_j}\ne0$, as in S4081. Without $c\ne0$: $n=2$, $k=1$, $T_*=1$, $\frac12\cdot1-\frac12(-1)^{x_1+x_2}+0\cdot1$ on $\mathbb F_2^2$, $T=H$, $e_3=-\infty$; the cell meets both sides. Since $e_3$ is not defined for $c=0$ and the cited card excludes it, not a counterexample. N12 section on S2844, read after the verdict, agrees.

## 5. Flags outside the batch

- S0013 Evidence names `n7/verify_exact.py` and `n7/T7_rank9_recursion.npy`; neither is in the repository. The npy is regenerated by `pair_recursion.py`; the exact checker for the search proof is gone, and the card needs only the recursion.
- S0221 Statement cites S0220, deprecated; true via S0302 and monotonicity, sealed text cannot change. S0304 now gives $4c_T$.
- S0221's pointer defines $c_{\mathrm{sym}}$ by $\max\chi$ on $\mathrm{Sym}_n$, S0300 by the spanning number; users should cite S0300.
- S3950 fixes $T_*\ge0$ while citing S2240, which states $T_*\ge k$. Cards built on S3950 and on S2240 should check which they need.
- S2841 defines $Y_{\mathrm{sf}}(E)$ only inside the clause with $|E|\ge f(k,3)+1$, though S4151 uses it for every $E$.
- S3956 and S2240-based cards: $k\ge1$ is unstated in S3950, S2240 and S0041, and is used by anything that needs a non-zero $x$ in $\Lambda_k$.
