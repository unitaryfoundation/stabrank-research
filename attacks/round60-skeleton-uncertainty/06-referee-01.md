# Round 60, referee 06 of line 01 (formulation)

Status: done. Every PROVED card of line 01 is Correct; S39400 needs a cosmetic fix. Report §1.4(d) is wrong as stated ("polylogarithmic"). The restatement checks of S39404, S39405 and S39407 are confirmed. The strategic verdict holds for support-size uncertainty only. The shape-sensitive input FSW ($\mathrm{fs}(W_m)\ge m^{2+\epsilon}$) escapes the point reduction, is weaker than QUP, and with a $Q$-weighted stall compression gives TG$'$ (new cards S39600–S39603). The window is unchanged.

## 0 Inputs read

- `00-brief.md`; `01-formulation.md` (all); cards S39400–S39409 in `cards-01/` (all).
- Ledger cards in full: S0040, S0067, S2303, S4483, S36660, S36820, S37382, S37384, S38018, S38190, S38191, S38470, S38721. INDEX rows: S0001–S0112, S4474–S4526, S36863–S37341, S37741–S38669, S38720–S39268. `attacks/round39-fullsupport/README.md`.
- Not read: `writeup/dicke-proxy/`, `attacks/dicke-program/`.

Notation as in S39400. $Q(c)=\mathrm{fs}(|0^c\rangle)$ (so $A(s)=\max\{\ell:Q(\ell)\le s\}$), $Q(0)=1$, $Q$ nondecreasing ([[S4483]]).

## 1 Verdicts per card

**S39400 (definition): Correct with a cosmetic fix.** The Description says "S39401 proves $A\le U<A+1$". $U$ is a supremum of values each $<A(s)+1$, so only $U\le A+1$ is proved (the card S39401 and the report say $\le$). Also cite [[S4483]] next to $K^D_{\rm eff}$ (see S39401).

**S39401 (point reduction): Correct.** Re-derived.
- (i) $\ell=\lfloor\mathrm{def}\rfloor\le d$. For a uniform $\ell$-flat $L\subseteq D$: $\Pr[x\in L]=2^{\ell-d}$; $\Pr[y\in L\mid x\in L]=\frac{2^\ell-1}{2^d-1}\le2^{\ell-d}$, strict for $\ell<d$ (if $\ell=d$ then $|S|=1$, $L=D$). $\mathbb EX=2^{\ell-\mathrm{def}}\in(\frac12,1]$, $\mathbb E X(X-1)<(\mathbb EX)^2$ (also when $|S|=1$), and $\mathbf 1[X=1]\ge X(2-X)$. So $\Pr[X=1]>0$. Bookkeeping: $\lfloor\mathrm{def}\rfloor\le A(\mathrm{ph}_D g)$ gives $\mathrm{def}<A(\mathrm{ph})+1$, and $U(s)\le A(s)+1$ since $A$ is nondecreasing. $A\le U$: $g=\delta_0$ on $\mathbb F_2^{A(s)}$. All correct.
- Restriction of a $\mathbb Z_4$-quadratic phase to a flat (checked): write $x=p+Mz$; over $\mathbb Z$, $u\oplus v=u+v-2uv$, and $\bigoplus_kw_k\equiv\sum_kw_k-2\sum_{k<l}w_kw_l\pmod4$ (terms of degree $\ge3$ carry a factor $4$). So each lifted coordinate $x_i$ is, mod 4, a $\mathbb Z_4$-linear form plus twice an $\mathbb F_2$-quadratic in $z$; $a_ix_i$ and $2b_{ij}x_ix_j$ stay of the form "linear $+\,2\cdot$quadratic" mod 4. So $i^{a(p+Mz)}$ is again a $\mathbb Z_4$-quadratic phase in $z$, and "phase on $D$" is coordinate-free. Correct.
- (ii) Correct (character expansion of $\mathbf 1_F$; $\dim(F\cap L)\ge\dim F+\dim L-d$ for flats meeting inside $D$). **But (ii) is dominated by [[S4483]]** (round 39, refereed): a term of codimension $c$ in $D$ costs $Q(c)\le2^c$ phases, not $2^c$. Write $K^D_Q(T)=\sum_{t:A_t\cap D\ne\emptyset}Q(c_t)$, $c_t=\dim D-\dim(A_t\cap D)$. Then $\mathrm{ph}_D(g)\le K^D_Q\le K^D_{\rm eff}$, and $K^L_Q\le K^D_Q$ for $L\subseteq D$ ($Q$ nondecreasing). Every compression hypothesis of line 01 can use $K_Q$; see §2.3.
- Novelty: (i) is the Valiant–Vazirani isolation lemma (random affine hashing isolates one element of a set of size about $2^\ell$ with constant probability), with the same second-moment proof. The application to phase counts is presumably folklore; not checked further.

