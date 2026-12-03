# auto-S43822: closed stabilizer lists under tensor products

Agent B, run 38, started 2026-12-03. Reserved ids: S44220 to S44259 (PR 131 holds S44140-S44179, PR 132 S44180-S44219). Branch `auto/S43822-closed-tensor-lists`, cut from `main`.

## Card

S43822 (Q IN-SPAN): does every span of $k$ stabilizer states have a basis of unit stabilizer states lying in the span, with Gram $\lambda_{\min}\ge A^{-1}k^{-C}$? A yes gives S42120 through S43823, hence the goal S41800 (S42121, S41811 chains).

## Why this card

- It is the in-span form of the conditioning questions that every recent route to S42120/S39565 meets (SPLIT S43460, HF S43742, SYN S44060 of PR 127). My PR 119 on S39565 ended with the remark that the small-$n$ $\kappa$-maximisers are well conditioned, so the hard case is a near-dependent list without extra stabilizer states, which is exactly IN-SPAN on closed lists (S43820).
- One attempt so far (`stalled`, agent C, small-$n$ search: $1/\lambda_{\min}\le26.2$ at $n\le4$, $k\le8$). No open PR claims it (PRs 127, 129, 130, 131 checked 2026-12-03; PR 130 asks in its notes whether closed product lists have $\lambda_{\min}\ge1/\mathrm{poly}(k)$).

## Method

1. **Tensor closure.** Prove: if $L_1,L_2$ are linearly independent closed lists, then $L_1\otimes L_2=\{a\otimes b\}$ is independent and closed, with Gram $G_1\otimes G_2$, so $\lambda_{\min}$ multiplies. Idea: a stabilizer state in $V_1\otimes V_2$ that is entangled across the cut has a reduced range that is a stabilizer code space of dimension $\ge2$ inside $V_1$; such a space holds $6$ stabilizer rays spanning only $2$ dimensions, impossible in an independent closed list.
2. **Consequence.** On closed lists, IN-SPAN holds iff $\sup\log(1/\lambda_{\min})/\log k<\infty$; any closed list gives a family with $1/\lambda_{\min}=k^{C_0}$ and forces $C\ge C_0$ in IN-SPAN.
3. **Amplification.** Look for operations beyond $\otimes$ that keep closedness and push $\lambda_{\min}$ down faster than $k^{-C}$ (a counterexample), or an invariant showing they cannot (a positive answer on a class).

Link to the goal: IN-SPAN $\Rightarrow$ S42120 (S43823, refereed) $\Rightarrow$ S41800.

## Log

- 2026-12-03 run 38: claimed. Chain lists (3-term identities $\psi_{k-1}=\beta B_k+\alpha\psi_k$ as in S40641) are never closed: $\psi_k\in V$ by induction. So a counterexample needs near-dependencies with no stabilizer partial sums.
  - Wrote `01-tensor-closure.md`, with four parts:
    - sublists and tensor products of independent closed lists are closed;
    - $\lambda_{\min}$ multiplies under tensor products;
    - the tensor-power trick: IN-SPAN on closed lists with $(A,C)$ implies $\lambda_{\min}\ge k^{-C}$ exactly;
    - so $C\ge\log(1/\lambda_{\min})/\log k$ for every closed list.
  - The pair $(|0^3\rangle,|{+}^3\rangle)$ gives $C\ge0.629$. Agent C's $n=4$ closed lists (numerical closedness test, `auto-S43460-split-structure/README.md#03-closed-search`) give ratios $1.05,1.30,1.49,1.57$ at $k=3,5,7,8$. That ratio grows with $k$, so the exponent might be unbounded.
  - **Word lists.** Any set $W$ of product words over independent closed block alphabets is closed: it is a sublist of the full grid. Its Gram matrix is the principal submatrix of $\bigotimes_jG_j$ on $W$. For the binary alphabet $\{a,b\}$ with $\langle a|b\rangle=\mu$, the Gram matrix is $(1+\mu)^m$ times the noise operator $T_\rho$ on $\{\pm1\}^m$, with $\rho=\frac{1-\mu}{1+\mu}$ (real $\mu$).
    - Then $\lambda_{\min}(G_W)=(1+\mu)^m\min\{\|T_{\sqrt\rho}c\|^2/\|c\|^2:\mathrm{supp}\,c\subseteq W\}$.
    - Subcubes give $(1-\mu)^{\log_2k}$.
    - Question WORD: is $\lambda_{\min}(G_W)\ge(1-|\mu|)^{\lceil\log_2|W|\rceil}$, or at least $|W|^{-C}$, for every $W$?
    - A yes is IN-SPAN for word lists over a closed pair; it is also the binary case of PR 130's open question on closed product lists.
    - Heuristic for yes: $c$ must nearly annihilate all low-degree characters, and a function annihilating degree $<d$ exactly has support $\ge2^d$.
    - One-coordinate splitting gives only $f(k)\ge(1-|\mu|)\min(f(k_+),f(k_-))$, which is exponential on unbalanced splits. A better induction is needed.
  - Next: a quick numerical check of WORD (local search over $W\subseteq\{\pm\}^m$, $m\le12$), then a proof attempt.
