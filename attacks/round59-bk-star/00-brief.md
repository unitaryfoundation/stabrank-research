# Round 59: kill or merge on an optimal W-tower decomposition (BK$^*$) (2026-11-23)

Goal: **BK$^*$** (`attacks/round58-tower-growth/cards-08/S38501-Conj-BK-star-kill-or-merge-under-an-admissible-map-on-an-optimal-W-tower-decomposition.md`). In the capped window ($\chi(W_m^{\otimes(j+1)})<m^{2+\epsilon}$, $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$, $m\ge m_0$), some optimal decomposition $T$ of $\Phi=W_m\otimes\Psi$, with $\Psi=W_m^{\otimes j}$, and some linear map $F$ that sends stabilizer states to stabilizer states or $0$, satisfy $\chi(F\Phi)\ge\chi(\Psi)$ and leave at most $(1-\delta')|T|$ distinct rays among the nonzero $Ft$.

BK$^*$ implies TG$'$ (`cards-08/S38502-BK-star-implies-TG-prime.md`), which implies the project goal **[[S0023]]**, exact $\chi(T^{\otimes N})\ge N^{2+\epsilon'}$ (round 57: S38190, S38191, height lemma S38018, all refereed). BK (`cards-03`, S38335) implies BK$^*$ (`cards-08/S38503-BK-implies-BK-star.md`). The user chose this round. **Only results that prove BK$^*$ or a form that still gives TG$'$, prove it in a regime of the window, or show it is the wrong target count.**

## What is known (round 58, refereed; record in `attacks/round58-tower-growth/README.md`)

- **Gain law, two independent proofs** (line 01 S38252, Theorem RB S38332; referee `08-referee-03.md` §1.2). A random stabilizer bra $\sigma$ on the new block $C$ kills a term $t$ with probability $p_t\approx2^{-r_t}$. Here $r_t$ is the entanglement of $t$ across $C|R$, and the bra misses $W_m$ with probability $\le40/m$. So $K\ge(1-\frac{40}m)\chi(\Psi)+\sum_tp_t$ for every $\Psi$. Products have $p_t=\frac13(1-2^{-m})$ exactly, so they grow by $\to\frac32$ (S38500).
- **What a stall forces** ($K<(1+\delta)\chi(\Psi)$, line 01 S38251; `01-near-full-rigidity.md`). Almost every term is near-full on $C$: its $C$-support flat $P_t$ contains almost all unit vectors. Almost every term is entangled at level $\gtrsim\log_2(1/\delta)$. Slices are twisted incoherently: no Pauli realizes a slice twist on more than $5\Delta$ terms. Every slice decomposition $\{\langle e_i|_Ct\}$ of $\Psi$ is near-optimal. The normal form of a term over $C$ is S38330: affine $\tau_t:P_t\to\mathbb F_2^R$, $\mathbb Z_4$-quadratic phase, frame $U_t$.
- **Barriers.**
  - Kill counts and uncertainty from the global count cannot finish (S38253).
  - Bra distributions on $C$ fixed before $T$ are per-term sharp at $2^{-r_t}$ (S38334). This covers only $C$-only bras: maps acting on $R$ are not covered, merges are not covered, and $T$-dependent choices are not covered.
  - Termwise Pauli symmetries give a second free re-signing mechanism (S38414).
  - Cross-height relations cannot reach the height lemma (S38471).
  - Code trees cannot refute TG$'$ (S38371). The surviving construction family is sum-free $\mathbb Z_q$-gons (S38373, S38441).
- **Risks (referee 08 §1.6).**
  - BK can fail for kill-free optimal decompositions even if TG$'$ holds.
  - BK is unknown even below $m^{4/3}$, where TG$'$ is proved (S37700, `attacks/round57-layer-three/cards-02/`), because S37700's descent produces no kill bra.
  - Refuting BK$^*$ needs a decomposition *proved* optimal.
  - $\chi(T^{\otimes2})=\chi(T)$ shows that a proof must use structure that $W$ has and magic states lack.
  - The $T$-analogue of TG$'$ (blocks $T^{\otimes b}$, cap $b^{2+\epsilon}$) would itself give a superquadratic bound for $T$, so it is circular.
- **Summed descent** $\chi(W_m^{\otimes J})\ge(Jm^2)^{2/3-o(1)}$ (S38296, S38470).

## Coordinator's remarks (check them before use)

