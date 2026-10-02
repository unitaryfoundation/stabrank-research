# 50 -- Referee report on 47-hyperplanes.md

Status: DONE (2026-09-28). No Wrong, no Gap. Everything Correct; wording fixes in Thm 4.2 ("no factor N" is a trade; BCH version recommended), Cor 5.1 / Hand-back item 4 ("exponentially small" overclaimed), 47.1(1) status bullet, a ceiling fix. See Hand-back.

Method: every computation below was redone by hand from the definitions; cited lemmas from 37/39/43 are checked where 47 uses them.

## 1. Section 2 (priority 1)

### Prop 2.1 ($2m$ full-support $\Z_4$ phases, $\lambda_{\min}=2^{-m}$): **Correct.**
Re-derivation.
- $\psi_j(x)=(-i)^{x_1+\dots+x_{j-1}}i^{x_j}$ is a product of single-qubit $\Z_4$ phases, hence a full-support stabilizer (product) state after normalisation; $\lVert\varphi_j\rVert^2=2^{-2m}2^{2m}=1$.
- For $i<j$: coordinates $s<i$ give $\lvert(-i)^{x_s}\rvert^2=1$; coordinate $i$ gives $\overline{i^{x_i}}(-i)^{x_i}=(-i)^{2x_i}=(-1)^{x_i}$, which averages to $0$. So each chain is orthonormal.
- Cross block: $\langle\varphi_i,\varphi'_j\rangle=\overline{\mathbb E_x\psi_i}\,\mathbb E_y\psi'_j$, with $\lvert\mathbb E_x\psi_i\rvert=\prod_{s\le i}2^{-1/2}=2^{-i/2}$. Rank one. (Written as $ab^\ast$ it is really $\bar a b^{T}$; immaterial.)
- $\lVert a\rVert^2=\lVert b\rVert^2=\sum_{j=1}^m2^{-j}=1-2^{-m}$, spectrum $\{1\pm\lVert a\rVert\lVert b\rVert\}\cup\{1\}$, so $\lambda_{\min}=2^{-m}$ exactly and $\lambda_{\max}=2-2^{-m}$. No exact dependences.
- Mechanism paragraph also checked: with $K=HS$ (apply $S$ first), $K\ket0=\ket+$, $K\ket+\propto(1,-i)$, $K\ket-\propto(1,i)$, so $K^{\otimes m}(\ket+^{\otimes(j-1)}\ket-\ket0^{\otimes(m-j)})\propto\psi_j$. Correct.

### Cor 2.2 (hyperplane version, $\lambda_{\min}=2^{-(n-1)/2}$ with $M=2(n-1)$): **Correct.**
- $\langle\tau_{i,b},\tau_{j,b'}\rangle=\delta_{bb'}\cdot2\cdot\tfrac12\langle\varphi_i,\varphi_j\rangle$, so the Gram is $G\otimes I_2$. Supports are the two hyperplanes $\{z=0\},\{z=1\}$.
- *Distinct-normals variant:* the coefficient vector $(c_j/\sqrt2,c_j/\sqrt2)_j$ reproduces $\sum_jc_j\varphi_j$ with the same $\ell^2$ norm, so the Rayleigh quotient is unchanged and $\lambda_{\min}\le2^{-m}$. Correct (here $n=2m$, not $2m+1$; harmless).
- Remark (wording): the plain Cor 2.2 family uses only ONE normal ($z$); the family is "hyperplane" in the weakest sense. The distinct-normals variant is what really answers 43 Q 2.5 for "generic" arrangements, and it is fine.

### "Refutes 43 Q 2.5 ($\lambda_{\min}$ form) and 43 guess (iv)": **Correct.** 
The Gram is Clifford-invariant and support dimension is not; the family has constant dimension and $\lambda_{\min}=2^{-(n-1)/2}$ with $O(n)$ states and no exact dependence. The refutation is of the literal presented-Gram statement; 47 itself correctly says the $\kappa$ form is the one that matters.

