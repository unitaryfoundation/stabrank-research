# 05-referee-S46624

Fresh-context referee of card S46624 (loop formula). Proof checked: `01-agent-walks.md`, "Proof of Theorem C", "Addendum C1", "Addendum C2", "Proof of Corollary D". Theorem B (S46623(1)) is assumed, as instructed: the $a_u$ are nonzero and span $\mathbb F_2^r$, $g_t(y)=2^{-r/2}i^{N_t(y)}$, lazy steps dropped. Cards read: S46623, S46060, S44140, S44100, S41400, and S45420 for novelty.

## (a) The lift and the entry formula

**Code.** $Y(y)=(a_u\cdot y)_u$ is injective because the $a_u$ span $\mathbb F_2^r$, so $C=Y(\mathbb F_2^r)$ has dimension $r$ and codimension $\delta=L-1-r$. And $h\in C^\perp$ iff $(\sum_uh_ua_u)\cdot y=0$ for all $y$, iff $\sum_uh_ua_u=0$. So $C^\perp$ is the loop space, of dimension $\delta$. Correct.

**Clifford.** An invertible $\hat Y$ extending $Y$ (via any complement of $C$) permutes basis states linearly, so $U_{\hat Y}$ is a CNOT circuit. And $U_{\hat Y}(g\otimes|0^\delta\rangle)=\sum_yg(y)|Yy\rangle$. Correct.

**Staircase.** $\sigma_t(w)=2^{-(L-1)/2}\prod_{u<t}\nu_u^{w_u}$. At $w=Yy$ this is $2^{-(L-1)/2}\prod_{u<t}i^{\epsilon_u[a_u\cdot y]}=2^{-(L-1)/2}i^{N_t(y)}$. So $\Pi_C\sigma_t=2^{-(L-1)/2}\sum_yi^{N_t(y)}|Yy\rangle$, and the ratio of normalisations $2^{-r/2}/2^{-(L-1)/2}=2^{\delta/2}$ gives $\tilde g_t=2^{\delta/2}\Pi_C\sigma_t$. Correct.

**Projector.** $\langle w|2^{-\delta}\sum_{h\in C^\perp}Z^h|w\rangle=2^{-\delta}\sum_{h\in C^\perp}(-1)^{h\cdot w}=\mathbf 1[w\in(C^\perp)^\perp=C]$, and the operator is diagonal. Correct. Then $G_{st}=\langle\tilde g_s|\tilde g_t\rangle=2^\delta\langle\sigma_s|\Pi_C|\sigma_t\rangle=\sum_{h\in C^\perp}\langle\sigma_s|Z^h|\sigma_t\rangle$, by unitarity of $U_{\hat Y}$ and $\Pi_C^2=\Pi_C$. Correct.

**Entries, $s\le t$.** Qubit $u$ carries $|\nu_u\rangle$ in $\sigma_s$ iff $u<s$, and in $\sigma_t$ iff $u<t$.
- $u<s$: $\langle\nu|Z^h|\nu\rangle=\frac{1+(-1)^h|\nu|^2}2=\mathbf 1[h=0]$.
- $u\ge t$: $\langle+|Z^h|+\rangle=\mathbf 1[h=0]$.
- $s\le u<t$: $\langle+|Z^h|\nu\rangle=\frac{1+(-1)^h\nu}2$, of modulus $|1\pm i|/2=2^{-1/2}$.

So the $h$-term is $\mathbf 1[\mathrm{supp}\,h\subseteq[s,t)]\prod_{u\in[s,t)}\frac{1+(-1)^{h_u}\nu_u}2$.
- $h=0$ gives $\prod_{[s,t)}\beta_u=K_{st}$.
- For a loop $h\ne0$, $\mathrm{supp}\,h\subseteq[s,t)$ iff $s\le\ell_h$ and $t\ge\rho_h$. The product then splits over $[s,\ell_h)$, $[\ell_h,\rho_h)$ and $[\rho_h,t)$ as $p_{\ell_h}(s)\gamma_hq_{\rho_h}(t)$.

Since $\ell_h<\rho_h$, these terms live strictly above the diagonal. For $s>t$, Hermitian symmetry gives $E_h^*$, also strictly below the diagonal. The diagonal is $1=K_{ss}$. The formula of part 1 is correct.

