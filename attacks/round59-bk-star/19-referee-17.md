# Round 59, referee 19: line 17 (incomplete terms)

Status: DONE. Every proof re-derived by hand; no Bash, no code, no numerics beyond hand arithmetic, nothing 2-adic, nothing NORM-BASED. No Statement is wrong, no Gap, no new cards (S39300–S39329 unused).
- **Correct:** S39220, S39221.
- **Correct with fixes** (Description, front matter or route wording only): S39222, S39223 (conjecture, stays `stated`), S39224.
- Main findings:
  - The support code, pointwise determinacy, the three sharpness examples, the budget $\binom w3(K-g)$, the stall bound $<10\delta g$ and the $f_4$ bound $>(1-10\delta)g$ all check, with constants.
  - SG$_5$ is well posed once $m_0\ge5$. It is not a witness form, it splits as TG$'$ $\wedge$ relaxed growth at high steps, and the surplus is already visible at $j=1$. It is never easier than TG$'$. It is **not the smallest finishing statement**: CG$_5$ is weaker and also finishes. SG$_5$ is the exact target of *shadow arguments* (proofs that read the free data of incomplete terms only through the budget).
  - $f_4$-stalls violate hypothesis (ii) of SG$_5$, not its conclusion, so SG$_5$ does not ask for $f_4$-growth (for $\epsilon_0<1-10\delta$, which is WLOG).
  - The chain CG$_4\Rightarrow$SG$_5\Rightarrow$CG$_5\Rightarrow$TG$'$ holds with the stated constants. The "all $j\ge1$" forms used in S39223/S39224 are equivalent to the window forms once $m\ge2(1+\delta)$ (PROVED here, §1.5), so CG$_4$ as defined in S38646 suffices.
  - The $O(1/\delta)$ common-complete-set SKETCH is right, and sharp in both directions: averaging forces a common complete set of size $\Theta(1/\delta)$ for all but a small fraction of terms (§1.3).
  - Wording: "only an $O(\Delta)$ perturbation" must not be read as negligible: $10\Delta$ is ten times the excess a growth proof must detect, which is why SG$_5$ needs $\epsilon_0\ge10\delta$.
- TG$'$, PBIL$_\eta$, CG$_\theta$ not proved; window unchanged.

## 0 Inputs read

- Round 59: `00-brief-wave3.md`, `00-brief.md`, `README.md`; `17-incomplete-terms.md` in full; all five cards in `cards-17/` in full.
- `11-weight-five.md` lines 1–90 (S39020 cube lemma and Theorem 2, S39021 maps, S39022); `14-referee-11.md` in full (§1.1: incomplete terms, channel (C)).
- `02-entangled-regime.md` lines 1–40 and 80–126 (S38640–S38642, CG definition, S38647); `08-referee-02.md` in full (heredity S38850, R1, R2, R3, R4, $\chi(f_4)=2$); `cards-02/S38646` in full.
- `16-referee-09.md` lines 1–60 (S38940–S38942, $\iota_r$, product imitators need $\delta<1$).
- Round 58: `01-near-full-rigidity.md` lines 1–70 (Lemma C = S38250, Theorem F = S38251, Theorem S, Prop B = S38253); `08-referee-03.md` lines 1–50 (S38331 kill formula, RB).
- Round 57: `cards-16/S38190` (TG$'$) in full.
- Ledger: `INDEX.md` lines 1–12 (S0001, S0004).
- Not opened: `09-imitation-rank.md` itself (S38942 used as confirmed by referee 16); the card files of S39020, S38850, S38330 (used as stated in the route and referee files that reproduce them; the S38330 normal form is re-derived in §1.2 below). Private folders untouched; no ledger edits.

## 1 Checks

### 1.1 S39220 (support code)

Notation as in the route: $P_t=\pi_C(\mathrm{supp}\,t)$ is an affine flat (projection of an affine flat), $P_t\subseteq O$, $S=S_t$, $M=C\setminus S$, $V=\mathrm{span}\,P_t$, $B_t=\pi_M(V)$.

**(a), re-derived.**
- $P_t=p+L$ with $L$ its direction space. Differences of odd strings are even, so $L\subseteq E$; and $p\notin L$. Hence $V=L\sqcup(p+L)$, $\dim L=\dim V-1$, and $V\cap O=p+L=P_t$. ✓
- $e_i\in P_t\subseteq V$ for $i\in S$, so $\mathbb F_2^S\subseteq V$, and $v\mapsto v-v_S$ maps $V$ into $V\cap\mathbb F_2^M$. So $V=\mathbb F_2^S\oplus(V\cap\mathbb F_2^M)$ and $\pi_M(V)=V\cap\mathbb F_2^M=B_t$. Hence $P_t=(\mathbb F_2^S\oplus B_t)\cap O$. ✓
- A weight-1 word $e_k\in B_t$ ($k\in M$) is odd and lies in $V$, hence in $P_t$, so $k\in S$: contradiction. ✓
- $S\ne\emptyset$: for $b\in B_t$ pick $x_S\in\{0,e_a\}$ of parity $1+|b|$; then $(x_S,b)\in V\cap O=P_t$. So $B_t\subseteq\pi_M(P_t)\subseteq\pi_M(V)=B_t$. ✓ (For $S=\emptyset$, $\pi_M(P_t)=B_t\cap O\ne B_t$; the Statement correctly restricts.)
- Codimension: $\dim P_t=\dim L=|S|+\dim B_t-1$, $\dim O=m-1$, so $\mathrm{codim}_OP_t=\mu_t-\dim B_t$. The only hyperplane of $\mathbb F_2^M$ avoiding every $e_k$ is $\ker(\text{all-ones})=E_M$, and a code without weight-1 words is proper when $\mu_t\ge1$; so the codimension is $\ge1$, with equality iff $B_t=E_M$. ✓ This also confirms the Reading's "$B_t=E_{M_t}$ is the codimension-1 case" and that it is the unique one.

**(b).** Uniform amplitude on an affine flat, times $|0\rangle_R$, is a stabilizer state. ✓ The converse is exact, a point the card could state: for $P=(\mathbb F_2^S\oplus B)\cap O\ne\emptyset$, the units of $P$ are exactly $\{e_i\}_{i\in S}$ (no $e_k\in B$), and $\mathrm{span}\,P=\mathbb F_2^S\oplus B$ (the odd part of a linear space not inside $E$ spans it), so $S_t=S$ and $B_t=B$.

**(c).** $x=(x_S,b)$, $b\in B_t\setminus0$, so $|b|\ge2$ and $|x_S|\equiv1+|b|$: $|b|=2\Rightarrow|x_S|\ge1$, $|x|\ge3$; $|b|=3\Rightarrow|x|\ge3$; $|b|\ge4\Rightarrow|x|\ge5$ (odd and $\ge4$). The weight-3 list is exactly $e_a+b$ ($|b|=2$, any $a\in S$) and $b$ ($|b|=3$). ✓

**(d).** $\{x\in P_t:x_{C\setminus I}=0\}=(\mathbb F_2^{S\cap I}\oplus\{b\in B_t:\mathrm{supp}\,b\subseteq I\})\cap O$. ✓

**(e).** $B_t=0$ forces $P_t=O_S$ (and $S\ne\emptyset$, since $t\ne0$). Then $t=\sum_{x\in O_S}|x\rangle_S|0\rangle_M\otimes t_x=t^{(S)}\otimes|0\rangle_M$ with $t^{(S)}=\langle0|_Mt$, a stabilizer state (contraction with a stabilizer bra, (F1)). For product maps $\langle\varphi|_C\otimes G$: $\langle\varphi|(|u\rangle_S|0\rangle_M)=\langle\varphi_0|u\rangle$ with $|\varphi_0\rangle=(I_S\otimes\langle0|_M)|\varphi\rangle$. ✓

**Small case by hand.** $m=4$, $S=\{1\}$, $M=\{2,3,4\}$, $B=\langle1_{234}\rangle$: $P=\{e_1,1_{234}\}$ (the points $(1,111)$ and $(0,000)$ are even), with direction space $\langle e_1+1_{234}\rangle$. So $\dim P=1=|S|+\dim B-1$, and the codimension in $O$ ($\dim O=3$) is $2=\mu-\dim B$. ✓

**Readings.**
- Reading (1) is right ("every distance-$\ge2$ code occurs"). "Referee 14's three cases" lists referee 14's *examples*; referee 14 did not classify all codes on 3 missing units (e.g. $B=\langle e_{k}+e_{k'}\rangle$ on 3 missing units is also possible). Wording only.
- Reading (2) and the card Description say "kill counts see incompleteness only at the unit rate $\mu_t/m$". As proved, (e) reduces kills of hull-type terms under *product* bras to kills of the core under $\varphi_0$; the unit rate is the incompleteness-specific part only for the unit, two-point and weight-5 maps of route §1.4(α). For random stabilizer bras on $C$ (RB) the statement holds in the stronger form that incompleteness is invisible: by S38331(i) the kill probability depends only on $r_t$ (Clifford invariance of the bra distribution), and $t^{(S)}\otimes|0\rangle_M$ has the same $r_t$ as its core. Fix 1 scopes the sentence.

