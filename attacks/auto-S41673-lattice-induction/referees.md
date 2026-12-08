# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 01-referee-s47180

## Referee report on S47180 (smallest Gram eigenvalue of two-letter words)

Referee: independent agent, 2026-12-08. Proof checked: `README.md`, section 03 (Steps 0 to 2, Lemmas 1 and 2, Equality, Corollary).

Verdict: Correct with minor remarks

### Step-by-step check

**Statement versus proof.** The card's items 1 to 3 match the Theorem, Equality and Corollary of section 03; $g=\log_2\frac1{1-\sigma}$ and $p=1-\sigma=2^{-g}$. Item 1's two forms agree, since $\|\sum_ic_i\varphi_{F_i}\|^2=c^*Gc$ with $G_{ij}=\langle\varphi_{F_i},\varphi_{F_j}\rangle$.

**Step 0.** If $\langle a,b\rangle=\sigma e^{i\psi}$, then replacing $b$ by $e^{-i\psi}b$ multiplies $\varphi_F$ by $e^{-i\psi|F|}$, so $G\mapsto D^*GD$ with $D$ diagonal unitary. The spectrum is unchanged. Correct; it uses $\sigma>0$, which holds.

**Step 1, splitting identity.** $\|a\otimes\alpha+b\otimes\beta\|^2=\|\alpha\|^2+\|\beta\|^2+2\,\mathrm{Re}(\langle a,b\rangle\langle\alpha,\beta\rangle)=\|\alpha\|^2+\|\beta\|^2+2\sigma\,\mathrm{Re}\langle\alpha,\beta\rangle$, and $p(\|\alpha\|^2+\|\beta\|^2)+\sigma\|\alpha+\beta\|^2$ expands to the same, since $p+\sigma=1$. Correct.

**Step 1, recursion.** $\sum_Fc(F)\varphi_F=\alpha\otimes a+\beta\otimes b$ with $\alpha=\sum_{S\subseteq[n-1]}c_0(S)\varphi_S$, $\beta=\sum_Sc_1(S)\varphi_S$ on $n-1$ factors, qubit $n$ last. The identity is written with the split factor first; the swap of tensor factors is unitary, so norms are unchanged (Remark 1). Then $\|\alpha\|^2=Q_{n-1}(c_0)$, $\|\beta\|^2=Q_{n-1}(c_1)$ and $\|\alpha+\beta\|^2=Q_{n-1}(c_0+c_1)$. The recursion is correct.

**Step 2, families.** Every $F\in\mathcal F$ either avoids $n$ (giving $F\in A$) or contains it (giving $F\setminus n\in B$), so $u+v=R$ by distinctness. $c_0$ is supported in $A$, $c_1$ in $B$, $c_0+c_1$ in $A\cup B$, with $w=|A\cup B|\le u+v=R$ and $w\ge\max(u,v)\ge1$ when $u,v>0$. Correct.

**Step 2, induction hypothesis.** The induction is on $n$, for all families at once, so the hypothesis applies at $n-1$ to $A$, $B$, $A\cup B$ of sizes $u,v,w\ge1$. Base $n=0$: $2^{[0]}=\{\emptyset\}$, $Q_0(c)=|c(\emptyset)|^2=h(1)|c|^2$. Degenerate case $v=0$: $c_1=0$, so $Q_n(c)=(p+\sigma)Q_{n-1}(c_0)=Q_{n-1}(c_0)\ge h(u)\|c\|^2=h(R)\|c\|^2$ since $u=R$ (monotonicity of $h$ is not even needed). Same for $u=0$. Correct. The case $R=0$ (that is, $c=0$) is trivial but $h(0)$ is undefined (Remark 2).

**Step 2, pointwise reduction.** $\|c\|^2=\|c_0\|^2+\|c_1\|^2$ and each of the three norms is a sum over $S\subseteq[n-1]$. For complex $x,y$: $(\bar x,\bar y)M(x,y)^T=p h(u)|x|^2+p h(v)|y|^2+\sigma h(w)(|x|^2+|y|^2+2\mathrm{Re}\,\bar xy)-h(R)(|x|^2+|y|^2)$, which is exactly the contribution of $S$ minus $h(R)(|x|^2+|y|^2)$. A real symmetric PSD matrix gives a nonnegative Hermitian form. For $S\in A\setminus B$ ($y=0$) only $M_{11}\ge0$ is used, which PSD gives; same for $B\setminus A$; $S\notin A\cup B$ contributes $0$. Correct.