**Sizes.** $|\gamma_h|=2^{-(\rho_h-\ell_h)/2}$. $\|p_\ell\|^2=\sum_{j=0}^{\ell}2^{-j}<2$ and $\|q_\rho\|^2=\sum_{j=0}^{L-1-\rho}2^{-j}<2$. Correct.

**KMS.** $\beta_u=\frac{1+i^{\epsilon_u}}2=2^{-1/2}e^{i\epsilon_u\pi/4}$. So for $s\le t$, $K_{st}=e^{i(\theta_t-\theta_s)}2^{-(t-s)/2}$ with $\theta_t=\frac\pi4\sum_{u<t}\epsilon_u$, and the same formula holds for $s>t$ by conjugation. Hence $K=D^*\,\mathrm{KMS}(2^{-1/2})\,D$ with $D=\mathrm{diag}(e^{i\theta_t})$. Correct.

**Spectrum.** S46060 applies to the staircase walk: the steps $\pm Z_u$ are independent, so every segment is geodesic. Its item 2 holds with every $\tau\ge L$, where the far part is empty and $\varepsilon=(4+2\sqrt2)2^{-(\tau+1)/2}\to0$. That gives the closed interval $[3-2\sqrt2,3+2\sqrt2]$.

I also checked this directly. $\mathrm{KMS}(\rho)^{-1}=\frac1{1-\rho^2}\,\mathrm{tridiag}(-\rho,1+\rho^2,-\rho)$, with corner entries $1$. By Gershgorin its eigenvalues lie in $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$; the corner discs $[\frac1{1+\rho},\frac1{1-\rho}]$ lie inside. This interval is closed under $x\mapsto1/x$, and at $\rho=2^{-1/2}$ it is $[(\sqrt2-1)^2,(\sqrt2+1)^2]=[3-2\sqrt2,3+2\sqrt2]$. Correct.

The sentence "K is exactly the Gram matrix of the staircase list $(\sigma_t)$, a geodesic walk" is right with one caveat: the $\sigma_t$ are walk states only up to the phases $e^{-i\theta_t}$. The walk itself has Gram matrix exactly KMS, and $(\sigma_t)$ has Gram matrix $K$. This is harmless.

## (b) Addendum C1

**Grouping.** Every loop has exactly one window, so $\sum_{h\ne0}(E_h+E_h^*)=\sum_{(\ell,\rho)}B_{\ell\rho}$ with $B_{\ell\rho}=\Gamma_{\ell\rho}p_\ell q_\rho^T+\overline{\Gamma_{\ell\rho}}\,\bar q_\rho p_\ell^*$. Here $(\gamma p q^T)^*=\bar\gamma\,\bar q\,p^*$. Windows with $\Gamma_{\ell\rho}=0$ contribute $0$. Correct.

**One negative eigenvalue.** $B_{\ell\rho}$ is Hermitian, and its range lies in $\mathrm{span}\{p_\ell,\bar q_\rho\}$, so its rank is at most $2$. Its diagonal is zero, since $p_\ell$ is supported on $[0,\ell]$ and $q_\rho$ on $[\rho,L)$ with $\rho>\ell$. So the trace is zero. Its nonzero eigenvalues $\lambda_1,\lambda_2$ therefore satisfy $\lambda_1+\lambda_2=0$, and at most one is negative. Correct.

**Weyl step.**
- Subadditivity of the negative inertia, $n_-(A+B)\le n_-(A)+n_-(B)$ (Courant-Fischer), gives $n_-(B)\le J$ for $B=\sum B_{\ell\rho}$. So $\lambda_{J+1}(B)\ge0$ in increasing order.
- Weyl in the form $\lambda_{i+j-1}(K+B)\ge\lambda_i(K)+\lambda_j(B)$, at $i=1$ and $j=J+1$, gives $\lambda_{J+1}(G)\ge\lambda_{\min}(K)\ge3-2\sqrt2$.
- If $J\ge L$ the claim is empty.

Correct.

**Bound on $J$.** Distinct windows come from distinct nonzero loops, so $J\le|C^\perp|-1=2^\delta-1$. A window is a pair $0\le\ell<\rho\le L-1$, so $J\le\binom L2$. Since loops have weight at least $2$ (the $a_u$ are nonzero), in fact $\rho\ge\ell+2$ and $J\le\binom{L-1}2$. The stated bound is correct and slightly loose.

