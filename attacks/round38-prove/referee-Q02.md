# Referee Q02 (round 38, group P01)

Date 2026-10-31. Independent referee of S4325 and of P01's rejections of S3267, S3275, S3303. Read, not run. Only the P01 note and report sections for these ids were used.

## Verdict table

| id | verdict | holds as sealed? | decisive reason, at most 40 words |
|---|---|---|---|
| S4325 | Correct | yes | S2620(3) on each ray gives $\dim B_i\ge d-A\ge\tau_a$, so $I_{\mathrm{lo}}=\emptyset$ in the S4041(1) proof; S3783 at $a=a_N$ passes every piece, and the $\rho$ cost term disappears. All ranges check. |

## Roots

| root | what the prover claims | confirmed? | reason, at most 40 words |
|---|---|---|---|
| S3267 | B: $D_k\le\binom dk$ false, web undefined, promotion empty; core S3625, S4323 | yes | $D_2(3)=7>3$ at $M=3$; "surviving", $T_*^{(3)},T_*^{(4)}$ undefined in card or `uses`; sectors are equal or one empty, so the promotion sentence is vacuous. |
| S3275 | B: mixed conventions, undefined terms, rests on withdrawn cards; core S3625 at $k=9$ | yes | $e_{\mathrm{sh}}=0$ and $H_{\ge3}$ differ (S2240, S2625); $\chi_{\mathrm{odd}}$, "subcomplete" undefined in `uses`; S3261 refuted, S3263, S3264, S3266 deprecated. Under R2 the values are unproved, not refuted. |
| S3303 | B: $m_2,\Delta_{\mathrm{hub}}$ undefined, no $\sigma_2$ step, chain broken by example; core S3967, S3626 | yes, example needs a one-line change | Identity checks entry by entry. $s=\lceil n/2\rceil$ leaves the route's $c_l\le c_*$; $s=n-3$ fixes it, and the chain still fails. Stricter "remaining" gives unproved, not false. |

## Notes

**S4325.** Checked against W3-B note section 1, S2620, S3783, S0100.

- Expansion. $V$ lives on $F$; $L_V$ and $L_S(V)$ have rank $\rho\ge1$ (the hypothesis $F_{\mathrm{full}}^{\mathrm{deep}}(F)\ne\emptyset$ gives $\rho\ge1$, so $A$ makes sense). $\Sigma(V)$ is finite, Nakayama gives $\rho$ rays as an $R$-basis, $b_i\in\mathbb Q(i)$, $v(b_i)\ge-(e_{\mathrm{sh}}+a)$.
- Ray bound. Each $s_i$ is a combination of the $\tau_j|_F$, $j\in I$, so S2620(3) applies with $T=I$, $\mathcal S=\mathbb C\setminus\{0\}$. $\rho$ over $\mathbb Q(i)$ equals $\rho_T$ over $\mathbb C$. So $2^{\dim B_i}\ge2^{d-A}$.
- $r$ depends on the basis $I$ (on $\mathbb F_2$: $1,(-1)^x,i^x$ has rank 2 with $r=0$ or $1$). The card holds for every choice, since S2620(3) does. No fault.
- Closure. $\lceil2(\dim B_i-a_N)/k\rceil+v(b_i)\ge3$ from $\dim B_i\ge\tau_a$. Shallow and replaced pieces pass with depth $\le e_{\mathrm{sh}}+2$, dimension $\ge T_*+1$. This uses $a_N$, not $a_N-1$, so $k=2$ is fine.
- End. $S\subseteq E$ or S3783 gives $|S|\le h_E(k)$; subadditivity and S0047 give the display, with no ray term.
- Ranges. $k=1$ excluded. $n=k$: no $F$ with $d>T_*$. $M=1$: the deep piece violates the congruence, vacuous. $g\equiv0$: all $b_i=0$, fine. $F\cap\Lambda_k=\emptyset$: trivial. $\rho=1$: $A=0$, $a=0$, $\tau_0\le T_*$.
- Attack. X2's Examples E, E': $\rho=4096$, $A\ge8190$, the hypothesis fails. Description's "higher by $A+1$" is right: S3023(2b) has threshold $\tau_a-1$.
- `uses`: add S0047, S2880. The proof reruns S4041's proof, not its Statement, so both are invoked directly. All listed cards are refereed or definitions.

**S3267.**

