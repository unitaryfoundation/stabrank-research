# 53 — compute E(h) and test route-48 sharp prediction

Status: 2026-09-28 09:55, DONE (see Hand-back). **HEADLINE: $E(6)\le7$ verified exactly, and $2^7c=65>64=8^2$ at $p=8$ — 04 Conj 3.2 is REFUTED (any constant), $\sigma\ge6/\log_27\approx2.137$; 39 Conj 6.5 refuted ($m(6)\le6$).** Box `e-sa` deleted.

## HEADLINE (Proved, by exact computation over $\mathbb Q(i)$)
**Theorem 53.1 ($E(6)\le7$).** On $\F_2^6$ (coordinates $x_0..x_5$) let $\omega_j=(-1)^{q_j}$ with
- $q_1=0$
- $q_2=x_0+x_1+x_2+x_3+x_5+x_0x_1+x_0x_3+x_0x_4+x_1x_3+x_1x_4+x_2x_5+x_4x_5$
- $q_3=x_0+x_2+x_5+x_0x_1+x_0x_2+x_0x_3+x_0x_5+x_1x_2+x_1x_5+x_2x_3+x_2x_5+x_3x_4+x_3x_5$
- $q_4=x_2+x_5+x_0x_3+x_0x_5+x_1x_4+x_1x_5+x_2x_4+x_3x_4+x_4x_5$
- $q_5=x_1+x_2+x_3+x_4+x_0x_1+x_0x_2+x_0x_3+x_0x_4+x_1x_3+x_1x_4$
- $q_6=x_0+x_1+x_3+x_4+x_0x_1+x_0x_3+x_0x_4+x_1x_3+x_1x_4$
- $q_7=x_4+x_5+x_0x_1+x_1x_2+x_1x_4+x_2x_3+x_2x_4+x_3x_5$

Then
$$\tfrac18\big(\omega_1+\omega_2+\omega_3+\omega_4+\omega_5+\omega_7\big)+\tfrac14\,\omega_6=\delta_0\quad\text{on }\F_2^6 .$$
(Checked exactly at all 64 points by `ptcap_verify.py` on `e53_h6p7_s3.log`; a second, inequivalent-looking solution with the same coefficient pattern is in `e53_h6p7_s10.log`.) These are **real** Clifford phases (all $\Z_4$-linear parts even), linearly independent.

**Consequences (Proved).**
1. **$E(6)\le7<8=2^{6/2}$.** The sharp form $E(h)=2^{\lceil h/2\rceil}$ is false at $h=6$.
2. **04 Conj 3.2 is refuted directly, even at a power of two.** On $\F_2^7$ take the 7 phases $\omega_j\otimes1$ plus $1\otimes(-1)^{x_6}$ ($p=8$). Then $V=V_7\otimes1\oplus\C(1\otimes\chi)$ orthogonally, $P\delta_0=\delta_0^{(6)}\otimes\tfrac121+2^{-7}(1\otimes\chi)$, so
$$c_V(0)=\tfrac12+\tfrac1{128}=\tfrac{65}{128},\qquad 2^7c_V(0)=65>64=p^2 .$$
(Exact: `e53_h7p8_constructed.log`.) At $p=7$: $2^6\Gamma_7(6)=64>49$, ratio $64/49=1.306$.
3. **$\sigma\ge6/\log_27\approx2.137>2$ (any constant $C$ fails).** Tensor powers: $7^t$ phases span $\delta_0$ on $\F_2^{6t}$, so $\Gamma_{7^t}(6t)=1$ while $C\,(7^t)^2\,2^{-6t}=C(49/64)^t\to0$. By 48 Prop 1.5, $\sigma=\lim_t\log_2A(2^t)/t\ge\log_2(64)/\log_2 7$. E.g. $A(2^{17})\ge A(7^6)\ge2^{36}>(2^{17})^2$. **04 Conj 3.2 is dead permanently; route 48's equivalent statements ($\sigma=2$, $h_0(p)\le2\log_2p+O(1)$) are false.** What survives is 39 Conj 2.5 / 47.1($\epsilon$) ($\log_2A(p)$ polylog / $p^\epsilon$): $\log_2A(p)\ge2.137\log_2p$ is still logarithmic.
4. **39 Conj 6.5 is refuted: $m(6)\le6<8$.** The family is pm-independent ($\F_2$-rank of the 7 principal-minor vectors is 7), and with $\pi=1+i$, $\pi^6c_j$ is a unit exactly for the six coefficients $1/8$. So by 39 Cor 6.3, $\sum_{j\ne6}\mathrm{pm}(\beta_j)=z_1\cdots z_6$ in $\mathcal A_6$ — checked directly by the verifier. So $m(6)\le6<8$ (39 proved only $m(3)=m(4)=4$ and $m$ even; so $m(6)\in\{4,6\}$).
5. Also $E(7)\le E(6)E(1)=14$, $E(8)\le E(6)E(2)=14<16$, $E(12)\le49<64$, $E(6t)\le7^t$.

