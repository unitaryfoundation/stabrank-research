# Referee N122

Batch: S2440, S2441, S2442, S2443, S2521, S2523, S3124, S3766. Verdicts written before any card History or other referee file was opened. Literature checked directly: `literature/2610.06819v1.pdf` Lemmas 2.4, 2.13, 3.1-3.4, 5.5, Theorem 3.5, Corollaries 3.6, 6.2, 6.4, Theorem 6.1, Proposition 6.3, Lemma A.1(ii,iii). Nothing under `attacks/dicke-program/` or `writeup/dicke-proxy/` was opened.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S2440 | Wrong | no | Last inequality of (2): the min is proved only for $c\ge1-1/\sqrt2$. At $n=8,k=1$ it gives $F_S\le0.2027$, but the card's own lower bound and S3796 give $9/32$. |
| S2441 | Wrong | no | (1): $p=1/10$ has $q=0.9>\cos^2(\pi/8)$. (2) drops the route's $c\ge p_M$: $n=10,k=1$ claims $\xi\ge11.55$, yet $\xi\le10$. (3) fails at $n=2,k=1$. |
| S2442 | Minor | yes | Every clause holds. The lower bound taken from S2441(3) needs a two-line case split at $p_M$; $c_0$ absorbs finite exceptions. S2301, S2305 are missing from `uses`. |
| S2443 | Overclaimed | unknown | (1) is true but needs S2305, so not "purely" S2440 and S0314; $k>n/2$ needs a bit flip. (2) ends in an unproved claim that S0045 "requires" Sinha-Lovitz clustering. |
| S2521 | Minor | yes | Route's Lemma 2.1 is false for a fixed $\tau_0$; substituting S3814's $q_0'$ leaves feature count, degree count and error bound unchanged. Route proves $-3$, sealed $-2$ is weaker. |
| S2523 | Minor | yes | Clifford reduction, index submultiplicativity, union support and Cauchy-Schwarz all check. Only slip: $y$ must be the eigenvalue labelling, or "affine flat" fails. |
| S3124 | Wrong | no | Clause 2's chain ends $9(p-1)(p-2)/(2p^2)\ge3$, false for $p=5,\dots,8$ (2.16 at $p=5$). $N_{\mathrm{ext}}\ge3$ survives by integrality; clauses 1 and 3 stand. |
| S3766 | Correct | yes | Pointwise from S2621(1): cell points off the layer are zeros of $g_T^H$, so a non-zero point off $\Lambda_k\cup U_{\le T_*}$ leaves $C_T^H$ and lies in one more piece of $H$. |

## Clauses that stand

**S2440.** All of (1). In (2): the lower bound, the middle bound, and the last bound with numerator $(3+2\sqrt2)^{k_*}$ for all $c$, or $2^{(2H_2(c)-1)n}$ for $c\ge1-1/\sqrt2$ only. All of (3). The route's display $F_S\le\sqrt{8nc(1-c)}\,2^{-\gamma(c)n}$ also holds, by the case split. Replacing the min by Theorem 1.1(2)'s two cases gives a true card.

**S2441.** (1): the overlap formula for all $p,\alpha$, the value $q_{\pi/4}(p)=\max(1-p,\frac12+\sqrt{p(1-p)/2})$, and $q_{\pi/4}(p)\le\cos^2(\pi/8)$ exactly when $p\ge\sin^2(\pi/8)$. (2): $\xi\ge\binom nk/(2+\sqrt3)^{k_*}$ for all $(n,k)$; the $|H\rangle$ bound for all $(n,k)$; the second term and its $\cos^{-2n}(\pi/8)$ minorant for $c\ge p_M$ only. (3): $\xi\le\binom nk$; the $\Theta$ law for all $(n,k)\ne(2,1)$, after the repair in Notes; the middle-layer extent bound; $1/F_S=O(n^{1/2})$ at the middle layer. $1/F_S=\Omega(n^{1/2})$ is true but not in the route (repair in Notes).

**S2443.** All mathematical content of (1), reading $k'=k_*-m$ and the output up to $X^{\otimes n'}$ when $k>n/2$, with S2305 added. (2) up to and including "caps at $O(k^2\log^2n/\log\log n)$".

**S3124.** Clause 1 entire. Clause 3 entire, as a conditional. Clause 2 with its ending read as $N_{\mathrm{ext}}(F_p)\ge\lceil\binom p3/\max abc\rceil\ge3$ and $\binom p3/\max abc\ge9(p-1)(p-2)/(2p^2)$.

## `uses` corrections