**Lemma 1.** $p\,h(u)=2^{-g}u^{-g}=h(2u)$. Convexity of $h$ on $(0,\infty)$ (any $g>0$) gives $h(2u)+h(2v)\ge2h(u+v)=2h(R)$, so $A'+B'\ge0$. $\det M=(A'+T)(B'+T)-T^2=A'B'+T(A'+B')$ is nondecreasing in $T$, as are both diagonal entries; for $2\times2$ real symmetric matrices, PSD iff both diagonals and the determinant are $\ge0$, so PSD at $T_0$ gives PSD for all $T\ge T_0$. $T=\sigma h(w)\ge\sigma h(R)=T_0$ because $w\le R$ and $h$ decreases. With $T=T_0$ every entry of $M$ is homogeneous of degree $-g$ in $(u,v,R)$, so $M(\lambda u,\lambda v)=\lambda^{-g}M(u,v)$ and scaling to $R=1$ is legitimate. Then $A'+T_0=p t^{-g}-1+\sigma=p(t^{-g}-1)\ge0$, and $\det M=p^2(t^{-g}-1)((1-t)^{-g}-1)-\sigma^2\ge p^2(2^g-1)^2-\sigma^2=(1-p)^2-\sigma^2=0$, using $p2^g=1$ and $1-p=\sigma$. Correct.

**Lemma 2.** $\frac d{dt}\ln(t^{-g}-1)=\frac{-gt^{-g-1}}{t^{-g}-1}=\frac{-g}{t-t^{g+1}}$, and the reflected term gives $+g/m(1-t)$. So $\Phi'(t)=g\frac{m(t)-m(1-t)}{m(t)m(1-t)}$, and $\Phi'\le0$ iff $D(t)=m(1-t)-m(t)\ge0$. $D(t)=1-2t-(1-t)^{g+1}+t^{g+1}$; $D(0)=0$, $D(\frac12)=0$; $D'(t)=-2+(g+1)((1-t)^g+t^g)$; $D''(t)=g(g+1)(t^{g-1}-(1-t)^{g-1})$. On $[0,\frac12]$, $t\le1-t$ and $g-1\ge0$ give $D''\le0$. $D$ is continuous on $[0,\frac12]$ and concave, so $D\ge0$. Hence $\Phi$ is nonincreasing on $(0,\frac12]$, nondecreasing on $[\frac12,1)$ by symmetry, with minimum $2\ln(2^g-1)$ (finite since $2^g-1\ge1$). Correct. The hypothesis $g\ge1$ is used exactly here, in the sign of $D''$.

**Equality.** For $\{F_i\}=2^K$ the factors outside $K$ are all $a$ and contribute $1$; ordering words by their indicator on $K$, $G=\big(\begin{smallmatrix}1&\langle a,b\rangle\\\langle b,a\rangle&1\end{smallmatrix}\big)^{\otimes k}$. Each factor has eigenvalues $1\pm\sigma$ (with or without Step 0), so $\lambda_{\min}=(1-\sigma)^k=p^k=2^{-gk}=R^{-g}$. Correct.

**Corollary (item 3).** $a=|{+}\rangle$, $b=|0\rangle$: $\sigma=2^{-1/2}\in[\frac12,1)$, $p=1-2^{-1/2}$, $1/p=\sqrt2/(\sqrt2-1)=2+\sqrt2$, so $g_0=\log_2(2+\sqrt2)\approx1.7716$. $|\langle{+}|T\rangle|^2=\frac{|1+e^{i\pi/4}|^2}4=\frac{1+\cos(\pi/4)}2=\cos^2(\pi/8)=F$ and $|\langle0|T\rangle|^2=\frac12$; $F\theta=\frac{2+\sqrt2}4(2-\sqrt2)=\frac12$. So $|\langle\psi_F,T^{\otimes n}\rangle|^2=F^{n-|F|}2^{-|F|}=F^n\theta^{|F|}$. Item 1 gives $\lambda_{\min}(G)>0$, so the words are independent and $G$ is invertible; with $t_i=\langle\psi_{F_i},T^{\otimes n}\rangle$, $P_WT^{\otimes n}=\sum_jc_j\psi_{F_j}$ with $Gc=t$ and $\|P_WT^{\otimes n}\|^2=c^*t=t^*G^{-1}t\le\|t\|^2/\lambda_{\min}\le R^{g_0}F^n\sum_i\theta^{|F_i|}\le F^nR^{1+g_0}$ since $\theta<1$. $1+g_0=\log_2(4+2\sqrt2)\approx2.771$. Correct.

**Is $\sigma\in[\frac12,1)$ needed and used correctly?** $\sigma<1$ makes $g$ finite (and the words with distinct $F$ independent). $\sigma\ge\frac12$ is equivalent to $g\ge1$ and is used only in Lemma 2; convexity, homogeneity and the diagonal entries hold for every $g>0$. Lemma 2 is false for $0<g<1$: then $D\le0$, and as $t\to0$ the product is about $g\,t^{1-g}\to0$. So the restriction is needed by this proof. Whether item 1 itself fails for $\sigma<\frac12$ is not claimed and not checked here.

### Small cases by hand

Take $\sigma=2^{-1/2}$ (so $R^{-g_0}$ is the bound) unless said otherwise.