### "Proves route 11's Conjecture": **Correct (as a statement about 11 Lemma 1.4's $f$).**
What is proved: $\mu=2m$ linearly independent Clifford phases on the common flat $\F_2^{\mu}$ with $\lambda_{\min}=2^{-\mu/2}$ exactly; hence any lower bound $f(s)$ in 11 Lemma 1.4 / Cor 1.5 (refereed as $2^{-s^{O(s)}}$ by 13) satisfies $f(s)\le2^{-s/2}$ for even $s$ (for odd $s$, add one more independent state to the $m=\lfloor s/2\rfloor$ construction; by Cauchy interlacing $\lambda_{\min}$ can only drop, so $f(s)\le2^{-\lfloor s/2\rfloor}$). This is consistent with the REPORT's record of 11's Conj (exponential decay in $\mu$ on one flat, also noted by referee 13 via the plane chain). I did not open 11's file (name unknown under the Read-only rule); if 11's Conj asserted a specific rate other than $2^{-\Theta(\mu)}$, "proves" should read "proves at rate $2^{-\mu/2}$".

### Prop 2.3 (re-basing, $\kappa\le12(2m+1)N^22^{-(n-1)}$): **Correct.**
- Span: with $u=K\ket+\propto(1,-i)/\sqrt2$, $v\propto(1,i)/\sqrt2$, one has $v=-iu+(1+i)\ket+$, hence $\psi_j=-i\,\gamma_j+(1+i)\gamma_{j-1}$ (up to the global phase convention), so $\varphi_j\in\mathrm{span}(\gamma_j,\gamma_{j-1})\otimes\ket+$. Same for $\varphi'_j$. Checked.
- Gram of the $2m+1$ vectors: $\langle\gamma_i,\gamma_j\rangle=\langle u\vert+\rangle^{\pm(i-j)}$ with $\lvert\langle+\vert u\rangle\rvert=2^{-1/2}$, and the cross entries $\langle\gamma_i\otimes+,+\otimes\gamma'_j\rangle=\langle\gamma_i\vert+\rangle\langle+\vert\gamma'_j\rangle$ have modulus $2^{-(i+j)/2}$. The entries are multiplicative along the path $\gamma_m,\dots,\gamma_1,+,\gamma'_1,\dots,\gamma'_m$ (each entry is the product of consecutive step overlaps), so a diagonal unitary conjugation makes it the real KMS$(2^{-1/2})$ matrix, $\lambda_{\min}>(1-r)/(1+r)=0.17157$. Checked.
- Tensoring with $\ket0_z,\ket1_z$ gives Gram (KMS)$\otimes I_2$; each state is uniform-modulus on a hyperplane, charge $c^2\le\lvert H\cap\Lambda\rvert^22^{-(n-1)}\le N^22^{-(n-1)}$. The bound $\kappa\le\sum_jc_j^2/\lambda_{\min}$ (Cauchy--Schwarz plus $\lVert a\rVert^2\le\lVert f\rVert^2/\lambda_{\min}$, which is what 37 Prop 2.3 is) gives $2(2m+1)N^22^{-(n-1)}/0.1716\le11.66(2m+1)N^22^{-(n-1)}$. Correct (37 Prop 2.3 re-read: $\kappa_U(W)\le\sum_ic_i^2/\lambda_{\min}(G)$ for any independent $B'$ with $W\subseteq\mathrm{span}B'$).

## 2. Section 3 (priority 2)

### Lemma 3.0 (extension): **Correct.**
- $\omega\circ\pi$ for an affine retraction $\pi$: affine coordinates of $A$ are $\F_2$-affine functions of $x$; $i^{a(u\oplus v)}=i^{au}i^{av}(-1)^{auv}$ (iterated, with $(-1)^{a\cdot}$ bilinear in the bits) and $q\circ\pi$ is quadratic, so $\tilde\omega$ is a Clifford phase. Standard.
- $\mathbf 1_A=2^{-c}\sum_S(-1)^{\sum_{t\in S}(\ell_t+b_t)}$; the prefactor is $2^{-(n-c)/2}2^{-c}2^{n/2}=2^{-c/2}$, and the $2^c$ states $\phi_S$ are orthonormal (distinct characters, $\ell_t$ independent), so the norm checks: $2^{-c}\cdot2^c=1$.
- Multiplying by a $\pm1$ character leaves $\beta$ unchanged (39 §0: $\beta_{\omega\omega'}=\beta_\omega+\beta_{\omega'}$ and $\beta_\chi=0$). Correct.

