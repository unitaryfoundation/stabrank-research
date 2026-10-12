# Round 30 route 10: referee of route 01 (bounded depth, depth-3 structure)

Status: complete. All nine cards pass (three Correct, six Correct after small fixes, none Wrong); cards set to `refereed`.

Referee of `attacks/round30-structure/01-bounded-depth.md` and cards S1620 to S1628 in `cards-01/`.

## Verdict table

| card | verdict | fix |
|---|---|---|
| S1620 | Correct | none |
| S1621 | Correct | none |
| S1622 | Correct | none |
| S1623 | Correct after fixes | Statement wording: $H:=H_1$ (hypothesis flat not unique) |
| S1624 | Correct after fixes | Statement: define $g_j=1+\varpi^3z_j$, $\rho=g_2/g_1$ |
| S1625 | Correct after fixes | Statement parenthetical on depth units |
| S1626 | Correct after fixes | Statement: "superlinear" replaced by $n^{1+\epsilon}$ (and $f\le F_3$ form); title "iff" made one-directional |
| S1627 | Correct after fixes | `uses` + S0663, S0316 to `related` |
| S1628 | Correct after fixes | Description: "first cell" restricted to the second layer |

## S1620

Re-derivation. $e^{\min}(\mathbf 1_{\Lambda_k})$ is the least $e^{\min}(V,\mathbf 1_{\Lambda_k})$ over rank-attaining spans ([[S0100]], as in [[S0624]], [[S0727]]). Pick one with $e'=e^{\min}(V,\cdot)\le e$; $\dim V=\chi(D^n_k)$. [[S0620]] (refereed, every $k\ge2$, every span, no constants hidden) gives $\chi\,D_k(a_N-1+\lceil\frac k2(e'+3)\rceil)\ge N$, and $T\mapsto D_k(T)$, $e'\mapsto\lceil\frac k2(e'+3)\rceil$ are nondecreasing, so $\chi\ge N/D_k(T_e)$ and, $\chi$ being an integer, $\ge\lceil N/D_k(T_e)\rceil$. Clean form, step by step:
- $D_k(T)=\sum_{j\le k}\binom Tj\le\sum_{j\le k}\binom Tj\binom k{k-j}=\binom{T+k}k\le(T+k)^k/k!$ (Vandermonde; every $\binom k{k-j}\ge1$). Correct.
- $N=\frac{n(n-1)\cdots(n-k+1)}{k!}\ge\frac{(n-k+1)^k}{k!}$. Correct.
- $\log_2N\le k\log_2n-\log_2k!\le k\log_2n-1$ ($k\ge2$), so $a_N\le\lceil k\log_2n\rceil-1<k\log_2n$. Correct.
- $\lceil\frac k2(e+3)\rceil\le\frac k2(e+3)+\frac12$ for integer $e$ (half-integers round up by $\frac12$); for real $e$ one has $<\frac k2(e+3)+1$, and combined with the strict $a_N<k\log_2n$ the final inequality $T_e+k<k(\log_2n+\frac{e+5}2)$ still holds. So the Statement is fine for real $e\ge0$ too.
- Hence $N/D_k(T_e)\ge((n-k+1)/(T_e+k))^k\ge((n-k+1)/(k(\log_2n+\frac{e+5}2)))^k$. Correct.
- Asymptotics at fixed $k,e$: $N\sim n^k/k!$, $D_k(T)\sim T^k/k!$, $T_e=a_N+O(1)\sim k\log_2n$, so $N/D_k(T_e)\sim(n/(k\log_2n))^k$; "$(1-o(1))$" is a correct (one-sided) rendering of $\sim$.