- **$R=2$, one differing coordinate**, $\{\emptyset,\{1\}\}$: $G=\big(\begin{smallmatrix}1&\sigma\\\sigma&1\end{smallmatrix}\big)$, $\lambda_{\min}=1-\sigma=p=2^{-g}=R^{-g}$, equality for every $\sigma$ (a 1-cube). With $d$ differing coordinates, $\lambda_{\min}=1-\sigma^d>1-\sigma$.
- **$R=3$, $\{\emptyset,\{1\},\{2\}\}$**: $G=\Big(\begin{smallmatrix}1&\sigma&\sigma\\\sigma&1&\sigma^2\\\sigma&\sigma^2&1\end{smallmatrix}\Big)$. On $(0,1,-1)$ the eigenvalue is $1-\sigma^2$. On the symmetric part, basis $e_0,(e_1+e_2)/\sqrt2$, the block is $\big(\begin{smallmatrix}1&\sqrt2\sigma\\\sqrt2\sigma&1+\sigma^2\end{smallmatrix}\big)$ with trace $2+\sigma^2$ and determinant $1-\sigma^2$, so $\lambda_\pm=\frac12\big(2+\sigma^2\pm\sigma\sqrt{\sigma^2+8}\big)$. At $\sigma^2=\frac12$: $\lambda_{\min}=\frac12(2.5-\sqrt{4.25})\approx0.21922$, against $3^{-g_0}=e^{-1.7716\cdot1.0986}\approx0.14280$. Holds, with exponent $\ln(1/0.21922)/\ln3\approx1.382<g_0$. At $\sigma=\frac12$ ($g=1$): $\lambda_{\min}=\frac12(2.25-\frac12\sqrt{8.25})\approx0.4069\ge\frac13$. The chain $\{\emptyset,\{1\},\{1,2\}\}$ has the same distance pattern and the same spectrum.
- **Full 2-cube** $\{\emptyset,\{1\},\{2\},\{1,2\}\}$: $G=\big(\begin{smallmatrix}1&\sigma\\\sigma&1\end{smallmatrix}\big)^{\otimes2}$, eigenvalues $(1\pm\sigma)(1\pm\sigma)$, $\lambda_{\min}=(1-2^{-1/2})^2\approx0.085786$; $4^{-g_0}=(2+\sqrt2)^{-2}=(1-2^{-1/2})^2$ exactly. Equality, as item 2 says.
- **Lemma 2 spot check** at $g=g_0$, $t=\frac14$: $(4^{g_0}-1)((4/3)^{g_0}-1)\approx10.657\cdot0.6647\approx7.08\ge(2^{g_0}-1)^2=(1+\sqrt2)^2\approx5.83$. At $g=1$ the two sides are identically $1$ ($D\equiv0$), consistent with the proof.
- **Induction trace for $R=3$**: split at qubit 2: $A=\{\emptyset,\{1\}\}$, $B=\{\emptyset\}$, $u=2$, $v=1$, $w=2\le3$; Lemma 1 applies with $t=\frac23$.

### Remarks

None of these affects the conclusion.

1. **Step 1, tensor order.** The identity is stated for $a\otimes\alpha+b\otimes\beta$ (split factor first), while the split is at qubit $n$ (last factor), so the vector is $\alpha\otimes a+\beta\otimes b$. Repair: write the identity as $\|\alpha\otimes a+\beta\otimes b\|^2$, or say that permuting tensor factors is unitary.
2. **Step 2, the claim's range.** $h(0)$ is undefined, so the claim should say $R\ge1$, with $c=0$ (the empty family) trivial. The case $u=0$ or $v=0$ is right; there $u=R$ or $v=R$, so the appeal to "$h$ decreases" is not needed.
3. **Lemma 1, homogeneity.** The scaling to $R=1$ is valid only after $T=T_0=\sigma h(R)$ is fixed, because then every entry of $M$ is homogeneous of degree $-g$ in $(u,v,R)$. The text gets the order right; a half-sentence saying so would help. Also say that PSD of a real $2\times2$ symmetric matrix is equivalent to diagonals $\ge0$ and $\det\ge0$, which is the criterion the monotonicity argument uses.
4. **Lemma 2, endpoints.** $D$ is $C^2$ on $(0,\frac12]$ and continuous on $[0,\frac12]$; concavity on the closed interval follows. At $g=1$, $D\equiv0$ and Lemma 2 is an identity. Optional to state.
5. **Hypothesis $\sigma\ge\frac12$.** It is used exactly once, as $g\ge1$ in the sign of $D''$ in Lemma 2, and Lemma 2 is false for $g<1$ (the product tends to $0$ as $t\to0$). Suggest one sentence in the proof saying where the hypothesis enters, and that the case $\sigma<\frac12$ is not covered by this method.
6. **Item 2.** Equality also holds for translated subcubes $\{L\cup S:S\subseteq K\}$ with $L\cap K=\emptyset$ (same Gram matrix up to the phase of Step 0). The card states only $L=\emptyset$, which is correct as stated; the Evidence line "attained only on subcubes" should be read with translates included.
7. **Corollary.** It needs $G$ invertible for $t^*G^{-1}t$; item 1 supplies $\lambda_{\min}>0$, which uses that the $F_i$ are distinct. Worth one clause.