### Prop 3.1 ($\mathcal K^{\rm full}(\lfloor M/2\rfloor)\le\mathcal K^{\rm hyp}(M)\le\mathcal K^{\rm full}(2M)$): **Correct.**
- Right: Lemma 3.0 at $c=1$ plus monotonicity of $\kappa$ under enlarging the subspace.
- Left: $2^{-n/2}\omega=\tfrac1{\sqrt2}(2^{-(n-1)/2}\omega\mathbf 1_H+2^{-(n-1)/2}\omega\mathbf 1_{H^c})$; this uses $2\lfloor M/2\rfloor\le M$ hyperplane states, then pad. Both sides need $\mathcal K$ defined as a sup over families of **at most** $M$ states (or padding by repeats); implicit, harmless.
- The $\kappa_U$ and $c_V(x)$ versions: both are sup-type quantities monotone in the subspace. Correct.

### Prop 3.2 (bounded codimension, $p\le M2^c$ with repeated forms): **Correct** (Lemma 3.0).

### "Reading" bullets: **Correct as remarks**, one caution.
- "Normals become free characters, only the forms matter" is true for the *form data* of the certificates (39 Lemma 3.1, Cors 3.2--3.4). It is not free in the *count*: $\Gamma_p$ is indexed by $p=M2^c$, so at $c=C\log_2n$ the characters cost $n^C$ (exactly the $-C$ in Thm 5.2.2). 47 accounts for this correctly in Thm 5.2; the bullet should say "free up to the factor $2^c$ in the count", as 39 Cor 3.4 does.

## 3. Section 4 (priority 3)

### Lemma 4.1 (avoiding subspace): **Correct.** $\Pr[v\in K]=(2^{n-r}-1)/(2^n-1)<2^{-r}$ for $v\ne0$; first moment. (Needs $r\le n$.)
- BCH remark: **Correct.** $(\Lambda_k+\Lambda_k)\setminus\{0\}$ = nonzero even words of weight $\le2k$; a (shortened) primitive BCH code of designed distance $2k+1$ and length $n\le2^s-1$, $s=\lceil\log_2(n+1)\rceil$, has codimension $\le ks$ and meets no such word.

### Thm 4.2 (coset lemma): **Correct.** Every step re-derived.
- $f\in V\Rightarrow\mathbf 1_{x+K}f\in V\vert_{x+K}$, which is spanned by $\le p$ Clifford phases on an $h$-flat, so $\lvert f(x)\rvert^2\le\Gamma_p(h)\lVert\mathbf 1_{x+K}f\rVert^2$ (definition of $c$ plus 39 Lemma 1.2; if $f\vert_{x+K}=0$ then $f(x)=0$).
- Cosets $x+K$, $x\in S$, are distinct because $x+y\in K\cap(S+S)=\{0\}$; distinct cosets are disjoint. Summation gives $\lVert\mathbf 1_Sf\rVert^2\le\Gamma_p(h)\lVert f\rVert^2$.
- Cauchy--Schwarz, $\kappa_\emptyset\le N\Gamma_p(h)$, then 37 Prop 1.1. Admissibility: $\lvert(\Lambda+\Lambda)\setminus0\rvert\le N(N-1)/2<2N^2\le2^{\lceil2\log_2N\rceil+1}$. (Needs $h_0\ge1$, i.e. $n$ large.)

