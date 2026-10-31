# Referee N52 (round 36)

Cards: S2340, S2341, S2343. Verdicts were written before opening the referee file `attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md` or any History. File 47, opened afterwards as a listed proof pointer, gives no proof that changes them: it audits Parts 1-2 of S2341 only and never touches Part 3.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2340 | Wrong | no | Middle link $\frac{2^n}{\lvert G_1\cap G_2\rvert}2^{-n}$ of the overlap chain is false: $n=1$, $s_1=s_2=\lvert 0\rangle$ gives $1/2\ne 1$; correct is $\lvert G_1\cap G_2\rvert 2^{-n}$. Link not in the route. All other clauses proved. |
| S2341 | Wrong | no | Part 3 drops the route's $\lvert L\rvert$ hypothesis: disjoint deep hyperplanes over point pieces meet every hypothesis and (a), (b) both fail. Strict $r<2\log_2(\cdot)$ fails at $\alpha=1$. Parts 1, 2 otherwise stand. |
| S2343 | Minor | yes | All three clauses proved; route proof needs only S2240(1)-(2). Card proof cites S2241 where S2240(2) and S2242(1) are meant, a one-line repair; S2240 missing from `uses`. |

## 2. Clauses that stand

**S2340.** All of Part 1: $\chi_{12}$ homomorphism, kernel bijection with $H_1\cap H_2$, $\chi_{12}$ trivial iff $P_1P_2\ne0$, the order of $H_1\cap H_2$, the merged dimension. Part 2: the formula for $G_l$, the index formula, $\dim\mathcal{C}(s_1,s_2)$, and the outer members of the overlap chain, $\|P_1P_2\|_{\mathrm{op}}^2=|\langle s_1|s_2\rangle|^2=\mathbf{1}_{\langle s_1|s_2\rangle\ne0}\,2^{-(\mathrm{codim}_{W_1}W_{12}+\mathrm{codim}_{W_2}W_{12}+r_{12})}$. Only the middle link is false. The true link is $\mathbf{1}_{\langle s_1|s_2\rangle\ne0}\,|G_1\cap G_2|\,2^{-n}$, which equals $\mathbf{1}_{\langle s_1|s_2\rangle\ne0}/\dim\mathcal{C}(s_1,s_2)$ as in route Theorem 1.1(2). The successor needs one term changed.