**S39402 (flat-relative uncertainty): Correct.** Re-derived. $G=d+\ell-n$ is an integer. If $G>\Lambda(N)\,(>8)$ then $\ell\ge G\ge9$. Each nonzero $g_j|_L$ lives on $A_j\cap L$ of dimension $\ge G$. Translation invariance of $\hat g_j$ by $w$ is $g_j\chi_w=g_j$, i.e. $w\in V_j^\perp$, $w\cdot a_j=0$; this equals S36660's invariance space of $\hat g_j$ on its support. Its dimension is $\le\ell-G$. S36660(a) applies with $C=\mathbb F_2^\ell$, $I$ all coordinates, $\dim\pi_I(C)=\ell\ge2$, $\lambda=-c\ne0$, the identity holding at every point. Then $\mathrm{def}<\ell+1\le n-d+\Lambda(N)+1$. The *A-form* SKETCH is right: S36660 uses S2303(2) once, on $\lambda2^x\delta_0$ (support form). It is S36660's dual form composed with S39401(i).

**S39403 (calibration): Correct.** (a) Pairs are 1-flats; $\mathrm{def}_O(W_m)=m-1-\log_2m$. (b) Some term meets $D$, cost $\ge2^{\dim D-e}\ge2^{\mathrm{def}-e}$; at $J\le2$ products have $\le m^2/4+m$ terms and $K_{\rm eff}\ge2^{m^\theta-2}$. (c) The $A_i$ partition $\mathbb F_2^n\setminus\{0\}$; the costs $1+2+\dots+2^c$ add up; $c=0$ gives $\beta\ge1-\Phi(1)/n$. The "every term" reading is a SKETCH and only heuristic: (c) shows that one uncontrolled term can cost a full unit of deficit, not that $o(\mathrm{def})$ uncontrolled terms are fatal.
- Remark: with $K_Q$ in place of $K_{\rm eff}$, (b) becomes $K^D_Q\ge Q(\lceil\mathrm{def}_D\rceil-e)$. That refutes "$K_Q\le m^\zeta|T|$" at $J\le2$ only when $Q(m-2)>m^{\zeta}(m^2/4+m)$, which is true under QUP but not known unconditionally. The height-$\ge3$ restriction stays necessary for the $K_Q$ forms used with QUP.
- **Report §1.4(d) is wrong as stated** (it is not on a card). It says the support route on the common complete set certifies at most $A^{-1}(O(\delta^{-1}\log(1/\delta)\log m))$, "polylogarithmic in $m$". In fact $A^{-1}(x)\approx Q(x)$, and only $Q(x)\le7^{\lceil x/6\rceil}$ is known (S4532), so the cap is $m^{O(\delta^{-1}\log(1/\delta))}$. That is polylogarithmic iff $Q$ is polynomial, which is open. If $A(s)=O(\log s)$ (not refuted, S39404), the common complete set is a live domain. Fix in §3.