## 3. Route 52's $\rho$ on the minimal families (coordinator request; exact, `ptcap_verify.py`)
$\rho=\min_er(e)$ over admissible $e$ ($B_j=\beta_j-\beta_1$, $e^TB_je=0$ for all $j$, $r(e)=\mathrm{rank}_{\F_2}\{B_je\}$). All families below are **minimal** (linearly independent, all coefficients nonzero, so the representation is unique and no phase can be dropped).

| family | $h$ | $p$ | $\rho$ | $h-1$ | admissible $e$ | pm-rank |
|---|---|---|---|---|---|---|
| `e53_h5p7.log` | 5 | 7 | $2$ | 4 | 15 | 6 (dependent) |
| `e53_h6p7_s3.log` (Thm 53.1) | 6 | 7 | **3** | 5 | 63 (all; real phases) | 7 |
| `e53_h6p7_s10.log` | 6 | 7 | **3** | 5 | 63 | 7 |
| `e53_cw_h6.log` (constant weight) | 6 | 7 | **3** | 5 | 63 | 7 |

- **Every minimal $h=6$ family found has $\rho=3\ge3$** — per referee 58 this is the informative outcome: a minimal spanning family with $\rho\ge3$. Lemma 4.1 then gives only $7\ge2E(2)=4$. The previously known minimal families (gadget tensors) all had $\rho=1$. This does not refute Conj 6.3 (it is asymptotic, $f(p)=o(p)$; here $\rho=3<p=7$), but it is the first data point with $\rho>1$ at a family *below* the gadget count, and it refutes any hope of $f=O(1)$ with $f\le2$ on minimal families. Section 5 will add $h=7$ families if found.
- **Fewer than $2^{\lceil h/2\rceil}$ phases:** yes at $h=5$ ($7<8$) and $h=6$ ($7<8$).
- **$E(5)$ exactly: not feasible by exhaustion** (families of 6 phases: $\sim2^{67}$ orbits under $\mathrm{GL}_5\times$ phase multiplication). Search evidence: full-$b$-scan local search at $h=5,p=6$ (6 seeds $\times$ 55 min on the box plus local runs) never exceeds $c=0.7182$ ($2^5c=22.98$), far from $1$. So $4\le E(5)\le7$ (Proved: route 52 lower bound, our identity), and **$E(5)=7$ conjecturally**.

## 4. Sharp prediction $2^hc\le p^2$ ($p=2,4,8,16$) and $A(p)$ estimates
Best $2^hc_V(0)$ found (box, 55-min runs; values marked E are exact rationals from `ptcap_verify.py`). Since $2^d\Gamma_p(d)$ is nondecreasing in $d$ (pad a coordinate), a value at $h$ also holds for all larger $h$.

| $p$ | $h$ | best $2^hc$ | $p^2$ | verdict |
|---|---|---|---|---|
| 2 | 3, 4 | $4$ | 4 | $=p^2$ (Proved in 27) |
| 4 | 5–9 | $16$ | 16 | $=p^2$, no violation found (random-start searches; $h=10$ search too weak: $9.1$) |
| 8 | 7 | **$131/2=65.5$** (E, `e53_h7p8_best.log`) | 64 | **VIOLATION** |
| 8 | 7 | $65$ (E, explicit: S6$\otimes1$ + $1\otimes(-1)^{x_6}$) | 64 | **VIOLATION** |
| 16 | 9 | **$262$** (E, `e53_h9p16_best.log`) | 256 | **VIOLATION** |
| 15 | 9 | $2061/8=257.6$ (E) | 225 | ratio $1.145$ |

