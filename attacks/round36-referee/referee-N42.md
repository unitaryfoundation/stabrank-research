# Referee N42 (round 36)

Referee N42, round 36, 2026-10-30. Cards: S4170, S4171, S4180, S4181, S0044. Verdicts below were written before any referee file (`referee-N35.md`, `08-referee-01.md`) or History was opened. The Notes record the check made from the route files and the Statement. Nothing was computed.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4170 | Correct | yes | All four clauses checked. Lemma 4.1 needs $k\ge2$; strict $\dim B_\alpha>T$ plus the ceiling gives threshold $a-1+\frac k2(e+3)$ at every $k\ge2$, real $T$ and negative $e$; attainment and rationality hold. |
| S4171 | Correct | yes | Information-set injection, support bound, uniform-state bound; clause 3 follows from capture $\ge1-\delta^2$ with both ranges of $\epsilon$ and $\lfloor b\rfloor$ checked. |
| S4180 | Correct | yes | Determinantal divisors of $E_\Sigma$ give $\ell(V)$; Hadamard holds for nonsingular minors; rank mod $\varpi$ gives $\rho_2$. Every clause re-derived. |
| S4181 | Correct | yes | Case split on the $\mathbb F_2$-valued $\lambda$ is exhaustive and exclusive; all four lattice computations, third-ray analysis and rule $q+c+1$ re-derived. Reading note on $\lambda$ below. |
| S0044 | Minor | yes | Inequality is immediate from S0040. The pointer asserts, without proof, $\rho_k=O_k(1)$ and $a\ge1$; both repaired in three lines, with $C$, $\delta<1$ fixed as $n\to\infty$. |

## Clauses that stand

No card in this batch is below Minor, so this section is empty.

## `uses` corrections

- S4170: none. S0041 (notation), S0047 (isolation and the count $h_{\Lambda_k}(k)=N$) are both invoked.
- S4171: S0044 is listed but never invoked. Clause 3 is proved from clauses 1, 2 and capture alone, and $\rho_k$ is defined in the Statement. N35 asked for this edge on S0065, whose text left $\rho_k$ undefined; S4171 no longer needs it. Removable (the wikilink in the Statement can stay); harmless unless the next item is wanted.
- S4180: none. S0100 (definitions), S0101 (first inequality).
- S4181: none. S0100, S0101, S0120 are all invoked.
- S0044: $\rho_k=O_k(1)$ is invoked and carded nowhere as such. It follows from S4171 clause 1. Adding S4171 here requires removing the edge S4171 $\to$ S0044 first, or the graph has a cycle. Otherwise keep the three-line repair below as a note.

## Notes

### S4170

Clause 1. Expansion of Lemma 4.1 rechecked. A factor $(i^{\ell_j}-1)y_j$ has valuation $\ge1\ge2/k$ per variable, which is the only use of $k\ge2$; $-2m$ has valuation $2$ on $\le k$ variables; $\sum_yy^R=2^{d'-|R|}$. So $v\ge2|R|/k+2(d'-|R|)\ge2d'/k$. Attainment: $d'=mk$ gives $(2^k-2)^m$, valuation $2m$; $d'=mk+1$ adds $1+i$, valuation $2m+1=\lceil2m+2/k\rceil$. At $k=2$ this covers every $d'$, value $d'$.

Clause 2. Entries lie in $\{0,\pm1,\pm i\}$, which is where $\mu_4$ matters; rank criterion and Cramer.

Clause 3. Isolation with $\lceil\log_2|\Lambda_k\setminus E|\rceil\le a$ forms (02 Lemma 2.1; the greedy step leaves $<1$ point). $p=0$ on $E$ and on $\Lambda_k\setminus\{y\}$, so $\sum_xpG=1$; this needs $G=\mathbf 1_{\Lambda_k}$ off $E$ on and off the layer, as sealed, because $p$ need not vanish off the layer. Inner sum: $d'\ge\lceil2d'/k\rceil$ for $k\ge2$, so both Gauss sums have valuation $\ge\lceil2d'/k\rceil\ge\lceil2(\dim B_\alpha-a)/k\rceil$, also when $\dim B_\alpha<a$. Condition $\ge3$ pays the $-2$ of $\frac12$ and leaves $\ge1$. Empty cases: $\Lambda_k\subseteq E$ gives the count directly; $E=\emptyset$ makes the hypothesis impossible, as it must since $\mathrm{cl}_k(\emptyset)=\emptyset$.

