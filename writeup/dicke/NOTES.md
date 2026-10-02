# Audit map for `writeup/dicke/main.tex`

Every numbered statement in the paper, with its source route file, the coordinator's label in
`attacks/round6/REPORT.md`, and the script (if any). Build: `cd writeup/dicke && latexmk -pdf main.tex`
(log: `attacks/round6/logs/dicke_build.log`).

Labels used below: **V** = coordinator-Verified, **P** = coordinator-Plausible (proof reproduced in
full by me before being stated as a theorem), **new** = from a route file that finished after the
coordinator report was written (R5, still running at the time of writing).

## Section 2 (Preliminaries)

| paper | source | label |
|---|---|---|
| Lemma 2.1 (projection--separation) | `writeup/wstate/main.tex` Lemma 3.4 | published |
| (P1), (P2), W theorem, weighted W theorem | `writeup/wstate/main.tex` | published |

## Section 3 (The spanning number)

| paper | source | label | script |
|---|---|---|---|
| Prop. 3.2 (blocks, $S(a+b)\le S(a)S(b)$, $\chi(D^n_k)\le S(m)^{n/m}$) | `round5-Dtop/00-brief.md` F4 | V | — |
| Thm 3.3 ($S(U)=\max_{\psi\in U}\chi(\psi)$) | `06-symmetric-span.md` Thm A | V | — |
| Cor. 3.4 | `06-symmetric-span.md` Cor. A1 | V | — |
| Thm 3.5 (generic $z$; $\chi(\phi_z^{\otimes m})=S(m)$) | `06-symmetric-span.md` Thm C | P (proof reproduced; the transcendence half is rewritten as a rational-annihilator argument, cleaner than the source) | — |
| Cor. 3.6 (magic states; (i) MSC $\Rightarrow$ $\chi(D^n_{n/2})$ exp., (ii) $(m+1)$ transfer, (iii) $S(m)=\tilde\Omega(m^2)$) | `06-symmetric-span.md` Thm B | V | — |
| Rem. 3.7 ($\ket T$ easy point) | `06-symmetric-span.md` Cor. B1 | V | — (only the $m=4$ case kept; the $m=5$ case of the source needs $\chi(T^{\otimes5})\le4$, which I did not verify against the literature, so it was **dropped**) |
| Eq. eq:Vm ($V_m$, $\dim V_m=\min(m+1,6)$) | `round5-Dtop/01-computation.md` F3 | V (the $\supseteq$ direction is proved in the text; the classification of *all* symmetric stabilizer states is flagged in a footnote as computer-verified for $m\le6$) | `scripts/dtop_sym_span.py` |
| Lemma 3.8 ($S(6)\ge8$) | `round5-Dtop/01-computation.md`, `05-computation.md` | V | — |
| Prop. 3.9 ($S(6)=8$ identity) | `06-symmetric-span.md` Result 1; `05-computation.md` Result S6 | P (hand proof reproduced in full) | `scripts/sym_verify.py`, `scripts/dtop_rank2.py` |
| Table 1 ($S(m)$, $m\le12$) | `05-computation.md` (vi), `06-symmetric-span.md` | computer-verified | `scripts/sym_block_search.py`, `scripts/sym_m12_search.py` |
| Prop. 3.10 ($S(12)\le63$) | `06-symmetric-span.md` Result 3 | machine-verified | `scripts/sym_m12_verify.py` (log `attacks/round6/logs/r6_m12i.log`) |
| Thm 3.11 (uniform $2^{0.49812n}$) | `06-symmetric-span.md` Cor. to Result 3 | V given Prop. 3.10 | — |
| Rem. 3.12 ($S(7)$ directions have rank $\ge3$; block-size $\le5$ cap) | `05-computation.md` Result S7; `06-symmetric-span.md` Lemma | computer-verified / P | `scripts/dtop_rank2.py` (logs `rank2_w6_A.log`, `rank2_w6_B.log`) |

