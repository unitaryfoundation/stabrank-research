# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s41321

## Referee report on S41321

Card: `ledger/cards/S41321-stabilizer-code-capture-of-W-m-left-move-chi-delta-destruction-and-r-gg-d-barriers-corrected.md`
Proof sources: `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` (Section 1.4), `attacks/round62-dicke-beyond-32-25/24-referee-21.md` (Section 2.5).

### Clause (a)

**Correct.** Re-derived the proof of `21-...md` Prop. 1.5(a) (lines 248-257).

- $H_{\mathcal C}$ has order $2^{m-k_0}$; $Z_0=H_{\mathcal C}\cap(\pm\mathcal Z_m)$ is the kernel of $g\mapsto X(g)$, so $|Z_0|=2^c$, $\dim U=u=m-k_0-c$. Since $-I\notin Z_0$, $P_A=\mathbb E_{Z_0}h$ projects onto a nonempty affine flat $A$ of dimension $m-c=k_0+u$. Writing $H_{\mathcal C}=\bigsqcup_{a\in U}g_aZ_0$ gives $P_{\mathcal C}=2^{-u}\sum_a g_aP_A$.
- $a=0$: $\langle\hat W|P_A|\hat W\rangle=|A\cap\Lambda_1|/m\le(k_0+u+1)/m$ (units are affinely independent).
- $|a|\notin\{0,2\}$: $X^a$ sends every unit to weight $|a|\pm1\ne1$, so the term is $0$. $a=e_i+e_j$: only $e_i,e_j$ stay in $\Lambda_1$, so $|\cdot|\le 2/m$.
- Weight-2 vectors of $U$ form a graph whose components are cliques (closure under addition). The star vectors are independent, so $T=\sum(s_r-1)\le u$, and the edge count is $\sum\binom{s_r}{2}\le T(T+1)/2$.
- Hence $m\|P_{\mathcal C}\hat W\|^2\le 2^{-u}(k_0+u+1+T(T+1))$. Cases: $u=0$ gives $k_0+1$; $u=1$ gives $k_0/2+2$; $u=2$ gives $k_0/4+9/4$; $u\ge3$ gives at most $(k_0+4)/8+3/2$, using that $(k_0+u+1)2^{-u}$ decreases in $u$ and $\max_T T(T+1)2^{-T}=3/2$. All of these are $\le k_0+9/4$.
- Small cases. $m=3,k_0=0$: the plane state on $\{e_1,e_2,e_3,111\}$ gives $|\langle s|\hat W_3\rangle|^2=3/4=9/12$, which is equality. $m=4,k_0=1$, code $\langle X_1X_2,-Z_1Z_2Z_3,Z_4\rangle$: by hand, $\frac12(\frac34+\frac12)=\frac58\le\frac{13}{16}$. $m=1,2$ hold trivially, since the right side is $\ge1$.
- Side remarks. At $k_0=0$ the bound is $F_S(W_m)\le 9/(4m)$, which matches [[S39060]](ii) for $m\ge3$. The flat code $A=e_1+\mathrm{span}\{e_1+e_j:2\le j\le k_0+1\}$ has dimension $k_0$ and captures exactly $(k_0+1)/m$ for $k_0\le m-1$, so the bound is sharp up to $+5/4$ in the numerator.

### Clause (b)

**First sentence: Correct.**
- $|0^m\rangle\perp\hat W_m$, so $\|\Psi_M\|^2=M^2+1$ and $\mathrm{cap}_1(\hat\Psi_M)\ge M^2/(M^2+1)\ge 1-1/M^2$. The last step is $M^4\ge M^4-1$. So $\chi_{1/M}(\hat\Psi_M)=1$, and $1/M\in(0,1)$ because $M>1$.
- By monotonicity in $\delta$, for every fixed $\delta\in(0,1)$ and every $M\ge1/\delta$, also $\chi_\delta(\hat\Psi_M)=1$, so the failure does not depend on $\delta$ moving.
- [[S0062]] at $\delta=1/2$: $\frac{3(1-1/4)}{8}=\frac{9}{32}$, as stated.
- "$X_u$ cannot be moved to the LHS" is justified in the only sense that matters: no general inequality of the form $\chi_\delta(\widehat{\Phi-\sum_{X_u}})\gtrsim\chi_\delta(\hat\Phi)-|X_u|$ holds, even for $|X_u|=1$. This is the step used for exact rank in [[S41205]](a) (`21-...md` line 288), and it is unavailable for $\chi_\delta$.

**Second sentence ("forces $r=\Theta(g_\delta)$ and hence $r>d$ whenever $K>\Theta(\cdots)$"): Gap (overstated).**
- What the computation proves (proof line 259, and the shell steps of [[S41203]]/[[S41205]]) is an upper budget only. Pigeonhole and averaging give $|M_{r^*}|,|X_u|\le\lfloor g_\delta/4\rfloor$, so $r\le g_\delta/2$, together with $d=\Theta(ag_\delta^2/K^2)$ (single-block) or $d=\Theta(Jm\,g_\delta^{1+1/J}/K^{1+1/J})$ (multi-block).
- From these, the budget exceeds $d$ exactly when $K\gtrsim\sqrt{ag_\delta}$, respectively $K\gtrsim(Jm)^{J/(J+1)}g_\delta^{1/(J+1)}$. I re-derived both exponents: $d<g\iff K^{1+1/J}>Jm\,g^{1/J}$.
- Nothing gives a lower bound $r\ge c\,g_\delta$: for a given decomposition, $X_u\cup M_{r^*}$ can be much smaller than the budget. So "forces $r=\Theta(g_\delta)$" and "hence $r>d$" claim more than is shown.
- The provable form: the argument can guarantee only $r\le O(g_\delta)$, so it cannot assume $r\le d$, and it needs `MVPR_\delta` in the $r>d$ regime, once $K$ exceeds the threshold.
- The sentence also uses $a,J,K,d,g_\delta$ and "Shell-$E_\infty$" without defining them in the Statement, and puts $\Theta$ inside the inequalities, so it is not a precise mathematical claim. [[S40680]] (the single-block shell) is not in `uses`.

### Clause (b)

(pending)

### Clause (c)

**Correct.**
- Since $2^b\ge m$, distinct labels $b(i)\in\mathbb F_2^b$ exist. Set $(z_j)_i=b(i)_j$. Then $\frac{I-\epsilon_jZ^{z_j}}{2}|e_i\rangle=|e_i\rangle$ if $(-1)^{b(i)_j}=-\epsilon_j$, and $0$ otherwise. Injectivity of $b$ leaves at most one $i$ per sign pattern $\epsilon$.
- The operators commute: they are all $Z$-type. If some $z_j=0$, $Z^0=I$ is still a Hermitian Pauli and the conclusion is unchanged.
- Since $W_m$ is defined only up to scale ([[S0004]]), "a single computational basis vector" means a scalar multiple of $|e_i\rangle$, and the rank is $\le1$ either way.
- Checked $m=2$ ($z_1=e_2$; the two branches give $e_2$ and $e_1$), $m=3$ (labels $00,01,10$; three branches give one unit each and one branch gives $0$), and $m=4$.
- The Statement leaves out the interpretive "wall" sentence of the proof file, which is right.

### Clause (d)

**Correct as an asymptotic conditional statement. The written proof is only a sketch; I completed it.**

