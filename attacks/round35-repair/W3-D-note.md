# W3-D note: proofs for the corrected foundation cards

Date 2026-10-30. Agent W3-D, round 35. Cards in `attacks/round35-repair/cards-W3-D/`. Sections are cited from the cards as `W3-D-note.md#sec-N`.

Conventions. $N=\binom nk$, $a_N=\lceil\log_2N\rceil$, $R=\mathbb Z_{(2)}[i]$, $\varpi=1+i$. $D_k(d)=\sum_{j\le k}\binom dj$ (S0041). $h_X(k)$ is the Hilbert function of S0047: the dimension of the degree-$\le k$ polynomials restricted to $X$. Three facts are used without comment.

- (a) $h$ is monotone and subadditive under union, and $h_X(k)\le|X|$.
- (b) $h_F(k)=D_k(\dim F)$ for a flat $F$.
- (c) $h_X(k)=|X|$ for $X\subseteq\Lambda_k$, since the monomials $x^S$, $|S|=k$, separate layer points (S0047).

## 1. Web closure (S4060) {#sec-1}

Let $G$, $\mathcal F$, $E$, $e$, $T$ be as in S4060, and $X:=\bigcup\mathcal F\cup E$. Put $\rho:=\mathbf 1_{\Lambda_k}-G$, so $\mathrm{supp}\,\rho\subseteq X$, and
$$\mathbf 1_{\Lambda_k}=G+\sum_{x\in\mathrm{supp}\,\rho}\rho(x)\,\mathbf 1_{\{x\}}.$$
This is an exact decomposition with coefficients in $\mathbb Q(i)$. Its pieces of dimension above $T$ are those of $G$, all of valuation $\ge-e$. The point pieces have dimension $0\le T$, and S0052 puts no condition on low coefficients. The threshold is the one of `attacks/round24-k5/04-slack.md` Theorem 4.2, as in S0620. So S0052 gives $\Lambda_k\setminus\mathrm{supp}\,\rho\subseteq\mathrm{cl}_k(\mathrm{supp}\,\rho)$, and S0047 gives $N\le h_{\mathrm{supp}\,\rho}(k)\le h_X(k)$. Facts (a), (b) finish. $\blacksquare$

This is the step of W2-D-note section 1 and of the S3832 proof, in one place. S3621 implies it with unrefereed input; here only S0041, S0047, S0052, S0620 are used.

What it repairs in S2345(1), against Example E of `referee-X4.md`:

- $h$ is Hilbert. In-layer, the sealed form reads $N\le0$ on Example E.
- $D_k$ is S0041's. The formula sealed in S2345 is no capacity.
- Every high piece, shallow included, must clear the threshold. S2345(1) bounds only $H'_{\mathrm{hi}}$.
- The conclusion is closure, not containment: S0052 never gives $\Lambda_k\subseteq U\cup E$.

S2880(3) and S3220(2) hold the instance $G=\widetilde G_H$, $\mathcal F=\{A_l\}_{l\in L}$, $e=e_{\mathrm{sh}}+2$. S3840(3) holds the instance with hulls up to $\mu_0=8$. Neither has a free web, which S2624, S2669, S2705, S2941 need.

## 2. Near-dimension bounds (S4062, S4065) {#sec-2}

**S4062.** Normalize by S2342(1): this moves a unit of $\mu_4$ from $c_l$ into $\tau_l$ and changes no flat and no depth, so $L$, $U_{\le T_*}$, $H_{\mathrm{deep}}$ do not change. S2880(3) with $E_{\mathrm{ov}}=\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}\supseteq\Delta_3(H_{\mathrm{deep}})$ gives $N\le|L|D_k(T_*)+h_{E_{\mathrm{ov}}}(k)$. The hypothesis gives $\delta N\le|L|D_k(T_*)$. If $M=\chi(D^n_k)$ then $\chi(D^n_k)\ge|L|$. By S3906 at $e=e_{\mathrm{sh}}+2$, $D_k(T_*)=O_{k,e_{\mathrm{sh}}}((\log n)^k)$, and $N\ge(n/k)^k$. $\blacksquare$