### The claim "no factor $N$": **Correct as a statement, but the wording oversells it (fix).**
The coset lemma *trades* the factor $N$ for $r=\lceil2\log_2N\rceil+1$ dimensions; it does not remove it for free. The trivial pointwise bound is
$$\max_\sigma\mathrm{cap}=\kappa_\emptyset/N\le\lVert\mathbf 1_\Lambda f\rVert^2/\lVert f\rVert^2\le N\,\Gamma_p(n).$$
Thm 4.2 gives $\Gamma_p(n-r)$ instead. Which is better depends on the decay of $\Gamma_p$:
- In the regime the program actually has (only a **constant** or slowly decaying bound, e.g. $\Gamma_p(h)\le\tfrac122^{-h/p^\epsilon}$ under 47.1), losing $r=O(k\log n)$ dimensions costs a factor $2^{O(k\log n)/p^\epsilon}=1+o(1)$ while the trivial bound would need $\Gamma<1/N$. Here the coset lemma is a genuine and decisive gain. This is the use made in Cor 4.3 and Thm 5.2, so nothing downstream is affected.
- In the fast-decay regime (04 Conj 3.2 at face value, $\Gamma_p(h)\le Cp^22^{-h}$), Lemma 4.1's $r\approx2\log_2N$ makes Thm 4.2 WORSE than the trivial bound by a factor $\approx2N$.
- **Recommended fix (Proved here):** in Thm 4.2 with $S=\Lambda$ use the BCH subspace instead of Lemma 4.1: $h_0^{\rm BCH}=n-k\lceil\log_2(n+1)\rceil$. Since $2^{k\lceil\log_2(n+1)\rceil}\le(2(n+1))^k\le C_kN$, the coset bound is then never worse than the trivial bound by more than $O_k(1)$ under power-type decay, and it is strictly better (by up to $N^{1-o(1)}$) under slow decay. Thm 4.4 still needs Lemma 4.1 (the set $(\Lambda\setminus U)+U$ is not low-weight).
- Suggested wording: "no factor $N$, at the price of $O(k\log n)$ dimensions".

### Comparison with 04 Lemma 4.1 inside a $d$-flat: **Correct after a ceiling fix; "a factor $D(d)$ better" is the same trade.**
- Integer $r$ needs $2^r>\lvert S\rvert^2/2$, e.g. $r=\lceil2\log_2D(d)\rceil$; the displayed dimension $d-2\log_2D(d)-1$ should read $d-\lceil2\log_2D(d)\rceil$ (or any smaller integer, since $\Gamma$ is non-increasing). The proof is as stated: $N\mathrm{cap}=\kappa\le\lvert S\rvert\,\lVert\mathbf 1_Sf\rVert^2/\lVert f\rVert^2\le D(d)\Gamma_p(d-r)$.
- It is "a factor $D(d)$ better" than $\gamma D(d)^2$ only at the cost of evaluating $\Gamma$ at $d-r$ instead of $d$; same caveat as above.

### Cor 4.3: **Correct** (Prop 3.2 + Thm 4.2).

### Thm 4.4 (mixed version): **Correct.**
- $\lvert B\rvert\le\binom N2+N\lvert U\rvert\le N^2/2+NM2^T<2^r$ for $r=T+\lceil\log_2(N^2M)\rceil+2$ (indeed $2^r\ge4\cdot2^TN^2M$). Checked.
- Coset avoidance: $x+k\in U$ with $k\in K$ gives $k=x+(x+k)\in(\Lambda\setminus U)+U$, and $k\ne0$ since $x\notin U$. Checked. Disjointness as in Thm 4.2.
- For $f\in V_{\rm hi}$ (span of near-full pieces, inside the span of $\le M2^c$ full-support phases by Prop 3.2), $\lVert\mathbf 1_{\Lambda\setminus U}f\rVert^2\le\Gamma\lVert\mathbf 1_{U^c}f\rVert^2$; hence for $g=\mathbf 1_{U^c}f$, $\lVert g\rVert^2_{1,\Lambda\setminus U}\le N\Gamma\lVert g\rVert^2$. Checked.
- 37 Thm 1.3 re-read: it needs exactly $U\supseteq$ low supports and $V_{\rm hi}$ = pieces of dimension $>T$; near-full pieces have dimension $n-c>T$. $\lvert\Lambda\cap U\rvert\le MD(T)$ by 04 Lemma 2.1 (refereed). Correct.
- Hand-back item 3's "$h_1=n-T-O(\log(NM))$" matches.

### Remarks after Thm 4.4: **Correct.** Constant $\Gamma<1-\delta^2$ indeed suffices in Cor 4.3; in Thm 4.4 one needs $(\sqrt{MD(T)/N}+\sqrt\Gamma)^2<1-\delta^2$, i.e. $\Gamma$ a small enough constant once $MD(T)/N$ is bounded away from $1-\delta^2$.

