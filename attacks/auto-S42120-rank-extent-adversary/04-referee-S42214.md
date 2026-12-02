# 04. Referee report on S42214

Referee: independent agent, 2026-12-02. Work from the files only, no computation run.

## Scope

The Statement of S42214: $\chi(v_*)=2$, $\max_\phi|\langle\phi|v_*\rangle|^2=\frac58$, $\xi(v_*)=\frac{12}5\|v_*\|^2$, and $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$ for all $k\ge1$. Proofs read: `02-calibration.md` Props. B1, B2, Lemma B6, Prop. B8 (sections A, B, B.2); `03-rank2-exponent.md` Lemma 1, Props. 2, 3; scripts `rank2_extent.py` (not needed) and `rank2_refine.py` (read only, not run). Uses: S0001 (definition of $\chi$), S2301 (convention $\xi=\Lambda_S^2$, homogeneous of degree 2). The citation arXiv:1808.00128, Prop. 1, was checked against the paper. Every computation below was redone by hand. Not in scope: the Description's claims on other rank-2 states (Lemma B4, Prop. B5, the numerical table), Prop. B10, and the literature survey.

## Checks

### 1. $\chi(v_*)=2$

$v_*$ is a sum of two stabilizer states, so $\chi\le2$; it is nonzero, so $\chi\ge1$. It is not a scalar multiple of a stabilizer state. Independent check (not using item 2): with $zt=e^{3\pi i/4}2^{-3/2}=\frac{-1+i}4$, the amplitudes are $v_*(0)=\frac{3+i}4$ and $v_*(x)=\frac{-1+i}4$ for $x\ne0$. The support is all of $\mathbb F_2^3$ but the moduli $\frac{\sqrt{10}}4$ and $\frac{\sqrt2}4$ differ, while a stabilizer state has constant modulus on its support. So $\chi(v_*)=2$ with $\chi$ as in S0001. Confirmed.

### 2. $\max_\phi|\langle\phi|v_*\rangle|^2=5/8$

**Coverage.** Every three-qubit stabilizer state is, up to a global phase, $2^{-d/2}f\,1_A$ with $A$ affine of dimension $d\in\{0,1,2,3\}$ and $f=i^{l}(-1)^{q}$ in affine coordinates (Dehaene–De Moor). Either $0\in A$ (then $A$ is linear and $f(0)=1$ after a phase) or $0\notin A$ (then $d\le2$, since $\dim3$ forces $A=\mathbb F_2^3$). Within $0\in A$, the rank $r$ of $B$ satisfies $0\le r\le d$, and each $(d,r)$ splits into $G=0$ and $G\ne0$. The case list of Prop. B8 is exactly this split: all pairs $(d,r)$ with $G\ne0$, plus "$G=0$" and "$0\notin A$". The count $1080=2^3\cdot3\cdot5\cdot9$ is right but not needed.

**Formula $(\ast)$, $j=3$.** For $0\in A$: $\langle\phi|000\rangle=2^{-d/2}$ and $\langle\phi|{+}{+}{+}\rangle=2^{-d/2}t\bar G$ with $t=2^{-3/2}$, so $\langle\phi|v_*\rangle=2^{-d/2}(1+zt\bar G)$. For $0\notin A$: $|\langle\phi|v_*\rangle|\le2^{-d/2}t|A|=2^{d/2}t$. Both checked.