- **S2440:** none. The sealed text cites deprecated S0348 for $C_k$; S3796 is listed and `writeup/series/07_fidelity_and_blocks.tex` has the same definition.
- **S2441:** add S0345 (parity flat, small cases) and S0032 (small cases), both invoked. S2440 is compared with, never invoked in the proof of Theorem 2.1; drop it once S0345 is listed.
- **S2442:** add S2301 (Corollary 3.6) and S2305 (Theorem 6.1, Corollary 6.2), both essential. Remove S0314, never invoked in Theorem 3.1. S0315 is invoked only for an unnecessary $r\ge2$.
- **S2443:** add S2305 (Corollary 6.2), essential to (1). Remove S2442, not invoked by any sealed clause. S1120 is named only as an example in (2); it belongs in `related`.
- **S2521:** remove S1421, compared with but never invoked. S3814 is the real input and is listed.
- **S2523:** none.
- **S3124:** remove S4156. Only the unsealed last sentence of route clause 2 needs codimension $\ge2$. S3951 is reached through S3952.
- **S3766:** none.

## Notes

**S2440.** Counterexample to the last inequality of (2): $n=8$, $k=1$, $k_*=1$, $c=1/8$, all hypotheses met. $2^{(2H_2(c)-1)n}=(8^8/7^7)^2/2^8=1.621<3+2\sqrt2$, so the sealed upper bound on $F_S(W_8)$ is $1.621/8=0.2027$. The sealed lower bound at $m=3$ is $2^{-2}\cdot3^2/8=9/32=0.28125$, and S3796 gives $F(W_8)=9/32$ exactly. The middle term is $\max_d2^{-d}(1+d)^2=9/4>1.621$.

This is not a small-$n$ accident. $\phi(c):=2H_2(c)-1-2\log_2(1+\sqrt2)c$ is concave with $\phi(c^*)=\phi'(c^*)=0$, so the second term is always the smaller one and the min asserts rate $\ge1-H_2(c)$ for every $c$. For $c<c^*$ that contradicts the card's own (3), since $\gamma(c)=H_2(c)-2\log_2(1+\sqrt2)c<1-H_2(c)$. The route's proof of 1.1(2) proves the second bound only for $c\ge c^*$, with the base $(1+x)^2/2\ge1$ needed to push $d$ up to $n$. The min first appears in 1.1(3) without proof.

(1), the flat counting and (3) were checked line by line: $m=\lfloor(2+\sqrt2)k_*\rfloor\le n$ for $c\le c^*$, $2H_2(c^*)-1=2\log_2(1+\sqrt2)c^*$. The route's positivity argument ("strict concavity and $\gamma(0)=\gamma(1/2)=0$") is loose for a piecewise $\gamma$; use concavity on $(0,c^*]$ with $\gamma(0)=0<\gamma(c^*)$, and $1-H_2(c)>0$ on $[c^*,1/2)$.

**S2441.** Clause (1): at $p=1/10$, $|\langle0|\phi_{p,\pi/4}\rangle|^2=0.9>(2+\sqrt2)/4=0.8536$. The route's proof bounds only the second branch of the max.

Clause (2): the route restricts the second term to $p_M\le c\le1/2$; the card drops it. Below $p_M$, $F_S(|\phi_{c,\pi/4}\rangle)=1-c$, not $\frac12+\sqrt{c(1-c)/2}$. At $n=10$, $k=1$, $c=1/10$ the term is $0.9^9/(\frac12+\sqrt{0.045})^{10}=0.38742/0.033543=11.55$, while $\xi(W_{10})\le10$ by the $\binom{10}1$-term basis expansion, the card's own (3). The minorant fails too: at $n=30$, $k=1$, $\cos^{-60}(\pi/8)/\sqrt{8\cdot29/30}=41.6>30$. `scripts/r31_08_dicke_extent_check.py` line 66 uses $p=\max(c,p_M)$, so the script does not test the sealed form.

Clause (3): $D^2_1=(|01\rangle+|10\rangle)/\sqrt2$ is a stabilizer state, so $\log_2\xi=0$ while $k_*\log_2(2n/k_*)=2$; no universal lower constant exists. The route's "$\xi\ge4/3$ for $2\le n\le5$" fails there. Repair for $(n,k)\ne(2,1)$: the route applies the $\phi_c$ bound on $n/6<k_*$, below $p_M$ where it is unproved; split at $p_Mn$ instead. If $k_*\le p_Mn$, then $r=n/k_*\ge4.73$ and the $|M\rangle$ bound gives $\log_2\xi\ge k_*(\log_2r-1.9)\ge0.1\,k_*\log_2(2r)$. If $k_*\ge p_Mn$, then $\log_2\xi\ge0.2284n-\frac12\log_2(2n)$ and $k_*\log_2(2n/k_*)\le n$. Finitely many small $n$ remain, with $\xi>1$ by S0315. The route's interval $[n/6,n/2]$, its "for all $n\ge6$" (negative at $n=6$) and its constant $1/5$ at $r=6$ are slips with no effect on $\Theta$.

