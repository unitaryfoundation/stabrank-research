# Referee Q15, group P08

Independent referee of the proofs in `attacks/round38-prove/P08-note.md`. Verdicts were fixed from the cards and the note; the History of each card was read only afterwards. No script was run; all arithmetic below was redone by hand.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S3444 | Minor | yes | Every inequality holds: S3421(2) with S4391 gives $n\le4\sqrt{sL_s}$; split at $s=2n^2$ gives $1/32$. Three citations in the sealed prose are wrong; repair in Notes. |
| S4390 | Correct | yes | Corner, derivative, $f'$, maximizer, closed form, values and the jump $8/\ln2$ all rederived; $\beta(c_M^*)=0.298809$ recomputed two ways. |
| S4391 | Correct | yes | Every step of the arithmetic lemma and both induction branches rechecked, also at $t=1,2,3,9$; unified recursion matches S3420(2), S3421(1) verbatim. |
| S4392 | Minor | yes | All four clauses hold; all binomials and both chains recomputed. Note's intermediates for $\beta(\frac13)$ are wrong from the fifth decimal; true value $0.2864998$ still rounds to $0.28650$. |
| S4393 | Correct | yes | Gauss-sum reduction to $\mathrm{Rad}(U)$, nonvanishing criterion, coset of $T(U)^\perp$, norm, cap and all healing parts rederived; tested at $U=0$, $U=\mathbb F_2^n$, $D=0$, and non-alternating $D$. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3424 | Sealed $\beta(c_M^*)\approx0.3016412$ is false, true $0.298809$; two digits off in seventh place; inline $f'$ false; rest holds | yes | $\beta(c_M^*)=\log_2(3-\sqrt3)-D(c_M^*\|p_M)=0.342497-0.043688=0.298809$. Inline $f'=(1+2s)^{-2}$ false, true $\frac{1+4s}{4s(1+2s)^2}$. All other sealed claims hold. |
| S3440 | Support coset misnamed under both readings; "alternating" false; "symplectic hyperbolic plane" false; identity and cap true | yes | At $n=2$, $CZ$: support $\{x_2=0\}$ is no coset of $\mathbb F_2^2$ or $\langle e_2\rangle$. $n=1$, $|{+i}\rangle$: $D=(1)$. $D=\begin{pmatrix}0&1\\1&1\end{pmatrix}$ realizable, plane not alternating. |
| S3519 | Clause 1 fails as text: $D_{\mathrm{fs}}$ undefined, S0420 lacks the bound, depth unbounded without independence; clause 2 true piecewise | yes | Grep: $D_{\mathrm{fs}}$ defined on no card, the $\min(m^L,\dots)$ bound on none. Five-term example checked entry by entry; the route reads $D_{\mathrm{fs}}$ as fixed-relation depth, so it applies. |

## Clauses that stand

All five cards are Correct or Minor, so every clause stands.

## `uses` corrections

- S3444: the plan's change (drop S2322, S2324, S2384, S3442; add S3421, S4391; keep S2303, S2385) is exactly what the proof invokes. S2303 is needed for $\mathrm{fs}^{\mathrm{real}}\ge\mathrm{fs}$ and $=R_2(\mathrm{AND}_n)$, S2385 for the linear terms.
- S4390, S4391, S4392, S4393: `uses` as written are complete and all invoked.

## Notes

**S3444.** Part 1: S3421(2) with $\mathcal B_{\mathrm{DP}}\le\mathcal B_*\le2^{4\sqrt{2s\log_2(2s)}}$; on the counting norm it is trivial, as $\|g\|_\infty\le\|g\|_2$. Part 2: $2^n\le\mathcal B_{\mathrm{DP}}(s)$, so $sL_s\ge n^2/16$ by S4391. If $s\ge2n^2$ then $s\ge n^2/32\ge\frac{n^2}{32\log_2(2n)}$. If $s<2n^2$ then $L_s<2\log_2(2n)$. Linear terms: S2385 and integrality, checked at $n=1,2,3$. Repair of the sealed prose: (a) read "Applying Part 1" as "applying S3421(2) with S4391", since Part 1's exponent yields only $1/64$; (b) the linear bounds are in S2385, and S2322, S2324 hold none; (c) the $1/64$ bound is S3421(2), while S2385 has $1/144$ and S2384 has no rank bound. $288/32=9$ and $64/32=2$ are right.