**Lemma B6.** Checked step by step.
- With $x_i\in\{0,1\}$, $x\oplus y=x+y-2xy$ gives $l(x\oplus y)=l(x)+l(y)-2\sum c_ix_iy_i$, and $-2a\equiv2a\pmod4$; the $2q$ part contributes $2b_q$ with $b_q$ the (alternating) polar form. So $B=\sum_{c_i\,\rm odd}x_iy_i+b_q$, symmetric, and $Q(x)\equiv B(x,x)\pmod2$.
- $|G|^2=\sum_{y,h}i^{Q(y+h)-Q(y)}=\sum_hi^{Q(h)}\sum_y(-1)^{B(y,h)}=2^d\sum_{h\in{\rm Rad}}i^{Q(h)}$. On ${\rm Rad}$, $Q$ is additive mod 4 and even (as $B(h,h)=0$), so $i^Q$ is a $\pm1$ character and $|G|^2\in\{0,2^{2d-r}\}$. Correct.
- $r=0$, $r=1$: correct as written (a rank-1 symmetric form over $\mathbb F_2$ is $\lambda\otimes\lambda$; $Q(e_1)$ is odd, so $i^{Q(e_1)}=\pm i$).
- $r=2$ and $r=3$: the stated value sets are correct, but the written justification for $r=2$ ("just the worst case used below") is not a proof, and the case analysis genuinely needs the four discrete values (a free phase would allow $\frac14(1+\frac{\sqrt2}2)^2\approx0.73>\frac58$ at $d=2$). The fix is one line: in $\mathbb Z[i]$ the only prime over $2$ is $1+i$, so an element of norm $2^k$ is a unit times $(1+i)^k$. Hence $|G|^2=2^{2d-2}$ gives $G\in2^{d-1}\{\pm1,\pm i\}$, and $|G|^2=8$ gives $G\in2\{\pm1\pm i\}$. For $d\le3$ this is also a direct check of $a^2+b^2\in\{4,16,8\}$. See Issue 1.

