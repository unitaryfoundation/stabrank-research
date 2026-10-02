# Round 24 brief: a superquadratic robust lower bound for $D^n_5$

Started 2026-09-29. This continues round 23 (`attacks/round23-capture/`) and restricts it to $k=5$ (user decision).

## Goal
Prove $\chi_\delta(D^n_5)=\Omega(n^{2+\epsilon})$ at polynomially small error $\delta=n^{-O(1)}$. Constant $\delta$ is better but not needed.
- Why: $D^n_5$ has $T$-count $\tilde O(n)$ (`writeup/dicke/main.tex`, section "transfer"). So the bound gives $\chi(\ket T^{\otimes m})=\tilde\Omega(m^{2+\epsilon})$, which beats Mehraban–Tahmasbi ($\tilde\Omega(m^2)$).
- A superquadratic bound on a *natural class* of approximants strictly larger than the known classes is also valuable. A class theorem does not transfer to $T$, though.

## Why $k=5$: the slack
- Capture form: $\chi_\delta=\min\{M:\mathrm{cap}_M\ge1-\delta^2\}$, with $F(D^n_5)=\rho_5/N$, $N=\binom n5$, and $\rho_5\approx584$ (conjectured).
- A bound $\mathrm{cap}_M\le CM^aF\cdot\mathrm{polylog}$ gives $\chi_\delta\ge n^{5/a-o(1)}$.
  - **At $k=5$ any $a<5/2$ suffices. At $k=3$ one needs $a<3/2$.**
  - Weaker forms also suffice: $\mathrm{cap}_M\le CM^an^{-b}$ with $b/a>2$; or $\kappa_U\le CM^a\mathrm{polylog}$ in the phase-blind frame (round 23 route 37, eq. (0.1) of route 41).
- **So every round-23 technique that was capped at "exponent 2", "$a=2$" or "$\alpha\ge2$" was fatal at $k=3$ but is not automatically fatal at $k=5$.** Examples:
  - Kerdock-dual clusters capture $\approx N^2\times$ the single fidelity on flats ($a=2$ is sharp on flats).
  - Round 21's single-cluster bound $4p^22^{-d}$.
  - Round 23 route 57: the flag recursion is capped at $\alpha\ge2$, and Target 4.2 needs only $\alpha<k/2=5/2$.
  - Route 41, Cor 4.8: under Conj 4.7', $K=2$ families need $\tilde\Omega(n^{k/2})=n^{2.5}$.
  - Route 42, squaring lemma: phase-blindness is harmless at $k=5$ once $\beta_D(5)>4$.
  - Straightening: towers give only $\beta^\ast\ge1.0458<3/2$, so the $\Lambda^+$ route is not blocked at $k=5$ (it would give $n^{2.444}$).
  - Route 05 Cor 1.3: all terms of dimension $\le n^{3/5-\epsilon}$ force $\Omega(n^{2+5\epsilon})$ (Proved).
- **Caveat:** the point-capture exponent on a single flat is $\sigma\ge6/\log_27\approx2.137>2$ (round 23 route 53, tensor powers of the $E(6)\le7$ gadget). Any statement of the form "$p$ pieces on one flat capture $\le Cp^22^{-d}$" is FALSE. Layer sparsity on flats is what saves single-flat clusters (polylog amplification, route 04 Thm 4.2 / route 39 Cor 2.4).

## Required reading (in this order, with offset/limit; do not read everything)
1. `attacks/round23-capture/README.md` (agent table) and `attacks/round23-capture/REPORT.md` (verdicts; the Status block and "Round-23 net result" first).
2. `attacks/round23-capture/00-brief.md`: notation, and the known facts that must not be re-derived.
3. Then the files named in your own task.

## Known facts (cite; do not re-derive)
Everything labelled Verified or refereed Correct in round 23 `REPORT.md`. In particular:
- **Coverage:** $\lvert A\cap\Lambda_k\rvert\le\binom d{\le k}$; route 05 Cor 1.3.
- **Robust linear bound:** $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$.
- **Frame (0.1)** (routes 37 and 41): $\sqrt{N\mathrm{cap}}\le\sqrt{\lvert\Lambda\cap U\rvert}+\sqrt{\kappa}$.
- **Warning density** (referee 40, Lemma 3.1).
- **Proportionality re-basing** (route 36, Thm 2.1).
- **Padding barrier** (route 43): cell-based arguments die under adding $n$ hyperplane pieces.
- **Cor 46.2:** multiplicity $\le2$ plus all dimensions $>C\log n$ give $\tilde\Omega(n^k)$.
- **Divisibility lemma** (41 Lemma 4.4): Gauss sums on $m$-flats lie in $(1+i)^m\Z[i]$.
- **Squaring lemma** (42 Thm 2.3, referee 45).
- **Single-flat bootstrapping** (39 Thm 2.3, 48b Thm 1.3).
- **$E(h)$ values** (52, 53).

## Adversary zoo (test every hypothesis against it first)
- Kerdock-dual clusters.
- Nested chains; the Fibonacci plane chain; the path basis; rigid 3-dimensional subspaces; tensor towers.
- The $\Z_4$ ladder (47 Prop 2.1: $\lambda_{\min}=2^{-m}$).
- The double Haar chain (37 Prop 4.1).
- Random doubled subcubes (41 Prop 2.1).
- Two relabelled Miquelian inversive planes (43 Thm 4.2).
- $n$ independent hyperplanes (43 Prop 2.1, padding).
- The $E(6)\le7$ gadget and its tensor powers (53).
- The rational-normal-curve cone (57 Prop 2.1).
- Route 25's crowded drifting family 4.9.

## Rules for agents
- **Use only Read, Write and Edit. Never Bash, Grep, Glob or any other tool:** they trigger permission prompts that interrupt the user. To find something in a file, Read it with offset/limit.
- **Write early and often.** Create your file within your first few steps, then append in small pieces (at most about 150 lines per Edit/Write). Long single outputs crash on the output limit, and several round-23 agents stalled.
- Keep a one-line **Status** at the top of your file, and update it as you go.
- Label every claim **Proved** (full proof in the file), **Sketch**, **Conjecture**, or **Refuted**.
- Math in `$...$` (Obsidian vault). No Unicode math symbols.
- Finish with a **Hand-back** section:
  - main results with labels;
  - the best exponent obtained at $k=5$, and for which class;
  - the next step;
  - what you need from other routes.