Uniformity in $k$: S0620's Statement is for all $k\ge2$, $n\ge k$ with explicit integers, and the clean-form steps above use only $k\ge2$; so the bound is uniform in $k$ as the Description says. Re-ran `scripts/r30_01_invert.py` (outputs below): numbers in the card and route file reproduced exactly ($62$, $23156$, $10942905$; $k=4,e=2$: $108$, $252204$, $911519429$, last $n$ with $F<n^2$: $2458$; at $k=3$, $e=2$ last failure $195410$). Tail beyond $4\cdot10^5$: at $n=4\cdot10^5$, $(3\log_2n+10.5)^3\approx2.92\cdot10^5<(n-2)^3/n^2\approx4.0\cdot10^5$, and $n/(3\log_2n+c)^3$ is increasing once $3\log_2n+c>9/\ln2$; correct. The script computes $a_N$ as `(N-1).bit_length()` $=\lceil\log_2N\rceil$ and $\lceil k(e+3)/2\rceil$ as `(k(e+3)+1)//2`: correct.

Verdict: **Correct.**

## S1621

Each conclusion from the positive answer to the first question of S0727 ($e^{\min}\le2$, all $n\ge k\ge1$):
- Display: S1620 at $e=2$, $\frac{e+5}2=\frac72$. Correct.
- [[S0622]] (some $k\ge3$, $\epsilon>0$, $\chi(D^n_k)\ge n^{2+\epsilon}$ for large $n$): at $k=3$, $(n-2)^3/(3\log_2n+10.5)^3\ge n^{3-\epsilon}$ eventually, any $\epsilon<1$. Correct.
- [[S0624]] (some $k\ge3$, $\delta>0$, $e^{\min}\le n^{1-2/k-\delta}$): at $k=3$, $2\le n^{1/3-\delta}$ for $\delta<1/3$, $n$ large. Correct (trivially).
- [[S1125]] (file `S1125-Conj-second-layer-superlinear.md`, $\chi(D^n_2)\ge n^{1+\epsilon}$): $T_2=a_N-1+\lceil5\rceil=a_N+4$, $\lceil N/D_2(a_N+4)\rceil=\Theta(n^2/\log^2n)$. Correct.
- [[S0023]]: through S0622 and [[S0623]] (refereed); quantitatively $\chi(T^{\otimes m})\ge(m/4)^{3-\epsilon}$. Correct.
- Uniform clause. $L=\log_2n+\frac72$, $k=\lfloor n/(4L)\rfloor$; $k\ge2$ iff $n\ge8L$, true at $n=128$ ($8\cdot10.5=84$) and beyond (true already from $n\approx82$). $kL\le n/4$ gives $(n-k+1)/(kL)\ge4(n-k)/n\ge4-1/L\ge3$, so $\chi(D^n_k)\ge3^k>3^{n/(4L)-1}$. Transfer [[S0302]] (Lean-checked, every $0\le k\le n$): $n=\lfloor m/4\rfloor+1$, $4n-4\le m$, monotonicity in $m$ as in S0623; $n>m/4$, $n\le m$ so $L_n\le L_m$; exponent $\ge m/(16L_m)-1$, the card's $-2$ is weaker. $n\ge128$ iff $m\ge508$; for $m\le507$ the exponent is $\le507/(16\cdot12.49)-2<0.54$, $3^{0.54}<1.81<2\le\chi(T^{\otimes m})$ ($T^{\otimes m}$ is not a stabilizer state). Correct.
- The fixed-$k$ form ($e^{\min}(\mathbf 1_{\Lambda_k})\le e$ at one $k\ge3$ gives $n^{k-\epsilon}$ and the goal with exponent $k-\epsilon$) is stated in the last sentence of the Statement, as asked. Correct.

Hygiene: `assumes: [S0727]` (a question; the README reads it as its positive answer; the Statement names the first question explicitly), `concludes: [S0622, S0624, S1125, S0023]`, none repeated in `uses`; `uses` ledger ids only. Kind `theorem`, priority `high`. Fine.

Verdict: **Correct.**

## S1622