**Case values.** With $zt=\frac{-1+i}4$, $(-1+i)(1-i)=2i$ and $(-1+i)(1+i)=-2$, I recomputed $2^{-d}|1+zt\bar G|^2$:
- $r=0$, $\bar G=2^d$: $d=0$: $|\frac{3+i}4|^2=\frac58$. $d=1$: $\frac12|\frac{1+i}2|^2=\frac14$. $d=2$: $\frac14|i|^2=\frac14$. $d=3$: $\frac18|{-1}+2i|^2=\frac58$.
- $r=1$, $zt\bar G\in2^{d-2}\{i,-1\}$: $d=1$: $\frac12|1+\frac i2|^2=\frac58$ or $\frac18$. $d=2$: $\frac14|1+i|^2=\frac12$ or $0$. $d=3$: $\frac18|1+2i|^2=\frac58$ or $\frac18$.
- $r=2$, $zt\bar G=2^{d-3}u(-1+i)$, $u^4=1$: $d=2$: $\frac14|1+\frac{u(-1+i)}2|^2\in\{\frac18,\frac58\}$. $d=3$: $\frac18|1+u(-1+i)|^2\in\{\frac18,\frac58\}$.
- $r=3$: $zt\bar G=e^{i(3\pi/4+\theta')}$ with $\theta'$ an odd multiple of $\pi/4$, so a fourth root of unity, and $\frac18|1+e^{i\theta}|^2\le\frac12$.
- $G=0$: $2^{-d}\le\frac12$ ($d\ge1$ here). $0\notin A$: $2^dt^2\le\frac12$.

All agree with Prop. B8 (the cosine forms there evaluate to the same numbers). The maximum is $\frac58$, attained e.g. at $|000\rangle$, $|{+}{+}{+}\rangle$ and the $r=1,2$ states. So $F(v_*/\|v_*\|)=\frac58/\frac32=\frac5{12}$, with $\|v_*\|^2=2+2t\,{\rm Re}\,z=\frac32$ (checked). Prop. B2 ($1=\sum c_i\langle v|s_i\rangle\le\|c\|_1\sqrt F$) is correct and gives $\xi(v_*)\ge\frac{12}5\|v_*\|^2$. Confirmed.

The numerical cross-check in 03, Prop. 2 is consistent but loose: `rank2_refine.py` prints the fidelity at the Nelder-Mead optimum, not at $v_*$ exactly (hence $0.41666685$, not $\frac5{12}$). It plays no role in the proof (Issue 3).

### 3. $\xi(v_*)\le\frac{12}5\|v_*\|^2$ (certificate)

**Symmetry.** $|x\rangle\mapsto|Mx\rangle$, $M\in GL(3,2)$, is a CNOT circuit, hence a Clifford; it maps stabilizer states to stabilizer states and fixes $|000\rangle$ and $|{+}{+}{+}\rangle$, so it fixes $v_*$. $GL(3,2)$ has orbits $\{0\}$ and $\mathbb F_2^3\setminus\{0\}$, so the invariant vectors are ${\rm span}\{\delta_0,1\}=V$, and for a unitary representation $\mathbb E_g\,g=P_V$. Also $\langle g\phi|v_*\rangle=\langle\phi|g^{-1}v_*\rangle=\langle\phi|v_*\rangle$. Checked.

**Projection formula.** With the orthonormal basis $\delta_0$, $(1-\delta_0)/\sqrt7$: $P_V\phi=a\delta_0+\frac S7(1-\delta_0)$ with $S=\sum_{x\ne0}\phi(x)=a(G-1)$, and $1=2\sqrt2|{+}{+}{+}\rangle$. So $P_V\phi=(a-b)|000\rangle+2\sqrt2\,b|{+}{+}{+}\rangle$ with $b=a(G-1)/7$. Checked.

**The three vectors.**
- $\phi_A=|000\rangle$: $a=1$, $G=1$, $b=0$, $\langle\phi_A|v_*\rangle=1+zt=\frac{3+i}4$. $w_A=\frac{3+i}4(1,0)$. Checked.
- $\phi_E$: values $1,-1,-1,-1$ on ${\rm span}(e_1,e_2)$, unit norm, $G=-2$ ($r=2$, $d=2$). $\langle\phi_E|v_*\rangle=\frac12(1+\frac{(-1+i)(-2)}4)=\frac{3-i}4$. $a=\frac12$, $b=-\frac3{14}$, $P_V\phi_E=(\frac57,-\frac{3\sqrt2}7)$. Checked.
- $\phi_F=2^{-3/2}i^{x_1+x_2}$: unit norm, $G=2(1+i)^2=4i$ ($r=2$, $d=3$). $\langle\phi_F|v_*\rangle=2^{-3/2}(1+\frac{(-1+i)(-4i)}4)=2^{-3/2}(2+i)$. $P_V\phi_F=(a\frac{8-4i}7,\frac{4i-1}7)$ with $a=2^{-3/2}$. Then $w_F=(\frac{(2+i)(8-4i)}{56},\frac{(2+i)(4i-1)}{14\sqrt2})=(\frac5{14},\frac{-6+7i}{14\sqrt2})$. Checked.
- All three overlaps have modulus squared $\frac{10}{16}$, $\frac{10}{16}$, $\frac58$: each is a maximizer, and so is every $g\phi_X$.

**The identity.** First coordinate: $\frac{3+i}4+\frac75\cdot\frac{3-i}4\cdot\frac57+\frac{42}5\cdot\frac5{14}=\frac64+3=\frac92$. Second coordinate: $\frac75\cdot\frac{3-i}4\cdot(-\frac{3\sqrt2}7)+\frac{42}5\cdot\frac{-6+7i}{14\sqrt2}=\frac{-9\sqrt2+3\sqrt2i}{20}+\frac{-36\sqrt2+42\sqrt2i}{20}=\frac{9\sqrt2}4(-1+i)$, and $\frac92z=\frac9{2\sqrt2}(-1+i)=\frac{9\sqrt2}4(-1+i)$. So $w_A+\frac75w_E+\frac{42}5w_F=\frac92v_*$ holds exactly.

**Bookkeeping.** $w_X=\mathbb E_g\langle g\phi_X|v_*\rangle\,g\phi_X$, so $v_*=\sum_s\mu_s\langle s|v_*\rangle s$ with $\mu\ge0$ and $\sum\mu_s=\frac29(1+\frac75+\frac{42}5)=\frac29\cdot\frac{54}5=\frac{12}5$ (merging repeated states only lowers the $\ell_1$ norm). Hence $\|c\|_1\le\frac{12}5\sqrt{5/8}$, $\|c\|_1^2=\frac{18}5$, and $\|c\|_1^2/\|v_*\|^2=\frac{18}5\cdot\frac23=\frac{12}5$. Consistency check: $\langle v_*|v_*\rangle=\sum_s\mu_s|\langle s|v_*\rangle|^2=\frac{12}5\cdot\frac58=\frac32$, as it must be. With item 2, $\xi(v_*)=\frac{12}5\|v_*\|^2$ exactly, so the Statement's equality is proved. Confirmed.

### 4. The consequence for $\mathcal S_{\rm opt}(k)$

**Citation.** I fetched arXiv:1808.00128 (accepted version, p. 5). Proposition 1 (Multiplicativity of Stabilizer Extent) states: for any set $\{\psi_1,\dots,\psi_L\}$ of states each describing a system of at most three qubits, $\xi(\psi_1\otimes\cdots\otimes\psi_L)=\prod_j\xi(\psi_j)$. The proof is in Sec. 6.4, and the text says multiplicativity on arbitrary collections is open. This matches 02, A and the card. Their Definition 3 defines $\xi$ for normalized $\psi$; the ledger's $\xi$ (S2301, $\xi=\Lambda_S^2$) is homogeneous of degree 2, so apply Prop. 1 to $\hat v=v_*/\|v_*\|$: $\xi(v_*^{\otimes m})/\|v_*\|^{2m}=\xi(\hat v^{\otimes m})=(12/5)^m$. Correct.

**Rank.** $\chi(v_*^{\otimes m})\le2^m$ by expanding the product of two-term decompositions; tensor products of stabilizer states are stabilizer states. Correct.

**Rounding.** $\mathcal S_{\rm opt}$ is nondecreasing in $k$, as a supremum over a growing set. For $k\ge1$ let $m=\lfloor\log_2k\rfloor$, so $2^m\le k<2^{m+1}$. Then $\mathcal S_{\rm opt}(k)\ge\mathcal S_{\rm opt}(2^m)\ge(12/5)^m=(2^m)^\beta>(k/2)^\beta=2^{-\beta}k^\beta=\frac5{12}k^\beta$, since $2^\beta=\frac{12}5$. At $k=1$ this reads $\mathcal S_{\rm opt}(1)\ge1\ge\frac5{12}$. Correct. Prop. B1 states the same rounding with $\xi(\psi)^{-1}$ in place of $2^{-\beta}$; for $k=2$ these coincide.

Only the lower bound on $\xi(v_*)$ and Prop. 1 are used here; the supremum in $\mathcal S_{\rm opt}$ ranges over all qubit numbers, as in the card's restated definition, so the states $v_*^{\otimes m}$ on $3m$ qubits are admissible.

## Issues

1. (minor) Lemma B6, case $r=2$: the proof line "$G\in2^{d-1}\{\pm1,\pm i\}$ is just the worst case used below" does not prove the claim, and Prop. B8 needs the discrete set, not just $|G|$. The claim is true: in $\mathbb Z[i]$ every element of norm $2^k$ is a unit times $(1+i)^k$. The same fact justifies the $r=3$ phase claim in Prop. B8, and for $d\le3$ both are a direct check of sums of two squares. Suggested fix: replace the sentence with this one-line argument.
2. (minor) Prop. B8, case $r=1$, $d=1$ and $d=3$, and $r=2$: the bounds are written as $\le\frac58$ via cosine forms, but they hold with equality. These states are maximizers too, as the certificate uses ($\phi_E$, $\phi_F$ are $r=2$). Nothing is wrong; it is only worth saying that the maximizer set is larger than $|000\rangle,|{+}{+}{+}\rangle$, which the card does say ("and others").
3. (minor) 03, Prop. 2: the printed fidelity $0.41666685$ is taken at the Nelder-Mead optimum, not at $v_*$ exactly, so it is not literally "attained at $|000\rangle$" for $v_*$. The SOCP values are likewise at the refined point. This is a numerical cross-check only; the exact proof is 02, Prop. B8, and 03 says only the lower bound is used.

No major issues. The fidelity case analysis covers every stabilizer state, the certificate identity and its bookkeeping are exact, the citation says exactly what is used, and the rounding to all $k$ is correct.

## Verdict

Correct.

All four checks hold: $\chi(v_*)=2$; $\max_\phi|\langle\phi|v_*\rangle|^2=\frac58$ over all three-qubit stabilizer states; $\xi(v_*)=\frac{12}5\|v_*\|^2$ with both bounds proved (fidelity bound for $\ge$, the $GL(3,2)$-averaged certificate for $\le$); and $\mathcal S_{\rm opt}(k)\ge\frac5{12}k^{\log_2(12/5)}$ for all $k\ge1$ via arXiv:1808.00128, Prop. 1. Issue 1 is a missing one-line justification of a true lemma statement, not a gap in the result.
