# Referee report: S41809

Date: 2026-12-02. Referee: fresh-context subagent (agent B round), not the prover.

## Card and statement

S41809 (theorem), "Partial swaps give exact T-rank exponent at least 312059745/23309949007". Let $c_*=312059745/23309949007=0.013387405734\ldots$. Then $\chi(|T\rangle^{\otimes n})\ge2^{c_*n}$ for every integer $n\ge1$, or equivalently $c_T\ge c_*$ in the notation of [[S0300]].

## What I read

- `ledger/cards/S41809-explicit-exponent-from-partial-swaps.md`.
- Cards in `uses`: `S0300-spanning-number-and-exponents.md` (definition of $c_T$, and that the limit equals the infimum), `S41807-rate-from-a-weighted-swap-code.md` (the rate formula and its hypotheses), and `S41808-reed-muller-weighted-moment.md`, which I refereed separately in `07-referee-S41808.md`. S0001 is the definition of $\chi$. I took S41807 and S0300 as given, as instructed.
- `attacks/round65-exponent/exponent-proof.md`, all of it, with section S41809 (lines 186-195) in detail.
- `attacks/round65-exponent/verify-exponent.py`, the final part of `verify()`.

## Step-by-step check

**1. Hypotheses of S41807 for the code of S41808.**
- $C=\mathrm{RM}(2,7)\subseteq\mathbb F_2^{128}$ is binary linear, and all its weights are divisible by $8$ (verified in 07).
- $b_i\in\{1,2\}$ are positive integers, given by the set $D$ that S41808 supplies.
- $K=225$, $T_0=578$, $\tau=578/225$.
- $u=1407/2465\in(0,1)$, $v=2024/2465=\sqrt{1-u^2}$, and $\lambda=882/3431=2(1-v)/(u+v)$. This is the same $u$ that enters the formula.
- $I$ in S41807 is the same quantity as $I$ in S41808: the uniform expectation over $C$ with the same $b$ and $\lambda$. S41808 gives $I>13109/500$ for its $D$.
- $I'=13109/500$, so $0<I'<I$. The hypothesis needs a strict inequality, and S41808 provides one.
- $R=I'/K=13109/112500$.
- Admissibility: $1+u-R=80657263/55462500\approx1.45427$ and $v\approx0.82110$, so $v/(1+u-R)\approx0.5646\in(0,1)$. The script asserts this exactly (`0 < v/denominator < 1`).

**2. The substitution.** The formula $c=(1-u)R/(\tau(1+u-R))$ becomes $(1-u)I'/(T_0(1+u-R))$ after multiplying numerator and denominator by $K$. This matches line 191 of the note and the script line `bound = (1-u)*information/(cost*denominator)` with `cost`$=578$. By hand:
- $1-u=1058/2465$ and $(1-u)I'=1058\cdot13109/1232500=13869322/1232500$.
- $1+u=3872/2465$. Over the common denominator $55462500=493\cdot112500$, $1+u-R=(87120000-6462737)/55462500=80657263/55462500$.
- $c=\dfrac{13869322\cdot55462500}{1232500\cdot578\cdot80657263}=\dfrac{13869322\cdot45}{578\cdot80657263}$, since $55462500=45\cdot1232500$.
- With $13869322=2\cdot23^2\cdot13109$ and $578=2\cdot17^2$, this is $c=\dfrac{529\cdot13109\cdot45}{289\cdot80657263}=\dfrac{312059745}{23309949007}$. Here $529\cdot13109=6934661$ and $6934661\cdot45=312059745$; also $289\cdot80657263=24197178900-887229893=23309949007$.

This equals the stated $c_*$. The script asserts the same equality in `Fraction` arithmetic. Decimal check: $23309949007\cdot0.0133874=312059611<312059745$, so $c_*>0.0133874$; the remainder gives $c_*=0.01338740575\ldots$, which agrees with the printed $0.013387405734$.

**3. From $c_T$ to every $n$.** S41807 gives $c_T\ge c_*$. By [[S0300]], $c_T=\lim_m m^{-1}\log_2\chi(T^{\otimes m})$ exists and equals $\inf_{m\ge1}m^{-1}\log_2\chi(T^{\otimes m})$ (Fekete, using submultiplicativity). So for every $n\ge1$, $\log_2\chi(T^{\otimes n})/n\ge c_T\ge c_*$, that is, $\chi(T^{\otimes n})\ge2^{c_*n}$ with no prefactor. The card's statement follows, in both its finite-$n$ and its $c_T$ form.

**4. Existential choices.** $D$, the outer codes and the hashes are existential, but $c_*$ does not depend on them. S41807 is stated for an arbitrary code with arbitrary weights, so one fixed $D$ from S41808 suffices. The certificate does not depend on which $D$ it is. The note's remark about this is correct.

## Issues

- (minor) The card's `uses` lists S0001 and S0300 together with S41807. S0300 is what turns the $c_T$ bound into the finite-$n$ bound; this is noted, not a defect.
- (minor) The truth of S41809 rests on S41807, which I took as given per the brief. Its own referee verdict determines the effective status. My check covers only the application of S41807 and the arithmetic.

Verdict: Correct