Middle layer: the route proves only $F_S\gtrsim n^{-1/2}$, and S2440's upper bound exceeds 1 at $c=1/2$. Repair: for a flat of codimension $t$, $|A\cap\Lambda_k|\le2^{-t}\sum_{y\in A^\perp}|K_k(|y|)|$, and $|K_k(w)|\le\binom nk/(n-1)$ for $1\le w\le n-1$ (coefficients of $(1-z^2)^{n/2}$ and reciprocity; $n$ odd alike with $1/n$). If $2^t\le n-1$ the fidelity term is at most $9\cdot2^{-t-n}\binom nk$; otherwise at most $2^{n-t}/\binom nk$. Both are $O(n^{-1/2})$.

**S2442.** Checked against the PDF: $\log_2\xi\le12\sqrt{r\log_2(2r)}$ (Corollary 3.6), (6.1), (6.2), Corollary 6.2, Lemma 5.5, and that $\chi_\delta$ of Definition 2.14 equals S0040's. (1) needs only $\log_2\xi\ge c_1L$ off a finite set, repaired above; on that set $\chi\ge1$ and small $c_0$ suffice. The route's "$r=2$ for $n=2,k=1$" is false ($r=1$) and harmless. (2) uses the case-split bound on $F_S$, which stands, not the false min. Slips with no effect: at $k_*\le n/12$ the constant $\frac14$ fails at $r=12$ (use $\frac15$); the minimum of $\gamma$ on $[1/12,(1-\varepsilon)/2]$ is $\min(\gamma(1/12),\gamma((1-\varepsilon)/2))$; Corollary 6.2 needs $L_\delta\ge1$, otherwise $L$ is bounded and $\chi_\delta\ge1$ suffices. (3) checked line by line. Superlinearity at $k_*\ge\sqrt n$: $L$ increases in $k_*$ on $[1,n/2]$, and $L^2/\log L\approx\frac12n\log_2n$ at $k_*=\sqrt n$.

**S2443.** (1) checked: $k'=\lceil\tan^2(\pi/8)(n-k_*)\rceil\ge1$, $m\ge0$ because $k_*>\sin^2(\pi/8)n$, $n'-k'=n-k_*$, $n'=(4-2\sqrt2)(n-k_*)+O(1)$, $\gamma(\sin^2(\pi/8))=\log_2(4-2\sqrt2)$, product $0.26764$. S0314 iterates $m$ times inside its range. The bound on $F_S$ uses the case $c'<c^*$ of S2440, which stands. The step from $F_S$ to $\chi$ is Corollary 6.2: the route says so, the sealed text does not, and "purely from" S2440 and S0314 is false as provenance. "Without multiplicativity" is true, as Corollary 6.2 does not use it. For $k>n/2$ the literal output is $D^{n'}_k$, of relative weight about $\cos^2(\pi/8)$; the route's "(up to bit-flip)" and $k'=k_*-m$ were lost in sealing.

(2): the black-box cap is a correct remark, granted $F$ increasing. The closing "so proving S0045 or S0622 requires combining Sinha-Lovitz code clustering with target-specific flat geometry" has no proof. Route section 4.2 item 3 is heuristic, and the cap excludes only extent-only arguments, not other routes. I can neither prove nor refute it, hence Overclaimed.

**S2521.** The route's proof applies Lemma 2.1 with a fixed $\tau_0$, which fails (refuted S2520). Using S3814 with $q_0'$ in place of $q_0$: $|\tau'|=1$ on the cube and $\deg q_0'\le2$ are all the proof uses. Checked: $i^{-a}i^b=i^{a\oplus b}(-1)^{a(a\oplus b)}$ on all four inputs; $\deg\tilde q_j\le2$; every multilinear monomial of the Boolean $G$ with $f=G\circ z$ carries one $P_j$ per cluster times inner degree at most $\ell_1$ ($j=1$) or $\ell_j+3$ ($j\ge2$); $p:=G\circ z'$ equals $f$ wherever all $P_j=\mathbf 1_{A_j}$; $P_j\equiv0$ has error $2^{-\mathrm{codim}}\le\epsilon/(2C)$. Degree $Cs+3(C-1)+\sum\ell_j$ is $C(s+3)+\sum\ell_j-3$. $C=1$ checked, including $G(0)=0$.