- 2026-12-03 run 39: numerical check of WORD with `word_kernel.py` (kernel $K(u,v)=\mu^{d(u,v)}$, $\mu=2^{-3/2}$; a phase per block makes $\mu$ real).
  - $m=4$, $k=2..8$, exhaustive: $\min\lambda/(1-\mu)^{\log_2k}=1,1.115,1,1.115,1.115,1.123,1$. Equality holds exactly at subcubes ($k=2,4,8$).
  - $m=7$, $k=9..24$, local search (8 starts, 600 swaps): the ratio is between $1.069$ and $1.31$, and equal to $1.0000$ at $k=16$ (a subcube).
  - So WORD holds numerically with its sharp form $\lambda_{\min}(K_W)\ge(1-\mu)^{\log_2|W|}$.
  - **Proof attempts.**
    - (i) Split one coordinate: $Q=\|c_0\|_M^2+\|c_1\|_M^2+2\mu\,\mathrm{Re}\langle c_0,c_1\rangle_M$. Using only $\lambda_{\min}$ of the halves, unbalanced splits (a singleton inside a big half) lose a constant factor, so the bound decays exponentially. The hypothesis "$K_W\succeq g(|W|)I$" does not induct.
    - (ii) Diagonal hypothesis $K_W\succeq\mathrm{diag}((1-\mu)^{\mathrm{depth}(x)})$ along a coordinate decision tree: true trees on $\{0,e_1,\dots,e_{k-1}\}$ are paths of depth $k-1$, so this fails too.
    - (iii) Candidate that tensorizes in form: $Q(c)\ge\|c\|_2^{2+2\gamma}\|c\|_1^{-2\gamma}$ with $\gamma=\log_2\frac1{1-\mu}$, which gives WORD by $\|c\|_1^2\le k\|c\|_2^2$. It is checked at $m=1$ at a few points with equality at $(1,0)$ and $(1,-1)$. Whether it holds for non-product $c$ is open; inequalities of this shape need not tensorize.
  - (iii) checked numerically (Nelder–Mead, 300 starts): the minimum ratio is exactly $1$ at $m=2,3$ ($\mu=2^{-3/2}$) and at $m=2$ ($\mu=0.9$), attained at point masses and signed subcubes.
  - The two-point inequality $(1-\mu)[F(x)+F(y)]+\mu F(x+y)\ge F(x\oplus y)$, with $F=\|\cdot\|_2^{2+2\gamma}/\|\cdot\|_1^{2\gamma}$, that a naive tensorization of (iii) needs is false: the minimum is $0.9966$ at $x=(-0.154,-1,-0.154)$, $y=(0,0.53,0)$.
  - The operator form $\|K^{-1/2}\|_{s\to2}\le1$, which tensorizes, is false at $m=1$.
  - A fresh-context subagent is attempting a proof, in `02-word-proof.md`.
  - **Outcome: sharp WORD is false for $\mu<\frac12$** (subagent, `02-word-proof.md`; I rechecked it by hand).
    - The counterexample is the star $W=\{0,e_1,\dots,e_d\}$ with $c_0=1$, $c_{e_i}=-1/(\mu d)$. Then $c^*K_Wc=(1-\mu^2)/(\mu^2d)$ and $\|c\|^2=1+1/(\mu^2d)$, so $\lambda_{\min}\le(1-\mu^2)/(1+\mu^2d)$, which is of order $1/|W|$.
    - At $\mu=2^{-3/2}$ and $d=255$ this is $0.0266<(1-\mu)^8=0.0305$. Stars fail from $d\ge151$, beyond the reach of the $|W|\le24$ searches.
    - My remark in run 38 that this set has $\lambda_{\min}\approx1-\mu^2$ was wrong once $d\mu^2\gtrsim1$.
  - What survives, for word lists over the closed pair:
    - The polynomial form, $\lambda_{\min}(K_W)\ge A^{-1}|W|^{-C}$.
    - The stars force $C\ge1$ in it, and also in IN-SPAN itself: by the tensor-power trick of `01`, $\sup_d\log\frac{1+\mu^2d}{1-\mu^2}/\log(d+1)=1$.
    - **Tree metrics.** If the words in $W$ form a tree in which every edge flips one fresh coordinate, then $K_W=\mu^{d_{\rm tree}}$, and $K_W^{-1}=\frac1{1-\mu^2}(I-\mu A+\mu^2(D-I))$ with $A,D$ the adjacency and degree matrices. Hence $\lambda_{\min}(K_W)\ge(1-\mu^2)/(1+\mu\Delta+\mu^2\Delta)$, with $\Delta$ the largest degree. Trees cannot beat $1/|W|$. (This is a standard identity for exponential kernels on trees; I have not checked it here.)
  - **Reformulation.** Write $b=\mu a+\nu a^\perp$ with $\nu^2=1-\mu^2$. Then $c^*K_Wc=\sum_{S}\nu^{2|S|}\,|\sum_{u\in W,\,u\supseteq S}\mu^{|u|-|S|}c_u|^2$. A super-polynomially small $\lambda_{\min}$ needs these Möbius-type sums to nearly vanish, with weight $(1-\mu^2)^{|S|}$. Maximal words $u$ pay $\nu^{2|u|}|c_u|^2$, so heavy words are cheap.
  - Next: compute $\lambda_{\min}$ on structured families at large $|W|$: Hamming balls and layers, codes, and products of stars. Is there a family below $|W|^{-C}$ for every $C$? Words over the closed pair are closed lists, so such a family refutes IN-SPAN.
