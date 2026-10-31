# Referee batch N70

Round 36. Cards: S0127, S0240, S0306, S0313, S0318, S0319, S0326, S0334. Every verdict was reached before reading any History or earlier referee file on these cards. `attacks/round25-exchange/08-referee-01.md` was opened only as the proof pointer of S0240. Private pointers were not opened; none was needed.

## 1. Verdicts

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S0127 | Correct | yes | Subtract the relation at two points of a fibre of the other phases: $v(g_j)\ge e-2$. Depth, $a_{\max}$ and the rigid case follow by S0101. |
| S0240 | Minor | yes | Clauses (1), (2), (3) re-derived. The proof of (3) has $x\in L_V$, the seal has $x\in V$; both sums meet $L_V$ in the same lattice, and $t\in L_V$. |
| S0306 | Correct | yes | All identities of the four lemmas recomputed by hand; $k$-choice, monotonicity and Fekete check; $\Omega(m^2/\log^2m)$ is arXiv:2411.04790v3 footnote 8 (for $\chi_\delta$, and $\chi\ge\chi_\delta$). |
| S0313 | Minor | yes | Fekete and the product inequality prove it. The proof never gives $c^*_1>0$ for $K\ge1$ (S0312, unlisted). The decimal $1.6617$ is rounded up: the proved floor is $1.66166\ldots$. |
| S0318 | Correct | yes | $W$ theorem, restriction, product bound; the $(3,3)$ identity expanded by hand, and $u,v$ are stabilizer states. |
| S0319 | Correct | yes | Block recursion, closed form, and the seven-term identity for $\gamma(5,5)$ checked term by term, including the value table of $\frac12(t_++t_-)$ on $F$. |
| S0326 | Correct | yes | S0316's proof re-read and sound; parity-class restriction gives (1); the minimal $\gamma+1$ example checks; $\Gamma$ is Clifford bookkeeping. $N_m$ is unnamed in the seal but defined in the pointer. |
| S0334 | Minor | yes | Lift identity, Cliffords, base cases and entropy optimum re-derived. The $\rho$ clause needs the limit to exist (not in `uses`); $1.66167\ldots$ is a rounding of $1.661665\ldots$; the exact form governs. |

## 2. Clauses that stand

No card in this batch is Gap, Overclaimed, Wrong or Unverifiable, so every clause of all eight cards stands. The one caution: where S0313 or S0334 is used with a decimal, use $\vartheta=-\log_2(3^{1/4}-1)=1.6616657\ldots$, not $1.6617$.

## 3. `uses` corrections

| card | add | remove | why |
|---|---|---|---|
| S0127 | S0120 | none | "rigid" and "lattice-rigid" are S0120; "rigid implies the basis is lattice-rigid" is read off there. S0120 uses only S0001, S0100. |
| S0240 | S0105 | none | The example clause rests on the rigidity of $V_1^{\otimes4}$ and on $t_1$. S0105 is now only in `related`. S0105 uses S0100, S0101, S0104, S4180, and those use only S0100, S0101, so no cycle. |
| S0306 | none | none | S0001, S0300, S0304, S0305 are all invoked. |
| S0313 | S0312 | none | $c^*_1=1/2>0$ is what makes $K\ge1$. S0312 uses S0309, S0310, S0030, S0301, so no cycle. S0309 is reached only through S0310; harmless, leave it. |
| S0318 | none | none | All invoked. |
| S0319 | none | none | S0318 enters only through $\gamma(1,1)=1$ and as the source of the identity, which the proof re-derives; leave it. |
| S0326 | none | none | All invoked. |
| S0334 | S0310 | none | The existence of $\rho$ is superadditivity of $-\log_2c^*_k$ (S0310 with Fekete). S0313 cannot be added, since S0313 uses S0334 and that would be a cycle. S0310 reaches S0309, S0311, S0333, S0317, S0316 and definitions, not S0334, so no cycle. |

## 4. Notes