**S2341.** Part 1 in full. Part 2, for $A_l\cap A_{l'}\ne\emptyset$: single-atom confinement, the overlap lower bound, the first bullet with $r_{ll'}\le2\log_2(1/(2\alpha_{ll'}-1))$ in place of $<$, the second bullet in full. Part 3 is false as sealed; it holds with $\dim A_l>T_*+2$ replaced by $|A_l\cap U_{\le T_*}|\le\frac1{16}2^{\dim A_l}$ (proof in the notes), with (a), (b) and $\kappa$ unchanged.

## 3. `uses` corrections

- **S2340.** Remove S2240: the card cites it for $\tau_l(x+a)/\tau_l(x)$, which S2240 does not contain, and route Theorem 1.1 never needs it. Nothing to add. S0001 stays as definition.
- **S2341.** Remove S2241: cited for the 1-cell covering, which is S2240(2). Remove S2142: setup only, never invoked. Keep S0001, S2240, S2242, S2340. In Part 1 the card writes S2240 for the Gauss-sum modulus; that is S2340(2).
- **S2343.** Add S2240: invoked for the congruence and 1-cell emptiness. Remove S2241: miscited for S2240(2) and S2242(1). Remove S2142 and S2243: setting and comparison only. Keep S0001, S2242, S2342 for the card's proof; the route's own proof needs only S2240.

## 4. Notes

**S2340**
- Part 1 checked by $\operatorname{Tr}(P_1P_2)=\frac{2^n}{|H_1||H_2|}\sum_{g\in G_1\cap G_2}\chi_{12}(g)$ from the route. The card's line $\varepsilon_l(gh)=\varepsilon_l(g)\varepsilon_l(h)$ is false for fixed Hermitian lifts: $H=\langle XX,ZZ\rangle$ has $XX\cdot ZZ=-YY$, so $\varepsilon$ is not a character. The cocycle squares away in $\chi_{12}$, so the sealed claim about $\chi_{12}$ stands; only the name "sign character" is loose.
- Part 2: $G_l$ re-derived from $\lambda(x+a)=\lambda(x)+\lambda(a)-2\lambda(x)\lambda(a)$ and the polar form of $q$; the count of $G_1\cap G_2$ re-derived, valid also for disjoint flats. Tested on $|0\rangle,|1\rangle$; $|0\rangle,|+\rangle$; $|+\rangle,|{+i}\rangle$.
- Counterexample. $n=1$, $s_1=s_2=|0\rangle$: $A_l=\{0\}$, $W_l=0$, $\tau_l=1$, $G_1\cap G_2=\{I,Z\}$ of order 2. The chain reads $1=\frac{2}{2}\cdot\frac12=1$. The same order 2 gives the sealed $\dim\mathcal{C}=2^n/|G_1\cap G_2|=1$, so the notation is not in doubt.
- The link says overlap$^2=\dim\mathcal{C}\cdot2^{-n}$; the true law is overlap$^2=1/\dim\mathcal{C}$. They agree only when $|G_1\cap G_2|^2=2^n$. Users of the final expression are unaffected.

**S2341**
- Part 1 re-derived: the relative phase on $W_{ll'}$ is $\kappa\,i^{\mu}(-1)^{Q}$ with $\mu=\lambda_l+\lambda_{l'}$, its form is $\widetilde B_{\tau_l}-\widetilde B_{\tau_{l'}}$ and $B(w,w)=\mu(w)$. Cases $r=0$ (density $\le\frac12$), $r=1$ ($\mu\ne0$, density $\le\frac14+\frac1{2\sqrt2}$), $r\ge2$ all check.
- Part 2 main bound: triangle inequality, fine. For disjoint flats $c(l,l')$ is undefined; read as $A_l\cap A_{l'}\ne\emptyset$.
- Strict clause, counterexample. $k=1$, $n=3$, $T_*=1$, $e_{\mathrm{sh}}=0$, $A$ the even-weight plane: $\mathbf{1}_{\Lambda_1}=\delta_{100}+\delta_{010}+\delta_{001}+\varpi^{-3}\mathbf{1}_A-\varpi^{-3}\mathbf{1}_A$. Then $U_{\le T_*}=\Lambda_1$ misses $A$, $\alpha=1$, $r=0$, and the clause reads $0<0$. With distinct rays: $\sum_{x\text{ odd}}(\mathbf{1}_{\Lambda_1}(x)-\varpi^{-3})\delta_x+\varpi^{-3}\mathbf{1}_{\mathbb{F}_2^3}-\varpi^{-3}\mathbf{1}_A$, same numbers. The route has only the non-strict form.
- Part 3, counterexample. $k=1$, $n=5$, $T_*=1$, $e_{\mathrm{sh}}=0$, $A_1=\{x_1=0\}$, $A_2=\{x_1=1\}$: $\mathbf{1}_{\Lambda_1}=\varpi^{-3}\mathbf{1}_{A_1}+\varpi^{-3}\mathbf{1}_{A_2}+\sum_{x}(\mathbf{1}_{\Lambda_1}(x)-\varpi^{-3})\delta_x$. All 32 point coefficients are non-zero, so $U_{\le T_*}=\mathbb{F}_2^5$. $H=H_{\mathrm{deep}}=\{1,2\}$, $m=2$, $\kappa=0$, $e_1=3$, $\dim A_1=4>3=T_*+2$. (a) needs $|\langle s_1|s_2\rangle|>0$ but the flats are disjoint; (b) needs two partners and there is one. Same for any $n\ge k+4$.
- Cause: the card's $|A_l\cap U_{\le T_*}|\le2^{T_*}$ counts one flat, but $U_{\le T_*}$ is a union of $|L|$ flats. The route assumes $\dim A_l\ge T_*+\lceil\log_2(8|L|)\rceil$; the card dropped it. The card's branch $\dim(A_l\cap A_{l'})\le T_*+2$ asserts a non-empty triple with no argument.
- The route's own version is not proved either: in its subcase $S_3<\frac18$ the off-atom points may all lie in $U_{\le T_*}$, and neither its Branch 2 mass claim nor its triple follows.
- Repair, as fractions of $|A_l|$. Assume $|A_l\cap U_{\le T_*}|\le\frac1{16}$. S2240(2) gives $\sum_{l'}|A_{ll'}|\ge\frac{15}{16}$; partners with $c\ge\kappa+2$ carry at most $(m-1)2^{-\kappa-2}\le\frac14$, so $B_0=\{c\le\kappa+1\}$ carries at least $\frac{11}{16}$. If (a) and (b) fail, every $l'\in B_0$ has non-constant phase, so by Parts 1-2 at least $\frac14$ of $A_{ll'}$ is off the cell; other deep flats cover at most $(m-2)2^{-2\kappa-5}\le\frac1{16}|A_{ll'}|$ of it; so $|A_{ll'}\cap U_{\le T_*}|\ge\frac3{16}|A_{ll'}|$.
- Summing gives at least $\frac{33}{256}$; Bonferroni gives at most $\frac1{16}+\binom{m-1}{2}2^{-2\kappa-5}\le\frac{20}{256}$. Contradiction. The route's constant $\frac18$ does not survive this count.

**S2343**
- Card proof checked: on $X_2$, $|J(x)|\in\{0,2\}$ by S2240(2); common depth on a component by S2242(1); Case 2 by S2342(2)-(3). I rechecked S2342(2): $1+\zeta\in\varpi^3R$ with $\zeta\in\mu_4$ forces $\zeta=-1$.
- Repair of citations: "By S2241 ... $e_l\le e_{\mathrm{sh}}$" should be S2240(2); "By S2241(2), all vertices ... share a common valuation depth" should be S2242(1).
- Route proof also checked: tree propagation gives $g_l=\omega_lg_r+w_l$ with $w_l\in\varpi^{-e_{\mathrm{sh}}}R$; $\alpha(x)$ is $0$ or has valuation 1 or 2; Cases A, B give clause 2. It absorbs no phases, so "exact same pieces" holds literally. In the card's normalized proof, multiply $\tilde c_l$ by the unit $\omega_l$ to return to the original $s_l$.
- Clause 3: $\tilde c_{l_0}=0$ can remove pieces, so "remains $|H|$" counts indices; the true bound is $\le|H|$.
- $s_l$ here is the unit-entry piece $\tau_l\mathbf{1}_{A_l}$, not the normalized $|s_l\rangle$ of S2340-S2341.

## 5. Flags outside the batch

- S2342 card proof, Part 2, cites S2241 for $e_{l_1}=e_{l_2}$; that is S2242(1).
- Sealed S2343 has no slicing bound: clause 2 is the valuation bound only. File 47 Theorem 4.1(2) and S3906 cite "S2343(2)"; check they do not mean route Theorem 3.2(2).
- Cards citing S2341 Part 3 or route Theorem 2.1(3) need the corrected hypothesis of section 2.
- Route 03 Theorem 2.1(3) Branch 2, the $\frac18$ mass in $\operatorname{Ov}_3(H_{\mathrm{deep}})$, is not proved in the subcase $S_3<\frac18$.
- File 47's audit of S2340 and S2341 did not check the chain link or Part 3.
