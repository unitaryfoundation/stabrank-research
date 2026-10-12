# Round 30 route 21: referee of route 15 (S1726 multiplicity form)

Status: DONE (2026-10-10). Proved/computed cards S1900-S1905, S1909 refereed Correct (S1905 after a Description fix); S1906-S1908 well posed, stay stated (Description fixes in S1906, S1907, S1908). No Statement changed. No ledger edits, no git.

## 0. Reading list
- brief (Harness, Wave 2 row 15), route file 15 in full, cards-15 S1900..S1909, scripts `r30_15_zi.py`, `_fam.py`, `_chain.py`, `_diag.py`, logs `r30_15_*.log`; ledger S1726, S1722, S1723, S0442, S0100, S0424, S0420, S0710, S0821, S0822, S0823, S0828, S0991, S1100; route 16's S1920.
- Own script: `scripts/r30_21_cell.py` (independent lattice arithmetic).

## 1. S1900 multiplicity-2 lemma (compare S0442(5), S1920)

Own proof. Normalisation of [[S0100]]: $s_l=\tau_l\mathbf 1_{A_l}$ with unit entries, so every ratio $\omega=\tau_{l'}/\tau_l$ is a unit and $\omega(x)/\omega(y)\in\mu_4$. Let $t=\sum c_ls_l\in L_V$.
- Private point $x$ of $A_l$: $t(x)=c_l\tau_l(x)$, so $c_l\in R$.
- Cell $C=A_l\cap A_{l'}$ (multiplicity $\le2$: no third piece on $C$): $c_l+c_{l'}\omega\in R$ on $C$. If $\omega(x)\ne\omega(y)$, subtracting gives $c_{l'}\omega(y)(\zeta-1)\in R$, $\zeta\in\mu_4\setminus1$, $v(\zeta-1)\in\{1,2\}$, so $v(c_{l'})\ge-2$ and then $v(c_l)\ge-2$.
- $G_-=\{l:v(c_l)<-2\}$: no private points, all cells constant-ratio, and $c_l+c_{l'}\omega_C\in R$ with $v(c_l)<-2$ forces $v(c_{l'})=v(c_l)$. Every point of $A_l$ lies in exactly one cell, so $G_-$ is closed under meeting. For a component $H$, along a spanning tree $c_{l'}\equiv-c_l\omega_C^{-1}$ mod $R$; writing $\tau_l=\kappa_l\cdot(\mu_4\text{-valued})$ one gets $c_l\equiv c_{l_0}u_l$ with $u_l=(\kappa_{l_0}/\kappa_l)\eta_l$, $\eta_l\in\mu_4$. On every edge (tree or not) $c_{l_0}(u_l+u_{l'}\omega_C)\in R$ and $u_l+u_{l'}\omega_C=(\kappa_{l_0}/\kappa_l)(\eta_l+\eta_{l'}\zeta_C)$ is $0$ or of valuation $1$ or $2$. Since $v(c_{l_0})<-2$ it is $0$; then $\sum_Hu_ls_l$ vanishes at every point (each point of $\bigcup_HA_l$ lies in one cell, both ends in $H$), a dependency. So $G_-=\emptyset$, $v(c_l)\ge-2$ for all $l$, $\varpi^2L_V\subseteq L_B\subseteq L_S(V)$, $a_{\max}(V)\le2$. **Correct.**

