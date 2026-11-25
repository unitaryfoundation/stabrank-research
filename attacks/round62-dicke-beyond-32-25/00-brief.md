# Round 62: Dicke lower bounds beyond $n^{32/25}$ and attacking the $n^2$ wall (2026-11-25)

Goal: raise the unconditional lower bound on Dicke states $\chi(D^n_k)$ strictly above the current $n^{32/25-o(1)}$ (layer 3, [[S37820]]) and $n^{4/3-o(1)}$ (layer $k\to\infty$, [[S37820]] / [[S38296]]), and break through the $n^2$ wall to reach [[S0622]] ($\chi(D^n_k)\ge n^{2+\epsilon}$) or [[S0023]] ($\chi(T^{\otimes n})\ge n^{2+\epsilon}$).

## Current state of the art (all adopted in `ledger/cards/`, up to S40221)

- **Layer 2:** $\chi(D^n_2)\ge n^{6/5}2^{-O(\sqrt{\log n})}$ and $\gamma(m,m)\ge m^{6/5}2^{-O(\sqrt{\log m})}$ ([[S37385]], refereed; milestone [[S1125]] proved).
- **Layer 3 and layer $k$:** product descent $\chi(\Psi\otimes W_m)\ge(m^2\chi(\Psi))^{2/5-o(1)}$ ([[S37700]], refereed) gives $\chi(D^n_3)\ge n^{32/25-o(1)}$ and $\chi(D^n_k)\ge n^{e_k-o(1)}$, $e_k=\frac43-\frac13(\frac25)^{k-1}\to\frac43$ ([[S37820]]).
- **$W$-tower:** summed descent $\chi(W_m^{\otimes J})\ge(Jm^2)^{2/3-o(1)}$ for $1+3\log_2m\le J\le m^3$ ([[S38296]], refereed). Height lemma [[S38018]]: $\chi(W_m^{\otimes J})\ge m^{2+\epsilon}$ for $J\le m^\eta$ ($\eta<\epsilon/2$) implies [[S0023]].
- **Why the current engine stalls at $n^{4/3}$ and dies at $n^2$:**
  1. Single-cluster R5 descents give $K\ge(\text{stages})\times(\pi/\Lambda(K))\le n\cdot n/\sqrt K\implies K\le n^{4/3}$ ([[S37742]], [[S37853]]).
  2. With black-box Sinha–Lovitz $\Lambda(K)=K^{1/2+o(1)}$ ([[S36660]], [[S36820]]), $\Lambda(n^2)\ge n\ge d_u$, so every closure argument comparing $d_u$ against $\Lambda(K)$ is completely silent at $K\ge n^2$.
  3. Rounds 58–61 proved sharp barriers to avoid redoing:
     - Certificate ceilings: Lemma P ($+|N|$ sign cost) caps single-Pauli R5 descents at $c^2/4$; Theorem CC caps at $c^{4/3}$ ([[S37853]], [[S37742]]). Note: **sign-refined Lemma P ([[S37880]]) removes $+|N|$**, fixing $\ge\frac{25}{57}|N|$ terms once $\mathrm{MST}_\delta(N)\le\pi_u-6$.
     - Spread/box decompositions defeat universal sharing laws at layers $\le3$ ([[S37940]], [[S37883]]); only existence forms work.
     - Witness forms (BK$^*$, BK$^*_{\dim}$) overshoot TG$'$ ([[S38721]]); scalar norm laws are circular ([[S39063]], [[S39064]]); cross-height relations alone cannot reach the height lemma ([[S38471]]).
     - Skeleton support uncertainty equals AND ([[S39401]]), and W-specific completions are TG$'$ modulo AND ([[S39407]], [[S39660]], [[S39782]]); twists do NOT block AND transfer ([[S39720]], [[S39780]]).
     - Sinha–Lovitz factor 2 is optimal for $H$-fixed, Pauli-average, and one-node code-valued identities ([[S39481]], [[S39483]], [[S39690]], [[S39692]]).
     - For GAIN of $W_m$: restriction arguments are capped by W-content $\kappa(U)$ ([[S39942]], [[S40130]]); scalar norm certificates cap at gain $\le2$ ([[S39981]], [[S40160]]); target-free certificate barriers cap $\mathrm{fs}(W_m)$ at $O(m^2)$ ([[S40131]]).

## Wave 1 lines (3 agents in parallel; IDs from S40400)

