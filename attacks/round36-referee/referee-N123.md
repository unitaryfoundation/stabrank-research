# Referee N123

Batch: S4300, S4301, S4302, S4303. All four verdicts were reached before any History of these cards was opened. Pointers read: route 08 entire, route 42 sections 1-5, `referee-N122.md`, `literature/2610.06819v1.pdf` Definitions 2.10, 2.12, 2.14, Lemma 2.13, Theorem 6.1 proof, Corollary 6.2, Proposition 6.3. Also Note 7 `eq:Ck`. Nothing private was opened. No script was run.

## Table

| id | verdict | holds as sealed? | decisive reason |
|---|---|---|---|
| S4300 | Correct | yes | Case split repairs the root; $x=c/(1-c)$ step needs $c\ge c^*$, as sealed. Both $\gamma$ cases follow from the entropy bound; $\gamma$ is continuous, so (3) survives $c_n\ne c$. Hand checks at $n=2,3,4$. |
| S4301 | Minor | yes | Every clause checked, including the Krawtchouk middle-layer repair and the general-$p$ line. Slips: "if and only if" is one line beyond the route; $\xi$ is defined by no listed card. |
| S4302 | Correct | yes | The 'any subset' sentence is exactly the route's Erdos-Rado induction. Clause 2 covers $Y_3$ by $\mathcal E\subseteq L\cup(H\setminus T)$ on both branches, so S3952 applies; ceilings at $p=5,\dots,8$ rechecked. |
| S4303 | Correct | yes | $m,k',n'$ and the S0314 iteration check in both cases; S4300's $\gamma$ display, a Lipschitz step and S2305(2) give (1); Corollary 6.2 never uses Proposition 6.3. (2) is a correct remark on one method. |

## Clauses that stand

Not needed: every card is Correct or Minor with "yes".

## `uses` corrections

- **S4300:** none needed. S3796 is named in the sealed text as the home of $C_k$, but no step invokes it, and its Statement has no $C_k$ (Note 7 has it); it could move to `related`. S0040 is notation only.
- **S4301:** add S2301, where $\xi=\Lambda_S^2$ appears in a sealed Statement; no listed card has $\xi$. Remove S0032: with the N122 repair, small $n$ go through S0315 and S0032 is never invoked.
- **S4302:** none. $h_E(k)$ is reached through S3955 and S0047; S3951, S3360 through S3952, S3950; $C_T^H$ through S3950, S2621.
- **S4303:** none.

## Notes

**S4300.** (1): $\sum_{j\le\min(k,d)}\binom dj\le x^{-k}(1+x)^d$ for $x\in(0,1]$, also when $k>d$; at $x=\sqrt2-1$ the base is 1. (2): lower bound by the parity flat of dimension $m-1$, which meets $\Lambda_{k_*}$ in exactly $\binom m{k_*}$ points; $k>n/2$ goes through $X^{\otimes n}$. For $c\ge c^*$: $(1+x)^2/2=1/(2(1-c)^2)\ge1$ iff $c\ge c^*$, and the product is $2^{(2H_2(c)-1)n}$. The $\gamma$ display needs only $\binom n{k_*}\ge2^{H_2(c)n}/\sqrt{8nc(1-c)}$, used in each case. (3): $c_n=\lfloor cn\rfloor/n\to c$; for $c<c^*$ the $(3+2\sqrt2)^{k_*}$ bound applies directly, for $c>c^*$ eventually $c_n>c^*$, at $c=c^*$ the two branches agree, $2H_2(c^*)-1=2\log_2(1+\sqrt2)c^*$. Positivity by the repaired concavity argument.

Hand checks: $n=3,k=1$ both ends give $3/4$; $n=4,k=2$ lower end gives $3/4$ (S0345); $n=2,k=1$ gives $1\le1\le9/8$. $C_1,C_2,C_3$ recomputed. Unsealed: the maximum at $\sin^2(\pi/8)$ and the second-order jump also check. Nothing goes beyond the pointers.

**S4301.** New line of (2): route Theorem 2.1 proof of (2) has it for every $p\in(0,1/2]$; it needs Lemma 2.13 (read) and Proposition 6.3 (read, one-qubit factors). Sanity: since $q\ge1-p$ it never exceeds $\binom nk$; at $n=2,k=1$ it is below $\xi=1$ at $p=0.3$, $p_M$, $1/2$. The $|H\rangle$ line is route section 2.1 with $\alpha=0$; it also follows from the $\pi/4$ line, as $q_{\pi/4}(\sin^2(\pi/8))=\cos^2(\pi/8)$. $c\ge p_M$ is exactly $\frac12+\sqrt{c(1-c)/2}\ge1-c$, via $c^2-c+\frac16\le0$.