Reduction to [[S0442]](5) (route's first proof) also checks: $W=\{v(c_l)<0\}$ is independent, of multiplicity $\le2$, with integral sum $t-\sum_{l\notin W}c_ls_l$. The direct proof does not need S0442 (unrefereed). **Agreement with S1920** (route 16, refereed by route 20): S1920 is the same argument in local form (deep pieces only, closed exact 2-covers), with $\mu_4$ representatives mod $\varpi^3$; S1900 is the special case "whole basis of multiplicity $\le2$". No conflict; S1900 should cite S1920 in `related`. Both independently re-prove S0442(5): worth a History line on S0442.

Frontmatter: `uses: [S0100, S0442]` fine (S0442 used in the first proof). Statement precise: "stabilizer basis" already means unit-entry states of $\Sigma(V)$ (S0100), on which the bound depends. Verdict: **Correct** (S1920 added to `related`).

## 2. S1901 saturation / tensor argument

The step that usually fails is $L_S(\otimes V'_i)$ versus $\otimes L_S(V'_i)$. Only the inclusion $L_S(V'_1)\otimes_RL_S(V'_2)\subseteq L_S(V'_1\otimes V'_2)$ is used: $s_1\otimes s_2$ is a unit-entry stabilizer state in $V'_1\otimes V'_2$, and two unit-entry representatives of a ray differ by a unit, so $s_1\otimes s_2\in L_S(V'_1\otimes V'_2)$. The reverse inclusion can fail and is not needed (a larger $L_S$ only helps). The lattice identity: $L_i=V_i\cap R^{N_i}$ is saturated, $R^{N_i}/L_i$ is torsion-free finitely generated over the PID $R$, hence free, so $R^{N_i}=L_i\oplus P_i$; $R^{N_1N_2}=(L_1\otimes L_2)\oplus(L_1\otimes P_2)\oplus(P_1\otimes L_2)\oplus(P_1\otimes P_2)$; $V_1\otimes V_2=K(L_1\otimes L_2)$ and the $K$-span of the last three summands is a complement of it in $K^{N_1N_2}$, so an element of $R^{N_1N_2}\cap(V_1\otimes V_2)$ has zero components there. Induction on $j$. Exponents: $\varpi^{e_1+e_2}(x_1\otimes x_2)=(\varpi^{e_1}x_1)\otimes(\varpi^{e_2}x_2)$, and elementary tensors span $L_1\otimes L_2$. Multiplicity of a product basis: $\#\{\text{product states through }(x_i)\}=\prod_i|T_i(x_i)|$, max $=\prod\mu_{B_i}$. Also $L_{\otimes B_i}=\otimes L_{B_i}$ (used in S1904). **Correct.** Frontmatter fine (S0710 for $r$, S0821(iv) cited; the needed fact is really the tensor product of stabilizer states).

## 3. S1902, S1903 bookkeeping; Props 3.2, 3.4 and 4.1 arithmetic

**S1902 (own derivation).** For $t\in L_V$, $t$ is constant on atoms $a(T,\zeta)$ with value in $R$ (no independence needed). Inclusion-exclusion over $T\subseteq T'\subseteq T(x)$ gives $\mathbf 1_{a(T,\zeta)}=\sum_{T'\supseteq T}(-1)^{|T'\setminus T|}\mathbf 1_{A_{T'}\cap\{\tau_l=\zeta_l,l\in T\}}$. With $\tau_l=\kappa_li^{\lambda_l}(-1)^{q_l}$, $\lambda_l\in\{0,1\}$ affine, $\zeta_l/\kappa_l=i^{a_l}(-1)^{b_l}$: $i^{\lambda+2q}=i^{a+2b}$ forces $\lambda=a$, then $q=b$. So the set is $F\cap\bigcap_T\{q_l=b_l\}$, $F$ a flat, and $2^{|T|}\mathbf 1_{F\cap\{q=b\}}=\sum_{S\subseteq T}\pm(-1)^{\sum_Sq_l}\mathbf 1_F$, real stabilizer states. $2^{|T|}=$ unit $\cdot\varpi^{2|T|}$, $|T|\le\mu$. States depend on $(T',T,a,S)$: $4^{|T|}$ per pair, $\sum_{\emptyset\ne T\subseteq T'}4^{|T|}=5^{|T'|}-1$, total $<5^\mu N\le(5(M+1))^\mu$. Atom indicators lie in $V''$, so $V\subseteq V''$. **Correct.**

**S1903.** Per factor: $\mu_i=1$: every point private, $L_{V_i}=L_{B_i}$; $\mu_i=2$: S1900; $\mu_i\ge3$: S1902. Then S1901. $e(\mu)/\log_2\mu$: $=2$ at $\mu=2$; $2\mu/\log_2\mu$ increasing for $\mu\ge3$ ($x/\ln x$ increasing for $x>e$), $=3.79$ at $3$; so $\max_{2\le\mu\le\mu_0}=c(\mu_0)$ as defined, and $\sum_i\log_2\mu_i=\log_2\mu_B$. Dimension: $M_i\ge\mu_i\ge3$ and $5(M+1)\le M^{\log_320}$ for $M\ge3$ (equality at $3$, then the right side grows faster), $\log_320<2.73$; so each factor $\le M_i^{3\mu_0}$, product $\le M^{3\mu_0}$. $\mu_B\le\prod M_i=M$, so S0828 on the class with $C=3\mu_0$. Exponent-$0$ clause: S1722 on block $i$ gives $\le(4\lfloor n_i/2\rfloor+5)^{\mu_i}(M_i+1)^{\mu_i}\le(7nM_i)^{\mu_i}\le(nM_i)^{3\mu_i}$ using the total $n\ge2$ (S1723(a) itself needs $n_i\ge2$; using $n$ avoids that); the number $j'$ of factors with $\mu_i\ge2$ is $\le\log_2\mu_B$, and $(n^{j'}M)^{3\mu_0}\le(nM)^{3\mu_0\max(1,j')}$. **Correct.** The caveat ($\mu_B$ versus $\mu(V)$) is stated honestly.

**Prop 3.2 (S0991 implication, route item 4; appears only in S1904's Description).** $t=\bigotimes\mathbf 1_{\{q_j=1\}}\in L_V$; $\chi_R(\varpi t)\ge\frac12\rho_2(t\bmod\varpi)$ (S0821(iii)), $=\frac12\prod\rho_2(\mathbf 1_{Q_j})$ under S0991, $\ge\frac12r^m$ (S0822); $\chi_R(\varpi t)\le\dim V'$ (S0101). $r=2^m$: $nM=m2^{2m+1}$, $C\ge(m^2-1)/(2m+1+\log_2m)$. **Correct.** Not carded as a reduction (its conclusion is not a ledger statement); fine in a Description.

**Prop 3.4.** Under G: $(c2^m)^{m-\lfloor e/2\rfloor}\le(m2^{2m+1})^C$, so $m-e/2\le C(2m+1+\log_2m)/(m+\log_2c)=2C+O(\log m/m)$, $e\ge2m-4C-o(1)$. S1726 provides $e=\lceil C_0(m+1)\rceil\le C_0(m+1)+1$ (and only $\mu(V)\le M=2^m$ is needed, not $\mu(V)=M$), contradiction for $C_0<2$, $m$ large. S0828 normalisation: $\log_2(2nM)=2m+2+\log_2m$, forces $C_0\ge1$. **Correct.**

**Prop 4.1.** (i) A spanning family of multiplicity $\mu_B$ contains a basis of multiplicity $\le\mu_B$, so $\mu(\mathrm{span}B)\le\mu_B$; $\log_2(n2^{am})=(1+a)m+O(\log m)$; G gives $e\ge2m-2C(1+a)-o(1)$; with $e\le C_0\log_2(2\mu_B)+1$ the displayed bound follows. (ii) as stated, for a sequence $m\to\infty$. **Correct.** One slip in the unconditional remark (route file after 4.1, and S1907): $m^2\le\mu\log_2((2n+5)(K+1))=\mu((1+a)m+O(\log m))$ gives $\mu\ge(1-o(1))m/(1+a)$, i.e. $m/(1+a)-O(\log m)$, not $m/(1+a)-o(1)$. Fixed in S1907.

## 4. S1904, S1905

**S1904.** $V_j=\mathrm{span}(\mathbf 1_{E_j},(-1)^{q_j}\mathbf 1_{E_j})$ is $2$-dimensional for any non-constant $q_j$ (affine allowed), basis multiplicity $2$, so S1900 gives $\varpi^2L_{V_j}\subseteq L_{B_j}$; S1901 with $L_{\otimes B_j}=\otimes L_{B_j}$ gives $\varpi^{2m}L_V\subseteq L_B$. Curve: S0823 on $j\le i$ (exponent $0$, $\dim\le\lfloor\dim E_j/2\rfloor+4$), $V'_j=V_j$ (exponent $2$, dim $2$) on $j>i$, then S1901. Own check: `uv run --with numpy python scripts/r30_21_cell.py tower 2` gives $e_B=4$, $\log_\varpi[L_V:L_B]=8$ ($R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$, as in S0420's Evidence); route's `r30_15_fam.py tower 2` re-run: $4$. The Description's "S1726 holds on towers with $C=1,C_0=2$" needs $\mu(V)=M$, which is route 14's slice argument (half-rank $\ge2$, recorded in S1726's History) and is so qualified. **Correct.**

**S1905.** (i) $\psi$ is integral, kills $s_l$ ($l\ne l_0$) by hypothesis, $\psi(s_{l_0})=2^k|\kappa_{l_0}|^2$, a unit times $\varpi^{2k}$ (repeated points harmless); so $v(c_{l_0})\ge-2k$. (ii) $\tau_{l_0}/\tau_{l_0}=1$ and $\Phi(A_T^\circ)=\mathbb F_2^r$ force $\sigma_{l_0}=0$, $\gamma_{l_0}=1$; random $L$ with $2^k\ge|T|$ kills no $\sigma_l\ne0$ with positive probability; $|T|\le\mu$ since $A_T\ne\emptyset$; points $x_y\in A_T^\circ$ with $\Phi(x_y)=L^{\mathsf T}y$ exist by surjectivity on the exact region; pieces outside $T$ vanish there; character sums vanish. $k=\lceil\log_2\mu\rceil$ uniformly. **Correct.** Comparison with S0424: S0424 is the case $T=[M]$, $A_T^\circ=A$ (one flat, all pieces); S1905 is its local form and adds only the exact-region bookkeeping; no conflict. Fix (Description only): "S1726 holds with $V'=V$, $C_0=2$" needs the hypothesis for a basis attaining $\mu(V)$ (S1726 measures the least multiplicity); added. Verdict: **Correct after fix** (Description).

## 5. S1906, S1907, S1908 (well-posedness)

**S1906 (Conjecture G).** Well-posed: $c$ universal, $\chi_R$ from S0820, $0\le e\le2m$. $e\le1$ from S0991 with $c=\frac12$: $e=0$: $\chi_R\ge\rho_2\ge r^m$; $e=1$: $\ge\frac12r^m\ge(r/2)^m$. Consistent with product splittings (per factor: ladder $\le r+1$ at $e_j\le1$, S0822's $\ge r/2$ at $e_j=1$, $2$ at $e_j\ge2$) and with the tower at $e=2m$. I found no construction violating it, and none of its content is known beyond $e\le1$ (and even that is conditional on S0991); for $m=2$, $e=2$ it asks whether $2\cdot\mathbf 1_{Q_1\times Q_2}=2q_1q_2$ needs $\Omega(r)$ states, which the mod-$\varpi^3$ shadow cannot see (S0821 Description). Consequences (a), (b) re-derived (Section 3; atom paragraph: $\sum c_ls_l$ integral iff $2c_j\in R$ and $c_0+\sum c_j\in R$, so $L_V=L_B+\sum_jR\mathbf 1_{\{q_j=1\}}$, $\dim V'\le(m+1)+m(r+1)$; the atoms $\bigotimes\mathbf 1_{\{q_j=b_j\}}$ need $e\ge2m-O(C)$ under G when $r\ge m$). (c) "S1726 is equivalent on tower vectors to S1907" overstates: (i) of Prop 4.1 is one direction; the converse (a yes to S1907 gives the vector form at $t_m$ with $V'=V+$ the tower span) holds only with $C_0\ge2/c_a$, depending on $a$. Description reworded. **Well posed; stays stated.**

**S1907 (Question).** Well-posed: $\mu_*(t_m,2^{am})\le2^m$ (the tower basis, $a\ge1$), so the minimum exists. Product-family remark checked (a pure tensor in $\otimes W_j$ has every factor in $W_j$; a flat on which a half-rank-$r$ form is constant has dimension $\le r$; $|Q_j|=2^{2r-1}-2^{r-1}$). Unconditional remark sharpened: $\mu_*\ge2$ for large $m$ (a multiplicity-$1$ family is a disjoint cover of $\prod Q_j$ by flats, each of dimension $\le rm$, so it needs $\ge(2^{r-1}-\frac12)^m>2^{am}$ states). Slip $-o(1)$ fixed (Section 3). **Well posed; stays stated.**

**S1908 (Conjecture, cell closure).** Well-posed: each $\tau_l\mathbf 1_{A_T}$ is a stabilizer state ($A_T$ a flat), $T=\{l\}$ gives $V\subseteq V^{\rm cell}$. Adversarial remarks added to its Description: (1) on single-flat families cells add nothing, so S1908 contains the open single-flat log law $a_{\max}\le2\lceil\log_2M\rceil$ (cf. S0131; S0424 proves it under full image; S0425, S1100 data agree); (2) under tensor powers the sharp constant $2$ is fragile: one factor with $r(V,V^{\rm cell})>2\log_2\mu_B$ would, by S1901 (exponents of $\otimes L_V/\otimes L_{B'}$ add on Smith bases), break the sharp form unless new non-product stabilizer states intervene; only $C_0=2$ per factor is consistent with the towers. No counterexample found; all data agree ($\mu\le2$ is S1900). **Well posed; stays stated.**

## 6. S1909 computation, own recomputation

Code read: `r30_15_zi.py` (Smith form mod $2^{1400}$, column echelon over the DVR, forced back-substitution), `r30_15_chain.py` (cells = restrictions $\tau_l\mathbf 1_{A_T}$, $l\in T$, all $T$ with $|T|\le\mu$ and pairwise only), `r30_15_fam.py` (random families; half-sum closure of S1902), `r30_15_diag.py`. The quantity is $e(B')=\min\{e:\varpi^eL_V\subseteq L_{B'}\}$ with $L_V=L_{\mathrm{span}B}$, and $L_{B'}\subseteq L_S(\mathrm{span}B')$, so it is an upper bound for $r(V,\mathrm{span}B')$. **The Statement says so explicitly** (and calls $e(B')$ an upper bound). Good.

Own code `scripts/r30_21_cell.py` (independent arithmetic): atom coordinates; $L_V$ by my own $\varpi$-saturation of the basis (repeatedly divide a mod-$\varpi$ kernel combination by $\varpi$, exact $\mathbb Z[i]$); inclusion $\varpi^eL_V\subseteq L_G$ tested by equal index sums of `r26_04_amax.smith_exponents` (route 14's / round 26's tool, not route 15's `zi.py`); instances from route 03's builder with route 15's seeds.

| run | $K$ atoms | $M$ | $\mu$ | $N$ | $\log_\varpi[L_V:L_B]$ | $e_B$ | $e$ pairwise cells | $e$ all cells |
|---|---|---|---|---|---|---|---|---|
| `chain 2 1 1` ($n=7$) | 11 | 10 | 3 | 27 | 6 | 6 | 2 | 2 |
| `chain 2 11 0` (random translates) | 11 | 10 | 3 | 27 | 6 | 6 | 2 | 2 |
| `chain 3 5 1` ($n=8$) | 15 | 14 | 3 | 39 | 8 | 8 | 2 | 2 |
| `chain 4 3 1` ($n=10$, new) | 19 | 18 | 3 | 51 | 10 | 10 | 2 | 2 |
| `tower 1` | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| `tower 2` | 4 | 4 | 4 | 15 | 8 | 4 | 4 | 4 |

(command form `uv run --with numpy python scripts/r30_21_cell.py ARGS`.) Every route-15 value is reproduced ($M,\mu,N,e_B,e_{\rm cell}$, both cell variants), and $e=0,1$ fail, so the cell exponent is exactly $2$; $L=4$ extends (a). $L_V/L_B$ is cyclic $R/\varpi^{2(L+1)}$ here. Route 15's own scripts re-run: `r30_15_fam.py rand 4 6 3 5 1`, `rand 5 8 4 6 2`, `rand 5 10 6 4 7` (15 families, realised $\mu=3,4,6$, all $e_B,e_{\rm cell},e_{\rm half}\le2$), `tower 2` ($4$), `r30_15_diag.py 2 1` (residual $2$ only on the four size-$2$ top atoms, which are flats but not cells; $N_0$ non-flat with exponent $0$), all identical to the route file; the $20$-family log (`logs/r30_15_fam.log`, realised $\mu=4$, $M=10$) was read, its command line is not recorded (Evidence says $n=6$; I could not confirm the arguments). Count $5+6+4+20=35$ matches. Frontmatter: `kind: computation`, `uses` fine (S1902 for $B''$). Verdict: **Correct** (minor: Evidence should record the $n=6$ command; noted in History).

## 7. Item-4 implications (S0991)

Route item 4's "under S0991, exponent $\le1$ on towers forces $C\ge(\frac12-o(1))\log_2\mu$" is Prop 3.2, re-derived in Section 3. It appears only in S1904's Description (labelled conditional) and in S1906's Description ($e\le1$ case of G from S0991); no card claims it as proved unconditionally, and no reduction card is proposed for it. That is correct usage: its conclusion is not a ledger statement. The "$\mu_*\ge m/(1+a)$ under S0991" remark (S1907 Description) had the $o(1)$ slip, now fixed.

## 8. Verdict table

| card | kind | verdict | change |
|---|---|---|---|
| S1900 | lemma | Correct | `related` + S1920; refereed |
| S1901 | lemma | Correct | refereed |
| S1902 | proposition | Correct | refereed |
| S1903 | theorem | Correct | refereed |
| S1904 | proposition | Correct | refereed |
| S1905 | lemma | Correct after fix (Description) | basis attaining $\mu(V)$; refereed |
| S1906 | conjecture | well posed | Description (c) reworded; stays stated |
| S1907 | question | well posed | $o(1)$ slip, $\mu_*\ge2$ note; stays stated |
| S1908 | conjecture | well posed | single-flat and tensor-power remarks; stays stated |
| S1909 | computation | Correct | own recomputation + $L=4$ in Evidence; refereed |

No Statement was changed.

## 9. Hand-back

**Status: DONE.** Referee of route 15 (S1726, multiplicity form). Cards edited in `cards-15/` only (History, `referees`, `status`, Description fixes); no Statement changed; no ledger edits.

1. **S1900 Correct.** Direct proof re-derived (two-valued cells give $v\ge-2$; constant-ratio components with $v<-2$ give a dependency via $\mu_4$-sums). Agrees with route 16's refereed S1920 (S1900 = its whole-basis case); both re-prove S0442(5) without S0442. `related` + S1920.
2. **S1901 Correct.** Saturated $\Rightarrow$ direct summand over the PID; only $L_S(V'_1)\otimes L_S(V'_2)\subseteq L_S(V'_1\otimes V'_2)$ is used (the direction that holds); the failing reverse inclusion is never needed.
3. **S1902 Correct.** Half-sum identity, $\lambda=a$ then $q=b$, count $5^{|T'|}-1$ re-derived; $n$-free.
4. **S1903 Correct.** $c(\mu_0)$ bookkeeping, $5(M+1)\le M^{\log_320}$, $\mu_B\le M$, and the exponent-$0$ clause (S1722 with the total $n$; $j'\le\log_2\mu_B$).
5. **S1904 Correct.** Own check: two sieve pairs exponent $4$, $L_V/L_B\cong R/\varpi^2\oplus R/\varpi^2\oplus R/\varpi^4$.
6. **S1905 Correct after fix** (Description only): the "S1726 with $V'=V$" reading needs a basis attaining $\mu(V)$. The lemma is S0424 localised to exact regions.
7. **Props 3.2, 3.4, 4.1 arithmetic correct.** One slip: the S0991-conditional bound is $\mu_*\ge(1-o(1))m/(1+a)$, not $m/(1+a)-o(1)$. Fixed in S1907. Route item 4 (S0991 $\Rightarrow$ towers need $C\ge(\frac12-o(1))\log_2\mu$) appears only in Descriptions, correctly labelled conditional.
8. **S1906, S1907, S1908 are well posed and stay stated.**
   - S1906 (c): "equivalent to S1907" reworded. The converse holds only with constants depending on $a$.
   - S1907: added the unconditional $\mu_*\ge2$.
   - S1908 scope remarks. It contains the open single-flat log law (cells add nothing on one flat). Its sharp constant $2$ is fragile under tensor powers.
9. **S1909 Correct.**
   - The Statement presents $e(B')$ as an upper bound ($L_{B'}$, not $L_S$).
   - Recomputed with my own code (own $\varpi$-saturation; index test via `r26_04_amax.smith_exponents`) for $L=2$ (two translate types) and $L=3$: identical, cell exponent exactly $2$.
   - New: $L=4$ gives $e(B)=10$, cell exponent $2$.
   - Route scripts re-run with identical output.
   - The $n=6$ fam log has no recorded command.
10. **For existing ledger cards (coordinator):**
    - S0442 History: item (5) independently re-proved and refereed in two forms, S1920 (local) and S1900 (basis).
    - S1726 History: route 15 proved the law on towers ($C=1$, $C_0=2$, S1904), on products of bounded-multiplicity factors in terms of $\mu_B$ (S1903), and under full local images (S1905). Under the conjecture S1906, $C_0\ge2$ is forced; the sharp test is S1907.