**Verdict S39220: Correct** (Description wording, fix 1).

### 1.2 S39221 (pointwise determinacy)

**Normal form used (re-derived, not cited).** If all slices $t_x$, $x\in P_t$, share one frame $U$ (S38016(a)), then $U^\dagger t_x$ is a phase times a basis state $|\tau(x)\rangle$, so $(I_C\otimes U^\dagger)t=\sum_{x\in P_t}|x\rangle\otimes\phi(x)|\tau(x)\rangle$ is a stabilizer state supported on the graph of $\tau$. A support is an affine flat, so $\tau$ is affine, and the amplitude on an affine flat is $\kappa i^{a}$ with $a$ a $\mathbb Z_4$-quadratic in any affine coordinates (the identity $\bigoplus z_k\equiv\sum z_k-2\sum_{k<k'}z_kz_{k'}$ mod 4). This is S38330.

**Shared data.** Units are weight-1 points, so $S_t=S_{t'}$. For $S\ne\emptyset$, $e_k+e_{k'}\in B_t$ iff $e_a+e_k+e_{k'}\in P_t$ for one (every) $a\in S$ (S39220(a)), a weight-3 point; so $G_t=G_{t'}$. Note that $B_t$ and $B_{t'}$ may differ above weight 2 (route Reading (3) uses this); the proof only needs $E_K\subseteq B_t\cap B_{t'}$. ✓

**Cycle space.** Summing the edges of a path from $u$ to $v$ in a component $K$ gives $e_u+e_v$; these span $E_K$. ✓ Conversely the weight-2 words of $B_t$ are exactly the edges, so $B_t\cap\{|b|=2\}\subseteq\bigoplus_KE_K$.

**(b), re-derived.**
- $Q_K=(\mathbb F_2^S\oplus E_K)\cap O\subseteq P_t\cap P_{t'}$ by S39220(a). Its direction space is $E_S\oplus E_K$ (an even vector of $\mathbb F_2^S\oplus E_K$ has even $S$-part), with basis $u_l=e_a+e_l$ ($l\in S\setminus a$), $v_k=e_{k_0}+e_k$ ($k\in K\setminus k_0$). ✓
- Points at $\le2$ steps from $e_a$: $e_a$; $e_l$; $e_a+e_{k_0}+e_k$; $e_a+e_l+e_{l'}$; $e_l+e_{k_0}+e_k$; $e_a+e_k+e_{k'}$. All odd, weight $\le3$. ✓
- On $Q_K$, with the normal form: $\tau(e_a+\sum_Dd)=\tau(e_a)+\sum_D w_d$, so $U|\tau\rangle=\prod_D(UX^{w_d}U^\dagger)U|\tau(e_a)\rangle$, and the phase is $i^{\sum_D\lambda_d}(-1)^{B(D)}$. Hence $t_{e_a+\sum_Dd}=(-1)^{B(D)}\prod_DO_d\,t_{e_a}$ with commuting $O_d=i^{\lambda_d}Q_d$, nonzero multiples of Paulis. ✓
- S39020's induction (cube lemma on three directions over the base $t_{e_a+\sum_{D'}d}\ne0$, strong induction on $|D|$; referee 14 §1.1 re-derived it) applies verbatim, because it uses only this representation and agreement at $|D|\le2$. ✓ $K$ an isolated vertex gives $Q_K=O_S$, which is S39020 with $I=S$.

