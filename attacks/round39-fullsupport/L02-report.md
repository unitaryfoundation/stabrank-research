# L02 report: Gram matrices and additive structure (round 39)

Files: `L02-note.md` (all proofs), `cards-L02/` (S4460-S4468, nine cards, status proved, id S4469 unused).

No bound beyond $n^2/\log n$ was obtained, and $\log_2\mathcal B(s)\le s^{1/2-\epsilon}$ was not reached. The main result is negative and decides the line: the Gram route through $\lambda_{\min}$ is dead, even on Sidon spectra.

## Main findings

**1. Yes: $\lambda_{\min}$ can be exponentially small, on a Sidon spectrum (S4461).** On $\mathbb F_2^L$ let $B_k=i^{x_1+\dots+x_{k-1}-x_k}$. These are $L$ orthonormal linear $\mathbb Z_4$ phases. From $1=\alpha i^x+\beta(-i)^x$, $\alpha=\frac{1-i}2$, $\beta=\frac{1+i}2$, iterated,
$$1=\alpha^L\,i^{x_1+\dots+x_L}+\beta\sum_k\alpha^{k-1}B_k.$$
So the constant is $2^{-L/2}$-close to their span. For $F=(1,B_1,\dots,B_L)$, $s=L+1$: exactly $\lambda_{\min}=1-\sqrt{1-2^{-L}}\le2^{-(s-1)}$, yet the span has an orthonormal basis of phases, so $K\equiv s$. The spectrum is a Sidon set in $\mathbb Z_4^L$. There is a real version from $\sum_{a,b}(-1)^{(u+a)(v+b)}=2$: $s=3L+1$ phases on $2L$ bits, $\lambda_{\min}\le4^{-L}/(2-4^{-L})$, $K\equiv s$, Sidon.

Consequences:

- Fact 5 of the brief ("only additive structure makes $G$ ill-conditioned") is false.
- The inference $n\le\log_2(s/\lambda_{\min})$ can never beat a linear bound uniformly. A quadratic result already needs $\log_2(1/\lambda_{\min})\lesssim\sqrt s$, which fails. So additive energy, BSG and PFR cannot help through $\lambda_{\min}$.
- General bound (S4462): $\lambda_{\min}\ge(16s)^{-(s-1)}$. So $\log_2(1/\inf\lambda_{\min})$ lies between $s-1$ and $(s-1)\log_2(16s)$.

**2. The right object is the peak kernel (S4460).** $K_V(x)=\sum_i|e_i(x)|^2$ for an orthonormal basis of $V$. It equals $\mathbf 1^TG^{-1}\mathbf 1$ for phases normalised at $x$, depends only on the span, averages to $\dim V$, and has the dual form $K=\min\{\|h\|^2:\langle h,g\rangle=g(x_0)\ \forall g\in V\}$. $\delta_{x_0}\in V$ iff $K_V(x_0)=2^n$. Two phases: $K\le4$.

**3. Exact calculus of $K$.**

- Sums over independent blocks add ($K_1+K_2-1$), tensors multiply (S4464). So sunflowers have $K\le3s-2$ for any ranks and overlaps. With the constant in the list their $\lambda_{\min}$ is $O(1/s)$, so this is also not visible to Gram.
- Down-sets of product phases (S4464): $K=\sum_{T\in\Delta}\prod_{i\in T}\kappa_i\le\#\{(A,B)\in\Delta^2:A\cup B\in\Delta\}\le s^2$, equal to $s^2$ only on the cube (tower). This interpolates star and tower exactly.
- Coset fibres (S4463): for $S=\bigcup_{t\le K'}\theta_tH$, $G$ is a direct sum over fibres of $Q$, and $K=\nu(F)^{-1}\times$(a $K'$-term peak on the fibre $F$). For an independent group $H\cong\mathbb Z_2^a\times\mathbb Z_4^b$: $\lambda_{\min}=|H|\min\nu\ge2^{-a-b}$, $K\le2^{2a+3b}$.
- Three real phases: $K\le7$, sharp (S4468). Sharp values for $s=1,2,3$ are $1,4,7$.

**4. Replacing code merging, partly (S4465).** For a block-additive cluster, in particular a sunflower with $q$ petals, plus a list $R$ of $r$ other phases:
$$K\le2^{\dim Y_0}+4q^2\mathcal B_{\mathrm{DP}}(t+r),$$
where $Y_0$ is the uncovered part and $t$ the phases per block. For $\delta_0$ with $Y_0\ne\mathbb F_2^n$, the petals contribute only $2\log_2q$ to $n$, against $(2s)^{2q}$ in S2300: the quadratic count must be paid by $R$.

**5. Isotropy (S4466).** If all ratios are characters on a subspace of codimension $t$, then $K\le2^ts$. This is tight on the tower and costs $2|I|$ for a common-factor cluster. Also: $S$ in $K'$ cosets of a real $H$ of rank $r$ gives $Q(\lceil(n-2r)/(r+1)\rceil)\le K'$. With PFR (quoted), a decomposition of $\delta_0$ with $s=n^{O(1)}$ has doubling $\ge n^{1/6-o(1)}$.

**6. Additive energy (S4467).** $K=E/s$ exactly on groups, $s=3$ and sunflowers, which suggests $K\le E/s$ (it would give $Q(n)\ge2^{n/2}$). This is false, and also $K\ne O(E/s)$: take a small cube plus many singletons. $K$ is monotone in $S$ and $E/s$ is not.

## What failed and why

- **$\lambda_{\min}$, moment and angle tests.** The $\mathbb Z_4$ chain defeats each. $G-I$ is an arrow matrix of norm $\sqrt{1-2^{-L}}$. The clusters $\{1\}$, $\{B_k\}$ have $\rho^2=1-2^{-L}$, so Lemma 1.1(f) gives about $(L+1)2^{L+1}$, while the truth is $L+1$. Tight configuration: the chain.
- **BSG/PFR.** The collapse onto an isotropic subspace loses a factor $r+1$ in $n$, and BSG controls only a subset. Tight at the level of $d$: the elliptic form on 4 bits.
- **Fibres.** After a group is paid for, a peak bound on a quadratic variety is needed. None is known beyond restriction to flats.
- **Iterating S4465.** After one step the survivors are truncated to hyperplanes that destroy block structure. If blocks survived, the count would give $n\lesssim(s/q)\log q$. On the tower the cluster has only $q=\log_2s$.
- **Block induction for non-down-sets.** It gives $K\le\frac43(K_0+K_1+\sqrt{K_0K_1})$, exact on cubes and lossy otherwise.

## Most promising next step

Stop bounding $G$. Work with dual certificates $h$ for $K$ (S4460(d)). The next test is Q1 of the note: for arbitrary $S$ in the tower model, where $G_{ab}=(-\frac12)^{|a+b|}$ is a Riesz-product measure, is $K\le|S|^2$? More generally, is the sharp constant the down-set count $N^*(s)$ for all lists? This is a clean finite problem. A computation for small $s$ would settle or kill it cheaply, before any attempt at a proof. The general form implies $Q(n)\ge2^{n/2}$, since $N^*(s)\le s^2$. The weaker Q2, $K=O(s)$ on Sidon spectra, is the natural first theorem.

Note on the goal (brief, Fact 7): all of this concerns computational-basis $\mathrm{fs}$, and gives nothing for $\chi$.