## (c) Addendum C2

**Frame operator.** With $V:c\mapsto\sum_tc_tg_t$ we have $V^*V=G$, and $\Phi=VV^*=\sum_t|g_t\rangle\langle g_t|$.
- If $Gc=\mu c$, then $\Phi Vc=VGc=\mu Vc$.
- For orthonormal eigenvectors $c,c'$, $\langle Vc|Vc'\rangle=\mu'\langle c|c'\rangle$. So $V$ maps an orthonormal eigenbasis to an orthogonal family, $\|Vc\|^2=\mu$, and the kernel eigenvectors map to $0$.
- Hence $\Phi$ acts as $\mu$ on $Vc$. $V_{\rm good}$ is the span of the $Vc$ with $\mu\ge\lambda_0$, and $\Phi\ge\lambda_0$ on $V_{\rm good}$.
- For $f$ in the span, write $f=P_{V_{\rm good}}f+f'$ with $f'$ in the span of the other images. Then $\langle f|\Phi|f\rangle\ge\lambda_0\|P_{V_{\rm good}}f\|^2\ge\lambda_0\eta$, and the left side is $\sum_t|\langle g_t|f\rangle|^2$.

Correct.

**Constant.** S44140(1), with the $L$ stabilizer states $g_t$ (full-support stabilizer states on $r$ qubits, by S46623(1)) and $f$ a unit vector, gives $\Psi_2(f)\ge(\lambda_0\eta)^4/(LS^2)$ with $S=\sum_{s,t}|G_{st}|^2$. Since $|G_{st}|\le1$, $S\le L^2$. So $\Psi_2(f)\ge\lambda_0^4\eta^4L^{-5}$, exactly as stated, with $\lambda_0=3-2\sqrt2$. Correct.

(The bound $S\le L^2$ is crude; $S=\|G\|_F^2$ could be estimated from the loop formula for a better power of $L$. This is not needed for the card.)

## (d) Corollary D

**Lift of $f$.** For $f=\sum_tc_tg_t$ we have $\tilde f=U_{\hat Y}(f\otimes|0^\delta\rangle)=\sum_tc_t2^{\delta/2}\Pi_C\sigma_t=2^{-\delta/2}\sum_{h\in C^\perp}\sum_tc_tZ^h\sigma_t$. Each $Z^h\sigma_t$ is a product of single-qubit stabilizer states ($Z|\nu\rangle=|-\nu\rangle$, $Z|+\rangle=|-\rangle$). So $\tilde f$ lies in the span of $k\le2^\delta L$ product stabilizer states on $L-1$ qubits. Correct.

**Frame.**
- S44100 with $b=1$ gives a list $U$ of unit product stabilizer states with span containing those states, Gram eigenvalues in $(\frac12,\frac32)$, and $\log_2|U|\le24\log_2(2k)\log_2(6k\log_2(2k))$.
- Check: $c_1=2^2+2=6$; $M_1(k)\le\lceil48X\rceil$ with $X=\log_2(2k)\log_2(6k\log_2(2k))$; $\log_2|U|\le M_1/2-1<24X$.
- $K_1$ is increasing in $k$, so $|U|\le K_1(2^\delta L)$, and $K_1$ as defined in the card matches S44100. Correct.

**Frame-Renyi.** The Gram eigenvalues exceed $\frac12$, so the frame operator of $U$ is at least $\frac12$ on $\mathrm{span}\,U\ni\tilde f$, which gives $\sum_u|\langle u|\tilde f\rangle|^2\ge\frac12$. And $\|G(U)\|_F^2=\sum\lambda_i^2\le\frac94|U|$. S44140(1) then gives $\Psi_2(\tilde f)\ge\frac{2^{-4}}{|U|\cdot\frac{81}{16}|U|^2}=\frac1{81}|U|^{-3}$. Correct.

**Transfer.** $\Psi_2(f)=\Psi_2(\tilde f)$ by Clifford invariance, multiplicativity and $\Psi_2(|0^\delta\rangle)=1$ (S41400(1)). The asymptotics $\log_2K_1(k)^3=72\log_2^2k(1+o(1))$ with $\log_2k=\delta+\log_2L$ are right.