## 4. Section 5 (priority 4)

### Cor 5.1 (unconditional classes): **Correct (inequalities); two overclaims in the readings / Hand-back item 4.**
- (a) Warning: joint fibre of the $p-1$ ratios $\bar\omega_1\omega_j$ on the $h_0$-flat has $\ge2^{h_0-3(p-1)}$ points (40 Lemma 3.1, refereed), and the uniform quadrature rule on it gives $c\le2^{3(p-1)-h_0}$. Correct.
- (b) Rank ball: on $x+K$ apply 39 Lemma 3.1 with $\Phi\vert_K$; restriction does not raise rank; $p=M2^c$ terms. $M2^{c+\rho-h_0}$. Correct. The extension $\tilde\omega_j$ is non-canonical, but any choice gives a valid bound, so "choose the retraction per piece" is legitimate.
- (c) Form span: 39 Cor 3.3 on $x+K$; the difference span restricted to $K$ has dimension $\le t$. Correct.
- **Overclaim 1 (Hand-back item 4, "exponentially small").** At the stated thresholds the bounds are only *constants*, not exponentially small:
  - (b) at $\rho=n-c-3\log_2N-O(1)$ gives $M2^{c+\rho-h_0}=M2^{-\log_2N-O(1)}$, which is $<1-\delta^2$ (for $M\lesssim N$) but not exponentially small; it is exponentially small only for $\rho\le(1-\epsilon)n$.
  - (c) at $t\approx n/(k\log_2n)$ gives $2^{-h_0/(t+1)}\approx n^{-k}$ times $M2^c$: polynomially small at best; $2^{-n^{\epsilon}}$ for $t\le n^{1-\epsilon}$.
  - Fix: "have worst-phase capture $<1-\delta^2$ (so they are not $\delta$-approximants), exponentially small when $\rho\le(1-\epsilon)n$ or $t=O(1)$".
- **Overclaim 2 ("for any $M\le\mathrm{poly}(n)$").** The thresholds silently use $M\le N$. For general $M$ replace $3\log_2N$ by $2\log_2N+\log_2M+\log_2\frac1{1-\delta^2}+O(1)$ in (b), and $c+\log_2N+1$ by $c+\log_2M+\log_2\frac1{1-\delta^2}+1$ in (c). Harmless at the program's $M\le n^{2+\epsilon}\le N$ ($k\ge3$), but "any $M\le\mathrm{poly}(n)$" needs the $\log_2M$.
- Examples in the readings: re-checked for the double ladder. $\beta_{\varphi_j}$ is diagonal with ones at $x_1..x_j$, so with $\Phi=0$ all ranks are $\le m=(n-1)/2$; (b) gives $\lesssim nN^22^{-n/2}$. Correct. Its form span is $2m-1$, so (c) does not apply; the text says "(b) or (c)", fine.

### Conj 47.1($\epsilon$) and its "Status (Proved relations)": **Correct except one bullet (fix).**
- Monotonicity in $\epsilon$: yes ($\Gamma_p$ non-increasing in $h$, 39 Lemma 2.2).
- **"47.1(1) is true" is not proved as stated.** Warning gives $\Gamma_p(h)\le2^{3(p-1)-h}$, which is $\le1/8$ only for $h\ge3p$; at $h=\lceil p\rceil=p$ it gives $2^{2p-3}$. What is proved is 47.1($\epsilon$) for every $\epsilon>1$ (then $p^\epsilon\ge3p$ for large $p$), or 47.1(1) with $\lceil3p^\epsilon\rceil$. The parenthesis "up to the constant in front of $p$" concedes this; the bullet should say so. Nothing downstream uses $\epsilon\ge1/2$.
- 39 Conj 2.5 $\Rightarrow$ 47.1($\epsilon$) for all $\epsilon>0$: yes ($p^\epsilon\ge C\log^C(p+1)$ eventually). 04 Conj 3.2 $\Rightarrow$ 47.1: yes.
- Gadget: $\Gamma_p(2\log_2p)=1$, so the base cannot drop below $2\log_2p$. Correct.
- Upgrade via 39 Thm 2.3(1): **Correct, and this answers 47's question to route 39.** Thm 2.3(1) is a statement for one fixed $N$ and any $h_0\ge3$ (the induction only uses Lemma 2.2 at the same $N$), so $h_0=\lceil p^\epsilon\rceil$ depending on $p$ is fine once $p_0^\epsilon\ge3$.