The proof of (d) in `21-...md` (line 263) is invalid. It substitutes into [[S41205]](a), which moves $X_{x_*}$ to the LHS. The fix in `24-referee-21.md` §2.5 is three lines long. I completed it by rerunning the written proof of [[S41205]](a) (`21-...md` lines 282-290) with these changes:
- denominator $5$: $D_{\max}=\lfloor J(m(g/(5K))^{1/J}-1)\rfloor$ and $L_{\mathrm{sh}}=\lceil 5K/g\rceil\le 6K/g$, using $g\le\chi(\Phi)\le K$;
- $g=\chi_\delta(\hat\Phi)$ with $\Phi=W_m^{\otimes J}$ left unmodified;
- $X_{x_*}$ kept in $S_{\mathrm{mid}}$.

The checks:
- Averaging gives $|X_{x_*}|\le\lfloor g/5\rfloor$, because $(D_{\max}/J+1)^J\le m^Jg/(5K)$. Pigeonhole gives $|M_{r^*}|\le\lfloor g/5\rfloor$.
- So $2r+1\le4\lfloor g/5\rfloor+1\le g$. This holds for $g\ge5$, and for $g\le4$ it reads $1\le g$.
- The restricted LHS is a constant times $\delta_{x_*}\otimes\Phi$. Since $\chi_\delta$ is scale-free, `MVPR_\delta(\alpha)` ([[S41207]], with the same $\delta$) applies with $\Psi=\Phi$. Its hypotheses $w\ge d\ge2$ are obtained exactly as in [[S41205]](a).
- The result is $K\ge c\,d^\alpha/(\log_2 2Jm)^C$ with $d\gtrsim Jm\,g^{1+1/J}/K^{1+1/J}$. Hence $K\gtrsim((Jm)^\alpha/\log^C)^{1-\beta_J}g^{\beta_J}$ with $\beta_J=\frac{\alpha(J+1)}{\alpha(J+1)+J}$.
- Requiring $d\gg J$ gives $g\gg J^\alpha m^{-J/(J+1)}$. At $J=\lfloor m/16\rfloor$ this is $\Theta(m^{\alpha-1})$, because $m^{1/(J+1)}=\Theta(1)$.

(d.1):
- [[S39060]](ii) gives $F(W_m^{\otimes J})=(9/4m)^J$. Then [[S2305]](2) gives $12\sqrt{k\log_2 2k}\ge J\log_2(4m/9)+\log_2(1-\delta^2)$. If $k<X^2/(4\log_2X)$ with $X\asymp J\log m$, then $k\log_2 2k<X^2$. So $g_\delta=\Omega_\delta(J^2\log^2m/\log(Jm))$, which is $\Theta(m^2\log m)=\Theta(N\log N)$.
- This is $\gg m^{\alpha-1}$ for every $\alpha\le3$: at $\alpha=3$ the margin is the $\log m$ factor.
- As $J\to\infty$, $\beta_J\to\alpha/(\alpha+1)$, and the $O(1/J)$ corrections cost $N^{O(1/m)}=\Theta(1)$. This gives the exponent $\alpha\cdot\frac{1}{\alpha+1}+\frac{\alpha}{\alpha+1}=\frac{2\alpha}{\alpha+1}$ and the log exponent $\frac{\alpha-C}{\alpha+1}$, exactly as stated.
- $\frac{2\alpha}{\alpha+1}>\frac43\iff\alpha>2$, and it equals $\frac43$ at $\alpha=2$.

(d.2):
- At $\alpha=2$ the threshold is $\Theta(m)$, and $(Jm)^\beta=\Theta(m^{2\beta})\gg m\iff\beta>\frac12$.
- The bound becomes $(Jm)^{2/3}g^{2/3}(\log)^{-C/3}=N^{2(1+\beta)/3}/(\log N)^{C/3}$, and this beats $\frac43$ iff $\beta>1$.

Remark: (d) uses the *proof* of [[S40923]] (steps 2-3, with constants changed), not its Statement. That is acceptable only because the steps are written out in `21-...md` lines 284-288. The sketch in `24-referee-21.md` should be expanded into a written proof before this clause is marked refereed.

### Summary

- (a) Correct, (c) Correct, (d) Correct (proof completed by the referee along [[S41205]](a)), and the first sentence of (b) is Correct.
- The second sentence of (b) claims the shell argument "forces $r=\Theta(g_\delta)$ and hence $r>d$". The proof shows only the upper budget $r\le O(g_\delta)$, against $d=\Theta(ag_\delta^2/K^2)$ (or the multi-block analogue). That rules out assuming $r\le d$, but it gives no lower bound on $r$.
- Suggested successor wording: "only guarantees $r\le 2\lfloor g_\delta/4\rfloor$, which exceeds $d$ whenever $K\ge C\sqrt{ag_\delta}$ (resp. ...), so the argument needs `MVPR_\delta` with $r>d$". Also define $a,J,K,g_\delta,d$, and add [[S40680]] to `uses`.

Verdict: Gap (clause (b), second sentence: "forces $r=\Theta(g_\delta)$ and hence $r>d$" is not shown; the computation gives only the upper budget $r\le O(g_\delta)$ versus $d=\Theta(ag_\delta^2/K^2)$, with no lower bound on $r$)

# 02-referee-s41081

## Referee report: S41081

Card: `ledger/cards/S41081-continuous-norm-and-code-merging-barriers-for-mod-r-point-rank-corrected.md`
Proof sources: `attacks/round62-dicke-beyond-32-25/14-entangled-shell-E-infinity.md` (Prop. 1.6), `attacks/round62-dicke-beyond-32-25/18-referee-14.md` (Sec. 2.6).