Threshold. $\dim B_\alpha>T\ge a-1+\frac k2(e+3)$ gives $2(\dim B_\alpha-a)/k>e+3-2/k\ge e+2$, and strictness puts the ceiling at $\ge e+3$. At $k=2$ the middle inequality is an equality, so strictness is exactly what is used: $\dim B_\alpha\ge a+e+3$, which agrees with the proof of Theorem 4.2 ($d_l\ge T+1$). W2-A sec. 3 says the threshold "fails by one" at $k=2$ for the form $d\ge a-1+\lceil\frac k2(e+3)\rceil$; that form has $d\ge$, not $d>$, and is not what the card claims. No conflict.

Clause 4 against Theorem 4.2. The card is the theorem with $e_H(T)$ replaced by any integer $e$ with $v(b_l)\ge-e$ on high pieces, and real $T$. Negative $e$ goes beyond the route's $\max(0,\cdot)$; the pairing does not use $e\ge0$. Real $T$ also goes beyond it: $k=3$, $e=0$, $T=a+3.5$ makes $d=a+4$ high, and $\lceil8/3\rceil-2=1$. The integer parenthesis is the exact restriction of the real condition. $L=\emptyset$ is excluded by $N\le h_\emptyset(k)=0$.

Wording only: "restrictions to $E$ of such polynomials" must mean polynomials of degree $\le k$, not those vanishing on $E$. S0047's Statement defines neither $\mathrm{cl}_k$ nor $h$; the definition is 02 Def 2.0.

### S4171

Clause 1: $\pi_B$ is a bijection on $A$ and does not raise weight, so $\pi_B(A\cap\Lambda_k)$ lies in the radius-$k$ ball; valid for $0\le k\le n$ and $d=0$. Clause 2: span in $L^2(\bigcup_lA_l)$; union bound; $|\langle2^{-d/2}\mathbf 1_A,D\rangle|^2=|A\cap\Lambda_k|^22^{-d}\binom nk^{-1}\le F$. Clause 3: $\|f-D\|\le\delta$ gives $\|P_SD\|^2\ge1-\delta^2$. For $\epsilon<1-2/k$: $b>1$, $D_k(m)\le(k+1)m^k\le(2m)^k$ at $m=\lfloor b\rfloor\ge1$, so $M\ge(1-\delta^2)(2k)^{-k}n^{2+k\epsilon}$. For $\epsilon\ge1-2/k$: $b\le1$, $D_k(\lfloor b\rfloor)\le2$, $M\ge cn^k$, and $2+\epsilon'<k$. The boundary $\epsilon=1-2/k$ has $b=1$, $D_k=2$. Both ranges fit $\epsilon'<\min(k\epsilon,k-2)$, and $k\ge3$ is used only to make $k-2>0$ meaningful as a gain.

### S4180

$E_\Sigma$ has image $L_S$ and $L_V$ is its saturation, a summand of $R^{2^n}$; Smith gives $L_V/L_S\cong\bigoplus R/\varpi^{a_i}$ with the same $a_i$, so the gcd of $M\times M$ minors is $\varpi^{\ell(V)}$, attained on columns that are independent, hence a stabilizer basis. Hadamard: rows of $E[X,B]$ have squared norm $\mu_B(x)$; $v(z)\le\log_2N(z)$ on $0\ne z\in\mathbb Z[i]$; a nonzero determinant forces $1\le\mu_B(x)\le M$. Rank of $E_\Sigma$ mod $\varpi$ is the number of $a_i=0$, and all of $\mu_4\equiv1$, so the reduced columns are the $\mathbf 1_A$. $M=1$: all terms $0$. Exponent: $\varpi^{a_M}L_V\subseteq L_S$ and the top Smith generator has depth $a_M$.

The route's Prop 2.1(2) repeats the unrestricted $X$ and its summary line 10 too; the card restricts correctly. The example in the Description was rechecked: extra rays $s_j+\gamma s_3$ lie in $L_B$, so $\ell(V)=1$, and $X\subset C$ is a singular minor.

### S4181

Reading: $\lambda$ is $\mathbb F_2$-valued lifted to $\{0,1\}$, the route's convention (01 line 5). Then $\rho^2=(-1)^\lambda$ fixes $\lambda$ uniquely on $A$, and the ratio of two phases has this form since $i^{\lambda_2-\lambda_1}=i^{\lambda_1\oplus\lambda_2}(-1)^{\lambda_1\lambda_2+\lambda_1}$. A $\mathbb Z_4$-valued reading such as $\lambda=2x_1$ would break (ii) and "exactly one"; the sealed text says only "affine", and the convention is what makes it true.

