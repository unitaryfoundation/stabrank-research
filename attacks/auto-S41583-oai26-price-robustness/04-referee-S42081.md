# Referee report: S42081 (WTE implies the fixed-error goal)

Referee: fresh-context subagent, 2026-12-02. Proof checked: `01-wte-dictionary.md`, Lemma 1 and
Theorem A. Inputs taken as given: S0001, S0040 (definition of $\chi_\delta$), S41577, S41581.
Notation: $L=\log_215$.

## Statement checked

Given $A>0$, $\kappa\ge0$, $0<\delta\le\frac14$ and $\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k}$ for
all large $k$: for every $\gamma<\kappa/\sqrt{2AL}$, $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for all large
$n$; and S42080 implies S41800 at every $\delta\le\frac14$.

## Step-by-step check

1. **(M1), direction.** By S0040, $\chi_\epsilon=\min\{M:\mathrm{cap}_M\ge1-\epsilon^2\}$. A larger
   $\epsilon$ weakens the constraint, so $\chi_\epsilon$ is nonincreasing in $\epsilon$: smaller error,
   larger rank. Theorem A uses $\delta_\ell<2^{-Ak}\Rightarrow\chi_{\delta_\ell}\ge\chi_{2^{-Ak}}$. Right way round.
2. **(M2).** Last sentence of S41577 (with $\epsilon=0$, $\psi=T^{\otimes n'}$, $\tau_0\le n'$), valid for
   $\delta\le1$. Used as $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes n'})$ for $n'\le n$. Correct.
3. **(ER).** Matches the Statement of S41581 verbatim: $m,\ell\ge1$, $n=15^\ell m$, $0<\delta\le\frac14$.
4. **Lemma 1, recomputed.** $n^\ell=15^{\ell^2}m^\ell$; the exponent of $15$ in $\delta_\ell$ is
   $\ell(\ell-1)/2-\ell^2=-\ell^2/2-\ell/2$, so
   $\delta_\ell=7\delta\cdot15^{-\ell^2/2}(\sqrt{56/15}/m)^\ell$. $\sqrt{56/15}=\sqrt{3.7333}=1.9322<2\le m$,
   so the last factor is $<1$ for $\ell\ge1$; $7\delta\le\frac74<2$. Hence
   $\delta_\ell<2\cdot15^{-\ell^2/2}=2^{1-L\ell^2/2}$, strictly. The hypothesis $m\ge2$ is needed
   ($m=1$ would leave a factor up to $1.93^\ell$) and is supplied ($k\ge k_0\ge2$).
5. **$k_\ell$.** $k_\ell=\lfloor(L\ell^2/2-1)/A\rfloor$ is nondecreasing and $\to\infty$; the floor gives
   $Ak_\ell\le L\ell^2/2-1$, i.e. $2^{1-L\ell^2/2}\le2^{-Ak_\ell}$. For $\ell<\ell_1$ it may be $\le0$, but
   only $\ell\ge\ell_1$ is used, where $k_\ell\ge k_{\ell_1}\ge k_0\ge2$. So S41581 ($m=k\ge1$) and
   Lemma 1 ($m\ge2$) both apply, and the hypothesis on $\chi_{2^{-Ak}}$ applies at $k\ge k_0$.
6. **$\ell(n)$ well defined, $\to\infty$.** For $\ell\ge\ell_1$, $15^\ell k_\ell$ is strictly increasing
   (positive nondecreasing $k_\ell$, strictly increasing $15^\ell$) and unbounded, so for
   $n\ge15^{\ell_1}k_{\ell_1}$ the admissible set is a nonempty finite interval $\{\ell_1,\dots,\ell(n)\}$.
   For any $\ell^*\ge\ell_1$, $n\ge15^{\ell^*}k_{\ell^*}$ forces $\ell(n)\ge\ell^*$. Correct.
7. **Chain.** $\chi_\delta(T^{\otimes n})\ge\chi_\delta(T^{\otimes n'})\ge\frac12\chi_{\delta_\ell}(T^{\otimes k})
   \ge\frac12\chi_{2^{-Ak}}(T^{\otimes k})\ge2^{\kappa\sqrt k-1}$, with $n'=15^\ell k\le n$. Each step checked
   against items 1-5.
8. **Integer step $\ell\to\ell+1$.** Maximality: $n<15^{\ell+1}k_{\ell+1}$, and
   $k_{\ell+1}\le(L(\ell+1)^2/2-1)/A<L(\ell+1)^2/(2A)$. So
   $\log n<(\ell+1)L+\log(L(\ell+1)^2/(2A))=\ell L\,(1+O(\log\ell/\ell))$. The step costs a factor
   $1+o(1)$ in $\log n$, as required.
9. **Lower bound on $k$.** $k\ge(L\ell^2/2-1)/A-1$, so $\sqrt k\ge\ell\sqrt{L/(2A)}\,(1-o(1))$.
10. **Ratio.** For $\kappa>0$ and large $\ell$ the numerator $\kappa\sqrt k-1$ is positive, so dividing by
    the upper bound for $\log n$ is legitimate:
    $\log\chi_\delta(T^{\otimes n})/\log n\ge(\kappa\ell\sqrt{L/(2A)}(1-o(1))-1)/(\ell L(1+o(1)))$, a
    function of $\ell=\ell(n)$ alone, tending to $\kappa\sqrt{L/(2A)}/L=\kappa/\sqrt{2AL}$. Since
    $\ell(n)\to\infty$, for $\gamma<\kappa/\sqrt{2AL}$ there is $\ell^*$ beyond which the bound exceeds
    $\gamma$, and $n_0=15^{\ell^*}k_{\ell^*}$ works. For $\kappa=0$, $\gamma<0$ and $\chi\ge1\ge n^\gamma$.
11. **Card versus file.** The file proves $\beta_\delta^-\ge\kappa_A^-/\sqrt{2AL}$; the card's hypothesis
    gives $\kappa_A^-\ge\kappa$, and $\beta_\delta^->\gamma$ means $\chi_\delta(T^{\otimes n})\ge n^\gamma$ for
    large $n$. The proof also runs directly with the card's $\kappa$. Quantifiers match.
12. **S42080 implies S41800.** S42080 gives $A$, $C>2\sqrt{2AL}$ and the hypothesis with $\kappa=C$.
    Take $\epsilon=\frac12(C/\sqrt{2AL}-2)>0$ and $\gamma=2+\epsilon<C/\sqrt{2AL}$: then
    $\chi_\delta(T^{\otimes n})\ge n^{2+\epsilon}$ for large $n$, at any $\delta\in(0,\frac14]$. S41800 asks for
    some $0<\delta<1$ and $\epsilon>0$; $\delta=\frac14$ qualifies. Correct.
13. **Constant.** $2\sqrt{2\log_215}=2\sqrt{7.8138}=5.5906$, matching "$\approx5.59\sqrt A$".

## Errors and gaps

None affecting the Statement. Minor: in the proof file, "$\kappa_A^-=0$: nothing to prove" relies on
$\beta_\delta^-\ge0$ (ranks $\ge1$), which is stated. The card's `uses` correctly lists S41577 (for M2).

Verdict: Correct