Cards read (Statements): S0001, S0004, S0030, S0040, S2300, S40689, S40800 (and S40803's title).
Proof read: file 14, Section 1.4 (Proposition 1.6, first carded as S40925); file 18, Section 2.6.

### Clause (a)

1. **$\chi(\Psi_\varepsilon)\ge 2r$.** $W_{4r+2}=\varepsilon^{-1}(\Psi_\varepsilon-|0^{4r+2}\rangle)$, so
   $\chi(W_{4r+2})\le\chi(\Psi_\varepsilon)+1$. Scaling does not change $\chi$, and S0030 at $n=4r+2\ge 1$
   gives $\chi(W_{4r+2})=2r+1$. Hence $\chi(\Psi_\varepsilon)\ge 2r$ for every $\varepsilon>0$. Correct.
2. **Distance.** $\delta_{0^w}\otimes\Psi_\varepsilon=\delta_{0^w}\otimes|0^{4r+2}\rangle+\varepsilon\,\delta_{0^w}\otimes W_{4r+2}$.
   The second summand is orthogonal to the first, and $\|W_{4r+2}\|_2=\sqrt{4r+2}$ for the
   unnormalized indicator. The distance to the line is exactly $\varepsilon\sqrt{4r+2}$. Correct, and the
   card makes "unnormalized" explicit, as it must be for this constant.
3. **Approximate rank.** By S0040, $\chi_{\varepsilon'}(\psi)=\min\{M\ge1:\mathrm{cap}_M(\psi)\ge 1-\varepsilon'^2\}$.
   $\mathrm{cap}_1(\hat\Psi_\varepsilon)\ge|\langle 0^{4r+2}|\hat\Psi_\varepsilon\rangle|^2=1/(1+(4r+2)\varepsilon^2)$, which is
   $\ge 1-\varepsilon'^2$ once $\varepsilon^2\le\varepsilon'^2/((4r+2)(1-\varepsilon'^2))$ (any $\varepsilon$ if $\varepsilon'\ge1$).
   So $\chi_{\varepsilon'}(\hat\Psi_\varepsilon)=1\le r$ for $\varepsilon\le\varepsilon_0(\varepsilon',r)$. Correct; the order of quantifiers
   ("for every $\varepsilon'$, once $\varepsilon$ is small enough") is the one proved.
4. **"$1\le r$ middle term, $|S_F|=0$".** The approximant $\delta_{0^w}\otimes|0^{4r+2}\rangle$ is one stabilizer
   state on $F\cup R$ with $\dim\pi_F(\mathrm{supp})=0$. Correct.
5. **Barrier sentence.** What is proved: for every $r\ge1$ and every fixed $\varepsilon'>0$ there is $\Psi$ with
   $\chi(\Psi)\ge 2r$ and $\chi_{\varepsilon'}(\hat\Psi)\le r$. So the conclusion "$\chi_{\varepsilon'}(\hat\Psi)\le r$" never
   contradicts the hypothesis "$\chi(\Psi)\ge 2r$", and a mechanism whose only contradiction is that one
   cannot give any lower bound on $|S_F|$. If $\varepsilon'$ were allowed to depend on $\Psi$ (below its
   distance to rank-$r$ vectors), the example would not apply. The parenthetical "without
   target-specific approximate-rank lower bounds on $\Psi$" excludes exactly that case, so the sentence
   says no more than the example shows. Note: for this $\Psi_\varepsilon$, S40920(a)-type exact arguments
   still force $|S_F|\ge r+\lceil d/2\rceil$, which is why the barrier only covers approximation-only
   mechanisms, as stated.

Verdict on (a): Correct.

### Clause (b), operator bound

Re-derived. Let $H$ be the signed stabilizer group of $\mathcal C_a$ and $U:=X_F(H)\le\mathbb F_2^w$ (a subspace,
since $X$-parts of a group form a subspace). For $u\in U$ pick $P_u=\sigma X_F^uZ_F^{z}\otimes Q_R\in H$.
For $v\in\mathcal C_a$, $P_uv=v$ gives $v(x+u,\cdot)=\pm\sigma'(-1)^{z\cdot x}Q_R\,v(x,\cdot)$, so
$\|v(x+u,\cdot)\|_2=\|v(x,\cdot)\|_2$ ($Q_R$ unitary). Hence $\|v(x,\cdot)\|^2=2^{-\dim U}\|v|_{x+U}\|^2$.
Every $|w\rangle\in\mathcal S_{\mathrm{small}}$ is supported on $P_{\mathrm{small}}\times\mathbb F_2^{n_R}$ with
$|P_{\mathrm{small}}|\le\sum_s|\pi_F(\mathrm{supp}\,s)|\le r2^B$. Cauchy–Schwarz:
$|\langle w|v\rangle|^2\le\|w\|^2\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|^2\le\|w\|^2\,|P_{\mathrm{small}}|\,2^{-\dim U}\|v\|^2\le r2^{B-d_{\mathrm{eff}}}\|w\|^2\|v\|^2$.
(The coset bookkeeping is: $\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|^2=\sum_C|P_{\mathrm{small}}\cap C|2^{-\dim U}\|v|_C\|^2$ and
$|P_{\mathrm{small}}\cap C|\le|P_{\mathrm{small}}|$.) Taking sup over unit $w\in\mathcal S_{\mathrm{small}}$ and $v=P_{\mathcal C_a}x$ gives
$\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal C_a}\|_{\mathrm{op}}\le\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$.
Edge cases: duplicates in $S_{\mathrm{small}}$, $n_R=0$, $U=0$ (bound then $\ge1$, trivially true) all fine.
Small check: $w=1$, $n_R=0$, $\mathcal C_a=\mathbb C|+\rangle$ ($U=\mathbb F_2$, $d_{\mathrm{eff}}=1$), $S_{\mathrm{small}}=\{|0\rangle\}$
($r=1,B=0$): $\|\Pi P\|=|\langle 0|+\rangle|=2^{-1/2}=\sqrt1\,2^{(0-1)/2}$, so the bound is attained. Correct.

### Clause (b), R^3 example

$u_1,u_2,u_3$ are unit vectors; $\langle u_1|u_3\rangle=0$; $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$ (such $\theta$
exist: $\theta\in(0,\arcsin\frac15]$); and
$\cot\theta(1,0,0)-\csc\theta(\cos\theta,0,-\sin\theta)-(0,0,1)=(\cot\theta-\cot\theta,\,0,\,1-1)=0$. Correct.

Scope of the "does NOT bound" sentence. With $\mathcal S_{\mathrm{small}}=\mathrm{span}\,u_1$, $\mathcal A_{\mathrm{mid}}=\mathrm{span}\,u_2$,
$\mathcal A_{\mathrm{fat}}=\mathrm{span}\,u_3$, both norm inequalities hold ($0\le\epsilon$, $\sin\theta\le\frac15$), and adding
$\lambda(\cot\theta u_1-\csc\theta u_2-u_3)=0$ to any decomposition leaves the sum unchanged while
$\|v_{\mathrm{fat}}\|$ changes by $|\lambda|$; so the two inequalities by themselves imply no bound on $\|v_{\mathrm{fat}}\|$ in
terms of the total. That is what the sentence asserts ("bounding X and Y does NOT bound Z"), and the
example proves it. It does not show that an actual S2300 merging of stabilizer clusters realizes
this configuration; I checked that the naive realization with 1-dimensional codes is impossible
(a stabilizer state in the span of two orthogonal stabilizer states has overlap $0$, $2^{-1/2}$ or $1$
with each, never in $(0,\frac15]$), so a realization would need larger codes. The Statement does not
claim a realization, so this is a remark, not a defect. The undefined symbols $P_{\mathcal A_{\mathrm{mid}}}$,
$P_{\mathcal A_{\mathrm{fat}}}$ (projectors onto the merged mid/fat code spans) are only used in this
abstract sentence, so the abstract reading is the operative one.

Verdict on (b): Correct.

### Clause (c)

Notation: $L:=\log_2(2a)$, $S:=\sqrt{32KL}$, $s=\lfloor S\rfloor$, $q=\lceil(D^*+1)/s\rceil$.

1. **$q+1\le K$.** $S\ge\sqrt{32\cdot4\cdot3}=\sqrt{384}>19.5$, so $s\ge19$. $q<(D^*+1)/s+1\le(a-1)/19+1\le(K-1)/19+1$,
   and $(K-1)/19+2\le K$ iff $18K\ge37$, true for $K\ge4$. So $q+1<K$, in particular $q+1\le K$ and at
   least one term sits at $a-1$. Also $q\ge1$. Correct.
2. **Profile well-formed.** $(q-1)<(D^*+1)/s$ gives $d_{(q)}=(q-1)s\le D^*$; $d_{(q+1)}=D^*+1\le a-1$; the
   sequence is nondecreasing, in $[0,a-1]$, and has $K-q-1$ entries equal to $a-1$. Correct.
3. **Which $r$ are constrained.** $d_{(r)}\le D^*$ iff $r\le q$ ($d_{(q+1)}=D^*+1$, and $a-1>D^*$ since
   $D^*\le a-2$). Gaps: $s$ for $r\le q-1$; $D^*+1-(q-1)s\le s$ for $r=q$ (as $D^*+1\le qs$).