Exhaustive and exclusive: $\lambda$ non-constant is (ii); $\lambda$ constant gives $\gamma(-1)^q$, with $q$ non-affine (iii), affine non-constant (iv), constant excluded by independence. $(\gamma,q)\sim(-\gamma,q+1)$ preserves the split. (i): a point of the symmetric difference gives one coefficient, then the other. (ii): $c_1+c_2\in R$ and $v(c_2)\ge-1$, so $L_V=L_B+R\varpi^{-1}(s_2-s_1)$, simple quotient; for $q=0$, $(i-1)^{-1}(s_2-s_1)=\tau_1\mathbf 1_{\{\lambda=1\}}\notin L_B$; $i^{x_1}(-1)^{x_2}$ rigid by the four values $\pm1,\pm i$. (iii), (iv): after rescaling $s_2$ by $\gamma^{-1}$, $L_V=Rs_1\oplus R\tau_1\mathbf 1_{\{q=1\}}$, $L_B=Rs_1\oplus2R\tau_1\mathbf 1_{\{q=1\}}$. Third rays: a full-support ray has value ratio $\omega=(a-b)/(a+b)\in\mu_4\setminus\{\pm1\}$, and $\bar\tau_1\tau'$ would square to $\pm(-1)^q$, forcing $q$ affine. Level sets: $\mathbf 1_{\{q=c\}}=q+c+1$, degree $2$ on $A$, so codimension $2$; the converse is nonempty because $q$ is non-affine. If $q$ or $q+1$ is a product, $\tau_1\mathbf 1_{\{q=1\}}$ is $\tau_1\mathbf 1_F$ or $s_1-\tau_1\mathbf 1_F$. If neither, $\Sigma(V)=B$ and $\tau_1\mathbf 1_{\{q=1\}}$ generates $L_V/L_B$, order $\varpi^2$. (iv): hyperplanes of $A$ are flats.

### S0044

Inequality: $M=\chi_\delta$ gives $1-\delta^2\le\mathrm{cap}_M\le CM^aF$ by S0040; solve for $M$. The pointer (README, Target and Known constraints) gives this, but only asserts the rest. Repair. (1) For a flat $A$ of dimension $d$, every stabilizer state on $A$ has $|\langle s,D\rangle|^2\le|A\cap\Lambda_k|^22^{-d}/N$ by the triangle inequality, so $\rho_k\le\max_dD_k(d)^22^{-d}=O_k(1)$ by polynomial rigidity. (2) The $N$ point states of $\Lambda_k$ give $\mathrm{cap}_N=1$, so $N^{1-a}\le C\rho_k$, and $a\ge1$ as $n\to\infty$. At one fixed $n$ the hypothesis does allow $a<1$ (at $n=k$, $F=1$, $\mathrm{cap}_M=1$ with $C=1$, $a=0$), so "always" reads with $C$ uniform in $n$, which the $\Omega$ already forces. (3) $k/a>2$ iff $a<k/2$.

### Pointer check, after the verdicts

Then opened `referee-N35.md` (Sections 2, 3, 4), `08-referee-01.md` (Sections 3, 9, fixes F1-F3), and the Histories. They agree with the above and change no verdict. Evidence lines of S4170, S4171, S4180, S4181 point at text that exists and says what is cited. S4171's $\epsilon'<k-2$ is stronger than N35's $\epsilon'<1$ at $k\ge4$; the proof above covers it ($M\ge cn^k$). The Description's $k=5$, $d'=2$ remark in S4170 is right: affine $\lambda$ gives an even number of imaginary values, so the sum lies in $2\mathbb Z[i]$. `scripts/r28_05_checks.py`, cited by S4181, exists; it was not run.

## Flags outside the batch

- The convention that $\lambda$ in a Clifford phase is $\mathbb F_2$-valued lifted to $\{0,1\}$ is in no sealed card. S0041 and S0100 only say "Clifford phase"; it lives in `attacks/round25-exchange/01-basis-exchange.md` line 5. S4181 relies on it, and any card casing on $\lambda$ does too.
- S0047's Statement defines neither $\mathrm{cl}_k$ nor $h_U(k)$ and does not state isolation. S4170's "as in S0047" reaches them through `attacks/round24-k5/02-schur.md` Def 2.0 and Lemma 2.1.
- $\rho_k=O_k(1)$ has no card; S0044 needs it, and S4171 clause 1 proves it.
- S4170 clauses 3 and 4 use $a_N$. The same proof with $p_2=x^{\mathrm{supp}\,y}$ gives $a=k$ with no condition on $|\Lambda_k\setminus E|$, as S3621 and S3624 ($a_\#=\min(k,a_N)$) already state. Not an error, but S4170 is not the sharpest form in the ledger, and clause 4 could be improved by a new card.
- `attacks/round25-exchange/01-basis-exchange.md` summary lines 10 and 13 and Prop 4.6(a) keep the old forms (unrestricted $X$; depth 2 for ratio $\pm(-1)^q$ only, omitting $\gamma=\pm i$). Cards outrank them; N35 flagged only Props 2.1(2) and 5.1.
