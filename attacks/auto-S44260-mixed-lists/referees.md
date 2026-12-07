# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46460

## Referee: proposed S46460 (Thm 1.2, Lemma 1.1, Cor 1.3 of `README.md#01-agent-mixed`)

Independent referee, 2026-12-07. I did not write the proof. Read: `README.md#01-agent-mixed` Sections 0-1 and the
Hand-back; cards [[S43700]], [[S46260]], [[S2305]], [[S4550]] (title in `INDEX.md`).

### Cited card: S43700(3)

The card's part (3): for $n\ge6$ and $16J(n+1)/n\le n/2$ there are $\sigma$ and $B$ with $+\sigma_a\sigma_b\in G$ on $B$, and
$s=|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$ with $\phi_0,\phi_1$ on $R=[n]\setminus B$; "in particular, if $J\le n/64$ and $n\ge6$,
then $|R|\le8J$". The hypothesis is $s\in\bigoplus_{j\le J}E_j$ (defect $\le J$). The file's quote (lines 18-20) matches. Its extra
condition $16J(n+1)/n\le n/2$ follows from $J\le n/64$, since $16J(n+1)/n\le(n+1)/4\le n/2$. I also rechecked the
"in particular": $|B|\ge(3n-1)/4$ and $|R||B|\le2N\le4J(n+1)$ give $|R|\le16J(n+1)/(3n-1)\le\frac{112}{17}J<8J$ for $n\ge6$.

### Lemma 1.1 (frame inequality)

- The three families $\mathcal B_\sigma$ are orthonormal, and $|\langle x_\sigma|y_\tau\rangle|=2^{-n/2}$ for $\sigma\ne\tau$ (product of single-qubit
  overlaps $1/\sqrt2$). So $\|B_{\sigma\tau}\|\le\|B_{\sigma\tau}\|_{HS}=d\,2^{-n/2}=\epsilon_0$, and $B_{\sigma\tau}$ is the matrix of $P_\sigma P_\tau$. Checked.
- $\|E\|$ is at most the norm of the $3\times3$ matrix of block norms, which is at most $\epsilon_0\|J_3-I_3\|=2\epsilon_0$. So
  $\lambda_{\min}(\Gamma)\ge1-2\epsilon_0>0$ and $\|u\|^2\ge(1-2\epsilon_0)\|c\|^2$. Checked.
- Cauchy-Schwarz gives $|\langle u|x\rangle|^2\le\|c\|^2\sum_\sigma\|P_\sigma x\|^2$, and $\|P_{U_r}x\|^2=\max_u|\langle u|x\rangle|^2/\|u\|^2$. Checked.

### Theorem 1.2

(a) $J\le n/64$ gives $r=8J\le n/8<n/6$, so the two parts of $K_r$ are disjoint. By S43700(3), $|R|\le r$. In the $\sigma$-basis
the support of $s$ consists of strings $0^By$ (weight $\le|R|\le r$) and $1^By$ (weight $\ge|B|\ge n-r$), so $s\in H^\sigma_r$. The
labelling of $|0_\sigma\rangle,|1_\sigma\rangle$ does not matter, because $K_r$ is closed under complement. Then $V_1\subseteq U_r$. Correct.

(b) I recomputed the single-qubit overlaps, with $\omega=e^{i\pi/4}$:
- $|\langle+|T\rangle|^2=|1+\omega|^2/4=(1+\cos\frac\pi4)/2=F$;
- $|\langle{+i}|T\rangle|^2=|1+e^{-i\pi/4}|^2/4=F$;
- $|\langle0|T\rangle|^2=\frac12$.

So $\|P_\sigma v\|^2=\Pr[W\le r]+\Pr[n-W\le r]$ with $W\sim\mathrm{Bin}(n,1-p_\sigma)$. That is two lower tails, at $q=1-p_\sigma$ and at
$q=p_\sigma$, so $q\in\{1-F,F\}$ for $X,Y$ and $q=\frac12$ twice for $Z$. Each tail is at most $2^{-D(\rho\|q)n}$, by Chernoff with
$\rho\le1-F\le q$. Also $\partial_qD(\rho\|q)=\frac{q-\rho}{q(1-q)\ln2}\ge0$ for $q\ge\rho$. That gives six tails, each $\le2^{-D(\rho\|1-F)n}$,
and Lemma 1.1 with $x=v$ gives $\gamma_r\le\frac6{1-2\epsilon_0}2^{-D(\rho\|1-F)n}$. Monotonicity of capture gives $\mathrm{cap}_{V_1}\le\gamma_r$. Correct.

### Corollary 1.3: constants recomputed

I used $1-F=\sin^2(\pi/8)=(1-1/\sqrt2)/2=0.1464466$ and $\beta=\log_2(1/F)=0.228447$.