Source: private note 8f (read locally), Lemma "digits" ($s=\mathbf 1_A+i\varpi\mathbf 1_H+i\varpi^2\mathbf 1_Q-\varpi^3\mathbf 1_{H\cap Q}$, $q=\ell+2B$) and the normal form $\varpi^D\delta=\sum\varpi^{\lambda_i}(1+\varpi^3z_i)s'_i$ (unique $\zeta$, so $z_i$ is determined). Independent re-derivation at a point $x$, modulo $\varpi^4$:
- a level-0 term is $s'+\varpi^3z s'\equiv s'+\varpi^3\epsilon\mathbf 1_A$ ($s'\equiv\mathbf 1_A$, $z\equiv\epsilon$ mod $\varpi$); a level-$j$ term, $j\ge1$, loses its unit; so the value is $m_0+\varpi(ih_0+a_1)+\varpi^2(iq_0+ih_1+a_2)+\varpi^3(-p_0+e_0+iq_1+ih_2+a_3)$. Same as route 01.
- Rules: $2=-i\varpi^2$, so $\varpi^jc\equiv\varpi^j(c\bmod2)\pmod{\varpi^{j+2}}$ for integers $c$; $i=1+i\varpi\equiv1+\varpi+\varpi^2$; $-i=1-\varpi$ gives $2c\equiv\varpi^2c+\varpi^3c\pmod{\varpi^4}$; every unit is $\equiv1$ mod $\varpi$, so the $\varpi^3$-bracket contributes $p_0+e_0+q_1+h_2+a_3$ mod 2.
- Digit 0: $m_0=2\alpha\equiv\varpi^2\alpha+\varpi^3\alpha$. Digit 1: $ih_0+a_1=(h_0+a_1)+i\varpi h_0$, $h_0+a_1=2\beta$, so $\varpi(ih_0+a_1)\equiv\varpi^3\beta+\varpi^2h_0+\varpi^3h_0$. The $\varpi^2$-bracket: $\varpi^2(q_0+h_1+a_2)+\varpi^3(q_0+h_1)$.
- The total $\varpi^2$-coefficient is the integer $c_2=\alpha+h_0+q_0+h_1+a_2$ (each summand already reduced), and $\varpi^2c_2\equiv\varpi^2(c_2\bmod2)\pmod{\varpi^4}$: digit 2 is $c_2$ mod 2 (relation (2), $\alpha\equiv\binom{m_0}2$) and, when it vanishes, it carries **nothing** into digit 3 (the carry of $2$ jumps two digits). Digit 3: $\alpha+h_0+\beta+q_0+h_1+p_0+e_0+q_1+h_2+a_3$; subtracting (2) leaves $\beta+p_0+e_0+q_1+(a_2+h_2)+a_3$ with $\beta\equiv\binom{h_0+a_1}2=e_2(H_{I_0}\cup A_{I_1})(x)$ and $a_2+h_2\equiv\#\{k\in I_2:x\in A_k\setminus H_k\}$. This is the Statement's display. Correct.
- Linear form: $\mathbf 1_{H_i\cap Q_i}=\mathbf 1_{H_i}B_i|_{H_i}\in\mathrm{Quad}(H_i)$ ($B_i$ has degree $\le2$ on $A_i$, hence on the subflat $H_i$); $\epsilon_i\mathbf 1_{A_i}\in\mathbb F_2\mathbf 1_{A_i}$; $\mathbf 1_{Q_j}\in\mathrm{Quad}(A_j)$; $A_k\setminus H_k\in\{A_k,\emptyset,\text{other coset}\}$. Correct; $[D=3]$ gives the $D\ge4$ form.

Script: re-ran `r30_01_levels.py 200000`, identical counts (`l2 43095, l3 21995` exhaustive; `l2 115142, l3 63647`, 0 failures, `OK`). Read the code: base-$\varpi$ digit extraction ($d=(a+b)\bmod2$, divide by $1+i$) is correct, pieces are $i^{\ell+2B}$ with unit $1+\varpi^3z$ at every level, and the predicted digits are exactly the formulas above.