Rate. With S0041's $D_k$ the power of $\log n$ is $k$. The sealed $(\log n)^{\lfloor k/2\rfloor}$ of S2346, S2645 came from $D_k^\flat$ of `referee-X4.md`, which is no capacity.

**S4065.** Same proof, with S2669(2) at $E_{\mathrm{strat}}=\mathcal E_2$ in place of S2880(3), and $a_2$ read as $a_N$ by S3906. $\blacksquare$

## 3. Pair-web slicing below the layer-size threshold (S4064) {#sec-3}

Let $T_0=a_N+\lceil7k/2\rceil$ and $k\le T\le T_0$. Write $H^{(T)}=\{l:\dim A_l>T,\ v_\varpi(c_l)\le-3\}$. Then $H^{(T_0)}\subseteq H^{(T)}$ and $U_{\le T}\subseteq U_{\le T_0}$. So
$$\mathrm{Ov}_3(H^{(T_0)})\setminus U^{\mathrm{pair}}_{T_0,T_0}\ \subseteq\ \mathrm{Ov}_3(H^{(T_0)})\setminus U_{\le T_0}\ \subseteq\ \mathrm{Ov}_3(H^{(T)})\setminus U_{\le T}\ \subseteq\ E.$$
S3832 at $T_1=T_2=T_0$ gives $N\le|L_{T_0}|D_k(T_0)+\binom{|H^{(T_0)}|}2D_k(T_0)+h_E(k)$, and $|L_{T_0}|\le M$. This is clause 1.

Clause 2. $M+\binom{|H^{(T_0)}|}2\le M+\binom M2\le M^2$, and $D_5(T_0)\le(1+T_0)^5=O(\log^5n)$. If $M\le n^{2+\epsilon}$ with $\epsilon<\frac12$, the first term of clause 1 is $O(n^{4+2\epsilon}\log^5n)=o(N)$. With $h_E(5)\le\frac12N$ this contradicts clause 1 for large $n$. $\blacksquare$

This is the repair in `referee-X4.md`, section S2244. When the sealed $M$-based threshold is at least $T_0$, S3832 applies at that threshold directly. So S3832 and S4064 together cover every $M$, at the cost of the factor $D_k(T_0)/D_k(T)$ in the window X4 names. The term $D_{k-1}(n)$ is not needed.

## 4. Hull-compressed slicing with the off-layer term (S4066) {#sec-4}

Put $Y:=\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*}$ and $Y_{\mathrm{off}}:=Y\setminus\Lambda_k$. S2880(3) with $E_{\mathrm{ov}}=Y$, after the normalization of section 2, gives $N\le|L|D_k(T_*)+h_Y(k)$. By (a), $h_Y(k)\le h_{Y\cap\Lambda_k}(k)+h_{Y_{\mathrm{off}}}(k)$. Every $x\in Y\cap\Lambda_k$ lies in $A_T\cap\Lambda_k$ for a triple $T\subseteq T_{\mathrm{deep}}(x)$, so
$$Y\cap\Lambda_k\ \subseteq\ \bigcup_{T\in\mathcal T_{\mathrm{lo}}(D_*)}(A_T\cap\Lambda_k)\ \cup\ E_{\mathrm{hi}}(D_*).$$
By (a), (c) and S2820(3), S2821(3), each $T\in\mathcal T_{\mathrm{lo}}(D_*)$ costs at most the stated minimum. $\blacksquare$

Where the root failed. Its proof bounds $h_Y(k)$ by a sum over $A_T\cap\Lambda_k$, that is, it drops $Y_{\mathrm{off}}$. On Example E of `referee-X4.md`, $Y\cap\Lambda_k=\emptyset$ and $Y_{\mathrm{off}}=\{|y|>k\}$, whose Hilbert function is at least $N$. The new term pays exactly this. It is not known to be small, so the hull gain is real only where $h_{Y_{\mathrm{off}}}(k)$ is controlled. Without that term the valid form charges each $T$ the full $D_k(\dim A_T)$ and has no hull gain.

## 5. S2687(2) through S3000(3) {#sec-5}