4. **Gap inequalities.** For $r\le q$:
   $S-\sqrt{32(K-r)L}=\sqrt{32L}\,r/(\sqrt K+\sqrt{K-r})\le\sqrt{32L}\,q/(\sqrt K(1+\sqrt{1-q/K}))$.
   Now $q/K<1/19+1/K\le 1/19+1/4<1/2$, so the denominator exceeds $\sqrt K(1+1/\sqrt2)$; and
   $\sqrt{32L}\,q<\sqrt{32L}(a-1)/s+\sqrt{32L}\le\sqrt K\cdot\frac{S}{s}+\sqrt{32L}$ (using $a-1<K$), with
   $S/s<S/(S-1)\le19.6/18.6<1.055$ and $\sqrt{32L/K}\le\sqrt{32\log_2(2K)/K}\le\sqrt{24}$ ($L\le\log_2(2K)$, and
   $\log_2(2K)/K$ decreases for $K\ge2$). So the difference is $<(1.055+4.899)/1.707<3.49<8\le2\log_2(2K)+2$.
   Hence $s\le S<\sqrt{32(K-r)L}+2\log_2(2K)+2$ for every constrained $r$. And $d_{(1)}=0$ satisfies the
   first inequality. This matches file 18's derivation (its "$20/19$" is my $S/s$ bound). Correct.
5. **Numerical spot checks.** $a=K=4$, $D^*=2$: $s=19$, $q=1$, profile $(0,3,3,3)$, only $r=1$
   constrained, gap $3$. $a=K=10^6$, $D^*=a-2$: $L\approx20.93$, $S\approx25880$, $q=39$,
   $S-\sqrt{32(K-39)L}\approx0.5$. Layer-2 example of file 18 ($a=10^6$, $K=10^{7.2}$, $D^*=31547$):
   $S\approx1.03\times10^5$, $q=1$, profile $(0,\,31548,\,a-1,\dots)$, fine. All consistent.
6. **One-dimensional $V$.** $V=\mathrm{span}\{1^a\}$ has $C(V)=[a]$, so $|C(V)|=a\ge a-1$. Correct.

