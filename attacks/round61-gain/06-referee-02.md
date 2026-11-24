# Round 61, referee 06 of line 02 (direct sum)

**Status:** done. Verdicts: S39940 Correct; S39941 Correct; **S39942 Correct** (main result re-derived in full); S39943 Correct with fixes (one Description sentence, unproved); S39944 Correct. The §2 restatement claim holds. The absolute form is equivalent to lossy GAIN up to a factor 2; the $\Gamma$ form is only sandwiched between GAIN and lossy GAIN. Both hold only because the canonical read set $O$ is the whole problem (§1.6). The certificate question has a yes answer: S4455, S4476 and S4517 are target-free and cap certificate proofs for $\mathrm{fs}(W_m)$ at order $m^2$ (§1.7, card S40131). Two new PROVED cards in `cards-06/`: S40130 sharpens the trace theorem (constant 2, clean groups cost 1, any read set $U$, an absolute form with no AND branch, and $\mathrm{fs}(W_5)\le4+Q(5)\le11$) and S40131. No line-02 file edited, no ledger edit, no code.

## 0 Inputs read

`00-brief.md`; `02-direct-sum.md` in full; cards S39940-S39944 in `cards-02/`; ledger cards S4484, S4532, S4455, S4476, S4517 (rows from `ledger/INDEX.md`); `attacks/round39-fullsupport/L04-note.md` §0-§6 (source of S4483/S4484); S39601 in `attacks/round60-skeleton-uncertainty/cards-06/`; `ledger/TEMPLATE.md`.

Notation as in line 02. Facts used without proof: phases restrict to phases on flats and extend from flats (L04 (P3)); products of phases are phases; $Q$ is nondecreasing, $Q(a+b)\le Q(a)Q(b)$, $Q(1)=Q(2)=2$, $Q(3)=Q(4)=4$, $Q(5)\ge5$ (S4485, S4523); $Q(6)\le7$ (S4532); a term $\tau\mathbf 1_A$ costs at most $Q(\mathrm{codim}A)$ phases (S4483).

## 1 Verdicts per card

### 1.1 S39940 (S4484 at $k=1$): **Correct**

Re-derived. S4484 (L04 Corollary 5) at $(n,k)=(m,1)$ has three clauses, and line 02 lists them correctly.
- $Q$-clauses. $7^{\lceil m/6\rceil}\le7^{5/6}\,7^{m/6}\le7\cdot2^{0.468m}$, since $\log_27/6=0.46789$. So $Q(m)\le\frac32 2^{\lceil m/2\rceil}/g$ holds whenever $g\le\frac3{14}2^{0.032m}$ (the margin is $0.5-0.46789=0.0321>0.032$). Clause (2) follows from $Q(m-1)\le Q(m)$. Clause (3) needs $g\le2^{m/2}-Q(m-1)$, and $Q(m-1)\le7\cdot2^{0.468(m-1)}$ makes this larger than $\frac3{14}2^{0.032m}$ for large $m$. PROVED.
- The operative clause is $g\le\chi(W_m)=\lceil m/2\rceil$, from $\mathrm{fs}\le\chi\,Q(m)$ (S4483). Put $g=\mathrm{fs}(W_m)/Q(m)$; then $G(m)\le\lceil m/2\rceil Q(m)/Q(m-1)$, and no clause gives a smaller upper bound. Clauses (2) and (3) only give $G\le\frac32 2^{\lceil m/2\rceil}/Q(m-1)$ and $\mathrm{fs}(W_m)\le2^{m/2}$, both exponential. S4484 gives no lower bound on $G$. (c) is correct.
- **Exactly what S4484 blocks at $k=1$.** For large $m$, the statement $\mathrm{fs}(W_m)\ge gQ(m)$ with $g>\lceil m/2\rceil$, which includes the full $m$-fold direct sum over $Q(m)$, and nothing below it. Over $Q(m-1)$ it blocks only $G>\lceil m/2\rceil Q(m)/Q(m-1)$, a threshold between $\lceil m/2\rceil$ and $2\lceil m/2\rceil$.
- Remark, no fix needed. On its own, S4484 bounds $G$ only by $\lceil m/2\rceil Q(m)/Q(m-1)\le2\lceil m/2\rceil$. The factor-2 sharing "two units on one line" is S39601(a) (L04 §4 test, pairs priced $Q(m-1)$), and the card cites it correctly in (b). The phrase "false by a factor about 2" in the Meaning should be read through S39601(a), not through S4484 alone.

