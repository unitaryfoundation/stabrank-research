# Route 04 (round 24): global attack using the $k=5$ slack

Status: DONE (2026-09-29); see Hand-back. New: 2-adic closure theorem for exact decompositions (Thm 4.2), leakage split (Thm 7.1), conditional ladder theorem under multi-flat GPC (Thm 7.4); squaring, per-piece, certificate and restriction routes capped with proofs. No unconditional robust superquadratic bound.

Pure reasoning; Read/Write/Edit only. Labels: **Proved** (full proof here, or a one-line reduction to a refereed round-23 item), **Sketch**, **Conjecture**, **Refuted**.

Notation (as in round 23): $N=\binom n5$, $\Lambda=\Lambda_5$, $D=N^{-1/2}\mathbf 1_\Lambda$, $F=\rho_5/N$ with $\rho_5\approx584$, $B_5(d)=\binom d{\le5}$, $\omega(d)=\min(\rho_5,B_5(d)^22^{-d})$. An approximant is $f=\sum_{l\le M}c_ls_l$ with $\lVert f-D\rVert\le\delta$, $s_l$ unit stabilizer states on flats $A_l$ of dimension $d_l$, $a_l=\langle s_l,D\rangle$, so $\lvert a_l\rvert^2=\lvert A_l\cap\Lambda\rvert^22^{-d_l}/N\le\omega(d_l)/N$. $G$ is a Gram matrix, $\kappa_U(W)=\sup_{0\ne f\in W}\lVert f\rVert_{1,\Lambda\setminus U}^2/\lVert f\rVert^2$ (route 37), $\kappa=\kappa_\emptyset$, and $\Gamma_V(x)=\lVert P_V\delta_x\rVert^2$ is the point capture of a subspace $V$.

## 0. Summary

