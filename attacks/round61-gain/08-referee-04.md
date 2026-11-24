# Round 61, referee 08: line 04 (constructions)

Status: DONE (2026-11-23). Every PROVED claim of line 04 re-derived by hand. Verdicts: S40020 Correct (duplicate of S39907(a); keep S39907); S40021 Correct (mostly a duplicate of S39906(a), S39907(b,c)); S40022 Correct with fixes (true, not sharp, uncited prior art S4525/S4497; sharp form S40190); S40023 Correct; S40024 Correct; S40025 restatement Correct, Description needs fixes (TSB$_c$ as stated is false; four, not two, gadget phases are degenerate). The finite hand calculation is done: the S4532 gadget is **not** cheap under $\sum_iX_i$ ($18\le\mathrm{TS}\le22$ against $\mathrm{fs}(W_6)\le8$), and its tensor powers lose linearly, $\mathrm{TS}(V_t)\ge7^t(m/14-1)$. The SKETCH "tensor powers fail TS$_{o(1)}$" is now PROVED for every product of fixed blocks (S40191). Three new cards in `cards-08/`, ids S40190-S40192. No line-04 file and nothing in `ledger/` edited; no code.

## 0 Inputs read

`00-brief.md`; `04-constructions.md` in full; all six cards in `cards-04/`; `01-formulation-small-cases.md` (§1.3, §1.4, §1.5, Hand-back) and `cards-01/S39907-...md`; `06-referee-02.md` in full and `cards-06/S40130-...md`; ledger cards S4484, S4497, S4525, S4532 in full; INDEX rows S4463-S4543 (titles of S4481, S4483, S4485, S4487, S4520, S4522-S4527, S4542); `ledger/TEMPLATE.md`. Facts used without proof: $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$ (S4485, S4522), $Q(5)\ge5$ (S4523), $Q(6)\le7$ (S4532), $\chi(W_n)=\lceil n/2\rceil$ (S0030), projectors $|0\rangle\langle0|$ and Cliffords map stabilizer states to stabilizer states or $0$.

Notation as in line 04: $s_k=(-1)^{y_k}$, $\chi_v(x)=(-1)^{\langle v,x\rangle}$, $e_2$ the second elementary symmetric polynomial.

## 1 Verdicts per card

### 1.1 S40020 ($\mathrm{fs}(W_3)=4$): **Correct**. Duplicate of S39907(a): keep S39907

Upper bound. $\frac14(1+(-1)^{x_1x_2})(1-(-1)^{x_1+x_2+x_3})$ is $1$ at each $e_i$ ($\frac14\cdot2\cdot2$), $0$ at $111$ ($x_1x_2=1$), $0$ on even weights. Four real phases. PROVED.