### 1.2 S39941 (definitions): **Correct**

All items are well posed. $\mathrm{fs}_U$ is finite (the characters span) and equals 0 when $f|_U=0$. Flats in an isolating family are nonempty since $e_i\in F_i$, and $Q(0)=1$ makes $\Gamma$ defined. $R(S')$ exists because the trace is finite. $\kappa$ is a minimum over finitely many partitions. Facts checked:
- $\mathrm{aff}(S')$ is the set of odd vectors supported in $S'$, of dimension $|S'|-1$, so hulls of disjoint groups are disjoint.
- $R(S')=0$ iff $S'$ contains no edge of $\mathcal H_{\mathcal F}$: a trace point $e_B$ has weight $|B|$, and the weights $5,9,\dots$ are exactly the edges.
- Hence $\kappa\le\chi(\mathcal H_{\mathcal F})$, via the colour classes, and $\kappa\le\lceil t/4\rceil$.
- $F_i\cap\mathrm{aff}(S)=\{e_i\}$ iff $\vec F_i$ meets the even vectors supported in $S$ only in $0$, since $e_B+e_i$ runs over exactly those vectors.
- Canonical family: each $F_i=O\cap\{x_i=1\}$ is a flat of dimension $m-2$, $U=O$, and $\kappa=\lceil m/4\rceil$ (see §1.4(e)).

Cosmetic: "clean-compatible" in the Description is undefined; it means $F_i\cap\mathrm{aff}(S)=\{e_i\}$.

### 1.3 S39942 (trace theorem): **Correct**

I re-derived every step independently. All of it is PROVED.
- **Lower bound.** If $g|_U=W_m|_U$ then $g|_{F_i}=\delta_{e_i}$. Restriction to $F_i$, followed by an affine bijection $F_i\to\mathbb F_2^{\dim F_i}$ sending $e_i$ to 0, keeps phases phases. So $\mathrm{fs}_U(W_m)\ge Q(\dim F_i)$ for every $i$, and in particular $\ge Q(D)$.
- **Step 1 (shadow).**
  - Invariant. Suppose $V'\cap M_i=0$ and $w\notin V'+M_i$. If $v+w\in M_i$ with $v\in V'$, then $w\in V'+M_i$, a contradiction. So the invariant survives each step, and $w\notin V'$, so the dimension grows.
  - Termination. While $t\,2^{\dim V'+|S'|+1+D}<2^m$ the union $\bigcup_i(V'+M_i)$ is not everything. So at the end $\dim V'\ge m-|S'|-1-D-\log_2t$. This needs no separate case: when the right side is $\le0$, $V'=0$ is allowed.
  - $A$ is a flat of the claimed dimension: $\vec{\mathrm{aff}}(S')\subseteq L\subseteq M_i$ and $V'\cap M_i=0$ give a direct sum. Then $\mathrm{codim}A\le D+2+\log_2t$, and since the codimension is an integer, $\le D+2+\lfloor\log_2t\rfloor$.
  - The containment $A\cap F_i\subseteq\mathrm{aff}(S')$ holds for every $i\in S$, including $i\notin S'$: from $a+v=e_i+f$ we get $v\in L+\langle e_i\rangle+\vec F_i=M_i$, so $v=0$.
  - Also $\mathrm{codim}A=m+1-|S'|-\dim V'\le m+1-|S'|$, a bound line 02 does not state (it is used in S40130).
- **Step 2 (one group).**
  - $p_R(1)=1$, and $p_R(4s+1)=0$ for $1\le s\le R$, because the $s$-th factor vanishes. The roots are exactly $5,9,\dots,4R+1$.
  - Span. $p_R(|x_{S'}|)$ is a polynomial of degree $\le R$ in $x_i$, $i\in S'$. Its multilinearisation uses the monomials $x_T$, $|T|\le R$, and each $x_T$ is a combination of characters $(-1)^{v\cdot x}$ with $\mathrm{supp}\,v\subseteq T$. Equivalently via Krawtchouk: $K_k(w)=\sum_{|v|=k,\,\mathrm{supp}\,v\subseteq S'}(-1)^{v\cdot x}$ has degree exactly $k$ in $w=|x_{S'}|$, so $K_0,\dots,K_R$ span the polynomials of degree $\le R$. Either way the span has $\binom{|S'|}{\le R}$ characters.
  - $f_4=\frac14\sum_ki^{k(|x|-1)}$ is 4 phases. Counting products gives $\mathrm{fs}(g_{S'})\le4\binom{|S'|}{\le R}Q(\mathrm{codim}A)$.
  - Values on the trace (odd sums of units of $S'$, so $|x|=|x_{S'}|$): weight $\equiv3$ gives 0; weight 1 gives 1; weights $5,\dots,4R+1$ give 0; heavier weights $\equiv1$ do not occur.
- **Step 3 (sum).** Each $x\in U$ lies in at most one shadow, because $A_j\cap U\subseteq\mathrm{aff}(S_j)$ and the hulls are disjoint. A point of $U$ outside all shadows is not a unit: the units in $U$ are exactly $e_i$, $i\in S$, and each lies in its own hull. Within the upper bound, isolation is used only here, and only to know which units lie in $U$.
- **Clean case, and $\Gamma$.** In the clean case the trace is the set of units, so $g=\mathbf 1_A$ works. For $\Gamma$, use $Q(D+\ell)\le Q(D)Q(\ell)$.
- **Tests.**
  - $m=4$: $f_4=W_4$ on $\mathbb F_2^4$, the only weight $\equiv1$ being 1, so $\le4=\mathrm{fs}(D^4_1)$ (S4485).
  - $m=5$: $f_4\frac{5-|x|}4$ equals $1$ at weight 1 and $0$ at weight 5.
  - $t=2$: $\mathrm{aff}\{e_a,e_b\}=\{e_a,e_b\}$, so every two-unit family is clean, with $\Gamma\le Q(3)=4$.
  - All three check.

**Sharpenings (PROVED, card S40130; S39942 stays true as stated).**
1. The trace lies in the odd coset $O$, and on $O$ the function $f_4$ equals $f_2:=\frac12(1+i^{|x|+3})$, which is 2 phases. So the constant 4 can be 2.
2. A clean group, one whose trace is just its units, needs no $f$-factor: it costs $Q(\mathrm{codim}A)$.
3. Step 1 never uses isolation, so the upper bound holds for any union of $N$ flats of dimension $\le D$, with $\log_2t$ replaced by $\log_2N$.
4. $\mathrm{codim}A\le m+1-|S_j|$ gives an absolute form, below.

**"Groups of four are always free" (§1.4(f)).** True in the sense stated: a group of $\le4$ units has trace weights 1 and 3 only, so $R=0$ and $\kappa\le\lceil t/4\rceil$. The gloss, "S4484's pair sharing (two per price) extended to four per four prices", is misleading.
- Four per four prices is the singleton rate. With the theorem's constant 4, $\kappa\le\lceil t/4\rceil$ gives only $\Gamma\le4\lceil t/4\rceil Q(\ell)\ge tQ(\ell)$, the same as $t$ singletons (a singleton is clean and costs $Q(D+\ell)$).
- Pairs are always clean, so they cost one price per two units. The theorem's $\kappa$-form charges them 4.
- With sharpening 1, a group of four costs $2Q(\cdot)$. That is again one price per two units: no better than pairs, but no longer worse.
- Sharing beyond rate $\frac12$ comes only from large groups with $R=0$, or from paying for heavy sums.

Fix F3 below.

### 1.4 S39943 (consequences): **Correct with fixes** (Description only; the Statement is right)

- **(a)** PROVED. With $\ell=\lfloor\log_2t\rfloor+2\le\log_2t+2$ we get $Q(\ell)\le7^{\lceil\ell/6\rceil}\le7^{(\ell+5)/6}\le7^{7/6}\,t^{\log_27/6}$. Here $7^{7/6}=7\cdot7^{1/6}=7\cdot1.3831=9.68\le9.7$ and $\log_27/6=0.4679\le0.468$. Also $4\cdot9.68=38.7\le39$. With sharpening 1 of §1.3 the constants become $9.7$ (clean) and $19.4\le20$.
- **(b)** PROVED. $m^\eta\le\Gamma\le4\kappa Q(\ell_m)$ with $\ell_m=\lfloor\log_2m\rfloor+2$ ($Q$ is monotone and $t\le m$). If $\kappa<m^{\eta/2}/4$, then $Q(\ell_m)>m^{\eta/2}\ge2^{\eta(\ell_m-2)/2}$. And $\kappa\le\chi(\mathcal H)$.
  - Comment: the AND branch comes from normalising by $Q(D)$. For GAIN$_\eta$ itself, i.e. normalising by $Q(m-1)$, it disappears. Every read set certifies $\mathrm{fs}_U(W_m)\le2\kappa(U)Q(m-1)$ (S40130(b)), so GAIN$_\eta$ through a read set needs $\kappa\ge m^\eta/2$ outright. For lossy targets $m^\eta Q(cm)$ the branch is genuine: it says $Q(D+\ell)/Q(D)\ge m^{\eta/2}$, hence $Q(\ell)\ge m^{\eta/2}$ by submultiplicativity.
- **(c)** PROVED: Step 1 with $S'=S$. **Fix F1.** Both the Description ("which is $O(1)$ if $Q$ is polynomial") and report §1.4(c) ("this ratio is $1+o(1)$") are unproved as stated.
  - A nondecreasing, polynomially bounded $Q$ can jump at a particular $D$.
  - What is true: $Q(D+\ell)/Q(D)\le Q(\ell)$ by submultiplicativity, so if $Q(n)\le n^C$ the ratio is at most $(\log_2m+2)^C$, polylogarithmic. The ratio is $1+o(1)$ only for regularly varying $Q$.
  - The clean statement is absolute (S40130(b)): a clean read set with $\ge2$ units has $\mathrm{fs}_U(W_m)\le Q(m+1-t)\le Q(m-1)$. So a clean direct sum never certifies more than the trivial bound $\mathrm{fs}(W_m)\ge Q(m-1)$, whatever $Q$ is.
- **(d)** PROVED.
  - $\Pr[u\in\vec F_i]=(2^D-1)/(2^m-1)\le2^{D-m}$.
  - The vectors to avoid: for cleanness, the $2^{t-1}-1$ nonzero even vectors supported in $S$, which also covers isolation from units in $S$; for isolation, the $m-t$ vectors $e_i+e_j$ with $j\notin S$.
  - Union bound: the failure probability is $\le t(2^{t-1}+m)2^{D-m}$. Under $D\le m-t-2\log_2m-\omega(1)$ the two parts are $\le\frac t{2m^2}2^{-\omega(1)}$ and $\le2^{-t-\omega(1)}$.
  - Independence of the $\vec F_i$ is not needed.
- **(e)** PROVED.
  - The $F_i$ are flats of dimension $m-2$, isolating, with union $O$.
  - $\mathrm{fs}_O=\mathrm{ph}_O$, because phases on $O$ extend (L04 (P3), retraction).
  - $\mathrm{fs}\le2\,\mathrm{ph}_O$ by multiplying by $\mathbf 1_O$ (S39601(b)).
  - $\kappa=\lceil m/4\rceil$: on $O$ a group of $s\ge5$ units has $R=\lfloor(s-1)/4\rfloor\ge1$ and costs $\binom s{\le R}\ge s+1>\lceil s/4\rceil$, so splitting it into fours is cheaper.
  - Sub-simplex: the trace on $\mathbb F_2^R\times0$ is $O_R$, so $\Gamma\ge\frac12\mathrm{fs}(W_r)/Q(r-2)\ge\frac12G(r)$.
- Title and Meaning: "a gain $m^\eta$ needs W-content $\kappa\ge m^{\eta/2}/4$ or exponential AND at scale $\log m$" is right for $\Gamma$. See (b) for the sharper form at normalisation $Q(m-1)$.

### 1.5 S39944 (weight windows): **Correct**

All PROVED.
- **(a)** $p_R(|x|)$ lies in the span of the $\binom m{\le R}$ characters of weight $\le R$ (Krawtchouk basis as in §1.3), and $f_4$ is 4 phases. On weights $\not\equiv1$ both $g_R$ and $W_m$ vanish. At weights $1,5,\dots,4R+1$ the values are $1,0,\dots,0$. At $4R+5,4R+9,\dots$ the value is $p_R(w)\ne0$, since the roots of $p_R$ are exactly $5,\dots,4R+1$. So $\mathrm{supp}\,h_R$ is exactly $\{|x|\equiv1\ (4),\ |x|\ge4R+5\}$, not merely contained in it.
- **(b)** Direct. The counts check: $4(m+1)$ at $R=1$, and $4(1+m+\binom m2)=2m^2+2m+4$ at $R=2$.
- **(c)** Subadditivity of $\mathrm{fs}$. The FSW and GAIN equivalences follow because $O(m^2)=o(m^{2+\eta}/\log m)$.
- **(d)**
  - The flat $\{x_1=1\}$ meets the window in $e_1$ plus a ball of radius $4R+3$, where $W_m=\delta_{e_1}$; translate.
  - Upper bound for the point: $\mathbf 1[|y|\equiv0\ (4)]\prod_{s\le R}(1-|y|/4s)$ is 1 at 0, 0 at $4,8,\dots,4R$, and 0 off residue 0. So it equals $\delta_0$ on the ball of radius $4R+3$.
  - $Q\ge Q^{(r)}$ because $\mathrm{fs}_U$ is monotone in $U$.
- **The FSW claim, precisely.** If a set $U$ has $\mathrm{fs}_U(W_m)>2m^2+2m+4$, then $U$ contains a point of weight $\equiv1\ (4)$ and $\ge13$. For large $m$ every proof of FSW proves such a bound on its read set, so the reading "every proof of FSW reads such a point" is right.
- **Report only (not the card), fix F4.** The "smallest window not excluded" in report §2 is radius 13, not 16. $\{|x|\le13\}$ already contains weight 13, so S39944 caps it only by $4\binom m{\le3}$. WIN$_{13}$ is weaker than WIN$_{16}$ and still implies FSW.

### 1.6 The restatement claim of report §2 (and S39943(e))

There are two forms, and they differ.
- **Absolute form** (report §2 item 1): "some isolating family with $D\ge cm$ has $\mathrm{fs}_U(W_m)\ge m^\eta Q(cm)$".
  - It implies the lossy form $\mathrm{fs}(W_m)\ge m^\eta Q(cm)$, because $\mathrm{fs}\ge\mathrm{fs}_U$.
  - Conversely, the canonical family has $\mathrm{fs}_O\ge\frac12\mathrm{fs}$ and $D=m-2\ge cm$.
  - So it is **equivalent to lossy GAIN up to the factor 2** (exponent $\eta'<\eta$ for large $m$). Correct.
- **$\Gamma$ form** (§1.4(e)): "some family with $D\ge c'm$ has $\Gamma\ge m^\eta$". This is only a sandwich: GAIN$_{\eta'}$ ($\eta'>\eta$) implies it, and it implies lossy GAIN$_\eta$ with constant $c'$. It is not equivalent to GAIN$_\eta$. Lossy GAIN does not give $\Gamma\ge m^\eta$ on the canonical family unless $Q(cm)$ and $Q(m-2)$ are comparable. The report's wording, "is GAIN, up to the lossy relaxation the brief already allows", is accurate as a sandwich.
- **Why the equivalence holds, and what it means.** The canonical family's read set is $O$, which is the whole problem up to a factor 2. So "direct-sum argument" as defined in S39941 is **not a restricted class of arguments**. It contains every argument, through $U=O$. What restricts is the read set's W-content. The barrier S39942 bites exactly on read sets with small $\kappa$, and on $O$ it is vacuous: $4\lceil m/4\rceil Q(\ell)$, against the known $\lfloor m/2\rfloor+2$. The claim "the direct-sum route has no weaker sufficient statement" is true, but by this tautology, not by a theorem about direct sums.
- **The rest of the report §2 restatement check is correct**, except one item:
  - "never better than pairing" is false once $f_2$ is used (fix F2).
  - The global groups-of-four form is $\sum_j\mathbf 1_{\mathrm{aff}(S_j)}f_2$, where $\mathbf 1_{\mathrm{aff}(S_j)}f_2$ costs $2Q(m-3)$. For $4\mid m$ it gives $\mathrm{fs}(W_m)\le\frac m2Q(m-3)$, at least as good as pairing's $\frac m2Q(m-1)$, and strictly better whenever $Q(m-1)>Q(m-3)$.
  - Small cases (S40130(d)): $\mathrm{fs}(W_5)\le2Q(2)+Q(5)\le11$, so $G(5)\le\frac{11}4$; and $\mathrm{fs}(W_6)\le2Q(3)+Q(5)$, so $G(6)\le1+8/Q(5)\le\frac{13}5$, using $5\le Q(5)\le7$.
  - This does not touch the obstruction: both bounds are $\Theta(m)$ times $Q$.

### 1.7 Line 02's unchecked question: do S4455, S4476, S4517 cap certificate proofs for $\mathrm{fs}(W_m)$ at order $m^2$?

**Yes (PROVED, card S40131).** All three barriers are target-free: each produces a list of phases that no functional of the class annihilates. A certificate for any target $f$ (a functional $\mu$ with $\mu(\Phi)=0$ and $\mu(f)\ne0$) is in particular a functional that annihilates $\Phi$, so the same lists defeat every target, $W_m$ included.
- **S4517 (single witness, stabilizer states).** Its statement already reads "some list of at most $1.28(\frac{n^2}2+\frac32n+2)+1$ phases has no stabilizer state orthogonal to all of them". So no stabilizer certificate exists for $W_m$, nor for $W_m|_U$ with $\psi$ supported in $U$. Cap: $0.64m^2+O(m)$.
- **S4455 (stabilizer certificates and Pauli elimination).**
  - The union bound runs over all stabilizer states, at most $2^{n^2/2+3n/2+2}$ of them. Each fixed $\psi$ has $\Pr_\phi[\langle\psi,\phi\rangle\ne0]>0.41$ independently of the target: a uniform phase restricted to $\mathrm{supp}\,\psi$ and divided by $\psi$ is a uniform phase there.
  - Pauli elimination needs one extra step for $W_m$, because $\Pi W_m$ is not a stabilizer state. If $\Pi\phi=0$ for all $\phi\in\Phi$ and $\Pi W_m\ne0$, then $0\ne\|\Pi W_m\|^2=\sum_i\langle\Pi\delta_{e_i},W_m\rangle$. So some $\Pi\delta_{e_i}$ is nonzero, is a stabilizer state, is orthogonal to $\Phi$ (as $\Pi$ is a self-adjoint projector), and pairs nonzero with $W_m$. Pauli elimination therefore reduces to stabilizer certificates.
  - Cap: $\frac23m^2+2m+3$.
- **S4476 (Gauss covers).**
  - For $W_m$ the identity reads $\sum_lc_lG(\rho\phi_l)=\sum_i\rho(e_i)$. So the test has to hit only those $\rho\in\mathcal P_m$ with $\sum_i\rho(e_i)\ne0$.
  - The least size of such a family is at most $\mathrm{cov}(m)\le\lceil1.32(\binom m2+2m)\rceil+1=0.66m^2+O(m)$.
- **Consequence.** These certificate methods prove at most about $0.66m^2$ for $\mathrm{fs}(W_m)$ or $\mathrm{fs}_U(W_m)$. FSW, and GAIN$_\eta$ for every $\eta>0$, need $m^{2+\eta}/(288\log_2m+O(1))$ (S39601(e)), so these methods cannot prove them. Line 02's conditional therefore holds: a proof of FSW must also leave this class.
- **Not capped:**
  - certificate classes of size $2^{\omega(m^2)}$ (S4517 Description: for instance sums of $\ge m^\epsilon$ phases);
  - arguments that use the hypothesis $W_m\in\mathrm{span}\,\Phi$;
  - relative arguments, i.e. reductions that compare $\mathrm{fs}(W_m)$ with $Q$ rather than certify an absolute number.

  GAIN is naturally relative, so the cap removes absolute certificate proofs only.

## 2 Strategic note and scope

### 2.1 Exactly which arguments S39942 covers

1. **Covered.** Every argument whose conclusion is a lower bound on $\mathrm{fs}_U(W_m)$ with $U=U_{\mathcal F}$. Equivalently, every argument that uses the hypothetical identity $\sum_jc_j\phi_j=W_m$ only at points of $U$. It may use anything about phases:
   - restriction to the flats $F_i$, with one coefficient vector shared by all of them;
   - Gram, norm, stable-rank or uncertainty arguments applied to the restricted identity;
   - certificates supported in $U$.

   All of these certify at most $\Gamma\le4\kappa(\mathcal F)Q(\lfloor\log_2t\rfloor+2)$. In the sharpened absolute form (S40130(b)) they certify at most $G(m)\ge2\kappa(U)$, and at most $G(m)\ge1$ for a clean read set with $\ge2$ units.
2. **Isolation is inessential for the upper bound.** It is used only for the lower bound $Q(D)$ and in Step 3. The upper bound holds for any read set that is a union of $N$ flats of dimension $\le D$ (with $\log_2N$ in place of $\log_2t$). In absolute form it holds for every $U\subseteq\mathbb F_2^m$ (S40130(a)). So the barrier is a statement about **read sets**, not about flats.
3. **Where it bites.** On read sets of small W-content:
   - clean families;
   - random lossy flats (S39943(d));
   - families whose heavy hypergraph has chromatic number $m^{o(1)}$;
   - and, with S39944, any read set avoiding the weights $13,17,\dots$.
4. **Where it says nothing.** On read sets with $\kappa(U)\ge m^\eta$: the canonical family ($U=O$, equivalent to the whole problem up to a factor 2), $\mathbb F_2^m$ itself, and any set containing many heavy odd unit sums. So it does not touch:
   - arguments using the global identity: line 03's norm, Gram and uncertainty arguments on $\mathbb F_2^m$, and symmetrisation;
   - relative arguments (reductions);
   - any upper bound on $\mathrm{fs}(W_m)$ itself. S39942 bounds $\mathrm{fs}_U$, not $\mathrm{fs}$.

### 2.2 What the line established, strategically

- The brief offered three outcomes; line 02 delivers the third, a sharing mechanism that defeats every direct-sum argument on low-W-content read sets. The mechanism is explicit: shadow flats or unit hulls, times $f_2$ (or $f_4$), times low-degree weight polynomials. I confirm it in full. It is the right negative result. Multiplicative direct sums are false on every read set whose heavy hypergraph is sparse in the colouring sense, and they fail exactly because one flat of codimension about $D+\log t$ carries all $t$ point problems.
- **Necessary condition for any read-set proof of GAIN$_\eta$ (PROVED, S40130).** The read set $U$ needs $\kappa(U)\ge m^\eta/2$, hence $\chi(\mathcal H_U)\ge m^\eta/2$, where $\mathcal H_U$ is the heavy hypergraph of odd unit sums of weight $\equiv1\ (4)$, $\ge5$, lying in $U$. For FSW the read set must also contain a point of weight $\ge13$, $\equiv1\ (4)$ (S39944). There is no AND escape at normalisation $Q(m-1)$. The AND branch of S39943(b) appears only for lossy targets normalised by $Q(D)$.
- **Natural next target (OPEN, not carded; it is line 02's window remark restricted to the odd coset).** $U_{13}=O\cap\{|x|\le13\}$ passes both tests: $\kappa(U_{13})=\lceil m/4\rceil$, and its cap is $4\binom m{\le3}=O(m^3)$. A bound $\mathrm{fs}_{U_{13}}(W_m)\ge m^{2+\epsilon}$ would give FSW on a polynomial-size domain. The certificate classes of S40131 cannot reach it.
- **For line 04 (constructions).** The trace mechanism is also a construction. It gives $\mathrm{fs}(W_m)\le\frac m2Q(m-3)$ for $4\mid m$, and $G(5)\le\frac{11}4$, $G(6)\le\frac{13}5$ (S40130(d)), both better than S39601(a). It goes through stabilizer terms of codimension $m-3$, so it does not contradict the pricing reading of S39601: $G=m^{o(1)}$ still needs to avoid low-dimensional stabilizer terms.
- **Adoption.** Recommend S39940, S39941, S39942 and S39944 as they stand, S39943 after fix F1, and S40130 and S40131 (each needs its own referee).

## 3 Fixes

No card Statement needs to change, so no card is superseded. All fixes go to Descriptions or to the report. The coordinator applies them; I did not edit line 02's files.

- **F1 (S39943 Description, Meaning bullet 1; report §1.4(c) and (d)).** Replace "which is $O(1)$ if $Q$ is polynomial" and "if $Q$ is polynomial this ratio is $1+o(1)$" with: "at most $Q(\ell)$ by submultiplicativity, so polylogarithmic if $Q(n)\le n^C$, and $1+o(1)$ if $Q$ is regularly varying. In absolute terms a clean read set with $\ge2$ units certifies nothing beyond $\mathrm{fs}(W_m)\ge Q(m-1)$ (S40130(b))."
- **F2 (report §2, restatement check, "global form").** "never better than pairing since $Q(m-1)\le2Q(m-3)$" is an artifact of the constant 4. With $f_2=\frac12(1+i^{|x|+3})$ on the hulls, the global groups-of-four form costs $2\lfloor m/4\rfloor Q(m-3)+r_m$, which is at most the pairing bound (S40130(d)).
- **F3 (report §1.4(f); S39942 Meaning "groups of four are always free").** Keep "$R(S')=0$ for $|S'|\le4$, so $\kappa\le\lceil t/4\rceil$". Replace the gloss "S4484's pair sharing extended to four per four prices" with: "pairs are always clean (one price per two units). Groups of four have $R=0$ and cost two prices with $f_2$, the same rate. Sharing beyond rate $\frac12$ needs large groups with $R=0$." With the constant 4, $\kappa\le\lceil t/4\rceil$ gives $\Gamma\le4\lceil t/4\rceil Q(\ell)$, no better than singletons.
- **F4 (report §2, finite-window alternative).** WIN$_{16}$ should be WIN$_{13}$: radius 13 is the smallest window not excluded by S39944. Its odd-coset version $U_{13}$ (§2.2) is weaker still.
- **F5 (S39940 Meaning, optional).** "false by a factor about 2" holds through S39601(a). S4484 alone gives only $\mathrm{fs}(W_m)\le\lceil m/2\rceil Q(m)\le2\lceil m/2\rceil Q(m-1)$.
- **F6 (S39941 Description, cosmetic).** Define "clean-compatible": $F_i\cap\mathrm{aff}(S)=\{e_i\}$.
- **History lines** for S39940-S39944: "2026-11-23 round 61 referee 06 (`attacks/round61-gain/06-referee-02.md`): Correct" for S39940, S39941, S39942 and S39944, and "Correct with fixes (F1, Description only)" for S39943. Add the referee file to `referees:`. Under `CLAUDE.md` this file, written by someone other than the prover, is enough for `refereed`; for S39943 that applies after F1. S40130 and S40131 still need their own referee.

## Hand-back

Referee 06 on line 02 (direct sum); report `attacks/round61-gain/06-referee-02.md`. Every PROVED claim was re-derived by hand. No file of line 02 and nothing in `ledger/` was edited.

Verdicts on `attacks/round61-gain/cards-02/`:
- `S39940-S4484-at-k-one-blocks-only-the-full-direct-sum.md`: **Correct**. The $Q$-clauses hold for $g\le\frac3{14}2^{0.032m}$. The operative clause is $g\le\lceil m/2\rceil$. The factor-2 sharing is S39601(a) (fix F5, optional).
- `S39941-def-isolating-families-restricted-rank-and-W-content.md`: **Correct**, well posed. "clean-compatible" is undefined (F6).
- `S39942-trace-theorem-shadow-bound-for-direct-sum-arguments.md`: **Correct**, with all steps re-derived. "Groups of four are free" is true ($R=0$), but the gloss "four per four prices" is the singleton rate; pairs are always clean (F3).
- `S39943-direct-sum-gain-needs-kappa-rich-families.md`: **Correct with fixes**. (a) to (e) are right, including the random clean flats and the canonical family. The Description's "$O(1)$ / $1+o(1)$ if $Q$ is polynomial" is unproved; the true ratio is $\le Q(\ell)$, polylogarithmic (F1).
- `S39944-weight-window-cap-for-W-m.md`: **Correct**. $\mathrm{supp}\,h_R$ is exactly the weights $4R+5,4R+9,\dots$. FSW must read weight $\ge13$, $\equiv1\ (4)$. In the report, WIN$_{16}$ should be WIN$_{13}$ (F4).

Restatement claim: the absolute direct-sum form is equivalent to lossy GAIN up to a factor 2; the $\Gamma$ form is only sandwiched between GAIN and lossy GAIN. Both hold because the canonical read set $O$ is the whole problem, so "direct sum" is not a restricted class. Only the read set's W-content restricts.

Certificate question: **yes**. S4455, S4476 and S4517 are target-free and cap stabilizer certificates, Pauli elimination and Gauss covers for $\mathrm{fs}(W_m)$ at about $0.66m^2$, so they cannot prove FSW or GAIN.

Scope: S39942 covers every argument that uses the identity only on a read set $U$, and bites only when $\kappa(U)$ is small. It says nothing on $O$, on $\mathbb F_2^m$, about line 03's global norm arguments, or about relative reductions.

New cards in `attacks/round61-gain/cards-06/` (both PROVED; each needs its own referee):
- `S40130-absolute-trace-bound-for-W-m-on-any-read-set.md`: $\mathrm{fs}_U(W_m)\le2\kappa(U)Q(m-1)$ for every $U$, so GAIN$_\eta$ needs $\kappa(U)\ge m^\eta/2$ with no AND branch. Clean read sets certify nothing beyond $Q(m-1)$. $\Gamma\le2\kappa Q(\ell)$, using $f_2$. Isolation is not needed. Also $\mathrm{fs}(W_m)\le\frac m2Q(m-3)$ for $4\mid m$, $G(5)\le\frac{11}4$ and $G(6)\le\frac{13}5$ (for line 04).
- `S40131-certificate-barriers-are-target-free-and-cap-fs-W-m-at-order-m-squared.md`.

Ids S40132-S40159 are unused.