**S2523.** Lemma 2.4 and Lemma A.1 cover the reduction: $F|s_*\rangle=|0^n\rangle$, $|u_y\rangle=F^\dagger|y\rangle$ up to phase, $2^t=|G_{Fs}\cap\mathcal Z_n|=|G_s\cap G_{s_*}|$. The sealed text does not say how $y$ labels the eigenstates; with an arbitrary bijection "affine flat" fails, so read $y$ as the eigenvalue vector of a generating set (the route's $F^\dagger|y\rangle$). $[G_a:G_a\cap G_c]\le[G_a:G_a\cap G_b][G_b:G_b\cap G_c]$ holds; the two indices of an edge agree as $|G_s|=2^n$; the "in particular" is S2522(2) with Lemma 3.2. The bound is on the union; no containing code is formed.

**S3124.** Legal instance for clause 2: $n=5$, $k=1$, $T_*=3$, $\mathbf 1_{\Lambda_1}=\mathbf 1_{\mathrm{Odd}}-\sum_{y\in\mathrm{Odd}\setminus\Lambda_1}\delta_y$, with $\mathrm{Odd}$ the odd-weight vectors of $\mathbb F_2^5$. Then $\dim\mathrm{Odd}=4>3$, so $H=T=\{\mathrm{Odd}\}$, the 11 point masses form $L$, $\Omega_T^\circ=\Lambda_1$, $\Omega_T^\circ\setminus\Lambda_1=\emptyset$, and $\{e_1,\dots,e_5\}$ is a 5-sunflower with $r=0$. Here $N_{\mathrm{ext}}=10$, so the conclusion $N_{\mathrm{ext}}\ge3$ holds, but the sealed middle term is $9\cdot4\cdot3/50=2.16$, which is not $\ge3$. Values at $p=5,\dots,9$: $2.16,\,2.5,\,2.76,\,2.95,\,3.11$. The route's own proof concludes through $\lceil10/4\rceil=3$ and "$>2.25$", so its theorem line misstates its proof.

Clause 2's core holds on both branches: $Y_3\cap\Lambda_k=\emptyset$ as $3k-2r>k$; each $y\in Y_3\subseteq A_T$ lies outside $\Omega_T^\circ$, so in a piece of $L\cup(H\setminus T)$, or of $L\cup(H_{\mathrm{deep}}\setminus T)$ on the deep branch; those pieces miss the petals, so S3952 applies. A shallow piece meeting $Y_3$ only raises $N_{\mathrm{ext}}$. Clause 1: Erdos-Rado induction checked; a matching is a core-0 sunflower, so S3955 applies; S4090(1) gives the $D_k$ term. Clause 3 is a substitution; $P_*$ and $\mu_0$ are undefined in the sealed text but occur only in the hypothesis.

**S3766.** $Z\subseteq A_T$ with no zero of $g_T^H$. On $C_T^H\setminus U_{\le T_*}$ only the pieces of $T$ meet a point, so $g_T^H=\mathbf 1_{\Lambda_k}$ (S2621(1)), which gives the first claim. If $x\in Z\setminus(\Lambda_k\cup U_{\le T_*})$ then $x\notin C_T^H$, so $x\in A_{l'}$ for some $l'\in H\setminus T$, and $T\subseteq H$ has $m$ distinct indices. Works when $T$ is not flat-closed ($C_T^H=\emptyset$) and when $Z=\emptyset$. The pointer's anchor `#thm-21` resolves, and route lines 136, 141, 151, 155 use exactly this step.

## Flags outside the batch

- Users of S2440(2)'s min at $c<1-1/\sqrt2$ and of S2441(2)'s second term at $c<p_M$ need checking; I did not trace them.
- S2443's Description is wrong: $\gamma(c)/(1-c)$ peaks at $c=\tan^2(\pi/8)=3-2\sqrt2$ with value $-\log_2(2\sqrt2-2)\approx0.2716$, not at $\sin^2(\pi/8)$ with 0.26764. The sealed $m$ is valid but not optimal.
- S2521's Description still cites refuted S2520 (not sealed).
- S3124's sealed clause 3 cites deprecated S3122(3); its successor is S3954. The route's $P_*$ is not defined in S3122 either.
- S3125 inherits S3124; it uses clause 1 in route 42, so the clause 2 failure should not reach it, but I did not check its card.