**(a), re-derived.** $D=\mathrm{supp}\,x\setminus S$, so $x_M=1_D$.
- $|D|=0$: $x\in O_S$, covered by (b).
- $|D|=1$: $x_M=e_k\notin B_t\cup B_{t'}$, so both slices vanish.
- $|D|=2$: if $D$ is an edge, $x\in Q_K$ for its component, so (b) applies. Otherwise $x_M\notin B_t\cup B_{t'}$ and both slices vanish.
- $S=\emptyset$: an odd $x$ with $|x|\le2$ is a unit, already covered by the hypothesis. ✓

**(c), three examples by hand** ($u$ uniform on the flat, times $|0\rangle_R$; each $t'$ is a Clifford image of $u$ that is diagonal in the $C$ basis or controlled from $C$, so it is a stabilizer state with the same $C$-support).
- (E1) $S=\{a,a'\}$, $M=\{k_1,k_2,k_3\}$, $m=5$. $P=\{e_a,\,e_{a'},\,1_{k_1k_2k_3},\,e_a+e_{a'}+1_{k_1k_2k_3}\}$ (weights $1,1,3,5$; the four points sum to $0$, a 2-flat). $\mathrm{CZ}_{a,k_1}$ flips only the point with $x_a=x_{k_1}=1$, the weight-5 point. ✓ This needs $a\ne a'$: with $a=a'$ the named point is $1_{k_1k_2k_3}$, of weight 3, where the two states agree. The card's "for $|S|\ge2$, $a,a'\in S$" and "the point of weight 5 named" imply distinctness; fix 2 makes it explicit.
- (E2) $S=\{a\}$, $D=M=\{k_1,..,k_4\}$, $m=5$. $P=\{e_a,\,e_a+1_D\}$ (weights 1 and 5). $\Lambda_{k_1}(X_\rho)$ acts only at $e_a+1_D$, so $t'_{e_a+1_D}=|1\rangle_\rho$. Then $r_t=0$, $r_{t'}=1$ (two $\tau$-classes), and $(\langle e_a|-\langle e_a+1_D|)$ gives $|0\rangle-|0\rangle=0$ on $t$ and $|0\rangle-|1\rangle\ne0$ on $t'$. Legal for $W_m$ by Lemma C(ii) ($|e_a+1_D|=5\ge2$). ✓ (Only $|S|\ge1$ is needed here.)
- (E3) $S=\{a\}$, $M=\{k_1,..,k_4\}$, $B=\{0,\,e_{k_1}+e_{k_2},\,e_{k_3}+e_{k_4},\,1_M\}$. $P=\{e_a,\ e_a+e_{k_1}+e_{k_2},\ e_a+e_{k_3}+e_{k_4},\ e_a+1_M\}$ (weights $1,3,3,5$). $x_{k_1}=x_{k_3}=1$ only at $e_a+1_M$, so $\mathrm{CZ}_{k_1,k_3}$ flips only that point. ✓ Consistent with (b): $G$ has the two components $\{k_1,k_2\},\{k_3,k_4\}$, and the flipped point lies in neither $Q_K$.

**Reading check.** (a)+(b) say free data can sit **only** at points $x$ with $|x_{M_t}|\ge3$ and $x\notin\bigcup_KQ_K$. The examples show free data at points of three such types. "Exactly", in the card Description and route Reading (1), overstates this. A point meeting $\ge3$ missing units can be determined: $x_M\in E_K$ inside one component of size $\ge4$, by (b). Route Reading (3)'s list of free data is not exhaustive. It omits, for example, the cross sign between a weight-3 codeword direction $e_a+w$ and an edge direction $e_{k_0}+e_k$ disjoint from $\mathrm{supp}\,w$. That sign is read only at $w+e_{k_0}+e_k$, of weight 5. Instance: $S=\{a\}$, $B=\langle1_{k_1k_2k_3},\,e_{k_4}+e_{k_5}\rangle$, $P=\{e_a,\,1_{k_1k_2k_3},\,e_a+e_{k_4}+e_{k_5},\,1_{k_1..k_5}\}$, and $\mathrm{CZ}_{k_1,k_4}$ flips only $1_{k_1..k_5}$. (An edge meeting $\mathrm{supp}\,w$ in one vertex gives a weight-3 point, so that sign is determined; an edge inside $\mathrm{supp}\,w$ is impossible, since it would put a unit in $B$.) Fix 2.

**Verdict S39221: Correct** (two wording precisions, fix 2).

### 1.3 S39222 (budget)

**(a), re-derived.**
- $\sum_t\mu_t\le m(K-g)$. The vector $\Psi=\langle e_i|_C\Theta=\sum_{t:i\in S_t}c_tt_{e_i}$ is a combination of $|T^{(i)}|$ stabilizer states, so $|T^{(i)}|\ge g$ ($\Psi\ne0$). Then $\sum_tn_t=\sum_i|T^{(i)}|\ge mg$. This uses only the unit identities, so it holds for any spanning family. ✓
- Write $h=|J\cap M_t|$. Then $\Pr[h\ge3]\le\mathbb E\binom h3$, and $\mathbb E\binom h3=\binom{\mu_t}3\Pr[\text{a fixed 3-set}\subseteq J]=\binom{\mu_t}3\frac{(w)_3}{(m)_3}=\binom w3\frac{(\mu_t)_3}{(m)_3}$ (both sides equal $\frac{(\mu)_3(w)_3}{6(m)_3}$). ✓
- $\frac{(\mu)_3}{(m)_3}\le\frac\mu m$ for $\mu\le m$, since each further factor is $\le1$. Summing gives $\mathbb EN_3\le\binom w3\sigma_3\le\binom w3(K-g)$. ✓ (Needs $3\le w\le m$; for $w<3$ both sides vanish.)

**(b).** $\langle1_J|_C\Theta=0$ gives $D(J)=-\sum_{h\ge3}c_tt_{1_J}$. The nonzero summands number $N_3(J)$, so $\chi(D(J))\le N_3(J)$ (with $\chi(0)=0$). With (a) at $w=5$, $\binom53=10$, and at a stall $K-g<\delta g$, we get $\mathbb E\chi(D)<10\delta g$. ✓ Implicit hypothesis: $m\ge5$ (fix 3).

**(c) ($f_4$).** $f_4(e_i)=1$, so (a) holds. $|1_J|=5\equiv1$ (mod 4), so $\sum_tc_tt_{1_J}=\Psi$, i.e. $D(J)+\sum_{h\ge3}c_tt_{1_J}=\Psi$. Subadditivity of $\chi$ gives $g\le\chi(D(J))+N_3(J)$. Averaging, $\mathbb E\chi(D)\ge g-10(K-g)>(1-10\delta)g$. ✓ (Again $m\ge5$.)

**(d).** Prop 2(a) at $x=1_J$: for $|J\setminus S_t|\le2$ the slice is fixed, and the index set $\{t:|J\setminus S_t|\le2\}$ is weight-1 data. The replaced terms need not themselves satisfy $P_{t'}\subseteq O$. Their slices at odd points are those of $\Pi_{\rm odd}t'$, a stabilizer state with support in $O$, or $0$. If it is $0$, the original $t$ has no odd slices of weight $\le3$, so $S_t=\emptyset$ and $t$ is not in $D(J)$. So (d) holds as stated. ✓

**(e).** Each member missing a unit has $\mu\ge1$, so their number is at most $\sum\mu\le l(|U|-g)$ by (a) on the block $I$. ✓ The "mostly complete TG$_l$" consequence: if $|U|<\min\{(1+\delta_l)g,\mathrm{cap}\}$, then the number of incomplete members is $<l\delta_lg\le\epsilon'g$, and the restricted hypothesis gives $|U|\ge\min\{(1+\delta)g,\mathrm{cap}\}$, a contradiction. ✓ It is trivial but correct; $\delta_l$ is a constant only for bounded $l$, as the route says.

**Table of contributors (route §1.3), re-checked.**
- $h=0,1,2$ rows ✓. In the $h=2$ row, $e_k+e_{k'}$ is one or two $v$-directions depending on $k_0$; the formula's "$O_v$" should read "$O_{v_k}O_{v_{k'}}$ (or one factor if $k_0\in\{k,k'\}$)".
- $h=3$ ✓: the frame has base $e_a$, directions $e_a+e_{a'}$ and $e_a+1_{J\cap M}$ (single-step point $1_{J\cap M}$, weight 3, so the twist and phase are fixed). Only the cross sign is free; on $E_S$ it is a linear functional, which extends to a $\gamma$ on $S$.
- **$h=4$ row imprecise**: if $J\cap M_t$ lies inside one component of $G_t$ (size $\ge4$), the slice is *determined*, by Prop 2(b). The row should read "free in general (E2, E3); determined when $J\cap M_t\subseteq K$ for one component $K$". This does not affect Theorem 3: $N_3$ over-counts the terms that carry free data, so it is still an upper bound.
- $h=5$ ✓ (an odd word $1_J$ is never in $\bigoplus_KE_K$).

**Readings.**
- Reading (2), $\Pr[h\ge3]\le10(\mu/m)^3\le10\eta^3$ ✓ (since $\frac{(\mu)_3}{(m)_3}\le(\mu/m)^3$, as $\frac{\mu-k}{m-k}\le\frac\mu m$).
- Reading (3), threshold $w\gtrsim(6g/\sigma_3)^{1/3}$, and $g/\sigma_3\ge g/\Delta>1/\delta$ ✓. This is the weight below which the budget forces the channel to be small. It is not shown that the channel is large above it.
- **"Only an $O(\Delta)$ perturbation" (README row, Status (iii), hand-back): precise but easy to misread.** The bound $\mathbb EN_3(J)\le10\Delta$ is ten times the excess $\Delta$, the very quantity a growth proof must show is $\ge\delta g$. So at weight 5 the free channel is *not* negligible relative to the gap. It is the same order, and SG$_5$ has to tolerate a residual of rank $\epsilon_0g\ge10\delta'g$, which it does. Fix 3 adds this sentence.

**Calibrations of route §1.5, by hand.**
- $m=3$: $T=\{u_O|0\rangle,\ |111\rangle|0\rangle\}$, $c=(1,-1)$, $w=3$, $J=C$: $\sigma_1=\sigma_3=1=K-g$, $N_3=1$, $D=|0\rangle$. Equality throughout ✓.
- Pair decomposition ($m$ even): $K=\frac m2g$, $\mu_t=m-2$, $\sum\mu_t/m=(\frac m2-1)g=K-g$ ✓. Every 5-set has $h\ge3$ for every term, and the slices at $1_J$ vanish, so $N_3=D=0$ ✓.
- $f_4$ and $T\otimes T$ calibrations ✓. $t_\pi$ complete, so $N_3\equiv0$ ✓.

**Route §1.4(γ), SKETCH on common complete sets: right, and sharp.**
- The construction checks. Take $M_t$ independent uniform sets of size $\mu=\lfloor\delta m/4\rfloor$, so that $\sum\mu_t\le\frac\delta4mK\le m\Delta$ whenever $\Delta\ge\frac\delta4K$, compatible with a stall. Then $\Pr[I\cap M_t=\emptyset]\le(1-\frac lm)^\mu\le e^{-l\mu/m}\le e^{-1}$ for $l\ge8/\delta$ and $\delta m\ge8$ (then $\mu\ge\frac{\delta m}4-1\ge\frac{\delta m}8$). Chernoff and a union bound over at most $m^l$ sets $I$ show that w.h.p. every $l$-set is incomplete for $\ge K/4$ terms once $K\gg l\log m$.
- **Converse (PROVED here).** For $I$ uniform of size $l$, $\mathbb E|\{t:I\not\subseteq S_t\}|\le\frac lm\sum\mu_t\le l\Delta<l\delta g$ (S38850(c)). So for $l=\lfloor\epsilon'/\delta\rfloor$ some $I$ is complete for all but $\epsilon'g$ terms.
- Hence $\Theta(1/\delta)$ is the exact order forced by near-fullness, in both directions. This concerns set systems only, as the route says.

**Verdict S39222: Correct with fixes** ($m\ge5$ in (b), (c); table rows $h=2,4$; perturbation wording; fix 3).

### 1.4 S39223 (SG$_5$)

**Well posed, with one precision.** $D(J)$, $S_t$ and $\chi$ (with $\chi(0)=0$) are defined in the Statement. The coefficient vector $c$ is existential, which matters when $T$ is dependent. The expectation is over the 5-subsets of $C$, so it is undefined for $m\le4$. Since $m_0$ is existential, a prover takes $m_0\ge5$ and nothing is lost. The Description should say so (fix 4). S39224 already uses $\max\{m_0,5\}$.

**WLOG parity-projected.** If $T$ satisfies (i) and (ii), so does $\{\Pi_{\rm odd}t\}$: odd slices, $S_t$ and $D(J)$ are unchanged, and at even $x$ both sides of (i) vanish. So the reading of $D(J)$ as "a function of the weight-$\le3$ shadow" (S39222(d)) applies to every SG$_5$-family. ✓

**Monotonicity in the constants.** Shrinking $\delta$ weakens the conclusion, and shrinking $\epsilon_0$ shrinks the class. So SG$_5$ with $(\delta,\epsilon_0)$ implies SG$_5$ with $(\min\{\delta,\epsilon_0/10\},\epsilon_0)$, and we may take $10\delta\le\epsilon_0<\frac12$ WLOG.

**Not a witness form; the split.** No map, kernel or decomposition is asked for, so the S38721 tautology does not apply. Call a step *high* if $\chi(W_m\otimes\Psi)\ge\min\{(1+\delta)g,m^{2+\epsilon}\}$.
- At a non-high step an optimal decomposition $T^*$ satisfies (i) and, by S39222(b), $\mathbb E\chi(D)\le10(|T^*|-g)<10\delta g\le\epsilon_0g$. So it violates SG$_5$.
- Hence, with $10\delta\le\epsilon_0$, SG$_5$ is equivalent to TG$'$ (constants $\delta,\epsilon$) together with relaxed growth of (i)+(ii)-families at every high step.
- **The surplus is visible at $j=1$.** TG$'$ at $j=1$ is a theorem (S37385, via S38721(iv)). SG$_5$ at $j=1$ is open: it follows from $\lambda(3)>\frac12$ (R1 and monotonicity, $\rho_4(m;W_m)\ge\gamma(3,m)$), and nothing proved covers it.
- So SG$_5$ is a genuine strengthening of TG$'$, never easier than TG$'$. This is the CG$_\theta$ pattern of referee 14 §1.5. Check 1 is right; the card should add the $j=1$ remark.

**Position, and the "smallest finishing statement" claim.**
- CG$_4\Rightarrow$SG$_5$: (i) makes $T$ a $\rho_4$-family, whatever (ii) says. SG$_5\Rightarrow$CG$_5$ (S39224, §1.5). Both ✓.
- So SG$_5$ sits strictly inside the CG chain, and **CG$_5$ is weaker than SG$_5$ and also finishes** (S38647). The route §2's "smallest finishing statement I can isolate that does not ask an argument to read the free data of incomplete terms" is right only with its qualifier.
- What SG$_5$ is: the exact target of *shadow arguments*, those that use (i) and the determined residual and read the free data of terms with $h\ge3$ only through the budget of S39222. A proof of CG$_5$ that never looks at those free data proves SG$_5$.
- The README row and hand-back should not suggest SG$_5$ is the smallest open statement (fix 4). No separation from CG$_4$ or CG$_5$ is known (check 2 ✓).

**$f_4$ check: violates the hypothesis, not the conclusion.**
- A decomposition of $f_4\otimes\Psi$ with $K<(1+\delta)g$ satisfies (i), since $f_4=W_m$ on weights $\le4$. It has $\mathbb E\chi(D)>(1-10\delta)g$ (S39222(c)), so for $\epsilon_0<1-10\delta$ it fails (ii) and is **outside** the class. It is no counterexample, and SG$_5$ does not imply $f_4$-growth through it. With the WLOG $10\delta\le\epsilon_0<\frac12$ this always holds.
- "$f_4$-stalls violate it" in the card should read "violate hypothesis (ii)".
- Whether TG$'$ itself implies $f_4$-growth is unknown, so "SG$_5$ does not ask for $f_4$-growth" means exactly this exclusion. ✓
- With a large $\epsilon_0\ge1-10\delta$ the class would contain $f_4$-stalls, and SG$_5$ would imply $f_4$-growth, which is open but allowed. No harm either way.

**Other restatement checks.**
- (4) Imitators: products (imitator)$\otimes$(optimal decomposition of $\Psi$) have $\ge\iota_4g=2g$ members, which is $\ge(1+\delta)g$ for $\delta\le1$ (referee 16). Under the WLOG $\delta\le\epsilon_0/10<\frac1{20}$ this holds. The check covers product imitators only, as written. ✓
- (5) $T\otimes T$, (6) uniformity, (7) barrier families ✓. For (7), S38253's window-size families violate (i) at weight 3 w.h.p., sub-families included (referee 14 §1.5).
- (8) $j=1$ via $\lambda(3)>\frac12$ ✓. See the split above for why this matters.

**Is the weight-5 tolerance the right one?** At a true stall, S39222 gives $\mathbb E\chi(D)<10\delta g$, so (ii) with $\epsilon_0\ge10\delta$ is exactly what the budget allows. Mixed families combining small residual with large $\chi$ at a few $J$ are allowed by (ii) and are not excluded by anything proved. This is a feature of the relaxation, and it is consistent with CG$_4\Rightarrow$SG$_5$.

**Verdict S39223: Correct with fixes** (conjecture, well posed with $m_0\ge5$; status `stated`; Description fixes 4).

### 1.5 S39224 (reduction)

**Forward, with constants.** Assume SG$_5$ with $(\delta,\epsilon_0,\epsilon,m_0)$ and put $\delta'=\min\{\delta,\epsilon_0/10\}>0$. Fix $m\ge\max\{m_0,5\}$, $j\ge1$, $\Psi=W_m^{\otimes j}\ne0$, $g=\chi(\Psi)$. Let $T$ be a $\rho_5$-family, $\Theta=\sum c_tt$, with $|T|<\min\{(1+\delta')g,m^{2+\epsilon}\}$.
- (i) holds: weights $\le4$ are among weights $\le5$.
- The unit identities give $|T|\ge g$ and $\sum\mu_t\le m(|T|-g)$. Then $\langle1_J|_C\Theta=W_m(1_J)\Psi=0$ for $|J|=5$, so S39222(a),(b) give $\mathbb E\chi(D)\le10(|T|-g)<10\delta'g\le\epsilon_0g$. So (ii) holds.
- SG$_5$ gives $|T|\ge\min\{(1+\delta)g,m^{2+\epsilon}\}\ge\min\{(1+\delta')g,m^{2+\epsilon}\}$, a contradiction. ✓
- So $\rho_5(m;W_m^{\otimes j})\ge\min\{(1+\delta')g,m^{2+\epsilon}\}$ for all $j\ge1$, in particular on the window of $\delta'$. That is S38646 with $(\delta',\epsilon,\max\{m_0,5\},r_0=5)$. ✓
- S38647 turns CG into TG$'$ with the same constants (referee 08: already for $m\ge m_0$), so S38190 holds with $(\delta',\epsilon,\max\{m_0,5\})$. S38191 gives S0023. ✓

**Converse.** A family with (i) has $\Theta=\sum c_tt$ agreeing with $W_m\otimes\Psi$ at all $|x|\le4$, so $|T|\ge\rho_4\ge\rho_{r_0}$ for $r_0\le4$ (more constraints, larger minimum). ✓ Two precisions:
- SG$_5$'s expectation needs $m\ge5$, so the conclusion should read "with $(\delta,\epsilon_0,\epsilon,\max\{m_0,5\})$" (fix 5).
- The hypothesis is CG$_{r_0}$ for **all** $j\ge1$, while S38646 has only the window. The two are equivalent up to $m_0$:

**Lemma (window suffices; PROVED here).** Let $r\ge1$, and suppose $\rho_r(m;W_m^{\otimes j})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for all $m\ge m_0$ and $1\le j\le J_m:=\frac{3\log_2m}{\log_2(1+\delta)}$, with $\epsilon\in(0,1]$. Then the same holds for all $j\ge1$ and all $m\ge\max\{m_0,2(1+\delta)\}$.

*Proof.*
- By S38647, TG$'$ holds: $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)\chi(W_m^{\otimes j}),m^{2+\epsilon}\}$ for $1\le j\le J_m$.
- Telescoping (induction on $j$, using $\min\{a\min\{b,c\},c\}=\min\{ab,c\}$ for $a\ge1$) gives $\chi(W_m^{\otimes(j+1)})\ge\min\{(1+\delta)^j\lceil m/2\rceil,m^{2+\epsilon}\}$ for $j\le\lfloor J_m\rfloor$.
- At $j=\lfloor J_m\rfloor$: $(1+\delta)^j>(1+\delta)^{J_m-1}=\frac{m^3}{1+\delta}$. So the first entry exceeds $\frac{m^4}{2(1+\delta)}\ge m^3\ge m^{2+\epsilon}$ for $m\ge2(1+\delta)$.
- $j\mapsto\chi(W_m^{\otimes j})$ is nondecreasing (apply $\langle e_1|$ on one block). So $g\ge m^{2+\epsilon}$ for every $j>\lfloor J_m\rfloor$.
- Every $\rho_r$-family has $\ge g$ members (unit identity), hence $\ge\min\{\cdot\}$. $\square$

Consequences:
- "CG$_4\Rightarrow$SG$_5$" in the card Description, the route §2 chain and the README holds with CG$_4$ exactly as S38646 defines it (window, $r_0=4$), and SG$_5$'s $m_0$ raised to $\max\{m_0,5,\lceil2(1+\delta)\rceil\}$.
- Likewise "capped TG$_3$ (all $j$)" in the chain may drop "(all $j$)".
- SG$_5$ itself is stated for all $j\ge1$. That is harmless: it implies its window form, and S39224 needs only the window of $\delta'$.

**Front matter.**
- `uses: [S39222]` omits S38647 and S38191, which the proof invokes (fix 5).
- `concludes: [S38646, S38190, S0023]` ✓: S38646 is concluded with $r_0=5$.
- The converse is a second implication, from the window-free form of CG$_{\le4}$ to S39223. It is not a front-matter reduction, since S38646 is "$\exists r_0$" and $r_0\ge5$ does not give SG$_5$. Keeping it in the Statement is fine; front matter cannot express it.

**Small sanity check of the direction of $\delta'$.** If $\epsilon_0\ge10\delta$, then $\delta'=\delta$, and SG$_5\Rightarrow$TG$'$ with the same $\delta$. If $\epsilon_0<10\delta$, the window lengthens ($\delta'<\delta$), and the conclusion is still TG$'$ with $(\delta',\epsilon)$, which is all S0023 needs. ✓

**Verdict S39224: Correct with fixes** (front matter `uses`; $m_0\ge5$ in the converse; the window remark).

### 1.6 Route §1.4 (attempts) and the §2 remark on polynomial cutoffs

**(α) labelled PROVED.** The hull-type part is proved:
- for $i\in S_t$ and $J\cap M_t\ne\emptyset$, $1_J\notin P_t$, so $(\langle e_i|-\langle1_J|)t=t_{e_i}\ne0$ ✓;
- for a two-point map with base $i\in M_t$, $Ft=\alpha Qt_x$, which is zero iff $x\notin P_t$ ✓.

The sentence on off-hull terms ("killed … iff the extended twist matches, which is the $2^{-r}$ scale") is a reading, not a proof. "No new rate" is a claim about the listed map families only. For RB's random stabilizer bras the stronger fact holds: the kill probability depends only on $r_t$ (S38331(i)), so incompleteness is invisible there (§1.1). Fix 6 relabels the off-hull sentence SKETCH.

**(β), (δ), Outcome.** No claim beyond Theorem 3; consistent. "Nothing forces the free data to vanish, to be coherent across terms, or to be killable" is a correct description of what is proved, not a proved negative statement.

**IC$_\theta$ remark (not carded).**
- $\mathbb EN_3\le\binom w3\sigma_3\le\frac{m^{3\theta}}6\sigma_3$ for $w\le m^\theta$, so $\sigma_3\le6\epsilon_0m^{-3\theta}g$ suffices ✓.
- IC$_\theta\wedge$SG$^{(\theta)}\Rightarrow$CG$_\theta$ via Theorem 3(b) at each odd $w\le m^\theta$ ✓ (it needs the weight-$w$ vanishing, which a $\rho_{\lceil m^\theta\rceil}$-family has).
- "CG$_\theta$ makes it vacuous" holds below the cap only: families with $\min\{\cdot\}=m^{2+\epsilon}\le|T|<(1+\delta)g$ may exist under CG$_\theta$. Harmless, since IC$_\theta$ is not carded.

**Answer to the wave-3 lead, as I read it.**
- Referee 14's channel (C) is real (S39221(c)).
- At fixed weight its total carrying capacity is $\binom w3\sigma_3\le\binom w3\Delta$ terms per point on average (S39222).
- So it cannot be *ignored* (it is of the order of the excess), but it can be *budgeted*. SG$_5$ is the statement that remains once it is budgeted.
- The line proves no gain law, and its outcome paragraph says so correctly.

## 2 Verdicts

| card | verdict | note |
|---|---|---|
| S39220 support code | **Correct** | (a)–(e) re-derived; converse (b) is exact ($S_t=S$, $B_t=B$); $E_M$ is the unique codimension-1 code; small case $m=4$. "Kills see incompleteness only at the unit rate" holds for the unit/two-point/weight-5 maps; for general product bras the reduction is to $\varphi_0$, and for RB incompleteness is invisible ($p_t$ depends on $r_t$ only) |
| S39221 pointwise determinacy | **Correct** | normal form re-derived; (a), (b) re-derived via the cube induction on $Q_K$; E1, E2, E3 checked on explicit $m=5$ instances; E1 needs $a\ne a'$ (implied by "weight 5"); "exactly" should be "only"; route list of free data not exhaustive (fourth type exhibited) |
| S39222 budget | **Correct with fixes** | (a)–(e) re-derived with constants; (b), (c) need $m\ge5$; (d) holds without $P_{t'}\subseteq O$; table rows $h=2$ (one or two $v$'s) and $h=4$ (determined inside one component) imprecise, bounds unaffected; "$O(\Delta)$ perturbation" is of the order of the excess, not negligible; SKETCH $O(1/\delta)$ right and sharp (converse proved) |
| S39223 Conj SG$_5$ | **Correct with fixes** (conjecture) | well posed with $m_0\ge5$; not a witness form; with $10\delta\le\epsilon_0$ (WLOG) SG$_5\iff$ TG$'$ $\wedge$ relaxed growth at high steps, surplus visible at $j=1$; never easier than TG$'$; not the smallest finishing statement (CG$_5$ is weaker); exact target of shadow arguments; $f_4$-stalls violate hypothesis (ii), not the conclusion |
| S39224 SG$_5\Rightarrow$CG$_5\Rightarrow$TG$'$; CG$_{\le4}\Rightarrow$SG$_5$ | **Correct with fixes** | constants $\delta'=\min\{\delta,\epsilon_0/10\}$, $\max\{m_0,5\}$ checked; `uses` should add S38647, S38191; converse needs $m_0\ge5$; window form of CG suffices for the converse (lemma §1.5, $m\ge2(1+\delta)$) |

No Statement is wrong and there is no Gap, so no new cards (S39300–S39329 unused).

Status recommendation:
- S39220, S39221 may go to `refereed`.
- S39222, S39224 may go to `refereed` after the Description and front-matter fixes.
- S39223 stays `stated`.
- Rounds 57–59 are not adopted; nothing goes into `ledger/` without the user's OK.

## 3 Fixes

Statements are untouched.

1. **S39220** (card Description; route Status (i), §1.1 Reading (2), hand-back):
   - "so kill counts see incompleteness only at the unit rate $\mu_t/m$" becomes "for the unit, two-point and weight-5 maps (§1.4(α)) the incompleteness-specific kills are at the unit rate $\mu_t/m$; under any product bra $\langle\varphi|_C\otimes G$ a hull-type term is killed iff its core is killed by $\varphi_0$; under RB's random stabilizer bras the kill probability depends on $r_t$ only (S38331(i)), so incompleteness is invisible there";
   - optionally note that the converse (b) is exact ($S_t=S$, $B_t=B$) and that $E_M$ is the unique codimension-1 code;
   - route Reading (1): "referee 14's three cases" becomes "referee 14's examples".
2. **S39221** (card Description and (c) wording; route §1.2 Readings (1), (3)):
   - in (c), "$a,a'\in S$" means distinct $a\ne a'$ (needed for the first example; the second and third need only $|S|\ge1$);
   - "the free weight-$\ge5$ data … live exactly at points meeting $\ge3$ of its missing units, or across components" becomes "can live only at points $x$ with $|x_{M_t}|\ge3$ outside $\bigcup_KQ_K$; points meeting $\ge3$ missing units inside one component are determined (Prop 2(b))";
   - route Reading (3): "the free data … are" becomes "include"; add the cross sign between a weight-3 codeword direction and a disjoint edge direction (§1.2 instance).
3. **S39222** (card Description; route §1.3 table, Readings, Status (iii); README row 17; hand-back):
   - add "$m\ge5$" to (b) and (c) (the expectation is over 5-subsets of $C$);
   - table, $h=2$ row: "$O_v$" becomes "$O_{v_k}O_{v_{k'}}$ (one factor if $k_0\in\{k,k'\}$)"; $h=4$ row: "free in general (E2, E3); determined when $J\cap M_t$ lies in one component of $G_t$";
   - after "only an $O(\Delta)$ perturbation" add: "of the same order as the excess $\Delta$ that a growth proof must detect ($\mathbb EN_3\le10\Delta$ at weight 5), so it cannot be ignored, only budgeted; SG$_5$ budgets it with $\epsilon_0\ge10\delta'$";
   - Reading (3): "becomes comparable to $g$ only at weights $\gtrsim\delta^{-1/3}$" should say "can become comparable … only at", since only the upper bound is proved;
   - §1.4(γ) (SKETCH): add the converse, so the order is exact: a uniform $l$-set with $l=\lfloor\epsilon'/\delta\rfloor$ is complete for all but $\epsilon'g$ terms in expectation (S38850(c)), so near-fullness forces a common complete set of size $\Theta(1/\delta)$ for most terms, and no more (random set systems). Constants in the construction: $\mu=\lfloor\delta m/4\rfloor$, $l\ge8/\delta$, $\delta m\ge8$.
4. **S39223** (card Description; route §2; README row 17; hand-back):
   - well-posedness: "take $m_0\ge5$ (the expectation in (ii) is over 5-subsets)";
   - add the split: "WLOG $10\delta\le\epsilon_0<\frac12$; then SG$_5\iff$ TG$'$ $\wedge$ growth of (i)+(ii)-families at every high step; the surplus includes $j=1$, where TG$'$ is a theorem (S37385) and SG$_5$ is open (implied by $\lambda(3)>\frac12$)";
   - check 3: "$f_4$-stalls violate it" becomes "violate hypothesis (ii) (for $\epsilon_0<1-10\delta$), so they lie outside the class; SG$_5$ does not imply $f_4$-growth through them";
   - route §2 and README: SG$_5$ is "the exact target of shadow arguments (those that read the free data of incomplete terms only through the budget S39222)", not "the smallest finishing statement"; CG$_5$ is weaker and also finishes;
   - check 4: product imitators only, and $\ge2g\ge(1+\delta)g$ needs $\delta\le1$ (automatic under the WLOG).
5. **S39224** (card front matter and Description; the Statement's "$m_0$" in the converse is harmless because SG$_5$ is only meaningful for $m\ge5$, so no new card):
   - `uses`: add S38647 and S38191;
   - Description: the converse's SG$_5$ constants should read $\max\{m_0,5\}$; add the window lemma of §1.5: CG$_{r_0}$ on the window implies it for all $j\ge1$ once $m\ge\max\{m_0,2(1+\delta)\}$, so "CG$_4\Rightarrow$SG$_5$" holds with CG$_4$ as S38646 defines it (and "capped TG$_3$ (all $j$)" may drop "(all $j$)").
6. **Route `17-incomplete-terms.md` §1.4(α):** the off-hull sentence ("killed by a two-point map across a codeword iff the extended twist matches, which is the $2^{-r}$ scale") is SKETCH; "no new rate" is scoped to the unit, two-point and weight-5 maps (for RB see fix 1).
7. **README row 17:** "Referee: file 19" becomes the verdict summary of the Hand-back below.

Proposed for carding by the coordinator (proved here, not carded because the brief limits referee cards to corrected statements):
- (W) *Window suffices for relaxed growth*: for every $r\ge1$, CG$_r$ on the window of $\delta$ implies the same inequality for all $j\ge1$ and $m\ge\max\{m_0,2(1+\delta)\}$ (§1.5).
- (Θ) *Common complete sets*: near-fullness forces, for every $\epsilon'>0$, a set $I$ of $\lfloor\epsilon'/\delta\rfloor$ units on which all but $\epsilon'g$ terms of a stall are complete; random set systems show $O(1/\delta)$ is the most it forces (§1.3; the random half stays SKETCH-level as a statement about set systems).

## Hand-back

Referee 19 of line 17 (incomplete terms), file `attacks/round59-bk-star/19-referee-17.md`. Every proof re-derived by hand. No Statement wrong, no Gap, no new cards (S39300–S39329 unused). No Bash, numerics, 2-adic depth or NORM-BASED step.
- **S39220 Correct.** Support code re-derived; converse exact; $E_M$ the unique codimension-1 code. Fix: "kills see incompleteness only at the unit rate" holds for unit/two-point/weight-5 maps. Under RB, incompleteness is invisible ($p_t$ depends on $r_t$ only).
- **S39221 Correct.** Normal form and cube induction on $Q_K$ re-derived. E1, E2, E3 checked on explicit $m=5$ instances (E1 needs $a\ne a'$). Free data can sit *only* (not "exactly") at points meeting $\ge3$ missing units outside the component flats. A fourth free type was found: a weight-3 codeword direction with a disjoint edge.
- **S39222 Correct with fixes.**
  - $\binom w3(K-g)$, $<10\delta g$ at a $W$-stall and $>(1-10\delta)g$ at an $f_4$-stall re-derived with constants. Needs $m\ge5$. (d) holds without $P_{t'}\subseteq O$.
  - Table rows $h=2$, $h=4$ are imprecise (an $h=4$ slice inside one component is determined); the bounds are unaffected.
  - "Only an $O(\Delta)$ perturbation" is of the order of the excess itself: it can be budgeted, not ignored.
  - The $O(1/\delta)$ SKETCH is right and sharp; the converse (a common complete set of $\Theta(1/\delta)$ units for most terms) is proved here.
- **S39223 Correct with fixes** (conjecture, stays `stated`).
  - Well posed once $m_0\ge5$; not a witness form.
  - WLOG $10\delta\le\epsilon_0<\frac12$, and then SG$_5\iff$ TG$'$ $\wedge$ relaxed growth at high steps. The surplus is visible at $j=1$ (TG$'$ proved there, SG$_5$ open). Never easier than TG$'$.
  - Not the smallest finishing statement: CG$_5$ is weaker and finishes. It is the exact target of shadow arguments.
  - $f_4$-stalls violate hypothesis (ii), not the conclusion, so SG$_5$ does not ask for $f_4$-growth.
- **S39224 Correct with fixes.** Chain CG$_4\Rightarrow$SG$_5\Rightarrow$CG$_5\Rightarrow$TG$'\Rightarrow$S0023 checked with $\delta'=\min\{\delta,\epsilon_0/10\}$ and $\max\{m_0,5\}$. Fixes: add S38647, S38191 to `uses`; converse needs $m_0\ge5$.
  - PROVED here: CG$_r$ on the window implies it for all $j$ once $m\ge2(1+\delta)$, so CG$_4$ as defined in S38646 suffices.
- Proposed for coordinator carding: (W) window lemma; (Θ) common complete sets of order exactly $1/\delta$.
- TG$'$, PBIL$_\eta$, CG$_\theta$ not proved; window unchanged.

New cards: none.