Lower bound, every step re-derived.
- **Lemma Z.** From $a(110)\equiv a(101)\equiv a(011)\equiv a(111)\equiv0$: summing the three pair equations gives $2\sum c+2\sum b\equiv0$, and $a(111)$ gives $\sum c\equiv2\sum b$; together $6\sum b\equiv2\sum b\equiv0$, so $\sum b$ is even and $\sum c\equiv0\pmod4$. Then $c_3\equiv-(c_1+c_2)\equiv2b_{12}$, so $\psi(e_3)=(-1)^{b_{12}}$, cyclically. Correct.
- **Two terms.** $\rho=(\varphi/\varphi')/\kappa$ is a phase, $1$ on $Z$ and $\ne1$ at each $e_i$, so $-1$ three times: odd. Correct.
- **(i)** If $(\rho_1,\rho_2)$ is constant on $E$, then $\beta_k|_{E\times E}=0$ (from $a(x+y)=a(x)+a(y)+2\beta(x,y)$ on $E$), so on $O=e_1+E$ each $\rho_k$ is a multiple of a character of $E$. The vector $(\gamma\omega_1,\gamma\omega_2,\gamma\omega_3,0)$ then lies in the span of at most three characters of $E\cong\mathbb F_2^2$, so it is orthogonal to some character: $\omega_1\pm\omega_2\pm\omega_3=0$, impossible since a sum of three units is $\equiv1\bmod(1+i)$. Correct.
- **(ii)** $\alpha=-(u-u')/(v-v')$ with $u-u'\in u\{1-i,2,1+i\}$, $v-v'\in v\{1-i,2,1+i\}$, so $\alpha\in\mu_4\cup(1+i)\mu_4\cup\frac{1+i}2\mu_4$; swapping and rotating leave $\alpha\in\{1,1+i\}$. Correct.
- **(iii) $\alpha=1$.** $u+v$ has two representations only for $w_0=0$ (reduces to two terms) or $w_0=(1+i)\epsilon$. I recomputed the $\mu_4$-orbits of $s-(1+i)$, $s\in\{0,\pm2,\pm2i,\pm1\pm i\}\setminus\{1+i\}$: $\{0,2,2i\}$ (modulus $\sqrt2$), $\{-2\}$ and $\{-2i\}$ (modulus $\sqrt{10}$, two different orbits), $\{-1+i,1-i\}$ (modulus 2), $\{-1-i\}$ (modulus $2\sqrt2$). Then $\sigma=uv$ is real, real, $-i$ three times, and $i$; the last case gives $\rho_2=i\bar\rho_1$ and $2\cdot\mathbf 1_{\{e_1,e_2,e_3\}}=a-\mathrm{lift}(a\bmod2)$, a $\mathbb Z_4$-quadratic function with even values, hence $\mathbf 1_{\{e_i\}}=x_1+x_2+x_3+x_1x_2x_3$ would be $\mathbb F_2$-quadratic. Correct. ($\mathrm{lift}$ of a linear form is $e_1+2e_2$ mod 4, so it is $\mathbb Z_4$-quadratic.)
- **(iv) $\alpha=1+i$.** I re-derived that $u+(1+i)v=u'+(1+i)v'$ with $(u,v)\ne(u',v')$ forces $u'=-u$ and $v\in\{-u,iu\}$, $v'=v+u(1-i)$. The two configurations $\{(1,i),(-1,1)\}$ ($w_0=i$) and $\{(1,-1),(-1,-i)\}$ ($w_0=-i$) are exchanged by $(\rho_1,\rho_2)\mapsto(\bar\rho_1,-i\bar\rho_2)$, which keeps $\alpha=1+i$; "complex conjugate" in the report means this map. The candidate values $2\pm i,-2\pm i,-i$, the orbits $\{2,-2,-2i\}$ and $\{2-2i,-2-2i\}$ of $t-i$, and the parity counts all check. Correct.

Comparison with line 01. S39907(a) proves the same value by an independent route (Lemma A, "two circles", modulus classes). The two proofs agree, which is good evidence. S39907 is broader (it also carries $\beta(n)$, the table and the pattern) and comes from the line tasked with small cases. **Keep S39907.** Do not add S40020; add `attacks/round61-gain/04-constructions.md` (§1.2) to S39907's `proofs` as a second, independent proof (fix F1).

### 1.2 S40021 (ball gain, quadric balls): **Correct**

- **(1)** $\mathrm{ph}(B_{m-1})\le\mathrm{fs}(W_m)\le2\,\mathrm{ph}(B_{m-1})$: restriction to $O$ (with $W_m|_O=B_{m-1}$ in $y=(x_1,\dots,x_{m-1})$), and extension of phases from $O$ times $\mathbf 1_O=\frac12(1-(-1)^{\sum x_i})$. With $Q(m-2)\le Q(m-1)\le2Q(m-2)$ this gives $\frac12H\le G\le2H$. PROVED.
- **(2)** The expansion of $\prod_k\frac12(1+(-1)^{p_k})$ has $2^K$ real phases ($p_k$ may carry a constant, which is a sign). PROVED.
- **(3)** Each identity checked at every weight class, writing $e_2=\binom w2$ (odd exactly for $w\equiv2,3\bmod4$) and $t_{abc}=\binom k2$, $k$ the number of ones among $a,b,c$:
  - $B_2$, $B_3$: $x_1x_2$, resp. $e_2$, vanishes exactly on $w\le1$ (for $N=3$, $e_2=0,0,1,3$).
  - $B_4$: $e_2$ kills $w=2,3$; at $w=4$, $x_1x_2=1$.
  - $B_5$: $e_2$ kills $w=2,3$; at $w=4$, $k\in\{2,3\}$ so $t_{123}\in\{1,3\}$; at $w=5$, $t_{123}=3$; at $w\le1$, $k\le1$.
  - $B_6$: $e_2$ kills $w=2,3,6$ ($e_2(6)=15$). At $w=5$, $k_{123}\in\{2,3\}$. At $w=4$, $x=\mathbf 1-e_u-e_v$: both $u,v\le3$ gives $k_{456}=3$; otherwise $k_{123}\in\{2,3\}$. At $w\le1$ all three vanish.
- **(4), (5)** $Q(N-1)\le\mathrm{ph}(B_N)$ by restriction to $\{\sum y_i=0\}$, which meets $B_N$ only in $0$. With (3): $\mathrm{ph}(B_N)=1,2,2,4,4$ for $N=1..5$, and $\mathrm{ph}(B_6)\le8$. PROVED.
- Loose, not wrong: the report's table has $Q(5)\in[4,7]$ and the card $G(6)\le8/Q(5)\le2$. By S4523 $Q(5)\ge5$, so $G(6)\le\frac85$ and $H(6)\le\frac85$, as S39907(c) already states.
- **Duplication.** Items (1), (4), (5) are S39906(a) and S39907(b), (c). New here are only (2) and the explicit lists (3) for $B_5$, $B_6$ (S39907 gets $\beta(5)\le4$, $\beta(6)\le8$ by splitting, and $B_4$ explicitly). These bounds are sharper than S40130(d) at $m=5,6$ ($G(5)\le2$, $G(6)\le\frac85$ against $\frac{11}4$, $\frac{13}5$). Fix F2.

### 1.3 S40022 (Warning barrier): **Correct with fixes** (true as stated; not sharp; prior art uncited)

Re-derivation.
- $N$ even: $|B_N|=N+1$ is odd, so Chevalley–Warning gives $\sum\deg p_k\ge N$, i.e. $2K\ge N$. Correct.
- All $N$: Warning's second theorem gives $N+1\ge2^{N-2K}$, i.e. $2K\ge N-\log_2(N+1)$, hence $2^K\ge2^{N/2}/\sqrt{N+1}$. Correct.
- Units: $|Z|=m$; odd $m$ by Chevalley–Warning, all $m$ by Warning. Correct.
- Loss: $Q(N-1)\le7^{\lceil(N-1)/6\rceil}\le7^{(N+4)/6}$ (S4532, monotonicity), and $\frac12-\frac{\log_27}6=0.03211>0.032$. Correct.
- $\mathbb Z_4$ factors: $[a\equiv0\bmod4]$ is 4 phases for one linear and one quadratic ("carry") condition, degree 3, and $4\ge2^{3/2}$. Correct.

**Not sharp (PROVED, card S40190).** For odd $N$, restrict to $\{y_N=0\}$: the zero set becomes $B_{N-1}$, of odd size $N$, so $\sum\deg\ge N-1$. Hence $K\ge\lceil(N-1)/2\rceil$ for every $N$, with no $\sqrt{N+1}$. For the units, odd $m$ as stated, and for even $m$ restrict to $\{x_m=0\}$ (zero set $e_1,\dots,e_{m-1}$, odd): $K\ge\lceil m/2\rceil$ for every $m$. Both are attained for all $N$, resp. $m$: the splitting $B_n=\frac12(1+(-1)^q)\,B_{n-2}\circ\pi$ of S39906(b) is a product of indicator factors with $2^{\lceil(N-1)/2\rceil}$ terms. For the units the same splitting, $\mathbf 1_{U_n}=\frac12(1+(-1)^q)\,\mathbf 1_{U_{n-2}}\circ\pi$, gives cost $2^{\lceil m/2\rceil}$. So within the class the optimum is **exactly the tower value**, and the loss is $\ge7^{-5/6}2^{0.0321(N-1)}$, with no $\log N$.

**Prior art (fix F3).** S4525 is exactly this count for the point (a subgroup of $\mathbb Z_4$-quadratic exponents with one-locus $\{0\}$ has order $\ge2^{\lceil n/2\rceil}$, including the $\mathbb Z_4$ carry), and S4497 extends it to the group generated by the terms of *any* decomposition of $\delta_0$. S40022 transports S4525 to the ball. Neither is cited.

**The class covered (answer to the brief).** Stated: products $\prod_k\frac12(1+(-1)^{p_k})$ with $\deg p_k\le2$, plus linear and $\mathbb Z_4$ indicator factors, i.e. *sieves*: $\mathbf 1_Z=|\Gamma|^{-1}\sum_{a\in\Gamma}i^a$ over a group $\Gamma$ of exponents. Via S4497 the barrier holds for the larger class of **group-closed decompositions**: if the normalised terms of any decomposition of $B_N$ generate $\Gamma$, restrict to $\{\sum y_i=0\}$ (where $B_N$ is $\delta_0$ on $N-1$ bits; restriction is a homomorphism), so $|\Gamma|\ge2^{\lceil(N-1)/2\rceil}$. Not covered: products of non-indicator factors, sums of sieves (the trace construction of S40130 is one), any non-group decomposition such as S4532 (seven terms, so not group-closed by S4497).

### 1.4 S40023 (block recursions): **Correct**

$\mathrm{fs}(W_b)\ge Q(b-1)$ (restrict to $\{x_1=1\}$, where $W_b$ is $\delta_0$ on $b-1$ bits; $b=1$: $\mathrm{fs}(|1\rangle)=2$), and $Q(m-1)\le Q(b-1)Q(m-b)$. So each block costs $\ge Q(m-1)$ and $P\ge kQ(m-1)$. PROVED. The stabilizer pricing of pairs is $Q(m-1)$ exactly. Remark, no fix needed: the proof gives more. *Any* pricing of a block term $g_\beta=W_\beta\otimes\delta_0^{[m]\setminus\beta}$ is $\ge\mathrm{fs}(g_\beta)\ge Q(m-1)$ (restrict to $\{x_a=1\}$, $a\in\beta$). So the barrier covers every separately priced sum of block terms, including the groups of four of S40130(d), where $2Q(m-3)\ge Q(m-1)$. It is near-tautological, and honestly scoped in the card.

### 1.5 S40024 (translate sharing): **Correct**

- **(1) Identity.** $(X_i\delta_0)=\delta_{e_i}$, so $W_m=(\sum_iX_i)\delta_0$. The polar identity $a(x+y)=a(x)+a(y)+2x^{\mathsf T}My$ I re-derived from $\mathrm{lift}(x_i\oplus y_i)=x_i+y_i-2x_iy_i$: the linear part gives $2(c_i\bmod2)x_iy_i$, and the quadratic part depends only on the parities, giving $2b_{ik}(x_iy_k+x_ky_i)$. So $\varphi(x+e_i)=i^{c_i}(-1)^{(Mx)_i}\varphi(x)$ and $\varepsilon_i^2=(-1)^{M_{ii}}$. Then $\mathrm{fs}(W_m)\le\sum_j\mathrm{fs}(\varphi_jS_j)=\mathrm{TS}(D)$. PROVED. The clause "when $|D|=Q(m)$" in (1) is superfluous: $G\le\mathrm{TS}(D)/Q(m-1)\le2\,\mathrm{TS}(D)/Q(m)$ for every $D$.
- **(2) Column state, invertible terms.** $S_j=\sum_i\varepsilon_i\chi_{Me_i}=2^{m/2}H^{\otimes m}C_j$, so $\mathrm{fs}(S_j)\ge\chi(C_j)$. For invertible $M$ the permutation $\delta_v\mapsto\delta_{M^{-1}v}$ and $\bigotimes_i\mathrm{diag}(1,\varepsilon_i^{-1})$ (Cliffords, since $\varepsilon_i\in\mu_4$) send $C_j$ to $W_m$; the diagonal acts correctly because after the permutation every support point has exactly one 1. So $\mathrm{fs}(S_j)\ge\lceil m/2\rceil$. PROVED.
- **(3) Singular case.** If $Mr=0$, $r\ne0$, then $\varphi(x+r)=i^{a(r)}\varphi(x)$ and $a(r)\equiv\sum_ic_ir_i\equiv r^{\mathsf T}Mr=0\pmod2$, so the eigenvalue is $\pm1$. Conversely $X_r\varphi=\lambda\varphi$ makes $\chi_{Mr}$ constant, so $Mr=0$. PROVED.
- **(4) Hamming route.** $S_j=g\circ M_j$ with $g(y)=\sum\varepsilon_i-2\sum_\zeta\zeta|y_{P_\zeta}|$, and a phase composed with a linear map is a phase. So $\mathrm{fs}(S_j)\le1+4h(m)$. Lower bound: $|x|-\frac n2=-\frac12\sum_i\chi_{e_i}$, whose Hadamard transform is $\propto W_n$, so $h(n)\ge\lceil n/2\rceil-1$. PROVED. Remark: $s_1+s_2+s_3=2(-1)^{e_2(y_1,y_2,y_3)}+s_1s_2s_3$ (checked at weights 0 to 3), so $h(n)\le2\lceil n/3\rceil+1$, better than $n+1$. The conclusion is unchanged: this route certifies nothing below order $m$.
- **(5) Tower.** $\varphi=i^{x_1+x_2}$ has $M=I_2$, $\varepsilon=(i,i)$; $\psi=i^{-x_1-x_2}(-1)^{x_1x_2}$ has $M=J_2$, $\varepsilon=(-i,-i)$; and $\frac12(\varphi+\psi)=\delta_0$ at all four points. The column state, the projection onto the $\varphi$-block coordinates (leaving $iW_{2s}$), $\sum_s\binom ts s=t2^{t-1}$ and the count $t+s$ of characters all check. At $m=2$, $\mathrm{fs}(S_\varphi)=2$ ($S_\varphi$ vanishes at $10$, $01$) and $S_\psi=-2i(-1)^{x_1+x_2}$, so $\mathrm{TS}=3$. PROVED.

The projection step in (5) is a special case of a general lemma, which also contains (2) and settles line 04's SKETCH on products (S40191, §2.3).

### 1.6 S40025 (TS$_{o(1)}$, open): restatement **Correct**; Description **needs fixes**

- **Does it refute GAIN$_\eta$ for every $\eta$ but not $G\to\infty$? Yes.** TS$_{o(1)}$ gives, for each $\epsilon$ and all large $m$, $G(m)\le\mathrm{TS}(D)/Q(m-1)\le2m^\epsilon$. So GAIN$_\eta$ fails for every $\eta>0$, even in its infinitely-often form. A bound $G\le2m^\epsilon$ for every $\epsilon$ allows $G\sim\log m$, so $G\to\infty$ is untouched.
- **Not a restatement of ¬GAIN.** Agreed. Note that $\sum_iX_i$ is invertible for odd $m$ (eigenvalues $m-2|v|$), so $\delta_0=(\sum X_i)^{-1}W_m$, but $(\sum X_i)^{-1}$ does not map phases to few phases. No converse is known.
- **The size clause $|D|\le m^\epsilon Q(m)$ is not needed** for the consequence. TS$'_{o(1)}$, $\inf_D\mathrm{TS}(D)\le m^{o(1)}Q(m)$, is weaker and suffices. Since $\mathrm{TS}(D)\ge\mathrm{fs}(W_m)\ge\frac12G(m)Q(m)$, the bound $\inf_D\mathrm{TS}(D)\ge\frac12m^cQ(m)$ for all large $m$ follows from GAIN$_c$; the converse fails.
- **Fix: TSB$_c$ as stated is false.** "$\mathrm{TS}(D)\ge m^c|D|$ for every $D$" fails for the Fourier decomposition $\delta_0=2^{-m}\sum_v\chi_v$. There $M=0$ and $S_v=m-2|v|$ is constant, so $\mathrm{TS}=2^m-\binom m{m/2}<|D|$ ($m$ even). Terms can even be annihilated: $(X_1+X_2)\,i^{x_1+3x_2+2x_1x_2}=0$. The right complementary statement is TSB$'_c$: $\inf_D\mathrm{TS}(D)\ge m^cQ(m)$ for all large $m$. It refutes TS$'_{o(1)}$ and follows from GAIN$_{c'}$ for any $c'>c$, but it does not imply GAIN.
- **Fix: the gadget bullet.** "Two of its seven phases are degenerate" is wrong: four are ($\omega_1,\omega_2,\omega_5,\omega_6$, with polar ranks $0,4,4,2$), and three are invertible ($\omega_3,\omega_4,\omega_7$). The "unchecked" calculation is now done (§2): the gadget and all its tensor powers fail TS$_{o(1)}$.
- Necessary condition ($\le2m^{\epsilon-1}Q(m)$ invertible terms): correct, and it does not use the size clause either.

### 1.7 The SKETCH claims

- **Coefficient extraction is blind beyond mod 4 or priced by symmetric spaces: plausible, and its node clause is provable.** Combinations of $\Psi_t$, $t\in\mu_4$, are symmetric phases, functions of $|x|\bmod4$. PROVED. For one node: $\{t:\Psi_t\in V\}$ is Zariski-closed in $t$ for each span $V$ of $r$ phases. If it is infinite it is all of $\mathbb C$, and then by Vandermonde every layer $D^m_k$ lies in $V$. There are finitely many such $V$, so $\mathrm{fs}(\Psi_t)=S_{\mathrm{fs}}(m)$ for all but finitely many $t$. PROVED. The SKETCH part is the reading that extraction must price nodes one by one; a decomposition of $W_m$ may share phases across nodes, and nothing bounds that. I did not check the lower end $m+2$ quoted for $S_{\mathrm{fs}}(m)$; $m+1$ is immediate from dimension.
- **Tensor-power decompositions fail TS$_{o(1)}$: true, now PROVED** for every product of fixed block decompositions in which a positive fraction of block terms have non-constant translate sum (S40191). Linear loss.

<!-- V-END -->

## 2 The S4532 gadget under translate sharing

All seven phases of S4532 are real, $\omega_j=(-1)^{q_j}$ with $q_j=\sum_il_ix_i+\sum_{\{i,k\}\in E_j}x_ix_k$. For a real phase, $M$ is the adjacency matrix of the graph $E_j$ (zero diagonal), $\varepsilon_i=(-1)^{l_i}$, and
$$S_j=\sum_{i=0}^5(-1)^{l_i}\chi_{N(i)},\qquad N(i)=\text{neighbourhood of }i,$$
since $q(x+e_i)-q(x)=l_i+\sum_{k\in N(i)}x_k$. Equal neighbourhoods merge, and an isolated vertex contributes the constant $(-1)^{l_i}$. Over $\mathbb F_2$, $\det M$ is the parity of the number of perfect matchings.

### 2.1 Polar data (PROVED, by hand from the sealed $q_j$)

| $j$ | $l$ ($x_0..x_5$) | edges | neighbourhoods $N(0),\dots,N(5)$ | perfect matchings | rank |
|---|---|---|---|---|---|
| 1 | 000000 | none | all $\varnothing$ | – | 0 |
| 2 | 111101 | 01 03 04 13 14 25 45 | 134, 034, 5, 01, 015, 24 | 25 forced; 03·14, 04·13: two | 4 |
| 3 | 101001 | 01 02 03 05 12 15 23 25 34 35 | 1235, 025, 0135, 0245, 3, 0123 | 34 forced; $K_4$ on 0125: three | 6 |
| 4 | 001001 | 03 05 14 15 24 34 45 | 35, 45, 4, 04, 1235, 014 | 24 forced; then 15·03 only: one | 6 |
| 5 | 011110 | 01 02 03 04 13 14 | 1234, 034, 0, 01, 01, $\varnothing$ | 5 isolated: none | 4 |
| 6 | 110110 | 01 03 04 13 14 | 134, 034, $\varnothing$, 01, 01, $\varnothing$ | none | 2 |
| 7 | 000011 | 01 12 14 23 24 35 | 1, 024, 134, 25, 12, 3 | 01, 35, 24 forced: one | 6 |

So three terms are invertible ($\omega_3,\omega_4,\omega_7$) and four are degenerate ($\omega_1,\omega_2,\omega_5,\omega_6$). Ranks: for $j=2$ the kernel is $\{r:r_5=0,\ r_0=r_1,\ r_2=r_4,\ r_3=r_0+r_2\}$, of dimension 2. For $j=5$ the four distinct nonzero columns $1234,034,0,01$ are independent. For $j=6$, $134+034=01$.

### 2.2 The seven translate sums (PROVED)

$\mathrm{fs}(S_j)$ equals the fs of the induced function on $\mathbb F_2^{\mathrm{rank}}$: compose with a surjection $L$, and back with a right inverse. Write $s_k=(-1)^{y_k}$ in coordinates dual to a basis of columns.
- **$j=1$.** $S_1=6$. Cost **1**.
- **$j=6$.** $S_6=2-s_1-s_2-2s_1s_2$, with $s_1=\chi_{134}$, $s_2=\chi_{034}$. Values $-2,4,4,2$ at $y=00,01,10,11$. Then $S_6=(-1-2i)\,i^{y_1+y_2}+(-1+2i)\,i^{-y_1-y_2}$ (checked at all four points). It is not one phase (moduli 2 and 4). Cost **2**.
- **$j=2$.** Basis $v_0=134$, $v_1=034$, $v_2=5$, $v_5=24$, with $01=v_0+v_1$ and $015=v_0+v_1+v_2$. Then
$$S_2=-s_1-s_2-s_3-s_1s_2+s_1s_2s_3-s_4=-2(-1)^{e_2(y_1,y_2,y_3)}-s_1s_2-s_4,$$
using $-s_1-s_2-s_3+s_1s_2s_3=-2(-1)^{e_2}$ (values $-2,-2,2,2$ at weights $0..3$). So $\mathrm{fs}\le3$. Two phases are impossible. $S_2$ takes the values $0$, $\pm2$ and $\pm4$ (e.g. $-4$ at $y=0000$, $0$ at $1001$, $4$ at $1011$). A zero forces $|\alpha|=|\beta|$ in $\alpha u+\beta v$, and then a zero forces $\beta/\alpha\in\mu_4$, so the nonzero moduli lie in $|\alpha|\{\sqrt2,2\}$, with ratio at most $\sqrt2$, not 2. Cost **exactly 3**.
- **$j=5$.** $S_5=1+s_1-s_2-s_3-2s_4$ ($s_1..s_4$ for $1234,034,0,01$). After translating $y_2,y_3,y_4$ it becomes $T=1+s_1+s_2+s_3+2s_4=1+s_1s_2s_3+2(-1)^{e_2(y_1,y_2,y_3)}+2s_4$, so $\mathrm{fs}\le4$. On $y_4=0$, $T=6-2w$ ($w=|y_{123}|$) takes the values $6,4,2,0$: a zero, and a modulus ratio of 3. So two phases are impossible and $\mathrm{fs}\ge3$. Cost **in $[3,4]$**.
- **$j=3,4,7$ (invertible).** The six columns form a basis, so $S_j(x)=\sum_i\pm(-1)^{y_i}$ with $y=Mx$. Translating removes the signs, giving $\Sigma_6:=\sum_{i\le6}s_i=6-2|y|$. Its Hadamard transform is $\propto W_6$, so $\mathrm{fs}\ge\chi(W_6)=3$. Two triples via the identity above give $\mathrm{fs}\le4$. Cost **in $[3,4]$** each, the same value for all three.

$$\boxed{18\le\mathrm{TS}(\text{gadget})=1+3+3f+f'+2\le22,\qquad f=\mathrm{fs}(\Sigma_6)\in[3,4],\ f'=\mathrm{fs}(S_5)\in[3,4].}$$

So at $m=6$ translate sharing on the gadget certifies only $\mathrm{fs}(W_6)\le22$, against $\mathrm{fs}(W_6)\le8$ (S40021) and $|D|=7$: a factor at least $18/7$ per term. **The gadget is not cheap under $\sum_iX_i$.** Its three invertible terms already cost $\ge9$, and the four degenerate ones cost $1+3+[3,4]+2$.

### 2.3 Tensor powers: a projection lemma and linear loss (PROVED, card S40191)

**Lemma P.** Let $C=\sum_va_v\delta_v$ on $\mathbb F_2^m$. Let $I=\{v_1,\dots,v_k\}\subseteq\mathrm{supp}\,C\setminus\{0\}$ be linearly independent, with $\mathrm{span}(I)\cap\mathrm{supp}\,C\subseteq I\cup\{0\}$ and $a_{v_l}\in a\mu_4$ for one $a\ne0$. Then $\chi(C)\ge\lceil k/2\rceil-[a_0\ne0]$.

*Proof.* Take an invertible linear $L$ with $Lv_l=e_l$; $\delta_v\mapsto\delta_{Lv}$ is a Clifford. Apply $\Pi=\bigotimes_{r>k}|0\rangle\langle0|_r$. It keeps exactly the points of $L(\mathrm{span}\,I)$, which in $\mathrm{supp}\,C$ are $I\cup\{0\}$, leaving $a_0\delta_0+\sum_la_{v_l}\delta_{e_l}$. Then $\bigotimes_{l\le k}\mathrm{diag}(1,a/a_{v_l})$ gives $a_0\delta_0+aW_k\otimes|0^{m-k}\rangle$. Neither step increases $\chi$, and $\chi(W_k)=\lceil k/2\rceil$ (S0030). $\square$

For a translate sum, $\mathrm{fs}(S_j)\ge\chi(C_j)\ge\lceil\kappa_j/2\rceil-1$, where $\kappa_j$ is the largest such $I$ among the columns of $M_j$ (amplitudes $\varepsilon$ on columns of multiplicity one). This contains S40024(2) ($M$ invertible: $I$ = all columns, $0\notin\mathrm{supp}$, bound $\lceil m/2\rceil$) and S40024(5) ($I$ = the columns of the $\varphi$-blocks; the $\psi$-columns $e_{2k-1}+e_{2k}$ lie outside their span).

**Products.** Let $D=D_1\otimes\dots\otimes D_t$, where $D_k$ is a decomposition of $\delta_0$ on block $k$. For a product term $\varphi=\bigotimes_k\varphi_{j_k}$, $\sum_iX_i$ splits over blocks, so
$$S_\varphi=\sum_kS_{j_k}(x^{(k)}),\qquad C_\varphi=\sum_k\iota_k(C_{j_k}),$$
with $\iota_k$ placing a block function on block $k$; zero-frequency parts all land on $0$. Fix, for each block term with non-constant $S_j$, a point $u_j\ne0$ with $C_j(u_j)\ne0$. Taking $I=\{\iota_k(u_{j_k})\}$ over a set of blocks whose amplitudes $C_{j_k}(u_{j_k})$ agree up to $\mu_4$ satisfies Lemma P: points of $\mathrm{supp}\,C_\varphi$ other than $0$ lie in a single block, and a vector of $\mathrm{span}\,I$ supported in block $k$ is $0$ or $\iota_k(u_{j_k})$. If the chosen amplitudes fall into $c$ classes,
$$\mathrm{fs}(S_\varphi)\ \ge\ \frac{s(\varphi)}{2c}-1,\qquad s(\varphi)=\#\{k:S_{j_k}\text{ non-constant}\}.$$
For $D=D_0^{\otimes t}$ with a fraction $p$ of the terms of $D_0$ having non-constant $S$, averaging gives
$$\mathrm{TS}(D_0^{\otimes t})\ \ge\ |D_0|^t\Big(\frac{pt}{2c}-1\Big),$$
**a loss linear in $m=bt$ whenever $p>0$.** This proves line 04's SKETCH, including the general case it left open (non-orthogonal block phases).

**The gadget.** Every $S_j$ with $j\ge2$ has a column of multiplicity one with amplitude $\pm1$ (§2.1), so $c=1$, $p=\frac67$, $b=6$. With $\sum_s\binom ts6^ss=6t\,7^{t-1}$:
$$7^t\Big(\frac m{14}-1\Big)\ \le\ \mathrm{TS}(V_t)\ \le\ t\,7^{t-1}\cdot22=\frac{11}{21}\,m\,7^t\qquad(m=6t).$$
The upper bound uses $\mathrm{fs}(\sum_kS_{j_k})\le\sum_k\mathrm{fs}(S_{j_k})$. So tensor powers of the gadget certify $\mathrm{fs}(W_{6t})\le\frac{11}{21}m\,7^t$, about the pairing bound $(\frac m2+2)Q(m-1)$ with $Q(6t)\le7^t$, and never $m^{o(1)}7^t$. Only $3^t$ of the $7^t$ product terms are invertible, so S40024(2) alone would not see this; Lemma P does.

**Answer to the brief's question.** The S4532 gadget is not cheap under $\sum_iX_i$: $\mathrm{TS}=18$ to $22$ for seven terms at $m=6$. On its tensor powers the loss is $\Theta(m)$, for the same reason as on the tower: a product term's column state contains a W state over its blocks. TS$_{o(1)}$, if true, needs a near-optimal point decomposition that is not a product of fixed blocks and in which almost every term has $\kappa_j=m^{o(1)}$. No such decomposition is known.

<!-- G-END -->

## 3 Strategic note

1. **What line 04 established, after this review.** Every construction class examined loses at least linearly against $Q$:
   - sieves and group-closed decompositions lose exponentially, exactly at the tower rate (S40190);
   - separately priced block sums lose at least the number of blocks (S40023);
   - translate sharing loses $\lceil m/2\rceil$ per invertible term (S40024) and $\Theta(m)$ on every product of fixed blocks (S40191), the S4532 gadget included (S40192).

   In every case the loss is a W state appearing somewhere (over units, over blocks, or in a column state), priced at $\chi(W_k)=\lceil k/2\rceil$. That is the mechanism of the pairing bound of S39601(a). These are barriers for constructions, not evidence for GAIN: none of them constrains decompositions of $W_m$ that do not come from a decomposition of $\delta_0$.
2. **The refutation side is now narrow.** A refutation of GAIN$_\eta$ via translate sharing needs a near-optimal point decomposition that is not a product of fixed blocks, with $\kappa_j=m^{o(1)}$ on almost every term. Every known decomposition below the tower is a product of copies of the gadget (possibly mixed with tower blocks), and each such product fails by Lemma P. A refutation therefore needs either new point decompositions, which is the AND problem itself, or a decomposition of $W_m$ not derived from one of $\delta_0$.
3. **Lemma P is a lower-bound tool, but only for $\chi$.** It certifies $\mathrm{fs}(S_j)\ge\lceil\kappa_j/2\rceil-1$, an additive bound that does not multiply with $Q$. Applied to $W_m$ itself it gives only $\chi(W_m)=\lceil m/2\rceil$. A proof of GAIN needs a relative version, a W state *inside a point problem*, and none of the four lines has one.
4. **Finite targets worth one more hand attempt.**
   - $\mathrm{ph}(B_6)$ against $Q(5)\in[5,7]$ (S39909 at $n=6$). By S40190 a ball decomposition with fewer than 8 terms cannot be group-closed: it would be a "ball gadget" of the S4532 kind.
   - $\mathrm{fs}(\Sigma_6)\in\{3,4\}$ and $\mathrm{fs}(S_5)\in\{3,4\}$. These are only cosmetic for TS: the bounds of §2 do not depend on them.
5. **Novelty.** S40022's count is S4525 transported to the ball (S40190 states this). The translate-sharing identity and Lemma P are not on any card whose title I read (S4463-S4543). S4487 (translate rank inequality) is the nearest relative: it bounds $\sum_j2^{\mathrm{rank}M_j}$, not translate sums.

## 4 Fixes

The coordinator applies these; I edited no line-04 file. No Statement of line 04 is false, so nothing needs superseding. The cards are not yet in the ledger, so a duplicate is simply not added.

- **F1 (S40020).** A duplicate of S39907(a). Do not add it. Add `attacks/round61-gain/04-constructions.md` (§1.2) to S39907's `proofs`, with a History line: "second, independent proof by line 04 (case analysis via Lemma Z); checked Correct by referee 08 (`08-referee-04.md` §1.1)".
- **F2 (S40021).** Statement true. Items (1), (4), (5) duplicate S39906(a) and S39907(b), (c). Preferred: fold item (2) and the explicit lists of item (3) for $B_5$, $B_6$ into S39907's Description, and do not add S40021. If it is added, its Description must point to S39906 and S39907 as the primary cards and use $Q(5)\ge5$ (S4523), giving $G(6),H(6)\le\frac85$. Report §1.1(e) table: replace $Q(5)\in[4,7]$ by $[5,7]$ and the $m=6$ row by $G(6)\in[1,\frac85]$.
- **F3 (S40022).** Add to `uses`/`related` and to the Description: "This is S4525 (and S4497) transported to the ball; see S40190 for the sharp form $2^{\lceil(N-1)/2\rceil}$, attained for every $N$, which also covers group-closed decompositions." Replace the Meaning's loss "$2^{0.032N-O(\log N)}$" by "$\ge7^{-5/6}2^{0.0321(N-1)}$ (S40190)". Alternatively add S40190 and mark S40022 `superseded_by: S40190` at adoption.
- **F4 (S40024, optional).** In (1), drop "when $|D|=Q(m)$". In Meaning or Description: $h(n)\le2\lceil n/3\rceil+1$ via $s_1+s_2+s_3=2(-1)^{e_2}+s_1s_2s_3$. Add `related: S40191`.
- **F5 (S40025 Description; report §1.5(e) and §2).**
  - (i) "Two of its seven phases are degenerate" → "four of its seven phases are degenerate ($\omega_1,\omega_2,\omega_5,\omega_6$, ranks $0,4,4,2$) and three are invertible ($\omega_3,\omega_4,\omega_7$)".
  - (ii) Replace "is unchecked … a finite hand calculation" by "fails: $18\le\mathrm{TS}\le22$ at $m=6$, and $\mathrm{TS}(V_t)\ge7^t(m/14-1)$ (S40192)".
  - (iii) TSB$_c$ as stated ("$\mathrm{TS}(D)\ge m^c|D|$ for every $D$") is false (Fourier decomposition, §1.6). Replace it by TSB$'_c$: $\inf_D\mathrm{TS}(D)\ge m^cQ(m)$, proved for products of fixed blocks (S40191) and open in general.
  - (iv) Note that the size clause is not needed for the GAIN consequence.
  - Add `related: S40191, S40192`.
- **F6 (report §2, "Product decompositions do not reach TS$_{o(1)}$ (SKETCH)").** Now PROVED for every product with a positive fraction of non-constant block translate sums (S40191). The case "the general block case is not proved" is closed.
- **History lines.** S40021, S40023, S40024: "2026-11-23 round 61 referee 08 (`attacks/round61-gain/08-referee-04.md`): Correct". S40022: "… Correct with fixes (F3)". S40025: "… restatement Correct; Description fixes F5". Add the referee file to `referees:`. Under `CLAUDE.md` that suffices for `refereed` (S40022 after F3). S40190-S40192 need their own referee.

## Hand-back

Referee 08 on line 04 (constructions); report `attacks/round61-gain/08-referee-04.md`. Every PROVED claim was re-derived by hand. I edited no line-04 file and nothing in `ledger/`, and wrote no code.

Verdicts on `attacks/round61-gain/cards-04/`:
- `S40020-fs-W3-equals-four.md`: **Correct** (Lemma Z, cases (i) to (iv), orbits re-derived). It duplicates S39907(a), which proves the same value by an independent route. **Keep S39907**; do not add S40020; add line 04 §1.2 as a second `proofs` entry of S39907 (F1).
- `S40021-ball-gain-and-quadric-balls.md`: **Correct**. $H/2\le G\le2H$ holds; all five quadric identities check at every weight class; $\mathrm{ph}(B_6)\le8$. Loose only: $Q(5)\ge5$ gives $G(6)\le\frac85$. Items (1), (4), (5) duplicate S39906(a) and S39907(b,c) (F2).
- `S40022-warning-barrier-quadric-products.md`: **Correct with fixes**. The bounds and the loss $2^{0.0321N}$ hold, but they are not sharp and the prior art S4525/S4497 is uncited (F3). Sharp form: cost $\ge2^{\lceil(N-1)/2\rceil}$, attained for every $N$ (the tower value). It covers all sieves and all group-closed decompositions, but not sums of sieves or non-group decompositions such as S4532.
- `S40023-block-recursion-barrier.md`: **Correct** (and it holds for any pricing of the block terms).
- `S40024-translate-sharing-identity-and-costs.md`: **Correct**. The identity, invertible terms $\ge\lceil m/2\rceil$, the singular case, tower $\ge\frac m4$ and $h(n)\ge\lceil n/2\rceil-1$ all check. Optional: $h(n)\le2\lceil n/3\rceil+1$ (F4).
- `S40025-Q-TS-translate-sharing-near-optimal.md`: restatement **Correct**: it refutes GAIN$_\eta$ for every $\eta$ but not $G\to\infty$, and the size clause is not needed. Description fixes (F5): TSB$_c$ as stated is false (Fourier decomposition has $\mathrm{TS}<|D|$); four, not two, gadget phases are degenerate.

S4532 gadget (finite hand calculation done, PROVED): polar ranks $0,4,6,6,4,2,6$; costs $1,3,[3,4]^3,[3,4],2$; $18\le\mathrm{TS}\le22$ for seven terms, against $\mathrm{fs}(W_6)\le8$. **Not cheap.** Tensor powers: $\mathrm{TS}(V_t)\ge7^t(m/14-1)$, a linear loss.

SKETCH claims: coefficient extraction is plausible, and its per-node clause is provable (Vandermonde). "Tensor powers fail TS$_{o(1)}$" is now PROVED for every product of fixed blocks with $p>0$. So no known point decomposition witnesses TS$_{o(1)}$.

New cards in `attacks/round61-gain/cards-08/` (PROVED; each needs its own referee):
- `S40190-sieve-barrier-for-ball-and-units-sharp-tower-rate.md`
- `S40191-projection-lemma-translate-sums-of-product-decompositions-lose-linearly.md`
- `S40192-E6-gadget-under-translate-sharing-TS-between-18-and-22.md`

Ids S40193-S40219 unused.
