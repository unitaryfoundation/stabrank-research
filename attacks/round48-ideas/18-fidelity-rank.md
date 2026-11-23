# Line 18: fidelity versus rank (Question F)

Status: complete (2026-11-07). Pure reasoning, no computation, unrefereed. Cards S6640–S6650 proposed in `cards-18/`.

## Summary

- **Normalisation.** $F$ is the largest squared overlap of unit vectors. $F(T^{\otimes n})=\cos^{2n}(\pi/8)=2^{-0.2284n}$, proved here from scratch (Lemma 0.2).
- **Cubic phases: fidelity is $\kappa$.** $\frac13\mathrm{AR}\le\log_2(1/F(e(P)))\le\kappa$ (Theorem 1.1, Prop 1.4), so $\log_2(1/F)$ is $\kappa$ up to a factor 15. Question F is Conjecture E state by state; every intermediate fidelity statement is line 03's $f$ (§2). **Kill as a separate route.**
- **What the literature already gives.** Sinha–Lovitz (S2301) makes line 03's $f$ a square root: $\mathrm{AR}(D^3P)\le36\sqrt{\chi\log_2 2\chi}$ for every cubic phase, so random cubic and random hypergraph phase states have $\chi=\Omega(n^2/\log n)$ (Corollaries 2.3, 2.4).
- **Conjecture H is false (§4).** $\Phi_7=|0^7\rangle-|+^7\rangle$ has rank 2, fidelity $(1-2^{-3.5})/2<\frac12$, and fidelity is multiplicative on it, so $F\chi\to0$ along $\Phi_7^{\otimes m}$. The polynomial form (Mehraban–Tahmasbi Conj 1.13) survives.
- **Tests (§3)** on Dicke, cat, $CCZ$, hypergraph and rank-2 states: all have bounded $\log(1/F)/\log\chi$.

## 0. Normalisation and the value at $T^{\otimes n}$

**Convention.** For nonzero $\psi\in\mathbb C^{2^n}$,
$F(\psi)=\max_s\frac{|\langle s,\psi\rangle|^2}{\|s\|^2\|\psi\|^2}$, the maximum over stabilizer states $s$: the largest squared overlap of unit vectors. The *amplitude* is $\sqrt F$. Line 03 (Corollary 2.3, Question F) works with amplitudes; here everything is in fidelity. Line 03's Corollary 2.3 reads $F(e(P))\ge4^{-(\chi-1)}$ in this normalisation.

**Question F (fidelity form).** Is there an absolute $C$ with $F(e(P))\ge\chi(e(P))^{-C}$ for every nonclassical cubic $P$? (Amplitude form: exponent $C/2$.) **F-general** is the same question for all states.

$T=|0\rangle+\zeta|1\rangle$, $\zeta=e^{i\pi/4}$, unnormalised, so $T^{\otimes n}=e(|x|/8)$ with $\|T^{\otimes n}\|^2=2^n$ (line 03's convention). Write $c=\cos(\pi/8)$, $s_8=\sin(\pi/8)$.

**Lemma 0.1 ($F(T)$). PROVED.** $F(T)=c^2=\frac{2+\sqrt2}4\approx0.8536$, attained at $|+\rangle$ and $|0\rangle+i|1\rangle$.
*Proof.* The six states give $\frac14|1\pm\zeta|^2,\frac14|1\pm i^{-1}\zeta|^2$ and $\frac12$: values $c^2,s_8^2,c^2,s_8^2,\frac12,\frac12$. $\square$

**Lemma 0.2 ($F(T^{\otimes n})$, exact). PROVED (self-contained; also in Bravyi et al. 2019).** $F(T^{\otimes n})=c^{2n}=2^{-0.22845\,n}$.
*Proof.* $\ge$: take $|+\rangle^{\otimes n}$. $\le$: the unit state is $\phi^{\otimes n}$ with $\phi\phi^*=\Pi=\frac12(I+M)$, $M=(X+Y)/\sqrt2$. For a unit stabilizer state $s$ with unsigned stabilizer group $L\le\mathbb F_2^{2n}$ (Paulis $X^aZ^b$),
$$|\langle s,\phi^{\otimes n}\rangle|^2=\langle s|\Pi^{\otimes n}|s\rangle=2^{-n}\sum_{a}2^{-|a|/2}\sum_{b\subseteq a}\langle s|\sigma_{a,b}|s\rangle ,$$
where $\sigma_{a,b}$ is the Hermitian Pauli with $X$ on $a\setminus b$, $Y$ on $b$. Each term is $0$ unless $(a,b)\in L$, and then $\pm1$. For $a\in L_X$ (the $X$-projection of $L$) the admissible $b$ form a coset of $L_Z=L_X^\perp$ meeting $\mathbb F_2^{\mathrm{supp}\,a}$, so there are at most $|L_X^\perp\cap\mathbb F_2^{\mathrm{supp}\,a}|=2^{|a|}/|\pi_a(L_X)|$ of them ($\pi_a$ = restriction to $\mathrm{supp}\,a$). Hence $|\langle s,\phi^{\otimes n}\rangle|^2\le2^{-n}\Phi(L_X)$ with
$$\Phi(D):=\sum_{a\in D}\frac{2^{|a|/2}}{|\pi_a(D)|}\qquad(D\le\mathbb F_2^n).$$
Claim: $\Phi(D)\le(1+2^{-1/2})^n$. Induct on $n$ ($\Phi=1$ at $n=0$); let $D'$ be the projection of $D$ to the first $n-1$ coordinates. (i) $D\subseteq\{a_n=0\}$: $\Phi(D)=\Phi(D')$. (ii) $e_n\in D$: $D=D'\oplus\langle e_n\rangle$; the term of $(a',1)$ is $2^{-1/2}$ times that of $(a',0)$, so $\Phi(D)=(1+2^{-1/2})\Phi(D')$. (iii) otherwise $a\mapsto a'$ is injective on $D$ and $a_n=\lambda(a')$ with $\lambda\ne0$ linear on $D'$; for $\lambda(a')=0$ the term is unchanged, for $\lambda(a')=1$ it is multiplied by $\sqrt2$ or $1/\sqrt2$ (according as $|\pi_a(D)|=|\pi_{a'}(D')|$ or twice it). So $\Phi(D)\le\sqrt2\,\Phi(D')$. In all cases $\Phi(D)\le(1+2^{-1/2})\Phi(D')$ because $\sqrt2<1+2^{-1/2}$. Finally $2^{-n}(1+2^{-1/2})^n=c^{2n}$. $\square$

**Check of the brief's value.** "$\cos(\pi/8)^{2n}$" is correct for the fidelity of unit vectors; $\cos(\pi/8)^n$ is the amplitude. Numerically $-\log_2F(T^{\otimes n})=n\log_2\frac{4}{2+\sqrt2}=0.22845\,n$, amplitude exponent $0.11423\,n$ (line 03's $0.114$).