### Thm 5.2 (conditional classes): **Correct (conditional on 47.1($\epsilon$)), with loose $o(1)$ bookkeeping.**
- Item 1 re-derived: $p^\epsilon\le n/(3L_\delta)$, $h_0\ge n/2$, so $h_0/\lceil p^\epsilon\rceil\ge L_\delta$ for large $n$, and $\Gamma_p(h_0)\le\tfrac122^{-L_\delta}=\tfrac14(1-\delta^2)<1-\delta^2$. Small $p<p_0$: Warning gives $2^{3p_0-h_0}\to0$. So $M\ge(n/(3L_\delta))^{1/\epsilon}2^{-c}$, which is $\Omega_\delta(n^{1/\epsilon})$ at $c=1$ (even better than the stated $n^{1/\epsilon-o(1)}$). Correct.
- Item 2 re-derived: with $c=C\log_2n$, $p\le Mn^C$. The step "$\Gamma_p(h_1)\to0$" needs $h_1/\lceil p^\epsilon\rceil\to\infty$, i.e. $p^\epsilon=o(n)$; so the first term of the min should be read as $n^{1/\epsilon-C}/\omega(1)$ (e.g. divided by $\log n$), which the "$(1-o(1))$" in the exponent does cover. Then Thm 4.4 gives $\sqrt{MD(T)/N}\ge\sqrt{1-\delta^2}-o(1)$, and $N/D(T)=(1+o(1))(n/T)^k=n^{2+k\eta}(1+o(1))$. $h_1=n-T-O(\log n)\ge n/2$ uses $M\le\mathrm{poly}(n)$, fine inside the min. Correct.
- Superquadratic iff $1/\epsilon>2+C$: yes.
- Readings: the "Under 39 Conj 2.5, codimension up to $n^{\eta'}$" and "Under 04 Conj 3.2, codimension up to $(n-T)/2-O(k\log n)$" are correct as consequences (the second needs $p^22^{-h_1}\to0$, i.e. $2c+2\log_2M<n-T-O(\log n)$). The "strictly extends route 04's class" claim is correct (conditionally).

### Prop 5.3 (rank-certificate barrier): **Correct.** First-moment count re-derived.
- Pigeonhole: if at most $p/2$ indices had $\mathrm{cork}_j\ge s$, the other $\ge p/2$ terms are each $\ge2^{1-s}\ge1/(2p)$, so the sum is $\ge1/4>1/8$. (Take $s=\lfloor\log_2(4p)\rfloor$ so that $s$ is an integer; all later estimates only use $s\ge\log_2p$.)
- Corank count: with $a=\kappa-s$, the exponent is $sa+a(a+1)/2-(a+s)(a+s+1)/2=-s(s+1)/2$, and the Gaussian binomial is $\le\prod_{i\ge1}(1-2^{-i})^{-1}2^{s(\kappa-s)}<3.47\cdot2^{s(\kappa-s)}$. So $\Pr[\mathrm{cork}\ge s]\le4\cdot2^{-s(s+1)/2}$. Correct.
- Independence and uniformity: restriction $\mathrm{Sym}(\F_2^h)\to\mathrm{Sym}(K)$ is a surjective linear map, so it pushes the uniform law to the uniform law, and subtracting the fixed $\Phi\vert_K$ preserves it; the $p$ forms are independent. Every symmetric $\F_2$-matrix is the form of some Clifford phase (diagonal from $i^{y_s}$, off-diagonal from $(-1)^{y_sy_t}$), so "uniformly random forms" is a legitimate family. Correct.
- Tail: $\le2^p(4\cdot2^{-s(s+1)/2})^{p/2}\le2^{2p-ps^2/4}$. Correct.
- Pairs: $\#K\le4\cdot2^{\kappa(h-\kappa)}$, $\#\Phi\vert_K=2^{\kappa(\kappa+1)/2}$; $\kappa h-\kappa^2/2\le h^2/2$ iff $(h-\kappa)^2\ge0$. The base point $x$ adds another factor $2^h$ if one wants "no certificate at any $x$"; absorbed in $O(h)$. Correct.
- Union bound $2^{h^2/2+O(h)+2p-ps^2/4}\to0$ when $h\le\tfrac12s\sqrt p$, since then $h^2/2\le ps^2/8$ and $O(h)=O(s\sqrt p)=o(ps^2)$. $c_0=\tfrac12$ works. Correct.
- Scope: the statement is about 39 Lemma 3.1 certificates at the point itself (one coset subspace, one $\Phi$). Correct as stated. The "Reading" (random families are harmless by Gershgorin; averaging only propagates a base) is a correct remark. The second bullet (first-moment turning positive at $h\approx\sqrt p\log_2p$; "rank certificates would reach $\epsilon=\tfrac12+o(1)$, i.e. $M\approx n^2/\log^2n$") is correctly labelled a heuristic Sketch: the positive direction needs certificates for **adversarial** families, for which no second-moment argument is given. Hand-back item 6 says "Heuristically (Sketch)"; fine.