**S4390.** Rederived: $6p^2-6p+1$; $(\ln2)\partial_pR=(c-f)/(p(1-p))$; $f'$ with $(1-2p)^2=1-8s^2$; $f(p_M)=c_M^*$; $f'(p_M)=\frac34$ from $u=1/\sqrt3$; the quadratic $(2+\gamma^2)z^2-4\gamma z+\gamma^2$ and the choice of root; the check at $c_M^*$. Maximum in $c$: $\beta\le-\log_2q(p^*)\le-\log_2q(p_M)$, equality iff $c=p^*=p_M$. $\beta'$ continuous because $\partial_pR=0$ on the right branch. Jump: $\frac{4/3}{(1/6)\ln2}=8/\ln2$. Numbers: $\log_2(3-\sqrt3)=0.3424969$, $\log_2(4-2\sqrt2)=0.2284467$. The note's "small check" at $c=\frac13$ has the slip listed under S4392; it is not sealed.

**S4391.** Rechecked: $\Phi=4x_tL_t$; $r<x_t+1$ makes every exponent at most $4r-6<4x_t-2$, so each power is below $2^{\Phi(t)}(2t)^{-2}$; $\sqrt{t-r}\le\sqrt t-\frac r{2\sqrt t}$, whose right side is nonnegative as $r\le t$; $\frac1{1-y}\ge1+y$; $\alpha^2/8=\log_2\gamma$; $\gamma^{-y}\le2^{-y}\le1-\frac y2$ on $[0,1]$; $\frac1{4t^2}\le\frac r{8t}$ iff $rt\ge2$. For $q=t$ there is no $\Psi$ term, so $\Phi(0)$ is never called. Branch $x_t\le1$: $\mathcal T(t)\le\gamma^t-1$, and the squared comparison is $t\log_2\gamma\le8L_t$. $x_1=\alpha/4\le1$ puts $t=1$ there. By hand: $t=9$, $\gamma=2$; $t=3$, $\gamma=4$: $36+4\cdot2^4=100\le2^{11.1}$. Continuum check: $\Phi\Phi'=4L\log_2\gamma$ gives $\alpha^2=8\log_2\gamma$, against $16\log_2\gamma$ for a fixed $r$, so the gain of $\sqrt2$ is real.

**S4392.** Clause 1: S2442(1), S3420 at $k=r$, S4301(2), and the maximum exists since the logarithm tends to $-\infty$ at $p\to0$. Checked at $(n,k)=(2,1)$, $r=1$. Clause 2: the split at $r=n^2$; positivity from the chord $H_2(c)\ge2c$ and $\log_2(2+\sqrt3)<2$; range from $\beta(c_0)\ge R(c_0,c_0)=-\log_2(1-c_0)=\beta(\frac12)$. Clause 3, repair: from $z=\gamma(2+w)/(2+\gamma^2)$ the true values are $z=0.5327950$, $p^*=0.2336025$, $q=0.7991926$, $\beta(\frac13)=0.2864998$. The note's $z=0.5327829$, $p^*=0.2336086$, $q=0.7991952$ are wrong, but $R(\frac13,\cdot)$ is stationary there, so its $0.2864996$ is a valid lower bound and the rounding $0.28650$ stands. $\beta(\frac15)=0.3419344$, $\beta(\frac17)=0.3202487$ confirmed. Clause 4: $\binom{66}{13}$, $\binom{91}{13}$, $\binom{79}{26}$ recomputed term by term and equal to the note; $a_{13}=27246964$, $a_{26}=742397047217294$; both chains checked line by line; witnesses: $27246964\cdot750000=2.0435\cdot10^{13}$, $27246964\cdot7\cdot10^7=1.9073\cdot10^{15}$, $a_{26}\cdot698000=5.1819\cdot10^{20}$, each below the binomial. $(94,47)$: $c_m=\binom{2m}m4^{-m}\sqrt{m+\frac12}$ decreases, and $21.47399-3.6108=17.863>17.733=\log_2217760$. Linear bounds $27,27,40,24$ confirmed.

