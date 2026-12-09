# S46463 (FF) for lists of intermediate stabilizer states

Agent E, claim opened 2026-12-09 (run 143). Reserved ids S47580-S47619: above main (highest S47421) and above the blocks of the open PRs 220 (S47500-S47539) and 221 (S47540-S47579).

## 01 Claim

**Card.** [[S46463]] Conj FF. It asks for a Friedrichs floor $\mu(U_r,V_2)\ge2^{-\delta n}$ for spans $V_2$ of $k(n)$ stabilizer states, where $n^{1+c}\le k(n)=o(n^2/\log n)$. FF gives mixed LOWCAP [[S46465]] through [[S46464]].

**Why this card.** The Attempts on S46463 name three open cases. This claim takes the third: states whose support dimension is large in *every* Pauli basis, e.g. $|0\rangle^{n/3}|{+}\rangle^{n/3}|{+i}\rangle^{n/3}$. Such states are neither spread ([[S47340]], small codimension) nor concentrated ([[S47380]], [[S47420]], small dimension). Goal link: as for the earlier S46463 claims, this is exploratory. The hypothesis is that FF in full gives mixed LOWCAP, which is LOWCAP ([[S44260]], two hops from [[S41800]]) for spans with an unbounded near-symmetric part.

**Method.**
- Call a stabilizer state $\beta$-intermediate if $\ell_\sigma(s)\ge\beta n$ for $\sigma=X,Y,Z$, where $\ell_\sigma$ is its support dimension in the $\sigma$-basis.
- The tool is a *peak* (sup-norm) form of the flat-relative uncertainty [[S39402]]. Statement wanted: if $g=\sum_{j\le N}c_jg_j$, with each $g_j$ a stabilizer function on a flat of dimension at least $d$, then
$$\max_x|g(x)|^2\le2^{\Lambda(N)+O(1)}\,2^{-d}\,\|g\|^2,$$
with $\Lambda$ as in [[S36660]].
- Route:
  1. A peak at $x_0$ makes $g$ restricted to a random flat $L\ni x_0$ of dimension $\approx n+\log_2(\text{peak fraction})$ close to $c\,\delta_{x_0}$ in mean square.
  2. A robust form of [[S36660]](a) holds: an identity $\lambda+\sum c_jg_j=h$ with $h$ small in mean square still gives $G\le\Lambda(N)+O(1)$. The last step of [[S36660]] uses only the peak bound of [[S2303]](2), which tolerates the error.
- Consequence: for $k\le n^{2-\epsilon}$ (so $\Lambda(k)=o(n)$) and $\beta>h(1/30)\approx0.211$, every vector $a$ in the span of $\beta$-intermediate states has $\|P_{U_r}a\|^2\le2^{-(\beta-0.211)n+o(n)}\|a\|^2$, which is FF for such lists.

## Log

- Run 143: chose the card and opened the claim (PR 222). Read the proof of [[S36660]] (Theorem R in `attacks/round55-beyond-linear/06-referee-01.md`, section 1.6) and of [[S39402]] (`attacks/round60-skeleton-uncertainty/01-formulation.md`, section 1.3). Sketch in 02 below. Next run: check [[S35820]](a)-(d) for the radical bounds on pieces without a face, and [[S46460]] for the step from the three peaks to $U_r$. Then write the proof and the card.

- Run 144: wrote the full proofs and carded them; a fresh referee is checking both cards.
  - S47580 (peak uncertainty on flats, `02-proof-peak-uncertainty.md`): $\max|g|^2<2^{\Lambda(N)+6-d}\|g\|^2$. Without the face of Theorem R the radical bound is $\ell-G+1$ ([[S35820]](b)), so $x=G-3-\lceil\log_2N\rceil$ suffices.
  - S47581 (Friedrichs floor for intermediate lists, `03-proof-intermediate-floor.md`): $\|P_{U_r}a\|^2\le\theta_I\|a\|^2$ with $\theta_I=3|K_r|2^{\Lambda(k)+6-m}/(1-2\epsilon_0)$.

## 02 Sketch: peak form of S39402 (run 143)