**Remark 0.3 (the constant is forced to be large). PROVED.** QPG gives $\chi(T^{\otimes n})\le2^{0.3963n+O(1)}$ (S0006), so any valid $C$ in the fidelity form satisfies $C\ge0.22845/0.3963=0.5765$; F-general needs $C\ge1$ on $W_n$ (§3) and $C\ge1.1335$ on $\Phi_7^{\otimes m}$ (§4).

**Literature position (read in `LITERATURE.md` §2, §8, §9 after the skeleton).** F-general is Mehraban–Tahmasbi Conjecture 1.13 ($\delta_k\ge1/\mathrm{poly}(k)$, where $\delta_k$ is the least fidelity of a rank-$\le k$ state). Known: $\delta_k\le F(W_{2k})=\frac9{8k}$ (S0032) and, by Sinha–Lovitz (S2301, S2305; arXiv:2610.06819), $\xi(\psi)\le2^{12\sqrt{k\log_2(2k)}}$ and $\xi\le2^k-1$, hence
$$F(\psi)\ \ge\ 2^{-\Lambda_{SL}(\chi(\psi))},\qquad \Lambda_{SL}(k):=\min\big(\log_2(2^k-1),\ 12\sqrt{k\log_2(2k)}\big).$$
So the exponential statement of line 03's Corollary 2.3 is superseded for all states. Define the **fidelity–rank profile** $\Lambda(k)=\sup\{\log_2(1/F(\psi)):\chi(\psi)\le k\}$ and its cubic version $G(k)$ (sup over cubic phase states only). Known window: $0.5765\log_2k-O(1)\le G(k)\le\Lambda(k)\le\Lambda_{SL}(k)$ and $\Lambda(k)\ge1.1335\lfloor\log_2k\rfloor$; the lower ends are $T^{\otimes n}$ with QPG (§3) and Theorem 4.3.



## 1. For cubic phases, $\log_2(1/F)$ is $\kappa$ up to a constant

Notation of line 03 §0: $P$ a nonclassical cubic on $\mathbb F_2^n$, $S=S_P=D^3P$, $\kappa,\mathrm{PR},\mathrm{AR}$, and $\|e(R)\|_{U^3}^8=2^{-\mathrm{AR}(S_R)}$.

**Theorem 1.1 (fidelity sandwich). PROVED.** For every nonclassical cubic $P$,
$$\tfrac14\,\mathrm{AR}(S_P)\ \le\ \log_2\frac1{F(e(P))}\ \le\ \kappa(S_P).$$
More precisely, a stabilizer state supported on a flat of codimension $k$ has fidelity at most $2^{-\mathrm{AR}/4-k/4}$ with $e(P)$.
*Proof.* Upper bound on $\log$: take $U$ of codimension $\kappa$ with $S|_U=0$; on each coset $b+U$, $P$ has vanishing signature, so it is a nonclassical quadratic there (line 03 Lemma 0.1) and $s=e(P)\mathbf 1_{b+U}$ is a stabilizer function with $|\langle s,e(P)\rangle|^2/(\|s\|^2\|e(P)\|^2)=|U|^2/(|U|2^n)=2^{-\kappa}$.
Lower bound: let $s=e(Q)\mathbf 1_A$, $A=a+W$, $\mathrm{codim}\,W=k$, $Q$ a nonclassical quadratic. Then the fidelity is $2^{-k}|\mathbb E_{x\in A}e(P-Q)(x)|^2$. Parametrise $A$ by $W$: $w\mapsto(P-Q)(a+w)$ is a nonclassical cubic with signature $S|_W$ (line 03 Lemma 0.2; $Q$ contributes nothing). By $|\mathbb Ef|\le\|f\|_{U^3}$, $|\mathbb E_A e(P-Q)|^2\le2^{-\mathrm{AR}(S|_W)/4}$. Iterating line 03 Lemma 2.1 along a flag of hyperplanes, $\mathrm{AR}(S|_W)\ge\mathrm{AR}(S)-3k$. So the fidelity is at most $2^{-k}2^{-(\mathrm{AR}-3k)/4}=2^{-\mathrm{AR}/4-k/4}$. $\square$

