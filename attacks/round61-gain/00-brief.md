# Round 61: the gain of $W_m$ over a point (2026-11-23)

The user chose "GAIN line for $W_m$" after round 60 (`attacks/round60-skeleton-uncertainty/README.md`, read its Outcome first). Pure reasoning; no ledger edits.

## 1 The question

$Q(n)=\mathrm{fs}(|0^n\rangle)$ is the $\mathbb Z_4$ full-support rank of the point (number of $\mathbb Z_4$-quadratic phases $i^{a(x)}$ needed to write $\delta_0$ on $\mathbb F_2^n$; S2303(3), S4483). The **gain** is
$$G(m)=\mathrm{fs}(W_m)/Q(m-1)\in\big[1,\lfloor m/2\rfloor+2\big]\qquad(\text{S39601(a)}).$$
- **GAIN$_\eta$:** $G(m)\ge m^\eta$ for all large $m$. Weaker: $G(m)\to\infty$.
- **Refutation target:** a phase decomposition of $W_m$ with $m^{o(1)}Q(m-1)$ phases. On the odd coset $O\cong\mathbb F_2^{m-1}$, $W_m$ is the indicator of the radius-1 Hamming ball, and $\frac12\mathrm{fs}(W_m)\le\mathrm{ph}_O(W_m|_O)$, $Q(m-2)\le\mathrm{ph}_O(W_m|_O)$ (S39601(b)). So equivalently: the radius-1 ball on $m-1$ bits in $m^{o(1)}Q(m-2)$ phases.
- **Why it matters.** GAIN$_\eta$ gives **FSW**, $\mathrm{fs}(W_m)\ge m^{2+\eta}/(288\log_2m+O(1))$ (S39600, S39601(e)). That would be a superquadratic full-support bound for an explicit state, past Sinha–Lovitz. It is open and is round 39's question at $k=1$. **Scope, honestly:** FSW does not give S0023 alone. The stall route then needs SBP$^{\rm fs}$ (S39751), and FSW ∧ S39751 ⇒ TG$'$ (S39752); given FSW, that compression is equivalent to TG$'$ (round 60 referee 11). On any one decomposition the FSW route certifies at most $m+1$ times what the AND route does (S39753).
- **Lossy forms are allowed.** $\mathrm{fs}(W_m)\ge m^\eta Q(m-d)$ with $d\le(1-c)m$ still gives FSW, since $Q(cm)\ge c^2m^2/(288\log_2m+O(1))$. Arguments that lose a constant fraction of the dimensions but gain $m^\eta$ are fine.

## 2 Known facts (use, do not re-derive)

- $Q(n)\ge n^2/(288\log_2n+O(1))$ (S2303); $Q(n)\ge\lceil n/2\rceil+1$ coefficient-free (S4518); $Q(n)\le7^{\lceil n/6\rceil}$ (S4532); $\mathrm{fs}(D^4_1)=4=Q(4)$ (S4485); $\mathrm{fs}(T^{\otimes2})=3$ (S9022); symmetric functions have $\mathrm{fs}\le2^{n/2+O(1)}$ (S4481).
- **Direct-sum barrier** S4484 (read it): at $k=1$ a gain $g$ forces $\chi(W_m)\ge g$, which allows every $G\le m/2$ (S39601 Description). Say exactly what S4484 blocks.
- Restriction of a $\mathbb Z_4$-quadratic phase to a flat is one (S39401); translation $x\mapsto x+a$ keeps the quadratic part and multiplies by a linear character. Pricing: a stabilizer term of support codimension $c$ costs exactly $Q(c)$ phases (S39440, S4483); the upper bound in S39601(a) is this pricing applied to the pair decomposition, so $G=m^{o(1)}$ needs a decomposition that does not go through low-dimensional stabilizer terms.
- **Mod-4 calibration.** $f_4=\sum_{|x|\equiv1(4)}|x\rangle=\frac14\sum_{k=0}^3i^{-k}(|0\rangle+i^k|1\rangle)^{\otimes m}$ has $\mathrm{fs}\le4$ and agrees with $W_m$ on all weights $\le4$ (S38645). Symmetric stabilizer phases see only $|x|\bmod4$ (round 15). So a lower-bound argument must read weight $\ge5$, and a symmetric construction must kill the weights $5,9,13,\dots$
- Round 39 (`attacks/round39-fullsupport/README.md`) closed routes for $\mathrm{fs}(D^n_k)$: Cayley flattenings, annihilator tests (order $n^2$ cap), $\lambda_{\min}$ (S4461), the log law for a basis (S4472), scale-gap regularity. Open lead S4509 (cubic for rank-separated Walsh decompositions at $k=3$).
- Round 60 elimination barriers: the Sinha–Lovitz factor 2 is optimal for $H$-fixed, Pauli-average and one-node code-valued identities (S39481, S39483, S39692; scope in round 60 README, referee 09).