**S39404 (QUP$_\gamma$, open): restatement check confirmed.** By S39401 it is equivalent to $A(s)\le C's^\gamma$, i.e. $Q(\ell)\ge(\ell/C')^{1/\gamma}$. Its SKETCH ("what it buys alone") had one unchecked step: whether Lemma Q uses S2303 only through $A$. **Discharged:** [[S36820]] (Lemma Q) applies S2303(2) in support form to $\widehat{f|_X}$ (support $\le(r+1)2^\tau$ on an $x$-flat); [[S37382]] uses S36820 and S36660; [[S37384]] uses S37382. By S39401, every support-form use of S2303(2) becomes $\mathrm{def}<A(s)+1$. So under QUP$_\gamma$, $\Lambda$ may be replaced by $\Lambda_A(N)=9+\log_2N+A(s_N)=N^{\gamma+o(1)}$ throughout S38470's chain. Caution for later rounds: S2303(2) also has a peak form $\|g\|_\infty^2\le\mathcal B(s)\mathbb E|g|^2$. S39401 does **not** reduce the peak form to $A$, since a full-support $g$ can have a large peak; that form is the capture question S0067. Any chain that uses the peak form needs S0067, not QUP.

**S39405 (CMP$_{\rm abs}$, open): restatement check confirmed, with one sharpening.** If $\chi(W_m^{\otimes J(m)})\ge m^{2+\epsilon}$ there is no $T$ with $|T|<m^{2+\epsilon}$, so the statement is vacuous. Under TG$'$ with constant $\epsilon_{TG}$, the proof of S38191 gives this at $J(m)=O(\log m)\le m^\eta$ for every $\eta>0$ and large $m$ (set $J(m)=1$ below $m_0$). So TG$'$ ⇒ CMP$_{\rm abs}$ with $\epsilon_1=\epsilon_{TG}$. Under QUP, S39406 gives the converse. So "vacuous as claimed" holds exactly in the world where the hypothesis of S38018 holds at heights $\le m^\eta$; otherwise it is a real structural claim about sub-cap decompositions. The calibration ($J\ge3$) and the S39264 check (one sparse block has $\mathrm{def}_D\le m-1$) are both right: if $F$ is the block projection of $D$, then $|D\cap\mathrm{supp}|=|F\cap E|\,2^{\dim D-\dim F}$, so $\mathrm{def}=\dim F-\log_2|F\cap E|$; $\dim F=m$ forces $|F\cap E|=m$, and $\dim F\le m-1$ gives $\mathrm{def}\le m-1$.

**S39406 (QUP ∧ CMP$_{\rm abs}$ ⇒ S0023): Correct.** The chain $m\le\mathrm{def}_D<A(\mathrm{ph}_D)+1\le A(K_{\rm eff})+1\le C(m^\zeta|T|)^\gamma+1<Cm^{(2+\epsilon+\zeta)\gamma}+1$ is valid ($A$ nondecreasing; $A(s)\le Cs^\gamma$ from QUP applied to $\delta_0$). It contradicts $m\ge m_0'$ once $(2+\epsilon)\gamma<1$ and $\zeta\to0$. The quantifiers match S38018: fixed $\epsilon$, $\eta<\epsilon/2$, $J(m)\le m^\eta$, all large $m$.
- **Exponent condition checked, and it is sharp for this route.** With $K\le|T|^a$, contradiction iff $(2+\epsilon)a\gamma<1$ for some admissible $\epsilon$, i.e. $\gamma<\frac1{2a}$. Raising the deficit threshold does not help. Even the full deficit $\mathrm{def}_{O^J}\approx Jm\le m^{1+\eta}$ needs $(2+\epsilon)a\gamma<1+\eta$, and S38018 forces $\eta<\epsilon/2$; since $\frac{1+\epsilon/2}{2+\epsilon}=\frac12$, this is again $a\gamma<\frac12$. So $\gamma<\frac1{2a}$ is the true threshold of every support-deficit route through the height lemma. (PROVED, arithmetic.)

**S39407 (CMP$_{\rm stall}$, open): restatement check confirmed.**
- TG$'$ at $(\delta,\epsilon_{TG},m_0)$ ⇒ CMP$_{\rm stall}$ with $\epsilon_1=\epsilon_{TG}$, vacuously (a stall at $\epsilon\le\epsilon_1$ is a stall at $\epsilon_1$; same $j$-range).
- QUP ∧ CMP$_{\rm stall}$ ⇒ TG$'$ (S39408).
- So it is "TG$'$ modulo QUP", the S38721(ii) phenomenon.
- Calibration: S38721(iv) makes $(m,1)$ a high step for $m\ge m_1(\delta)$, so heights 2 are vacuous.
- But "modulo QUP" is an artefact of letting $D$ be any domain with $\mathrm{def}_D\ge m$. The worst such $D$ isolates a point on an $m$-flat, which forces $Q(m)\ge m^{2+\epsilon}$. With $D$ fixed to $O^{j+1}$ and $K_Q$ in place of $K_{\rm eff}$, the uncertainty input weakens to FSW (§2.2; cards S39600–S39603).