At $T^{\otimes n}$: $\mathrm{AR}/4=0.104n\le0.228n\le\kappa=n/2$. For full-support states at $T^{\otimes n}$ the better amplitude bound $(3/4)^{n/4}$ is Labib 2022 Prop 4.2 (= Prop 1.4(i) below); the flat case needs Lemma 2.1 of line 03.

**Corollary 1.2 ($\log(1/F)\asymp\kappa$). PROVED modulo literature.** With $\kappa\le\mathrm{PR}\le3\kappa$ (line 03 Lemma 0.3), $\mathrm{PR}\le5\,\mathrm{AR}$ over $\mathbb F_2$ (Moshkovitz–Zhu arXiv:2603.11038, also Lampert; quoted from `LITERATURE.md` §3, not re-checked) and Prop 1.4(ii) below:
$$\tfrac1{15}\,\kappa\ \le\ \tfrac1{15}\mathrm{PR}\ \le\ \log_2\frac1{F(e(P))}\ \le\ \kappa .$$
So on cubic phase states the stabilizer fidelity is a constant-factor proxy for $\kappa$, $\mathrm{PR}$ and $\mathrm{AR}$, uniformly in $n$.

**Proposition 1.4 (sharper constants; the derivative bound). PROVED.** Let $\beta(S)=\mathbb E_h2^{-\mathrm{rk}\,S(h,\cdot,\cdot)/2}$ (rank of the bilinear form $S(h,\cdot,\cdot)$ over $\mathbb F_2$). Then
(i) every full-support stabilizer state has fidelity $\le\beta(S_P)\le2^{-\mathrm{AR}(S_P)/2}$ with $e(P)$;
(ii) $\log_2\frac1{F(e(P))}\ge\frac13\mathrm{AR}(S_P)$;
(iii) $\beta(\Delta_n)=\big(\tfrac{1+2^{-1/2}}2\big)^n=c^{2n}=F(T^{\otimes n})$, so (i) is exact at $T^{\otimes n}$.
*Proof.* (i) $|\mathbb E_xe(R)|^2=\mathbb E_h\mathbb E_xe(D_hR)$ and $D_hR$ is a nonclassical quadratic whose bilinear part is $S(h,\cdot,\cdot)$; a $\mathbb Z_4$-quadratic phase $i^{q}$ with $q(x+y)=q(x)+q(y)+2B(x,y)$ has $|\mathbb Ei^q|^2=2^{-n}|\sum_{y\in\mathrm{rad}B}i^{q(y)}|\le2^{-\mathrm{rk}B}$. So $|\mathbb Ee(R)|^2\le\beta$. Cauchy–Schwarz and $\mathbb E_h2^{-\mathrm{rk}S(h)}=\Pr_{h,k}[S(h,k,\cdot)=0]=2^{-\mathrm{AR}}$ give $\beta\le2^{-\mathrm{AR}/2}$. (ii) For a codimension-$k$ flat, (i) on the flat and $\mathrm{AR}(S|_W)\ge\mathrm{AR}-3k$ give fidelity $\le2^{-k}2^{-(\mathrm{AR}-3k)/2}$; also fidelity $\le2^{-k}$; the minimum of the two is $\le2^{-\mathrm{AR}/3}$. (iii) $\Delta_n(h,\cdot,\cdot)=\mathrm{diag}(h)$ has rank $|h|$. $\square$

**Remark 1.3.** Both inequalities are attained up to the constant: $T^{\otimes n}$ has $\log_2(1/F)=0.457\kappa$, $CCZ^{\otimes m}$ has $\log_2(1/F)=m\log_2\frac{16}9=0.83m$ with $\kappa\le m$ ($F(CCZ)=9/16$ is multiplicative, BBCCGH Prop 1–2, quoted in `LITERATURE.md` §8), and $K^{(3)}_n$ has $\kappa=1$.


## 2. Question F is Conjecture E, and line 18 is line 03

**Theorem 2.1 (state by state). PROVED (b uses Moshkovitz–Zhu).** Let $P$ be a nonclassical cubic and $\chi=\chi(e(P))$.
(a) If $\log_2\chi\ge c\,\kappa(S_P)$ then $F(e(P))\ge\chi^{-1/c}$.
(b) If $F(e(P))\ge\chi^{-C}$ then $\log_2\chi\ge\mathrm{AR}(S_P)/(3C)\ge\kappa(S_P)/(15C)$.
*Proof.* (a) $\log_2(1/F)\le\kappa\le\frac1c\log_2\chi$ (Theorem 1.1). (b) $\frac13\mathrm{AR}\le\log_2(1/F)\le C\log_2\chi$ (Prop 1.4), and $\kappa\le\mathrm{PR}\le5\,\mathrm{AR}$. $\square$
So Question F, on any family of cubic phase states, is Conjecture E of line 03 on the same family, with constants changing by at most a factor 15. At $T^{\otimes n}$ both are the exponential bound $\chi(T^{\otimes n})\ge2^{\Omega(n)}$; neither has an intermediate content.