### Prop 5.4 (literal 43 Conj 5.2 fails for $M\gg N^2$): **Correct.**
- Gadget: on a pair, $g=(-1)^{y_1y_2+y_1+y_2}$ takes values $(1,-1,-1,-1)$ on $00,10,01,11$, so $\tfrac12(1+g)=\delta_{00}$. Tensoring over $t$ disjoint pairs, the $2^t$ product phases span $\delta_0^{(2t)}\otimes\mathbf 1^{(n-2t)}$; translation by $x$ keeps Clifford phases (up to constants). So $c_V(x)\ge2^{2t-n}=p^22^{-n}$ and $\kappa_\emptyset\ge c_V(x)$ for $x\in\Lambda$. Prop 3.1 (left) gives $2p$ hyperplane states. Checked.
- Comparison: hyperplane charges satisfy $c^2\le N^22^{-(n-1)}=2N^22^{-n}$, so $M^2/4\cdot2^{-n}$ beats $M\,\mathrm{polylog}\,2^{o(T)}\cdot2N^22^{-n}$ once $M\ge8N^2\mathrm{polylog}\,2^{o(T)}$ (and $M\le2^{n/2+1}$ is needed for $2t\le n$; compatible for large $n$). Correct. (The lower bound on $\kappa$ is loose: $\lVert\delta_x^{(2t)}\otimes\mathbf 1\rVert_{1,\Lambda}$ counts every layer point in the fibre, so violations start at smaller $M$; irrelevant.)
- Whether the gadget family is "support-crowded" in 43's sense depends on 43's definition; for hyperplane families 43 §5.1 declares them crowded ($\Theta_{ij}=\tfrac12$), so the refutation applies. Conj 5.2$'$ restatement: reasonable.

## 5. Other statements (sections 0, 6)

- 43 Question 2.5 re-read: its Conjecture is "$\lambda_{\min}\ge n^{-O(1)}$ modulo exact dependences" for hyperplane families. Cor 2.2 refutes exactly that (no exact dependences, $\lambda_{\min}=2^{-(n-1)/2}$). The $\kappa$ half of Q 2.5 is untouched by Cor 2.2 (Prop 2.3 closes that family). 47's split into (Q$_\lambda$)/(Q$_\kappa$) is accurate.
- §6 "bounded (even logarithmic) codimension reduces to 39 Conj 2.5, in fact to 47.1($\epsilon<1/2$)": **Correct** (Cor 4.3, Thm 4.4, Thm 5.2), for the program's $M$.
- §6 "Any argument through a presented Gram, a dimension ladder or pairwise Gauss factors is dead for hyperplanes": **overstated (wording).** What is dead is a certificate through the *presented* Gram. Pairwise Gauss factors in a re-based basis are still usable, and 47's own next test 1 (Gauss-factor Gershgorin between rank clusters, i.e. 39 Thm 4.1) is such an argument. Suggested: "insufficient without re-basing".
- §6 residual (multi-hull, middle band): a fair description; nothing to check.

## Hand-back

