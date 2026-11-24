# Round 60: skeleton uncertainty (2026-11-23)

Goal: **[[S0023]]**, exact $\chi(T^{\otimes N})\ge N^{2+\epsilon'}$. The user chose direction 1 of the post-round-59 brainstorm: an uncertainty principle for the sums that a stall forces (near-magic skeletons), strong enough to beat the quadratic wall. Line 05 takes the simplest case of direction 2 (the quadratic uncertainty exponent itself). **Only results that move the exponent count:** a proof, a regime of the window, a reduction that is not a restatement, or a barrier that closes this route.

Rounds 57–59 are in the ledger (commit 6beec9d7). Read `attacks/round59-bk-star/README.md`, section "Outcome", first.

## 1 Why uncertainty, and the exponent it needs

- **Sinha–Lovitz** ([[S2303]](2)): a nonzero sum $g$ of $s$ $\mathbb Z_4$-quadratic phases on $\mathbb F_2^n$ has $|\mathrm{supp}\,g|\ge2^n/\mathcal B(s)$, $\mathcal B(s)=2^{12\sqrt{s\log_2(2s)}}$. The engine is the clustering dichotomy [[S2300]] and block elimination [[S2301]]: the recurrence $b_t=D+2b_{t-r}$ with $D=(2k)^{4r}$. The factor 2 per eliminated cluster of $r$ terms is where $\sqrt k$ comes from.
- **The cap** (S38253(iv), round 58): any bound of that shape is vacuous once $s\ge(1+o(1))n^2/(288\log_2n)$. At the heights of TG$'$ the tower has $n=(j+1)m=O(m\log m)$ qubits, so global-count uncertainty certifies nothing above $(m\log m)^2$. Per-block uncertainty is capped at $O(m^2)$ per block (S37853), while the top of the window needs an increment $m^{2+\epsilon/2}$ per block.
- **Needed:** $|\mathrm{supp}|\ge2^n/2^{O(s^\gamma)}$ with $\gamma<\frac12$, for the sums in question.
  - *Absolute form* on $W_m^{\otimes J}$: $n=mJ$, support $m^J$, so $K\gtrsim(mJ-J\log_2m)^{1/\gamma}=n^{1/\gamma-o(1)}$, which beats $n^2$ and gives S0023 through the height lemma S38018 (or S0302 directly).
  - *Relative form* at one TG$'$ step ($K<(1+\delta)g$, $g\in[m^{4/3},m^{2+\epsilon})$), giving TG$'$ (S38190) or PG$_\theta$ (S38299).
- **Terms are not full support.** $\chi(W_m)=\lceil m/2\rceil$ uses 2-point terms; a phase on a flat of codimension $c$ is $2^c$ full phases (S38330(b)). Stall terms are near-full on units (S38251): per block the $C$-support contains the odd part of $\mathbb F_2^{S_t}$ (S39220), codimension $\ge1$, so the natural domain is the product $O^J$ of odd cosets. Terms may also be correlated across blocks (joint support a proper subflat of the product of projections).
- **Calibration that any statement must pass:** $\chi(W_m)=\lceil m/2\rceil$; $\chi(f_4)=2$; $\chi(T^{\otimes2})=\chi(T)$ with the skeleton $\mathrm{span}\{TT,ZT\,ZT\}$ (S38608); product decompositions of $W_m^{\otimes J}$ (rank $\le\lceil m/2\rceil^J$); $\mathbb Z_q$-gons (S38373); the $GL_m$-twisted family $t_\pi$ of S38253(i). A base-uniform statement is goal-strength for $T$ (S39264); the sparse support $E^J$ is W-specific and is allowed.

## 2 What a stall gives (refereed; use, do not re-derive)

- Near-full, twisted, incoherent (S38251); average $2^{-r_t}<7\delta+\frac3{m-1}$ (S38252, RB S38332).
- Every rank-preserving admissible map, also on $R$, is $\Delta$-injective on an optimal span (S38609, S38640, S38683); no CZ-invariant optimal span (S38684).
- Heredity across sub-block sizes (S38850). Common complete set of $\Theta(1/\delta)$ units (S39222 with referee 19). Support code S39220; weight determinacy S39020, S39221. Normal form S38330. Products grow by $\frac32$ (S38724); Pauli-symmetric twisting collapses (S38722).
- Barriers: S38253, S38334, S38986, S39063/S39064 (scalar laws circular), S39020/S39021, S38471, S38721 (witness forms = growth statement at stalls).

## 3 What has been tried on the exponent (do not repeat)

- Round 31: [[S2300]]–[[S2306]], [[S2320]] (the Sinha–Lovitz machinery; proofs in `attacks/round31-argon/01-sinha-lovitz-mod3-lit.md`).
- Round 39 (`attacks/round39-fullsupport/README.md`): $\mathrm{fs}(D^n_k)$ beyond quadratic not proved; symmetric functions have full-support rank about $2^{n/2}$ (S4481); a direct-sum gain is as hard as the goal (S4484). Closed: Cayley flattenings, annihilator tests (order $n^2$ cap), $\lambda_{\min}$ (S4461), the log law for a basis (S4472), scale-gap regularity. Open lead: S4509 (cubic for rank-separated Walsh decompositions at $k=3$).
- Round 51 (`attacks/round51-restriction/`, no README; briefs `00-brief.md`, `10-wave2-brief.md`, `20-fullsupport-brief.md`, `30-wave4-brief.md`; read only what you need):
  - Full-support wave: $Q(n)=\mathrm{fs}(|0^n\rangle)$; $Q(n)\ge Q(n-c)+\kappa_W(V)$ (S9000), and hyperplane steps are open for polynomial spans (S9002); coefficient-free only $Q(n)\ge\lceil n/2\rceil+1$ (S4518); $n^2/(32\log_22n)$ uses coefficient control (S3444); $Q(n)\le7^{\lceil n/6\rceil}$ (S4532). Files `21-fs-zero-state.md`, `26-referee-10.md`, `23-codimension-ladder.md` (ladder S9040, transfer S9070: if $Q(n)\le n^A$ then $\chi^{[c]}(T^{\otimes n})\ge n^{2+A+\epsilon}$ gives S0023).
  - Later waves: target $\log_2\mathcal S(k)\le Ck^\gamma$; $\mathcal S(k)\ge\frac38k^{1.415}$; restricted extent can be exponential with $M=O(k)$ (valley S12900); string Gram bound $k^{O(\log k)}$ (S11642); the remaining gap was a Gershgorin factor $\log k$.
- `writeup/qup2.tex`: the user's QUP note ($\mathrm{fs}(|0^n\rangle)\ge n/3+1$).

## 4 Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-formulation.md` | S39400–S39439 | **Formulation, reduction, calibration.** State SUP in absolute and relative forms as precise cards with the exponent needed, and prove the reductions to S0023. Decide which hypotheses an absolute form may assume (only what every optimal or near-optimal decomposition of $W_m^{\otimes J}$ satisfies). Restatement-check against S38253, S38721, S39264, S38471, IR$'_m$ (S38411), CG$_\theta$ (S39024). Run every calibration of §1. |
| 02 | `02-full-support-reduction.md` | S39440–S39479 | **From near-full to full support.** Turn an optimal or stalled decomposition of $W_m\otimes\Psi$ or $W_m^{\otimes J}$ into a sum of full-support $\mathbb Z_4$-quadratic phases on $O^J$ (or another product domain) with effective count $K_{\rm eff}$. Use S38330, S39220, S38251, S39222, [[S2306]], [[S2320]]. Is $K_{\rm eff}/K$ bounded, polynomial, or exponential in the entanglement and the cross-block codimension? Output: the exact phase-sum problem a stall (or $W_m^{\otimes J}$) poses, and the $\gamma$ it needs. |
| 03 | `03-structured-elimination.md` | S39480–S39519 | **Structured block elimination.** Improve the elimination step of [[S2300]]/[[S2301]] for the structured class: eliminate $r$ terms at cost $1+O(1/r)$, or with $D=2^{o(r)}$, using $\Delta$-injectivity of Pauli projectors that fix $\Phi$, the product structure of the target, near-fullness, incoherence and heredity. Aim: exponent $\gamma<\frac12$ for skeleton sums. NORM-BASED allowed. Check against S39063 (scalar laws are circular). |
| 04 | `04-embedding-adversary.md` | S39520–S39559 | **Is skeleton uncertainty easier than QUP?** Try to embed general quadratic-phase sums (AND representations, Sinha–Lovitz-type cancellations) into stall-class sums for W towers at polynomial cost. If that works, SUP$_\gamma$ ⇔ QUP$_\gamma$ and the route is direction 2. Otherwise isolate a property that skeleton sums have and general phase sums lack, as a card. Construct explicit skeleton-class sums with support $\le2^n/2^{c\sqrt k}$ if you can. |
| 05 | `05-and-exponent.md` | S39560–S39599 | **AND case of the exponent.** Is $\mathrm{fs}(\lvert0^n\rangle)\ge n^{2+\epsilon}$? (S2303(3): $Q(n)\ge\mathrm{fs}(\lvert0^n\rangle)\ge n^2/(288\log_2n)$; upper bound $7^{\lceil n/6\rceil}$, S4532.) Locate the Sinha–Lovitz loss for support-1 targets. Try arguments special to $\delta_0=\delta_1^{\otimes n}$: restriction, derivatives, tensor structure (the full-support analogue of tower growth with blocks of size 1: superquadratic needs per-qubit factor $1+\frac{2+\epsilon}n$). Read §3 first. Say exactly what more is needed for S0023 ([[S2301]]'s $\mathcal S(k)$) and whether the AND case transfers to W towers through line 02. |

Referees: S39600–S39899, files 06 onward, 30 ids each.

## 5 Rules

- **No Bash, Glob or Grep, no web.** Read, Write and Edit only, with exact paths. No code or numerics, no 2-adic depth. Do not read `writeup/dicke-proxy/` or `attacks/dicke-program/`.
- **Write a skeleton first; every write is at most 80 lines.** Fill the file in pieces.
- No edits to `ledger/`. Cards go in your `cards-NN/`, in the format of `ledger/TEMPLATE.md`, with ids from your block.
- Label every claim PROVED, SKETCH or OPEN, and NORM-BASED where it applies. State reductions as theorem cards. Restatement-check every open card.
- Ledger cards: read `ledger/INDEX.md` with offset/limit (sorted by id; S0001–S2400 in the first quarter, round 57–59 cards at the end), then the file its row names in `ledger/cards/`.

## 6 Output

Status line; 0 Inputs read; 1 Claims; 2 Obstruction (the smallest precise open statement that would finish, restatement-checked); Hand-back of at most 25 lines with exact card file names.