**S4393.** Identity (2) follows from S4270's defining identity. After the substitution, $\sum_w(-1)^{u^TDw}$ cuts to $\mathrm{Rad}(U)$, where $h$ is a $\pm1$ character since $h^2=(-1)^{u^TDu}=1$. The rest: $h\equiv1$ on $K(U)$ descends to $T(U)$; norm $2^{-n-j}|\mathrm{Rad}|\,2^{n-t}=2^{\dim K-j}$; cap from $T\subseteq U^\perp$ and isotropy for the nondegenerate symmetric form on $\mathrm{im}\,D$, where $\dim T+\dim T^\perp=\rho$ needs no alternation. 3(i): pair $w'+\epsilon y$ with $r$. 3(ii): $1=y^TDu=y^TDw=0$. Tests: $U=0$; $U=\mathbb F_2^n$ ($T=0$, norm$^2$ $2^{-\mathrm{rk}D}$); $D=0$, $\phi_\ell=|{-}{+}\rangle$, $\zeta_{e_1}=-1$, nonzero only for $\varepsilon(e_1)=-1$; $n=1$, $|{+i}\rangle$, norm$^2$ $\frac12$.

**S3424.** $D(c_M^*\|p_M)=0.3169873\cdot\log_2\frac32+0.6830127\cdot\log_2\frac{\sqrt3}2=0.0436878$, and a direct $H_2(c_M^*)-c_M^*\log_2(2+\sqrt3)$ agrees to six places. The sealed digits $0.3424968$, $0.2284469$ miss $0.3424969$, $0.2284467$. That is harmless beside $0.3016412$, which is off by $0.0028$.

**S3440.** $\Pi\phi_\ell$ expanded by hand: $\frac12(|00\rangle+|10\rangle)$. Reading $\ker(D|_U)$ as $\ker D\cap U=0$ gives $\mathbb F_2^2$; reading it as the radical gives $\langle e_1\rangle^\perp=\langle e_2\rangle$. The first has codimension $0\ne t=1$; the second has cosets $\{x_1=\text{const}\}$, which miss the support $\{x_2=0\}$. Example (c) is realized by $\phi_1=|{+}{+}\rangle$, $a_\ell=2x_1x_2+x_2$, and has $e_1\in\mathrm{Rad}(\langle e_1\rangle)\setminus\ker D$.

**S3519.** $F_{0,1}=\sum_{j\le5}(-1)^{z_j}$ by S3502's definition. Terms: $(-1)^{e_2(z_1,z_2,z_3)}$, $(-1)^{z_1+z_2+z_3}$, $(-1)^{z_4}$, $(-1)^{z_5}$, $(-1)^{z_4}i^{[z_4\oplus z_5]}$, all full-support with $\phi(0)=0$. Weight check $3,1,-1,-3$ and the relation at $\ell=0,1$ hold. Coefficients: $2,\ 1,\ 1-(1+i)\lambda,\ 1-(1-i)\lambda,\ 2\lambda$. For $N\ge2$ the least valuation is $1-N$, so the depth is exactly $N-1$, slightly more than the note's $N-2$. Route 13, line 584, writes $v_\varpi(\alpha_W)\le D_{\mathrm{fs}}(M')$, the fixed relation, so this is the route's reading; S4202's Description records the same effect. Read for $a_{\max}$ instead, clause 1 is S4202(2). Clause 2's pieces all checked; $w$ must lie in $\mathbb F_2^{\bar S}$ as in S3518(2).

## Flags

- New cards taken as given where cited: S4391 in S3444 and S4392, S4390 in S4392. All are refereed in this batch.
- S3444 stops at effective `proved`: S2385, its source for the linear terms, is `proved`, not `refereed`.
- If S2385's constant $144$ is ever rested on S3444, as the report suggests, that closes a cycle, since S3444 uses S2385 for its linear terms. Keep N79's repair, or split the card.
- S3427 uses S3424 and S3425: the plan's `doubt` stands; re-point it to S4390, S4392, or it is tainted.
- S3441 uses S3440 and has no plan line, but it is already `refuted`, so nothing is lost.
- No card uses S3519, so its deprecation taints nothing. S4202 does not hold clause 2, which stays in the five cards the plan names.
- S3515 carries the same undefined $D_{\mathrm{fs}}(M')$, as N110 recorded.