**S39408 (QUP ∧ CMP$_{\rm stall}$ ⇒ TG$'$): Correct.** Pick $\epsilon\le\epsilon_1$ with $(2+\epsilon)\gamma<1$, take $\zeta,m_0$, and enlarge to $m_0'$. A violation of S38190 at $(m,j)$ in range is a stall step with $|T|=\chi<m^{2+\epsilon}$, and the chain of S39406 contradicts it. TG$'$ holds with $(\delta,\epsilon,m_0')$, $\epsilon\in(0,1]$. The PG remark is a SKETCH, as labelled.

**S39409 (S0067 ⇒ QUP): Correct.** If $Q(\ell)\le p$ with $\ell\ge h=\lceil p^\epsilon\rceil$, restrict to an $h$-dimensional linear subspace $L\ni0$. The $p$ restricted phases are stabilizer states supported on $L$ whose span contains $\delta_0$, so $\Gamma_p(h)=1>\frac18$. Hence $A(p)<h\le2p^\epsilon$. Constant: $\mathrm{def}<A(\mathrm{ph})+1\le3\,\mathrm{ph}^\epsilon$ for $\mathrm{ph}\ge p_0$, and $\le(A(p_0)+1)\mathrm{ph}^\epsilon$ otherwise; $C=A(p_0)+3$ works. Formal note: `assumes: [S0067]` names a *question* card. The intended hypothesis is "S0067 has a positive answer at some $\epsilon<\frac12$". The coordinator should check that build.py accepts this.

**Report §1.5 SKETCH "QUP alone moves the window bottom to $m^{2/(1+\gamma)}$ only": Correct as a SKETCH, scoped.**
- Arithmetic: S38470 gives $K-g\ge m^2/(32D)$, $D=\Theta(\Lambda(K)\log m)$. With $\Lambda_A=K^{\gamma+o(1)}$ (justified above), a stall ($K-g<\delta g$) is excluded once $K^{1+\gamma+o(1)}\le\delta m^2/32$, i.e. below $m^{2/(1+\gamma)-o(1)}$.
- "Only" holds for *additive* descents. S38470 certifies at most $\lfloor m/4\rfloor(k+1)\le\lfloor m/4\rfloor m$ per block, so TG$'$ this way stops at $K\approx m^2/(4\delta)$. The summed descent S38296 with $\Lambda_A$ gives $\chi(W_m^{\otimes J})\ge(Jm^2)^{1/(1+\gamma)-o(1)}\le m^{2+\eta}$ at $J=m^\eta$, below S38018's threshold $m^{2+2\eta}$ for every $\gamma\ge0$.
- So QUP plus additive per-block certificates never reaches the goal. That QUP *alone* (by some other argument) cannot give TG$'$ is not shown. Read "only" as "through the product descent".

## 2 Strategic verdict

Line 01's verdict ("direction 1 does not separate from direction 2; skeleton uncertainty = QUP + a W-specific compression") is **right for support-size uncertainty and too strong in general.**

### 2.1 What S39401 does and does not cap (PROVED)

S39401 caps every principle whose conclusion depends on $g$ only through $|\mathrm{supp}\,g|$ and whose input is $\mathrm{ph}_D(g)$ (or any count that dominates $\mathrm{ph}_L$ after restriction, such as $K_{\rm eff}$ or $K_Q$). The cap is a statement about the extremal function, not about methods: the worst $g$ for $U$ is $\delta_0$. So no multi-flat argument can improve $U$ beyond $A+1$, and line 01 is right there.

It does not cap a principle whose conclusion depends on the **shape** of the support. For the W tower the relevant quantity is the phase count of the specific target on its natural domain, $\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$. S39401 only bounds this from below by $Q(\lfloor\mathrm{def}\rfloor)$, and it discards the gain over that bound.