7. **The closing sentence "Thus [[S40689]] alone does not bound average coordinate support".**
   This is the part I cannot accept as proved. S40689 has two layers: its main inequality
   ($|\{t:\dim P_t>D_1\}|\ge E'(w,w-d)$ for every admissible empty shell) and the "in particular"
   consecutive-gap law, which is the lossy consequence obtained by inserting only the known lower
   bound $E'\ge E_\infty(d)\ge d^2/(32\log_2(2d))$. The card checks the profile only against the gap
   law. Inside its ladder the shells $((r-1)s,\,rs-1]$ are empty, have $\Delta=s-1$,
   $d\approx S-3\log_2K$, and only $K-r\le K$ fat terms; the main inequality then needs
   $K-r\ge E'(w,w-d)$ with $d\approx\sqrt{32K\log_2(2a)}$. $E'$ and $E_\infty$ are not known to be that
   small. For instance, if $E_\infty(d)\ge d^2/(10\log_2(2d))$ (an open possibility; nothing in the cards
   I read excludes it, and file 18 notes the known constructions all have $K\ge d^2$), then at $K=a$
   and large $a$ the requirement fails: $d^2\approx32K\log_2(2K)$ and $\log_2(2d)\approx\frac12\log_2K$
   give $E\approx6.4K>K$. So the step-$s$ profile is not shown to be compatible with S40689 as a theorem,
   and "S40689 alone does not bound ..." does not follow from it. The one-dimensional example does not
   close this either: the card builds no configuration with the dimension and $|I_t^A|$ data of S40689
   that has large coordinate support.
   The non-implication is very likely true, and the repair is short. Either (i) weaken the sentence
   to "the consecutive-gap law of [[S40689]] alone does not bound ...", or (ii) use the step-1
   ladder $d_{(j)}=j-1$ ($1\le j\le D^*+2$), $d_{(j)}=a-1$ ($j>D^*+2$). There every admissible shell has
   $D_0\le D^*$, and $D_0+1\le D^*+1$ is an occupied dimension, so the main inequality holds
   vacuously. The gap law holds with gaps $1$, and when $K\ge2a$ at least $K/2$ terms have
   $P_t=O_A$, which has coordinate support $A$. (One would still need to assign $|I_t^A|$ and $g$ so
   that $D^*$ is the S40689 threshold. The card already treats $D^*$ as a free parameter, so this
   matches its own level of abstraction.)

Verdict on (c): every displayed arithmetic claim is Correct. The final non-implication sentence has a Gap.

### Summary

- (a): Correct, constants exact ($\varepsilon\sqrt{4r+2}$ for the unnormalized indicator, $\chi\ge 2r$ via S0030,
  $\chi_{\varepsilon'}=1$ via S0040). The barrier sentence is limited to approximation-only mechanisms, and
  the example proves exactly that.
- (b): Correct. The operator bound is re-derived and is attained in a 1-qubit case. The $\mathbb R^3$
  identity is exact. The "does NOT bound" sentence is an abstract non-implication about the two norm
  inequalities, which the example proves. No realization by actual S2300 clusters is claimed, and none
  is given.
- (c): Every arithmetic claim is correct: $q+1\le K$, the bridge profile, all gap-law inequalities with
  margin $3.49<8$, and $|C(\mathrm{span}\{1^a\})|=a$. The closing "Thus S40689 alone does not bound
  average coordinate support" is not established: the profile is checked against S40689's lossy
  gap-law corollary only, not its main $E'(w,w-d)$ inequality, which could fail for the step-$s$
  ladder if $E_\infty(d)$ is of order $d^2/\log d$ with a constant larger than $1/32$. Fix: say
  "the consecutive-gap law of S40689", or switch to the step-1 ladder (main inequality then vacuous,
  $\ge K/2$ terms equal to $O_A$ when $K\ge 2a$).

Verdict: Gap (clause (c), final sentence: the non-implication for S40689 as a whole is inferred from a profile checked only against its consecutive-gap corollary, not its main E'(w,w-d) inequality)

# 05-referee-s42130

## Referee report: S42130

Overall verdict: Correct

Referee: independent referee agent, 2026-12-02. Read only the card's Statement, its three proof files, the cards in `uses` (S0001, S0004, S0040, S0062, S2305, S39060, S40923) and S41207.

### Clause (a)

Verdict: Correct.

Proof checked: file 21, Proposition 1.5(a) (lines 248-257), which is the proof `README.md#03-successor-s42130` Section 1 points to.
- $H_{\mathcal C}$ has order $2^{m-k_0}$. The map $g\mapsto X(g)$ is a homomorphism $H_{\mathcal C}\to\mathbb F_2^m$ with kernel $Z_0=H_{\mathcal C}\cap(\pm\mathcal Z_m)$ of order $2^c$, so $u=\dim U=m-k_0-c$. Since $-I\notin Z_0$, $P_A=\mathbb E_{h\in Z_0}h$ projects onto the basis states of an affine flat $A$ with $\dim A=m-c=k_0+u$. The coset decomposition gives $P_{\mathcal C}=2^{-u}\sum_{a\in U}g_aP_A$. All correct.
- $|A\cap\Lambda_1|\le k_0+u+1$, because the unit vectors are affinely independent. Correct.
- For $a\ne0$, $g_a|e_k\rangle$ is a multiple of $|e_k+a\rangle$, which has weight $|a|\pm1$. So the term vanishes unless $|a|=2$. When $a=e_i+e_j$, only $k\in\{i,j\}$ contribute, so the term has modulus at most $2/m$. Correct.
- The weight-2 vectors of $U$ form a disjoint union of cliques, since $(e_i+e_j)+(e_j+e_\ell)=e_i+e_\ell$. The $T=\sum_r(s_r-1)$ star vectors are linearly independent, so $T\le u$. The number of edges is $\sum_r t_r(t_r+1)/2\le T(T+1)/2$. Correct.
- The bound is therefore $\frac1m\cdot\frac{k_0+u+1+T(T+1)}{2^u}$. I rechecked the four cases.
  - $u=0$: $k_0+1$.
  - $u=1$: $\frac{k_0}2+2$.
  - $u=2$: $\frac{k_0}4+\frac94$.
  - $u\ge3$: here $T(T+1)/2^T\le\frac32$ (the maximum, at $T=2,3$), and $(k_0+u+1)/2^u\le(k_0+4)/8$. This gives $\frac{k_0}8+2$.

  Each case is at most $k_0+\frac94$.
- The side remarks hold:
  - At $k_0=0$ the bound is $\frac9{4m}=F_S(W_m)$, by [[S39060]](ii) with $j=1$, $m\ge3$.
  - The code projecting onto the affine hull of $e_1,\dots,e_{k_0+1}$ is a computational-flat code. It has dimension $2^{k_0}$, needs $k_0\le m-1$, and captures exactly $\frac{k_0+1}m$. The gap to the bound is $\frac{5/4}m$.
- Edge cases: when $k_0=m$ or $m$ is small, the bound is $\ge1$ and holds trivially.

### Clause (b)

Verdict: Correct.

- First sentence:
  - $|0^m\rangle\perp\hat W_m$, so $\|\Psi_M\|^2=M^2+1$ and $\mathrm{cap}_1(\hat\Psi_M)\ge\frac{M^2}{M^2+1}$.
  - We need $\frac{M^2}{M^2+1}\ge1-\frac1{M^2}$, which is equivalent to $M^4\ge M^4-1$. This holds, so $\chi_{1/M}(\hat\Psi_M)=1$ by the definition in [[S0040]].
  - $M>1$ puts $1/M$ in $(0,1)$.
  - [[S0062]] at $\delta=\frac12$ gives $\frac{3\cdot(3/4)}8=\frac9{32}$, so $\chi_{1/2}(\hat W_m)\ge\frac9{32}\frac m{\log_2m+3}$. Correct.
- Second sentence (the new one):
  - Fix $\delta\in(0,1)$ and a candidate $A$. Take $\Phi=\hat W_m$, $\sigma=|0^m\rangle$, $c=-M$ with $M\ge1/\delta$.
  - Then $1-\mathrm{cap}_1\le\frac1{M^2+1}<\frac1{M^2}\le\delta^2$, so $\chi_\delta(\widehat{\Phi+c\sigma})=1$.
  - Meanwhile $\chi_\delta(\hat W_m)\ge\frac{3(1-\delta^2)}8\frac m{\log_2m+3}\to\infty$ ([[S0062]]). So $1\ge\chi_\delta(\hat\Phi)-A$ fails for large $m$.
  - The quantifiers are right: one counterexample for each $A$ suffices.
- Cosmetic: the parenthetical "$|X_u|=1$" uses shell notation that the card does not define. It means only that the subtracted term is one stabilizer state. This does not affect correctness.

### Clause (c)

Verdict: Correct.

- $b=\lceil\log_2m\rceil$ bits suffice to give the $m$ indices distinct labels $b(i)$. The rows $z_j$ define commuting Hermitian $Z$-type Paulis.
- $\frac{I-\epsilon_jZ^{z_j}}2|e_i\rangle$ equals $|e_i\rangle$ if $(-1)^{b(i)_j}=-\epsilon_j$ and $0$ otherwise. Since labels are distinct, at most one $i$ survives all $b$ factors.
- $m\ge2$ makes $b\ge1$.
- Cosmetic: if $|W_m\rangle$ is taken normalized ([[S0004]] defines it only up to a scalar), the surviving vector is $m^{-1/2}|e_i\rangle$ rather than $|e_i\rangle$. The rank claim $\le1$ is unaffected.

### Clause (d): common step bound

`README.md#03-successor-s42130` Section 3 reruns the proof of file 21's Theorem 1.6(a) (lines 282-290) with $g:=\chi_\delta(\hat\Phi)$ and shell threshold 5. I rechecked each change.

What the shell steps need from $g$:
- They use $g$ only through its numerical value and through $g\le K$.
- $g\le K$ holds: $\chi_\delta(\hat\Phi)\le\chi(\Phi)$, and contracting the $C$ register at a support point of $W_m^{\otimes J}$ gives $\chi(\Phi)\le K$.
- The contradiction hypothesis gives $g<c_1^{1/(1-\beta)}X\le X$ with $X=(Jm)^\alpha/(\log_2(2Jm))^C$. Hence $K<(Jm)^\alpha$ and $\lceil\log_2(2K)\rceil\le\alpha\log_2(2Jm)+1$, because $\alpha>1$.

The size parameter $\mathcal M$:
- Put $L_{\mathrm{sh}}=\lceil5K/g\rceil$. Then $L_{\mathrm{sh}}\le5K/g+1\le6K/g$, using $K\ge g$.
- With $\mathcal M=\frac{Jm\,g^{1+1/J}}{6\cdot5^{1/J}K^{1+1/J}}$, one has $Jm(g/(5K))^{1/J}=(6K/g)\mathcal M$ exactly.
- Substituting the contradiction bound $K<c_1X^{1-\beta}g^\beta$, with $1-\beta=\frac J{\alpha(J+1)+J}$, gives $\mathcal M>\frac{c_1^{-(1+1/J)}}{30}\big((Jm)^Jg^{J+1}(\log_2 2Jm)^{C(J+1)}\big)^{1/(\alpha(J+1)+J)}$. Here $6\cdot5^{1/J}\le30$.
- From $g\ge J^\alpha m^{-J/(J+1)}$ we get $(Jm)^Jg^{J+1}\ge J^{\alpha(J+1)+J}$, so $\mathcal M>\frac J{30c_1}\ge100J$.
- From $g\ge5$ and $\frac J{\alpha(J+1)+J}\ge\frac1{2\alpha+1}$ (equivalent to $J\ge1$), condition (iii) gives $\mathcal M>\max(40,100(\alpha\log_2(2Jm)+2))$.

The flat dimension $d$:
- $\Delta=\lfloor D_{\max}/L_{\mathrm{sh}}\rfloor\ge\mathcal M-\frac{J+1}6-1$.
- So $\mathcal M-d\le\frac76J+\frac16+\alpha\log_2(2Jm)+1<\frac{\mathcal M}{10}$.
- Hence $d\ge\frac9{10}\mathcal M\ge\frac{Jm\,g^{1+1/J}}{(100/3)K^{1+1/J}}$, so the constant $34$ is valid, and $d\ge36$.
- By concavity of $1-5^{-x}$ on $[0,1]$, $D_{\max}\le Jm-\frac45m-J$, which is stronger than the $\frac34m$ used in file 21. So $w>0$ and $w-d\ge\frac34m-1$ carry over.

Budgets:
- Pigeonhole over $L_{\mathrm{sh}}\ge5K/g$ shells gives $|M_{r^*}|\le\lfloor g/5\rfloor$.
- $(D_{\max}/J+1)^J\le m^Jg/(5K)$ bounds each thin term's hits on $\Lambda_1^{(J)}$. Averaging over the $m^J$ points then gives $|X_{x_*}|\le\lfloor g/5\rfloor$.
- So $r\le2\lfloor g/5\rfloor$ and $2r+1\le\frac45g+1\le g$ for $g\ge5$. Correct.

Applying `MVPR_delta(alpha)`:
- With $X_{x_*}$ kept on the right, the left side is $\delta_{x_*}\otimes\Phi$ up to a scalar, and $\Phi$ is unchanged. The scalar is irrelevant because $\chi_\delta$ is scale-free.
- So [[S41207]] applies with $\Psi=\Phi$, $w>d\ge2$ and $r$ middle terms. Terms that vanish or coincide after restriction only lower $r$.
- Thin terms outside $X_{x_*}$ must vanish on $F$, which is the collapse step. Unlike the left move of 1.6(a), it is not needed that terms in $X_{x_*}$ meet $F$ only at $x_*$.
- $\log_2(2d)\le\log_2(2Jm)$ since $d<w\le Jm$.

Closing the contradiction:
- With $e:=1+\alpha(1+1/J)=(1-\beta_{\alpha,J})^{-1}>\alpha+1$, the hypothesis gives $K^e<c_1^eXg^{\alpha(1+1/J)}$.
- [[S41207]] gives $K^e\ge\frac c{34^\alpha}Xg^{\alpha(1+1/J)}$.
- These contradict each other because $c_1^e\le c_1^{\alpha+1}\le c/34^\alpha$.
- So the step bound $K\ge c_1X^{1-\beta_{\alpha,J}}g^{\beta_{\alpha,J}}$ holds for $m\ge\max(16J,m_1)$ and $g\ge\max(5,J^\alpha m^{-J/(J+1)})$. Correct.

Caveat on what I could not check:
- The shell machinery itself is not reproduced in my reading list: the projection onto $O_C^{(J)}$, the definitions of $D_0$, $M_{\mathrm{thin}}$, $\Gamma_{x_*}$, the random-flat collapse and the Grassmann loss. It is the "Steps 2-3 of [[S40923]]" invoked by file 21's Theorem 1.6(a).
- I accepted it as inherited. [[S40923]] is refereed, its Description shows the threshold enters only as a parameter, and 1.6(a) was refereed Correct in `24-referee-21.md` Section 2.6.
- Changing the threshold from 4 to 5 alters only constants, which I rechecked above.

### Clause (d)(1)

Verdict: Correct.

The lower bound on $g$:
- [[S39060]](ii) gives $F(\hat W_m^{\otimes J})=(9/(4m))^J$, valid since $m\ge16$.
- [[S2305]](2) with $k=g$ gives $12\sqrt{g\log_2(2g)}\ge X:=J\log_2\frac{4m}9+\log_2(1-\delta^2)$, which is positive for large $m$.
- If $g<X^2/(C_2\log_2X)$ with $C_2\ge432$, then $\log_2(2g)\le2\log_2X+1\le3\log_2X$ and $g\log_2(2g)<X^2/144$, a contradiction.
- So $g=\Omega_\delta(X^2/\log X)$. With $J=\lfloor m/16\rfloor$ this is $\Theta(m^2\log m)=\Theta(N\log N)$, matching $J^2\log^2m/\log(Jm)$.

The hypothesis of the step bound:
- $m^{1/(J+1)}=2^{O(\log m/m)}=\Theta(1)$, so $J^\alpha m^{-J/(J+1)}=\Theta(m^{\alpha-1})=O(m^2)$ for $\alpha\le3$.
- Hence $g\ge\max(5,\cdot)$ for large $m$. Also $16J\le m$.
- The range $(\frac43,3]$ is exactly where the argument applies.

The exponent:
- $\beta_{\alpha,J}-\frac\alpha{\alpha+1}=\frac\alpha{(\alpha+1)(\alpha(J+1)+J)}=O(1/J)$.
- So $X^{1-\beta_{\alpha,J}}\ge X^{1/(\alpha+1)}N^{-O(1/J)}=\Theta(X^{1/(\alpha+1)})$, using $N^{O(1/J)}=2^{O(\log m/m)}$. Also $g^{\beta_{\alpha,J}}\ge g^{\alpha/(\alpha+1)}$, since $g\ge1$.
- This yields $K\ge\Omega_{\alpha,\delta}\big(N^{\frac{2\alpha}{\alpha+1}}(\log N)^{\frac{\alpha-C}{\alpha+1}}\big)$, as stated. $W_m^{\otimes J}\otimes W_m^{\otimes J}=W_m^{\otimes2J}$.

The comparison:
- $\frac{2\alpha}{\alpha+1}>\frac43\iff\alpha>2$, with equality at $\alpha=2$. Correct.
- The comparison with [[S40447]]'s exponent $4/3$ uses the form $(Jm)^{4/3}2^{-C_0\sqrt{\log}}$ quoted in file 21, line 292. I did not open [[S40447]]. This is a comparison remark only.

### Clause (d)(2)

Verdict: Correct.

The hypothesis of the step bound:
- At $\alpha=2$, $J^2m^{-J/(J+1)}=\Theta(m)$.
- The input is $g=\Omega_\delta((Jm)^\beta)=\Omega(m^{2\beta})$. It eventually exceeds $\max(5,\Theta(m))$ exactly when $2\beta>1$, matching the stated condition $\beta>\frac12$.

The exponent:
- $\beta_{2,J}=\frac{2(J+1)}{3J+2}>\frac23$ and $1-\beta_{2,J}=\frac13-O(1/J)$.
- As in (d)(1), $K\ge\Omega\big((Jm)^{2/3}(\log N)^{-C/3}g^{2/3}\big)=\Omega_{\beta,\delta}\big(N^{\frac{2(1+\beta)}3}/(\log N)^{C/3}\big)$.
- $\frac{2(1+\beta)}3>\frac43\iff\beta>1$. Correct.
- The conclusion is conditional on the hypothetical input. That is how the Statement words it ("feeding a general approximate-rank input"), so it is not a defect.

### Summary

- Overall verdict: Correct. Every clause is proved by the proof files together with the cited cards.
- (a), (b) and (c) are short, elementary, and checked line by line:
  - (a): the case analysis over $u$ and the clique count are exact.
  - (b): the new second sentence holds via $M\ge1/\delta$ and [[S0062]].
  - (c): it is an injective-labelling argument.
- (d) is the substantive change. Keeping $X_{x_*}$ on the right with threshold 5 makes $\Psi=\Phi$, and $2r+1\le g$ holds for $g\ge5$. The constants become $30$ and $34$, and the contradiction closes with $c_1^{\alpha+1}\le c/34^\alpha$. The inputs from [[S39060]](ii) and [[S2305]](2) give $g=\Theta_\delta(N\log N)$. The ranges $\alpha\in(\frac43,3]$ and $\beta>\frac12$ are exactly those that make the hypothesis $g\ge J^\alpha m^{-J/(J+1)}$ hold.
- One dependence is inherited rather than re-verified: the internal shell steps of [[S40923]] (file 14), which file 21's Theorem 1.6(a) also uses. My reading list excluded file 14.
- Cosmetic, no status impact:
  - "$|X_u|=1$" in (b) is undefined notation.
  - $|e_i\rangle$ in (c) is a scalar multiple of $|e_i\rangle$ when $W_m$ is normalized.
  - [[S40447]] is compared to in (d)(1) but is not in `uses`. It is already in `related`, which is enough for a comparison remark.

# 06-referee-s42131

## Referee report: S42131

Overall verdict: Correct

Referee: independent agent, 2026-12-02. Read: the card's Statement, the three proof files, and the cards S0001, S0004, S0030, S0040, S2300, S40689, S40800, S40803.

### Clause (a)

Verdict: **Correct.**

1. *Rank bound.* $W_{4r+2}$ is the unnormalized weight-1 indicator on $n=4r+2$ qubits; $\chi$ is scale invariant, so [[S0030]] (with [[S0004]]) gives $\chi(W_{4r+2})=\lceil(4r+2)/2\rceil=2r+1$. Since $W_{4r+2}=\varepsilon^{-1}(\Psi_\varepsilon-|0^{4r+2}\rangle)$ and $\chi$ is subadditive ([[S0001]]: concatenate decompositions), $2r+1\le\chi(\Psi_\varepsilon)+1$, i.e. $\chi(\Psi_\varepsilon)\ge 2r$, for every $\varepsilon>0$. Checked.

2. *Distance.* $\delta_{0^w}$ is a unit vector, $|0^{4r+2}\rangle\perp W_{4r+2}$ (disjoint supports), $\|W_{4r+2}\|_2^2=4r+2$. The orthogonal projection of $\delta_{0^w}\otimes\Psi_\varepsilon$ onto the line spanned by $\delta_{0^w}\otimes|0^{4r+2}\rangle$ is $\delta_{0^w}\otimes|0^{4r+2}\rangle$, and the residual is $\varepsilon\,\delta_{0^w}\otimes W_{4r+2}$, of norm $\varepsilon\sqrt{4r+2}\to 0$. Checked.

3. *Normalized approximate rank.* With $\chi_{\delta}$ from [[S0040]], $\mathrm{cap}_1(\hat\Psi_\varepsilon)\ge|\langle 0^{4r+2}|\hat\Psi_\varepsilon\rangle|^2=1/(1+\varepsilon^2(4r+2))$, which is $\ge 1-\varepsilon'^2$ as soon as $\varepsilon^2(4r+2)\le\varepsilon'^2/(1-\varepsilon'^2)$ (always, if $\varepsilon'\ge 1$). Since $\chi_\delta\ge 1$ by definition ($M\ge 1$), $\chi_{\varepsilon'}(\hat\Psi_\varepsilon)=1\le r$ for $\varepsilon$ small. Checked.

4. *The approximant.* $\delta_{0^w}\otimes|0^{4r+2}\rangle$ is one stabilizer state on $F\cup R$ with $\dim\pi_F(\mathrm{supp})=0$, so it is an admissible middle term; no fat term is used. Checked.

5. *The "Consequently" sentence.* This is a methodological (meta) statement, not a theorem with a formal hypothesis class. Its precise content, which is what items 1-3 establish, is: the exact hypothesis $\chi(\Psi)\ge 2r$ is compatible with $\chi_{\varepsilon'}(\hat\Psi)\le r$ for every $\varepsilon'>0$ (take $\Psi=\Psi_\varepsilon$ with $\varepsilon$ small). Hence a mechanism whose only route to a contradiction is to derive $\chi_{\varepsilon'}(\hat\Psi)\le r$ derives nothing contradictory from $\chi(\Psi)\ge 2r$, and so cannot yield a lower bound on $|S_F|$. Read this way the sentence follows. I note, without changing the verdict, that "proof mechanism" is not defined, so the sentence cannot be stronger than this reading.

Remark (not a defect). The barrier is stated at hypothesis $\chi(\Psi)\ge 2r$; $\chi(\Psi_\varepsilon)$ may be $2r$, so it does not directly address the hypothesis $\chi(\Psi)\ge 2r+1$ of MVPR. The card does not claim that.

### Clause (b)

Verdict: **Correct.**

1. *Coset-constancy.* $U_a:=X_F(H_{\mathcal C_a})$ is the image of the $X$-part map restricted to $F$, a subspace of $\mathbb F_2^w$ with $\dim U_a\ge d_{\mathrm{eff}}$. For $u\in U_a$ pick $P_u=\sigma_u X_F^uZ_F^{z_u}\otimes Q_{u,R}\in H_{\mathcal C_a}$. For $|v\rangle\in\mathcal C_a$, $P_u v=v$ gives $v(x+u,\cdot)=\sigma_u(-1)^{z_u\cdot x}Q_{u,R}\,v(x,\cdot)$, and $Q_{u,R}$ is unitary, so $\|v(x+u,\cdot)\|_2=\|v(x,\cdot)\|_2$. Hence $x\mapsto\|v(x,\cdot)\|_2^2$ is constant on each coset $C$ of $U_a$, equal to $2^{-\dim U_a}\|v|_C\|_2^2$. Checked.

2. *Support of the small span.* Each $\pi_F(\mathrm{supp}\,s)$ is an affine flat of dimension $\le B$, so $P_{\mathrm{small}}:=\bigcup_s\pi_F(\mathrm{supp}\,s)$ has $|P_{\mathrm{small}}|\le r2^B$, and every $|w\rangle\in\mathcal S_{\mathrm{small}}$ is supported in $P_{\mathrm{small}}\times\mathbb F_2^{n_R}$. Checked.

3. *Cauchy-Schwarz.* $|\langle w|v\rangle|^2\le\|w\|^2\sum_{x\in P_{\mathrm{small}}}\|v(x,\cdot)\|^2=\|w\|^2\sum_C|P_{\mathrm{small}}\cap C|\,2^{-\dim U_a}\|v|_C\|^2\le r2^{B-\dim U_a}\|w\|^2\|v\|^2$, using $|P_{\mathrm{small}}\cap C|\le r2^B$ and $\sum_C\|v|_C\|^2=\|v\|^2$. Then $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal C_a}\|_{\mathrm{op}}=\sup_{v\in\mathcal C_a,\,w\in\mathcal S_{\mathrm{small}},\,\|v\|=\|w\|=1}|\langle w|v\rangle|\le\sqrt r\,2^{(B-\dim U_a)/2}\le\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$. Checked (the bound is crude, as it uses $|P_{\mathrm{small}}\cap C|\le|P_{\mathrm{small}}|$, but correct).

4. *$\mathbb R^3$ identity.* $\langle u_1|u_3\rangle=0$; $\langle u_2|u_3\rangle=-\sin\theta$, so $|\langle u_2|u_3\rangle|=\sin\theta\le\frac15$; $\cot\theta\,u_1-\csc\theta\,u_2-u_3=(\cot\theta-\csc\theta\cos\theta,\ 0,\ \csc\theta\sin\theta-1)=(0,0,0)$. All three unit. Checked for every $\theta\in(0,\pi/2)$.

5. *What the identity proves.* Put $w_{\mathrm{small}}=\lambda\cot\theta\,u_1$, $v_{\mathrm{mid}}=-\lambda\csc\theta\,u_2$, $v_{\mathrm{fat}}=-\lambda u_3$ with the three lines as $\mathcal S_{\mathrm{small}},\mathcal A_{\mathrm{mid}},\mathcal A_{\mathrm{fat}}$: then $\|\Pi_{\mathcal S_{\mathrm{small}}}P_{\mathcal A_{\mathrm{fat}}}\|=0\le\epsilon$, $\|P_{\mathcal A_{\mathrm{mid}}}P_{\mathcal A_{\mathrm{fat}}}\|=\sin\theta\le\frac15$, the three pieces sum to $0$, and $\|v_{\mathrm{fat}}\|=|\lambda|$ is arbitrary. Adding this zero-sum to any decomposition shows that the two stated operator-norm inequalities, used as the only information on the three subspaces, imply no bound on $\|v_{\mathrm{fat}}\|_2$ in terms of $\|\Phi\|_2$. The missing control is the small-mid angle (here $\theta$), which neither inequality constrains. This is exactly the non-implication the clause asserts ("bounding ... does NOT bound ..."), and the clause names the $\mathbb R^3$ vectors as its witness.

Scope remark (not a defect). The witness is abstract Hilbert-space geometry: the lines are not realized as stabilizer codes, and the clause does not claim that some actual [[S2300]] code-merging decomposition of some $|0^w\rangle\otimes|\Phi\rangle$ has $\|v_{\mathrm{fat}}\|_2/\|\Phi\|_2$ unbounded. (For example, a $1$-dimensional stabilizer code is a stabilizer state, and $\cos\theta|a\rangle-\sin\theta|c\rangle$ with $\sin\theta\le\frac15$ and $|a\rangle\perp|c\rangle$ computational basis states is not one.) Read literally, as a non-implication from the two inequalities, the clause is proved; a reader must not cite it as a realized counterexample.

### Clause (c)

Verdict: **Correct.** (The proof in `14-...md` Proposition 1.6(c) is for the old, defective profile; the proof of the stated profile is `18-referee-14.md` Section 2.6, which I re-derived independently below.)

Notation: $L:=\log_2(2a)$, $S:=\sqrt{32KL}$, $s=\lfloor S\rfloor$, $q=\lceil(D^*+1)/s\rceil$. I take $K$ to be an integer (it indexes $d_{(1)},\dots,d_{(K)}$). Throughout $a\ge 4$, $K\ge a$, $0\le D^*\le a-2$.

1. *Size of $s$.* $KL\ge 4\cdot 3=12$, so $S\ge\sqrt{384}>19.59$, $s\ge 19$ and $S/s<(s+1)/s\le 20/19$.

2. *$q+1\le K$.* $1\le q<(D^*+1)/s+1\le(a-1)/19+1<K/19+1$, so $q+1<K/19+2\le K$ for $K\ge 3$. Moreover $q/K<1/19+1/K\le 1/19+1/4<0.31$, so $K-q>0.69K>0$.

3. *Profile is well defined and nondecreasing in $[0,a-1]$.* From $q-1<(D^*+1)/s$ we get $(q-1)s<D^*+1$, hence $d_{(q)}=(q-1)s\le D^*$, and all $d_{(j)}=(j-1)s\le D^*\le a-2$ for $j\le q$. Then $d_{(q)}\le D^*<D^*+1=d_{(q+1)}\le a-1=d_{(j)}$ ($j\ge q+2$). Also $d_{(1)}=0$. Checked.

4. *Which indices are constrained.* $d_{(r)}\le D^*$ exactly for $1\le r\le q$ (since $d_{(q+1)}=D^*+1$ and later entries are $a-1\ge D^*+1$). Gaps: $d_{(r+1)}-d_{(r)}=s$ for $1\le r\le q-1$; and $d_{(q+1)}-d_{(q)}=D^*+1-(q-1)s\in[1,s]$, using $qs\ge D^*+1$. So every constrained gap is $\le s\le S$.

5. *Gap inequality.* For $1\le r\le q$,
$$S-\sqrt{32(K-r)L}=\sqrt{32L}\,\frac{r}{\sqrt K+\sqrt{K-r}}\le\frac{qS}{K\,(1+\sqrt{1-q/K})}.$$
Now $qS<\big((a-1)/s+1\big)S\le\frac{20}{19}(a-1)+S$, so $qS/K<\frac{20}{19}+\sqrt{32L/K}\le\frac{20}{19}+\sqrt{32\cdot\frac34}=\frac{20}{19}+\sqrt{24}<5.95$, using $L/K\le\log_2(2a)/a\le 3/4$ for $a\ge 4$ (the function $\log_2(2a)/a$ decreases for $a\ge 2$). With $q/K<0.31$ the denominator is $>1.83$, so the difference is $<3.3$. (Referee 18's cruder $q<K/2$ gives $<3.5$; same conclusion.) Since $K\ge 4$, $2\log_2(2K)+2\ge 8$. Hence for every constrained $r$,
$$d_{(r+1)}-d_{(r)}\le s\le S<\sqrt{32(K-r)L}+3.3<\sqrt{32(K-r)L}+2\log_2(2K)+2.$$
Checked for all $a\ge 4$, $K\ge a$, $0\le D^*\le a-2$. Spot checks: $a=K=4$ ($s=19$, $q=1$, profile $0,D^*+1,3,3$, one constrained gap $D^*+1\le 3$); $a=K=10^6$ ($s\approx 25879$, $q\le 39$, difference $\approx 0.5$).

6. *First-term inequality.* $d_{(1)}=0\le S+\log_2K+2$. Checked.

7. *Count at $a-1$.* Entries $q+2,\dots,K$ give $K-q-1\ge 0$ terms at $a-1$ (by item 2, $K-q-1>\frac{18}{19}K-2$). Checked.

8. *"Moreover".* $V=\mathrm{span}\{1^a\}$ has $\dim V=1$ and $|C(V)|=a\ge a-1$. Checked. (Within $O_A$, direction spaces lie in the even-weight space; for odd $a$ one can use $1^{a-1}0$, support $a-1$; the clause only asks for $V\le\mathbb F_2^a$, so this is immaterial.)

9. *The inequalities listed are exactly the "in particular" part of [[S40689]].* Compared word for word: $d_{(1)}\le\sqrt{32K\log_2(2a)}+\log_2K+2$, and $d_{(r+1)}-d_{(r)}\le\sqrt{32(K-r)\log_2(2a)}+2\log_2(2K)+2$ for every $r$ with $d_{(r)}\le D^*$. In [[S40689]], $D^*$ is determined by the decomposition (via $\sum|I_t^A|<ag$, and $D^*\ge\lceil ag/K\rceil-2$); clause (c) treats $D^*$ as a free parameter in $[0,a-2]$. That is legitimate for a non-implication about the gap law in isolation (any $D^*\ge 0$ is compatible with $D^*\ge\lceil ag/K\rceil-2$ for suitable $g\ge 1$, e.g. $g\le K/a$), and the clause states only that the listed inequalities hold.

10. *Final sentence.* "The consecutive-gap law of [[S40689]] alone does not bound average coordinate support." Justified: the profile meets every gap-law inequality, and its $K-q-1$ entries at $a-1$ are dimension-$(a-1)$ flats in $O_A$, i.e. $P_t=O_A$ with direction space the even-weight space, whose coordinate support is all of $A$; together with item 8 (low-dimensional terms can also have support $\ge a-1$), one can assign flats to the profile with average coordinate support $\ge(K-1)(a-1)/K$, linear in $a$, which is not $\le a^{1-\eta}$ for large $a$. So no upper bound on average coordinate support of the [[S40800]]/[[S40803]] type follows from the gap-law inequalities alone. The sentence is now restricted to the gap law, so the main inequality $|\mathrm{fat}|\ge E'(w,w-d)$ of [[S40689]], which the profile was not checked against, is correctly excluded. The non-implication is about dimension data, not about realized decompositions of $W_a\otimes\Phi$; the word "alone" carries that, and the card's Description says so.

### Summary

- (a) Correct: $\chi(\Psi_\varepsilon)\ge 2r$ from [[S0030]] and subadditivity; distance $\varepsilon\sqrt{4r+2}$; $\chi_{\varepsilon'}(\hat\Psi_\varepsilon)=1$ for small $\varepsilon$ ([[S0040]]). The "Consequently" sentence is informal but its precise content (exact rank $\ge 2r$ is compatible with approximate rank $\le r$) is established.
- (b) Correct: coset-constancy of fibre norms under $X_F(H_{\mathcal C_a})$ plus Cauchy-Schwarz gives $\sqrt r\,2^{(B-d_{\mathrm{eff}})/2}$; the $\mathbb R^3$ identity is exact. The non-implication is abstract geometry, not a realized stabilizer-code example; the statement does not claim more.
- (c) Correct: for all $a\ge 4$, $K\ge a$, $0\le D^*\le a-2$, I re-derived $s\ge 19$, $q+1\le K$, monotonicity, that the constrained indices are $r\le q$ with gaps $\le s$, and $S-\sqrt{32(K-r)\log_2(2a)}<3.3<8\le 2\log_2(2K)+2$. The narrowed last sentence follows from the profile and from the fact that dimension-$(a-1)$ flats in $O_A$ have full coordinate support.

No clause has a gap or error. Overall verdict: **Correct**.