**Note on the headline constant.** The brief asked for "$\chi(D^n_k)\le2^{0.4982n}$ for every $k$".
I state $63^{n/12}=2^{0.49812n}$ for $12\mid n$ and $2^{0.49812n+6}$ in general, because the padding
for $n\not\equiv0\ (12)$ costs an additive constant that $2^{0.4982n}$ only absorbs for $n\gtrsim7\cdot10^4$.
The abstract keeps the rounded $0.4982$; the theorem is exact.

## Section 4 (Fixed layers)

| paper | source | label | script |
|---|---|---|---|
| Thm 4.1 ($\chi(D^n_k)\ge\lceil(n-k+1)/2\rceil$) | `03-dicke-fixed-layer.md` Cor. C3 | V | — |
| Lemma 4.2 (mod-4 sieve has rank $\le2$) | `round5-Dtop` F3 / `03-...` Prop. D2 | V | — |
| Prop. 4.3 ($\chi(D^n_k)\le2$ for $n\le k+3$; $\le4$ for $n\le k+7$) | `03-dicke-fixed-layer.md` Prop. D2 | V | — |
| Thm 4.4 ($F(D^n_k)=\Theta_k(\binom nk^{-1})$) | `03-dicke-fixed-layer.md` Prop. C1 | P (proof reproduced in full) | — |
| Cor. 4.5, Rem. 4.6 | `03-...` Prop. C1 consequence, Prop. D4 | P/V | — |
| Lemma 4.7 (top-layer matching, $\chi\ge(\nu_k-1)/(k+1)$) | `03-...` Lemma M | P (proof reproduced in full) | — |
| Thm 4.8 ($\abs{H_k}\le c_k\chi^k$) | `03-...` Thm C | P (proof reproduced) | — |
| Cor. 4.9 (fidelity--rank on top-heavy ball states) | `03-...` Cor. C2 | P | — |
| Problem 4.10 (all-layer matching L1a/L1b) | `03-...` Open Lemma L1 | open; **this is the one open hypothesis** of the ball fidelity--rank theorem, stated as such | — |
| Prop. 4.11 (Steiner tilings; $c^\ast_k$ exists; $\le2^{-1.24k}$) | `03-...` Prop. D1, D3 | V/P | — |
| Thm 4.12 (rationality bound) | `03-...` Thm A | V | — |
| Cor. 4.13 (generic + explicit integer weights $=\binom nk$) | `03-...` Cor. A1, A2 | V | — (the height/Hadamard argument for A2 is written out in full here; the source states it in one line) |
| Rem. 4.14 (honest reading: transcendence obstruction) | `03-...` "Warning / reframing" | V | — |
| Prop. 4.15 ($\sfc(D^n_k)=O(k^2\log n)$) | `03-...` Prop. F | V | — |

## Section 5 (The second layer)

| paper | source | label | script |
|---|---|---|---|
| Thm 5.2 (tiling: $c^\ast=\inf_G\chi(G)/(2\abs{E(G)})$) | `round4-D/REPORT.md`; `05-computation.md` Fact T | V | — |
| Fact 5.3 (degree bound, $\eff\le v(G)$) | `05-computation.md` Fact U | V | — |
| Prop. 5.4 (rank-1 tiles, $\eff\le4$) | `05-computation.md` Result R2b | V (hand proof) | — |
| Prop. 5.5 (rank-2 tiles, $\eff\le5$, $\le9$ vertices) | `05-computation.md` Result R2a | computer-verified | `scripts/dicke_tile_sieve.py` (log `logs/tile_rank2_v9.log`) |
| **Thm 5.6 (tile of efficiency $16/3$, $c^\ast\le3/32$)** | `05-computation.md` Result T1 | **new** (R5 was still running when the coordinator reported; the identity is checked by hand in the paper and by script) | `scripts/dicke_tile_verify.py` (found by `scripts/dicke_local_search.py`, log `logs/ls_K7mstar_k3.log`) |
| Prop. 5.7 (merge family; bonus $\le3\abs J$) | `05-computation.md` Lemma M | **new**, proof reproduced in full | — |
| Prop. 5.9 (reduction to $W_m\otimes W_m$) | `round4-D/REPORT.md` Thm 1; `05-...` bipartite tiles | V | — |
| symmetrisation identity, $W_4\otimes W_4$ negative evidence | `05-computation.md` Result P1, L2 | heuristic/exhaustive-negative, stated as such | `scripts/prod_symtrick.py`, `scripts/dicke_local_search.py` |
| Conj. 5.10 ($\eff\le16/3$) | my own restatement of `05-...`'s conjecture at the new record | conjecture, flagged low-confidence | — |