### 2.2 The escape: FSW, the single-block gain over AND (PROVED relations, OPEN target)

Let $G(m)=\mathrm{fs}(W_m)/Q(m-1)$ (S39601, all PROVED):
- (a) $1\le G(m)\le\lfloor m/2\rfloor+2$. Lower: the hyperplane $\{x_2+\dots+x_m=0\}$ meets $\mathrm{supp}\,W_m$ only at $e_1$. Upper: S4483 with the pair decomposition.
- (b) $\frac12\mathrm{fs}(W_m)\le\mathrm{ph}_O(W_m|_O)\le\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$ for every $J\ge1$. Restrict to $O\times\{e_1\}^{J-1}$; extend phases off $O$ with $\mathbf 1_O=\frac12(1-(-1)^{|x|})$.
- (c) $\chi(W_m^{\otimes J})\le\mathrm{ph}_{O^J}(W_m^{\otimes J}|_{O^J})$.
- (d) QUP$_\gamma$ ⇒ $\mathrm{fs}(W_m)\ge Q(m-1)\ge((m-1)/C')^{1/\gamma}$.
- (e) A gain $G(m)\ge m^{\epsilon'}$ ⇒ $\mathrm{fs}(W_m)\ge m^{2+\epsilon'-o(1)}$, by S2303(3).

**FSW$_\epsilon$** (S39600, OPEN): $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$ for all large $m$. It is implied by QUP (d) and by a polynomial gain (e), and it is not known to imply QUP: (a) only gives $Q(m-1)\ge\mathrm{fs}(W_m)/(m/2+2)$. The gain $G(m)$ is exactly what the point reduction throws away. It measures whether the $m$ single-unit flats $L_i$ (each carrying a copy of the AND problem on $m-1$ bits) can share phases. That is the precise sense of "using the identity on many flats at once".
- Not blocked by S4484 at $k=1$: a gain $g$ there forces only $\chi(W_m)\ge g$, so gains up to $m/2$ are consistent.
- The upper bound in (a) comes from the pair decomposition, priced by S4483 at $Q(m-1)$ per pair. A small gain needs a phase decomposition of $W_m$ that is not cheaper through low-dimensional stabilizer terms. Under S4483 a decomposition into $K\ge\lceil m/2\rceil$ stabilizer terms of dimension $\le d$ costs at least $\lceil m/2\rceil\,Q(m-d)$. (READING: I did not check whether near-full or many-term decompositions of $W_m$ can bring $G$ down to $m^{o(1)}$.)
- It is the $k=1$ case of round 39's open question ($\mathrm{fs}(D^n_k)$ beyond quadratic), where the round-39 barriers (annihilator tests, Cayley flattenings, peak arguments) were built for $D^n_k$ at general $k$. Whether they block $k=1$ was not checked.

**Reduction** (S39603, PROVED): FSW$_{\epsilon'}$ ∧ CMP$^Q_{\rm stall}$ ⇒ TG$'$. CMP$^Q_{\rm stall}$ (S39602, OPEN) is S39407 with $D=O^{j+1}$ fixed and $K_Q$ in place of $K_{\rm eff}$. Proof: $|T|\ge m^{-\zeta}K^{O^{j+1}}_Q(T)\ge m^{-\zeta}\mathrm{ph}_{O^{j+1}}\ge m^{-\zeta}\mathrm{fs}(W_m)/2\ge m^{2+\epsilon'-\zeta}/2$, against $|T|<m^{2+\epsilon}$, $\epsilon<\epsilon'$. **No QUP and no deficit threshold are needed.** Restatement: TG$'$ ⇒ CMP$^Q_{\rm stall}$ vacuously, so it is "TG$'$ modulo FSW", and FSW is weaker than QUP. Not base-uniform: on $W_m\otimes T^{\otimes n}$ the same chain gives only $\chi\ge m^{-\zeta}\mathrm{fs}(W_m)/2$, with no growth in $n$, so S39264 does not bite.

**Corrected verdict.** Skeleton uncertainty = (an uncertainty input on the shape-fixed domain) + (a W-specific compression). The weakest uncertainty input found is FSW, which sits between QUP and nothing: QUP ⇒ FSW ⇐ polynomial gain. Direction 1 coincides with direction 2 only if $G(m)=m^{o(1)}$, i.e. only if $W_m$ is essentially as cheap in full-support phases as a point. That is open.

### 2.3 Q-weighted compression changes the line-02 target (PROVED arithmetic, reading SKETCH)

Line 01's concrete target (§2 of 01) asks every term to have total codimension $o(\log m)$ in $O^{j+1}$. With $j+1=\Theta(\log m)$ blocks, that means most terms miss no unit on most blocks. With $K_Q$ (S4483) the requirement is $\frac1{|T|}\sum_tQ(c_t)\le m^{\zeta}$:
- if $Q(c)=c^{B+o(1)}$: codimension $m^{o(1)}$ (for example polylogarithmic) suffices;
- if $Q(c)=\Theta(2^{\alpha c})$ (an idealization; SKETCH): use $\mathrm{ph}_{O^{j+1}}\ge Q((j+1)(m-2))$. It suffices that every term has dimension $\ge(j+1)+\frac{2+\epsilon}\alpha\log_2m+O(1)$ in $O^{j+1}$, which is $O_{\delta,\alpha}(\log m)$.

In both regimes the gap from the known "fewer than $\delta m$ missing units per block on average" is smaller than §1.11 of 01 states. Either way it is still an "every term" (Kraft-type) condition, as S39403(c) suggests.

### 2.4 Bottom line

No result of line 01 moves the exponent, and I agree that SUP in the support-deficit form is QUP ∧ CMP. The minimal finishing pair on this route is now **FSW ∧ CMP$^Q_{\rm stall}$ ⇒ TG$'$ (S39603)**. Its uncertainty half is a single-block, W-specific statement, $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$, that does not pass through AND. Recommended next step: attack $G(m)\ge m^{\epsilon'}$ (gain of $W_m$ over a point), or refute it with a non-black-box decomposition of $W_m$.

## 3 Fixes

For the coordinator (line 01's files are not edited):
1. **S39400 Description:** "$A\le U<A+1$" → "$A\le U\le A+1$".
2. **S39401:** add [[S4483]] to `related` and note in the Description that (ii) is dominated by S4483 ($Q(c)$ per term instead of $2^c$). Credit the isolation step (i) to Valiant–Vazirani. Replace the closing sentence "A skeleton principle that beats AND must use the identity on many flats at once" with: "a principle that beats AND must have a conclusion depending on the shape of $\mathrm{supp}\,g$, not only its size; see S39600–S39603".
3. **Report §1.4(d)** (no card): replace "polylogarithmic in $m$" with "at most $Q(\lfloor\mathrm{def}\rfloor+1)\le m^{O(\delta^{-1}\log(1/\delta))}$; polylogarithmic iff $Q$ is polynomial (open)". Remove the conclusion drawn from it. Keep the PROVED label only for the deficit formula $J(u-1-\log_2u)$.
4. **S39404 Description:** the "not checked for Lemma Q" caveat is discharged (S36820 and S37382 use S2303(2) in support form). Add: the peak form of S2303(2) is not reduced to $A$ by S39401.
5. **S39404 / report §1.5 / §2 obstruction:** read "QUP alone moves the bottom only to $m^{2/(1+\gamma)}$ and never past $m^2$" as "QUP fed into additive per-block descents (S38470, S38296)". The per-block cap stops these at $O(m^2/\delta)$, resp. at $Jm^2<m^{2+2\eta}$. No barrier against other uses of QUP is proved.
6. **S39405, S39407 (open):** correct as stated. Both can be weakened by replacing $K^D_{\rm eff}$ with $K^D_Q=\sum_tQ(c_t)$ (S4483); S39406/S39408 go through verbatim. S39602 records the $K_Q$ stall form at $D=O^{j+1}$.
7. **S39409:** `assumes: [S0067]` points at a question card. Check build.py; if it insists on conjectures, say "positive answer to S0067 at some $\epsilon<\frac12$" in the Statement (already there) and move S0067 to `uses`/`related`.
8. **Report §2 "Concrete open target for line 02":** replace "every term of total $Z$-codimension $o(\log m)$" with the $K_Q$ form $\frac1{|T|}\sum_tQ(c_t)\le m^{o(1)}$ on $O^{j+1}$ (§2.3), and add route B (S39603), which needs FSW instead of QUP.
9. **Verdict line "direction 1 does not separate from direction 2":** replace with "support-size uncertainty is the AND case (S39401). The shape-sensitive input FSW (S39600) is implied by QUP and by a polynomial gain of $W_m$ over a point, and is not known to imply QUP. FSW ∧ CMP$^Q_{\rm stall}$ ⇒ TG$'$ (S39603)."

## 4 New cards (`cards-06/`)

- `S39600-Conj-FSW-full-support-rank-of-W-m-is-superquadratic.md`: OPEN conjecture FSW$_\epsilon$.
- `S39601-gain-of-W-m-over-a-point-and-the-odd-product-domain.md`: PROVED relations (a)–(e) of §2.2.
- `S39602-Conj-CMP-Q-stall-Q-weighted-compression-on-the-odd-product-domain.md`: OPEN, the stall compression on $O^{j+1}$ with $K_Q$.
- `S39603-FSW-and-CMP-Q-stall-imply-TG-prime.md`: PROVED reduction, no QUP.

## Hand-back

Referee 06 of line 01. Report: `attacks/round60-skeleton-uncertainty/06-referee-01.md`. New cards in `cards-06/`, ids S39600–S39603. Goal and TG$'$ not proved; window unchanged.

Verdicts on line 01:
- `S39400` (def): Correct with fix ($U\le A+1$, not $<$).
- `S39401` (point reduction): Correct. The restriction of a $\mathbb Z_4$-phase to a flat and the floor/deficit bookkeeping both check. (i) is Valiant–Vazirani isolation; (ii) is dominated by S4483 ($Q(c)$ per term, not $2^c$).
- `S39402` (flat-relative, via S36660): Correct.
- `S39403` (calibration): Correct. Report §1.4(d) "polylogarithmic" is wrong: the cap is $Q(\cdot)\le m^{O(\delta^{-1}\log(1/\delta))}$, polylogarithmic only if $Q$ is polynomial.
- `S39406`, `S39408`: Correct. $\gamma<\frac1{2a}$ is the exact condition and stays sharp at any deficit threshold allowed by S38018.
- `S39409`: Correct. `assumes` names a question card; the coordinator should check build.py.
- Open `S39404`, `S39405`, `S39407`: restatements confirmed. CMP$_{\rm abs}$ is vacuous exactly when the tower bound holds at height $\le m^\eta$ (e.g. under TG$'$). CMP$_{\rm stall}$ is TG$'$ modulo QUP. The Lemma Q caveat is discharged: S36820 and S37382 use S2303(2) in support form.
- SKETCH "QUP moves the bottom to $m^{2/(1+\gamma)}$ only": Correct for additive descents (S38470/S38296 are capped at $O(m^2/\delta)$, resp. $Jm^2$); no general barrier.

Strategic verdict: holds for support-size uncertainty (S39401 is exact) but too strong in general. The gain $G(m)=\mathrm{fs}(W_m)/Q(m-1)\in[1,m/2+2]$ is what the point reduction discards.
- `S39600-Conj-FSW-full-support-rank-of-W-m-is-superquadratic.md` (OPEN): $\mathrm{fs}(W_m)\ge m^{2+\epsilon}$. Implied by QUP or by a polynomial gain; not known to imply QUP.
- `S39601-gain-of-W-m-over-a-point-and-the-odd-product-domain.md` (PROVED): the relations.
- `S39602-Conj-CMP-Q-stall-Q-weighted-compression-on-the-odd-product-domain.md` (OPEN): stall compression on $O^{j+1}$ priced by $Q$ (S4483). It allows codimension $m^{o(1)}$, not $o(\log m)$.
- `S39603-FSW-and-CMP-Q-stall-imply-TG-prime.md` (PROVED): FSW ∧ CMP$^Q_{\rm stall}$ ⇒ TG$'$, with no QUP.

Fixes 1–9 in §3.