"If and only if" in (1): the route bounds the second branch for all $p$; the first branch $1-p\le\cos^2(\pi/8)$ is the condition itself. That is the one-line repair. The $\Theta$ law, split at $p_Mn$: $\ln(2+\sqrt3)/\ln2=1.89997\le1.9$; $\log_2r-1.9\ge0.1\log_2(2r)$ iff $r\ge4.67$, and $r\ge1/p_M=4.73$. Above $p_M$: $c\log_2(2/c)\le1$ on $(0,\frac12]$, and $0.2284n-\frac12\log_2(2n)\ge0.012n$ for $n\ge10$; $n\le9$ is finite with $\xi\ge1/F_S>1$ by S0315.

Middle layer, repair recomputed. With $k=\lfloor n/2\rfloor$, reciprocity gives $|K_k(w)|/\binom nk=\binom{n/2}{w/2}/\binom nw$ ($n$ even, $w$ even; 0 for $w$ odd), and $\binom{k}{\lfloor w/2\rfloor}/\binom nw$ ($n$ odd). The even ratio has successive quotient $(w+1)/(n-w-1)$, so its maximum is at the ends, $1/(n-1)$. Odd: the same quotient argument in each parity class of $w$, with quotients $(2j+1)/(2k-2j+1)$ and $(2j+3)/(2k-2j-1)$, puts the maxima at $w=1,2,n-2,n-1$, all $1/n$. Then $|A\cap\Lambda_k|\le2^{-t}\binom nk(2+2^t/(n-1))$ gives both cases. The extent bound at $\lfloor n/2\rfloor$ has $c\ge1/3>p_M$ for all $n\ge2$.

**S4302.** Sentence added to clause 1: the route's induction is for an arbitrary family of $k$-sets, with no cell. Edge case $|E|=1$: $p_{\max}=1$ by the sealed convention, all bounds hold. $\nu\le p_{\max}$ needs $r=0\in\{0,\dots,k-1\}$, so $k\ge1$. Clause 2: $Y_3\subseteq A_T$ by S3950, off $\Lambda_k$ as $3k-2r>k$, so off $\Omega_T^\circ$ by the hypothesis. On branch (D), $A_T\setminus\Omega_T^\circ$ lies in pieces of $\mathcal E=L\cup(H_{\mathrm{deep}}\setminus T)$; all miss the petals (S3950), so S3952 bounds each, and $\mathcal E\subseteq L\cup(H\setminus T)$ gives the count. A shallow piece containing petals is uncontrolled but not needed. $\binom p3/\max abc=5/2,5/2,35/12,28/9,28/9$ at $p=5,\dots,9$; $\max abc\le(p/3)^3$ gives the last inequality, with equality at $p=6$. Clause 3 is a substitution.

**S4303.** $m\ge0$ iff $k_*\ge\sin^2(\pi/8)n$; $k_*-\tan^2(\pi/8)(n-k_*)<k_*$ gives $k'\ge1$, $k'=\lceil\tan^2(\pi/8)(n-k_*)\rceil\le n-k_*$, so $\min(k',n'-k')=k'$ and S4300 applies with $c'=k'/n'$. S0314 range at each step: $(n-i,k-i)$ for $k\le n/2$; $(n-i,k)$ with $n-m\ge k+1$ for $k>n/2$. $|c'-\sin^2(\pi/8)|=O(1/(n-k_*))$ and $\gamma$ Lipschitz near it give $\gamma(c')n'\ge\log_2(4-2\sqrt2)(4-2\sqrt2)(n-k_*)-O(1)$; $n-k_*\ge n/2$ makes $O(\log n)$ and $\log(n-k_*)$ interchangeable. Provenance: S2305(2) rests on Theorem 6.1, Corollary 3.6, Lemma 2.13, none of which uses Proposition 6.3. Examples: $(4,2)\to(3,1)$; $(5,3)\to D^4_3=X^{\otimes4}D^4_1$. (2): $\log_2\binom nk\le k\log_2(en/k)$ and inversion give the cap; $F$ increasing gives "cannot exceed". The Description's peak $\tan^2(\pi/8)$, value $\log_2\frac{1+\sqrt2}2=0.2716$, rederived.

## Flags outside the batch

- No sealed Statement defines $h_E(k)$; S0047, S3955 use it and the definition sits in their pointers. Users of S4302(1) inherit that.
- S2300 and S2301 use $\xi=\Lambda_S^2$ without defining $\Lambda_S$, and a `:=` search of `ledger/cards/` found no definition. A definition card may be worth adding.