| quantity | file | mine |
|---|---|---|
| $H(1/10)$ | 0.4690 | 0.468996 |
| $D(1/10\,\|\,1-F)$ | 0.0138 | $0.0687999-0.0550374=0.013763$ |
| $H(1/30)$ | 0.2108 | 0.210843 |
| $D(1/30\,\|\,1-F)$ | 0.1024 | $0.1735523-0.0711783=0.102374$ |

(i) Defect $\le n/80$ (integer defects, so $J\le\lfloor n/80\rfloor$; also $J\le n/64$).
- $\rho=8J/n\le\frac1{10}<1-F$ and $\binom n{\le r}\le2^{H(\rho)n}\le2^{0.469n}$, so $\epsilon_0\le2^{1-0.031n}$. At $n\ge300$ this is $\le2^{-8.3}\le2^{-8}$.
- Hence $\frac6{1-2\epsilon_0}\le\frac{6\cdot128}{127}<6.05\le7$.
- $D(\rho\|1-F)$ decreases in $\rho$ on $[0,1-F]$, so $D\ge0.013763>0.0137$.
- Bound: $7\cdot2^{-0.0137n}$. Confirmed.

(ii) Defect $\le n/240$.
- $\rho\le\frac1{30}$, so $\epsilon_0\le2^{1-0.289n}$, which is negligible at $n\ge300$.
- $D\ge0.102374>0.1023$.
- Bound: $7\cdot2^{-0.1023n}$. Confirmed.

Both corollary bounds hold at any list length, since only $V_1\subseteq U_r$ is used. The comparison with S46260 is also
right: $\beta-H(1/30)=0.01760$, and $H(1/10)>\beta$, so S46260 is void at $n/80$.

### Remarks (not errors)

- R1 (card statement). The card must carry the hypotheses of Thm 1.2(b): $n\ge6$, an integer $J\le n/64$, $\epsilon_0<\frac12$ and
  $\rho<1-F$. The Hand-back line omits them; Cor 1.3 checks them for its two cases.
- R2. In Thm 1.2 the clause "$r=8J<n/6$" is automatic from $J\le n/64$.
- R3. Lemma 1.1 says the families are "disjoint". This is not needed: the Gram bound already gives linear independence.

Verdict: Correct

# 03-referee-s46461

## Referee: proposed S46461 (Lemma 2.1 (a), (b) and Lemma 2.4 of `README.md#01-agent-mixed`)

Independent referee, 2026-12-07. I did not write the proof. Read: `README.md#01-agent-mixed` Sections 0 and 2 and the
Hand-back. I referee Lemma 2.1 (a), (b) and Lemma 2.4, because the Hand-back lists 2.1(b) and 2.4 under S46461.

### Setup