Comparison with [[S1182]]: S1182 is the $D=2$ condition obtained by adding (1) to (2), where the $H_i$ cancel and only $\mathrm{Quad}(A_i)$ of the top supports remains. At $D=3$ the $H_i$ do not cancel: they enter through $e_2((H_i)_{I_0},(A_j)_{I_1})$ and through $\mathrm{Quad}(H_i)$, so the test must enumerate the odd parts and the level-1 supports, constrained by (1). The F2 test is stated correctly, as a necessary condition linear in $\mathbb F_2^N/W_3$ once those data are fixed (one may also weaken $\mathrm{Quad}(H_i)$ to $\mathrm{Quad}(A_i)$ and still have a valid test). Not run here, nor by route 01.

Verdict: **Correct.**

## S1623

Re-derivation: with $I_1=\emptyset$, $H_i=H\cap A_i\subseteq H$, so $e_2((H_i))=\mathbf 1_He_2((A_i))$, $\sum\mathbf 1_{H_i\cap Q_i}=\mathbf 1_H\sum\mathbf 1_{Q_i}$; (1) is $\sum_{I_0}\mathbf 1_{H_i}=0$; $\mathbf 1_H\cdot$(2) gives $\mathbf 1_H\sum\mathbf 1_{Q_i}+\mathbf 1_He_2(A)+\sum_{I_2}\mathbf 1_{H\cap A_k}=0$; substituting into the level-3 relation gives the display. By (0), $\sum_{\epsilon_i=1}\mathbf 1_{A_i}=\sum_{\epsilon_i=0}\mathbf 1_{A_i}$, at most $\lfloor a/2\rfloor$ flats. Count: $2r\ge2a+2b+2c\ge2a+(2b+c)\ge2a-\lfloor a/2\rfloor+\rho_2\ge\rho_2+3$ for $a\ge2$ ($a\ge2$ since one flat indicator is nonzero). Correct.

$(7,2)$, $\rho_2=7$ ([[S0766]]): $a=2$ needs $2b+c\ge6$, $b+c\le3$, so $(b,c)=(3,0)$; $a=3,4,5$ give at most $1+4$, $2+2$, $2$. So $(2,3,0)$, $r=5$, no level-$\ge4$ terms, all seven flats nonempty (else $\rho_2\le6$), and $\epsilon_1+\epsilon_2=1$ (for $A_1=A_2$ the $\epsilon$-term is $(\epsilon_1+\epsilon_2)\mathbf 1_A$). $\sum_{I_2}\mathbf 1_{A_k}=\mathbf 1_A+\mathbf 1_{Q_1}+\mathbf 1_{Q_2}$ is (2). Correct.

One defect: the flat $H$ of the hypothesis is not unique (any $H$ with $H\cap A=H_1$ works), and the Statement's "$H_1=H_2=H$ equal to $A$ or a hyperplane coset of $A$" is false for e.g. $H=\mathbb F_2^n$ when $H_1=A$. The proof (route file: "Proposition 3.3 with $H:=H_1$") takes $H=H_1$, which is legitimate since the display holds for every admissible $H$; $H_1=\emptyset$ is excluded because then $H:=\emptyset$ leaves $\le4$ flats. **Fix applied to the Statement** (wording only; see Edits).

Verdict: **Correct after fixes.**

## S1624

