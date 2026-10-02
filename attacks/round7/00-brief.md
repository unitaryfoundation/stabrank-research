# Round 7 brief (12 Sept 2026): after the barriers

## 0. Hard operational rules (read `scripts/README-MEMORY.md` first)

* **Never launch a computation directly.** Always
  `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 scripts/foo.py ARGS > attacks/round7/logs/NAME.log 2>&1 &`
  A previous round took the laptop down with five concurrent dense searches; the
  watchdog SIGKILLs a child over 2 GiB RSS or when free RAM drops below 10 GiB.
* **One background job per agent at a time.** Poll your log before starting the next.
* Size budget: $4^n$ Pauli tables only for $n\le11$; never materialise all stabilizer
  states for $n\ge5$ (stream them).
* **Write everything into your own route file as you go** (`attacks/round7/NN-name.md`).
  The session can die; only the file survives. Update a "Summary" block at the top after
  every finding.
* **Label every statement** Proved / Sketch / Conjecture / Refuted. Never upgrade a
  machine result to a theorem. Name the script and the log for every computation.
* **Keep messages to me short** (final report $\le$ 100 lines). Long messages have
  destroyed sessions.
* Math in `$...$`, never Unicode symbols (the notes are an Obsidian vault).
* Run python with `uv run --with numpy python`.

## 1. Notation

$\chi(\psi)$ = exact stabilizer rank (min $r$ with $\psi=\sum_{l\le r}c_ls_l$, $s_l$ stabilizer
states, unnormalised). $\chi_\delta$ = approximate rank at fidelity error $\delta$.
$F(\psi)=\max_s|\langle s,\psi\rangle|^2/\|\psi\|^2$ = stabilizer fidelity. $\xi$ = extent.
$W_n=\sum_i\delta_{e_i}$, $D^n_k=\sum_{|x|=k}\delta_x$, $g_k=\mathbf 1_{\{|x|\le1\}}$ on
$\mathbb F_2^k$, $\ket T=\ket0+e^{i\pi/4}\ket1$, $\omega=e^{i\pi/4}$.
$\Psi_G=\sum_{ij\in E(G)}\delta_{e_i+e_j}$ (so $D^n_2=\Psi_{K_n}$, $W_a\otimes W_b=\Psi_{K_{a,b}}$).
$\gamma(a,b)=\chi(W_a\otimes W_b)=\chi(g_{a-1}\otimes g_{b-1})$.
$c^\ast=\lim\chi(D^n_2)/n^2=\inf_G\chi(\Psi_G)/(2|E(G)|)$, $c^{\ast\ast}=\inf_{a,b}\gamma(a,b)/(ab)$.
$S(m)$ = the *generic stabilizer rank* $\chi_m$ of Lovitz--Steffan = $\max_\psi\chi(\psi)$ over the
symmetric subspace = $\chi(\phi_z^{\otimes m})$ for all but finitely many $z$.

## 2. What is established (rounds 3--6). Do not re-prove.

**Values.** $\chi(W_n)=\lceil n/2\rceil$ (round 3, with the projection--separation lemma).
$\chi(\ket T^{\otimes n})\ge\lfloor n/2\rfloor+1$ (round 6 R1: a *cost-free contraction*
$\bra\lambda\otimes I$ with $\ket\lambda=\ket{00}-i\ket{11}$ annihilates $\ket T^{\otimes2}$).
$\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$; $\chi(D^n_k)\le2$ for $n\le k+3$.
$\gamma(2,2)=1,\gamma(3,3)=3,\gamma(3,4)=4,\gamma(4,4)=4$; $\gamma(a,b)\ge\lfloor(a-1)/2\rfloor+\lfloor(b-1)/2\rfloor+1$
and $\gamma(a,b)\le\lceil a/2\rceil\lceil b/2\rceil$. $S(4)=5$, $S(5)=6$, $S(6)=8$, $S(10)\le31$,
$S(12)\le63$, hence $\chi(D^n_k)\le2^{0.49812n}$ for all $k$ and $\chi(\phi^{\otimes m})\le2^{0.49812m}$.
Record tile: $|E|/\chi=16/3$, so $c^\ast\le3/32$.

**Structure.**
* *Efficiency Principle* (R2). If $\Pi$ maps stabilizer states to stabilizer states or $0$ then an
  optimal decomposition loses at most $\chi(\psi)-\chi(\Pi\psi)$ terms. Hence a mechanism costing a
  fraction $\epsilon$ of the qubits and killing a fraction $\eta$ of the terms proves exactly
  $\chi=\Omega(n^\alpha)$, $\alpha=\ln(1-\eta)/\ln(1-\epsilon)$: **it beats linear iff $\eta>\epsilon$.**