**S0127.** Cor 4.2 of the route carries no separate proof, and needs none. If $Q_j(x)\ne Q_j(x')$ on a fibre, then $s_l(x)=s_l(x')$ for $l\ne j$, and $\varpi^e(t(x)-t(x'))=g_j(s_j(x)-s_j(x'))$ with $v(s_j(x)-s_j(x'))\in\{1,2\}$. For depth: write $t=\sum b_ls_l$, put $e=\max(0,-\min v(b_l))$, $g_l=\varpi^eb_l\in R$. If $e>0$ some $g_j$ is a unit, so $e\le2$. With $L_B=L_S(V)$, S0101 gives $e^{\min}(V,t)=e(B,t)\le2$, hence $a_{\max}\le2$. The Kerdock remark is in the title and Description only, not in the seal.

**S0240.** (1) is the dual-lattice criterion for $\varpi^et\in L_S$, with $\Sigma(V)$ generating $L_S$. (2) "If": $\psi(t)\ne0$ forces $b=\min_sv(\psi(s))<\infty$, and $\varpi^{-b}\psi|_V\in L_S^\vee$. "Only if": $\psi=\varpi^{a_{\max}}\phi$ is integral on $L_V$, a direct summand, so it extends. The max formula follows, and $t=0$ is trivial under $\max\emptyset$. (3) In a Smith basis, $\psi(t)\equiv\sum_{a_i\ge a}\alpha_it_i$ mod $\varpi$. Repair: the proof computes $N_a=\varpi L_V+\{x\in L_V:\varpi^{a-1}x\in L_S\}=\bigoplus_{a_i<a}Ru_i\oplus\bigoplus_{a_i\ge a}\varpi Ru_i$. The sealed set with $x\in V$ is $W_a=\bigoplus\varpi^{\min(1,a_i-a+1)}Ru_i$, which can be non-integral, but $W_a\cap L_V=N_a$ and $t\in L_V$. Example: $t=2t_1^{\otimes4}$ has coefficients of valuation $-2$, so $e^{\min}=2$, and $\psi(t)\in\varpi^2R$ for every $\psi$.

**S0306.** Recomputed: the sector projection; $\Theta$ (restriction gives $W_4$, the $(\mathbb 1+X)$ step gives $g_3$, the Clifford gives $\mathrm{CCZ}/\sqrt2$); the exponent $-2\alpha\beta+4\alpha\beta u$ in the AND circuit; $V^\dagger$ gate by gate, with the injection acting as exactly $T^\dagger_g$; the induction $\Phi_k$. $k=\lceil(m-1)/2\rceil$ has $2k+1\ge m$ and $6k\le3m$. The upper half is S0304 (Note 1, Corollary 2, item 3), itself a union over $m+1$ layers of S0302. Last clause: at $m<3$ it reads $\ge1/2$. Mehraban-Tahmasbi alone gives only $\Omega(m^2)/\mathrm{polylog}$ (their Theorem 1.1); the exact power $\log^2$ is footnote 8 of Gosset-Kothari-Wu, for constant $\delta$; exact rank dominates $\chi_\delta$. I read those pages of both arXiv PDFs; I did not check either paper's proof. Description nit: "with $k=\lfloor m/3\rfloor$" should be $k=\lceil(m-1)/2\rceil$; $\lfloor m/3\rfloor$ belongs to the last clause.

**S0313.** (1) $c^*_{k_0+j}\le c^*_{k_0}c^*_j=0$, using $c^*_j\le1$ ($s=j$ in S0301). "Initial segment with $K\ge1$" also needs $1$ in the set: Theorem 1's proof does not say so, the card's Description does, through S0312. (2) $f=-\log_2c^*_k$ is superadditive with values in $[0,\infty]$; Fekete if all finite, else $f=\infty$ from $k_0$ on; the floor is S0334's first clause. Digits, computed by hand to ten places: $3^{1/4}-1=0.3160740130$, $\ln=-1.1517788746$, so $\vartheta=1.6616657$, and $2^{-1.6617}<3^{1/4}-1$. So $\vartheta<1.6617$; read literally as a truncation, "$1.6617\ldots$" exceeds what is proved by $3.4\times10^{-5}$. With the rounding reading the seal holds. No circularity: S0313(2) needs only S0334's first clause.

**S0318.** $\psi_{1,b}=|1\rangle\otimes W_b$; $W_2$ is a stabilizer state; restriction of a coordinate of one side to $1$ leaves $W$ of the other, tensored with a basis vector. $u\pm v$ are $2\delta_{3,1}$ and $2|111\rangle$; expanding gives $\frac12(u\otimes u+v\otimes v)=\delta\otimes\delta+|111\rangle|111\rangle$. $v$ has phase $(-1)^{y_1y_2}$ on the affine plane of odd strings.

**S0319.** $\psi_{3k,3l}=\sum\delta_{A_i}\otimes\delta_{B_j}$ with $2kl$ product terms and the remainder $(\sum|e_{A_i}\rangle)\otimes(\sum|f_{B_j}\rangle)$, sent by the CNOTs to $\psi_{k,l}\otimes|0\rangle$. Base $\gamma(1,1)=1$; induction $2\cdot9^j+(9^j+3)/4=(9^{j+1}+3)/4$. For $(5,5)$: $e_2+e_5+e_A=1^5$ and $f_3+f_4+f_B=1^5$, so $F$ is a flat; the phases of $t_\pm$ agree exactly on $\alpha\beta=\gamma'\delta'$; the value table is right (including $-1$ at $(1^5,1^5)$); the five contributions sum to $(\delta_A+p_P)\otimes(\delta_B+p_Q)$. The seven terms are stabilizer states. The private data directory is not needed.

**S0326.** S0316's proof (Note 6e, Lemma 1) re-read and sound; its referee file was not opened: $\Pi^\lambda_P\Pi^\epsilon_Q\phi=\frac12\phi$ makes $Q$ free, so no Hermitian $Q$ in $\mathcal L_s$ anticommutes with $P$, and a Lagrangian is its own commutant. Parity-class restriction removes classes other than (odd, odd), by independence. Minimality example: $s_1^\pm=\Pi^\pm_{X_i}s_1$ are not $Z_L$-eigenvectors, every $r$-subset of $T'$ contains one, and item 1 forbids that. $\Gamma$: $U_m\delta_{m,1}=|1\rangle\otimes g_{m-1}$; removing $|1\rangle|1\rangle$ preserves stabilizer states in both directions; $N_{a+b}/N_{a+b-2}$ is not in the seal. Checked $a=1$ and $a=b=1$: $g_0=1$, $N_0=1$, $\mathcal D(1,1)=\{|11\rangle\}$. $N_m$, $Z_L$, $Z_R$ are not defined in the seal; $N_m$ is the ray count of Note 6i, forced by the word "so"; $Z_L,Z_R$ are in S0316.

**S0334.** Lemma 1 coefficients of all six $\delta_{5,j}$, the three $\Omega_p$ (with $\binom w2$ parities at $w\le5$), the lift by coefficient extraction, and the base cases $2,3,4,5\le4\times3^{(n-3)/4}$ for $n\le4$ all check. $S(n+4)\le3S(n)$ uses $a=1$, $q=n-1\ge0$. $g(\sigma)=\sigma H(1/\sigma)-\beta\sigma$ has maximum $-\log_2(2^\beta-1)$ at $\sigma_0=2^\beta/(2^\beta-1)$, confirmed by hand. Both directions of $=2^{-\vartheta k+O(\log k)}$ hold: lower by $\binom sk\le2^{sH(k/s)}$ for all $s$, upper by the nearest integer to $\sigma_0k$, where the loss in $g$ is $O(k^{-2})$. Minimum exists since the ratio tends to $\infty$. The print cross-citation (Note 2e cites Note 6g Theorem 1, which cites Note 2e) is not a logical loop: existence uses only the product inequality.

## 5. Flags outside the batch

- S0023 Description says the best exact bound is $\Omega(n)$; it should say $\Omega(n^2/\log^2n)$, since $\chi\ge\chi_\delta$ (arXiv:2411.04790v3, footnote 8). The series notes already say so.
- S0334's title `2^(-1.6617 k + O(log k))` and S0313's title `[1.6617, infinity]` overstate: $O(\log k)$ does not absorb $3.4\times10^{-5}k$, and the minimum in S0334 is $\ge c\,2^{-\vartheta k}$. Titles are not sealed.
- S0334's Description cites the deprecated S0331; it should cite S0362.
- Note 2e writes $\vartheta=1.66167\ldots$ and Note 6g writes $1.6617\ldots$ as if truncated; both are rounded.
- `writeup/series/refs.bib` comment "verify" on gosset2026state: arXiv v3 says accepted in Quantum 2026-06-20; volume and page were not checked here.
- No card among S0300-S0339 defines $N_m$, the stabilizer ray count used in S0326's seal; a definition card would close that.
