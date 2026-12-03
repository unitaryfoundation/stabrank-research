# Referee: S45583 (BWX_qp implies EXT_gamma)

Fresh-context referee, 2026-12-03. Proof: `02-corollaries.md`, Proposition 3.

## Statement checked

If S45580 (BWX_qp) holds with $(A,a)$, then $\log_2\mathcal S_{\rm opt}(k)\le\log_2(4k)+A\log_2^a(36k^3)$ for every $k\ge1$; hence for every $\gamma>0$ some $C_\gamma$ gives $\log_2\mathcal S_{\rm opt}(k)\le C_\gamma k^\gamma$ for all $k\ge1$, and S39565 holds.

## Hypothesis BWX_qp: caveat on the source

I could not open the S45580 card: its file name is not in the generated indexes of this worktree and I had no directory listing. I checked against the form in `02-corollaries.md`: $A,a\ge1$ and $\log_2\xi(b)\le A\log_2^a\big(2(n+1)\|b\|^2\big)$ for every $n\ge1$ and every nonzero $b\in L_n$. This form is consistent with the S45583 title (the $36k^3$) and with the commit that stated the cards.

**Coordinator check needed.** The round `README.md` ("Card and why") states BWX_qp with $\log_2^a\big(2(n+1)(1+\|b\|^2)\big)$. If the S45580 Statement has that form, the displayed bound of S45583 does not follow as written: at $n=m(k)$, $N=9k/2$ one gets $2(m(k)+1)(1+9k/2)\le36k^3+8k^2$, not $\le36k^3$. The qualitative conclusion would survive (replace $36k^3$ by $44k^3$, say), but the Statement's constant would be unproved. The verdict below assumes the `02-corollaries.md` form. Confirm that the S45580 Statement matches it before marking refereed. A weaker requirement in $n$ (for example "every $n\ge0$") is harmless, since it only strengthens the hypothesis.

## Cited card

S45582 (transfer lemma), refereed Correct in `03-referee-S45582.md`: if $\Phi:\{1,2,\dots\}\times[1,\infty)\to[1,\infty)$ is nondecreasing in the second argument and $\xi(b)\le\Phi(n,\|b\|^2)$ for all $n\ge1$ and nonzero $b\in L_n$, then $\mathcal S_{\rm opt}(k)\le4k\,\Phi(m(k),9k/2)$ for $k\ge2$.

## Step-by-step check

1. **$k=1$.** $\mathcal S_{\rm opt}(1)=1$: $v=cs$ has $\xi(v)\le|c|^2=\|v\|^2$, and $\xi(v)\ge\|v\|^2$ always (triangle inequality on any decomposition). So the left side is $0$; the right side is $2+A\log_2^a36>0$. Correct.
2. **Choice of $\Phi$.** $\Phi(n,N)=2^{A\log_2^a(2(n+1)N)}$. For $n\ge1$, $N\ge1$: $2(n+1)N\ge4$, so $\log_2(\cdot)\ge2>0$, $\log_2^a$ is well defined and nondecreasing there (as $a\ge1>0$), and $\Phi\ge2^{A2^a}\ge1$. So $\Phi$ maps into $[1,\infty)$ and is nondecreasing in $N$. BWX_qp is exactly $\xi(b)\le\Phi(n,\|b\|^2)$ (take $2^{(\cdot)}$ of both sides; $\xi(b)>0$ for $b\ne0$).
3. **Numerics.** $2(m(k)+1)\cdot\frac{9k}2=9k(m(k)+1)$. For $k\ge2$: $m(k)\le2(k-1)\log_2(2k)\le2k\log_2(2k)\le2k^2$, because $\log_2(2k)\le k$ for $k\ge2$ ($k=2$: $2\le2$; the gap $k-\log_2(2k)$ is increasing). So $m(k)+1\le2k^2+1\le4k^2$ and $9k(m(k)+1)\le36k^3$. Spot checks: $k=2$, $m=4$, $90\le288$; $k=3$, $m=10$, $297\le972$.
4. **Transfer.** $\mathcal S_{\rm opt}(k)\le4k\,2^{A\log_2^a(9k(m(k)+1))}\le4k\,2^{A\log_2^a(36k^3)}$, by monotonicity of $\log_2^a$ on $[1,\infty)$ ($9k(m(k)+1)\ge90$). Taking $\log_2$ gives the displayed bound for $k\ge2$. Correct.
5. **EXT_gamma.** The right side is $\log_2(4k)+A(\log_236+3\log_2k)^a$, which is $O((\log k)^a)$. For fixed $\gamma>0$, $(\text{right side})/k^\gamma$ is a positive function of $k\ge1$ tending to $0$, hence bounded; its sup is a valid $C_\gamma$. Correct.
6. **S39565.** Its Statement asks for some $\gamma<\frac12$ and $C$ with $\log_2\mathcal S_{\rm opt}(k)\le Ck^\gamma$ for all $k\ge1$, with $\mathcal S_{\rm opt}$ the sup over all $n\ge1$ and $\chi(v)\le k$. Take $\gamma=\frac14$, $C=C_{1/4}$. The $\mathcal S_{\rm opt}$ of S39565, S41162 and S45582 are the same quantity. The conclusion matches the concluded card.

Verdict: Correct
With BWX_qp in the form of `02-corollaries.md` ($\log_2^a(2(n+1)\|b\|^2)$, $n\ge1$), the transfer lemma at $n=m(k)$, $N=9k/2$ and $9k(m(k)+1)\le36k^3$ give the displayed bound and EXT_gamma for every $\gamma>0$; the coordinator must confirm that the S45580 Statement uses this form and not the README's $(1+\|b\|^2)$ variant.