## Section 6 (Barriers)

| paper | source | label | script |
|---|---|---|---|
| Thm 6.1 (efficiency principle) | `02-many-terms.md` Thm 1 | V | — |
| Cor. 6.2 + Rem. 6.3 (Problem 8.2 is self-defeating; correction to the W paper) | `02-many-terms.md` Cor. 2 | V | — |
| Thm 6.4 ($\alpha=\ln(1-\eta)/\ln(1-\epsilon)$; beats linear iff $\eta>\epsilon$) | `02-many-terms.md` Thm 8, Cor. 8.1 | V | numerical check in `02-...` §4 |
| calibration table (prose) | `02-many-terms.md` Thm 3, Cor. 3.1 | V | — |
| Prop. 6.5 ($\binom{t+1}2$ weight-2 cap; $\eta\le\epsilon^2$) | `02-many-terms.md` Cor. 8.2, 8.3 | V / P | — |
| Lemma 6.6 (cost-free contraction) | `01-T-missing-lemma.md` Lemma 9.1 | V | — |
| Eq. eq:FC (fibre counting) + Lemma 6.7 (potentials) | `07-fibre-counting.md` Lemma 1.1 | V | — |
| Fact 6.8 (stabilizer 2-design) | Kueng--Gross, Webb | published | `scripts/fibre_design_check.py` |
| Lemma 6.9 ($\Pr[\braket\lambda s\ne0]>1/2$) | `07-fibre-counting.md` Lemma 3.2, 3.3 | P (proof reproduced) | — |
| Thm 6.10 ($\mathrm{FC}<2\max_\lambda\chi(\bra\lambda\psi)$) | `07-fibre-counting.md` Thm B2 | P | — |
| Cor. 6.11 ($W_m\otimes W_m$ capped at $O(m)$) | `07-fibre-counting.md` Cor. B3 | P | — |
| Rem. 6.12 (rigidity trap) | `07-fibre-counting.md` "Calibration, Verified as a trap" | V | — |
| Prop. 6.13 (moving-frame cap $n+1$; layer range $[n-k+1,n+1]$) | `03-dicke-fixed-layer.md` Prop. B, B1 | P | — |
| Thm 6.14 ($\F_2$ shadow capped at $n/2$ at every layer) | `03-dicke-fixed-layer.md` Thm E | P, numerically checked; proof reproduced in full | numeric check reported in `03-...` for $(n,k)=(8,2),(12,2),(8,3),(10,3),(8,4),(10,5)$ |
| Rem. 6.15 ($\rho_2(\bone_{\Lambda_2})$ conjecturally $\Theta(n)$) | `03-...` §(iv) | V (the two bounds) + conjecture | — |

## Section 7 (Open problems)

Problems 7.1--7.8 come from: R5/R4 (`$\chi(W_m\otimes W_m)$`, tiles), R3 (`$c^\ast_k>0$`),
R6 (`$c_{\mathrm{sym}}=c_T$`, $S(12)\le62$, generic lower bounds), R2 (the restated Problem 8.2),
and the approximate-rank caveat of R6's Theorem A.

## Things deliberately **not** claimed

1. **Theorem B / Theorem H / Theorem I of R1** (the $\ket T^{\otimes n}$ device, Problem 8.1, the
   $\lfloor n/2\rfloor+1$ bound for $\ket\phi^{\otimes n}$). These belong to the W paper's
   `tsection.tex`, not here; only Lemma 9.1 (cost-free contraction) is imported, as Lemma 6.6.