- $D_k$ is S0041's, via S0620. $D_k(d)\ge\binom dk+1$ for $k\ge1$, so the last inequality of clause 1 fails whenever $\binom M3\ge1$. S0620 contains no such bound.
- The prover's parity flat is right: dimension $d$, $\binom{d+1}k$ layer points, needs $n\ge d+1$. A third reading, the $D_k$ formula of S2345 (refuted, not in `uses`), fails the same way as a capacity.
- $T_*^{(3)}$ occurs in `uses` only in S3626's Description, naming S3266's cap. "Surviving" has no definition there. S3626 gives caps $T_3+2$, $T_4+3$, so "not shown exhaustive" is exact.
- Sectors: rechecked S4323(1) from S2940's definition. $\pi$ is affine on the flat $E$, so a sector is $E$, or both are hyperplanes, or $E=\emptyset$. With one sector high and the other low, the low one is empty.
- S3002 is dimension counts on S3000 (its Summary), so it moves no correction. The first half of clause 2 (the jump) is correct arithmetic given a cap, and S4323(2) holds in the sound web (Fact W is S3626's Description).
- Core: clause 1 is S3625's first two terms, with $D_k$ not $\binom dk$.

**S3275.**

- S2240 at $e_{\mathrm{sh}}=0$ is $\{v\le-1\}$; S2625 sets it beside $H_{\ge3}=\{-v\ge3\}$. S3625's Description agrees: $H_{\ge3}$ is $e_{\mathrm{sh}}=2$.
- Arithmetic rechecked: $a_N+22,26,31,40$ at $e=2,3,4,6$.
- Prover omits: under R1 the sealed alternative $a_N+31$ is the right Hadamard value. The fault is then the bracket and the main value $a_N+26$. Sealed "$T_*(4)=a_N+40$" is S3105's level index ($\bar e=4$, $H_{\mathrm{deep}}=\{-v\ge3\}$), which clashes with the depth index of $T_*(2),T_*(3)$. S3105 sits at $e_{\mathrm{sh}}=2$, so R2 is the fair comparison and the gain is zero.
- "Not $a_N+22$" under R2 means no closure proof: no counterexample is given or claimed. That is overclaim, enough for B.
- $\chi_{\mathrm{odd}}$ occurs on five cards only (S3261, S3274, S3275, S3276, S3278), none in `uses`, none defining it. S3261 uses it inside $v_2(\cdot)$. "Subcomplete" is on no card in `uses`.
- Core: S3625 at $k=9$, $a_\#=9$, $\Delta=0$ gives (2'), (3') as written, with $J\le\binom{M_{\mathrm{deep}}}4$ and $|L|\le M$. Rates $n^{9/4}$, $n^3$ check.

**S3303.**

- Clause 1. $\Delta_{\mathrm{hub}}$ and "incident relative" occur on no other card. Route 37 has no $\sigma_2$; route 03's "Theorem 5.2 of Agent 37" is S3028 there. The replacement statements are S3626's contrapositives, correct.
- $m_2$: `m_2(` occurs on S3301, S3349, S3354, S3695 and S3303, none in `uses`. S3650's Description says the same.
- Example, checked: on $Q'$, $\frac14\sum_u\chi_u\mathbf 1_Q=\mathbf 1_{Q'}$; $\mathbf 1_{Q'}-\sum_i\mathbf 1_{B_i}=\mathbf 1_{x_0}$; dimensions $s-3,\dots,0$ count $s-2$; $M=\binom n7+s+1$. Depth 4: $\frac14=-\varpi^{-4}$; the sign goes into $\tau$ by S2342(1). $x_0$ is off $U$ and in exactly the four deep pieces. Hull is the odd part of $Q$, $d=s-1$, $s_0(W)=0$, $r_1=0$.
- Repair. Route 03 Theorem 4.1 has $H_{\ge3}=\{3\le c_l\le c_*\}$, $c_*=7\log_2n$, and uses $c(W)\le4c_*$. If $c_l$ is codimension (the review notes the clash with valuation), pieces on $Q$ at $s=\lceil n/2\rceil$ are outside $H$. Take $s=n-3$: then codimension 3 and depth 4, so the four pieces lie in $H_{\ge3}$ on both readings; nothing else changes. Now $c(W)=4$, the route's $r_1+2m_2\le6$ gives $r_1+3m_2\le9$, and $\binom{d+1}7=\frac{d+1}7\binom d6>9\binom d6$ for $d\ge63$.
- Consistency: S3967 is not contradicted. $T_4\cup\{B_1\}$ is a superset in $H$ meeting $E_0$ in high dimension, so the hypothesis of S3966 fails, as the note says.
- Limit. The example has high parity hull $F_*=Q$ and $M\approx n^7$. The sealed "under the pruned stratification of S3302" may exclude it, on which reading the chain is unproved. S3302 is refuted. Two readings differing in truth value is a fault under the brief.
- Core: first term of the minimum in S3967(1) at $k=7$, $|T|=4$ matches the note's display.

## Flags

- New cards named: S4323 used for S3267(2). I rechecked clauses (1), (2) only; S4320-S4322, S4324 not checked here.
- S3276 (`stated`) seals the same false $D_k(\dim A_T)\le\binom{\dim A_T}k$; S2345's sealed $D_k$ "flat-slice maximum" fails on the parity flat (card already refuted).
- S3268 (`refereed`) still uses $T_*^{(4)}$ of the withdrawn webs; not chased.
- The note's "Setting of S4322" for S4325 is notation only; S4325 correctly does not cite S4322 or S3880.