| line | file | ids | task |
|---|---|---|---|
| 01 | `01-signfree-directional-closure.md` | S40400–S40439 | **Sign-free & directional closure.** (a) Upgrade Theorem AC ([[S37382]]) to sign-free closure using $G_0=L_u\cap\bigcap_{w\in N}L_w$ and Fourier uncertainty on $X(G_0)$ (cost $\mathrm{MST}_\delta(N)+\log_2|N|+O(\log\log|N|)$ instead of $+|N|$), paired with sign-refined Lemma P ([[S37880]]). (b) Attack the locally-linear obstruction $w/u=(-1)^{x_B\cdot My}$ of directional closure ([[S37745]]) by putting locally-linear far terms on the Fourier-sparse side (cost $\log_2 K$) and separating by $y\in\mathbb F_2^R$. (c) Check multi-block closure on $Y_A\cup Y_B$ / $Y_A\cup Y_B\cup Y_C$ and global multi-centre packing at the $m^{6/5}$ / $m^{32/25}$ tight regime to push unconditional exponents above $6/5$, $32/25$, or $4/3$, or force shared-factor clusters beating $n^2$. |
| 02 | `02-direct-dicke-pg-and-layer2.md` | S40440–S40479 | **Direct $D^n_k$ closure, support-rank PG$_2$/PG$_k$, and layer-2/3 exponents.** (a) Apply frame change ([[S37300]]) + additive closure on $Y_I^{(k+1)}$ + S35500 to arbitrary weight-$k$ vectors: test whether this proves [[S35347]]/[[S35268]] (PG$_2$), [[S35227]] (DL$_2$), [[S34739]] (PG($\beta<3$)), and check what exponent it yields for [[S35211]] (PG below $3/2$, which gives [[S0023]]!) and [[S35352]] (PG$_k$). (b) Test direct $D^n_k$ closure (budget $d_u\le n$, not single block $n/k$) and multi-block/layer-2/3 mechanisms (NS($\eta$) [[S37976]], junk localization [[S35540]], layer-2 beyond $6/5$, layer-3 beyond $32/25$, general $k$ beyond $4/3$). |
| 03 | `03-beating-n2-extent-leverage-and-tower.md` | S40480–S40519 | **Direct assault on the $n^2$ wall.** Attack the root bottlenecks blocking $n^{2+\epsilon}$: (a) breaking $\Lambda(K)=K^{1/2}$ via conditioning $\tau(V)$ ([[S4580]], [[S4544]], [[S4547]], [[S4582]]), EXT$_\gamma$ ([[S39565]]), or AND$_{2+\epsilon}$ ([[S39404]]) through the open doors left by [[S39692]] (spectral/Gram/leverage/orthogonality, multi-level non-triangle-inequality identities, $Z$-type codes, adaptive charging); (b) multi-point leverage and the unit Gram matrix $P_U P_V P_U$ (RFSW [[S40221]], RDS [[S40162]]) and its weight-$k$ analogue $P_{\Lambda_k}P_VP_{\Lambda_k}$; (c) non-$\Lambda$ lower bounds in the $W$-tower window $[m^{4/3},m^{2+\epsilon})$ (PBIL$_\eta$ [[S38980]], GTG [[S39268]], imitation rank $\iota_5(m)$ [[S38947]]). |

## Rules for all Round 62 agents

1. **Follow `CLAUDE.md` and `ledger/README.md` strictly.** Never edit `ledger/` directly — write your report to `attacks/round62-dicke-beyond-32-25/<your-file>.md` and your proposed cards to `attacks/round62-dicke-beyond-32-25/cards-NN/` using `ledger/TEMPLATE.md` format and IDs ONLY from your assigned block.
2. **Dossiers & object indexes first.** Before stating any new card, check the dossier (`ledger/dossiers/dossier-<id>.md`) and object indexes (`ledger/OBJECTS.md` / `ledger/objects/object-<id>.md`) so you cite existing cards in `uses` instead of restating or duplicating refuted claims.
3. **Privacy:** Never read or leak `writeup/dicke-proxy/` or `attacks/dicke-program/`.
4. **Rigor & labels:** Label every claim **PROVED**, **SKETCH**, or **OPEN**, and tag **NORM-BASED** wherever S2303/extent/fidelity/Lemma Q enters. Every OPEN card must include a thorough **restatement check** (non-vacuous, non-circular, calibrated against known constructions and barriers).
5. **Computation:** Pure reasoning is primary. If you run a tiny Python sanity check for a finite case (e.g. checking an algebraic identity or small $n$), you MUST run it via `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 ...` per `scripts/README-MEMORY.md`, and keep scripts/logs clean or ephemeral (delete scratch scripts not cited by a card per Rule 8 of `ledger/README.md`).
6. **Attempts log:** For every existing open ledger card you attack without settling, include explicit `## Attempts` lines in your report (in the exact format of `ledger/README.md`) for the coordinator to append at adoption.
7. **Output structure:** Status line; `0 Inputs read`; `1 Claims` (with full self-contained proofs of every PROVED claim); `2 Obstruction` (smallest precise open statement, restatement-checked); `3 Attempts` (for existing open cards attacked); `4 Hand-back` (exact card file names in `cards-NN/` and concise summary).