2. **Prop. 7 / Cor. 8.3 of R2 in its $\epsilon^4$ form** (the $X$-type-code mechanism for $D^n_2$ and
   its $\alpha=0.176$). Labelled Plausible modulo open Lemma L1 of R2; only the weight-2 counting
   half (Prop. 6.5) is stated, which is unconditional.
3. **$\chi(T^{\otimes5})\le4$** (see Section 3 note above).
4. **Theorem G of R7** (grid trace = disjoint union of rectangles). Correct and pretty, but it is a
   positive structural fact about $W_m\otimes W_m$ that the paper does not use; omitted for length.
5. **$\chi(D^7_3)=3$, $\chi(D^8_3)\in[3,6]$** (R5 Result D3). Mentioned in prose in Section 4.2 as
   part of the small-value table, not stated as a numbered result.
6. Anything from routes **R4, R8, R9**, which were still in progress (placeholder summaries on disk)
   when this draft was written. Section 7 is written so that new problems/results slot in.


---

# The spanning-number macros, and the nine sites they feed

**(added in the round-7 macro refactor; read this before changing the $S(m)$ record)**

The exponent of the uniform upper bound has moved three times in four rounds
($0.49812\to0.49542\to0.45850\to0.44269$), each time with no change to any proof, and each time two
downstream constants had to be *recomputed* rather than transcribed. They are therefore no longer
written into the text. The preamble of `main.tex` carries

```
\Srecm  \SrecV                     the record: S(\Srecm) <= \SrecV
\csym  \csymlong                   = log_2(\SrecV)/\Srecm, rounded UP
\unicon  \uniconsharp  \stein  \steinsig  \qpgexp  \qpgfrac      DERIVED
```

**To change the record:** edit the table `S` in `scripts/r16_constants.py`, run it
(`uv run python scripts/r16_constants.py`), and paste its output into the preamble and into Table 1.
The script

* picks the record $m^\ast$ itself, so `\Srecm`/`\SrecV` cannot be left stale;
* rounds each derived value in the direction that keeps the paper's inequalities true
  (`\csym` up, `\uniconsharp` up, `\stein` down);
* **emits the body of Table 1** in the paper's own formatting, ready to paste between `\toprule`
  and `\bottomrule`; and
* **fails loudly, with exit code 1**, if the declared record is not the minimum of the table, if any
  row lies below it, or if any rounding went the wrong way.

So the cross-check is enforced, not conventional: a row added without rerunning the script cannot
silently disagree with the record, because the script is what writes the row. (Verified: setting
$m^\ast=10$ by hand makes it print `*** CROSS-CHECK FAILED ***`, name $m=12$ and $m=13$ as the rows
below the declared record, and exit $1$.) **Nothing else in the text should need editing**, except
prose naming a specific $S(m)$.

**The nine sites the macros feed**, so that a later editor can see the dependency without
re-deriving it:

| # | site | macros used |
|---|---|---|
| 1 | abstract, the two displayed uniform bounds | `\unicon`, `\csym`, `\qpgexp`, `\qpgfrac` |
| 2 | abstract, the "machine-verified spanning sets" clause | `\Srecm`, `\SrecV` |
| 3 | intro, the third introthm (restatement of Thm 3.13) | `\SrecV`, `\Srecm`, `\csym`, `\unicon` |
| 4 | intro, the paragraph comparing with QPG and Lovitz--Steffan | `\csym`, `\qpgexp` |
| 5 | Table 1 caption (profiles, certification, which $m$ sets the record) | `\Srecm` |
| 6 | Proposition 3.11 and its certificate | `\Srecm`, `\SrecV`, `\csymlong` |
| 7 | Theorem 3.13 and its proof (the general-$n$ constant) | `\Srecm`, `\SrecV`, `\csym`, `\unicon`, `\uniconsharp` |
| 8 | Proposition 4.x (Steiner), the asymptotic $c^\ast_k\le2^{-\stein k+o(k)}$ | `\Srecm`, `\SrecV`, `\csym`, `\stein`, `\steinsig` |
| 9 | the comparison sentence after Theorem 4.19, and Problem 8.x (`prob:S`) | `\stein`, `\SrecV`, `\Srecm` |