(0) with two terms: $A_1=A_2$. (a) Normal-form units $g_j=1+\varpi^3z_j$, $\rho=g_2/g_1\equiv1$ mod $\varpi^3$; $1+\rho i^c\equiv1+i^c$ mod $\varpi^3$: $c=0$ gives $2+O(\varpi^3)$, valuation exactly 2; $c$ odd gives $\varpi$ or $-i\varpi$ plus $O(\varpi^3)$, valuation exactly 1; $c=2$ gives $1-\rho\in\varpi^3R$. $q=\ell_2-\ell_1+2(B_2-B_1)$ is odd iff $\ell_1\ne\ell_2$, i.e. on $H_1\triangle H_2$; $q\equiv0$ iff $\ell_1=\ell_2$ and $B_1=B_2$. Correct. (b) is (1). Correct. (c): in (2) the top terms are $\mathbf 1_A(\ell_1+\ell_2+B_1+B_2+1)$ ($e_2(A,A)=\mathbf 1_A$), which is $\mathbf 1_G$ on $\{\ell_1=\ell_2\}$ and $B_1+B_2$ on $\{\ell_1\ne\ell_2\}$. Correct; for $H_1=H_2$, $I_1=\emptyset$: $\sum_{I_2}\mathbf 1_{A_k}=\mathbf 1_{A\setminus(Q_1\triangle Q_2)}$. The Description's consequence $\rho_2(\mathbf 1_G)\le|I_1|+|I_2|$ for an even pair follows from (c). Defect: $g_1,g_2$ are used but not defined in the Statement. **Fix applied** (definition added).

Verdict: **Correct after fixes.**

## S1625