1. **Linear form BK$^*_{\dim}$.**
   - An optimal $T$ is linearly independent, and $F\Phi\in\mathrm{span}\{Ft\}$, whose basis can be taken among the stabilizer states $Ft$. So the proof of S38502 needs only $\dim\mathrm{span}\{Ft:t\in T\}\le(1-\delta')|T|$, that is, $\dim(V\cap\ker F)\ge\delta'|T|$ for the span $V=\mathrm{span}\,T$.
   - This depends on $V$ only, and it is weaker than BK$^*$ (any linear dependence counts, not only kills and merges).
   - A near-optimal $T$ ($|T|\le(1+\eta)\chi(\Phi)$, $\eta<\delta'$) suffices, with adjusted constants.
   - Admissible maps for which $F\Phi=\Phi$ (for example the block parity projector $\frac12(I-Z_B^{\otimes m})$) never collapse an optimal $T$. BK$^*$ needs maps that genuinely lose rank.
2. **Admissible bras that do not kill $W_m$.**
   - Two-point bras $\langle e_i|+\alpha\langle e_j|$ with $\alpha\ne-1$. On a term whose flat contains $e_i,e_j$ they act as $(I+\bar\alpha\lambda_tP_t)\langle e_i|t$, with twist Pauli $P_t$. A projector merges $s$ with $P_ts$.
   - Flat bras over the odd-weight strings supported in $I\subseteq[m]$ (the affine hull of $\{e_i\}_{i\in I}$).
   - Line 01's weight-1/weight-3 twisted contractions.
   - Compositions with Cliffords on $R$ and with Pauli projectors.
3. **Symmetries of $\Phi$.**
   - The Clifford stabilizer of $W_m$ contains the permutations of the block, the CZ networks inside the block ($\mathrm{diag}(-1)^{\sum_{ab\in G}x_ax_b}$ is $1$ on weight-one strings), and a global sign.
   - Cross-block CZ is not a symmetry.
   - Optimal decompositions are closed under this group, but $F\circ g$ is again admissible, so symmetry alone adds no freedom in $F$.

## Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-linear-merge-law.md` | S38600–S38639 | BK$^*_{\dim}$: check remark 1. Prove an averaged kernel-dimension or ray-count law for bra families on $C$ (random stabilizer, two-point, flat bras) that sees merges. Use the W identities ($\langle e_i|_C\Phi=\Psi/\sqrt m$ for every $i$, $\langle x|_C\Phi=0$ off the units) to prove BK$^*_{\dim}$ for $F=\langle\sigma|_C$, or a sharp rigidity statement about the span $V$ that would finish. |
| 02 | `02-entangled-regime.md` | S38640–S38679 | The strongly entangled regime, W against T. Take near-full terms entangled at level $\ge\log_2(1/\delta)$ with incoherent twists, plus the full set of vanishing slices (weight $0$ and weight $\ge2$, through the affine twist algebra), and force a collapse under an admissible map (possibly acting on $R$). Otherwise isolate the exact property of $W$ needed and test it against $T^{\otimes k}$ and S38414. |
| 03 | `03-choice-of-decomposition.md` | S38680–S38719 | Freedom in the optimal $T$. Use exchange (ledger [[S0057]], [[S0380]]), the stabilizer states inside optimal spans, and tower symmetries and other blocks. Show some optimal span meets $\ker F$ in $\delta'K$ dimensions, or prove a barrier: a collapse-free optimal span in the window is hereditarily rigid, and say how rigid. |
| 04 | `04-calibration-adversary.md` | S38720–S38759 | Calibration and adversary. Treat BK$^*$/BK$^*_{\dim}$ at $j=1$ ($W_m\otimes W_m$) and below $m^{4/3}$, where TG$'$ holds. Test it on every known near-optimal family ($\mathbb Z_q$-gons, junk trees, products, Clifford-twisted). Then either construct collapse-free near-optimal decompositions of $W_m\otimes\Psi$ for some $\Psi$ in the window, or prove that collapse-free decompositions cost more than $(1+\delta)\chi(\Psi)$. Decide whether BK$^*$ can fail while TG$'$ holds. |

Referees: S38760–S38939, files 05 onward, 30 ids each.

## Rules

Rules 1–8 of `attacks/round56-milestone/00-brief.md` hold verbatim.
- **No Bash ever.** Read/Write/Edit only, no Glob/Grep, exact paths.
- No code or numerics, no 2-adic depth, no web. Do not touch the private folders.
- Use NORM-BASED labels. Label every claim PROVED, SKETCH or OPEN.
- **Write a skeleton first; every write is at most 80 lines.**
- No edits to `ledger/`.
- Cards go in your `cards-NN/`, in the format of `ledger/TEMPLATE.md`, with ids from your block. Give exact card file names in your hand-back.
- State reductions as theorem cards. Run restatement checks.
- Ledger cards: Read `ledger/INDEX.md` with offset/limit (sorted by id; S0001–S2400 are in its first third), then the file its row names in `ledger/cards/`.
- Rounds 57 and 58 are not in the ledger. Exact card file names are in the Hand-back sections of their line and referee files (`attacks/round58-tower-growth/0N-*.md`, `attacks/round57-layer-three/*.md`).

## Output

1. Status line.
2. Section 0: Inputs read.
3. Section 1: Claims (labelled).
4. Section 2: Obstruction (the smallest precise open statement that would finish, restatement-checked).
5. Hand-back (at most 25 lines, exact card file names).