Two of these are *not* linear in the exponent and must be recomputed, never scaled:

* **The general-$n$ constant** (site 7). $S(n)\le S(\Srecm)^tS(u)$ gives
  $S(n)\le2^{\max_{u<\Srecm}(\log_2S(u)-\csym\,u)}\cdot2^{\csym\,n}$, and that maximum depends on the
  whole table, not just on the record. At the present values it is $\log_2 1.63$, attained at $u=2$;
  the paper states the weaker but tidier $\unicon$ and says so.
* **The Steiner exponent** (site 8). $c^\ast_k\le\min_\sigma2^{k\sigma(c_{\rm sym}-H(1/\sigma))+o(k)}$,
  and the minimising $\sigma$ moves with $c_{\rm sym}$. This constant has gone
  $-1.24\to-1.41\to-1.47$ across the three propagations; each value was recomputed, and transcribing
  any of them would have left the paper wrong. The text now displays the optimisation itself and
  gives the numerical value as its consequence, with a parenthetical reminder.

**What must not be re-imported:** the reading of the decreasing envelope as evidence about
$c_{\rm sym}$. It was withdrawn in round 7 (see the paragraph after Theorem 3.13) because the
exponent fell $0.49542\to0.44269$ in one round with no new mathematics, and one earlier value was
$29\%$ above what a three-block search produces in seconds. The envelope reports on the search, not
on $S$. The only meaningful calibration is the floor: $S(m)\ge\chi(\ket T^{\otimes m})\le2^{\qpgexp m}$,
so an exponent below `\qpgexp` would beat the best published magic-state construction.

**Scope of the method**: blocks of size $\le5$ mean three blocks reach $m\le15$ and no further;
$m\ge16$ needs four blocks and the search becomes enumeration-limited. Beyond $m=15$ any number would
be a sample, and the paper says so (Remark 3.14).


---

# The $\Lambda^+$ data

Same pattern as the spanning-number macros, and for the same reason: the $\Lambda^+$ table is quoted
in `rem:lambdameasured`, `prop:lambdaplus`, `prop:layerexclusion` and `cor:lambdatable`, and again in
the barriers paper, and it had been restated three times and drifted twice before it was put in one
place. It now lives in **`scripts/lambdaplus_table.py`**.

Edit only `LAM` (the values) and `STATUS` (`exact` or `annealed`). The script derives everything
else --- the proved exponent $\beta_0=\log_3(1/\Lambda^+(3))$, the curve $r^{-\beta_0}$, the two
exponent sequences, $\Lambda^+(r)r^2$, and the layer thresholds --- and **fails with exit code 1** if:

* $\Lambda^+(2)\ne\tfrac12$, which both papers quote as exact;
* $\Lambda^+$ is not non-increasing, which would contradict the monotonicity theorem behind
  `prop:lambdaplus`;
* the measured values no longer *cross* the curve, or cross it non-monotonically --- the prose
  "above at $r=2$, below at $r=4,5,6$" is what refutes the identity reading, and it is checked
  rather than assumed;
* $\beta_0$ drifts from the $1.0458$ hard-coded in `prop:layerexclusion` and the abstract.

(Verified in both directions: perturbing one value to break monotonicity prints
`*** CROSS-CHECK FAILED ***`, names the violated claim, and exits $1$; the correct data exit $0$.)

**Two sequences that must never be conflated**, since they differ and both have been quoted:

* the *global* exponent $\log_r(1/\Lambda^+(r))=1.0000,1.0458,1.2587,1.2489,1.2355$;
* the *local* exponent $\log(\Lambda^+(r)/\Lambda^+(r+1))/\log\frac{r+1}r=1.124,2.072,1.188,1.117$.

The large local value at $r=3\to4$ is real: it is the step at which the measurement leaves the curve.
The paper states both, labelled.

**Note that $r=3$ lies *on* the curve by construction** --- it is the calibration point --- so the
crossing claim is "above at $r=2$, below at $r\ge4$", not "above at $r=2,3$". The script excludes the
calibration point from that test. This was caught by the script on its first run.