Re-derivation: $u_l=2^{d-\mu}b_l\in\mathbb Z_{(2)}^\times$, sign-normalised to $\equiv1$ mod 4, so $u_l\equiv1+4\epsilon_l$ mod 8. Mod 8: $u_ls_l\equiv s_l+4\epsilon_l\mathbf 1_{A_l}$ ($s_l\equiv\mathbf 1_{A_l}$ mod 2), $2u_ls_l\equiv2s_l$, $4u_ls_l\equiv4\mathbf 1_{A_l}\equiv4s_l$, $8\mid$ the rest. Sum: $\sigma_0+4e_0+2\sigma_1+4\sigma_2\equiv2^d\delta$. Correct. For $d\ge2$, reading mod 2, mod 4, mod 8 gives the three consequences ($\sigma_2\equiv\sum_{K_2}\mathbf 1_{A_l}$ mod 2). Exact 2-cover: $\sigma_0\in\{0,\pm2\}$, $\sigma_0/2$ odd exactly on $Z$ (the points where the two signs agree, S0764's agreement set with all $\epsilon_j=+1$ after normalisation), and $\sigma_0+2\sigma_1\equiv0$ mod 4 gives $\sigma_1\equiv\mathbf 1_Z$, i.e. $\sum_{K_1}\mathbf 1_{A_l}=\mathbf 1_Z$. Correct. Checks: S1144 $n=7$ (coefficient $\frac14$, $d=2$, $K_1=\emptyset$, $\sigma_0=4\cdot\mathbf 1_{\rm cell}$, pair and point in $K_2$) and $d=1$ sieve pair (gives $\bar\delta+\mathbf 1_Z$) re-done; correct. The $\varpi$-depth is $2d$, so $d\ge2$ iff $\varpi$-depth $\ge3$. Defect: the parenthetical "(real depth $\ge3$, hence $\ge4$ in $\varpi$-units)" reads $d$ as "real depth" and is confusing ($d\ge2$ is 2-adic depth $\ge2$). **Fix applied** (wording).

Verdict: **Correct after fixes.**

## S1626

(i) Some rank-attaining span $V$ exists ($\dim V=\chi$). If $e^{\min}(V,\cdot)\ge e_0$, $(\mathrm R_{f,e_0})$ gives $\chi\ge f$. Otherwise $e:=e^{\min}(V,\cdot)\le e_0-1$ and [[S0620]] at $k=2$ ($n\ge2$) gives $\chi D_2(a_N-1+\lceil e+3\rceil)=\chi D_2(a_N+2+e)\ge N$ with $a_N+2+e\le a_N+1+e_0$, so $\chi\ge F_{e_0}$. (ii) every rank-attaining span has dimension $\chi$. Both directions Correct; the use of S0620 at $k=2$ is right ($\lceil\frac22(e+3)\rceil=e+3$).

Defect: the "in particular" clause says $(\mathrm R_{f,3})$ with $f$ *superlinear* is equivalent to [[S1125]], but S1125 is $\chi(D^n_2)\ge n^{1+\epsilon}$; with $f=n\log n$, $(\mathrm R_f)$ gives only $\chi\ge n\log n$, which does not give S1125. The equivalence holds with $f(n)\ge n^{1+\epsilon}$ (then $\min(f,F_3)\ge n^{1+\epsilon'}$ since $F_3=\Theta(n^2/\log^2n)$), and the clean general form is: for $f\le F_3$, $(\mathrm R_{f,3})$ at $n$ iff $\chi(D^n_2)\ge f(n)$. **Fix applied to the Statement and Description.** The Description's forced depth at $\dim V\le n$: S0620's second display at $k=2$, $M=n$ gives $\frac22(\frac n{2\sqrt n}-2\log_2n-2)-3=\sqrt n/2-2\log_2n-5$. Correct (the route file's "$n/\sqrt{2M}$" in Section 4 is a slip for $n/(2\sqrt M)$; route file not edited).

Verdict: **Correct after fixes.**

## S1627

Checked against [[S1142]] at $k=2$: $R=\{x_{n-1}=1,\ x_0+\dots+x_3=1\}$, $R\cap\Lambda_2=\{e_{n-1}+e_i:i\le3\}$; the remaining $n-5$ points $e_{n-1}+e_i$, $4\le i\le n-2$, lie on $\{x_{n-1}=1\}\setminus R$ and take $\lceil(n-5)/2\rceil$ pair/point states; the chain has $L+1$ levels and $4L+2$ pieces, which are linearly independent because $M=4L+2$ is the dimension of the chain span in [[S0663]] ($a_{\max}=(M+2)/2=2L+2$); the optimal $D^{n-1}_2$ pieces are independent. Disjoint supports make the sum direct: $\dim V_L=\chi(D^{n-1}_2)+\lceil(n-5)/2\rceil+4L+2=\chi(D^{n-1}_2)+\lceil(n-1)/2\rceil+4L$. Lower end: $\mathbf 1_{\Lambda_2}=\mathbf 1_{\Lambda_2}|_{x_{n-1}=0}+|1\rangle\otimes W_{n-1}$ gives $\chi(D^n_2)\le\chi(D^{n-1}_2)+\lceil(n-1)/2\rceil$ ([[S0030]]); upper end [[S0314]]. Depth $\ge2L+2$: S1142 via [[S1141]]. Range: $L_{\max}(7)\ge1$ ($a(1)=5\le5$). Correct. Not rank-attaining since $4L\ge4>0$. Correct.

Sketch ($R'=R\cap E$): the three affine forms are independent for $n\ge6$ (a coordinate $x_4,\dots,x_{n-2}$ exists), $R'\cap\Lambda_2=R\cap\Lambda_2$, the pair states are 2-point flats of even-weight points; it needs $a(L)\le n-3$; plausible and correctly labelled Sketch.

Hygiene: the dimension count uses the independence of the chain pieces, so [[S0663]] belongs in `uses`; [[S0316]] is used only by the Sketch, moved to `related`. **Fix applied.**

Verdict: **Correct after fixes.**

## S1628

$\chi(D^7_2)\in\{5,6\}$ ([[S0328]] $\ge5$, [[S0371]] $\le6$). If $5$: rank-attaining spans exist and all have $e^{\min}\ge3$ ([[S1181]], refereed). If $6$: the $n=7$ span of [[S1144]] (refereed) has $\dim6$ (exponent list of length 6) and $e^{\min}=4$, hence is rank-attaining. $n=5,6$: a stabilizer basis of a rank-attaining span is an optimal decomposition (a zero coefficient would give fewer than $\chi$ terms), so uniqueness of the optimal decomposition ([[S0371]]; also note 8f Cor. "depth2") makes the rank-attaining span unique, and [[S0721]], [[S0722]] give $e^{\min}=2$. Correct. Re-checked by hand the level relations on the S1144 $n=7$ span ($D=4$, unit $\frac14\varpi^4=-1$, $H_i=\emptyset$, $\epsilon_i=0$, (2): $\sum_\sigma(B_\sigma+1)+\binom42\equiv0$): correct.

Defect (Description only): "$(7,2)$ is the first cell where it [the maximum over rank-attaining spans] exceeds 2" is not proved: the cell $(7,1)$ ($\chi(W_7)=4>3$, so S0183 does not apply, and its rank-attaining spans are not classified in the ledger) is not covered; for $n\le6$ every cell has $\chi\le3$ and $a_{\max}\le2$ by [[S0183]]. Proved form: the first cell **of the second layer**. **Fix applied.**

Verdict: **Correct after fixes.**

## Frontmatter hygiene

All nine: `kind` in the allowed set, `priority` in {high, normal}, `round: attacks/round30-structure`, no `lean:` line, ASCII titles, `uses` only ledger ids (rows or links seen in `INDEX.md` or read directly: S0030, S0314, S0316, S0328, S0342, S0371, S0620, S0663, S0721, S0722, S1141, S1142, S1144, S1181, S1182; S0766 is cited by the ledger cards S0346 and S1180 but its file was not opened; S1622, S1624 are this block's own; `build.py` will confirm). S1621: `assumes: [S0727]`, `concludes: [S0622, S0624, S1125, S0023]`, kept out of `uses`. The brief's file name for S1125 (`...superquadratic`) is wrong; the card is `S1125-Conj-second-layer-superlinear.md` ($n^{1+\epsilon}$). Changes: S1627 `uses`/`related` (above); all nine set `status: refereed`, `referees: [attacks/round30-structure/10-referee-01.md]`, History line added.

## Commands and outputs

```
uv run --with numpy python scripts/r30_01_levels.py 200000
exhaustive r<=4, z in {0,1}: {'l2': 43095, 'bad2': 0, 'l3': 21995, 'bad3': 0}
after 200000 random multisets (r<=9, all z): {'l2': 115142, 'bad2': 0, 'l3': 63647, 'bad3': 0}
OK
uv run --with numpy python scripts/r30_01_invert.py 20000
k=2: violations 0 at e=0,2,4; F at 100,1000,10000: e=2 (33, 1804, 107286)
k=3: violations 0; e=2 (62, 23156, 10942905); F<n^2 up to 20000
k=4: violations 0; e=0 last F<n^2 1988; e=2 last 2458 (108, 252204, 911519429); e=4 last 2978
uv run --with numpy python scripts/r30_01_invert.py 400000 3 2
k=3 e=2 clean-bound violations=0 last n with F<n^2: 195410
```

## Edits applied

Cards in `cards-01/` (not yet built, so the Statements are not sealed); old and new text are also in each card's History line.
- S1623 Statement: old "with $H_1=H_2=H$ equal to $A$ or a hyperplane coset of $A$," new "with $H_1=H_2$ equal to $A$ or a hyperplane coset of $A$,"; old "and no further terms, with $\bar\delta=$" new "and no further terms, and, taking $H:=H_1$ (which satisfies the hypothesis), $\bar\delta=$".
- S1624 Statement: old "Then (a) $g_1s'_1+g_2s'_2=g_1s'_1(1+\rho\,i^q)$ with $\rho\equiv1\pmod{\varpi^3}$ has" new "Then (a) with $g_j=1+\varpi^3z_j$ the normal-form units of the two terms, $g_1s'_1+g_2s'_2=g_1s'_1(1+\rho\,i^q)$ with $\rho=g_2/g_1\equiv1\pmod{\varpi^3}$ has".
- S1625 Statement: old "If $d\ge2$ (real depth $\ge3$, hence $\ge4$ in $\varpi$-units) and" new "If $d\ge2$ (equivalently, $\varpi$-depth $2d\ge3$, hence $\ge4$) and".
- S1626 Statement: old "In particular "$(\mathrm R_{f,3})$ for all large $n$ with $f$ superlinear" is equivalent to [[S1125]]." new "In particular, for $f\le F_3$, $(\mathrm R_{f,3})$ at $n$ holds iff $\chi(D^n_2)\ge f(n)$, and "$(\mathrm R_{f,3})$ for all large $n$ with $f(n)\ge n^{1+\epsilon}$ for some $\epsilon>0$" is equivalent to [[S1125]]." Description sentence on "any superlinear $f$" adjusted; title "iff chi >= min(f, ...)" changed to "implies chi >= min(f, ...) and follows from chi >= f".
- S1627 frontmatter: `uses` S0316 replaced by S0663; S0316 added to `related`.
- S1628 Description: "the first cell where it exceeds 2" now "the first cell of the second layer where it exceeds 2 (...; the cell $(7,1)$ is not covered)"; S0183 added to `related`.
- All nine: `status: refereed`, `referees: [attacks/round30-structure/10-referee-01.md]`, History line.

No edits to `ledger/`, to the route file or to the scripts.

## Hand-back

- Refereed S1620 to S1628 (route 01). Verdicts: S1620, S1621, S1622 **Correct**; S1623 to S1628 **Correct after fixes** (applied in `cards-01/`); none Wrong. All set to `refereed`.
- S1620: the inversion of S0620 and every clean-form step re-derived; also valid for real $e$; uniform in $k$ (S0620 has no hidden $k$-dependence). `r30_01_invert.py` re-run: all numbers reproduced, $k=3,e=2$ passes $n^2$ from $n=195411$.
- S1621: every conclusion checks (S0622, S0624 at $k=3$; S1125 via $\Theta(n^2/\log^2n)$; S0023 via S0623). Uniform clause correct: $k=\lfloor n/(4L)\rfloor\ge2$ from $n\ge128$, ratio $\ge3$, transfer S0302 with $n=\lfloor m/4\rfloor+1$, $m<508$ trivial. So S0727 as posed would give $\chi(T^{\otimes m})=2^{\Omega(m/\log m)}$; the fixed-$k$ form is stated too.
- S1622: level-3 relation re-derived from note 8f's normal form; the key point (no carry from digit 2 into digit 3, since $2=-i\varpi^2$) is right. `r30_01_levels.py 200000`: 0 failures (63,647 digit-3 cases). The F2 test is stated correctly as a necessary condition; unlike S1182 it needs the odd parts $H_i$ and the level-1 supports as enumeration data.
- Fixes: S1623 (the flat $H$ of the hypothesis is not unique; the $(7,2)$ clause now takes $H:=H_1$); S1624 ($g_j$ undefined); S1625 (wording on depth units); S1626 (**substantive**: "superlinear $f$" is not equivalent to S1125, which is $n^{1+\epsilon}$; now stated with $f\ge n^{1+\epsilon}$, plus the exact form "for $f\le F_3$, $(\mathrm R_f)$ iff $\chi\ge f$"); S1627 (`uses` + S0663 for the independence of the chain pieces); S1628 (Description claimed "(7,2) is the first cell" with max depth above 2; proved only for the second layer, since $(7,1)$ is open).
- S1623 $(7,2)$: the only shape that survives is $(|I_0|,|I_2|,|I_3|)=(2,3,0)$ with $\epsilon_1+\epsilon_2=1$ and a 7-flat representation; confirmed. The finite SAT test it suggests has not been run.
- S1627/S1628 checked against S1142 (glued span dimension exactly $\chi(D^{n-1}_2)+\lceil(n-1)/2\rceil+4L$) and S1144/S1181 (deep rank-attaining span at $(7,2)$ whether $\chi$ is 5 or 6; unique depth-2 span at $n=5,6$).
- Minor slip in the route file (not edited): Section 4 says forced depth $n/\sqrt{2M}$, it should be $n/(2\sqrt M)$; the S1626 card has the correct $\sqrt n/2-2\log_2n-5$.
- Brief typo: S1125's file is `S1125-Conj-second-layer-superlinear.md`.
- No id from S1800 to S1819 used. No ledger edits, no box use, no private data left the laptop.