Here $\mathrm{cap}_W=\|P_Wv\|^2=\max_{0\ne z\in W}|\langle z|v\rangle|^2/\|z\|^2$ for a unit $v$, $B'=B\ominus(A\cap B)$, and
$\mu(A,B)=\min\{\|P_{A^\perp}b\|^2: b\in B',\|b\|=1\}$, with $\mu=1$ if $B'=0$.

- $A+B=A+B'$, since $B=B'\oplus(A\cap B)$. Checked.
- $A\cap B'=0$, since such an element lies in $A\cap B$ and is orthogonal to it. Checked.
- For unit $b\in B'$, $\max_{a\in A,\|a\|=1}|\langle a|b\rangle|=\|P_Ab\|$, so $c^2=1-\mu$. Checked.
- $c<1$: otherwise some unit $b\in B'$ has $\|P_Ab\|=1$, so $b\in A\cap B'=0$. Hence $\mu>0$. Checked.
- The remark that $\mu=\sin^2$ of the Friedrichs angle is right. For $b\perp A\cap B$ and $w\in A\cap B$, $\langle w|P_Ab\rangle=\langle w|b\rangle=0$,
  so $P_Ab\in A\ominus(A\cap B)$, and restricting $a$ to $A\ominus(A\cap B)$ gives the same $c$.

### Lemma 2.1(a)

For $z=a+b$ with $a\in A$ and $b\in B'$:
- $\|z\|^2\ge\|a\|^2+\|b\|^2-2c\|a\|\|b\|\ge(1-c)(\|a\|^2+\|b\|^2)$, using $2\|a\|\|b\|\le\|a\|^2+\|b\|^2$ and $c\ge0$. Checked.
- $|\langle z|v\rangle|\le\|a\|\,\|P_Av\|+\|b\|\,\|P_{B'}v\|$, and Cauchy-Schwarz in $\mathbb R^2$ gives
  $|\langle z|v\rangle|^2\le(\|a\|^2+\|b\|^2)(\mathrm{cap}_A+\mathrm{cap}_{B'})$. Also $\mathrm{cap}_{B'}\le\mathrm{cap}_B$, since $B'\subseteq B$. Checked.

Dividing and maximising over $z\in A+B'=A+B$ gives $\mathrm{cap}_{A+B}\le(\mathrm{cap}_A+\mathrm{cap}_B)/(1-c)$. Then
$1-c=(1-c^2)/(1+c)\ge\mu/2$. The degenerate case $B'=0$ gives $c=0$ and $\mu=1$, where the bound is trivial. Correct.

### Lemma 2.1(b)

Take a unit $z=a+b$ and $Q=P_{A^\perp}$.
- $\langle z|v\rangle=\langle z|P_Av\rangle+\langle Qz|v\rangle$ and $|\langle z|P_Av\rangle|\le\sqrt{\mathrm{cap}_A}$. Checked.
- $Qz=Qb$ and $\langle Qb|v\rangle=\langle b|v\rangle-\langle b|P_Av\rangle$, with modulus $\le\|b\|(\sqrt{\mathrm{cap}_B}+\sqrt{\mathrm{cap}_A})$. Checked.
- $\mu\|b\|^2\le\|Qb\|^2$ by the definition of $\mu$ ($b\in B'$), and $\|Qb\|^2=\|Qz\|^2\le\|z\|^2=1$, so $\|b\|\le\mu^{-1/2}$. Checked.

Maximising over unit $z$ gives the claim. Correct.

### Lemma 2.4 (alignment)

- The maximum $\Lambda$ exists: $Q$ is injective on $B'=V_2\ominus(V_2\cap U_r)$ (since $\mu>0$), so the set $\{b\in B':\|Qb\|\le1\}$ is
  compact, of norm at most $\mu^{-1/2}$.
- $\gamma_r>0$ (for example $|0^n\rangle\in U_r$ has overlap $2^{-n/2}$ with $v$), so $\hat a$ is defined.
- In the proof of 2.1(b) with $A=U_r$ and $B=V_2$: $\langle b|P_Av\rangle=\|a\|\langle b|\hat a\rangle$, and $\|Qb\|\le1$, so this is
  $\le\sqrt{\gamma_r}\Lambda$ in modulus.
- The other term is $|\langle b|v\rangle|\le\|b\|\sqrt{\mathrm{cap}_{V_2}}\le\mu^{-1/2}\sqrt{\mathcal S(k)F^n}$, by [[S2305]](1) together with
  $F_S(v)\le F^n$ ([[S4550]]).

Correct, with R1 below.

### Remarks

- R1 (typo). Lemma 2.4 does not state its hypothesis that $V_2$ is spanned by $k$ stabilizer states (needed for $\mathcal S(k)F^n$).
  It is the standing hypothesis of Theorem 2.2 just above. The card should state it, or write $\mathrm{cap}_{V_2}$ in place of $\mathcal S(k)F^n$.
- R2 (card statement). Lemma 2.1 holds for any subspaces $A,B$ and any unit vector $v$; nothing about stabilizer states or $T$ is
  used. The card should say so.
- R3 (ledger hygiene, not correctness). The operator form $P_{A+B}\preceq(P_A+P_B)/(1-c)$ ("angle lemma") is used in
  `attacks/auto-S42120-span-robustness/README.md#01-split`, the attempt on [[S42120]] behind [[S43460]] and [[S43461]]. The
  coordinator should check whether it is already carded, and cite that card instead of duplicating it. Lemma 2.1(a) is
  that inequality applied to $v$, followed by $1-c\ge\mu/2$.

Verdict: Correct

# 04-referee-s46464

## Referee: proposed S46464 (Theorem 2.2 of `README.md#01-agent-mixed`, reduction FF $\Rightarrow$ mixed LOWCAP)

Independent referee, 2026-12-07. I did not write the proof. Read: `README.md#01-agent-mixed` Sections 0-2 and 6 and the
Hand-back. Cards checked: [[S2305]] (uses [[S2301]]), [[S2301]] (its `INDEX.md` entry), [[S4550]] (its `INDEX.md` entry),
[[S43700]] and [[S46260]]. Lemma 2.1 and Theorem 1.2 are refereed separately in `referees.md#03-referee-s46461` and
`referees.md#02-referee-s46460`; both are Correct.

### Cited cards

- [[S2305]](1): for $V$ spanned by at most $k$ stabilizer states and every $\phi$, $\|P_V\phi\|^2\le\mathcal S(k)F_S(\phi)$, with
  $\mathcal S(k)=2^{12\sqrt{k\log_2(2k)}}$. Its proof goes through the rank-extent bound $\xi\le\mathcal S(k)\|\cdot\|^2$ of [[S2301]].
- [[S4550]]: a stabilizer group of rank $l$ captures at most $F^l$ of $\phi^{\otimes n}$. At $l=n$ this gives $F_S(v)\le F^n$.
- Together they give $\kappa_2=\mathrm{cap}_{V_2}\le\mathcal S(k)F^n$. The file's section 0 cites exactly this combination (S2301 with
  S2305, and S4550). The proof of Thm 2.2 says only "by S2301", see R2.

### First inequality (the reduction proposed as S46464)

$$\mathrm{cap}_{V_1+V_2}\le\frac{2(\gamma_r+\mathcal S(k)F^n)}{\mu(U_r,V_2)}$$
- $V_1\subseteq U_r$ by Thm 1.2(a): $n\ge6$, $J\le n/64$, $r=8J$. So $V_1+V_2\subseteq U_r+V_2$, and capture is monotone. Checked.
- Lemma 2.1(a) with $A=U_r$ and $B=V_2$ gives $\mathrm{cap}_{U_r+V_2}\le2(\gamma_r+\kappa_2)/\mu(U_r,V_2)$. Checked.
- $\kappa_2\le\mathcal S(k)F^n$ as above. Checked.

This inequality needs neither $\epsilon_0<\frac12$ nor $\rho<1-F$, because $\gamma_r$ appears unevaluated. Correct.

### Second inequality

$2\gamma_r\le2^4\,2^{-D(\rho\|1-F)n}$ is said to follow from "Thm 1.2(b) with $6/(1-2\epsilon_0)\le8$". The step $6/(1-2\epsilon_0)\le8$
needs $\epsilon_0\le\frac18$. The theorem assumes only "as in Theorem 1.2(b)", that is $\epsilon_0<\frac12$. For $\epsilon_0\in(\frac18,\frac12)$ the
displayed second bound is not proved.

The fix (R1) is to add $\epsilon_0\le\frac18$, or to write $\frac{12}{1-2\epsilon_0}$ in place of $2^4$. Every use in the file has $\epsilon_0\le2^{-8}$: the
"in particular" clause, Cor 3.4 and Section 5. The reduction proposed as S46464 is the first inequality, so this does not
affect it.

### The "in particular" clause

Take $n\ge300$ and defect $\le n/240$, so $\rho\le\frac1{30}$.
- $\epsilon_0\le2^{1-0.289n}$, so $6/(1-2\epsilon_0)\le8$ holds here.
- $D(\rho\|1-F)\ge D(\frac1{30}\|1-F)=0.10237$, recomputed in `referees.md#02-referee-s46460`.
- For $k=o(n^2/\log n)$ we have $\log_2k\le2\log_2n+O(1)$, so $k\log_2(2k)=o(n^2)$ and $\log_2\mathcal S(k)=o(n)$.

So, with $\mu\ge2^{-\delta n}$:
$$\mathrm{cap}\le2^{\delta n}\big(2^4\,2^{-0.1023n}+2^{1+o(n)}2^{-\beta n}\big)\le2^{-(0.1023-\delta-o(1))n},$$
since $\beta=0.22845>0.1023$. Correct.

### Assumes FF (S46463), concludes mixed LOWCAP (S46465)

Neither proposed card has a fixed text yet, so I checked the implication against Section 6.
- FF gives, for spans of $k(n)$ stabilizer states, $\mu(U_r,V_2)\ge2^{-\delta n}$ with $\delta<0.1023$, for $r\le n/30$.
- A span of $k'\le k(n)$ states is a span of $k(n)$ states (repeat a term). So FF at $k(n)$ gives FF at $k'(n)=\min(k(n),n^2/\log^2n)$.
- At that $k'$, the clause above gives mixed LOWCAP with any $\eta<0.1023-\delta$.

The implication is valid, with one condition on how the cards are written (R3).

### Remarks

- R1 (required wording fix). Add $\epsilon_0\le\frac18$ to the second display, or replace $2^4$ by $12/(1-2\epsilon_0)$.
- R2 (citation). Cite [[S2305]](1) and [[S4550]] for $\mathrm{cap}_{V_2}\le\mathcal S(k)F^n$. [[S2301]] alone gives only the extent bound.
- R3 (card text). The S46465 statement must keep $k=o(n^2/\log n)$, or an explicit $k\le cn^2/\log n$ with
  $12\sqrt{2c}<\beta-0.1023$ (asymptotically $\log_2(2k)\sim2\log_2n$). Above that scale the $\mathcal S(k)F^n$ term is not small
  and the reduction says nothing. Without that cap, "FF implies mixed LOWCAP at the same $k$" (Section 6) does not follow
  from Theorem 2.2 for $k(n)\ge n^2$. It follows only at $\min(k(n),cn^2/\log n)$.
- R4. In the reduction card, state that $V_1$ has defect $\le J$ with $J\le n/64$ and $r=8J$, and that $\mu(U_r,V_2)$ is taken at this $r$.

Verdict: Correct

# 05-referee-s46462

## Referee of proposed S46462 (README.md#01-agent-mixed, Lemmas 3.1, 3.2, Thm 3.3, Cor 3.4, Example 3.5)

Referee: independent agent (did not write the proofs), 2026-12-07. Read only; no ledger edits.

### Cited inputs checked against the cards

- S43700(3) (`ledger/cards/S43700-near-symmetric-...md`, refereed): for $n\ge6$, $16J(n+1)/n\le n/2$, a stabilizer state in $\bigoplus_{j\le J}E_j$ is $|0_\sigma\rangle^{\otimes B}\phi_0+|1_\sigma\rangle^{\otimes B}\phi_1$, and $|R|\le8J$ when $J\le n/64$. The hypothesis $16J(n+1)/n\le n/2$ follows from $J\le n/64$ ($(n+1)/4\le n/2$). "Defect $\le J$" means $s\in\bigoplus_{j\le J}E_j$ (README 03, notation). Matches the quote in Sec. 0.
- S4550 (refereed): at $\ell=n$, $|\langle s|v\rangle|^2\le F^n$ for every stabilizer state. Used correctly.
- Thm 1.2 (needed for Cor 3.4). (a) In the $\sigma$-basis every support string is $0^By$ or $1^By$ with $|y|\le|R|\le r$, so $s\in H^\sigma_r$. Correct. (b) $p_X=|1+\omega|^2/4=F$, $p_Y=|1+e^{-i\pi/4}|^2/4=F$, $p_Z=\frac12$ recomputed; each of the six tails is a Chernoff tail with $\rho\le q\in\{1-F,F,\frac12\}$, and $D(\rho\|q)\ge D(\rho\|1-F)$. Correct.
- Lemma 1.1 (frame inequality): Gram $=I+E$, block norms $\le\|B_{\sigma\tau}\|_{HS}=d\,2^{-n/2}=\epsilon_0$ (all cross overlaps have modulus $2^{-n/2}$), $3\times3$ block-norm matrix has norm $\le2\epsilon_0$; Cauchy-Schwarz step correct. $\|P_\sigma P_\tau\|=\|B_{\sigma\tau}\|$ correct.
- Lemma 2.1(a): $\|a+b\|^2\ge(1-c)(\|a\|^2+\|b\|^2)$, $1-c\ge\mu/2$, $c<1$ because $A\cap B'=0$. Correct.

### Lemma 3.1 (affine fraction)

Checked every step. $|A_K|>|A|/2$ forces $A_K\cap(z+A_K)\ne\emptyset$, so $z=y+y'$ with $y,y'\in A_K$; the three weight cases give $|z|\le2r$ or $|z|\ge n-2r$, so $L\subseteq K_{2r}$. $L_0$ is closed under addition because $4r<n-2r$ ($r<n/6$); two elements of $L\setminus L_0$ sum into $L_0$, so $[L:L_0]\le2$. The reduced-echelon sum has weight $\ge m$, so $m\le2r$. The final "$\phi=0$ or $\phi\ge2^{-(2r+1)}$" follows in both cases $\phi\ge\frac12$ and $0<\phi<\frac12$. Correct.

### Lemma 3.2 (uncertainty)

$|\langle y_\tau|s\rangle|\le2^{\ell_\sigma}\cdot2^{-n/2}\cdot2^{-\ell_\sigma/2}$ and the left side is $2^{-\ell_\tau/2}$ on $A_\tau$; gives $\ell_\sigma+\ell_\tau\ge n$. The flat-amplitude-on-affine-support fact is the standard Dehaene-De Moor form, transported by $H$ (for $X$) or $HS^\dagger$ (for $Y$); phase conventions do not affect moduli. Correct.

### Theorem 3.3 (one-term gap)

- $\mu(U,\mathbb Cs)=\|P_{U^\perp}s\|^2$ when $s\notin U$ (then $B'=\mathbb Cs$). The proof's lower bound is positive whenever $\phi_{\sigma^*}>0$, so it also shows $s\notin U$ in that case.
- $\ell_\tau\ge n/2$ for $\tau\ne\sigma^*$ (from Lemma 3.2 and minimality), so $\|P_\tau s\|^2\le d2^{-\ell_\tau}\le\epsilon_0$. Correct.
- Case $\phi\ge\frac12$: $\|P_Us\|^2\le(\frac12+2\epsilon_0)/(1-2\epsilon_0)$, $\mu\ge\frac14$. Correct.
- Case $0<\phi<\frac12$: $\ell_{\sigma^*}\le2r+1$, $\phi\ge2^{-2r-1}$, $\ell_\tau\ge n-2r-1$. The identity $\mu=\phi-\|P_{U\ominus H}s_\perp\|^2$ is correct ($P_U=P_H+P_{U\ominus H}$, $P_{U\ominus H}P_Hs=0$). Lemma 1.1 on $s_\perp$ (the $\sigma^*$ term is $0$), $\|P_\tau s_\perp\|\le(d2^{-(n-2r-1)})^{1/2}+\epsilon_0$ via $\|P_\tau P_{\sigma^*}\|\le\epsilon_0$, and $(a+b)^2\le2a^2+2b^2$ summed over two $\tau$ give the factor $4/(1-2\epsilon_0)$. Correct.
- Constants recomputed. $H(1/30)=0.210843$ (the file rounds this down to $0.2108$; it should be $0.2109$, see T1). With the exact value: $\epsilon_0\le2^{1-0.28916n}\le2^{-16.3}$ at $n=60$; $d2^{4r+3-n}\le2^{(0.21084+0.13334-1)n+4}=2^{-35.3}$ at $n=60$; $\epsilon_0^22^{2r+2}\le2^{(0.42169+0.06667-1)n+4}=2^{-26.70}$ at $n=60$. Both exponents are decreasing in $n$ and increasing in $\rho$, so both terms are $<2^{-26}$ for all $n\ge60$, $\rho\le\frac1{30}$, and $\frac{4}{1-2^{-15}}\cdot2\cdot2^{-26}<1$. So $\mu>2^{-2r-1}-2^{-2r-2}=2^{-2r-2}$. Correct.

### Corollary 3.4

- $J=\lfloor n/240\rfloor$ (defects are integers), $r=8J\le n/30$, $J\le n/64$, $r<n/6$.
- $D(1/30\,\|\,1-F)$ recomputed: $1-F=0.1464466$; $\frac1{30}\log_2\frac{1/30}{1-F}=-0.071178$, $\frac{29}{30}\log_2\frac{29/30}{F}=0.173554$; $D=0.10238\ge0.1023$. $\beta=0.22845$.
- If $s\notin U_r$: Lemma 2.1(a) with $A=U_r$, $B=\mathbb Cs$ and Thm 3.3 give $\mathrm{cap}\le2\cdot2^{2r+2}(\gamma_r+F^n)$. $\gamma_r\le\frac6{1-2\epsilon_0}2^{-Dn}$ and $F^n=2^{-D(0\|1-F)n}\le2^{-Dn}$, so $\gamma_r+F^n\le9\cdot2^{-Dn}$. Then $72\cdot2^{(2\rho-D(\rho\|1-F))n}$ with $2\rho-D$ increasing in $\rho$; at $\rho=\frac1{30}$ it is $0.066667-0.10238=-0.0357\le-0.0356$, and $72<2^7$. Correct.
- If $s\in U_r$: the file cites Cor 1.3(ii), whose hypothesis (all terms of defect $\le n/240$) need not hold for $s$. What is needed, and true, is $V_1+\mathbb Cs\subseteq U_r$, so $\mathrm{cap}\le\gamma_r\le7\cdot2^{-0.1023n}$ by Thm 1.2(b) (T2).

### Example 3.5

$s=|0\rangle^{n-r-1}|+\rangle^{r+1}$: in the $Z$-basis the only support string outside $K_r$ is $0^{n-r-1}1^{r+1}$ (weight $r+1<n-r$), with amplitude $2^{-(r+1)/2}$. So $\|Q_Zs\|^2=2^{-r-1}$, and $U_r^\perp\subseteq(H^Z_r)^\perp$ gives $\|P_{U_r^\perp}s\|^2\le2^{-r-1}$. Capture $2^{-(n-r-1)}F^{r+1}$ recomputed. To read this as $\mu(U_r,\mathbb Cs)\le2^{-r-1}$ one needs $s\notin U_r$ (otherwise $\mu=1$ by convention). This holds: $\sigma^*=Z$ ($\ell_Z=r+1$, $\ell_X=n-r-1$, $\ell_Y=n$) and $\phi_Z=2^{-r-1}\in(0,\frac12)$, so the proof of Thm 3.3 gives $\|P_{U_r^\perp}s\|^2\ge2^{-2r-2}>0$. The example leaves this unstated, and it also leaves unstated the hypotheses $n\ge60$, $r\le n/30$ that it needs to quote Thm 3.3 (T3).

### Errors and gaps

None of substance. The trivially fixable wording items are:
- T1 (Sec. 0 and the proof of Thm 3.3): $H(1/30)=0.21084$, so the 4-digit value should read $0.2109$, not $0.2108$. Every margin holds with the exact value; the recomputation is above.
- T2 (proof of Cor 3.4, case $s\in U_r$): cite Thm 1.2(b) for $\gamma_r$, using $V_1+\mathbb Cs\subseteq U_r$, rather than Cor 1.3(ii).
- T3 (Example 3.5): add $n\ge60$, $r\le n/30$, and the remark that $s\notin U_r$ (proved above).

Verdict: Correct

# 06-referee-s46466

## Referee of proposed S46466 (README.md#01-agent-mixed, Prop 6.1 and Cor 6.2)

Referee: independent agent (did not write the proofs), 2026-12-07. Read only; no ledger edits.

### Cited inputs checked

- S2301(3) (`ledger/cards/S2301-pauli-block-elimination-and-rank-extent-bound.md`, refereed): $\chi(w)\le k\Rightarrow\xi(w)\le\mathcal S(k)\|w\|^2$. With S4550 at $\ell=n$ ($|\langle s|v\rangle|^2\le F^n$), a unit $w=\sum c_is_i\in V_2$ has $|\langle w|v\rangle|\le\|c\|_1F^{n/2}$, so $\mathrm{cap}_{V_2}\le\mathcal S(k)F^n$. Used correctly.
- Lemma 2.1(a) of the same file (checked in `referees.md#05-referee-s46462`): $\mathrm{cap}_{A+B}\le2(\mathrm{cap}_A+\mathrm{cap}_B)/\mu(A,B)$ for any subspaces. Correct.
- Thm 1.2(b), one basis: $\mathrm{cap}_{H^\sigma_r}=\|P_\sigma v\|^2$ is the sum of two binomial tails, each $\le2^{-D(\rho\|1-F)n}$. No frame constant enters, because $P_\sigma$ is an exact projector. Recomputed $D(1/30\|1-F)=0.10238\ge0.1023$, and $D$ decreases in $\rho$ on $[0,1-F]$. Correct.

### Proposition 6.1 (product formula)

- $S=\mathrm{span}(s_j)$ meets $A$ trivially, and $V_2=S\oplus(V_2\cap A)$, because the images of the $s_j$ form a basis of the quotient. Correct.
- Take $b\in V_2\ominus(V_2\cap A)$, $b=x+h$. Then $\|x\|^2=\|b\|^2+\|h\|^2$ (as $b\perp h$) and $P_{A^\perp}x=P_{A^\perp}b$. If $x=0$, then $b\in V_2\cap A$ and $b\perp V_2\cap A$, so $b=0$. Hence $\mu\ge\min_{x\in S}\|P_{A^\perp}x\|^2/\|x\|^2$. Correct.
- That minimum is the least eigenvalue of the pencil $(M,G)$. $G\succ0$ because the $s_j$ are independent. $M\succ0$ because $P_{A^\perp}x=0$ forces $x\in S\cap A=0$. $M\preceq G$ because $P_{A^\perp}\preceq I$. So all eigenvalues lie in $(0,1]$ and the least is at least their product $\det M/\det G$. Hadamard with unit $s_j$ gives $\det G\le1$. Correct.
- Gram-Schmidt: $\det M$ is the Gram determinant of the $P_{A^\perp}s_j$, which equals $\prod_j\mathrm{dist}^2(P_{A^\perp}s_j,P_{A^\perp}\mathrm{span}(s_{<j}))$. Also $\mathrm{dist}(y,A+W)=\min_{w\in W}\|P_{A^\perp}(y-w)\|$. Together these give the displayed product. Correct.
- Degenerate case $V_2\subseteq A$: $m=0$, the empty product is $1$, and $\mu=1$ by convention. Consistent.

### Corollary 6.2 (single-basis container, Cauchy-Binet over $\mathbb Z[i]$)

- $P_{A^\perp}=Q_\sigma=\sum_{x\notin K_r}|x_\sigma\rangle\langle x_\sigma|$. So $M=S^*S$, where $S$ has rows indexed by strings outside $K_r$ and entries $S_{x,j}=\langle x_\sigma|s_j\rangle$. Cauchy-Binet gives $\det M=\sum_X|\det S_X|^2$. Correct.
- Entries. In the $Z$-basis a stabilizer state is $e^{i\theta}2^{-\ell/2}i^{l(x)}(-1)^{q(x)}$ on an affine set of dimension $\ell$ (Dehaene-De Moor). The bases are transported by $H$ ($X$) or $HS^\dagger$ ($Y$), which map $|x\rangle_\sigma$ to $|x\rangle$ with no extra phase under the standard eigenvector convention. Section 0 does not fix the phases of $|0_\sigma\rangle,|1_\sigma\rangle$, but any other convention multiplies the rows of $S$ by unimodular scalars, and that leaves $|\det S_X|$ unchanged. So the claim holds for every convention (T1).
- So $\det S_X\in e^{i\theta}2^{-\sum_j\ell_j/2}\mathbb Z[i]$. A nonzero Gaussian integer has modulus $\ge1$, and some $\det S_X\ne0$ because $\det M>0$ ($M\succ0$, shown above). Hence $\mu\ge\det M\ge2^{-\sum_j\ell_\sigma(s_j)}$. Correct for every $r<n/2$.
- Capture bound. $V_1+V_2\subseteq H^\sigma_r+V_2$, so Lemma 2.1(a) gives $\mathrm{cap}\le2\cdot2^{\delta n}(2\cdot2^{-0.1023n}+\mathcal S(k)F^n)$, which is the displayed bound. Correct.

### Scope of the "mixed statement"

The displayed inequality of Cor 6.2 is proved exactly as stated. For it to be exponentially small, the second term $2^{\delta n+1}\mathcal S(k)F^n=2^{-(\beta-\delta)n+1+\log_2\mathcal S(k)}$ also needs $\log_2\mathcal S(k)<(\beta-\delta-\eta)n$, e.g. $k=o(n^2/\log n)$. The hand-back line ("giving mixed LOWCAP when ... $\delta<0.1023$") leaves this condition on $k$ implicit. Theorem 2.2 states the same condition, so a card for S46466 should state it explicitly (T2). The condition is not automatic: terms with $\ell_\sigma=0$ (single $\sigma$-strings) add nothing to $\sum\ell_\sigma$, so $\delta n$ does not bound $k$. Also, the sum $\sum_j\ell_\sigma(s_j)$ runs over the chosen quotient basis $s_1,\dots,s_m$, not over all terms. A hypothesis on all terms implies it.

### Errors and gaps

None in the mathematics. Trivially fixable items:
- T1: fix the eigenvector phase convention in Sec. 0, or note that $|\det S_X|$ does not depend on it.
- T2: the card statement for the mixed conclusion must carry the length condition $\log_2\mathcal S(k)\le(\beta-\delta-\eta)n$ (e.g. $k=o(n^2/\log n)$) explicitly, as Thm 2.2 does.

Verdict: Correct

# 07-referee-s46467

## Referee of proposed S46467 (README.md#01-agent-mixed, Prop 4.1)

Referee: independent agent (did not write the proofs), 2026-12-07. Read only; no ledger edits.

### Cited inputs checked

- Lemma 3.4 of `attacks/auto-S44260-lowcap/README.md#03-agent-enumerators`: $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}$ with $\Pi=\Pi_{\rm sym}$. The proof is $\langle w|v\rangle=\langle\Pi w|v\rangle$ and $\|\Pi w\|\le\|w\|$. Correct. $\Pi$ is linear, so $\Pi(V_1+\mathbb Cs)=\Pi V_1+\mathbb C\,\Pi s$.
- Prop 3.8(a) of the same section: $s_k=|+\rangle^{\otimes(n-k)}|-\rangle^{\otimes k}$ has $\Pi s_k=\binom nk^{-1/2}D^X_k$ and $\mathrm{cap}_{\Pi\mathbb Cs_k}=\binom nkF^{n-k}(1-F)^k$. Recomputed: $|\langle+|T\rangle|^2=|1+\omega|^2/4=F$ and $|\langle-|T\rangle|^2=|1-\omega|^2/4=1-F$, so $|\langle s_k|v\rangle|^2=F^{n-k}(1-F)^k$. Also $\|\Pi s_k\|^2=\binom nk^{-1}$, and $\mathrm{cap}_{\mathbb C\Pi s}=|\langle s|v\rangle|^2/\|\Pi s\|^2$. Correct.
- Cor 3.4 of README.md#01-agent-mixed, for the comparison clause. Refereed Correct in `referees.md#05-referee-s46462`. It applies to every stabilizer state $s$, including this product of $X$-eigenstates.

### Proposition 4.1

- Monotonicity: $\Pi(V_1+\mathbb Cs)\supseteq\mathbb C\,\Pi s$, so $\mathrm{cap}_{\Pi(V_1+\mathbb Cs)}\ge\mathrm{cap}_{\Pi\mathbb Cs}$ for every $V_1$, with $V_1=0$ included. Correct.
- Value: with $m=\lfloor(1-F)n\rfloor$, $\binom nmF^{n-m}(1-F)^m=\Pr[\mathrm{Bin}(n,1-F)=m]$. Here $p=1-F\in(0,1)$ is fixed and $|m-np|<1$, so the local limit theorem (or Stirling) gives $(1+o(1))/\sqrt{2\pi np(1-p)}=\Theta(n^{-1/2})$. Correct. The proof says "at its mode". The mode of $\mathrm{Bin}(n,p)$ is $\lfloor(n+1)p\rfloor$, which can differ from $m$ by one. Any point within $O(1)$ of $np$ gives the same order, so this is a wording slip only (T1).
- Comparison: for $V_1$ of defect $\le n/240$ and $n\ge300$, $\mathrm{cap}_{V_1+\mathbb Cs}\le2^{-0.0356n+7}$ by Cor 3.4. So the symmetrised bound exceeds the true capture by a factor $2^{\Omega(n)}$, and symmetrising the whole space $V_1+V_2$ cannot give an exponential bound once $k\ge1$. The conclusion follows.
- Scope: the proposition is a barrier for the specific bound $\mathrm{cap}_V\le\mathrm{cap}_{\Pi V}$. It does not claim more, apart from the remark that Young-subgroup symmetrisation ([[S46300]]) "has the same defect". That remark is not part of Prop 4.1, and I did not referee it.

### Errors and gaps

None. Trivially fixable:
- T1 (proof of Prop 4.1): replace "the binomial probability at its mode" with "the binomial probability at $m$, $|m-np|<1$". The order $\Theta(n^{-1/2})$ is unchanged.

Verdict: Correct