The route 20 proof of S2687(2) takes $E_{\mathrm{ov}}=(\mathrm{Ov}_3(H_{\mathrm{deep}})\setminus U_{\le T_*})\cap\Lambda_k$, an in-layer cover, in S2346. That step is invalid: off-layer points of high 3-cells are not covered, and S2422(2) removes only their layer points. The sealed display still holds, by another route.

Take S3000(3) at $e_{\mathrm{sh}}=0$. It has the same $T_*$ and $H_{\mathrm{deep}}$, and asks for covers $E_3\supseteq\mathrm{Ov}_3^{\mathrm{amb\text{-}lo}}\setminus U_{\le T_*}$, $E_4\supseteq\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$. Let $d:=d_{\mathrm{cut}}(3)\ge T_*+11$.

- $E_3:=\bigcup_{T\in\mathcal T_{\mathrm{surv}}^{\le d}}A_T$. Let $x\in\Omega_{T,a}^\circ$ with $\dim A_{T,a}\le T_*$. Then $T_{\mathrm{deep}}(x)=T$ and $x\notin\mathrm{Ov}_4(H_{\mathrm{deep}})$, so $T\in\mathcal T_{\mathrm{surv}}$ by S2687(1). And $A_{T,a}\ne\emptyset$ is cut from $A_T$ by two affine conditions, so $\dim A_T\le T_*+2\le d$. Hence $x\in E_3$, and $h_{E_3}(k)\le|\mathcal T_{\mathrm{surv}}^{\le d}|D_k(d)$.
- $E_4:=\bigcup\mathcal F_4^{\le d_4}\cup(\mathrm{Ov}_4^{>d_4}(H_{\mathrm{deep}})\setminus U_{\le T_*})$. Let $x\in\mathrm{Ov}_4(H_{\mathrm{deep}})\setminus U_{\le T_*}$, and pick a 4-set $Q\subseteq T_{\mathrm{deep}}(x)$. Either $\dim A_Q>d_4$, or $A_Q$ lies in a member of $\mathcal F_4^{\le d_4}$. So $h_{E_4}(k)\le|\mathcal F_4^{\le d_4}|D_k(d_4)+h_{\mathrm{Ov}_4^{>d_4}(H_{\mathrm{deep}})\setminus U_{\le T_*}}(k)$.

Substituting gives the display of S2687(2). $\blacksquare$ The hypotheses $H=H_{\mathrm{deep}}$ and $2^{d-10}>D_k(d)$ are not used by this proof. They remain for the sentence on $g_T^H$, which is S2422(2).

## 6. The chain from S2149 {#sec-6}

**S2149 as sealed does not reach the hypothesis.** S2149 bounds the multiplicity on $\delta N$ points of $\Lambda_k$, so it controls only $|\mathrm{Ov}_{\mu_0+1}\cap\Lambda_k|$. Every closure argument pays $h_E(k)$ for a set $E$ in $\mathbb F_2^n$. Example E has empty in-layer overlap and Hilbert function at least $N$. E is not rank-attaining, so it does not refute the implication; it shows that no step through closure can be in-layer only.

**The route's form did reach it.** Route 24 Conjecture 5.1 bounds the exceptional points in $\mathbb F_2^n\setminus U$ by $\frac12N$ in number. Then $h_E(k)\le|E|\le\frac12N$, and that form implies the hypothesis of S4063 up to the choice of threshold. The sealed S2149 weakened this to layer points, and the reductions S2150, S2346, S3221 kept citing it.

**What is needed.** S4063 asks for the Hilbert bound itself. By S3621(2), if the closure runs at $a\ge k$, only the part of $E$ above the layer is paid in Hilbert terms: $N\le|E\cap\Lambda_k|+h_{E^+}(k)$. So an in-layer bound of S2149's type plus a bound on $h_{E^+}(k)$ would also serve.

**S3221 stands.** Its hypothesis is spelled out and is the Hilbert one. Apply S2880(3) to the modified decomposition $M'\le\chi(D^n_k)+Cn^2$: $|L'|\ge\delta N/D_k(T_*)$, so $\chi(D^n_k)\ge\delta N/D_k(T_*)-Cn^2=\Omega((n/\log n)^k)$, which beats $n^{2.5}$ at $k\ge3$. It never needed S2346, and S2149 is only a name in its text.