**Verdicts.**
| Item | Verdict |
|---|---|
| Prop 2.1 ($2m$ full-support $\Z_4$ phases, rank-one cross block, $\lambda_{\min}=2^{-m}$) | **Correct** (all entries and the spectrum recomputed) |
| Cor 2.2 (hyperplane version $\lambda_{\min}=2^{-(n-1)/2}$, $M=2(n-1)$; distinct-normals variant) | **Correct** |
| Refutation of 43's $\lambda_{\min}$ conjecture / guess (iv) | **Correct** |
| "Proves route 11's Conjecture" | **Correct** as: $\mu$ independent phases on one flat with $\lambda_{\min}=2^{-\mu/2}$, so 11 Lemma 1.4's $f(s)\le2^{-s/2}$ (11's own file not opened; rate wording may need matching) |
| Prop 2.3 (re-basing, $\kappa\le12(2m+1)N^22^{-(n-1)}$) | **Correct** (explicit span identity $\psi_j=-i\gamma_j+(1+i)\gamma_{j-1}$; KMS$(2^{-1/2})$ Gram) |
| Lemma 3.0, Props 3.1, 3.2 | **Correct**; reading "characters are free" should add "up to the factor $2^c$ in the count" |
| Lemma 4.1, BCH remark | **Correct** |
| Thm 4.2, Cor 4.3 | **Correct**; "no factor $N$" is a *trade* of $N$ for $\lceil2\log_2N\rceil+1$ dimensions (worse than the trivial $N\Gamma_p(n)$ by $\approx2N$ under fast decay). **Fix:** use the BCH subspace, $h_0=n-k\lceil\log_2(n+1)\rceil$, then never worse than trivial by more than $O_k(1)$ |
| 04-comparison inside a $d$-flat | **Correct after ceiling fix** ($d-\lceil2\log_2D(d)\rceil$); same trade caveat |
| Thm 4.4 (mixed) | **Correct** (37 Thm 1.3 hypotheses re-checked) |
| Cor 5.1 (a)(b)(c) | **Correct** as inequalities; **Hand-back item 4 overclaims**: at the stated thresholds capture is only $<1-\delta^2$ (constant / polynomially small), exponentially small only for $\rho\le(1-\epsilon)n$ or $t=O(1)$; thresholds need $+\log_2M$ for $M>N$ |
| Conj 47.1 status bullets | **Correct except** "47.1(1) is true": Warning proves 47.1($\epsilon$) for $\epsilon>1$ (or with base $3p$), not 47.1(1) literally. Harmless |
| 39 Thm 2.3 with $h_0=\lceil p^\epsilon\rceil$ | **Yes, valid** (fixed-$N$ statement, any $h_0\ge3$) |
| Thm 5.2 items 1, 2 (conditional) | **Correct** (item 1 even gives $\Omega_\delta(n^{1/\epsilon})$; item 2 needs $p^\epsilon=o(n)$, covered by the $(1-o(1))$) |
| Prop 5.3 (rank-certificate barrier, first moment) | **Correct** (corank count $4\cdot2^{-s(s+1)/2}$ and pair count $2^{h^2/2+O(h)}$ re-derived; take $s$ integer) ; the "reaches $\epsilon=1/2+o(1)$" part is a Sketch, correctly labelled |
| Prop 5.4 (literal 43 Conj 5.2 fails at $M\gg N^2$) | **Correct** |

No Wrong verdicts, no Gaps in any proved statement.

**Net for the REPORT.** 47's entry can be marked refereed: (Q$_\lambda$) refuted (Correct); hyperplane = full-support equivalence (Correct); coset lemma and mixed version (Correct, with the "trade, not removal" wording and the BCH improvement); Cor 5.1 true but the "exponentially small" wording must be weakened to "below $1-\delta^2$"; Thm 5.2 correct conditionally; Prop 5.3 correct.

**Next step suggestion.** The BCH form of Thm 4.2 makes the coset lemma uniformly at least as good as the trivial bound, so it should be the stated version. The real open input remains 47.1($\epsilon<1/2$), i.e. a constant point-capture bound for $p\approx n^{2+\epsilon}$ Clifford phases on an $(n-O(k\log n))$-flat, which Prop 5.3 shows needs certificates beyond single rank balls.