* Every mechanism family the programme has found is capped at or near linear:
  projection--separation (R3 Prop. B), $X$-type stabilizer codes (R2 Cor. 8.3), fibre counting
  (R7: any weighted family of cost-free contractions proves at most $2\max_\lambda\chi(\bra\lambda\psi)$;
  stabilizer states are a 2-design so one functional kills at most half of *all* stabilizer states),
  bounded-cost contractions (R8: spread decompositions give $\eta<\epsilon$ for every fixed $k$).
* Mehraban--Tahmasbi's $\Omega(m^2/\log^2m)$ for $\ket T^{\otimes m}$ is a *reduction*, not an argument
  about $\ket T$: (H1) a Haar-random $n$-qubit state has $\chi_\delta=\Omega(2^n/n^2)$;
  (H2) Low--Kliuchnikov--Schaeffer (1812.00954), every $n$-qubit state is preparable to accuracy $4^{-n}$ by Cliffords and
  $\tilde O(2^{n/2})$ $T$ gates with $\tilde O(2^{n/2})$ ancillas; (H3) gate teleportation
  $\chi_\delta(V\ket0)\le\chi_\delta(\ket T^{\otimes k})$; (H4) ancillas are free.
  R14 proved it does **not** transplant to $D^n_2$, $D^n_k$ or $W_m\otimes W_m$: H3 needs the target
  to be a tensor power of an injectable single-qubit magic state.
* Known records to respect: lower bounds $\Omega(n)$ for $\ket T^{\otimes n}$ by PSV (2106.03214),
  Labib (2107.10551), Lovitz--Steffan (2110.07781); $\Omega(n^2/\log^2n)$ by Mehraban--Tahmasbi
  (2305.10277) as sharpened by Gosset--Kothari--Wu (2411.04790, fn. 8), for $\chi_\delta$ at constant
  $\delta$ and hence for $\chi$. Upper bounds: BSS $2^{n/2}$,
  Qassim--Pashayan--Gosset (QPG) small-$n$ table, Lovitz--Steffan Prop. 5.2 ($\chi_m=O(2^{m/2})$
  uniformly over single-qubit $\phi$). Sources are in `literature/sources/txt/`.

**Papers.** `writeup/wstate/main.tex` (21pp, W states + magic state) and `writeup/dicke/main.tex`
(24pp, Dicke). `attacks/round6/13-literature-check.md` lists corrections C1--C13 that MUST be applied.

## 3. The seven routes

Each agent owns one file and works only in it plus `scripts/`.

* **R15** `15-tiles.md` --- is $c^\ast=0$? Graph tiles and $\gamma(a,b)$ constructions.
* **R16** `16-generic-rank.md` --- push the exponent of $S(m)$ below $0.49812$.
* **R17** `17-universal-phi.md` --- $\chi(\phi^{\otimes n})\ge\lfloor n/2\rfloor+1$ for *every*
  non-stabilizer single-qubit $\phi$ (close the residual uniform-Pauli case).
* **R18** `18-equations.md` --- algebraic-geometric lower bounds for $X$-rank with $X$ the
  stabilizer variety (flattenings, Koszul/Young flattenings, apolarity, dimension counts).
* **R19** `19-eta-vs-eps.md` --- a mechanism with $\eta>\epsilon$, or a proof that none exists.
* **R20** `20-papers.md` --- apply C1--C13, integrate R11/R14, recompile both papers.
* **R21** `21-tcount.md` --- the $T$-count of generic state preparation. **FINISHED 12 Sept ~18:30:
  route capped, arrow reversed; see `REPORT.md`.**
* **R22** `22-robust-dicke.md` --- (launched after R21) robust ($\delta>0$) lower bounds for
  $D^n_k$: the capture quantity $\mathrm{cap}_M$, and whether Conjecture H holds on the Dicke family.

## 4. Standing corrections to section 2 (added 12 Sept ~18:30, from R21)

* The magic-state record is $\chi_\delta(\ket T^{\otimes m})=\Omega(m^2/\log^2m)$ for $\delta=\Omega(1)$
  (Gosset--Kothari--Wu arXiv:2411.04790 fn. 8), not $\tilde\Omega(m^2)$.
* H2's authors are Low, **Kliuchnikov, Schaeffer** (arXiv:1812.00954), not "Low--Kim--Sanders".
* $\tau_\epsilon(n)=\Theta(\sqrt{2^n\log(1/\epsilon)}+\log(1/\epsilon))$ is a **theorem** (GKW Thm 1.1,
  lower bound for adaptive circuits with unlimited ancillas), so the MT reduction can never prove
  $\omega(m^2)$.
* **Transfer principle.** $\tau_\epsilon(\psi)\le m\implies\chi_\delta(\ket T^{\otimes m})\ge\chi_{\delta+\epsilon}(\psi)$,
  and $\tau_\epsilon(D^n_k)=\tilde O(kn)$. A **robust** $\chi_{\delta'}(D^n_3)=\Omega(n^3)$ gives a cubic
  bound for the magic state and breaks the record. Robustness is now the programme's priority.