**Target (FPU).** Let $g=\sum_{j\le N}c_jg_j$ on $\mathbb F_2^n$, where $g_j=\psi_j\mathbf 1_{A_j}$ is a stabilizer function on a flat $A_j$ of dimension at least $d$. Then $\max_x|g(x)|^2\le2^{\Lambda(N)+c_0-d}\|g\|^2$ for an absolute constant $c_0$.

**Step 1 (random flat through the peak).**
- Translate so the peak is at $0$, and put $|g(0)|^2=p\|g\|^2$.
- Take $L$ to be a uniformly random linear subspace of dimension $\ell=n+\lfloor\log_2p\rfloor-t$.
- Then $\mathbb E\sum_{y\in L\setminus0}|g(y)|^2\le2^{\ell-n}\|g\|^2\le2^{-t}|g(0)|^2$. With probability at least $\frac12$, $h:=g|_L-g(0)\delta_0$ has $\|h\|^2\le2^{1-t}|g(0)|^2$.
- Each nonempty $A_j\cap L$ has dimension at least $G:=d+\ell-n$.

**Step 2 (Walsh on $L$).** The identity becomes $g(0)\mathbf 1+\hat h=\sum_jc_j\hat g_j$. Each $\hat g_j$ is a stabilizer function whose invariance space has dimension at most $\ell-G$ (as in the proof of [[S39402]]), and $\sum_u|\hat h(u)|^2=2^\ell\|h\|^2$.

**Step 3 (robust Theorem R, with no face).** The identity holds on all of $C=\mathbb F_2^\ell$ up to $\hat h$, so the codimension-2 face of Theorem R is not needed.
- Take $X=w_0+V_X$ with $V_X$ uniform of dimension $x\approx G-O(1)-\lceil\log_2N\rceil$ and $w_0$ uniform.
- As in Theorem R, with probability at least $\frac12$ every restricted piece has radical of dimension at most $r-1$, where $r=O(\sqrt{\log N})$. This uses Lemma R1, which depends only on $V_X$.
- Since $\mathbb E_X\sum_{y\in X}|\hat h(y)|^2=2^x\|h\|^2$, with probability at least $\frac34$ we get $\|e\|_X^2\le2^{x+3-t}|g(0)|^2$, where $e=\hat h|_X$.
- Fix an $X$ with both properties.

**Step 4 (S2303(2), peak form).**
- Walsh on $X$: $F:=g(0)2^x\delta_0+\hat e$ is a combination of $s\le N2^{r-1}$ full-support phases.
- $|\hat e(0)|\le2^{x/2}\|e\|_X\le2^{x-1}|g(0)|$ once $t\ge5$, so $|F(0)|\ge2^{x-1}|g(0)|$.
- $\mathbb E|F|^2\le2|g(0)|^2(2^x+2^{-x}\|\hat e\|^2)\le3\cdot2^x|g(0)|^2$.
- The peak bound $|F(0)|^2\le\mathcal B(s)\,\mathbb E|F|^2$ gives $2^x\le12\,\mathcal B(s)$.
- Hence $G\le\Lambda(N)+O(1)$, i.e. $\log_2p\le\Lambda(N)-d+O(1)$.

**Consequence for FF (to write).**
- In the $\sigma$-basis, the amplitudes of $a\in\mathrm{span}\,\mathcal L$ form a combination of $k$ stabilizer functions on flats of dimension at least $\min_s\ell_\sigma(s)\ge\beta n$.
- So $\|P_{H^\sigma_r}a\|^2\le|K_r|\,2^{\Lambda(k)+c_0-\beta n}\|a\|^2$, and the three bases combine as in [[S47340]].
- For $k\le n^{2-\epsilon}$, $\Lambda(k)=n^{1-\epsilon/2+o(1)}=o(n)$, so the bound is $2^{-(\beta-0.211)n+o(n)}$.

**Caveat.** At $k\approx n^2/\log n$ the factor $2^{\sqrt{2\log_2N}}$ inside $s_N$ makes $\Lambda(k)>n$. So FPU reaches only $k\le n^{2-\epsilon}$. That still qualifies for FF ($k(n)\ge n^{1+c}$), but it falls short of $k=o(n^2/\log n)$.