**Corollary 2.2 (the profiles coincide). PROVED (modulo MZ).** With line 03's $F_\mu(r)$:
$$\tfrac13F_{\mathrm{AR}}(k)\ \le\ G(k)\ \le\ F_\kappa(k)\ \le\ F_{\mathrm{PR}}(k)\ \le\ 5F_{\mathrm{AR}}(k).$$
So every "rank implies fidelity" statement for cubic phases, $G(k)\le g(k)$, is a "rank implies $\kappa$" statement of line 03 with $f\asymp g$, and conversely. The goal along $T^{\otimes n}$ is $G(k)\le k^{1/2-\delta}$, which gives $\chi(T^{\otimes n})\ge(0.228n)^{2/(1-2\delta)}$; this is line 03's Observation 1.1 again. **Line 18 is line 03 in the fidelity coordinate.**

**Corollary 2.3 (Sinha–Lovitz makes line 03's $f$ a square root). PROVED modulo S2301.** For every nonclassical cubic $P$,
$$\mathrm{AR}(S_P)\ \le\ 3\Lambda_{SL}(\chi)\ \le\ 36\sqrt{\chi\log_2(2\chi)},\qquad \kappa(S_P)\le\mathrm{PR}(S_P)\le180\sqrt{\chi\log_2(2\chi)} ,$$
i.e. $\chi(e(P))\ge\mathrm{AR}^2/(1296\log_2(2\chi))=\Omega(\mathrm{AR}^2/\log(\mathrm{AR}+2))$.
*Proof.* Prop 1.4(ii) and $F\ge2^{-\Lambda_{SL}(\chi)}$. For the last form: if $\chi\ge\mathrm{AR}^3$ there is nothing to prove, otherwise $\log_2(2\chi)\le3\log_2\mathrm{AR}+1$. $\square$
This replaces line 03's Theorem A ($\mathrm{AR}\le8(\chi-1)$) and gives $F_{\mathrm{AR}}(k)\le36\sqrt{k\log_2 2k}$: line 03's $f$ is $O(\sqrt{k\log k})$, one logarithm above the threshold $o(k^{1/2})$ that the goal needs. At $T^{\otimes n}$ it reproduces Sinha–Lovitz's $\Omega(n^2/\log n)$ (with a worse constant).

**Corollary 2.4 (random cubic and hypergraph phase states). PROVED modulo S2301.** With probability $\ge1-1/n$, a uniformly random nonclassical cubic phase state, and a uniformly random $3$-uniform hypergraph state, on $n$ qubits has $\chi\ge\Omega(n^2/\log n)$.
*Proof.* $\mathrm{AR}\ge n-\log_2(7n)$ with that probability (line 03 Lemma 5.2(i) and Cor 2.4), then Corollary 2.3. $\square$
This beats line 03's Lemma 5.5, which got only $(1-o(1))n/3$ from counting and noted counting cannot do better. It is also the "off-diagonal" case that `LITERATURE.md` §7 marks as new ("$\mathrm{AR}^2$ would give $\Omega(n^2)$" for generic cubic phase states, whose T-count is quadratic so the Mehraban–Tahmasbi route gives nothing). Novelty unchecked: round 31 (S2300–S2306) did the analogous step for $\mathrm{MOD}_3$ states; the magic-of-hypergraph-states literature may contain the fidelity bound.


## 3. Tests: Dicke, cat, hypergraph, few stabilizer states

The column $\varrho=\log_2(1/F)/\log_2\chi$ is computed with the best *upper* bound on $\chi$, so it is a lower bound on the true ratio. F (or MT Conj 1.13) fails on a family iff the true $\varrho$ is unbounded there.

| state | $\chi$ | $F$ | $\varrho$ | cubic? |
|---|---|---|---|---|
| $T^{\otimes n}$ | $\le2^{0.3963n}$ (S0006) | $c^{2n}=2^{-0.2284n}$ (Lemma 0.2) | $\ge0.576$ | yes |
| $T^{\otimes n}$, $n=1,2,3,4,6$ | $2,2,3,4,6$ | $c^{2n}$ | $0.23,0.46,0.43,0.46,0.53$ | yes |
| $\mathrm{cat}_m$ (S0002) | $\mathrm{cat}_6\le3$ (S0007), $\mathrm{cat}_7=6$ (S0012) | $\Theta(c^{2m})$, Lemma 3.1 | $\mathrm{cat}_6$: $[0.23,0.87]$ if $\chi=3$ | yes |
| $CCZ^{\otimes m}$ | $\le2^m$ | $(9/16)^m$ (BBCCGH) | $\ge0.83$ | yes |
| $K^{(3)}_n$ hypergraph | $\le2$ | $\ge1/2$ ($\kappa=1$) | $\le1$ | yes |
| random cubic / hypergraph | $\Omega(n^2/\log n)$ (Cor 2.4), $\le2^{\kappa}$ | $\le2^{-(n-\log_27n)/3}$ | open | yes |
| $W_n$ | $\lceil n/2\rceil$ (S0030) | $9/(4n)$ (S0032) | $\to1$ | no |
| $D^n_2$ | $\le\frac{19}{240}n^2(1+o(1))$ (round 21) | $\frac{225}{32}\binom n2^{-1}$ (round 4-D) | $\to1$ | no |
| $D^n_3$ | $\le\frac1{14}\binom n3(1+o(1))$ (S0064) | $\frac{225}8\binom n3^{-1}$ (S0063) | $\to1$ | no |
| $D^n_k$, $k$ fixed | $\le\binom nk$ | $\Theta_k(\binom nk^{-1})$, Lemma 3.2 | $\ge1-o(1)$ | no |
| rank 2 | 2 | $\ge1/3$ (S2301); $5/12$ attained (`LITERATURE.md` §8) | $1.26$ attained, $\le1.58$ | — |

**Lemma 3.1 (cat). PROVED.** With $\mathrm{cat}_m=\sqrt2\,\Pi_{\rm ev}\phi^{\otimes m}$ (unit; $\Pi_{\rm ev}=\frac12(I+Z^{\otimes m})$): $c^{2m}(1-\tan^m\frac\pi8)^2\le F(\mathrm{cat}_m)\le2c^{2m}$.
*Proof.* Upper: $\langle s,\mathrm{cat}_m\rangle=\sqrt2\langle\Pi_{\rm ev}s,\phi^{\otimes m}\rangle$ and $\Pi_{\rm ev}s\in\{0,s,2^{-1/2}s'\}$; use Lemma 0.2. Lower: $s=\sqrt2\Pi_{\rm ev}|+\rangle^{\otimes m}$ gives overlap $2^{-m}\big((1+\zeta)^m+(1-\zeta)^m\big)$, of modulus $\ge c^m(1-\tan^m\frac\pi8)$ since $|1-\zeta|/|1+\zeta|=\tan\frac\pi8$. $\square$
So F on cat states is $\chi(\mathrm{cat}_m)\ge2^{\Omega(m)}$, the same statement as for $T^{\otimes m}$ (S0016: $\chi(T^{\otimes m})\ge\chi(\mathrm{cat}_m)+1$).

**Lemma 3.2 (Dicke). PROVED.** For $k\le n$: $\max_m\binom mk^22^{-m}\le F(D^n_k)\binom nk\le\max_d\big(\sum_{j\le k}\binom dj\big)^22^{-d}$. Both sides depend on $k$ only, so $F(D^n_k)=\Theta_k(\binom nk^{-1})$; for $k\to\infty$ the right side is $2^{O(k)}$ and $F(D^n_k)\le(Ck/n)^k$.
*Proof.* A unit stabilizer state on a $d$-flat $A$ has overlap $\le|A\cap\Lambda_k|/\sqrt{2^d\binom nk}$. Choose an information set $I$ of $A$ ($|I|=d$, projection $A\to\mathbb F_2^I$ bijective): a weight-$k$ point has weight $\le k$ on $I$, so $|A\cap\Lambda_k|\le\sum_{j\le k}\binom dj$. Lower: $|+\rangle^{\otimes m}|0\rangle^{\otimes n-m}$. $\square$
S0032 and S0063 are the exact values at $k=1,3$. **F-general on $D^n_k$ is the statement $\chi(D^n_k)\ge n^{k/C-o(1)}$**: for $k>2C$ it is a superquadratic Dicke bound, stronger than S0045 for large $k$. So Dicke states cannot test F either way with present knowledge; they only show $C\ge1$ (Theorem 4.3 below gives $C\ge1.1335$ for F-general).

**Outcome.** Every family with a proved upper bound on $\chi$ has $\varrho\le1+o(1)$ or a bounded $\varrho$ coming from QPG-type identities. No family is known with $\varrho\to\infty$, nor with $\log_2(1/F)\ge(\log_2\chi)^{1+\epsilon}$. On cubic phases every entry is a $\kappa$-versus-$\log\chi$ test (Theorem 2.1), i.e. a test of Conjecture E, exactly as in line 03 §4.


## 4. The linear form of F is false: a multiplicative rank-2 state

Conjecture H of rounds 3-W/4-D (`attacks/round4-D/00-brief.md`, F1) is the $C=1$ case: $\delta_k\ge c/k$. Rank-2 states with $F<\frac12$ exist (`LITERATURE.md` §8: $F=5/12$); the obstacle to tensoring them was multiplicativity of $F$. Here is a rank-2 state where multiplicativity is provable.

Let $\Phi_N=|0^N\rangle-|+^N\rangle$ (unnormalised), $\epsilon=2^{-N/2}$, $\|\Phi_N\|^2=2-2\epsilon$.

**Lemma 4.1. PROVED.** For $N\ge7$, every unit stabilizer state $u$ has $|\langle u,\Phi_N\rangle|\le1-\epsilon$, with equality at $|0^N\rangle$. So $\chi(\Phi_N)=2$ and $F(\Phi_N)=\frac{1-\epsilon}2<\frac12$.
*Proof.* Let $u$ live on a $d$-flat $A$, $a=\langle u,0^N\rangle$, $b=\langle u,+^N\rangle$. Then $|a|\le2^{-d/2}$ ($a=0$ unless $0\in A$) and $|b|\le2^{-N/2}2^{-d/2}|A|=2^{(d-N)/2}$. For $1\le d\le N-1$, $|a-b|\le2^{-d/2}+2^{-(N-d)/2}\le2^{-1/2}+\sqrt2\epsilon\le1-\epsilon$ (convexity in $d$; last step needs $\epsilon\le0.121$, i.e. $N\ge7$). For $d=0$, $u\propto|y\rangle$: $|a-b|=1-\epsilon$ if $y=0$, else $\epsilon$. For $d=N$: if $u\propto|+^N\rangle$ then $|a-b|=1-\epsilon$, otherwise $|b|\le2^{-1/2}$ and $|a-b|\le\epsilon+2^{-1/2}$. $\square$

**Lemma 4.2 (multiplicativity). PROVED.** For $N\ge7$ and every state $\Psi$ on any number of qubits, $F(\Phi_N\otimes\Psi)=F(\Phi_N)F(\Psi)$.
*Proof.* $\ge$ is trivial. Let $s$ be a unit stabilizer state on $A\otimes B$ ($A$ the $N$ qubits of $\Phi_N$). By the stabilizer Schmidt form (Fattal et al. 2004) there are Cliffords $C_A,C_B$ with $(C_A\otimes C_B)s=|\Phi^+\rangle^{\otimes e}\otimes|0\rangle_{A_2}\otimes|0\rangle_{B_2}$, the $e$ Bell pairs joining $A_1\subseteq A$ to $B_1\subseteq B$. Then
$$\langle s,\Phi_N\otimes\Psi\rangle=2^{-e/2}\langle\overline{\phi''}\otimes|0\rangle_{B_2},\,C_B\Psi\rangle,\qquad \phi''=\langle0|_{A_2}C_A\Phi_N\ \ (\text{on }e\text{ qubits}).$$
If $e=0$ the overlap factorises and is $\le(1-\epsilon)\sqrt{F(\Psi)}\|\Psi\|$ by Lemma 4.1. If $e\ge1$: $\phi''=\langle0|_{A_2}C_A|0^N\rangle-\langle0|_{A_2}C_A|+^N\rangle$ is a sum of two scaled stabilizer states of norms $\sqrt p,\sqrt q$, where $p=\langle0^N|P_U|0^N\rangle$, $q=\langle+^N|P_U|+^N\rangle$ and $P_U=C_A^\dagger(I\otimes|0\rangle\langle0|_{A_2})C_A$ projects onto a stabilizer code $U$ with stabilizer group $\mathcal G$, $|\mathcal G|=2^{N-e}$. Writing $P_U=2^{-(N-e)}\sum_{g\in\mathcal G}g$, $p\le2^{-(N-e)}|\mathcal G_Z|$ and $q\le2^{-(N-e)}|\mathcal G_X|$ (the $Z$-type and $X$-type subgroups), and $\mathcal G_Z\cap\mathcal G_X=\{I\}$ gives $pq\le2^{-(N-e)}$. With $p,q\le1$, $(\sqrt p+\sqrt q)^2\le1+pq+2\sqrt{pq}\le(1+2^{-(N-e)/2})^2$. Each conjugated stabilizer term $\bar t\otimes|0\rangle_{B_2}$ is a unit stabilizer state on $B$, so
$|\langle s,\Phi_N\otimes\Psi\rangle|\le2^{-e/2}(\sqrt p+\sqrt q)\sqrt{F(\Psi)}\|\Psi\|\le(2^{-1/2}+\epsilon)\sqrt{F(\Psi)}\|\Psi\|$, and $2^{-1/2}+\epsilon\le1-\epsilon$ for $N\ge6$. In both cases $|\langle s,\Phi_N\otimes\Psi\rangle|^2\le(1-\epsilon)^2F(\Psi)\|\Psi\|^2=F(\Phi_N)\|\Phi_N\|^2F(\Psi)\|\Psi\|^2$. $\square$

**Lemma 4.2' (the general criterion). PROVED (same proof).** For a state $\Phi$ on $N$ qubits let $\xi_U$ be the extent computed with stabilizer states inside a stabilizer code $U$. If $2^{-e}\xi_U(P_U\Phi)\le F(\Phi)\|\Phi\|^2$ for every $1\le e\le N$ and every stabilizer code $U$ of dimension $2^e$, then $F(\Phi\otimes\Psi)=F(\Phi)F(\Psi)$ for all $\Psi$. This is the many-qubit form of the one-qubit mechanism of S1701 ("$\xi(\phi)\le2F(\phi)$"); for $e=N$ it needs $\xi(\Phi)\le2^NF(\Phi)\|\Phi\|^2$.

**Check (second derivation of Lemma 4.2, without the transport).** Write $\langle s,\Phi_N\otimes\Psi\rangle=\langle s,|0^N\rangle\Psi\rangle-\langle s,|+^N\rangle\Psi\rangle$. For a stabilizer state $u$ on $A$, $(\langle u|\otimes I)s=\alpha_u t_u$ with $t_u$ a unit stabilizer state on $B$ and $|\alpha_u|^2=\langle u|\rho_A|u\rangle$, where $\rho_A=2^{-e}P_U$ is the reduced state. So for $e\ge1$ the overlap is at most $(|\alpha_0|+|\alpha_+|)\sqrt{F(\Psi)}\|\Psi\|=2^{-e/2}(\sqrt p+\sqrt q)\sqrt{F(\Psi)}\|\Psi\|$, the same bound. For $e=0$ the triangle inequality would give $1+\epsilon$, which is why the product case needs the signed single-copy analysis of Lemma 4.1. Spot check at $m=2$, $e=1$ (one Bell pair across the blocks, all else $|0\rangle$): the overlap is $2^{-1/2}(1-2\epsilon+2^{-6})\approx0.59$, below the bound $(2^{-1/2}+\epsilon)(1-\epsilon)\approx0.73$ and below $(1-\epsilon)^2\approx0.83$.

**Theorem 4.3 (Conjecture H is false). PROVED.** $\Psi_m=\Phi_7^{\otimes m}$ ($7m$ qubits) has $\chi(\Psi_m)\le2^m$ and $F(\Psi_m)=\big(\frac{1-2^{-7/2}}2\big)^m$, so $F\cdot\chi\le(0.9116)^m\to0$ and $\delta_k\le k^{-1.1335}$ for $k=2^m$. The polynomial form (MT Conj 1.13) is untouched: on this family $\varrho\to1.1335$.
*Proof.* Lemma 4.2 by induction on $m$, Lemma 4.1, and $\chi(\Phi_7)=2$. $\square$


**Remark 4.4 (what it corrects, and what it does not).**
- `writeup/wstate/main.tex` §Discussion ("Fidelity and rank") says no family is known whose fidelity decays faster than the reciprocal of its rank. Theorem 4.3 is such a family: $F_{\min}(k)\le k^{-1.1335}$. The paper's other sentence, that $F_{\min}(k)\ge c/k$ would give the exact-rank Bravyi–Gosset bound, stays true but its hypothesis is now false. (I did not edit the paper.)
- Single-copy values: rank-2 states have $F\ge\frac13$ (Sinha–Lovitz $\xi\le2^k-1$ at $k=2$), so rank-2 tensor powers can give at most exponent $\log_23=1.585$; the $F=5/12$ example would give $1.263$ if its fidelity is multiplicative.
- Cubic phase states: none of the tested ones has $F\chi<1$ ($T^{\otimes2}$: $1.46$; $CCZ$: $1.125$; $\mathrm{cat}_6$: $\ge1.15$ if $\chi(\mathrm{cat}_6)=3$, and $\ge0.77$ in any case, so $\mathrm{cat}_6$ is the one cubic candidate worth an exact computation of $F$ and $\chi$). The $C=1$ form restricted to cubic phases, $F(e(P))\ge c/\chi(e(P))$, is still open; at $T^{\otimes n}$ it is $\chi(T^{\otimes n})\ge c\,2^{0.2284n}$.
- Theorem 4.3 says nothing about MT Conj 1.13: $\varrho$ stays bounded ($1.1335$).

## 5. Restricted classes, and what survives

**Classes where a polynomial F holds. PROVED (all elementary or carded).**
- *Well-conditioned decompositions:* if $\psi=\sum_{j\le r}c_js_j$ with Gram matrix $G$, then $\sum_j|\langle s_j,\hat\psi\rangle|^2\ge\lambda_{\min}(G)$, so $F\ge\lambda_{\min}(G)/r$. In particular pairwise overlaps $\le\frac1{2r}$ give $F\ge\frac1{2r}$ (Gershgorin); this is Sinha–Lovitz's small-cluster branch.
- *One code:* if all terms lie in a stabilizer code of dimension $d$, then $F\ge1/d$ (SL Lemma 3.1, S2300).
- *Pauli-sum class* $F\ge1/(2\chi+1)$ (W paper, Cor. "fidelity"); *radius-2 ball class* $F\ge1/(15\chi^2)$ (round 4-D).
- *Cubic phases with $\chi\ge2^{c\kappa}$:* $F\ge\chi^{-1/c}$ (Theorem 2.1(a)); this is circular, since it assumes Conjecture E on the family.
Each of these is a statement about the decomposition, not the state. The minimal decompositions of $T^{\otimes n}$ are the unknown object: if $\chi(T^{\otimes n})$ is subexponential, then $F\ge\lambda_{\min}/r$ and $\|c\|_1\ge\cos^{-n}(\pi/8)$ (original brief) force them to be exponentially ill-conditioned, so they lie outside the first class, and outside the second unless the code has exponential dimension.

**Ill-conditioning alone does not lower fidelity. PROVED (example).** With $g_j=|+\rangle^{\otimes j}|1\rangle|0\rangle^{\otimes(m-j-1)}$ ($0\le j<m$) and $f=|+\rangle^{\otimes m}$, the family $\{g_j\}\cup\{f\}$ is linearly independent with $\lambda_{\min}(G)\le2^{-m}$ (indeed $f-\sum_j2^{-(m-j)/2}g_j=2^{-m/2}|0^m\rangle$), but the near-null vector is the stabilizer state $|0^m\rangle$. The domain-wall family $|1^{j-1}\rangle|+\rangle|0^{m-j}\rangle$ has Gram $I+\frac12A_{\mathrm{path}}$ and $\lambda_{\min}\approx\pi^2/(2m^2)$, and its near-null vector is spread over the $m+1$ orthonormal basis states $|1^i0^{m-i}\rangle$, so its fidelity is $\Theta(1/m)$. Small fidelity needs the near-null directions to be magic, which is what $T^{\otimes n}$ would require and what no known construction provides.

**What survives (OPEN).**
- MT Conj 1.13: $\Lambda(k)=O(\log k)$. Known: $1.1335\lfloor\log_2k\rfloor\le\Lambda(k)\le12\sqrt{k\log_2(2k)}$ (Theorem 4.3, S2301).
- The cubic gap: $G(k)\le k^{1/2-\delta}$ gives the goal (Corollary 2.2), and Sinha–Lovitz gives $G(k)\le\Lambda(k)=O(\sqrt{k\log k})$. A universal fidelity–rank bound can beat $\tilde\Omega(n^2)$ at $T^{\otimes n}$ only if $\Lambda(k)=O(k^{1/2-\delta})$, which needs a new mechanism beyond code merging plus Pauli block elimination (whose $\sqrt k$ comes from balancing $(2k)^{4r}$ against $2^{k/r}$).
- Whether some state has $\chi\le k$ and $\log_2(1/F)\ge k^{1/2-o(1)}$. That would cap every universal fidelity–rank argument at $\tilde O(n^2)$. I have no candidate: tensor powers keep $\varrho$ bounded, and sums of tensor powers average fidelities.


## 6. Verdict

1. **The value at $T^{\otimes n}$ is right:** $F(T^{\otimes n})=\cos^{2n}(\pi/8)=2^{-0.2284n}$ for unit vectors (Lemma 0.2, self-contained); $\cos^n(\pi/8)$ is the amplitude.
2. **On cubic phases, Question F is Conjecture E** (Theorem 2.1), because $\frac13\mathrm{AR}\le\log_2(1/F)\le\kappa$ (Theorem 1.1, Prop 1.4). Every intermediate "rank implies fidelity" bound is line 03's $f$ in another coordinate (Corollary 2.2). Kill criterion met: at $T^{\otimes n}$ the line restates the exponential conjecture, and its sub-exponential versions restate line 03.
3. **The literature already gives the best version of the line:** Sinha–Lovitz (S2301) plus Prop 1.4 give $\mathrm{AR}\le36\sqrt{\chi\log_2(2\chi)}$ for every cubic phase (Corollary 2.3). This upgrades line 03's linear Theorem A to a square root and gives $\chi=\Omega(n^2/\log n)$ for random cubic and random hypergraph phase states (Corollary 2.4). The goal is exactly one $\log$ plus $k^{\delta}$ beyond: $G(k)\le k^{1/2-\delta}$.
4. **The linear form is false** (Theorem 4.3): $\Phi_7^{\otimes m}$ has rank $\le2^m$ and fidelity $2^{-1.1335m}$, refuting Conjecture H ($\delta_k\ge c/k$) and correcting the W paper's discussion. The polynomial form (MT Conj 1.13) and the cubic $C=1$ form remain open.
5. **Tests** (§3): Dicke, cat, $CCZ$, hypergraph and rank-2 states all have bounded $\varrho$; F on Dicke states is $\chi(D^n_k)\ge n^{k/C}$, on cat states it is the $T$ statement.

**Recommendation.** Close line 18 as a route to the goal; it is line 03 plus Sinha–Lovitz. Adopt Corollaries 2.3–2.4 (a real, if quadratic, gain on general cubic phases) and Theorem 4.3 (a clean negative on the fidelity–rank conjecture). The only live question it isolates is whether Pauli-block elimination can be beaten on cubic phases, $G(k)=O(k^{1/2-\delta})$, and nothing here suggests a mechanism.

## Hand-back

- **Normalisation checked:** $F(T^{\otimes n})=\cos^{2n}(\pi/8)=2^{-0.2284n}$ (fidelity of unit vectors; amplitude $\cos^n$), with a new elementary Pauli-count proof (Lemma 0.2, S6640).
- **PROVED: cubic fidelity sandwich** $\frac13\mathrm{AR}(D^3P)\le\log_2(1/F(e(P)))\le\kappa(D^3P)$ (S6641, S6642); full-support version $\le\beta(D^3P)$, exact at $T^{\otimes n}$ (S6643).
- **Kill:** on cubic phases Question F is Conjecture E state by state (S6644), and every sub-exponential "rank implies fidelity" bound is line 03's $f$. At $T^{\otimes n}$ F is the exponential bound.
- **PROVED via Sinha–Lovitz (S2301):** every cubic phase has $\mathrm{AR}\le36\sqrt{\chi\log_2 2\chi}$ (S6645), replacing line 03's linear Theorem A; random cubic and random 3-uniform hypergraph states have $\chi=\Omega(n^2/\log n)$ (S6646), beating line 03's counting bound $n/3$. Goal $\Leftrightarrow$ improving SL to $k^{1/2-\delta}$ on cubic phases.
- **PROVED negative: Conjecture H ($\delta_k\ge c/k$) is false.** $\Phi_7=|0^7\rangle-|+^7\rangle$ has $\chi=2$, $F=(1-2^{-3.5})/2$, and $F$ is multiplicative on it (stabilizer Schmidt form plus a $Z$/$X$ subgroup count, S6647–S6649). So $F_{\min}(k)\le k^{-1.1335}$, contradicting the sentence in `writeup/wstate/main.tex` §Discussion that no such family is known (paper not edited). MT Conj 1.13 (polynomial) is untouched.
- **Tests:** Dicke ($F=\Theta_k(\binom nk^{-1})$), cat ($\Theta(c^{2m})$), $CCZ$, hypergraph, rank-2: all bounded ratio $\log(1/F)/\log\chi$; no family with $\log(1/F)\ge(\log\chi)^{1+\epsilon}$.
- **Open:** cubic $C=1$ form (S6650); MT Conj 1.13; whether any state has $\log_2(1/F)\ge\chi^{1/2-o(1)}$ (would cap universal fidelity arguments at $\tilde O(n^2)$).
- **Novelty unchecked:** whether the ledger already carries $F(T^{\otimes n})$ or a Conjecture H card (no Grep); hypergraph-magic literature for S6641. Coordinator: wire S6644 as a reduction between line 03's Question F (S6350) and its Conjecture E card.
