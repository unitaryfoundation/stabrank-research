# Referee report on S41321

Card: `ledger/cards/S41321-stabilizer-code-capture-of-W-m-left-move-chi-delta-destruction-and-r-gg-d-barriers-corrected.md`
Proof sources: `attacks/round62-dicke-beyond-32-25/21-attacking-MVPR-exact-and-approx.md` (Section 1.4), `attacks/round62-dicke-beyond-32-25/24-referee-21.md` (Section 2.5).

## Clause (a)

**Correct.** Re-derived the proof of `21-...md` Prop. 1.5(a) (lines 248-257).

- $H_{\mathcal C}$ has order $2^{m-k_0}$; $Z_0=H_{\mathcal C}\cap(\pm\mathcal Z_m)$ is the kernel of $g\mapsto X(g)$, so $|Z_0|=2^c$, $\dim U=u=m-k_0-c$. Since $-I\notin Z_0$, $P_A=\mathbb E_{Z_0}h$ projects onto a nonempty affine flat $A$ of dimension $m-c=k_0+u$. Writing $H_{\mathcal C}=\bigsqcup_{a\in U}g_aZ_0$ gives $P_{\mathcal C}=2^{-u}\sum_a g_aP_A$.
- $a=0$: $\langle\hat W|P_A|\hat W\rangle=|A\cap\Lambda_1|/m\le(k_0+u+1)/m$ (units are affinely independent).
- $|a|\notin\{0,2\}$: $X^a$ sends every unit to weight $|a|\pm1\ne1$, so the term is $0$. $a=e_i+e_j$: only $e_i,e_j$ stay in $\Lambda_1$, so $|\cdot|\le 2/m$.
- Weight-2 vectors of $U$ form a graph whose components are cliques (closure under addition). The star vectors are independent, so $T=\sum(s_r-1)\le u$, and the edge count is $\sum\binom{s_r}{2}\le T(T+1)/2$.
- Hence $m\|P_{\mathcal C}\hat W\|^2\le 2^{-u}(k_0+u+1+T(T+1))$. Cases: $u=0$ gives $k_0+1$; $u=1$ gives $k_0/2+2$; $u=2$ gives $k_0/4+9/4$; $u\ge3$ gives at most $(k_0+4)/8+3/2$, using that $(k_0+u+1)2^{-u}$ decreases in $u$ and $\max_T T(T+1)2^{-T}=3/2$. All of these are $\le k_0+9/4$.
- Small cases. $m=3,k_0=0$: the plane state on $\{e_1,e_2,e_3,111\}$ gives $|\langle s|\hat W_3\rangle|^2=3/4=9/12$, which is equality. $m=4,k_0=1$, code $\langle X_1X_2,-Z_1Z_2Z_3,Z_4\rangle$: by hand, $\frac12(\frac34+\frac12)=\frac58\le\frac{13}{16}$. $m=1,2$ hold trivially, since the right side is $\ge1$.
- Side remarks. At $k_0=0$ the bound is $F_S(W_m)\le 9/(4m)$, which matches [[S39060]](ii) for $m\ge3$. The flat code $A=e_1+\mathrm{span}\{e_1+e_j:2\le j\le k_0+1\}$ has dimension $k_0$ and captures exactly $(k_0+1)/m$ for $k_0\le m-1$, so the bound is sharp up to $+5/4$ in the numerator.

## Clause (b)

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

## Clause (b)

(pending)

## Clause (c)

**Correct.**
- Since $2^b\ge m$, distinct labels $b(i)\in\mathbb F_2^b$ exist. Set $(z_j)_i=b(i)_j$. Then $\frac{I-\epsilon_jZ^{z_j}}{2}|e_i\rangle=|e_i\rangle$ if $(-1)^{b(i)_j}=-\epsilon_j$, and $0$ otherwise. Injectivity of $b$ leaves at most one $i$ per sign pattern $\epsilon$.
- The operators commute: they are all $Z$-type. If some $z_j=0$, $Z^0=I$ is still a Hermitian Pauli and the conclusion is unchanged.
- Since $W_m$ is defined only up to scale ([[S0004]]), "a single computational basis vector" means a scalar multiple of $|e_i\rangle$, and the rank is $\le1$ either way.
- Checked $m=2$ ($z_1=e_2$; the two branches give $e_2$ and $e_1$), $m=3$ (labels $00,01,10$; three branches give one unit each and one branch gives $0$), and $m=4$.
- The Statement leaves out the interpretive "wall" sentence of the proof file, which is right.

## Clause (d)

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

## Summary

- (a) Correct, (c) Correct, (d) Correct (proof completed by the referee along [[S41205]](a)), and the first sentence of (b) is Correct.
- The second sentence of (b) claims the shell argument "forces $r=\Theta(g_\delta)$ and hence $r>d$". The proof shows only the upper budget $r\le O(g_\delta)$, against $d=\Theta(ag_\delta^2/K^2)$ (or the multi-block analogue). That rules out assuming $r\le d$, but it gives no lower bound on $r$.
- Suggested successor wording: "only guarantees $r\le 2\lfloor g_\delta/4\rfloor$, which exceeds $d$ whenever $K\ge C\sqrt{ag_\delta}$ (resp. ...), so the argument needs `MVPR_\delta` with $r>d$". Also define $a,J,K,g_\delta,d$, and add [[S40680]] to `uses`.

Verdict: Gap (clause (b), second sentence: "forces $r=\Theta(g_\delta)$ and hence $r>d$" is not shown; the computation gives only the upper budget $r\le O(g_\delta)$ versus $d=\Theta(ag_\delta^2/K^2)$, with no lower bound on $r$)