**Floor.** $f$ is a unit vector on $r$ qubits, so $\Psi_2(f)=2^{-r}\sum_P|\langle f|P|f\rangle|^4\ge2^{-r}$ from $P=I$ alone. This is S41400(3) for the trivial code, with $D=2^r$. Correct.

## (e) Statement versus proof; novelty

**Match.** Each part of the Statement is proved, with the same constants.
- Part 1 is Theorem C: the formula, $|\gamma_h|$, $\|p_\ell\|^2$, $\|q_\rho\|^2$, KMS up to a diagonal unitary, and the spectrum.
- Part 2 is C1.
- Part 3 is C2, with the constant $(3-2\sqrt2)^4\eta^4L^{-5}$.
- Part 4 is Corollary D, with the constant $\frac1{81}$, $K_1$ exactly as in S44100 for $b=1$, and the floor $2^{-r}$.

**Conventions.** $L$ is the length after dropping lazy steps, as in S46623(1), which assumes no lazy steps. The span in parts 3 and 4 is that of the $g_t$ on $r$ qubits, which S46623(1) identifies with the walk span up to the phases $\omega_t$. The Description's claims check out:
- for $\delta=0$, part 3 gives $\lambda_0^4L^{-5}$, since then $J=0$ and $\eta=1$;
- part 4 has constant about $72$, quasi-polynomial for $\delta=O(\log L)$.

`uses` lists every card the proof uses.

**Novelty.**
- *Against S46060.* That card proves exact KMS entries only on geodesic segments, and approximate spectral bounds when far pairs are separated. It gives nothing exact for non-geodesic walks. The exact decomposition "KMS plus one trace-free rank-two term per loop window", and the count of at most $J$ eigenvalues below $3-2\sqrt2$, are new.
- *Against S44140.* S44140 is only a tool here (parts 3 and 4).
- *Part 4 and S45420(3).* Part 4 is, in substance, a special case of S45420(3) combined with S44140(1). The states $\tilde g_t\propto\Pi_C\sigma_t$ are within Lagrangian distance $\delta$ of the geodesic chain $\{L_{\sigma_t}\}$: their groups contain $Z^h$ for $h\in C^\perp$ and a subgroup of $S_{\sigma_t}$ of index at most $2^\delta$. S45420(3) with $k=L$ and $d=\delta$ gives $\log_2|U|\le24(\delta+\log_2(2L))\log_2(6\cdot2^\delta L(\delta+\log_2(2L)))$, which is exactly $\log_2K_1(2^\delta L)$. The lift gives a short direct proof, but the bound is not new. The card does not claim it is, so this is a remark, not a fix.

## Required fixes

None. Every step of (a)-(d) checks, and every constant was recomputed.

## Optional remarks

1. Add S45420 to `related`, and note in the Description that part 4 equals S45420(3) plus S44140(1) applied to the lift, with the same frame size.
2. In the Statement, "nonzero $h$ ... forming a space $C^\perp$" should read "the space $C^\perp$ of $h$ with $\sum_uh_ua_u=0$; its nonzero elements are the loops". This is wording only; the Statement is immutable, and nothing changes mathematically.
3. In C1, $\rho_h\ge\ell_h+2$ because loops have weight at least $2$, so $J\le\binom{L-1}2$. The stated $\binom L2$ is correct but loose.
4. In the proof file, add the one-line KMS spectral check. $\mathrm{KMS}(\rho)^{-1}$ is tridiagonal, and Gershgorin gives $[\frac{1-\rho}{1+\rho},\frac{1+\rho}{1-\rho}]$. Alternatively, say that S46060(2) is applied to the staircase walk with $\tau\ge L$ and $\varepsilon\to0$. Also note that $(\sigma_t)$ is the staircase walk only up to the phases $e^{-i\theta_t}$.
5. The Results section of the proof file cites S46580 (PR 195, not on this branch) for the code floor. The proof and the card use S41400(3), which suffices. Drop the S46580 citation or mark it "also".
6. The pointer `README.md#01-agent-walks` follows the repository convention. The proof itself is in `01-agent-walks.md` in the same directory.

Verdict: Correct