## 3 Lines

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-formulation-small-cases.md` | S39900–S39939 | **Formulation and small cases.** Card GAIN$_\eta$, $G\to\infty$, and the lossy forms, with the reductions to FSW and the honest scope of §1. Determine $Q(n)$, $\mathrm{fs}(W_m)$ and $G(m)$ for small $m$ (as far as hand reasoning goes; $G(4)=1$ is claimed), from below and above. Check every statement against the mod-4 calibration and S4484. |
| 02 | `02-direct-sum.md` | S39940–S39979 | **Direct-sum lower bound.** $W_m$ contains $m$ point problems (one per unit, each isolated by a flat). Show that one phase list cannot serve $m^\eta$ of them at the price of one, losing at most a constant fraction of dimensions; or prove $G\to\infty$; or prove a barrier stating which sharing mechanism defeats every direct-sum argument. Start from S4484 and say precisely what it leaves open. |
| 03 | `03-many-flats-norm.md` | S39980–S40019 | **Norm and uncertainty bounds using all units at once.** Sinha–Lovitz sees only support size, and for it the ball is weaker than a point. Find a stable-rank, Gram, fidelity or other norm quantity that is additive (or better) over the $m$ units, for example via the $m$ isolating flats, symmetrization over $S_m$, translation structure, or a tensor-power trick, and prove $G\ge m^\eta$ or $G\to\infty$. NORM-BASED allowed. Check S39063-type circularity does not apply. |
| 04 | `04-constructions.md` | S40020–S40059 | **Constructions (refute GAIN).** Write the radius-1 ball on $m-1$ bits (or $W_m$) with $m^{o(1)}Q(m-2)$ phases, or $O(Q(m-1))$, using structure of point decompositions: translates share quadratic parts; coefficient extraction; the block recursion behind S4532; symmetric phases with the mod-4 kill. If no construction in a natural class works, prove that every construction in that class loses $\ge m^c$. Give upper bounds for $G(3),G(5),G(6)$. |

Referees: S40100–S40399, files 05 onward, 30 ids each.

## 4 Rules

- **No Bash, Glob or Grep, no web.** Read, Write and Edit only, with exact paths. No code or numerics, no 2-adic depth. Hand calculation of small cases is fine. Do not read `writeup/dicke-proxy/` or `attacks/dicke-program/`.
- **Write a skeleton first; every write is at most 80 lines.**
- No edits to `ledger/`. Cards go in your `cards-NN/` (format `ledger/TEMPLATE.md`, ids from your block). Label claims PROVED, SKETCH, OPEN, and NORM-BASED where it applies. Restatement-check every open card.
- Ledger cards: `ledger/INDEX.md` with offset/limit (sorted by id), then the file its row names. Round 60 cards are in `attacks/round60-skeleton-uncertainty/cards-NN/`; exact names are in the Hand-backs of its line and referee files.

## 5 Output

Status line; 0 Inputs read; 1 Claims; 2 Obstruction (smallest precise open statement, restatement-checked); Hand-back of at most 25 lines with exact card file names.
