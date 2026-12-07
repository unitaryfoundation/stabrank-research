# Referee reports

Each section below is one referee's report, moved here unchanged by `scripts/consolidate_round.py` (only the heading levels were shifted).

# 02-referee-s46060

Verdict: Correct with minor fixes

### 02 - Referee report on S46060 (fresh context)

Card: `ledger/cards/S46060-...md`. Proof: `README.md#01-walks`. Uses: S0001, S44620(1).

#### Checks

- **$W(a,b)$, $R_P$.** $(Z(a)X(b))^*=X(b)Z(a)=(-1)^{a\cdot b}Z(a)X(b)$, so $W^*=(-i)^{a\cdot b}(-1)^{a\cdot b}Z(a)X(b)=W$, and $W^2=(-1)^{a\cdot b}Z(a)X(b)Z(a)X(b)=(-1)^{2a\cdot b}I=I$. With $P^2=I$: $R_PR_P^*=\frac12(I-iP)(I+iP)=I$, and $R_P=\cos\frac\pi4 I-i\sin\frac\pi4P=e^{-i\pi P/4}$. For a Pauli $Q$: $R_PQR_P^*=Q$ if $[P,Q]=0$, and $=-iPQ$ (a Hermitian signed Pauli) if $\{P,Q\}=0$. So $R_P$ is Clifford and every $\psi_t$ is a unit stabilizer state.
- **S44620(1).** It states $|\langle\phi|\psi\rangle|^2\in\{0,2^{-D}\}$ with $D=n-\dim(L_\phi\cap L_\psi)$. The proof uses only this modulus statement (Lemma 2, item 2's row sum), not the root-of-unity part (2). Matches.
- **Lemma 1.** $R_{P_{j-1}}\cdots R_{P_i}=2^{-m/2}\prod_{s\downarrow}(I-iP_s)$; expanding picks $-iP_s$ on $S$, ordered by decreasing index: $(-i)^{|S|}P_{s_r}\cdots P_{s_1}$. A product of signed Paulis is a phase times $W(\sum p_s)$. Correct.
- **Lemma 2.** $\mathrm{syn}$ is linear with kernel $L_i^{\perp_\omega}=L_i$ (Lagrangian), hence surjective onto $\mathbb F_2^n$, so all $2^n$ joint eigenspaces of the $g_r$ are nonempty, each one-dimensional; $g_rQ=(-1)^{\omega(q,\ell_r)}Qg_r$ gives $Q\psi_i\in\mathbb C b_{\mathrm{syn}(q)}$. Each $b_z$ is a stabilizer state with Lagrangian $L_i$, so $D(b_z,\phi)=d$ and $|\langle b_z,\phi\rangle|\in\{0,2^{-d/2}\}$; Parseval ($\sum_z|\langle b_z,\phi\rangle|^2=1$) gives exactly $2^d$ nonzero. Correct.
- **Item 1.** $c_z=2^{-m/2}\sum_{z(S)=z}\theta_S$ since $\mathrm{syn}$ is linear. $\sum_Sy_s=\mathrm{syn}(\sum_Sp_s)=0\iff\sum_Sp_s\in L_i$, so the condition is exactly independence of $y_i,\dots,y_{j-1}$, i.e. injectivity of $S\mapsto z(S)$. Independent: $2^m$ coefficients of modulus $2^{-m/2}$, so $2^{-D/2}=2^{-m/2}$, $D=m$; and $c_0$ has the single term $S=\emptyset$, $\theta_\emptyset=1$, $P_\emptyset\psi_i=\psi_i=b_0$, while all other terms are orthogonal to $\psi_i$. So $\langle\psi_i,\psi_j\rangle=2^{-m/2}$ exactly, real positive, in either convention for the conjugate-linear slot. Dependent: support of $c$ inside a subspace of dimension $r<m$, so $2^D\le2^r$, $D<m$. Both directions and $D\le m$ hold; $i=j$ is the trivial case. I also checked degenerate steps: $P_t=\pm I$ gives a phase step, $p_t=0\in L_t$, and $D=0<1$, consistent.
- **Lemma 3.** $f(\theta)=\mathrm{Re}\frac{1+\rho e^{i\theta}}{1-\rho e^{i\theta}}=\frac{1-\rho^2}{|1-\rho e^{i\theta}|^2}$, $|1-\rho e^{i\theta}|\in[1-\rho,1+\rho]$, so the range is $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$. $\frac1{2\pi}\int|\hat x|^2f=\sum_{s,t}\bar x_sx_t\rho^{|s-t|}$ (absolutely convergent series). At $\rho=2^{-1/2}$: $\frac{\sqrt2-1}{\sqrt2+1}=(\sqrt2-1)^2=3-2\sqrt2\approx0.17157$, inverse $3+2\sqrt2\approx5.82843$. Correct.
- **Item 2 (integer $\tau$).** On $|i-j|\le\tau$ item 1 gives $G_{ij}=2^{-|i-j|/2}$ (real, so Hermitian symmetry is harmless), so $E=G'-T'$. Row sum of $T'$: $2\sum_{m\ge\tau+1}2^{-m/2}=2\cdot2^{-(\tau+1)/2}\cdot\frac{1}{1-2^{-1/2}}$ and $\frac1{1-2^{-1/2}}=\sqrt2(\sqrt2+1)=2+\sqrt2$, giving $(4+2\sqrt2)2^{-(\tau+1)/2}$. Hermitian matrices have $\|A\|\le$ max absolute row sum, and $\|A\|\le\|A\|_F$; $|G_{ij}|\le2^{-D/2}$ by S44620(1). Weyl: $|\lambda_k(G)-\lambda_k(T)|\le\|E\|\le\varepsilon$. Correct when $\tau$ is an integer (see Issue 1 for non-integer $\tau$).
- **Lemma 4.** $|\langle\phi,R_P\psi\rangle|^2=\frac12|a-ib|^2$ with $a=\langle\phi,\psi\rangle$, $b=\langle\phi,P\psi\rangle$; the cross term $\mathrm{Re}(\bar a\cdot(-i)b)$ is odd in the sign of $P$, and the sign is uniform and independent of $W(q)$. $4^{-n}\sum_qW(q)AW(q)=2^{-n}\mathrm{tr}(A)I$ (checked on $A=I$ and on $A=W(q')$, $q'\ne0$, where commuting and anticommuting $q$ split evenly). So $\mathbb E|b|^2=2^{-n}\langle\phi|\phi\rangle\mathrm{tr}|\psi\rangle\langle\psi|=2^{-n}$. Correct.


- **Item 3, setup.** $k\ge1$ gives $\lambda=\lceil\log_2(k+1)\rceil\ge1$ and $k+1\le2^\lambda<2(k+1)$; $\tau=\lambda+15$ is an integer, so item 2 applies as proved. The vector of a uniform signed Pauli is uniform on $\mathbb F_2^{2n}$ (two signed Paulis per vector, including $\pm I$).
- **Item 3, short segments.** For fixed $i$ and nonempty $S\subseteq\{i,\dots,i+\tau-1\}$, $\sum_Sp_s$ is uniform and independent of $\mathcal F_i\ni L_i$, so $\Pr[\sum_Sp_s\in L_i]=2^n/4^n$. Pairs: at most $(k+1)2^\tau\le2^{\lambda}2^{\lambda+15}$. Failure $\le2^{2\lambda+15-n}\le2^{-9}$ for $n\ge2\lambda+24$. Item 1 then makes every segment $[i,j]$, $j-i\le\tau$, geodesic, which is item 2's hypothesis.
- **Item 3, recursion.** $\psi_i,\psi_{i+m-1}$ are $\mathcal F_{i+m-1}$-measurable and $P_{i+m-1}$ is independent, so Lemma 4 gives $a_m=\frac12(a_{m-1}+2^{-n})$, $a_0=1$. Then $a_m-2^{-n}=2^{-m}(1-2^{-n})$, i.e. $a_m=2^{-m}+2^{-n}-2^{-m-n}$, which equals the stated $2^{-m}+(1-2^{-m})2^{-n}\le2^{-m}+2^{-n}$.
- **Item 3, expectation.** $\mathbb E\sum_{|i-j|>\tau}|G_{ij}|^2\le2\sum_{i=0}^k\big(\sum_{m>\tau}2^{-m}+k2^{-n}\big)=2\big((k+1)2^{-\tau}+k(k+1)2^{-n}\big)$, and $(k+1)2^{-\tau}\le2^{-15}$, $(k+1)^22^{-n}\le2^{2\lambda-2\lambda-24}=2^{-24}$. Correct.
- **Item 3, Markov and probability.** $\Pr[X\ge2^{-9}]\le2^{10}(2^{-15}+2^{-24})=2^{-5}+2^{-14}\approx0.031311<2^{-4.9}\approx0.033493$. Total failure $\le2^{-9}+2^{-4.9}\approx0.03545<\frac1{16}=0.0625$. Correct.
- **Item 3, interval.** $\tau+1\ge17$, so $2^{-(\tau+1)/2}\le2^{-8.5}\le2^{-8}$ (the text uses the weaker $2^{-8}$, valid). $(4+2\sqrt2)2^{-8}\approx0.026673$, $\sqrt X<2^{-4.5}\approx0.044194$, $\varepsilon<0.070867<0.0709$. Window: $0.171573-0.0709=0.10067>\frac1{10}$ and $5.828427+0.0709=5.89933<6$. The list is its own frame of $k+1\le2^{25}(k+1)^2$ unit stabilizer states. Correct.
- **Item 3, small $n$.** $n\le2\lambda+23$ gives $2^n\le2^{23}(2^\lambda)^2<2^{23}\cdot4(k+1)^2=2^{25}(k+1)^2$; the computational basis has Gram $I$, eigenvalues $1\in[\frac1{10},6]$, with probability $1$. Correct.
- **Remark: cohesion.** S45301 describes cohesion as "the Lagrangians cannot be split into two or more classes whose common codes $K_P$ pair with rank at least $\tau$". The pairing rank of $\omega$ on $L\times L'$ for Lagrangians has left kernel $L\cap L'^{\perp}=L\cap L'$, so it equals $D(L,L')$; restricting a bilinear form to subspaces does not raise its rank; $K_P\subseteq L_i$, $K_{P'}\subseteq L_{i+1}$ for a step crossing classes (which exists since the walk visits every class). So $a(K_P,K_{P'})\le1<\tau$. Correct for $\tau>1$ (S45300 itself was not opened; I relied on S45301's paraphrase).
- **Remark: corrected walks.** If $D(L,L')=1$, put $K=L\cap L'$ and pick $p\in L'\setminus K$; then $p\notin L$, $K=L\cap p^{\perp}$, and $R_P\phi$ has Lagrangian $K+\langle p\rangle=L'$, so $\phi'$ is $QR_P\phi$ up to a global phase. True up to phase.
- **Remark: HF with $C=2$.** S43742 asks $|U|\le At^C$, $\lambda_{\min}\ge A^{-1}t^{-C}$; $A=2^{25}$, $C=2$ fits, since $\frac1{10}\ge2^{-25}t^{-2}$. It holds with probability at least $\frac{15}{16}$, not surely.

#### Issues

**Required (proof only; the Statement is true and needs no new card).**

1. *Item 2 for non-integer $\tau$.* The Statement allows any real $\tau\ge0$. The step $\|T'\|\le2\sum_{m>\tau}2^{-m/2}=(4+2\sqrt2)2^{-(\tau+1)/2}$ uses $\min\{m:m>\tau\}=\tau+1$, true only for integer $\tau$. Failing case: $\tau=\frac12$ and $k$ large; then $T'=T-I$, $\|T'\|=\lambda_{\max}(T)-1\to2+2\sqrt2\approx4.83$, while the claimed bound is $(4+2\sqrt2)2^{-3/4}\approx4.06$. So the proof covers only integer $\tau$ (item 3 uses an integer, so item 3 is unaffected). The Statement nevertheless holds for real $\tau$; a patch for the proof file, with $m=\lfloor\tau\rfloor$, $\rho=2^{-1/2}$, $B$ the band part ($|i-j|\le m$, equal to $T$ there), $G'=G-B$ and $s$ the second term of $\varepsilon$, so $\|G'\|\le s$:
   - Upper end, any $\tau$: $\lambda_{\max}(G)\le\|B\|+\|G'\|\le1+2\sum_{j=1}^m\rho^j+s<3+2\sqrt2+s$.
   - Lower end, $m\le2$: $(4+2\sqrt2)2^{-(\tau+1)/2}>(4+2\sqrt2)/4\approx1.707>3-2\sqrt2$, so the lower end is negative and $G\succeq0$ suffices.
   - Lower end, $m\ge3$: $\lambda_{\min}(B)\ge\min_\theta f_m(\theta)$ with $f_m=1+2\sum_{j\le m}\rho^j\cos j\theta$ (Rayleigh, as in Lemma 3). With $u=|1-\rho e^{i\theta}|^{-1}\in[\frac1{1+\rho},\frac1{1-\rho}]$, $f-f_m=2\,\mathrm{Re}\,\frac{\rho^{m+1}e^{i(m+1)\theta}}{1-\rho e^{i\theta}}\le2\rho^{m+1}u$, so $f_m\ge h(u)=(1-\rho^2)u^2-2\rho^{m+1}u$. $h$ is increasing for $u\ge2\rho^{m+1}$, and $2\rho^{4}=\frac12<\frac1{1+\rho}\approx0.586$, so $\min f_m\ge h(\frac1{1+\rho})=3-2\sqrt2-(4-2\sqrt2)2^{-(m+1)/2}$. Since $(4+2\sqrt2)2^{-(\tau+1)/2}>(4+2\sqrt2)2^{-(m+2)/2}=(2+2\sqrt2)2^{-(m+1)/2}>(4-2\sqrt2)2^{-(m+1)/2}$, Weyl ($\lambda_{\min}(G)\ge\lambda_{\min}(B)-s$) gives the lower end.
   
   Alternatively add "$\tau$ an integer" to the proof's item 2 and this paragraph as a remark; either way the proof file must cover real $\tau$ or the card must be superseded by one stating integer $\tau$. The patch is preferable.

**Optional.**

2. *Length $2^{n/2-12}$* (Remarks and card Description). The condition $n\ge2\lceil\log_2(k+1)\rceil+24$ follows from $k+1\le2^{\lfloor n/2\rfloor-12}$, not from $k+1\le2^{n/2-12}$ when $n$ is odd: $n=29$, $k=4$ has $k+1=5\le2^{2.5}\approx5.66$ but $2\lceil\log_25\rceil+24=30>29$. Write $2^{\lfloor n/2\rfloor-12}$ states.
3. *Card Description*: "all segments of length $\lceil\log_2(k+1)\rceil+15$ geodesic" should read "of length at most".
4. *"The conclusion of HF holds with $C=2$"* (card and Remarks): add "with probability at least $\frac{15}{16}$" (HF is a sure statement about every list).
5. *Corrected walks*: "every chain with steps of distance 1 is a walk with Pauli corrections" holds up to a global phase on each state; say so, since phases change $G$.
6. *Item 3*: $2^{-(\tau+1)/2}\le2^{-8.5}$ is available; the text's $2^{-8}$ is valid, just loose.

#### Summary

Items 1 and 3 are proved exactly as stated, with every constant rechecked: the overlap is exactly $2^{-(j-i)/2}$ with no phase, the union bound gives $2^{-9}$, the twirl recursion gives $a_m\le2^{-m}+2^{-n}$, Markov gives $2^{-5}+2^{-14}<2^{-4.9}$, the success probability exceeds $\frac{15}{16}$, $\varepsilon<0.0709$ puts the spectrum in $[0.1007,5.8994]\subseteq[\frac1{10},6]$, and the small-$n$ frame has $2^n<2^{25}(k+1)^2$ states. Item 2 is proved for integer $\tau$; for non-integer $\tau$ the row-sum step fails (counterexample $\tau=\frac12$), but the Statement is still true by the banded-symbol argument in Issue 1, which should be added to the proof file. The Remarks are correct except for the length $2^{n/2-12}$ (should be $2^{\lfloor n/2\rfloor-12}$) and minor wording. Once Issue 1 is applied to the proof file, the card can be marked refereed.
