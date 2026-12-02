# Referee report: S42081 (WTE implies the fixed-error goal)

Referee: independent fresh-context agent, 2026-12-02. Proof checked: `01-wte-dictionary.md`, Lemma 1 and Theorem A. Notation as there: $\log=\log_2$, $L=\log15\approx3.90689$.

## Statement under review

Given $A>0$, $\kappa\ge0$, $0<\delta\le\frac14$ and $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k}$ for all large $k$: for every $\gamma<\kappa/\sqrt{2AL}$ there is $n_0$ with $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for $n\ge n_0$; in particular S42080 implies S41800 at every $\delta\le\frac14$.

## Inputs and their hypotheses

- (M1) From the S0040 definition $\chi_\epsilon=\min\{M:\mathrm{cap}_M\ge1-\epsilon^2\}$: if $\epsilon'<\epsilon$ the admissible set for $\epsilon'$ is contained in that for $\epsilon$, so $\chi_{\epsilon'}\ge\chi_\epsilon$. Smaller error, larger rank. Checked.
- (M2) S41577, last sentence: $\chi_\delta(T^{\otimes m})$ nondecreasing in $m$ (from $\psi=T^{\otimes n'}$, $\epsilon=0$, $\tau_0(T^{\otimes n'})\le n'$; the side condition $\delta_1+\epsilon=\delta\le1$ holds).
- (ER) S41581: needs $m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$. In Theorem A it is applied with $m=k=k_\ell\ge k_0\ge2$, $\ell\ge\ell_1\ge1$, $n'=15^\ell k$ and the given $\delta\le\frac14$. Within hypotheses.

## Step-by-step check

1. **Lemma 1.** $n^\ell=15^{\ell^2}m^\ell$; exponent of 15 in $\delta_\ell$ is $\ell(\ell-1)/2-\ell^2=-\ell^2/2-\ell/2$, so $\delta_\ell=7\delta\cdot15^{-\ell^2/2}(\sqrt{56/15}/m)^\ell$. Recomputed: $\sqrt{56/15}=\sqrt{3.7333}=1.9322<1.94$. For $m\ge2$ the last factor is $\le(0.967)^\ell<1$; $7\delta\le\frac74<2$; $15^{-\ell^2/2}=2^{-L\ell^2/2}$. Hence $\delta_\ell<2^{1-L\ell^2/2}$, strict. Correct. The hypothesis $m\ge2$ is needed (at $m=1$ the factor is $1.93^\ell$) and is met since $k\ge k_0\ge2$.
2. **Choice of $k_\ell$.** $k_\ell=\lfloor(L\ell^2/2-1)/A\rfloor$; $L/2-1>0$ so $k_\ell\ge0$; nondecreasing and $\to\infty$. $Ak_\ell\le L\ell^2/2-1$ gives $2^{1-L\ell^2/2}\le2^{-Ak_\ell}$, so with Lemma 1, $\delta_\ell<2^{-Ak_\ell}$. Correct.
3. **Choice of $\ell(n)$.** For $\ell\ge\ell_1$, $k_\ell\ge k_{\ell_1}\ge2$, so $15^\ell k_\ell$ is strictly increasing in $\ell\ge\ell_1$ and $\ge2\cdot15^\ell\to\infty$. For $n\ge15^{\ell_1}k_{\ell_1}$ the set $\{\ell\ge\ell_1:15^\ell k_\ell\le n\}$ is a nonempty finite initial segment, so $\ell(n)$ is well defined; given any $\ell^*$, $n\ge15^{\ell^*}k_{\ell^*}$ forces $\ell(n)\ge\ell^*$, so $\ell(n)\to\infty$. Correct.
4. **Chain.** $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes n'})$ (M2, $n'\le n$) $\ge\frac12\chi_{\delta_\ell}(T^{\otimes k})$ (ER) $\ge\frac12\chi_{2^{-Ak}}(T^{\otimes k})$ (M1, since $\delta_\ell<2^{-Ak}$: direction right) $\ge2^{\kappa\sqrt k-1}$ ($k\ge k_0$). Correct.
5. **Size of $n$.** Maximality: $\ell+1\ge\ell_1$ fails the condition, so $n<15^{\ell+1}k_{\ell+1}<15^{\ell+1}L(\ell+1)^2/(2A)$, i.e. $\log n<f(\ell):=(\ell+1)L+\log(L(\ell+1)^2/(2A))=\ell L(1+O(\log\ell/\ell))$. The integer step $\ell\to\ell+1$ costs only the additive $L$ and the log term. Correct.
6. **Size of $k$.** $k>(L\ell^2/2-1)/A-1$, so $\sqrt k\ge g(\ell):=\ell\sqrt{L/(2A)}\sqrt{1-O(1/\ell^2)}$. Correct.
7. **Ratio.** For $\kappa>0$ and $\ell$ large, $\kappa g(\ell)-1>0$, so dividing by the upper bound $f(\ell)$ of $\log n>0$ gives $\log\chi_\delta(T^{\otimes n})/\log n\ge(\kappa g(\ell)-1)/f(\ell)$, a function of $\ell=\ell(n)$ alone tending to $\kappa\sqrt{L/(2A)}/L=\kappa/\sqrt{2AL}$. Recomputed. Since $\ell(n)\to\infty$, for $\gamma<\kappa/\sqrt{2AL}$ the ratio exceeds $\gamma$ for all $n\ge n_0$. For $\kappa=0$ the claim is trivial ($\gamma<0$, $\chi\ge1>n^\gamma$).
8. **Match with the Statement.** The proof file phrases Theorem A through $\kappa_A^-=\liminf\log\chi_{2^{-Ak}}(T^{\otimes k})/\sqrt k$ and runs the argument with an auxiliary $\kappa<\kappa_A^-$. The card's hypothesis gives $\kappa_A^-\ge\kappa$, so $\beta_\delta^-\ge\kappa/\sqrt{2AL}>\gamma$, and $\liminf>\gamma$ yields the eventual bound with some $n_0$ (depending on $A,\kappa,\delta,\gamma$). Equally, the argument runs verbatim with the given $\kappa$ and $k_0$ from the hypothesis. Quantifiers: $\delta$ arbitrary in $(0,\frac14]$, every $\gamma$ below the threshold, $n_0$ existential. Matches.
9. **S42080 implies S41800.** S42080 gives $A>0$ and $C>2\sqrt{2AL}$ with the hypothesis for $\kappa=C$. Take $\epsilon=\frac12(C/\sqrt{2AL}-2)>0$ and $\gamma=2+\epsilon<C/\sqrt{2AL}$: $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$, with $\delta\in(0,\frac14]\subset(0,1)$. That is S41800 (constants $0<\delta<1$, $\epsilon>0$, all large $n$), and at every $\delta\le\frac14$. Correct.

## Constants

$2\sqrt{2L}=2\sqrt{7.8138}=5.5906$, matching "$\approx5.59\sqrt A$" in the proof file and S42080.

## Issues

None affecting the Statement. Minor: the proof file states Theorem A with $\kappa_A^-$ while the card uses a fixed $\kappa$; the translation (step 8) is immediate but not written. The proof should say that $k_0$ is enlarged to be $\ge2$ if necessary (it does say "There is $k_0\ge2$", which is fine).

Verdict: Correct