- **Section 1, the slack as four tolerances.** The cleanest: at $k=5$ an approximant of rank $M\le n^{2+\epsilon}$ must be ill-conditioned below $n^{-3+\epsilon}$ in **every** stabilizer basis of its span (at $k=3$: below $n^{-1+\epsilon}$).
- **Section 2, squaring is not a lower-bound engine.** A phase-free $L^1$ argument for nonnegative combinations must prove $\chi(D^n_5)\ge n^{4+}$ (hence $\chi(T^{\otimes m})\ge m^{4+}$): harder than the goal. Positivity of $cc^\ast$ gives exactly the phase-blind $\kappa$ problem, up to a factor $1/2$ in capture (Proved).
- **Section 3, per-piece $a=2$ statements are Refuted** in any presented basis (an $(n+1)$-piece chain tiling defeats every subexponential loss). For equal-dimension families only the $E(6)$ gadget constrains them, and it allows exponent $2.137<5/2$.
- **Section 4, NEW: a 2-adic closure theorem for exact decompositions (Proved).** Exact decompositions of $\mathbf 1_{\Lambda_5}$ whose high pieces have bounded 2-adic denominators need $\Omega((n/\log n)^5)$ terms; denominators up to $2^{(T-5\log_2n)/5}$ above some $T\le n^{3/5-\epsilon}$ still force $n^{2+5\epsilon}$. The $T$-transfer needs only the exact rank.
- **Section 5, certificates and Fourier arguments** only bound $\lVert c\rVert_1$; $\sqrt{\xi(D)}=\Theta(\sqrt N)$.
- **Section 6, random restriction** gives a one-shot inequality that cannot gain; all transfers preserve $\beta/k$.
- **Section 7, leakage split (Proved):** $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\mathcal L_U(V_H)\,\kappa(V_H)}$. An $a=2$ bound for pure high spans forces polynomial leakage at $k=5$, nothing at $k=3$. Under a multi-flat point-capture conjecture (GPC, the multi-flat form of 39's weak form $\sigma<\infty$), a cheap approximant must contain a crowded dimension ladder across $[C\log n,n^{3/5-2\epsilon}]$ (conditional theorem).
- **Section 8:** the weakest sufficient statements, comparison with $k=3$, and barriers.

---

## 1. What the slack buys: four tolerances

**Proposition 1.1 (coefficient/conditioning form). Proved.** Let $f=\sum_{l\le M}c_ls_l$ be a $\delta$-approximant of $D=D^n_k$, $\delta<1$. Then
$$\lVert c\rVert_2^2\sum_l\lvert a_l\rvert^2\ \ge\ (1-\delta)^2,\qquad\text{hence}\qquad \frac{M_{\le T}\,\rho_k+M\,\omega(T)}{N}\cdot\frac{(1+\delta)^2}{\lambda_{\min}(G)}\ \ge\ (1-\delta)^2$$
for every $T$, where $M_{\le T}$ is the number of pieces of dimension $\le T$ and $G$ is the Gram matrix of the $s_l$ (assumed independent). In particular, if the span $V$ of the approximant has *some* stabilizer basis with $\lambda_{\min}(G)\ge M^{-\gamma}$, then $M^{1+\gamma}\ge c\,N/\rho_k$, i.e. $M\ge n^{k/(1+\gamma)-o(1)}$.
- At $k=5$ this is superquadratic iff $\gamma<3/2$. At $k=3$ iff $\gamma<1/2$.
- Equivalently: **every stabilizer basis of the span of a $\delta$-approximant of $D^n_5$ with $M\le n^{2+\epsilon}$ terms has $\lambda_{\min}\le C\rho_5M/N=O(n^{-3+\epsilon})$** (at $k=3$: $O(n^{-1+\epsilon})$).

*Proof.* Re-express $f$ in the chosen basis (this changes $c$ but not $f$). $1-\delta\le\lvert\langle D,f\rangle\rvert=\lvert\sum_lc_la_l\rvert\le\lVert c\rVert_2(\sum_l\lvert a_l\rvert^2)^{1/2}$. Then $\lVert c\rVert_2^2\le\lVert f\rVert^2/\lambda_{\min}(G)\le(1+\delta)^2/\lambda_{\min}$, and $\lvert a_l\rvert^2\le\omega(d_l)/N$, where $\omega$ is nonincreasing beyond $d\approx18$ and bounded by $\rho_k$ everywhere; split the sum at $T$. For the corollary use $\sum_l\lvert a_l\rvert^2\le M\rho_k/N$. $\square$

*Reading.* This is the target-relative form of straightening (the paper's `thm:straighten`, agent 05's route). The $k=5$ slack is that **polynomial ill-conditioning up to $M^{-3/2+\eta}$ is free**. Examples now covered outright at $k=5$ but not at $k=3$:
- the dependent-triple star (route 33), $\lambda_{\min}\approx3/(p+7)$, and general-phase stars $\lambda_{\min}\ge1/(4(p+3))$ (referee 38), i.e. $\gamma=1$;
- tensor towers, $\gamma\ge\beta^\ast=1.0458$ (giving $n^{2.444}$ if they were the worst case);
- any family whose re-based Gram decays polynomially (route 28 Props 4.1-4.3).

What it does not cover: spans that are super-polynomially ill-conditioned in every stabilizer basis, i.e. exactly (R\*\*). Universal (target-free) versions are BG-hard by fattening (route 05, Part 3), so the *target* must enter through the $\omega(d_l)$ weights: high pieces may be exponentially ill-conditioned (route 05 Prop 2.5(ii)); only the low pieces need $n^{-3}$.

**Proposition 1.2 (leakage form of the junk dichotomy). Proved.** Fix $T$, let $U$ be the union of the supports of the pieces of dimension $\le T$, $\mathrm{Cov}=\lvert\Lambda\cap U\rvert$, and $\phi_H$ the high part of the approximant. If $\mathrm{Cov}\le N(1-\delta)^2/16$ and the high pieces satisfy $\sum_{l\in H}\lvert c_l\rvert a_l2^{-d_l/2}\sqrt N<(1-\delta)/2$ (no exponentially large high coefficients, route 05 Prop 2.3 case (B) excluded), then $y=\phi_H\in V_H$ satisfies
$$\frac{\lVert\mathbf 1_{U^c}y\rVert^2}{\lVert y\rVert^2}\ \le\ \frac{C\,\mathrm{Cov}}{N}\ \le\ \frac{C\,M\,B_k(T)}{N}.$$
At $k=5$, $M\le n^{2+\epsilon}$, $T=C'\log n$: a vector of the high span with leakage $\le n^{-3+\epsilon}\mathrm{polylog}$ off a polynomial-size set $U$. At $k=3$: leakage $\le n^{-1+\epsilon}\mathrm{polylog}$.

*Proof.* Route 05 Prop 2.3 case (A) gives $\lVert\phi_L\rVert\ge\frac{1-\delta}2\sqrt{N/\mathrm{Cov}}\ge2(1+\delta)$ (by the hypothesis on $\mathrm{Cov}$). Off $U$ the low part vanishes, so $\mathbf 1_{U^c}\phi_H=\mathbf 1_{U^c}f$ has norm $\le1+\delta$, while $\lVert\phi_H\rVert\ge\lVert\phi_L\rVert-\lVert f\rVert\ge\frac12\lVert\phi_L\rVert$. Divide. $\square$

**Tolerance table (all Proved as implications; the "k=5" column is what an adversary must beat).**

| quantity | needed to exclude $M\le n^{2+\epsilon}$ at $k=3$ | at $k=5$ | source |
|---|---|---|---|
| capture exponent $a$ in $\mathrm{cap}_M\le CM^aF$ | $a<3/2$ | $a<5/2$ | brief |
| $\lambda_{\min}$ of some stabilizer basis of the span | $\ge n^{-1+\epsilon}$ | $\ge n^{-3+\epsilon}$ | Prop 1.1 |
| low/high angle $1-\cos\theta$ at $T=C\log n$ | $\ge n^{-1+2\epsilon}$ | $\ge n^{-3+2\epsilon}$ | 05 Cor 2.4 |
| leakage of the high span off $U$ ($T=C\log n$) | $>n^{-1+\epsilon}$ | $>n^{-3+\epsilon}$ | Prop 1.2 |
| pure coverage threshold for dimensions | $n^{1/3-\epsilon}$ | $n^{3/5-\epsilon}$ | 05 Cor 1.3 |

**Remark 1.3 (the zoo's exponents do not grow with $k$). Proved for the listed families.** Kerdock-dual clusters ($a=2$ on flats), the $E(6)$ gadget ($\sigma\ge2.137$), tensor towers ($\beta^\ast$) and the Z4 ladder are $k$-independent constructions, and tensoring preserves capture exponents ($\mathrm{cap}$, $M$ and $F$ all multiply). Since `writeup/dicke` gives $D^n_k$ $T$-count $\tilde O(kn)$ for every fixed $k$, **any universal polynomial amplification bound $\mathrm{cap}_M(D^n_k)\le C_kM^a\,\mathrm{polylog}\,F$ with $a$ independent of $k$ gives $\chi(T^{\otimes m})=\tilde\Omega(m^{2+\eta})$ at $k=\lfloor2a\rfloor+1$.** So "$\sigma<\infty$-type" (qualitative, polynomial) statements are what the programme needs in the limit; $k=5$ fixes the quantitative threshold $a<5/2$, which the known single-flat exponent $2.137$ respects. (The user fixed $k=5$; this is only a remark on robustness of the choice.)

*Caveat (coordinator note from agent 01, adopted).* The converse direction is not symmetric: near-full families (hyperplanes, codimension $O(\log n)$) are handled by the coset lemma (47 Thm 4.2/4.4, Thm 5.2(1)), which bounds capture by a *constant* $\Gamma$ and is $k$-blind. So every global proof must contain either 47.1($\epsilon<1/2$) or a new layer-sensitive ingredient for near-full families; the slack $a<5/2$ is invisible there. Also, "$\kappa_U\le M^{5/2-\eta}$" at $M=n^{2+\epsilon}$ just says $\kappa_U=o(N)$. The mechanisms below are judged with this in mind: Section 6's conditional theorem uses a $k$-blind point-capture hypothesis (which contains 47.1) plus the $k$-sensitive coverage range, and nothing else.

---

## 2. Squaring and positivity

Route 42 Thm 2.3: $\lvert f\rvert^2=\sum_{l,m}c_l\bar c_m\,s_l\bar s_m$ is a combination of $\le M^2$ stabilizer states ("intersected-support phases"), pointwise nonnegative, and $\lVert\lvert f\rvert^2-\mathbf 1_\Lambda/N\rVert_1\le\lVert f-D\rVert\,\lVert f+D\rVert\le\delta(2+\delta)$.

Note first that **every** stabilizer state $t$ is an intersected-support product: $t=2^{n/2}\,t\cdot\overline{u}$ with $u=2^{-n/2}\mathbf 1$ the uniform state. So "combinations of intersected-support phases" are just combinations of stabilizer states; the only extra structure of $\lvert f\rvert^2$ is (i) pointwise nonnegativity and (ii) the coefficient matrix $cc^\ast$ is positive semidefinite of rank one.

**Definition.** For $\epsilon\ge0$ let $R_+(\epsilon)$ be the least $R$ such that some $g=\sum_{r\le R}b_rt_r$ ($t_r$ stabilizer states, $b_r\in\mathbb C$ arbitrary) is pointwise $\ge0$ and $\lVert g-\mathbf 1_\Lambda/N\rVert_1\le\epsilon$. ("Phase-free $L^1$ rank with positivity.")

**Proposition 2.1 (the phase-free $L^1$ route is harder than the goal). Proved.**
- (a) $R_+(3\delta)\le\chi_\delta(D^n_5)^2$ (squaring) and $R_+(\epsilon)\le R_+(0)\le\chi(D^n_5)$ for all $\epsilon\ge0$.
- (b) Hence any proof of $R_+(\epsilon)\ge n^{4+2\eta}$, for any $\epsilon\ge0$, proves the **exact** bound $\chi(D^n_5)\ge n^{4+2\eta}$, and through the transfer (`writeup/dicke`, $T$-count $\tilde O(n)$) $\chi(\ket T^{\otimes m})\ge m^{4+2\eta-o(1)}$.
- (c) The squaring route delivers only $\chi_\delta(D^n_5)\ge\sqrt{R_+(3\delta)}$, i.e. it needs a statement of exponent $4+2\eta$ to deliver $2+\eta$. At $k=5$ this is the ratio $\beta/k=4/5$ for $R_+$ against $2/5$ for $\chi_\delta$.

*Proof.* (a) Squaring as above. For the second: an exact decomposition $D=\sum_{r\le\chi}b_rt_r$ gives $g=N^{-1/2}D=\mathbf 1_\Lambda/N$ exactly, nonnegative, with $\chi$ terms; and $R_+$ is nonincreasing in $\epsilon$. (b) From (a), $n^{4+2\eta}\le R_+(\epsilon)\le\chi(D^n_5)$. (c) Immediate from (a). $\square$

So a phase-free nonnegative-$L^1$ argument, if it ignores the rank-one structure $cc^\ast$, must prove something whose exact special case is a quartic lower bound for $T$ — far beyond the goal (Mehraban-Tahmasbi is quadratic, and nothing better than quadratic is known even for the exact rank). **Verdict: Refuted as a strategy** (not as a statement: $R_+\ge n^{4+}$ may well be true under Conjecture H).

**Proposition 2.2 (positive semidefinite coefficients = the phase-blind problem). Proved.** Let $V$ be any subspace. The functions $g=\sum_{l,m}C_{lm}s_l\bar s_m$ with $C\succeq0$, $\mathrm{tr}$-normalised, are exactly the Born diagonals $g(x)=\langle x\rvert\varrho\lvert x\rangle$ of density operators $\varrho$ supported on $V=\mathrm{span}\{s_l\}$. Moreover:
- (a) If some such $\varrho$ has $\lVert\mathrm{diag}\,\varrho-\mathbf 1_\Lambda/N\rVert_1\le\epsilon$, then $\kappa(V)\ge\tfrac12(1-\epsilon/2)^2N$, and some unimodular $\sigma$ has $\mathrm{cap}(V;\psi_\sigma)\ge\tfrac12(1-\epsilon/2)^2$, where $\psi_\sigma=N^{-1/2}\sigma\mathbf 1_\Lambda$.
- (b) Conversely, if $\mathrm{cap}(V;\psi_\sigma)\ge1-\delta^2$ for a unimodular $\sigma$, the pure state $\varrho=\lvert h\rangle\langle h\rvert$, $h=P_V\psi_\sigma/\lVert P_V\psi_\sigma\rVert$, has $\lVert\mathrm{diag}\,\varrho-\mathbf 1_\Lambda/N\rVert_1\le2\sqrt{2}\,\delta'$ with $\delta'=\lVert h-\psi_\sigma\rVert\le\sqrt2\,\delta$.

So **using positivity of the coefficient matrix (in any rank) gives exactly the phase-blind capture problem of routes 37/42, up to a factor $1/2$ in capture.** Positivity neither loses nor gains anything beyond the round-23 phase-blind frame.

*Proof.* The identification: $\sum C_{lm}s_l(x)\overline{s_m(x)}=\langle x\rvert\sum C_{lm}\lvert s_l\rangle\langle s_m\rvert\,\lvert x\rangle$, and $\{\sum_{lm}C_{lm}\lvert s_l\rangle\langle s_m\rvert:C\succeq0\}$ is the cone of positive operators supported on $V$.

(a) Write $\varrho=\sum_jp_j\lvert f_j\rangle\langle f_j\rvert$ with unit $f_j\in V$. Let $\theta_j$ be i.i.d. uniform on $[0,2\pi)$ and $F=\sum_j\sqrt{p_j}e^{i\theta_j}f_j\in V$. Then $\mathbb E\lvert F(x)\rvert^2=\varrho_x:=\langle x\rvert\varrho\lvert x\rangle$ and $\mathbb E\lVert F\rVert^2=1$. For a Steinhaus sum $S=\sum_ja_je^{i\theta_j}$ one has $\mathbb E\lvert S\rvert^4=2(\sum\lvert a_j\rvert^2)^2-\sum\lvert a_j\rvert^4\le2(\mathbb E\lvert S\rvert^2)^2$, so by Hölder ($\mathbb E\lvert S\rvert^2\le(\mathbb E\lvert S\rvert)^{2/3}(\mathbb E\lvert S\rvert^4)^{1/3}$) $\mathbb E\lvert S\rvert\ge(\mathbb E\lvert S\rvert^2)^{1/2}/\sqrt2$. Hence
$$\mathbb E\lVert F\rVert_{1,\Lambda}\ \ge\ \tfrac1{\sqrt2}\sum_{x\in\Lambda}\sqrt{\varrho_x}\ \ge\ \tfrac{\sqrt N}{\sqrt2}\sum_{x\in\Lambda}\min(\varrho_x,1/N)\ =\ \tfrac{\sqrt N}{\sqrt2}\big(1-\tfrac12\lVert\mathrm{diag}\varrho-\mathbf 1_\Lambda/N\rVert_1\big),$$
using $\sqrt{r}\ge\sqrt N\min(r,1/N)$ and the identity $\lVert\varrho-u\rVert_1=2\sum_{x\in\Lambda}(1/N-\varrho_x)_+$ for probability vectors ($u=\mathbf 1_\Lambda/N$). Put $A=\sqrt{N/2}\,(1-\epsilon/2)$. Then $\mathbb E[\lVert F\rVert_{1,\Lambda}-\tfrac A2(1+\lVert F\rVert^2)]\ge0$, so some $\theta$ has $\lVert F\rVert_{1,\Lambda}\ge\tfrac A2(1+\lVert F\rVert^2)\ge A\lVert F\rVert$, whence $\kappa(V)\ge A^2$. Taking $\sigma=F/\lvert F\rvert$ on $\Lambda$ (any unimodular value where $F=0$) gives $\mathrm{cap}(V;\psi_\sigma)\ge\lvert\langle F,\psi_\sigma\rangle\rvert^2/\lVert F\rVert^2=\lVert F\rVert_{1,\Lambda}^2/(N\lVert F\rVert^2)\ge A^2/N$.

(b) $\lVert h-\psi_\sigma\rVert^2=2-2\sqrt{\mathrm{cap}}\le2\delta^2$, and $\lVert\lvert h\rvert^2-\lvert\psi_\sigma\rvert^2\rVert_1\le\lVert h-\psi_\sigma\rVert\,\lVert h+\psi_\sigma\rVert\le2\delta'$, with $\lvert\psi_\sigma\rvert^2=\mathbf 1_\Lambda/N$. $\square$

*Remarks.*
- The loss $1/2$ in (a) is real only when the $f_j$ overlap on the layer; for layer-disjoint $f_j$ the phases can be chosen with no loss.
- **Squaring with $\sigma=1$ is vacuous**: Thm 2.3 of 42 then reads $\chi_{\delta'}(D)\le\chi_\delta(D)^2$. Its only use at $k=5$ is the one in 42 Cor 2.4: *if* $\beta_D(5)>4$ then phased layers are superquadratic, i.e. it removes the Q 6.2 barrier conditionally. It is a transfer between targets, never a lower-bound engine for $D$ itself.
- The rank-one structure ($g=\lvert f\rvert^2$ with $f$ itself of rank $M$) is the original problem; nothing weaker than it is gained by passing to $g$. **Verdict on item 1(a): no phase-free $L^1$ argument can work (Prop 2.1), and positivity of $cc^\ast$ reduces to $\kappa$ (Prop 2.2).**

---

## 3. Pairwise, overlap-weighted and second-moment statements

The simplest loss-$M$ mechanism would be a per-piece statement: capture bounded by $M$ (or $M\,\mathrm{polylog}$) times the sum of the pieces' own squared overlaps,
$$(\mathrm{OW}_\Phi)\qquad \mathrm{cap}(\mathrm{span}\{s_l\};D)\ \le\ \Phi(M)\sum_l\lvert\langle s_l,D\rangle\rvert^2 .$$
Since $\sum_l\lvert a_l\rvert^2\le MF$, $(\mathrm{OW}_\Phi)$ with $\Phi(M)=M^{a-1}$ implies $\mathrm{cap}_M\le M^aF$. It is sharp for Kerdock-dual clusters capturing a point ($M=2^{d/2}$ phases, $\lvert a_l\rvert^2=2^{-d}$, $\Phi(M)=M$ needed).

**Proposition 3.1 (chain tiling: $(\mathrm{OW}_\Phi)$ fails for every subexponential $\Phi$). Proved.** Let $x_0=1^50^{n-5}\in\Lambda$ and for $j=1,\dots,n$ let $B_j=\{x:\ x_i=(x_0)_i\ (i<j),\ x_j\ne(x_0)_j\}$, a flat of dimension $n-j$. Take the $n+1$ uniform states on $\mathbb F_2^n,B_1,\dots,B_n$. Then $\delta_{x_0}$ lies in their span, so $\mathrm{cap}\ge1/N$, while
$$\sum_l\lvert a_l\rvert^2\ \le\ 161\,N\,2^{-n}.$$
Hence $(\mathrm{OW}_\Phi)$ needs $\Phi(n+1)\ge2^n/(161N^2)$: exponential in $M$.

*Proof.* $\mathbb F_2^n=\{x_0\}\sqcup B_1\sqcup\dots\sqcup B_n$ (first coordinate where $x$ differs from $x_0$), so $\mathbf 1_{x_0}=\mathbf 1-\sum_j\mathbf 1_{B_j}$. For $j\ge6$, points of $B_j$ have $x_1=\dots=x_5=1$ and $x_j=1$, so weight $\ge6$: $a_j=0$. For $j\le5$, $\lvert B_j\cap\Lambda\rvert\le N$ and $\dim B_j\ge n-5$, so $\lvert a_j\rvert^2\le N^2 2^{-(n-5)}/N=32N2^{-n}$. The whole cube gives $N2^{-n}$. $\square$

*Reading.* The chain is a dimension ladder (dimensions $n,n-1,\dots,0$ in unit steps) with every step private, i.e. a nested chain in disguise. In its re-based orthogonal stabilizer basis (it contains $\delta_{x_0}$ itself) $(\mathrm{OW}_1)$ holds. So **every per-piece statement must be basis-dependent (re-based)**; in any presented basis it is false beyond repair. This is the per-piece shadow of the (W) ladder.

**Proposition 3.2 (equal-dimension families: the gadget allows $\Phi=M^{\sigma-1}$, $\sigma\ge2.137$). Proved.** Tensor powers of the $E(6)\le7$ gadget (route 53 Thm 53.1), placed on the $6t$-flat $A=x_0+(0^5\times\mathbb F_2^{6t}\times0)$, give $M=7^t$ Clifford phases on one flat with $A\cap\Lambda=\{x_0\}$ whose span contains $\delta_{x_0}$. Then $\mathrm{cap}\ge1/N$ and $\sum_l\lvert a_l\rvert^2=7^t2^{-6t}/N$, so $(\mathrm{OW}_\Phi)$ needs $\Phi(M)\ge M^{\log_7(64/7)}=M^{1.137}$.
*Proof.* Points of $A$ are $x_0+u$ with $u$ supported off $\mathrm{supp}\,x_0$, of weight $5+\lvert u\rvert$. The $t$-fold tensor power of the gadget identity spans $\delta_0$ on $\mathbb F_2^{6t}$; translate by $x_0$. Each phase has $\lvert a_l\rvert^2=2^{-6t}/N$. $\square$

So on **equal-dimension** families (no ladder), the gadget forces only $\Phi(M)\ge M^{\sigma-1}$ with $\sigma\ge2.137$, and $(\mathrm{OW}_{M^{\sigma-1}})$ implies $\mathrm{cap}_M\le CM^{\sigma}F$, superquadratic at $k=5$ iff $\sigma<5/2$. **This is the one place where the $k=5$ slack visibly absorbs a known adversary that is fatal at $k=3$:** at $k=3$ even $\Phi=M$ would be too weak ($a=2>3/2$). Status of $(\mathrm{OW}_{M^{\sigma-1}})$ for equal-dimension families: Conjecture (consistent with Kerdock, the gadget, hyperplane padding, Z4 ladders, random doubled subcubes, whose captures are all tiny or single-flat). It is essentially the per-piece form of Section 6's GPC.

**Second moments.** Quantities like $\sum_l\lvert c_l\rvert^22^{-d_l}\lvert A_l\cap\Lambda\rvert$ ("incoherent layer mass") bound $\lvert\langle f,D\rangle\rvert^2$ only after Cauchy–Schwarz with $\sum_l\lvert A_l\cap\Lambda\rvert$, which is never better than coverage, or with $\lVert c\rVert^2$, which is Prop 1.1. In a presented basis they inherit Prop 3.1's failure (the chain has $\lVert c\rVert^2\approx2^{n+1}$ for $\delta_{x_0}$). **Verdict on item 1(b), pairwise part: Refuted in presented bases; re-based versions are the conditioning route (Prop 1.1) or the per-piece GPC (Section 6).**

**Warning density and divisibility with loss $M$ (item 1(c)).**
- Warning + Cauchy–Schwarz over fibres (42 Prop 4.2) is the prototype conditioning-free $a=2$ mechanism: $\kappa\le p^2M^22^{-d}$ for $\pm1$ Fourier clusters. For $\mathbb Z_4$ groups generated by $r$ Clifford phases ($M=4^r$ phases) the same proof with referee 40's bound $\lvert Z_y\rvert\ge2^{d-3r}$ gives $\kappa\le p^2M^{3/2}2^{-d}$. So on one flat Warning costs $a\le2$ (Proved, same proof).
- It does not globalise with any polynomial loss: across flats the fibres become cells cut by *holes*, and the padding family (43 Prop 2.1, $n$ hyperplanes) makes every cell a singleton while capture stays tiny. Any cell-density argument loses the factor $\#\text{cells}/M$, which is $2^n/n$ there. (Proved: 43 Cor 3.3.)
- Divisibility (41 Lemma 4.4) constrains **exact** identities. For approximate cancellation, rounding the coefficients to a lattice fails: values of $\sum_lb_l\tau_l\mathbf 1_{A_l}$ with $b_l\in\eta2^{-d_l/2}\mathbb Z[i]$ lie in $\eta\,\mathbb Z[\zeta_8]$-type sets, dense in $\mathbb C$ as soon as two dimension parities occur; with one parity they give only a junk-support bound $\le4M^22^d$, weaker than trivial. (Proved, elementary.) The exact version, however, gives a genuine class theorem: Section 4.

---

## 4. A 2-adic closure lemma for exact decompositions (answer to the coordinator's 02-note)

Why exact is not a detour: the transfer (`writeup/dicke`, section transfer) needs only the **exact** rank, $\chi(\ket T^{\otimes m})\ge\chi(D^n_5)$ for $m=\tilde O(n)$. The robust bound is stronger, but an exact $\chi(D^n_5)\ge n^{2+\epsilon}$ already gives $\chi(\ket T^{\otimes m})\ge m^{2+\epsilon-o(1)}$, above the best known exact lower bound (which is Mehraban–Tahmasbi's $\tilde\Omega(m^2)$, via the approximate rank). In the exact setting Gauss-sum divisibility is available.

Notation: $\varpi=1+i$, $v=v_\varpi$ the $\varpi$-adic valuation on $\mathbb Q(i)$ ($v(2)=2$). A Clifford phase function is $\tau=i^{\ell}(-1)^q$ as in 42. Write an exact decomposition in *unnormalised* form
$$\mathbf 1_{\Lambda_k}\ =\ \sum_{l\le M}b_l\,\tau_l\mathbf 1_{A_l}.\qquad(\ast)$$
The functions $\tau_l\mathbf 1_{A_l}$ take values in $\{0,\pm1,\pm i\}$, so the solution set of $(\ast)$ in $b$ is an affine space defined over $\mathbb Q(i)$, and a solution with $b\in\mathbb Q(i)^M$ exists whenever any solution exists (it is unique if the pieces are independent). Fix such $b$. For a threshold $T$ let $L=\{l:d_l\le T\}$, $H=\{l:d_l>T\}$, $U=\bigcup_{l\in L}A_l$, and define the **high depth**
$$e_H(T)\ =\ \max\big(0,\ -\min_{l\in H}v(b_l)\big).$$
In normalised form $c_l=b_l2^{d_l/2}$, so $e_H$ measures 2-power denominators of the high coefficients *before* normalisation.

**Lemma 4.1 (twisted Gauss sums). Proved.** Let $A'$ be a $d'$-flat, $\tau$ a Clifford phase function and $P$ an $\mathbb F_2$-polynomial of degree $\le k$ ($k\ge2$). Then $v\big(\sum_{x\in A'}\tau(x)(-1)^{P(x)}\big)\ge2d'/k$, and $v\big(\sum_{x\in A'}\tau(x)\big)\ge d'$.
*Proof.* In affine coordinates $y\in\{0,1\}^{d'}$ on $A'$, $\tau$ restricts to $u\,i^{\ell'(y)}(-1)^{q'(y)}$ with $u$ a unit, $\ell'(y)=\sum_j\ell'_jy_j$ ($\ell'_j\in\mathbb Z_4$) and $q'$ quadratic (42 Lemma 2.1), and $P$ restricts to a polynomial of degree $\le k$. Expand as an integer-coefficient polynomial in the $0/1$ variables:
$$i^{\ell'(y)}=\prod_j\big(1+(i^{\ell'_j}-1)y_j\big),\quad(-1)^{q'(y)}=\prod_{\text{monomials }m\text{ of }q'}(1-2m),\quad(-1)^{P(y)}=\prod_{\text{monomials }m\text{ of }P}(1-2m).$$
A factor $(i^{\ell'_j}-1)y_j$ has valuation $\ge1$ per variable it contains; $-2m$ with $\deg m\le2$ has valuation $2$ for $\le2$ variables ($\ge1$ per variable); $-2m$ with $\deg m\le k$ has valuation $2$ for $\le k$ variables ($\ge2/k$ per variable). So the coefficient of each monomial $y^R$ in the product has valuation $\ge\lvert R\rvert\cdot\min(1,2/k)=2\lvert R\rvert/k$. Since $\sum_{y}y^R=2^{d'-\lvert R\rvert}$ has valuation $2(d'-\lvert R\rvert)$, every term of $\sum_y$ has valuation $\ge2\lvert R\rvert/k+2(d'-\lvert R\rvert)\ge2d'/k$. Without $P$ the same count gives $\ge\lvert R\rvert+2(d'-\lvert R\rvert)\ge d'$ (this is 41 Lemma 4.4). $\square$

**Theorem 4.2 (2-adic closure; exact decompositions with shallow high part). Proved.** Let $(\ast)$ hold with $b\in\mathbb Q(i)^M$, $k\ge2$, and let $T$ satisfy
$$T\ \ge\ \lceil\log_2N\rceil-1+\tfrac k2\,\big(e_H(T)+3\big),\qquad N=\binom nk .$$
Then $\Lambda_k\setminus U\subseteq\mathrm{cl}_k(U)$ (02 Def 2.0), and therefore
$$N\ \le\ h_U(k)\ \le\ \sum_{l\in L}D_k(d_l)\ \le\ \lvert L\rvert\,D_k(T),\qquad\text{so}\qquad M\ \ge\ \frac{\binom nk}{D_k(T)} .$$
The coefficients of the low pieces are unrestricted.

*Proof.* Put $e=e_H(T)$ and multiply $(\ast)$ by $\varpi^e$: $\varpi^e\mathbf 1_\Lambda=\sum_lb'_l\tau_l\mathbf 1_{A_l}$ with $v(b'_l)\ge0$ for $l\in H$. Suppose $y\in\Lambda\setminus U$ and $y\notin\mathrm{cl}_k(U)$: there is $p_1$ of degree $\le k$ with $p_1\vert_U=0$, $p_1(y)=1$. By 02 Lemma 2.1 there is a product $p_2$ of $a=\lceil\log_2\lvert\Lambda\setminus U\rvert\rceil\le\lceil\log_2N\rceil$ affine forms with $p_2(y)=1$ and $p_2=0$ on $(\Lambda\setminus U)\setminus\{y\}$. Let $p=p_1p_2$, viewed as a $0/1$-valued integer function. Sum the scaled identity against $p$:
- Left side: $\varpi^e\sum_{x\in\Lambda}p(x)=\varpi^e$ (points of $\Lambda\cap U$ are killed by $p_1$, the other points of $\Lambda\setminus U$ by $p_2$). Valuation exactly $e$.
- Low pieces: $A_l\subseteq U$ and $p=0$ on $U$, so their terms vanish identically (whatever $b'_l$ is).
- High pieces: $\{p_2=1\}$ is a flat of codimension $\le a$, so $A'_l=A_l\cap\{p_2=1\}$ is empty or a flat of dimension $d'\ge d_l-a\ge T+1-a$. On $A'_l$, $p=p_1=\tfrac12(1-(-1)^{p_1})$, so $\sum_{A_l}\tau_lp=\tfrac12\big(\sum_{A'_l}\tau_l-\sum_{A'_l}\tau_l(-1)^{p_1}\big)$, of valuation $\ge2d'/k-2\ge2(T+1-a)/k-2$ by Lemma 4.1. With $v(b'_l)\ge0$ each high term has valuation $\ge2(T+1-a)/k-2\ge e+1$ by the hypothesis on $T$.

So the right side is $\equiv0\pmod{\varpi^{e+1}}$ while the left side has valuation $e$: contradiction. Hence $\Lambda\setminus U\subseteq\mathrm{cl}_k(U)$. The counting is 02 Lemma 2.2's: restriction $E_k(U\cup\Lambda)\to E_k(U)$ is injective, $h_{U\cup\Lambda}(k)\ge h_\Lambda(k)=N$ (monomials $x^{\mathrm{supp}\,y}$, 49 Lemma 5.1), and $h_U(k)\le\sum_{l\in L}D_k(d_l)$ (49 Lemma 5.2). $\square$

**Corollary 4.3 ($k=5$). Proved.**
- (a) *Bounded denominators:* if every piece of dimension $>T_0=5\log_2n+O(1)$ has $2^jb_l$ $2$-integral with $j=O(1)$ (e.g. all sieve/tile constructions: coefficients $\tfrac12,\tfrac14$ on $\mathbb Z_4$-sieves), then $M\ge\binom n5/D_5(5\log_2n+O(1))=\Omega((n/\log n)^5)$.
- (b) *Superquadratic class:* if for some $T\le n^{3/5-\epsilon}$ all pieces of dimension $>T$ have 2-adic denominators $\le2^{(T-\lceil\log_2N\rceil-7)/5}$ (i.e. $e_H(T)\le\tfrac25(T-\lceil\log_2N\rceil)-3$), then $M\ge c\,n^{2+5\epsilon}$.
- (c) *Contrapositive (shape of a cheap exact decomposition):* if $\chi(D^n_5)\le n^{2+\epsilon}$, then in an optimal decomposition, **at every threshold** $T\in[C\log n,\ n^{3/5-\epsilon'}]$ some piece of dimension $>T$ has $v(b_l)<-\tfrac25(T-5\log_2n)+3$: the 2-adic depth of the high part must grow linearly in the dimension scale, all the way to $n^{3/5}$.

*Proof.* Theorem 4.2 with $k=5$, $D_5(T)\le T^5/120\,(1+o(1))$. For (a) note $v(2^{-j})=-2j$. $\square$

*Reading and limits.*
- No conditioning, multiplicity, overlap, dimension-gap or phase hypothesis; the only hypothesis is on 2-adic denominators of the **high** coefficients. The padding family, hyperplane and near-full families, Kerdock-dual clusters and the Z4 ladder are all covered whenever their coefficients have bounded denominators. **This is a layer-sensitive ingredient that handles near-full families** (agent 01's requirement), in the exact, 2-adically shallow case.
- The depth that coherent carving *needs*: summing $(\ast)$-type identities over a $d$-flat shows that isolating a point by Clifford phases on a $d$-flat requires $v(b)\le-d$ (denominator $2^{d/2}$; 41 Lemma 4.4). Theorem 4.2 tolerates $v\ge-\tfrac2k(d-\log_2N)$, i.e. denominators $2^{(d-\log_2N)/k}$. **The gap is the factor $k/2$** (exact at $k=2$). It comes from Lemma 4.1's $2d'/k$ for degree-$k$ twists (sharp in general, McEliece). A test $p_1$ built from products of $\le k$ affine forms would give valuation $d'-k$ (no gap) but then $\mathrm{cl}_k$ must be replaced by separation of $y$ from $U$ by a codimension-$k$ flat, which fails for general $U$. **Open (Question 4.4):** a closure notion that is both counting-friendly ($h_U(k)$-type) and has twisted-sum valuation $\approx d'$.
- **Approximate/robust version: fails.** An approximant has arbitrary complex coefficients; after summing against $p$ the error term $\sum_xe(x)p(x)$ is bounded only by $\lVert e\rVert\sqrt{\lvert\{p=1\}\rvert}$, and $\lvert\{p=1\}\rvert$ is up to $2^{n-a}$. So the contradiction survives only for $\lVert e\rVert\lesssim2^{-(n-a)/2}$ (and bounded-denominator coefficients), i.e. exponentially small $\delta$. (Proved, one line.)
- **Answer to agent 05's (E2)** (a $2^{-T}$-deep near-dependence among uncarved high pieces restricted to $U^c$): the 2-adic closure does **not** bound it. Restricted inner products are sums over $A\cap A'\setminus U$, which by inclusion–exclusion over the low flats are sums of Gauss sums over flats of dimension as low as $0$, so they carry valuation $\ge0$ only; determinant integrality then gives only $\lambda_{\min}\ge2^{-\sum_hd_h}M^{-M}$. For **exact** restricted dependences it does give structure (Proved, same reduction mod $\varpi$): if $\sum_{h}b_h\tau_h\mathbf 1_{A_h}$ vanishes off $U$ with $\min v(b_h)=0$, then the odd cover $O_{J_0}$ of $J_0=\{h:v(b_h)=0\}$ lies inside $U$; since $\mathbf 1_{O_{J_0}}\in\mathrm{RM}(n-T-1,n)$, either $O_{J_0}=\emptyset$ or $\lvert O_{J_0}\cap U\rvert\ge2^{T+1}$. So an exact restricted dependence is either 2-adically even at leading order or its leading odd cover is a $2^{T+1}$-rich subset of $U$.

---

## 5. Dual certificates and the Fourier (Krawtchouk) side

**Proposition 5.1 (certificates cannot beat the extent, and the extent of $D$ is $\Theta(N)$). Proved.** Let $\xi_\delta(\psi)=\inf\{\lVert c\rVert_1^2:\lVert\sum c_ls_l-\psi\rVert\le\delta\}$. Then
$$\frac{(1-\delta)^2N}{\rho_k}\ \le\ \xi_\delta(D^n_k)\ \le\ \xi_0(D^n_k)\ \le\ N,$$
and every dual certificate ($w$ with $\lvert\langle w,s\rangle\rvert\le1$ for all stabilizer $s$) gives a bound $\lVert c\rVert_1\ge\lvert\langle w,f\rangle\rvert$ whose best possible value is $\approx\sqrt{\xi}\le\sqrt N$; the choice $w=D/\sqrt F$ already achieves $(1-\delta)\sqrt{N/\rho_k}$, within a factor $\sqrt{\rho_k}$ of the ceiling.
*Proof.* Lower: $1-\delta\le\lvert\langle D,f\rangle\rvert\le\lVert c\rVert_1\sqrt F$. Upper: $D=N^{-1/2}\sum_{x\in\Lambda}\delta_x$. Certificates: $\lvert\langle w,f\rangle\rvert\le\lVert c\rVert_1\max_l\lvert\langle w,s_l\rangle\rvert\le\lVert c\rVert_1$, and by convex duality the best certificate value is $\sqrt{\xi_0}\le\sqrt N$. $\square$

So **every certificate/extent argument proves only $\lVert c\rVert_1\ge c\sqrt{N}$**, and turning that into a rank bound is exactly Prop 1.1 ($M\ge\lVert c\rVert_1^2/\lVert c\rVert_2^2$): the conditioning question. Stabilizer-norm variants (Gowers $U^3$-type tests, which bound correlation with quadratic phases on flats) are certificates of this kind and inherit the same ceiling. **Verdict on item 1(b), certificate part: capped at the extent; no loss-$M$ gain possible without conditioning.**

**Fourier side.** $\widehat{\mathbf 1_{\Lambda_k}}(\xi)=K_k(\lvert\xi\rvert)=e_k\big((-1)^{\xi_1},\dots,(-1)^{\xi_n}\big)$, the elementary symmetric polynomial. $H^{\otimes n}$ is Clifford, so $\chi_\delta$, $\mathrm{cap}_M$, $F$ and $\xi$ are identical on both sides; the Fourier picture is the same problem for a full-support degree-$k$ polynomial target, and "level-$k$ Walsh weight of a stabilizer state" is literally $\lvert A\cap\Lambda_k\rvert2^{-d}$ (coverage). Only $\kappa$ (a layer $\ell^1$ norm) is not Hadamard-invariant; its Fourier dual is an $\ell^1$ norm of the level-$k$ Walsh coefficients, with the same content. The one genuinely spectral feature, that $K_k(w)$ changes sign at the $k$ roots of the Krawtchouk polynomial, is invisible to stabilizer states on flats of dimension $\gg\log n$ (their Walsh-level profile is determined by coverage). **No gain (Remark).**

---

## 6. Random restriction as a one-shot argument

For $S\subseteq[n]$, $\lvert S\rvert=m$, let $C_S=\{x:\mathrm{supp}\,x\subseteq S\}$ (a coordinate subcube, a flat). Restricting a stabilizer state to $C_S$ gives $0$ or a multiple of a stabilizer state, and $\mathbf 1_{C_S}D^n_5=\sqrt{\binom m5/N}\,D^S$ with $D^S$ the Dicke state on $S$. Put $q_w=\binom mw/\binom nw$ (the probability that a weight-$w$ point lies in $C_S$ for uniform $S$), $\mathrm{cap}^{(m)}(M')=\mathrm{cap}_{M'}(D^m_5)$, and $M_S$ the number of pieces meeting $C_S$.

**Proposition 6.1 (one-shot restriction inequality). Proved.** For every $f=\sum_{l\le M}c_ls_l$,
$$\lvert\langle f,D\rangle\rvert^2\ \le\ \mathbb E_S\big[\mathrm{cap}^{(m)}(M_S)\big]\cdot\Big(\lVert f\rVert^2+\max_{w<5}\frac{q_w}{q_5}\,\lVert f\mathbf 1_{\{\lvert x\rvert<5\}}\rVert^2\Big),\qquad \frac{q_w}{q_5}\le\Big(\frac n{m-4}\Big)^{5-w}.$$
In particular a $\delta$-approximant with $\delta\le((m-4)/n)^{5/2}$ has $\mathbb E_S[\mathrm{cap}^{(m)}(M_S)]\ge(1-\delta)^2/((1+\delta)^2+1)$.
*Proof.* $\mathbb E_S\langle\mathbf 1_{C_S}f,D\rangle=q_5\langle f,D\rangle$. For each $S$, $\lvert\langle\mathbf 1_{C_S}f,D\rangle\rvert\le\sqrt{q_5}\sqrt{\mathrm{cap}^{(m)}(M_S)}\,\lVert\mathbf 1_{C_S}f\rVert$ because $\mathbf 1_{C_S}f$ lies in a span of $M_S$ stabilizer states on $S$. Cauchy–Schwarz over $S$ and $\mathbb E_S\lVert\mathbf 1_{C_S}f\rVert^2=\sum_x\lvert f(x)\rvert^2q_{\lvert x\rvert}$, with $q_w\le q_5$ for $w\ge5$. For the approximant, $\lVert f\mathbf 1_{\lvert x\rvert<5}\rVert\le\delta$. $\square$

**Why it cannot gain (Proved).** Since $M_S\le M$, Prop 6.1 gives at best $\mathrm{cap}^{(m)}(M)\ge c$, i.e. monotonicity $\chi_{\delta'}(D^m_5)\le\chi_\delta(D^n_5)$. A gain needs $\mathbb E_S\,\mathrm{cap}^{(m)}(M_S)\ll\mathrm{cap}^{(m)}(M)$, i.e. most pieces missing most small subcubes. But a piece meets $C_S$ with probability $\ge q_w$ if it contains a point of weight $w$, and with probability $1$ if it contains $0$; the family of *linear* subspaces (flats through $0$) is invariant under every restriction, and every approximant can be accompanied by such pieces at no cost to capture. So a restriction argument transports a bound from scale $m$ to scale $n$ with the same exponent: this is the norm-exponent dichotomy (brief fact 6) in one-shot form. The only one-shot gain available from restriction is Prop 6.1's removal of **pure high-weight junk pieces** (min weight $\ge6$ and dimension $d$: meeting probability $\le\sum_{w\ge6}B_w(d)q_w\approx(dm/n)^6$), which the approximant never needs anyway.

**Remark 6.2 (all transfers preserve $\beta/k$). Proved for the three transfers.** Squaring ($\chi(D)\le\chi(\psi_\sigma)^2$, $k$ fixed, exponent doubles), tensoring ($\mathrm{cap}_{M^2}(D^{2n}_{2k})\ge c_k\,\mathrm{cap}_M(D^n_k)^2$ near full capture, since $\lvert\langle D^n_k\otimes D^n_k,D^{2n}_{2k}\rangle\rvert^2=\binom nk^2/\binom{2n}{2k}\to\binom{2k}k4^{-k}$) and restriction all keep the ratio $\beta/k$ of "rank exponent over layer index" fixed. So none of them can bootstrap $\beta/k$ past $2/5$; a proof must be one-shot at a single scale.

---

## 7. The leakage split, and a conditional ladder theorem

Frame (0.1) (37 Thm 1.3) restricts the high span to $U^c$, which is where "U must never swallow the junk of a high piece" enters. The following splits the restricted quantity into a **target-free leakage constant** and the **unrestricted** $\kappa$ of the high span.

**Definition.** For a subspace $W$ and a set $U$, let $K=W\cap L^2(U)$ and
$$\mathcal L_U(W)\ =\ \sup\Big\{\frac{\lVert y\rVert^2}{\lVert\mathbf 1_{U^c}y\rVert^2}:\ 0\ne y\in W\ominus K\Big\}\ \in[1,\infty)$$
(finite, since $y\mapsto\mathbf 1_{U^c}y$ is injective on $W\ominus K$ and the dimension is finite).

**Theorem 7.1 (leakage split). Proved.** Let the pieces be split into low (supports inside $U$) and high, $V_H$ the span of the high pieces. For every unimodular $\sigma$,
$$\sqrt{N\,\mathrm{cap}(V;\psi_\sigma)}\ \le\ \sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\mathcal L_U(V_H)\,\kappa(V_H)},\qquad \kappa(V_H)\le\Big(\sum_{x\in\Lambda}\sqrt{\Gamma_{V_H}(x)}\Big)^2,\qquad \mathcal L_U(V_H)\le\Big(1-\sum_{x\in U}\Gamma_{V_H}(x)\Big)^{-1}$$
(the last when the sum is $<1$).
*Proof.* By 37 Thm 1.3 it suffices to bound $\kappa_U(\mathbf 1_{U^c}V_H)$. Any $f\in\mathbf 1_{U^c}V_H$ is $\mathbf 1_{U^c}y$ with $y\in V_H\ominus K$ (subtracting an element of $K$ does not change $\mathbf 1_{U^c}y$). Then $\lVert f\rVert_{1,\Lambda\setminus U}\le\lVert y\rVert_{1,\Lambda}\le\sqrt{\kappa(V_H)}\lVert y\rVert\le\sqrt{\kappa(V_H)\mathcal L_U(V_H)}\,\lVert f\rVert$. For the $\kappa$ bound: $\lvert y(x)\rvert=\lvert\langle P_{V_H}\delta_x,y\rangle\rvert\le\sqrt{\Gamma_{V_H}(x)}\lVert y\rVert$. For the leakage bound: $\lVert\mathbf 1_Uy\rVert^2=\sum_{x\in U}\lvert y(x)\rvert^2\le\sum_{x\in U}\Gamma_{V_H}(x)\,\lVert y\rVert^2$. $\square$

*Reading.* $\mathcal L_U$ does not see the layer at all; $\kappa(V_H)$ does not see $U$. In agent 05's terms, (E2) (a $2^{-T}$-deep near-dependence of the restricted high pieces) is exactly $\mathcal L_U(V_H)\ge2^{T}$; Theorem 7.1 shows it is harmful only in combination with a non-negligible unrestricted $\kappa(V_H)$.

**Corollary 7.2 (where the $k=5$ slack enters the split). Proved as an implication.** Take $T=C\log n$ so that $\lvert\Lambda\cap U\rvert\le MB_5(T)\le N/16$ for $M\le n^{2+\epsilon}$. A $\delta$-approximant ($\delta^2<3/4$) then forces $\mathcal L_U(V_H)\,\kappa(V_H)\ge N/16$.
- If the pure high span obeys an $a=2$ phase-blind bound $\kappa(V_H)\le M^2\,\mathrm{polylog}$ (no low pieces, no restriction), then at $k=5$: $\mathcal L_U(V_H)\ge n^{1-2\epsilon}/\mathrm{polylog}$, i.e. a vector of the high span with only a $n^{-1+2\epsilon}$ fraction of its mass off $U$ ($\lvert U\rvert\le Mn^C$). At $k=3$ the same hypothesis gives nothing ($M^2\ge N$).
- If $\kappa(V_H)\le M\,\mathrm{polylog}$ (a=1): leakage $\le n^{-3+\epsilon}$ at $k=5$, $\le n^{-1+\epsilon}$ at $k=3$ (this is Prop 1.2 again).

**Conjecture 7.3 (global point capture, GPC($\sigma$)).** There are $\sigma,C_0<\infty$ such that for every family of $M$ stabilizer states on $n$ qubits, each of dimension $\ge d$, and every $x$: $\Gamma_V(x)\le C_0M^\sigma2^{-d}$.
- Single-flat case (all pieces on one flat): this is exactly 48b's $\sigma<\infty$, equivalently 39's weak form (48b Prop 1.5); $\sigma\ge6/\log_27\approx2.137$ (53). On the whole cube it contains 47.1($\epsilon$) for every $\epsilon>0$, hence also the near-full/hyperplane case (47 Prop 3.1 converts hyperplane families to full-support ones), which agent 01 flags as $k$-blind.
- Consequence to keep in mind: GPC implies $E(h)\ge(2^h/C_0)^{1/\sigma}$ (exponential exact spanning number), far beyond the known $E(h)\ge h/2+1$ (52). So it is a strong hypothesis, but it is the standing single-scale core of the programme, extended to many flats.
- Zoo check (all consistent): Kerdock-dual ($\sigma\ge2$), gadget tensors ($\sigma\ge2.137$), spreads ($M\approx2^d$ $d$-flats plus one $2d$-flat span $\delta_0$: $\sigma\ge1$), Z4 ladder (47 Prop 2.3: $\kappa\le11.7(2m+1)N^22^{-(n-1)}$, consistent with $\Gamma\approx M2^{-n}$), random doubled subcubes (capture $2^{-\Omega(\sqrt n)}$), padding, chain tiling (its span contains $\delta_{x_0}$ but has pieces of dimension $0$, so $d=0$ there). No multi-flat family beating single-flat point capture is known.

**Theorem 7.4 (under GPC, a cheap approximant needs a crowded dimension ladder across the whole coverage range). Proved, conditional on Conj 7.3.** Assume GPC($\sigma$). Let $f$ be a $\delta$-approximant of $D^n_5$, $\delta^2<3/4$, with $M\le n^{2+\epsilon}$ pieces, and put
$$t_0=\lceil\log_2(32C_0NM^\sigma)\rceil=(5+(2+\epsilon)\sigma)\log_2n+O(1),\qquad t_1=n^{3/5-2\epsilon}.$$
For a threshold $t$ let $U_t$ be the union of the supports of dimension $\le t$, $H_t$ the pieces of dimension $>t$, $T'(t)=\min_{l\in H_t}d_l$. Then for **every** $t\in[t_0,t_1]$: $H_t\ne\emptyset$ and
$$\Big\lvert U_t\cap\bigcup_{h\in H_t}A_h\Big\rvert\ >\ \frac{2^{T'(t)}}{2C_0M^\sigma}.$$
Consequently the set of occupied dimensions meets every interval of length $g=(1+\sigma)\log_2M+\log_2(2C_0)$ inside $[t_0,t_1]$, so there are at least $(t_1-t_0)/g=\Omega(n^{3/5-2\epsilon}/\log n)$ distinct piece dimensions, and at every level the lower supports cover at least a $M^{-\sigma}/(2C_0)$ fraction of the size of the next flat, inside the high supports. At $k=3$ the same holds with $t_1=n^{1/3-2\epsilon}$.

*Proof.* Fix $t\in[t_0,t_1]$. Coverage: $\lvert\Lambda\cap U_t\rvert\le MB_5(t)\le n^{2+\epsilon}t^5/100\le N/16$ for large $n$. If $H_t=\emptyset$ then $\mathrm{cap}\le1/16$ by coverage alone, a contradiction. Otherwise GPC gives $\Gamma_{V_{H_t}}(x)\le\gamma:=C_0M^\sigma2^{-T'(t)}$ for all $x$, and $\Gamma_{V_{H_t}}(x)=0$ off $\bigcup_{H_t}A_h$. If the displayed inequality failed, $\sum_{x\in U_t}\Gamma(x)\le\frac12$, so $\mathcal L\le2$; and $\kappa(V_{H_t})\le N^2\gamma$. Since $T'(t)>t\ge t_0$, $2N\gamma\le1/16$. Theorem 7.1: $\sqrt{\mathrm{cap}}\le\frac14+\sqrt{2N\gamma}\le\frac12$, contradicting $\mathrm{cap}\ge1-\delta^2>1/4$. For the ladder: if $e<e'$ are consecutive occupied dimensions with $e\ge t_0$ and $e\le t_1$, apply the inequality at $t=e$: $M2^{e}\ge\lvert U_e\rvert>2^{e'}/(2C_0M^\sigma)$, so $e'-e<g$; the same at $t=t_0$ bounds the first occupied dimension above $t_0$. $\square$

*Reading.*
- Under GPC, **every non-ladder configuration is closed**: equal-dimension crowded clusters on many flats, hubs, hyperplane padding, anything whose dimension profile has one gap of width $g=O(\log n)$ in $[t_0,n^{3/5-2\epsilon}]$ with small lower mass in the high supports. What remains is (W)/band in its purest form: a **crowded ladder** of $\Omega(n^{3/5}/\log n)$ occupied dimension levels, each level's supports carrying a $M^{-\sigma}$ fraction of the next level's flat size. Nested chains and the chain tiling are ladders but are closed by re-basing (05 §2.6, Prop 3.1 here); no crowded ladder with non-negligible capture is known.
- The $k=5$ gain inside Theorem 7.4 is only the range ($n^{3/5}$ instead of $n^{1/3}$), i.e. the ladder must be longer. The polynomial slack is not used, because GPC makes $\kappa(V_H)$ exponentially small; with GPC the problem is purely the leakage $\mathcal L$.
- Parallel with Section 4: in the exact 2-adic setting, a cheap decomposition needs high 2-adic depth **at every scale** up to $n^{3/5}$ (Cor 4.3(c)); in the robust setting under GPC, it needs occupied, crowded dimension levels **at every scale** up to $n^{3/5}$. Both say: carving must happen at all scales simultaneously.

---

## 8. The weakest statement the slack reduces to, and barriers

### 8.1 Weakest sufficient statements found

**(S1, exact, Proved reduction).** By Theorem 4.2, $\chi(D^n_5)\ge n^{2+\epsilon}$ (which already gives $\chi(\ket T^{\otimes m})\ge m^{2+\epsilon-o(1)}$) follows from:
> *no exact decomposition of $\mathbf 1_{\Lambda_5}$ with $M\le n^{2+\epsilon}$ pieces has, at every threshold $T\in[C\log n,n^{3/5-\epsilon'}]$, a piece of dimension $>T$ with $v_\varpi(b_l)<-\tfrac25(T-5\log_2n)+3$.*

With the $k/2$ gap of Lemma 4.1 closed (Question 4.4), the threshold would move to the natural carving depth $v(b_l)<-(T-5\log_2n)$.

**(S2, robust, under GPC; Proved reduction).** By Theorem 7.4, $\chi_\delta(D^n_5)\ge n^{2+\epsilon}$ follows from GPC($\sigma$) plus:
> *no family of $M\le n^{2+\epsilon}$ stabilizer states contains a crowded dimension ladder across $[C_\sigma\log n,\,n^{3/5-2\epsilon}]$ (Theorem 7.4's inequality at every level) whose span captures a constant fraction of $D^n_5$.*

**(S3, robust, no GPC; Proved reduction).** By Theorem 7.1: for some $T\le n^{3/5-\epsilon}$, $\mathcal L_{U_T}(V_{H_T})\,\kappa(V_{H_T})\le N/16$.

**Comparison with the $k=3$ residual.** At $k=3$ the same three statements are needed with $n^{1/3}$ in place of $n^{3/5}$ and, in (S3), with the product $\mathcal L\kappa$ bounded by $N/16=\Theta(n^3)$ instead of $\Theta(n^5)$. So the $k=5$ residual is **strictly weaker** in three concrete ways:
1. *Range:* the ladder / the 2-adic depth profile must extend to $n^{3/5}$ rather than $n^{1/3}$ (more levels an adversary must fill: $n^{3/5}/\log n$ against $n^{1/3}/\log n$).
2. *Polynomial tolerances* (Section 1 table): conditioning $n^{-3}$ vs $n^{-1}$; angle $n^{-3}$ vs $n^{-1}$; leakage $n^{-3}$ vs $n^{-1}$. In particular an $a=2$ bound for pure high spans already forces polynomial leakage at $k=5$ and is useless at $k=3$ (Cor 7.2).
3. *Per-piece exponent:* equal-dimension overlap-weighted bounds may lose $M^{\sigma-1}$ with $\sigma<5/2$, which absorbs the $E(6)$ gadget ($2.137$); at $k=3$ they would need $\sigma<3/2$, which the Kerdock clusters already violate on flats (Prop 3.2).

It is **not** weaker for: near-full families (the coset lemma is $k$-blind; agent 01), and exponentially deep near-cancellation (agent 05's (E1)/(E2)): the tolerance there is $2^{-T}$-type at both $k$, and the slack is polynomial.

### 8.2 Barriers for loss-$M$ mechanisms

- **B1 (squaring / nonnegative $L^1$), Proved (Prop 2.1):** a phase-free nonnegative-$L^1$ argument must prove an exact quartic bound, which would give $\chi(\ket T^{\otimes m})\ge m^{4+}$. With positivity of $cc^\ast$ it is the phase-blind problem (Prop 2.2).
- **B2 (per-piece statements), Proved (Props 3.1-3.2):** in any presented basis, no subexponential per-piece loss works (chain tiling); in equal-dimension families the loss must be at least $M^{1.137}$ (gadget).
- **B3 (certificates / extent), Proved (Prop 5.1):** capped at $\lVert c\rVert_1\gtrsim\sqrt N$; rank needs conditioning.
- **B4 (transfers), Proved (Remark 6.2):** squaring, tensoring and restriction preserve $\beta/k$.
- **B5 (phase-blind global $a<5/2$): no cheap barrier construction.** A junk-light, layer-flat phase-blind amplifier ($\Phi_Y(f)=O(1)$ in 42's notation) with $\lvert Y\rvert\ge M^{5/2}$ gives, by 42 Prop 6.1 (squaring), $\mathrm{cap}_{M^2}(\lvert Y\rvert^{-1/2}\mathbf 1_Y)=\Omega(1)$ with $M^2\le\lvert Y\rvert^{4/5}$, i.e. plain sub-targets of $\Lambda_5$ with capture exponent $a\le5/4$. That contradicts the capture form of Conjecture H for plain sub-targets at $a<5/4$ (referee 45's corrected reading of 42 §6). So a barrier to the phase-blind $k=5$ programme must be spiky/junk-heavy, or must refute that capture form. (Proved as an implication; the junk-light hypothesis is needed, 42 §2 caveat.)
- **B6 (conditioning with polynomial loss):** universal $\Lambda^+(r)\ge r^{-\beta}$ with any finite $\beta$ is BG-hard, and target-relative unweighted versions are BG-hard uncapped and goal-equivalent capped (agent 05, Props 1.2-1.3). Only layer-weighted or restricted forms escape.

**Answer to item 3's last question.** For **per-piece** loss-$M$ mechanisms, yes: B2 is a construction showing they cannot work (and B1 for squaring). For **global** $a=2$ mechanisms (a bound on $\mathrm{cap}_M$ or $\kappa$ in terms of $M$ and the global $F$), no barrier is known and B5 shows there is no cheap one in the phase-blind flat case; the zoo is uniformly subcritical (agent 01).

---

## Hand-back

**Main results (labels).**
1. **Theorem 4.2, 2-adic closure for exact decompositions (Proved; needs a referee).** If $\mathbf 1_{\Lambda_k}=\sum_lb_l\tau_l\mathbf 1_{A_l}$ exactly ($b\in\mathbb Q(i)$, always possible) and the pieces of dimension $>T$ have $\varpi$-adic valuation $\ge-e$ with $T\ge\lceil\log_2\binom nk\rceil-1+\tfrac k2(e+3)$, then $M\ge\binom nk/D_k(T)$. Low coefficients are unrestricted. Ingredients: 02's closure lemma and isolation, plus a twisted Gauss-sum valuation bound (Lemma 4.1, $v\ge2d'/k$). Cor 4.3: at $k=5$, bounded 2-adic denominators on pieces of dimension $>5\log_2n+O(1)$ force $\Omega((n/\log n)^5)$; denominators up to $2^{(T-5\log_2n)/5}$ at some $T\le n^{3/5-\epsilon}$ force $n^{2+5\epsilon}$. Since the $T$-transfer needs only the exact rank, this is a class theorem that counts toward $\chi(\ket T^{\otimes m})$ for its class. It uses no conditioning, multiplicity or dimension-gap hypothesis and covers near-full/hyperplane families (the layer-sensitive ingredient agent 01 asked for), but only for exact, 2-adically shallow decompositions. Gap: coherent carving at scale $d$ needs depth $d$; the lemma tolerates $2(d-\log_2N)/k$ (factor $k/2$; Question 4.4).
2. **Theorem 7.1, leakage split (Proved).** $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\mathcal L_U(V_H)\kappa(V_H)}$: a target-free leakage constant times the unrestricted $\kappa$ of the high span. Cor 7.2: an $a=2$ bound for pure high spans forces polynomial leakage at $k=5$, nothing at $k=3$.
3. **Theorem 7.4 (Proved, conditional on GPC($\sigma$), the multi-flat form of 39's weak form $\sigma<\infty$, Conj 7.3):** a cheap approximant of $D^n_5$ must contain a crowded dimension ladder with occupied levels at gaps $\le(1+\sigma)\log_2M+O(1)$ across all of $[C\log n,n^{3/5-2\epsilon}]$. Every non-ladder configuration (equal-dimension crowded clusters, hubs, padding, near-full families) is closed under GPC.
4. **Squaring/positivity (Props 2.1-2.2, Proved):** a phase-free nonnegative-$L^1$ route must prove an exact quartic bound (giving $\chi(\ket T^{\otimes m})\ge m^{4+}$): **Refuted as a strategy**. Positivity of $cc^\ast$ (any rank) is exactly the phase-blind $\kappa$ problem up to a factor $1/2$ in capture.
5. **Per-piece loss-$M$ statements (Props 3.1-3.2):** Refuted in presented bases for every subexponential loss (chain tiling, $n+1$ pieces); for equal-dimension families the gadget forces loss $\ge M^{1.137}$, which the $k=5$ budget ($\sigma<5/2$) absorbs and the $k=3$ budget does not.
6. **Certificates/Fourier (Prop 5.1), restriction (Prop 6.1, Remark 6.2), divisibility for approximate cancellation (Section 3):** all Proved to be capped (extent $\Theta(N)$; restriction and all transfers preserve $\beta/k$; $\mathbb Z[\zeta_8]$ is dense so rounding gives nothing).
7. **Slack dictionary (Props 1.1-1.2, Proved):** at $k=5$ a cheap approximant must be ill-conditioned below $n^{-3+\epsilon}$ in every stabilizer basis, and its high part must be concentrated on $U$ up to leakage $n^{-3+\epsilon}$ (both $n^{-1+\epsilon}$ at $k=3$). Remark 1.3: the zoo's exponents are $k$-independent, so a universal polynomial amplification bound would suffice at some fixed $k$.

**Best exponent at $k=5$ and class.**
- Exact rank: $\chi(D^n_5)=\Omega((n/\log n)^5)$ for decompositions whose pieces of dimension $>5\log_2n+O(1)$ have bounded 2-adic denominators (Cor 4.3(a)); $n^{2+5\epsilon}$ for denominators up to $2^{(T-5\log_2n)/5}$ above some $T\le n^{3/5-\epsilon}$ (Cor 4.3(b)).
- Robust: no unconditional new class beyond Prop 1.1 (polynomially conditioned spans, $\lambda_{\min}\ge M^{-3/2+\eta}$ in some stabilizer basis, gives $n^{5/(5/2-\eta)}$; this is the straightening form, agent 05's territory). Under GPC: every family without a crowded ladder across $[C\log n,n^{3/5-2\epsilon}]$ needs $M>n^{2+\epsilon}$; a single Kraft-light gap at level $t$ gives $M\ge cN/D_5(t)$ (so $n^5/\mathrm{polylog}$ if the gap is at $t=O(\log n)$).

**Next step.**
1. Referee Theorem 4.2 / Lemma 4.1 (short; check the valuation bookkeeping and that low coefficients really drop out).
2. Question 4.4: a closure notion with twisted-sum valuation $\approx d'$ instead of $2d'/k$. Closing the $k/2$ gap makes Cor 4.3(c) read "a cheap exact decomposition must carve at full Gauss depth at every scale up to $n^{3/5}$", the exact twin of Theorem 7.4's ladder.
3. Attack crowded ladders directly (they are the common residual of (S1) and (S2)): nested chains and the chain tiling are closed by re-basing; test whether every crowded ladder re-bases to a well-conditioned basis level by level (a ladder version of 05 §2.6).
4. Multi-flat GPC from single-flat $\sigma<\infty$ for families with a dimension gap (the only use of GPC in Theorem 7.4 is at one scale).

**Needs from other routes.** A referee for Section 4. Agent 05: Theorem 7.1 separates your (E2) into $\mathcal L_U$ (target-free) times $\kappa(V_H)$; the 2-adic closure does not bound (E2) for near-dependences (Section 4, last bullet), only for exact restricted dependences (leading odd cover inside $U$ is empty or $2^{T+1}$-rich). Agent 02: Lemma 4.1 is the only new input on top of your Lemma 2.2; if your mod-$2^r$ closure (Lemmas 5.1-5.2) has a sharper valuation for twisted sums, it would shrink the $k/2$ gap.