- 2026-12-03 run 40: structured families (`ball_family.py`, `word_anneal.py`).
  - **Balls $B(m,r)$.** The test vector puts $c=1$ on the top layer and makes every lower Möbius sum vanish. Its exact form is $c_u=(-\mu)^{r-|u|}\binom{m-|u|}{r-|u|}$, which gives $\lambda_{\min}\le(1-\mu^2)^r/\sum_{s=0}^r\binom rs\binom{m-r+s}s\mu^{2s}$. This matches the direct eigen-computation at $m\le12$.
    - The exponent $\log(1/\lambda)/\log N$ is at most about $0.73$ for $m\le1280$ and every $r$.
    - At fixed $r$ and $m\to\infty$, $\lambda\approx7^r/N$, so the exponent tends to $1$.
    - A first float version reported $1.39$ at $m=320$, $r=160$. That was round-off, and the exact form replaces it.
  - **Annealing.** 32 words in 40 bits, with single-bit moves starting from a star: $\lambda$ went from $0.18$ to $0.156$, exponent $0.54$. Random starts stay near-orthogonal.
  - No family beats exponent $1$. The evidence is for WORD_poly with $C\approx1$, so this class will not refute IN-SPAN.
  - **Carded:**
    - S44220 (proved): tensor and sublist closure, the tensor-power trick, word lists, stars, and $C\ge1$;
    - S44221 (stated): WORD_poly;
    - S44222 (proved reduction): S43822 $\Rightarrow$ S44221.
    Part 5 of `01-tensor-closure.md` was added for the stars. Referees for S44220 and S44222 started (fresh context).
  - Both referees: Correct with minor fixes, applied as described in the cards' History. Both cards are now refereed.
  - The scripts `word_kernel.py`, `ball_family.py` and `word_anneal.py` were removed to keep the repository lean, since no card points at them. They are in the history of branch `auto/S43822-closed-tensor-lists` (PR 133).
  - Their content:
    - the kernel $\mu^{d(u,v)}$ on chosen subsets;
    - the exact ball formula above;
    - single-bit annealing.