**So route 48's sharp prediction fails at $p=8$ and $p=16$, and 04 Conj 3.2 is refuted for every constant (Theorem 53.1, consequence 3).**

$A(p)=\sup_h2^h\Gamma_p(h)$, lower bounds (search or exact constructions; ratio $A/p^2$ in brackets):
- $p=2$: $4$ [1] (Proved); $p=3$: $7$ [0.78]; $p=4$: $16$ [1]; $p=5$: $19$ [0.76]; $p=6$: $28$ [0.78] (27's values).
- **$p=7$: $64$ [1.306]** (Theorem 53.1, exact).
- $p=8$: $65.5$ [1.023]; $p=9$: $69.6$ [0.86]; $p=10$: $85$ [0.85]; $p=11$: $104.3$ [0.86]; $p=12$: $112.3$ [0.78]; $p=13$: $160$ [0.95] (search, $h\le8$).
- **$p=14$: $256$ [1.306]** (S6 $\otimes$ gadget, exact capture 1 at $h=8$); $p=15$: $257.6$ [1.145]; $p=16$: $262$ [1.023].
- $p=7^t$: $A\ge64^t$, ratio $(64/49)^t\to\infty$. Along powers of two, $A(2^t)\ge2^{(6/\log_27)t-O(1)}$.

## 2. Constant-weight reformulation (Proved) and a pm-independent lower bound (Proved)
**Observation 2.1.** Multiply Theorem 53.1 by $8\omega_6$: with $f_j=q_j+q_6$ ($j\ne6$, six quadratic Boolean functions, $f_j(0)=0$),
$$\sum_{j\ne6}(-1)^{f_j(x)}=8\delta_0(x)-2,\quad\text{i.e.}\quad \#\{j:f_j(x)=1\}=4\ \text{ for every }x\ne0 .$$
So Theorem 53.1 is a **quadratic map $F:\F_2^6\to\F_2^6$ with $F(0)=0$ and $\lvert F(x)\rvert=4$ for all $x\ne0$.** Conversely:

**Lemma 2.2 (Proved).** If $F=(f_1,\dots,f_m):\F_2^h\to\F_2^m$ has quadratic coordinates, $F(0)=0$ and $\lvert F(x)\rvert=k\ge1$ for all $x\ne0$, then $\sum_j(-1)^{f_j}=(m-2k)+2k\,\delta_0$, so $E(h)\le m+1$ (and $\le m$ if $m=2k$). *Proof:* $(-1)^{f_j}$ are real Clifford phases; evaluate. $\square$

Linear $F$ need $m\ge2^h-1$ (constant-weight linear codes are replicated simplex codes); quadratic $F$ can be far shorter. `cw.cpp` searches for such $F$ by annealing on $\sum_{x\ne0}(\lvert F(x)\rvert-k)^2$; it re-finds $h=6,m=6,k=4$ in 5 seconds.

**Lemma 2.3 (pm-independent constant-weight families are still exponential; Proved).** In Lemma 2.2 suppose the $m+1$ phases $\{1,(-1)^{f_j}\}$ are linearly independent with $\F_2$-independent pm vectors. Then $h$ is even, $v_2(2k)=h/2$ (so $k\ge2^{h/2-1}$), and $m\ge\tfrac23(1-2^{-h})2^{h/2}$.
*Proof.* The unique coefficients are $c_j=1/(2k)$ and $c_0=(2k-m)/(2k)$. By 39 Cor 6.3 (proof), $\nu=\min v_\pi(\pi^hc)\ge0$ and $z_1\cdots z_h=\sum_{j\in J}\mathrm{pm}(\beta_j)$ with $J$ the unit positions. $J\ne\{0\}$ since $\mathrm{pm}(0)=1\ne z^{[h]}$, so some $f_j$ is a unit position: $v_\pi(\pi^h/2k)=h-2v_2(2k)=0$. Then $\sum_j\mathrm{wt}(f_j)=(2^h-1)k$ and $\mathrm{wt}(f_j)\le3\cdot2^{h-2}$ (quadratic, $f_j\ne$ const) give the bound on $m$. $\square$

So the constant-weight/pm-independent class gains at most a constant factor ($\frac23$) over $2^{h/2}$ at each $h$; S6 meets the bound at $h=6$ ($\frac23\cdot8\cdot\frac{63}{64}=5.25$, $m=6$). The exponent gain $\sigma\ge2.137$ comes from supermultiplicativity applied to the best small $h$: $\sigma\ge\sup_hh/\log_2E(h)$. Families that are **pm-dependent** (like the $h=5$ one) are not covered by Lemma 2.3 and could in principle be much shorter.

## 1. Tools and local results
- `ptcap.cpp`: iterated local search for $c_V(0)$. It fixes $\omega_1=1$ (WLOG) and replaces one phase at a time by the **exact best** phase among all $a\in\Z_4^h$ (a $\Z_4$-Fourier transform, cost $2\cdot4^h$ per vector) for a candidate set of quadratic parts $b$: all $b$ (full mode, $h\le6$) or neighbours at distance $1,2$ of the current $b$'s plus random ones. Perturbation + restarts.
- `ptcap_verify.py`: exact verification over $\mathbb Q(i)$ with Fractions: exact capture $c$ (rational), exact solution of $Wc=\delta_0$ with check, and the $\F_2$-rank of the principal-minor vectors (39 Lemma 6.1).
- Sanity: $h=2,p=2$ gives capture $1$ (the gadget $(-1)^{x_1+x_2+x_1x_2}$); $h=6,p=8$ and $h=7,p=8$ reach the Kerdock values $1$ and $1/2$ in seconds.

**Local results (full $b$-scan, many restarts; lower bounds on $\Gamma$ are exact numbers, "$E>$" statements are search evidence):**

| $h$ | $p$ | best $2^hc$ | note |
|---|---|---|---|
| 3 | 3 | $5.5$ | 21714 restarts, full scan: $E(3)=4$ (search; $E(3)\ge3$ Proved by hand) |
| 3 | 4 | $8$ ($c=1$) | $E(3)\le4$ |
| 4 | 3 | $7$ | $E(4)=4$ (search) |
| 4 | 4 | $16$ ($c=1$) | gadget |
| 5 | 4 | $16$ | |
| 5 | 5 | $18.33$ | |
| 5 | 6 | $22.84$ | |
| 5 | 7 | $32$ ($c=1$) | **$E(5)\le7$, verified exactly** |

**The $h=5$, $p=7$ identity (Proved by exact computation, `e53_h5p7.log`).** With $\omega=i^{Q}$, $Q(x)=\sum_sa_sx_s+2\sum_{st\in b}x_sx_t$, coordinates $0..4$:

| $j$ | $a$ | $b$ (pairs) | coefficient |
|---|---|---|---|
| 1 | 00000 | - | $1/8$ |
| 2 | 23121 | 02,03,04,13,14,23 | $1/8$ |
| 3 | 01323 | 01,02,04,12,13,23 | $1/8$ |
| 4 | 02202 | 12,14 | $1/4$ |
| 5 | 21123 | 04,24,34 | $1/8$ |
| 6 | 23321 | 02,03,12,14,24,34 | $1/8$ |
| 7 | 20000 | 01,02,04 | $1/8$ |

$\sum_jc_j\omega_j=\delta_0$ exactly on $\F_2^5$. The 7 phases are linearly independent, their $\F_2$ forms are distinct, and their pm vectors have $\F_2$-rank $6$ (so the family is not pm-independent; 39 Cor 6.3 does not apply). $7>2^{5/2}=5.66$, so this is consistent with the sharp conjecture $E(h)\ge2^{h/2}$.

## 0. Preliminary observation (now confirmed by Theorem 53.1)
- 01 §6 had already reported (numerically; nobody followed it up) $\mathrm{cap}_7=1$ for a point on a 6-flat (odd cube at $n=7$), i.e. $E(6)\le7<8=2^{6/2}$.
- If exact, then by supermultiplicativity (48 Prop 1.5) $A(7^t)\ge2^{6t}$, so $\sigma\ge6/\log_27\approx2.137>2$, which would refute 04 Conj 3.2 permanently (e.g. $A(2^{17})\ge A(7^6)\ge2^{36}>(2^{17})^2$). In general: **any $h$ with $E(h)<2^{h/2}$ gives $\sigma\ge h/\log_2E(h)>2$.** Also $E$ is monotone in $h$ (restrict to a hyperplane through $0$) and submultiplicative ($E(h+h')\le E(h)E(h')$, tensor).

## 5. $h=7,8$: no family below the tensor bounds found (search evidence)
- `ptcap` exact-capture hunts, 55 + 40 min on 224 cores: random starts ($h=7$, $p=8..11$; $h=8$, $p=11..15$) and starts seeded by S6 (padded, plus random phases; $h=7$, $p=9..13$; $h=8$, $p=10..13$; S6 $\otimes$ gadget minus one phase at $p=13$). Best captures: $h=7$: $p=11$: $0.645$, $p=12$: $0.707$, $p=13$: $0.786$; $h=8$: $p=12$: $0.439$, $p=13$: $0.637$. **None reached $1$.** So $E(7)\le14$ and $E(8)\le14$ stand (S6 $\otimes$ $\{1,(-1)^{x}\}$ and S6 $\otimes$ gadget); the searches suggest $E(7)\ge12$-ish and $E(8)\ge14$, but at $h\ge7$ the search is visibly weak (random starts at $h=8,p=12$ stay at $112=A(3)A(4)$).
- `cw` constant-weight annealing: $h=6$ found repeatedly; $h=7$ ($m=6..9$, all $k$), $h=8$ ($m=7..14$, $k=3..8$, incl. 64 runs at the 2-adically forced $k=8$), $h=9,10$: best energies $39$ ($h=7$), $200$ ($h=8$), $\ge500$ ($h\ge9$), never $0$. For $h$ odd this matches Lemma 2.3 (pm-independent constant-weight maps need $h$ even).
- $h=7$ exact family for route 52: S6 $\otimes\{1,(-1)^{x_6}\}$ ($p=14$, minimal) has $\rho=0$ (the new coordinate is a radical direction), as it must.
- Best exponent obtained: **$\sigma\ge\sup_hh/\log_2E(h)\ge6/\log_27=2.137$.** Improving it needs $E(8)\le13$, $E(9)\le18$, $E(10)\le25$ or $E(12)\le48$.

## Files
- Code: `ptcap.cpp` (search), `ptcap_verify.py` (exact verification: capture, coefficients, pm-rank, Cor 6.3 set, route-52 $\rho$), `cw.cpp` (constant-weight maps), `e53_inits.py`, `e53_summary.py`, `e53_cwsum.py`, `e53_anal6.py`, box scripts `e53_jobs*.sh`, `e53_launch*.sh`.
- Exact families: `e53_h5p7.log`, `e53_h6p7_s3.log`, `e53_h6p7_s10.log`, `e53_cw_h6.log`, `e53_h7p8_constructed.log`, `e53_h7p8_best.log`, `e53_h9p15_best.log`, `e53_h9p16_best.log`, `e53_h7p14_tensor.log`.
- All box logs: `results53.tgz`.

## Hand-back
**Main results.**
1. **Proved (exact computation, Thm 53.1): $E(6)\le7<8$.** Seven real Clifford phases $(-1)^{q_j}$ on $\F_2^6$ with $\frac18\sum_{j\ne6}\omega_j+\frac14\omega_6=\delta_0$. Equivalently (Obs 2.1) a quadratic map $F:\F_2^6\to\F_2^6$, $F(0)=0$, with $\lvert F(x)\rvert=4$ for every $x\ne0$. This confirms 01 §6's unnoticed "cap$_7=1$ at $d=6$".
2. **Refuted (Proved): 04 Conj 3.2 and route 48's sharp prediction, permanently.**
   - $p=7$: $2^6\Gamma_7(6)=64>49$.
   - $p=8$ (power of two): $2^7c=65$ exactly (S6 $\otimes1$ plus $1\otimes(-1)^{x_6}$), and $131/2$ by search, both $>64$.
   - $p=16$: $2^9c=262>256$ (exact).
   - Tensor powers: $\Gamma_{7^t}(6t)=1$, so no constant $C$ works, and **$\sigma\ge6/\log_27\approx2.137$** (48 Prop 1.5). So $h_0(p)\ge2.137\log_2p-O(1)$, and route 48's "$\sigma=2$" equivalences are all false.
   - 39 Conj 2.5 and 47.1($\epsilon$) are untouched: $\log_2A(p)$ is still logarithmic in $p$ in all data.
3. **Refuted (Proved): 39 Conj 6.5.** The S6 family is pm-independent. Its unit set $J$ (the six coefficients $1/8$) satisfies $\sum_J\mathrm{pm}(\beta_j)=z_1\cdots z_6$, checked directly. So $m(6)\le6<8$.
4. **Proved (Lemma 2.3):** pm-independent constant-weight families need $h$ even, $k\equiv2^{h/2-1}\pmod{2^{h/2}}$, and $m\ge\frac23(1-2^{-h})2^{h/2}$. S6 attains this at $h=6$. So this class gains at most a constant factor over $2^{h/2}$ at each $h$; the exponent gain comes only through supermultiplicativity.
5. **$E(h)$ table:**
   - $E(1)=E(2)=2$.
   - $E(3)=E(4)=4$ (route 52 Proved; our search agrees).
   - $4\le E(5)\le7$. Upper bound exact (a pm-dependent complex family, coefficients $\frac18,\dots,\frac14$). Search strongly suggests $E(5)=7$: 6 phases reach only $c=0.718$. An exact decision is infeasible ($\sim2^{67}$ orbits).
   - $E(6)\le7$. Search suggests $=7$: 6 phases reach only $0.444$.
   - $E(7)\le14$ and $E(8)\le14$ (tensor). No smaller family found; the search is weak there.
   - In general $E(6t)\le7^t$.
6. **Route 52 $\rho$ (coordinator request):**
   - Every minimal $h=6$ family found (3 distinct) has **$\rho=3$** (with $h-1=5$, $p=7$). This is the informative outcome that referee 58 asked for: a minimal spanning family with $\rho\ge3$. It rules out $f\le2$ in Conj 6.3 but does not refute $f=o(p)$.
   - The $h=5$ minimal family has $\rho=2$ ($h-1=4$).
   - The $h=7$ tensor family has $\rho=0$.
7. **$A(p)$ estimates**, as $A(p)$ [$A/p^2$]:
   - $p=2$: $4$ [1]; $p=3$: $7$ [.78]; $p=4$: $16$ [1]; $p=5$: $19$; $p=6$: $28$.
   - $p=7$: **$64$** [1.306]; $p=8$: $65.5$ [1.02]; $p=9$–$13$: $70$, $85$, $104$, $112$, $160$ [.78–.95].
   - $p=14$: **$256$** [1.306]; $p=15$: $257.6$; $p=16$: $262$.
   - $p=7^t$: $\ge64^t$.
   - For $p=4$, no family beat $16$ ($h\le9$).

**Best exponent obtained:** $\sigma\ge2.137$ (lower bound on the amplification exponent; bad news for the $N^2$-type conjectures). For the layer programme, 48 Thm 3 ($\max\mathrm{cap}\le32A(p)N^22^{-n}$) must now be used with $A(p)\ge p^{2.137}$. It is still polynomial, and polynomial is all the conditional theorems need (39 Conj 2.5 / 47.1).

**Next steps.**
- (i) Theory: find the structure behind S6. A constant-weight quadratic map is a clean object; is there an infinite family with $m\ll2^{h/2}$? That needs pm-dependent families by Lemma 2.3. Or prove $E(h)\ge c\,2^{h/2}$ for the constant-weight class in general.
- (ii) Route 52: test Conj 6.3 against S6-type families at larger $h$ once any are found.
- (iii) Numerics: a stronger $h=8$ search for $E(8)\le13$ (the only small case that would improve $\sigma$), e.g. symmetric ansätze (Frobenius- or $\mathrm{GL}$-orbit-invariant families), since plain annealing fails at $h=8$.

**Needs from other routes:** 48/39/47 should restate everything that used "$\sigma=2$" or "$C=1$" (e.g. 48 Cor 1.4 corollaries, the gadget-sharpness claims, 27's "$h$-independent $c_N$" table, which is false at $p=7$: $2^h\Gamma_7(6)=64$, not 37).

**Box status:** `e-sa` deleted (confirmed "DELETING" at 09:55); results in `results53.tgz`.
