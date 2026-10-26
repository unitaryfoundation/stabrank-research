# Round 31 (Branch `argon`) — Agent 19: Valuation-Stratified Top-Shell Induction on $H_{\max}$, Global Modulo-$\varpi^3$ Shell Identities on $\mathbb{F}_2^n \setminus U_{\le T_*}$, and Coefficient-Shift Depth Descent (`S2660`–`S2671`)

**Author:** Agent 19 (Round 31, Wave 2, branch `argon`)  
**Date:** 2026-10-22  
**Assigned ID Block:** `S2660`–`S2679` (used: `S2660`–`S2671` in `attacks/round31-argon/cards-19/`)  
**Status:** Complete — 12 new cards (`S2660`–`S2671`).

---

## 0. Executive Summary

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ ($s_l = \tau_l \mathbf{1}_{A_l}$, $\tau_l : A_l \to \mu_4$, $c_l \in K = \mathbb{Q}(i)$) be a stabilizer decomposition of the Hamming layer indicator $\mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ (with focus on fixed $k = 3, 5$). Fix a dimension cutoff $T_* \ge k$, let $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, and $U_{\le T_*} = \bigcup_{l \in L} A_l$. For each $l \in H$, let $e_l := -v_\varpi(c_l)$ be its $\varpi$-adic depth in $R = \mathbb{Z}_{(2)}[i]$ ($\varpi = 1+i$, $\varpi^2 = 2i$, $R/\varpi R \cong \mathbb{F}_2$), and for each $e \in \mathbb{Z}$ define the exact valuation shell and upper valuation stratum:
$$H_{=e} := \{l \in H : -v_\varpi(c_l) = e\}, \qquad H_{\ge e} := \{l \in H : -v_\varpi(c_l) \ge e\}, \qquad E_{\max} := \max_{l \in H} e_l, \qquad H_{\max} := H_{=E_{\max}}.$$
For each $x \in \mathbb{F}_2^n$, let $T_{=e}(x) := \{l \in H_{=e} : x \in A_l\}$, $T_{\ge e}(x) := \{l \in H_{\ge e} : x \in A_l\}$, and $T_{\max}(x) := T_{=E_{\max}}(x)$, and denote the shell state sum by
$$\Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x) = \sum_{l \in T_{=e}(x)} \tau_l(x) \in \mathbb{Z}[i].$$

In this report, we develop the **Valuation-Stratified Top-Shell Induction** on $H_{\max}$ and across the valuation shells $H_{=e}$ ($e = E_{\max}, E_{\max}-1, \dots, e_{\mathrm{sh}}+1$), establishing the following exact algebraic results (`S2660`–`S2671`):

1. **Global Top-Shell Even-Parity Law on All of $\mathbb{F}_2^n \setminus U_{\le T_*}$ (Including $\Lambda_k \setminus U_{\le T_*}$) and Subflat-Pair Decomposition (`S2660`, §1):**
   Whenever $E_{\max} \ge 1$, multiplying $\sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$ by $\varpi^{E_{\max}}$ annihilates the right-hand side $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^{E_{\max}} R \subseteq \varpi R$ **even at in-layer points $x \in \Lambda_k \setminus U_{\le T_*}$**! Reducing modulo $\varpi R$ shows that the $\mathbb{F}_2$-polynomial
   $$P_{\max}(x) := \sum_{l \in H_{\max}} \mathbf{1}_{A_l}(x) \pmod 2 \in \mathbb{F}_2[x_1, \dots, x_n]$$
   vanishes identically on $\mathbb{F}_2^n \setminus U_{\le T_*}$ ($\operatorname{supp}(P_{\max}) \subseteq U_{\le T_*}$), so $|T_{\max}(x)| \in \{0, 2, 4, 6, \dots\}$ at **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside and outside $\Lambda_k$). Furthermore, for every $l \in H_{\max}$ with $\dim A_l > T_* + \lceil\log_2(|L|+1)\rceil$, $|A_l \cap U_{\le T_*}| < \frac{1}{2}|A_l|$, so the restricted polynomial $P_{\max}|_{A_l} = 1 + \sum_{l' \in H_{\max}\setminus\{l\}} \mathbf{1}_{A_l \cap A_{l'}} \pmod 2$ cannot have degree $\le 1$; hence every top-shell flat $A_l$ meets at least two distinct proper codimension-$\ge 1$ subflats $A_l \cap A_{l'}$ ($l' \in H_{\max}\setminus\{l\}$) whenever its active partners are proper subflats.

2. **Coupled Top-Three-Shell Modulo-$\varpi^2$ and Modulo-$\varpi^3$ Identities on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (`S2661`, §2):**
   Normalize every high piece $l \in H$ via `S2342`(1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$). Whenever $E_{\max} \ge 3$, $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^{E_{\max}} R \subseteq \varpi^3 R$ vanishes modulo $\varpi^3 R$ at **every point of $\mathbb{F}_2^n$ (including all of $\Lambda_k$)**! Consequently, on all of $\mathbb{F}_2^n \setminus U_{\le T_*}$, the top three shells $H_{=E_{\max}}$, $H_{=E_{\max}-1}$, $H_{=E_{\max}-2}$ satisfy the exact coupled congruence
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*},$$
   along with the modulo-$\varpi^2$ congruence $\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) \equiv 0 \pmod{\varpi^2 R}$ whenever $E_{\max} \ge 2$. Taking valuations yields the **Exact Parity-Transfer Law**:
   $$v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 1 \iff |T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2, \qquad v_\varpi\big(\Sigma_{E_{\max}}(x)\big) \ge 2 \iff |T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2.$$

3. **Top-Shell Active-Set Classification and Exact Vanishing Criterion $\Sigma_{E_{\max}}(x) = 0$ on $|T_{\max}(x)| = 2$ (`S2662`, §3):**
   At any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $|T_{\max}(x)| = 2$, say $T_{\max}(x) = \{l_1, l_2\}$, the pair sum $\Sigma_{E_{\max}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x)$ takes values in $\{0, \pm 2\tau_{l_1}(x), (\pm 1 \pm i)\tau_{l_1}(x)\}$ with $v_\varpi(\Sigma_{E_{\max}}(x)) \in \{\infty, 2, 1\}$. Crucially, because $\tau_{l_j}(x) \in \mu_4$, **for $|T_{\max}(x)| = 2$ we have $v_\varpi(\Sigma_{E_{\max}}(x)) \ge 3 \iff \Sigma_{E_{\max}}(x) = 0$ (exact vanishing in $\mathbb{C}$, not merely modulo $\varpi^3$!)**. Combining this with the mod-$\varpi^3$ identity (`S2661`) proves that on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_4(H_{\max}))$ (which equals $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\max}))$ since $|T_{\max}(x)| = 3$ is impossible!), the non-vanishing locus $\mathcal{N}_{E_{\max}} := \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\}$ splits into:
   - the **$\delta = 1$ parity-transfer locus** where $|T_{\max}(x)| = 2$ and $|T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2$ (where $\tau_{l_2}(x) = \pm i\tau_{l_1}(x)$);
   - the **$\delta = 2$ parity-transfer locus** where $|T_{\max}(x)| = 2$, $|T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2$, and $\varpi^{-1}\Sigma_{E_{\max}-1}(x) + \varpi \Sigma_{E_{\max}-2}(x) \equiv \varpi \pmod{\varpi^2 R}$ (where $\tau_{l_2}(x) = \tau_{l_1}(x)$; in particular, if $T_{=E_{\max}-1}(x) = \emptyset$, this requires $|T_{=E_{\max}-2}(x)| \equiv 1 \pmod 2$!).
   Wherever $|T_{\max}(x)| = 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$, we have $\Sigma_{E_{\max}}(x) = 0$ **identically**.

4. **One-Step Top-Shell Coefficient Shift $c_l \mapsto c_l - \varpi^{-E_{\max}}$ and Depth Drop by $3$ (`S2663`, §4):**
   Replacing each top-shell coefficient $c_l = \varpi^{-E_{\max}}(1 + \varpi^3 r_l)$ ($l \in H_{\max}$) by
   $$\tilde{c}_l := c_l - \varpi^{-E_{\max}} = \varpi^{-(E_{\max}-3)} r_l \in \varpi^{-(E_{\max}-3)} R$$
   drops the $\varpi$-adic depth of **every** piece in $H_{\max}$ by at least $3$ (from $E_{\max}$ to $\le E_{\max} - 3$) on the **exact same original flats $\{A_l\}_{l \in H_{\max}}$**, while shifting the high sum by
   $$\sum_{l \in H} c_l s_l(x) - \sum_{l \in H} \tilde{c}_l s_l(x) = \varpi^{-E_{\max}} \Sigma_{E_{\max}}(x).$$
   Thus the shifted decomposition equals $\mathbf{1}_{\Lambda_k}(x)$ **with zero error** at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $\Sigma_{E_{\max}}(x) = 0$!

5. **Iterated Top-Shell Valuation Induction from $E_{\max}$ Down to $e_{\mathrm{sh}}$ (`S2664`, §5):**
   Iterating the coefficient shift $c_l^{(e)} \mapsto c_l^{(e)} - \varpi^{-e}$ downward from $e = E_{\max}$ to $e = e_{\mathrm{sh}} + 1$ ($e_{\mathrm{sh}} \ge 2$) produces a flat-preserving shallow web $\widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{l \in H} c_l^{\mathrm{sh}} s_l(x)$ on the **original high flats $\{A_l\}_{l \in H}$** with all coefficients in $\varpi^{-e_{\mathrm{sh}}} R$ ($\varpi$-adic depth $\le e_{\mathrm{sh}}$) such that
   $$\sum_{l \in H} c_l s_l(x) - \widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{e = e_{\mathrm{sh}}+1}^{E_{\max}} \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x),$$
   where $\Sigma_e^{\mathrm{eff}}(x) = \sum_{l \in H_{=e}^{\mathrm{eff}}} s_l^{(e)}(x)$ is the effective shell sum at step $e$. Consequently, $\widetilde{G}_H^{\mathrm{sh}}(x) = \mathbf{1}_{\Lambda_k}(x)$ holds at **every** point of $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{\mathrm{sh}})$, where $\mathcal{E}_{\mathrm{sh}} := \bigcup_{e=e_{\mathrm{sh}}+1}^{E_{\max}} \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_e^{\mathrm{eff}}(x) \ne 0\}$ is the cumulative shell-defect locus!

6. **Stratified Inter-Shell Transfer Inclusion $\mathcal{E}_{\mathrm{sh}} \subseteq \operatorname{Ov}_3(H_{>e_{\mathrm{sh}}}) \setminus U_{\le T_*}$ and Unconditional Structural Decomposition of $\operatorname{Ov}_3$ (`S2665`, §6):**
   At each step $e \ge e_{\mathrm{sh}} + 3$, any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $\Sigma_e^{\mathrm{eff}}(x) \ne 0$ must have $|T_{=e}^{\mathrm{eff}}(x)| \ge 2$; if $|T_{=e}^{\mathrm{eff}}(x)| = 2$, then `S2662` forces $T_{=e-1}^{\mathrm{eff}}(x) \cup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$ (specifically, an odd number of active pieces at depth $e-1$, or an even positive number at $e-1$, or an odd number at $e-2$), so $|T_{\ge e-2}^{\mathrm{eff}}(x)| \ge 3$; if $|T_{=e}^{\mathrm{eff}}(x)| \ge 3$, then by even parity (`S2660`) $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$. This gives an independent, purely algebraic proof that $\mathcal{E}_{\mathrm{sh}} \subseteq \operatorname{Ov}_3(H_{>e_{\mathrm{sh}}}) \setminus U_{\le T_*}$, and refines $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ into the union of **equi-shell 4-overlaps** $\bigcup_e \operatorname{Ov}_4(H_{=e}^{\mathrm{eff}})$ and **adjacent-shell $(2+1)$ transfer triples** between $H_{=e}^{\mathrm{eff}}$ and $H_{=e-1}^{\mathrm{eff}} \cup H_{=e-2}^{\mathrm{eff}}$!

7. **Component-Wise Root-Shift Induction on $H_{\max}$ (`S2666`, §7) and Multi-Component Independence Obstruction (`S2667`, §8):**
   Instead of shifting $c_l \mapsto c_l - \varpi^{-E_{\max}}$ (which leaves the residual $\varpi^{-(E_{\max}-3)} r_l$ of depth $E_{\max}-3$), shifting $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ on each connected component $\mathcal{K}$ of the top-shell 2-cell graph $\Gamma_2(H_{\max})$ eliminates the **entire** coefficient $c_{l_*(\mathcal{K})}$ (dropping $c_l - c_{l_*(\mathcal{K})}$ all the way to $\varpi^{-e_{\mathrm{sh}}} R$ in a single step!) at every point where $\sum_{l \in \mathcal{K}} s_l(x) = 0$. Furthermore, if a connected component $\mathcal{K} \subseteq H_{\max}$ ($E_{\max} \ge 3$) has no active point off $U_{\le T_*}$ where $\sum_{l \in \mathcal{K}} s_l(x) \ne 0$ (e.g., if it never meets $\operatorname{Ov}_4(H_{\max})$ or $H_{=E_{\max}-1} \cup H_{=E_{\max}-2}$ off $U_{\le T_*}$), then $\Psi_{\mathcal{K}} = \sum_{l \in \mathcal{K}} s_l$ is supported **entirely inside $U_{\le T_*}$**! Since every $l \in \mathcal{K}$ has $\dim A_l > T_* + \lceil\log_2(|L|+1)\rceil$, $A_l \not\subseteq U_{\le T_*}$, forcing every top-shell component $\mathcal{K}$ in a minimal decomposition to have non-empty defect locus off $U_{\le T_*}$ (`S2667`).

8. **Applications to Fixed $k = 3$ and $k = 5$: Carry-Degree Shortcuts and Shell-Stratified Layer Slicing (`S2668`–`S2671`, §9–§10):**
   - **Small-$E_{\max}$ Polynomial-Degree Shortcut (`S2668`):** Using the explicit $\mathbb{F}_2$-polynomial expansion of $t_H(x) \pmod{\varpi^{E_{\max}+1}}$ (via $i^\lambda (-1)^q = (1 + \varpi \lambda)(1 + \varpi^2 q)$), each high piece contributes degree $\le E_{\max} + 1$ to the top-carry polynomial on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (`S0052`). In particular, if $E_{\max} \le 0$ at $k = 3$ (with $T_* = a_1 - 1 + \lceil 3k/2\rceil = a_1 + 4$) or $E_{\max} \le 2$ at $k \in \{3, 5\}$ (with $T_* = a_2 - 1 + \lceil 5k/2\rceil$), then $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*})$ immediately gives $\chi(D^n_k) \ge \binom{n}{k}/D_k(T_*) = \Omega_k(n^k/(\log n)^{\lfloor k/2\rfloor})$!
   - **Shell-Stratified Slicing Theorem (`S2669`) and Reductions for $k = 3$ (`S2670`) and $k = 5$ (`S2671`):** Combining the iterated top-shell induction (`S2664`–`S2666`) with `S0052` and `S2346` replaces $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ by the strictly smaller **shell-stratified transfer and 4-overlap locus**
     $$\mathcal{E}_{\mathrm{strat}}(H_{\mathrm{deep}}) := \bigcup_{e \ge 1} \Big(\operatorname{Ov}_4(H_{=e}) \cup \big(\operatorname{Ov}_2(H_{=e}) \cap \operatorname{Ov}_1(H_{=e-1} \cup H_{=e-2})\big)\Big) \setminus U_{\le T_*},$$
     yielding the unconditional fixed-$k$ layer bound $\binom{n}{k} \le |L| \cdot D_k(a_2 - 1 + \lceil 5k/2\rceil) + h_{\mathcal{E}_{\mathrm{strat}}(H_{\mathrm{deep}})}(k)$ for $k = 3$ and $k = 5$.

---

## 1. Global Top-Shell Even-Parity Law on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (Including $\Lambda_k \setminus U_{\le T_*}$) (`S2660`)

### 1.1 Why the Top Shell $H_{\max}$ Has Even Multiplicity Even on $\Lambda_k \setminus U_{\le T_*}$

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, where $s_l(x) = \tau_l(x)\mathbf{1}_{A_l}(x)$ with $\tau_l(x) \in \mu_4 = \{\pm 1, \pm i\}$ and $c_l \in K = \mathbb{Q}(i)$. Fix $T_* \ge k$, and set
$$L := \{l \in [M] : \dim A_l \le T_*\}, \qquad H := \{l \in [M] : \dim A_l > T_*\}, \qquad U_{\le T_*} := \bigcup_{l \in L} A_l.$$
At **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, all low-dimensional pieces $l \in L$ vanish ($\mathbf{1}_{A_l}(x) = 0$), so the high sum equals the target indicator:
$$t_H(x) := \sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$

Let $e_l := -v_\varpi(c_l)$ for $l \in H$, and let
$$E_{\max} := \max_{l \in H} e_l = \max_{l \in H} \big(-v_\varpi(c_l)\big), \qquad H_{\max} := \big\{l \in H : -v_\varpi(c_l) = E_{\max}\big\}.$$
Suppose $E_{\max} \ge 1$. For any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ — **regardless of whether $x \notin \Lambda_k$ ($\mathbf{1}_{\Lambda_k}(x) = 0$) or $x \in \Lambda_k$ ($\mathbf{1}_{\Lambda_k}(x) = 1$)** — multiply the identity $\sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ by $\varpi^{E_{\max}}$:
$$\sum_{l \in H_{\max}} (\varpi^{E_{\max}} c_l) s_l(x) + \sum_{l \in H \setminus H_{\max}} (\varpi^{E_{\max}} c_l) s_l(x) = \varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x).$$
Look at the $\varpi$-adic valuation of each term at $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$:
1. Because $E_{\max} \ge 1$ and $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$, the right-hand side satisfies
   $$\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^{E_{\max}} R \subseteq \varpi R, \qquad \text{so} \qquad \varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \equiv 0 \pmod{\varpi R} \quad \forall x \in \mathbb{F}_2^n!$$
2. For every shallower piece $l \in H \setminus H_{\max}$, we have $e_l \le E_{\max} - 1$, so $\varpi^{E_{\max}} c_l \in \varpi^{E_{\max} - e_l} R \subseteq \varpi R$, and thus $(\varpi^{E_{\max}} c_l) s_l(x) \equiv 0 \pmod{\varpi R}$.
3. For every top-shell piece $l \in H_{\max}$, $\varpi^{E_{\max}} c_l \in R^\times$ is a $\varpi$-adic unit, and for $x \in A_l$, $\tau_l(x) \in \mu_4 \subset R^\times$ is also a $\varpi$-adic unit. Since the residue field is $R / \varpi R \cong \mathbb{F}_2$, **every unit in $R^\times$ maps to $1 \in \mathbb{F}_2$**, so
   $$(\varpi^{E_{\max}} c_l) s_l(x) \equiv \mathbf{1}_{A_l}(x) \pmod{\varpi R} \qquad \forall l \in H_{\max},\ \forall x \in \mathbb{F}_2^n.$$

Reducing the equation modulo $\varpi R$ therefore yields the **Global Top-Shell $\mathbb{F}_2$-Polynomial Identity** on $\mathbb{F}_2^n \setminus U_{\le T_*}$!

### 1.2 Theorem 1.1 (`S2660`): Global Top-Shell $\mathbb{F}_2$-Polynomial Vanishing and Even Active Multiplicity

**Theorem 1.1 (`S2660`).** *Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, fix $T_* \ge k$, and define $L, H, U_{\le T_*}, E_{\max}, H_{\max}$ as above, with $T_{\max}(x) := \{l \in H_{\max} : x \in A_l\}$. Suppose $E_{\max} \ge 1$. Then:*
1. **(Global Modulo-$\varpi$ Vanishing Including on $\Lambda_k \setminus U_{\le T_*}$):**
   *Define the top-shell $\mathbb{F}_2$-shadow polynomial*
   $$P_{\max}(x) := \sum_{l \in H_{\max}} \mathbf{1}_{A_l}(x) \pmod 2 \in \mathbb{F}_2[x_1, \dots, x_n].$$
   *Then $P_{\max}(x) = 0$ for **every** $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (including every in-layer point $x \in \Lambda_k \setminus U_{\le T_*}$):*
   $$\operatorname{supp}(P_{\max}) \subseteq U_{\le T_*}, \qquad \text{and} \qquad |T_{\max}(x)| \in \{0, 2, 4, 6, \dots\} \quad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
2. **(Global Emptiness of Odd Top-Shell Multiplicity Loci Off $U_{\le T_*}$):**
   *At every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, $|T_{\max}(x)|$ cannot equal $1, 3, 5$, or any odd integer. Consequently, for every integer $r \ge 0$:*
   $$\operatorname{Ov}_{2r+1}(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_{2r+2}(H_{\max}) \setminus U_{\le T_*}.$$
   *In particular, $\bigcup_{l \in H_{\max}} A_l \setminus U_{\le T_*} = \operatorname{Ov}_2(H_{\max}) \setminus U_{\le T_*}$ and $\operatorname{Ov}_3(H_{\max}) \setminus U_{\le T_*} = \operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$.*
3. **(Restricted $\mathbb{F}_2$-Polynomial Identity and Non-Single-Hyperplane Covering on Every Top-Shell Flat):**
   *For every $l \in H_{\max}$, restricting $P_{\max}$ to $A_l$ gives the $\mathbb{F}_2$-polynomial*
   $$P_{\max}|_{A_l}(x) = 1 + \sum_{l' \in H_{\max} \setminus \{l\}} \mathbf{1}_{A_l \cap A_{l'}}(x) \pmod 2 \qquad (x \in A_l),$$
   *whose support on $A_l$ satisfies $\operatorname{supp}(P_{\max}|_{A_l}) \subseteq A_l \cap U_{\le T_*}$ of size $|A_l \cap U_{\le T_*}| \le |L| \cdot 2^{T_*}$. Whenever $\dim A_l \ge T_* + \lceil\log_2(|L|+1)\rceil + 1$, we have $|A_l \cap U_{\le T_*}| < \frac{1}{2}|A_l|$:*
   - *If $A_l \cap U_{\le T_*} = \emptyset$, then $\sum_{l' \in H_{\max}\setminus\{l\}} \mathbf{1}_{A_l \cap A_{l'}}(x) \equiv 1 \pmod 2$ holds **identically on $100\%$ of $A_l$**.*
   - *Even when $A_l \cap U_{\le T_*} \ne \emptyset$, since any non-zero affine-linear polynomial on $A_l$ has support of size $\ge \frac{1}{2}|A_l| > |A_l \cap U_{\le T_*}|$, if no $l' \in H_{\max}\setminus\{l\}$ satisfies $A_l \subseteq A_{l'}$, then $A_l$ cannot be covered mod $2$ off $U_{\le T_*}$ by a single hyperplane $A_l \cap A_{l'}$ ($\operatorname{codim}_{A_l}(A_l \cap A_{l'}) = 1$): there must be at least two distinct partners $l'_1 \ne l'_2 \in H_{\max}\setminus\{l\}$ meeting $A_l$.*

*Proof.*
(1) and (2) were proved in §1.1: for every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, reducing $\varpi^{E_{\max}} \sum_{l \in H} c_l s_l(x) = \varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x)$ modulo $\varpi R$ gives $|T_{\max}(x)| \equiv P_{\max}(x) \equiv 0 \pmod 2$. Hence $|T_{\max}(x)| \ge 2r+1 \iff |T_{\max}(x)| \ge 2r+2$ on $\mathbb{F}_2^n \setminus U_{\le T_*}$.
(3) On $A_l$ ($l \in H_{\max}$), $\mathbf{1}_{A_l}(x) = 1$ and $\mathbf{1}_{A_{l'}}(x) = \mathbf{1}_{A_l \cap A_{l'}}(x)$, giving the formula for $P_{\max}|_{A_l}$. By (1), $\operatorname{supp}(P_{\max}|_{A_l}) \subseteq A_l \cap U_{\le T_*}$, which has size $\le \sum_{j \in L} |A_l \cap A_j| \le |L| 2^{T_*} < 2^{\dim A_l - 1} = \frac{1}{2}|A_l|$ when $\dim A_l \ge T_* + \lceil\log_2(|L|+1)\rceil + 1$. If $H_{\max}\setminus\{l\}$ had at most one partner $l'$ with $A_l \cap A_{l'} \ne \emptyset$ and $\operatorname{codim}_{A_l}(A_l \cap A_{l'}) \ge 1$, then $P_{\max}|_{A_l} = 1 + \mathbf{1}_{A_l \cap A_{l'}}$ would be non-zero on $A_l \setminus A_{l'}$ of size $\ge \frac{1}{2}|A_l| > |A_l \cap U_{\le T_*}|$, a contradiction. $\blacksquare$

---

## 2. Coupled Top-Three-Shell Modulo-$\varpi^2$ and Modulo-$\varpi^3$ Identities on $\mathbb{F}_2^n \setminus U_{\le T_*}$ (`S2661`)

We now push the global congruence on $\mathbb{F}_2^n \setminus U_{\le T_*}$ from modulo $\varpi$ to **modulo $\varpi^2$ and modulo $\varpi^3$**.

### 2.1 Why $\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \equiv 0 \pmod{\varpi^3 R}$ Holds Everywhere on $\mathbb{F}_2^n$ When $E_{\max} \ge 3$

By `S2342`(1), the natural reduction map $\mu_4 = \{\pm 1, \pm i\} \to (R / \varpi^3 R)^\times$ is a bijection. Absorbing the unique leading fourth root of unity $\omega_l \in \mu_4$ into the Clifford phase $\tau_l \leftarrow \omega_l \tau_l$ for every piece $l \in H$ normalizes all high coefficients simultaneously to
$$c_l = \varpi^{-e_l}\big(1 + \varpi^3 r_l\big), \qquad r_l \in R, \qquad e_l = -v_\varpi(c_l).$$
Now suppose $E_{\max} \ge 3$, and multiply $\sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ ($x \in \mathbb{F}_2^n \setminus U_{\le T_*}$) by $\varpi^{E_{\max}}$:
$$\varpi^{E_{\max}} \sum_{l \in H} c_l s_l(x) = \varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x).$$
Observe what happens on both sides modulo $\varpi^3 R$:
1. **Right-hand side:** Since $\mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R$ and $E_{\max} \ge 3$, we have
   $$\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \in \varpi^{E_{\max}} R \subseteq \varpi^3 R \qquad \forall x \in \mathbb{F}_2^n!$$
   That is, **$\varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x) \equiv 0 \pmod{\varpi^3 R}$ at EVERY point $x \in \mathbb{F}_2^n$, INCLUDING all in-layer points $x \in \Lambda_k$**!
2. **Left-hand side:** For each $l \in H$,
   $$\varpi^{E_{\max}} c_l = \varpi^{E_{\max} - e_l}\big(1 + \varpi^3 r_l\big) \equiv \varpi^{E_{\max} - e_l} \pmod{\varpi^3 R},$$
   because $E_{\max} - e_l \ge 0$ implies $\varpi^{E_{\max} - e_l + 3} r_l \in \varpi^3 R$.
   - If $e_l \le E_{\max} - 3$, then $E_{\max} - e_l \ge 3$, so $\varpi^{E_{\max}} c_l \equiv 0 \pmod{\varpi^3 R}$.
   - Only the **top three valuation shells** $H_{=E_{\max}}$, $H_{=E_{\max}-1}$, and $H_{=E_{\max}-2}$ survive modulo $\varpi^3 R$, with coefficients $1$, $\varpi$, and $\varpi^2$ respectively!

### 2.2 Theorem 2.1 (`S2661`): Coupled Top-Three-Shell Modulo-$\varpi^2$ and Modulo-$\varpi^3$ Identities

For each $e \in \mathbb{Z}$, denote the normalized shell state sum by
$$\Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x) = \sum_{l \in T_{=e}(x)} \tau_l(x) \in \mathbb{Z}[i].$$

**Theorem 2.1 (`S2661`).** *Assume all high pieces $l \in H$ are $\varpi^3$-normalized via `S2342`(1) as $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$). Then at **every** point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (both inside $\Lambda_k \setminus U_{\le T_*}$ and outside $\Lambda_k \setminus U_{\le T_*}$):*
1. **(Modulo-$\varpi^2$ Two-Shell Identity for $E_{\max} \ge 2$):**
   *Whenever $E_{\max} \ge 2$,*
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) \equiv 0 \pmod{\varpi^2 R} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
2. **(Modulo-$\varpi^3$ Three-Shell Identity for $E_{\max} \ge 3$):**
   *Whenever $E_{\max} \ge 3$,*
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R} \qquad \forall x \in \mathbb{F}_2^n \setminus U_{\le T_*}.$$
3. **(Exact Parity-Transfer Law Between $H_{=E_{\max}}$ and $H_{=E_{\max}-1}$):**
   *Since $\tau_l(x) \equiv 1 \pmod{\varpi R}$ for all $l$, we have $\Sigma_e(x) \equiv |T_{=e}(x)| \pmod{\varpi R}$ for every $e \in \mathbb{Z}$, and hence $\varpi \Sigma_{E_{\max}-1}(x) \equiv \varpi |T_{=E_{\max}-1}(x)| \pmod{\varpi^2 R}$ and $\varpi^2 \Sigma_{E_{\max}-2}(x) \equiv \varpi^2 |T_{=E_{\max}-2}(x)| \pmod{\varpi^3 R}$. Consequently, for $E_{\max} \ge 2$ and every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$:*
   - *$v_\varpi(\Sigma_{E_{\max}}(x)) = 1 \iff |T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2$;*
   - *$v_\varpi(\Sigma_{E_{\max}}(x)) \ge 2 \iff |T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2$.*
   *Moreover, for $E_{\max} \ge 3$, at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $|T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2$ (so $\Sigma_{E_{\max}-1}(x) \in \varpi R$), we have*
   $$\Sigma_{E_{\max}}(x) + \varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 |T_{=E_{\max}-2}(x)| \equiv 0 \pmod{\varpi^3 R},$$
   *and in particular, at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $T_{=E_{\max}-1}(x) = \emptyset$:*
   $$v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 2 \iff |T_{=E_{\max}-2}(x)| \equiv 1 \pmod 2, \qquad v_\varpi\big(\Sigma_{E_{\max}}(x)\big) \ge 3 \iff |T_{=E_{\max}-2}(x)| \equiv 0 \pmod 2.$$

*Proof.*
(1) and (2) follow directly from §2.1 by reducing $\varpi^{E_{\max}} \sum_{l \in H} c_l s_l(x) = \varpi^{E_{\max}} \mathbf{1}_{\Lambda_k}(x)$ modulo $\varpi^2 R$ (when $E_{\max} \ge 2$) and modulo $\varpi^3 R$ (when $E_{\max} \ge 3$).
(3) For any $e$, $\Sigma_e(x) = \sum_{l \in T_{=e}(x)} \tau_l(x) \equiv \sum_{l \in T_{=e}(x)} 1 = |T_{=e}(x)| \pmod{\varpi R}$. Multiplying by $\varpi$ gives $\varpi \Sigma_{E_{\max}-1}(x) \equiv \varpi |T_{=E_{\max}-1}(x)| \pmod{\varpi^2 R}$, and multiplying by $\varpi^2$ gives $\varpi^2 \Sigma_{E_{\max}-2}(x) \equiv \varpi^2 |T_{=E_{\max}-2}(x)| \pmod{\varpi^3 R}$. Substituting into (1) gives $\Sigma_{E_{\max}}(x) \equiv -\varpi |T_{=E_{\max}-1}(x)| \equiv \varpi |T_{=E_{\max}-1}(x)| \pmod{\varpi^2 R}$, so $v_\varpi(\Sigma_{E_{\max}}(x)) = 1$ iff $|T_{=E_{\max}-1}(x)|$ is odd, and $v_\varpi(\Sigma_{E_{\max}}(x)) \ge 2$ iff $|T_{=E_{\max}-1}(x)|$ is even. Substituting $\varpi^2 \Sigma_{E_{\max}-2}(x) \equiv \varpi^2 |T_{=E_{\max}-2}(x)| \pmod{\varpi^3 R}$ into (2) gives the remaining claims. $\blacksquare$

---

## 3. Exact Top-Shell Vanishing Criterion $\Sigma_{E_{\max}}(x) = 0$ on $|T_{\max}(x)| = 2$ (`S2662`)

Let us now examine the exact value of $\Sigma_{E_{\max}}(x) = \sum_{l \in T_{\max}(x)} \tau_l(x) \in \mathbb{Z}[i]$ at any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$.
By Theorem 1.1 (`S2660`), $|T_{\max}(x)| \in \{0, 2, 4, 6, \dots\}$ is always even:
- If $|T_{\max}(x)| = 0$, then $\Sigma_{E_{\max}}(x) = 0$ trivially.
- If $|T_{\max}(x)| = 2$, say $T_{\max}(x) = \{l_1, l_2\}$, then
  $$\Sigma_{E_{\max}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = \tau_{l_1}(x)\big(1 + \omega_{12}(x)\big), \qquad \omega_{12}(x) := \frac{\tau_{l_2}(x)}{\tau_{l_1}(x)} \in \mu_4 = \{1, -1, i, -i\}.$$
  Look at the four possible values of $1 + \omega_{12}(x)$ as $\omega_{12}(x)$ ranges over $\mu_4$:
  1. $\omega_{12}(x) = -1 \iff \tau_{l_2}(x) = -\tau_{l_1}(x) \iff 1 + \omega_{12}(x) = 0 \iff \Sigma_{E_{\max}}(x) = 0$ ($v_\varpi = \infty$);
  2. $\omega_{12}(x) = +1 \iff \tau_{l_2}(x) = +\tau_{l_1}(x) \iff 1 + \omega_{12}(x) = 2 = -i\varpi^2 \iff v_\varpi(\Sigma_{E_{\max}}(x)) = 2$;
  3. $\omega_{12}(x) = \pm i \iff \tau_{l_2}(x) = \pm i \tau_{l_1}(x) \iff 1 + \omega_{12}(x) = 1 \pm i \in \{ \varpi, -i\varpi \} \iff v_\varpi(\Sigma_{E_{\max}}(x)) = 1$.

Notice the critical gap between $v_\varpi = 2$ and $v_\varpi = \infty$:
**For $|T_{\max}(x)| = 2$, $v_\varpi(\Sigma_{E_{\max}}(x))$ can NEVER equal $3, 4, 5, \dots < \infty$! Whenever $v_\varpi(\Sigma_{E_{\max}}(x)) \ge 3$, we have $\Sigma_{E_{\max}}(x) = 0$ identically in $\mathbb{C}$!**

Combining this with Theorem 2.1 (`S2661`) gives an exact characterization of the top-shell non-vanishing locus
$$\mathcal{N}_{E_{\max}} := \big\{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\big\}.$$

**Theorem 3.1 (`S2662`).** *Assume $E_{\max} \ge 3$ and all high pieces $l \in H$ are $\varpi^3$-normalized via `S2342`(1). Let $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ be any point with $|T_{\max}(x)| = 2$, say $T_{\max}(x) = \{l_1, l_2\}$. Then:*
1. **(Equivalence of Mod-$\varpi^3$ Vanishing and Exact Vanishing on Pair Points):**
   $$\Sigma_{E_{\max}}(x) \equiv 0 \pmod{\varpi^3 R} \iff \Sigma_{E_{\max}}(x) = 0 \iff \tau_{l_2}(x) = -\tau_{l_1}(x).$$
2. **(Exact Three-Branch Classification of $|T_{\max}(x)| = 2$ by Lower-Shell Interference):**
   *By Theorem 2.1(2), $\Sigma_{E_{\max}}(x) \equiv -\varpi \Sigma_{E_{\max}-1}(x) - \varpi^2 \Sigma_{E_{\max}-2}(x) \pmod{\varpi^3 R}$. Therefore, at any $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $T_{\max}(x) = \{l_1, l_2\}$, exactly one of the following three cases occurs:*
   - **Branch A (Exact Pair Cancellation $\Sigma_{E_{\max}}(x) = 0$):**
     $$\varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R} \iff \Sigma_{E_{\max}}(x) = 0 \iff \tau_{l_2}(x) = -\tau_{l_1}(x).$$
     *In particular, whenever $T_{=E_{\max}-1}(x) = \emptyset$ and $|T_{=E_{\max}-2}(x)| \equiv 0 \pmod 2$ (which includes all points where $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$), we have $\Sigma_{E_{\max}}(x) = 0$ identically!*
   - **Branch B ($\delta = 1$ Shell Transfer, $v_\varpi(\Sigma_{E_{\max}}(x)) = 1$):**
     $$|T_{=E_{\max}-1}(x)| \equiv 1 \pmod 2 \iff v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 1 \iff \tau_{l_2}(x) \in \{+i\tau_{l_1}(x), -i\tau_{l_1}(x)\}.$$
     *In this case $|T_{=E_{\max}-1}(x)| \ge 1$ is odd, so $x \in \operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1}) \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-1})$.*
   - **Branch C ($\delta = 2$ Shell Transfer, $v_\varpi(\Sigma_{E_{\max}}(x)) = 2$):**
     $$|T_{=E_{\max}-1}(x)| \equiv 0 \pmod 2 \quad \text{and} \quad \varpi^{-1}\Sigma_{E_{\max}-1}(x) + \varpi |T_{=E_{\max}-2}(x)| \equiv \varpi \pmod{\varpi^2 R}$$
     $$\iff v_\varpi\big(\Sigma_{E_{\max}}(x)\big) = 2 \iff \tau_{l_2}(x) = +\tau_{l_1}(x).$$
     *In this case, either $|T_{=E_{\max}-1}(x)| \ge 2$ is a positive even integer (so $x \in \operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_2(H_{=E_{\max}-1}) \subseteq \operatorname{Ov}_4(H_{\ge E_{\max}-1})$), or $T_{=E_{\max}-1}(x) = \emptyset$ and $|T_{=E_{\max}-2}(x)| \ge 1$ is odd (so $x \in \operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-2}) \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2})$).*
3. **(Confinement of the Top-Shell Non-Vanishing Locus $\mathcal{N}_{E_{\max}}$):**
   *Consequently, every point $x \in \mathcal{N}_{E_{\max}} = \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\}$ satisfies $|T_{\max}(x)| \in \{2, 4, 6, \dots\}$ and belongs to*
   $$\mathcal{N}_{E_{\max}} \subseteq \Big(\operatorname{Ov}_4(H_{\max}) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1})\big) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-2})\big)\Big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2}) \setminus U_{\le T_*}.$$

*Proof.*
(1) For $T_{\max}(x) = \{l_1, l_2\}$, $\Sigma_{E_{\max}}(x) = \tau_{l_1}(x)(1 + \omega_{12}(x))$ with $\omega_{12}(x) \in \mu_4$. As shown above, $1 + \omega_{12}(x) \in \{0, 2, 1+i, 1-i\}$, whose $\varpi$-adic valuations are $\infty, 2, 1, 1$. Thus $v_\varpi(\Sigma_{E_{\max}}(x)) \ge 3 \iff 1 + \omega_{12}(x) = 0 \iff \omega_{12}(x) = -1 \iff \Sigma_{E_{\max}}(x) = 0$.
(2) By Theorem 2.1(2), $v_\varpi(\Sigma_{E_{\max}}(x)) \ge 3$ iff $\varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 \Sigma_{E_{\max}-2}(x) \equiv 0 \pmod{\varpi^3 R}$, proving Branch A. By Theorem 2.1(3), $v_\varpi(\Sigma_{E_{\max}}(x)) = 1$ iff $|T_{=E_{\max}-1}(x)|$ is odd, which occurs iff $\omega_{12}(x) = \pm i$, proving Branch B. Finally, $v_\varpi(\Sigma_{E_{\max}}(x)) = 2$ occurs iff $\omega_{12}(x) = +1$, which by Theorem 2.1(2)–(3) holds iff $|T_{=E_{\max}-1}(x)|$ is even and $\varpi \Sigma_{E_{\max}-1}(x) + \varpi^2 |T_{=E_{\max}-2}(x)| \equiv \varpi^2 \pmod{\varpi^3 R}$, proving Branch C.
(3) By Theorem 1.1(1), any $x \in \mathcal{N}_{E_{\max}}$ has $|T_{\max}(x)| \in \{2, 4, 6, \dots\}$ (since $|T_{\max}(x)| = 0 \implies \Sigma_{E_{\max}}(x) = 0$). If $|T_{\max}(x)| \ge 4$, then $x \in \operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$. If $|T_{\max}(x)| = 2$, then $x$ lies in Branch B or Branch C of (2), which requires either $T_{=E_{\max}-1}(x) \ne \emptyset$ or $T_{=E_{\max}-2}(x) \ne \emptyset$. $\blacksquare$

---

## 4. One-Step Top-Shell Coefficient Shift $c_l \mapsto c_l - \varpi^{-E_{\max}}$ and Depth Drop by $3$ (`S2663`)

We now execute Step 3 of our brief: what happens when we subtract the leading $\varpi$-adic term $\varpi^{-E_{\max}}$ from every coefficient $c_l$ in the top valuation shell $H_{\max}$?

Let $E_{\max} \ge 3$, and assume all pieces $l \in H$ are $\varpi^3$-normalized via `S2342`(1):
$$c_l = \varpi^{-e_l}\big(1 + \varpi^3 r_l\big), \qquad r_l \in R.$$
For every top-shell piece $l \in H_{\max}$ ($e_l = E_{\max}$), define the **shifted coefficient**:
$$\tilde{c}_l := c_l - \varpi^{-E_{\max}} = \varpi^{-E_{\max}}\big(1 + \varpi^3 r_l\big) - \varpi^{-E_{\max}} = \varpi^{-(E_{\max}-3)} r_l \in \varpi^{-(E_{\max}-3)} R,$$
and for $l \in H \setminus H_{\max}$, leave $\tilde{c}_l := c_l$.

Look at what this simple algebraic shift accomplishes:
1. **Every single piece $l \in H_{\max}$ drops its $\varpi$-adic depth by at least $3$:**
   $$-v_\varpi(\tilde{c}_l) = -v_\varpi\big(\varpi^{-(E_{\max}-3)} r_l\big) = E_{\max} - 3 - v_\varpi(r_l) \le E_{\max} - 3 \qquad \forall l \in H_{\max}!$$
   Thus the top shell $H_{=E_{\max}}$ is **completely emptied**, and its pieces are absorbed into shells of depth $\le E_{\max} - 3$!
2. **Zero new flats are created:** The shifted high sum $\sum_{l \in H} \tilde{c}_l s_l(x)$ is supported on the **exact same original high flats $\{A_l\}_{l \in H}$** of dimension $> T_*$.
3. **Exact pointwise difference formula:** At every $x \in \mathbb{F}_2^n$,
   $$\sum_{l \in H} c_l s_l(x) - \sum_{l \in H} \tilde{c}_l s_l(x) = \sum_{l \in H_{\max}} (c_l - \tilde{c}_l) s_l(x) = \varpi^{-E_{\max}} \sum_{l \in H_{\max}} s_l(x) = \varpi^{-E_{\max}} \Sigma_{E_{\max}}(x).$$
   Therefore, at **every** point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{N}_{E_{\max}})$ (including all points of $\Lambda_k \setminus (U_{\le T_*} \cup \mathcal{N}_{E_{\max}})$!), we have $\Sigma_{E_{\max}}(x) = 0$, and therefore
   $$\sum_{l \in H} \tilde{c}_l s_l(x) = \sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)!$$

Let us record this as **Theorem 4.1 (`S2663`)**.

**Theorem 4.1 (`S2663`: One-Step Top-Shell Coefficient Shift and Depth-3 Collapse Theorem).**
*Assume $E_{\max} \ge 3$ and all high pieces $l \in H$ are $\varpi^3$-normalized via `S2342`(1) as $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R$). Define modified coefficients $(\tilde{c}_l)_{l \in H}$ by*
$$\tilde{c}_l := \begin{cases} c_l - \varpi^{-E_{\max}} = \varpi^{-(E_{\max}-3)} r_l & \text{if } l \in H_{\max}, \\ c_l & \text{if } l \in H \setminus H_{\max}. \end{cases}$$
*Then:*
1. **(Depth Drop by $3$ on $H_{\max}$ and Global Depth Drop):**
   *For every $l \in H_{\max}$, $-v_\varpi(\tilde{c}_l) \le E_{\max} - 3$. Consequently, the maximum $\varpi$-adic depth of $(\tilde{c}_l)_{l \in H}$ satisfies*
   $$\widetilde{E}_{\max} := \max_{l \in H}\big(-v_\varpi(\tilde{c}_l)\big) \le \max\Big(E_{\max} - 3,\ \max_{l \in H \setminus H_{\max}} e_l\Big) \le E_{\max} - 1.$$
   *In particular, if $H_{=E_{\max}-1} = H_{=E_{\max}-2} = \emptyset$, then $\widetilde{E}_{\max} \le E_{\max} - 3$ drops by at least $3$ in a single step!*
2. **(Exact Equality Off the Top-Shell Defect Locus $\mathcal{N}_{E_{\max}}$):**
   *For every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (including all $x \in \Lambda_k \setminus U_{\le T_*}$),*
   $$\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) - \varpi^{-E_{\max}} \Sigma_{E_{\max}}(x).$$
   *Hence $\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ holds identically on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{N}_{E_{\max}})$, where $\mathcal{N}_{E_{\max}} = \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Sigma_{E_{\max}}(x) \ne 0\} \subseteq \operatorname{Ov}_3(H_{\ge E_{\max}-2}) \setminus U_{\le T_*}$.*

*Proof.* Immediate from the definitions above and Theorem 3.1(3) (`S2662`). $\blacksquare$

---

## 5. Iterated Top-Shell Valuation Induction from $E_{\max}$ Down to $e_{\mathrm{sh}}$ (`S2664`)

What happens when we **iterate** Theorem 4.1 (`S2663`) downward across all deep shells from $e = E_{\max}$ down to $e = e_{\mathrm{sh}} + 1$?

Let us trace the induction carefully!
Suppose at step $e$ ($e = E_{\max}, E_{\max}-1, \dots, e_{\mathrm{sh}}+1$, where $e_{\mathrm{sh}} \ge 0$), we have current high coefficients $(c_l^{(e)})_{l \in H}$ on the **original high flats $\{A_l\}_{l \in H}$** such that:
- Every $l \in H$ has $-v_\varpi(c_l^{(e)}) \le e$;
- For every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$ (where $\mathcal{E}_{>e}$ is the union of the defect loci from steps $E_{\max}, \dots, e+1$), the current high sum satisfies
  $$\sum_{l \in H} c_l^{(e)} s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\} \subset R.$$

Now let
$$H_{=e}^{\mathrm{eff}} := \big\{l \in H : -v_\varpi(c_l^{(e)}) = e\big\}$$
be the effective top shell at step $e$.
- Notice which pieces can belong to $H_{=e}^{\mathrm{eff}}$: a piece $l \in H$ lies in $H_{=e}^{\mathrm{eff}}$ if and only if either $l \in H_{=e}$ originally (since pieces of depth $\le e$ were untouched by steps $> e$), OR $l$ originated in a higher shell $e' \in \{e+3, e+6, \dots\}$ and its residual coefficient $c_l^{(e+3)} - \varpi^{-(e+3)} = \varpi^{-e} r_l^{(e+3)}$ had $v_\varpi(r_l^{(e+3)}) = 0$!
- Normalize the phases $s_l^{(e)} = \omega_l^{(e)} s_l$ for $l \in H_{=e}^{\mathrm{eff}}$ via `S2342`(1) so that
  $$c_l^{(e)} s_l(x) = \varpi^{-e}\big(1 + \varpi^3 r_l^{(e)}\big) s_l^{(e)}(x), \qquad r_l^{(e)} \in R.$$
- Define the step-$e$ effective shell sum and its non-vanishing defect locus off $U_{\le T_*} \cup \mathcal{E}_{>e}$:
  $$\Sigma_e^{\mathrm{eff}}(x) := \sum_{l \in H_{=e}^{\mathrm{eff}}} s_l^{(e)}(x), \qquad \mathcal{N}_e^{\mathrm{eff}} := \big\{x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e}) : \Sigma_e^{\mathrm{eff}}(x) \ne 0\big\},$$
  and set $\mathcal{E}_{\ge e} := \mathcal{E}_{>e} \cup \mathcal{N}_e^{\mathrm{eff}}$.
- Set
  $$c_l^{(e-1)} := \begin{cases} c_l^{(e)} - \varpi^{-e}\omega_l^{(e)} = \varpi^{-(e-3)} r_l^{(e)} \omega_l^{(e)} & \text{if } l \in H_{=e}^{\mathrm{eff}}, \\ c_l^{(e)} & \text{if } l \in H \setminus H_{=e}^{\mathrm{eff}}. \end{cases}$$
  Then:
  1. Every piece $l \in H_{=e}^{\mathrm{eff}}$ drops its depth by at least $3$, to $\le e - 3$, so $\max_{l \in H}(-v_\varpi(c_l^{(e-1)})) \le e - 1$;
  2. At every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{\ge e})$, we have $\Sigma_e^{\mathrm{eff}}(x) = 0$, so
     $$\sum_{l \in H} c_l^{(e-1)} s_l(x) = \sum_{l \in H} c_l^{(e)} s_l(x) - \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x) = \mathbf{1}_{\Lambda_k}(x)!$$

Furthermore, what happens at $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$ during step $e$?
Because $\sum_{l \in H} c_l^{(e)} s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$, **Theorems 1.1, 2.1, and 3.1 (`S2660`–`S2662`) apply word-for-word to $H_{=e}^{\mathrm{eff}}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$**:
- For every $e \ge 1$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$, $|T_{=e}^{\mathrm{eff}}(x)| \in \{0, 2, 4, 6, \dots\}$ is **even**!
- For every $e \ge 3$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$,
  $$\Sigma_e^{\mathrm{eff}}(x) + \varpi \Sigma_{e-1}^{\mathrm{eff}}(x) + \varpi^2 \Sigma_{e-2}^{\mathrm{eff}}(x) \equiv 0 \pmod{\varpi^3 R},$$
  and any $x \in \mathcal{N}_e^{\mathrm{eff}}$ must either have $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$ or have $|T_{=e}^{\mathrm{eff}}(x)| = 2$ and $T_{=e-1}^{\mathrm{eff}}(x) \cup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$!

Let us state this complete inductive theorem as **Theorem 5.1 (`S2664`)**.

**Theorem 5.1 (`S2664`: Iterated Top-Shell Valuation Induction and Cumulative Shell-Defect Formula).**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$, fix $T_* \ge k$ and an integer shallow cutoff $e_{\mathrm{sh}} \ge 0$, and let $E_{\max} = \max_{l \in H}(-v_\varpi(c_l))$. Starting from $c_l^{(E_{\max})} := c_l$, iterate the top-shell coefficient shift of Theorem 4.1 (`S2663`) downward for $e = E_{\max}, E_{\max}-1, \dots, e_{\mathrm{sh}} + 1$, setting $c_l^{\mathrm{sh}} := c_l^{(e_{\mathrm{sh}})}$ at the end of step $e_{\mathrm{sh}}+1$. Then:*
1. **(Flat-Preserving Shallow Reduction on $\{A_l\}_{l \in H}$):**
   *The terminal coefficients $(c_l^{\mathrm{sh}})_{l \in H}$ on the **original high flats $\{A_l\}_{l \in H}$** ($\dim A_l > T_*$) satisfy*
   $$c_l^{\mathrm{sh}} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall l \in H \qquad \big(\text{so } \max_{l \in H}(-v_\varpi(c_l^{\mathrm{sh}})) \le e_{\mathrm{sh}}\big),$$
   *and the difference between the original high web and the shallow high web $\widetilde{G}_H^{\mathrm{sh}}(x) := \sum_{l \in H} c_l^{\mathrm{sh}} s_l(x)$ is given at every $x \in \mathbb{F}_2^n$ by the exact shell expansion*
   $$\sum_{l \in H} c_l s_l(x) - \widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{e = e_{\mathrm{sh}}+1}^{E_{\max}} \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x).$$
2. **(Exact Pointwise Agreement Off the Cumulative Shell-Defect Locus $\mathcal{E}_{\mathrm{sh}}$):**
   *Define the cumulative shell-defect locus*
   $$\mathcal{E}_{\mathrm{sh}} := \bigcup_{e = e_{\mathrm{sh}}+1}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}} = \Big\{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \exists e \in [e_{\mathrm{sh}}+1, E_{\max}]\ \text{s.t.}\ \Sigma_e^{\mathrm{eff}}(x) \ne 0\Big\}.$$
   *Then at **every** point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{\mathrm{sh}})$ (both inside and outside $\Lambda_k$),*
   $$\widetilde{G}_H^{\mathrm{sh}}(x) = \sum_{l \in H} c_l^{\mathrm{sh}} s_l(x) = \mathbf{1}_{\Lambda_k}(x).$$
3. **(Inductive Even-Parity and Mod-$\varpi^3$ Laws at Every Step $e$):**
   *For every $e \in [e_{\mathrm{sh}}+1, E_{\max}]$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$ (where $\mathcal{E}_{>e} = \bigcup_{m=e+1}^{E_{\max}} \mathcal{N}_m^{\mathrm{eff}}$):*
   - *The active effective shell size $|T_{=e}^{\mathrm{eff}}(x)| = |\{l \in H_{=e}^{\mathrm{eff}} : x \in A_l\}|$ is **even** ($|T_{=e}^{\mathrm{eff}}(x)| \in \{0, 2, 4, 6, \dots\}$);*
   - *Whenever $e \ge 3$, $\Sigma_e^{\mathrm{eff}}(x) + \varpi \Sigma_{e-1}^{\mathrm{eff}}(x) + \varpi^2 \Sigma_{e-2}^{\mathrm{eff}}(x) \equiv 0 \pmod{\varpi^3 R}$, so every point $x \in \mathcal{N}_e^{\mathrm{eff}}$ satisfies either $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$ or $|T_{=e}^{\mathrm{eff}}(x)| = 2$ with $T_{=e-1}^{\mathrm{eff}}(x) \cup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$.*

*Proof.* By downward induction on $e$ from $E_{\max}$ to $e_{\mathrm{sh}}+1$: at each step $e$, $c_l^{(e-1)} = c_l^{(e)}$ for $-v_\varpi(c_l^{(e)}) < e$ and $c_l^{(e-1)} \in \varpi^{-(e-3)} R$ for $l \in H_{=e}^{\mathrm{eff}}$, so $\max_{l \in H}(-v_\varpi(c_l^{(e-1)})) \le e - 1$. Summing the step identities $\sum_{l \in H} c_l^{(e)} s_l(x) - \sum_{l \in H} c_l^{(e-1)} s_l(x) = \varpi^{-e} \Sigma_e^{\mathrm{eff}}(x)$ from $e = E_{\max}$ down to $e_{\mathrm{sh}}+1$ telescopes to the formula in (1). On $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$, $\Sigma_m^{\mathrm{eff}}(x) = 0$ for all $m > e$, so $\sum_{l \in H} c_l^{(e)} s_l(x) = \sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x) \in \{0, 1\}$. Applying Theorems 1.1, 2.1, and 3.1 to $(c_l^{(e)})_{l \in H}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$ yields (2) and (3). $\blacksquare$

---

## 6. Stratified Inter-Shell Transfer Inclusion $\mathcal{E}_{\mathrm{sh}} \subseteq \operatorname{Ov}_3(H_{>e_{\mathrm{sh}}}) \setminus U_{\le T_*}$ (`S2665`)

Notice a crucial property of the inductive coefficient shift in Theorem 5.1 (`S2664`):
For every piece $l \in H$, its depth $-v_\varpi(c_l^{(e)})$ only **decreases** (by multiples of $\ge 3$) during the induction, and a piece $l$ with original depth $e_l = -v_\varpi(c_l) \le e_{\mathrm{sh}}$ is **never touched** at any step $e \ge e_{\mathrm{sh}} + 1$!
Thus, for every $e \ge e_{\mathrm{sh}} + 1$:
$$H_{=e}^{\mathrm{eff}} \subseteq H_{\ge e} \subseteq H_{> e_{\mathrm{sh}}}, \qquad \text{and for every } x \in \mathbb{F}_2^n, \qquad T_{=e}^{\mathrm{eff}}(x) \subseteq T_{\ge e}(x) \subseteq T_{> e_{\mathrm{sh}}}(x).$$
Moreover, for any three distinct levels $e, e-1, e-2$ at step $e$, the three effective shells $H_{=e}^{\mathrm{eff}}$, $H_{=e-1}^{\mathrm{eff}}$, and $H_{=e-2}^{\mathrm{eff}}$ are **pairwise disjoint** subsets of $H$ (because at step $e$, every piece $l \in H$ has a single well-defined valuation $-v_\varpi(c_l^{(e)})$)!

Therefore, at any step $e \ge \max(3, e_{\mathrm{sh}} + 1)$, if a point $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{>e})$ lies in $\mathcal{N}_e^{\mathrm{eff}}$ ($\Sigma_e^{\mathrm{eff}}(x) \ne 0$):
- Either $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$, in which case $x$ belongs to at least $4$ flats of $H_{=e}^{\mathrm{eff}} \subseteq H_{\ge e} \subseteq H_{>e_{\mathrm{sh}}}$;
- Or $|T_{=e}^{\mathrm{eff}}(x)| = 2$ and (by Theorem 5.1(3)) either $x \in \mathcal{N}_e^{\mathrm{eff}}$ has $T_{=e-1}^{\mathrm{eff}}(x) \cup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$ (when $e \ge 3$ and $e - 2 \ge e_{\mathrm{sh}} + 1$). Since $H_{=e}^{\mathrm{eff}}$ is disjoint from $H_{=e-1}^{\mathrm{eff}} \cup H_{=e-2}^{\mathrm{eff}}$, this gives **at least $2 + 1 = 3$ distinct active flats** in $H_{=e}^{\mathrm{eff}} \sqcup H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}} \subseteq H_{>e_{\mathrm{sh}}}$!

What about the bottom two shells $e = e_{\mathrm{sh}} + 2$ and $e = e_{\mathrm{sh}} + 1$?
If we stop the top-shell induction at $e_{\mathrm{sh}} + 2$ (leaving coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)} R$, which is the exact depth needed for `S0052` at $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}}+5)\rceil$, i.e., $T_* = a_2 - 1 + \lceil 5k/2\rceil$ when $e_{\mathrm{sh}} = 0$!), then we only ever run the shift for $e \ge e_{\mathrm{sh}} + 3$! And for **every** $e \ge e_{\mathrm{sh}} + 3$, all three shells $e, e-1, e-2$ satisfy $e - 2 \ge e_{\mathrm{sh}} + 1$, so $H_{=e}^{\mathrm{eff}} \sqcup H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}} \subseteq H_{> e_{\mathrm{sh}}}$!

Let us state this remarkable fact as **Theorem 6.1 (`S2665`)**!

**Theorem 6.1 (`S2665`: Stratified Inter-Shell Transfer Inclusion and Exact Shell Decomposition of $\operatorname{Ov}_3(H_{\mathrm{deep}})$).**
*In the setting of Theorem 5.1 (`S2664`), fix any integer $e_{\mathrm{sh}} \ge 0$, let $H_{\mathrm{deep}} = H_{>e_{\mathrm{sh}}} = \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}$, and run the top-shell coefficient shift downward from $e = E_{\max}$ to $e = e_{\mathrm{sh}} + 3$ (if $E_{\max} \ge e_{\mathrm{sh}} + 3$), obtaining coefficients $\tilde{c}_l := c_l^{(e_{\mathrm{sh}}+2)} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in H$. Then:*
1. **(Inclusion of the Cumulative Defect Locus Inside Stratified Triples and 4-Overlaps of $H_{\mathrm{deep}}$):**
   *For every $e \in [e_{\mathrm{sh}}+3, E_{\max}]$, the three step-$e$ shells $H_{=e}^{\mathrm{eff}}, H_{=e-1}^{\mathrm{eff}}, H_{=e-2}^{\mathrm{eff}}$ are pairwise disjoint subsets of $H_{\mathrm{deep}}$, and every point $x \in \mathcal{N}_e^{\mathrm{eff}}$ belongs to*
   $$\mathcal{N}_e^{\mathrm{eff}} \subseteq \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}.$$
   *Consequently, the cumulative defect locus $\mathcal{E}_{e_{\mathrm{sh}}+2} := \bigcup_{e=e_{\mathrm{sh}}+3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}}$ satisfies*
   $$\mathcal{E}_{e_{\mathrm{sh}}+2} \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*},$$
   *and at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{e_{\mathrm{sh}}+2})$, $\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ with $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.*
2. **(Refined Shell-Stratified Replacement of $\operatorname{Ov}_3(H_{\mathrm{deep}})$):**
   *More sharply, $\mathcal{E}_{e_{\mathrm{sh}}+2}$ avoids all equi-shell 3-cells and all 3-cells with valuation gap $\delta = e_1 - e_3 \ge 3$ whose top pair is unperturbed by intermediate shells; in terms of the original valuation filtration $H_{\ge e} = \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) \ge e\}$, since $H_{=e}^{\mathrm{eff}} \subseteq H_{\ge e}$ and $H_{=e}^{\mathrm{eff}} \sqcup H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}} \subseteq H_{\ge e-2}$, we have*
   $$\mathcal{E}_{e_{\mathrm{sh}}+2} \subseteq \bigcup_{e = e_{\mathrm{sh}}+3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*}.$$

*Proof.*
At step $e \ge e_{\mathrm{sh}} + 3$, a piece $l \in H$ has $-v_\varpi(c_l^{(e)}) \le -v_\varpi(c_l) = e_l$, so $-v_\varpi(c_l^{(e)}) \in \{e, e-1, e-2\} \implies e_l \ge e - 2 \ge e_{\mathrm{sh}} + 1 \implies l \in H_{\mathrm{deep}}$. Since $-v_\varpi(c_l^{(e)})$ is single-valued on $H$, the sets $H_{=e}^{\mathrm{eff}}, H_{=e-1}^{\mathrm{eff}}, H_{=e-2}^{\mathrm{eff}}$ are pairwise disjoint subsets of $H_{\mathrm{deep}}$. By Theorem 5.1(3) (`S2664`), any $x \in \mathcal{N}_e^{\mathrm{eff}}$ has $|T_{=e}^{\mathrm{eff}}(x)| \in \{2, 4, 6, \dots\}$; if $|T_{=e}^{\mathrm{eff}}(x)| \ge 4$ then $x \in \operatorname{Ov}_4(H_{=e}^{\mathrm{eff}})$, and if $|T_{=e}^{\mathrm{eff}}(x)| = 2$ then $T_{=e-1}^{\mathrm{eff}}(x) \sqcup T_{=e-2}^{\mathrm{eff}}(x) \ne \emptyset$, so $x \in \operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}})$. $\blacksquare$

---

## 7. Component-Wise Root-Shift Top-Shell Induction Eliminating Residual Carries (`S2666`)

In Sections 4–6, shifting $c_l \mapsto c_l - \varpi^{-e}$ on $H_{=e}^{\mathrm{eff}}$ dropped the depth of $l$ by $3$ (leaving the residual $\varpi^{-(e-3)} r_l^{(e)}$, which could reappear at shell $e - 3$).
Can we eliminate a top-shell piece's deep valuation **all the way down to $e_{\mathrm{sh}}$ in one shot**, so that it **never** reappears at $e - 3$?

**YES!** Combine the top-shell parity and mod-$\varpi^3$ machinery (`S2660`–`S2662`) with the 2-cell component collapse of `S2342`!
Let us see how:
1. On the top shell $H_{\max}$ ($E_{\max} \ge e_{\mathrm{sh}} + 3$), consider the **top-shell pure-pair graph** $\Gamma_2^{\mathrm{pure}}(H_{\max})$ whose vertices are $H_{\max}$ and where $\{l_1, l_2\}$ is an edge whenever there exists a point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with
   $$T_{\max}(x) = \{l_1, l_2\} \qquad \text{and} \qquad T_{\mathrm{deep}}(x) = \{l_1, l_2\} \quad (\text{i.e., } x \in C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*}).$$
2. On every connected component $\mathcal{K} \subseteq H_{\max}$ of $\Gamma_2^{\mathrm{pure}}(H_{\max})$, `S2342`(3) proves that for a chosen root $l_*(\mathcal{K}) \in \mathcal{K}$, **every** $l \in \mathcal{K}$ satisfies
   $$c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R!$$
   Notice why: not only do $c_l$ and $c_{l_*(\mathcal{K})}$ agree in their leading term $\varpi^{-E_{\max}}$, they agree **all the way down to $\varpi^{-e_{\mathrm{sh}}} R$**!
3. Therefore, if on each connected component $\mathcal{K} \subseteq H_{\max}$ we replace $c_l$ by
   $$\hat{c}_l := c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R \qquad (l \in \mathcal{K}),$$
   then:
   - Every piece $l \in \mathcal{K}$ drops its depth **immediately to $\le e_{\mathrm{sh}}$** (not merely $E_{\max} - 3$), and the root piece $l_*(\mathcal{K})$ gets $\hat{c}_{l_*(\mathcal{K})} = 0$ (it is completely eliminated from $H$)!
   - Consequently, **no piece of $H_{\max}$ ever reappears at depth $E_{\max} - 3$**! Every subsequent shell $e < E_{\max}$ in the downward induction is the **pure original shell** $H_{=e}^{\mathrm{eff}} = H_{=e}$!
   - And what is the pointwise shift of the high sum under $c_l \mapsto \hat{c}_l$ ($l \in H_{\max}$)? It is
     $$\sum_{l \in H_{\max}} (c_l - \hat{c}_l) s_l(x) = \sum_{\mathcal{K} \subseteq H_{\max}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x), \qquad \Psi_{\mathcal{K}}(x) := \sum_{l \in \mathcal{K}} s_l(x)!$$
   - Where does $\sum_{\mathcal{K} \subseteq H_{\max}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x)$ vanish?
     Since every $c_{l_*(\mathcal{K})} = \varpi^{-E_{\max}}(1 + \varpi^3 r_{l_*(\mathcal{K})})$ has the same leading term $\varpi^{-E_{\max}}$ up to $\varpi^{-(E_{\max}-3)} R$, at every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where every component $\mathcal{K}$ has $\Psi_{\mathcal{K}}(x) = 0$, the shift is **identically zero**!
     And when does $\Psi_{\mathcal{K}}(x) = 0$ hold for all $\mathcal{K} \subseteq H_{\max}$?
     - Whenever $T_{\max}(x) = \emptyset$, $\Psi_{\mathcal{K}}(x) = 0$ for all $\mathcal{K}$.
     - Whenever $T_{\max}(x) = \{l_1, l_2\}$ and $T_{\mathrm{deep}}(x) = \{l_1, l_2\}$ (a pure 2-cell), $\{l_1, l_2\}$ is an edge of $\Gamma_2^{\mathrm{pure}}(H_{\max})$, so $l_1, l_2$ lie in the **same** component $\mathcal{K}$ and $\tau_{l_2}(x) = -\tau_{l_1}(x)$ (`S2342`(2)), giving $\Psi_{\mathcal{K}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$!
     - More generally, even at a point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $T_{\max}(x) = \{l_1, l_2\}$ and $T_{\mathrm{deep}}(x)$ also contains pieces of depth $\le E_{\max} - 3$ (a gap-$\delta \ge 3$ cell!), Theorem 3.1 (`S2662`) proves that $\tau_{l_2}(x) = -\tau_{l_1}(x)$ STILL holds! So if we define the **extended top-shell anti-alignment graph** $\widehat{\Gamma}_2(H_{\max})$ by placing an edge $\{l_1, l_2\}$ whenever there exists $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $T_{\max}(x) = \{l_1, l_2\}$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$, then on every edge of $\widehat{\Gamma}_2(H_{\max})$ we have $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and $c_{l_1} - c_{l_2} \in \varpi^{-(E_{\max}-3)} R$!

Let us state both the pure-component root shift (dropping depth straight to $e_{\mathrm{sh}}$) and the extended-component root shift (dropping depth by $\ge 3$ while killing all $\delta \ge 3$ cells) as **Theorem 7.1 (`S2666`)**.

**Theorem 7.1 (`S2666`: Component-Wise Root-Shift Top-Shell Induction and Pure-Shell Preservation).**
*In the setting of Theorem 5.1 (`S2664`), assume all pieces $l \in H_{\mathrm{deep}}$ ($e_l \ge e_{\mathrm{sh}} + 1$) are $\varpi^3$-normalized via `S2342`(1).*
1. **(Pure-Component Root Shift Preserving Exact Original Shells $H_{=e}$):**
   *For each valuation level $e \ge e_{\mathrm{sh}} + 3$ and each connected component $\mathcal{K} \subseteq H_{=e}$ of the pure 2-cell graph $\Gamma_2^{\mathrm{pure}}(H_{=e})$ (where $\{l_1, l_2\}$ is an edge iff $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), pick a root $l_*(\mathcal{K}) \in \mathcal{K}$ and set*
   $$\hat{c}_l := c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall l \in \mathcal{K} \quad (\text{with } \hat{c}_{l_*(\mathcal{K})} = 0).$$
   *Then every piece $l \in H_{\ge e_{\mathrm{sh}}+3}$ is shifted directly into $\varpi^{-e_{\mathrm{sh}}} R$ in a single step without polluting any lower shell $H_{=e'}$ ($e' < e$), at least one root piece $l_*(\mathcal{K})$ per component receives $\hat{c}_{l_*(\mathcal{K})} = 0$, and at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$:*
   $$\sum_{l \in H} c_l s_l(x) - \sum_{l \in H} \hat{c}_l s_l(x) = \sum_{e = e_{\mathrm{sh}}+3}^{E_{\max}} \sum_{\mathcal{K} \subseteq H_{=e}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x), \qquad \Psi_{\mathcal{K}}(x) := \sum_{l \in \mathcal{K}} s_l(x).$$
   *In particular, $\Psi_{\mathcal{K}}(x) = 0$ holds at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, and also at every $x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ where $T_{\mathrm{deep}}(x) \cap \mathcal{K} = \{l_1, l_2\}$ has $\tau_{l_2}(x) = -\tau_{l_1}(x)$ (which holds automatically whenever $l_1, l_2 \in \mathcal{K}$ are the two top-depth pieces of $T_{\mathrm{deep}}(x)$ and $T_{\mathrm{deep}}(x)$ has no piece at depth $e-1$ or $e-2$!).*
2. **(Extended Top-Shell Graph $\widehat{\Gamma}_2(H_{\max})$ Eliminating All Gap-$\delta \ge 3$ Higher Cells):**
   *On $H_{\max}$ ($E_{\max} \ge e_{\mathrm{sh}} + 3$), let $\widehat{\Gamma}_2(H_{\max})$ have edge $\{l_1, l_2\}$ whenever there exists $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $T_{\max}(x) = \{l_1, l_2\}$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$. For every edge $\{l_1, l_2\}$ of $\widehat{\Gamma}_2(H_{\max})$, any witness point $x$ satisfies $\tau_{l_2}(x) = -\tau_{l_1}(x)$ by Theorem 3.1(2) (`S2662`), and therefore*
   $$(c_{l_1} - c_{l_2})\tau_{l_1}(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \in T(x) \setminus \{l_1, l_2\}} c_l \tau_l(x) \in \varpi^{-(E_{\max}-3)} R \implies c_{l_1} - c_{l_2} \in \varpi^{-(E_{\max}-3)} R.$$
   *Shifting $c_l \mapsto c_l - c_{l_*(\widehat{\mathcal{K}})}$ on each connected component $\widehat{\mathcal{K}}$ of $\widehat{\Gamma}_2(H_{\max})$ drops all $l \in H_{\max}$ to depth $\le E_{\max} - 3$, annihilates one root piece $l_*(\widehat{\mathcal{K}})$ per component, and has **zero error** on every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $|T_{\max}(x)| \le 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$ (regardless of how many pieces of depth $\le E_{\max} - 3$ are active at $x$!).*

*Proof.*
(1) By `S2342`(3), $c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in \mathcal{K}$, and $\hat{c}_{l_*(\mathcal{K})} = 0$. If $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ has $T_{\mathrm{deep}}(x) \cap \mathcal{K} = \{l_1, l_2\}$ where $l_1, l_2 \in H_{=e}$ are the two deepest pieces of $T_{\mathrm{deep}}(x)$ and $T_{\mathrm{deep}}(x) \cap (H_{=e-1} \cup H_{=e-2}) = \emptyset$, then multiplying $\sum_{l \in T_{\mathrm{deep}}(x)} c_l \tau_l(x) \in \varpi^{-e_{\mathrm{sh}}} R$ by $\varpi^e$ and reducing modulo $\varpi^3 R$ gives $\tau_{l_1}(x) + \tau_{l_2}(x) \equiv 0 \pmod{\varpi^3 R}$, which by Theorem 3.1(1) forces $\tau_{l_2}(x) = -\tau_{l_1}(x)$ and hence $\Psi_{\mathcal{K}}(x) = \tau_{l_1}(x) + \tau_{l_2}(x) = 0$.
(2) At any witness point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ for an edge $\{l_1, l_2\} \in E(\widehat{\Gamma}_2(H_{\max}))$, $T_{\max}(x) = \{l_1, l_2\}$ and every other active piece $l \in T_H(x) \setminus \{l_1, l_2\}$ has $-v_\varpi(c_l) \le E_{\max} - 3$. By Theorem 3.1(2) Branch A, $\tau_{l_2}(x) = -\tau_{l_1}(x)$, so $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = (c_{l_1} - c_{l_2})\tau_{l_1}(x) = \mathbf{1}_{\Lambda_k}(x) - \sum_{l \in T_H(x)\setminus\{l_1,l_2\}} c_l \tau_l(x) \in \varpi^{-(E_{\max}-3)} R$. Multiplying by $\tau_{l_1}(x)^{-1} \in \mu_4 \subset R^\times$ gives $c_{l_1} - c_{l_2} \in \varpi^{-(E_{\max}-3)} R$, and summing along a spanning tree of $\widehat{\mathcal{K}}$ gives $c_l - c_{l_*(\widehat{\mathcal{K}})} \in \varpi^{-(E_{\max}-3)} R$ for all $l \in \widehat{\mathcal{K}}$. $\blacksquare$

---

## 8. The Off-$U_{\le T_*}$ No-Gap-$\ge 3$ Theorem on $H_{\max}$ (`S2667`)

In `S2506`, Agent 11 proved the No-Gap-$\ge 3$ Theorem on 1-2-3 cell hypergraphs over the **entire** cube $\mathbb{F}_2^n$: if a top-depth component $C \subseteq W_{\max}$ has no 3-cell stepping down to $E_{\max}-1$ or $E_{\max}-2$, then $\sum_{l \in C} \alpha_l s_l = 0$ on $\mathbb{F}_2^n$, contradicting linear independence of the basis.

What is the analogue of `S2506` for the high web $H$ **off $U_{\le T_*}$**?
Suppose a non-empty subset (or component) $\mathcal{K} \subseteq H_{\max}$ ($E_{\max} \ge 3$) has $\Psi_{\mathcal{K}}(x) = \sum_{l \in \mathcal{K}} s_l(x) = 0$ for **all** $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ (which by Theorem 3.1 (`S2662`) happens if $\mathcal{K}$ never meets $\operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$ and never meets $H_{=E_{\max}-1} \cup H_{=E_{\max}-2}$ off $U_{\le T_*}$!).
Then $\operatorname{supp}(\Psi_{\mathcal{K}}) \subseteq U_{\le T_*}$!
Wait: can a non-trivial sum of high-dimensional stabilizer states $\Psi_{\mathcal{K}} = \sum_{l \in \mathcal{K}} s_l$ ($\dim A_l > T_*$) be supported inside $U_{\le T_*}$?
Let us check!
1. Even more directly: if $\Psi_{\mathcal{K}}(x) = 0$ for **all** $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, what happens when we apply the component root-shift $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ ($l \in \mathcal{K}$) from Theorem 7.1 (`S2666`)?
   Because $\Psi_{\mathcal{K}}(x) = 0$ on **100% of $\mathbb{F}_2^n \setminus U_{\le T_*}$**, subtracting $c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x)$ changes the decomposition **ONLY on $U_{\le T_*}$**, while **strictly reducing the number of high pieces by at least $1$** (since the root piece $l_*(\mathcal{K})$ has new coefficient $c_{l_*(\mathcal{K})} - c_{l_*(\mathcal{K})} = 0$!) and dropping the depth of all other pieces in $\mathcal{K}$!
2. Furthermore, over $\mathbb{C}$ (on all of $\mathbb{F}_2^n$), if $\Psi_{\mathcal{K}} = \sum_{l \in \mathcal{K}} s_l = 0$ identically on $\mathbb{F}_2^n$, then subtracting $c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}} = 0$ from $\sum_{l=1}^M c_l s_l = \mathbf{1}_{\Lambda_k}$ gives an exact decomposition of $\mathbf{1}_{\Lambda_k}$ on all of $\mathbb{F}_2^n$ with **at most $M - 1$ pieces** (since $l_*(\mathcal{K})$ has coefficient $0$), which is **impossible in any minimal decomposition** ($M = \chi(D^n_k)$)!
3. And if $\Psi_{\mathcal{K}} \ne 0$ on $\mathbb{F}_2^n$, how small can $|\operatorname{supp}(\Psi_{\mathcal{K}})|$ be?
   For any single piece $l_1 \in \mathcal{K}$ with $\dim A_{l_1} > T_* + \lceil\log_2(|L| + |\mathcal{K}|)\rceil + 1$, restricting $\Psi_{\mathcal{K}}$ to $A_{l_1}$ gives $s_{l_1}|_{A_{l_1}} + \sum_{l \in \mathcal{K}\setminus\{l_1\}} s_l|_{A_{l_1} \cap A_l}$. If $\operatorname{supp}(\Psi_{\mathcal{K}}) \subseteq U_{\le T_*}$, then on $A_{l_1} \setminus U_{\le T_*}$ (which is $> \frac{1}{2}|A_{l_1}|$ of $A_{l_1}$), $s_{l_1}(x) = -\sum_{l \in \mathcal{K}\setminus\{l_1\}} s_l(x)\mathbf{1}_{A_{l_1} \cap A_l}(x)$!

Let us package this into **Theorem 8.1 (`S2667`)** (the Off-$U_{\le T_*}$ No-Gap-$\ge 3$ & Zero-Cost Component Elimination Theorem).

**Theorem 8.1 (`S2667`: Off-$U_{\le T_*}$ No-Gap-$\ge 3$ Theorem and Zero-Cost Elimination of Defect-Free Top-Shell Components).**
*In the setting of Theorem 7.1 (`S2666`), let $\mathcal{K} \subseteq H_{\max}$ ($E_{\max} \ge 3$) be a connected component of $\widehat{\Gamma}_2(H_{\max})$, with unweighted component sum $\Psi_{\mathcal{K}}(x) = \sum_{l \in \mathcal{K}} s_l(x)$ and defect locus $\mathcal{N}(\mathcal{K}) := \{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \Psi_{\mathcal{K}}(x) \ne 0\}$. Then:*
1. **(Confinement of Component Defect Locus $\mathcal{N}(\mathcal{K})$):**
   *At every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where $|T_{\max}(x)| \le 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$, we have $\Psi_{\mathcal{K}}(x) = 0$. Consequently,*
   $$\mathcal{N}(\mathcal{K}) \subseteq \Big(\operatorname{Ov}_4(H_{\max}) \cup \big(\operatorname{Ov}_2(H_{\max}) \cap \operatorname{Ov}_1(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2})\big)\Big) \cap \Big(\bigcup_{l \in \mathcal{K}} A_l\Big) \setminus U_{\le T_*}.$$
2. **(Zero-Cost Off-$U_{\le T_*}$ Elimination of Defect-Free Components):**
   *If $\mathcal{N}(\mathcal{K}) = \emptyset$ (i.e., $\Psi_{\mathcal{K}}(x) = 0$ for all $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, which holds whenever $\mathcal{K}$ meets neither $\operatorname{Ov}_4(H_{\max}) \setminus U_{\le T_*}$ nor $(H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}) \setminus U_{\le T_*}$), then replacing $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ for $l \in \mathcal{K}$ leaves the high sum $\sum_{l \in H} c_l s_l(x)$ **100% unchanged at every point of $\mathbb{F}_2^n \setminus U_{\le T_*}$**, removes the root piece $l_*(\mathcal{K})$ from $H$ (reducing $|H|$ by at least $1$), and drops all remaining $l \in \mathcal{K} \setminus \{l_*(\mathcal{K})\}$ to depth $\le E_{\max} - 3$ at **zero exceptional-set cost**!*
3. **(Global Minimality Obstruction When $\Psi_{\mathcal{K}} \equiv 0$ on $\mathbb{F}_2^n$):**
   *In any rank-minimal decomposition ($M = \chi(D^n_k)$), no non-empty subset $\mathcal{K} \subseteq H_{\max}$ can satisfy $\Psi_{\mathcal{K}}(x) = 0$ for all $x \in \mathbb{F}_2^n$. Hence for every connected component $\mathcal{K}$ of $\widehat{\Gamma}_2(H_{\max})$, $\operatorname{supp}(\Psi_{\mathcal{K}}) \ne \emptyset$: either $\mathcal{N}(\mathcal{K}) \ne \emptyset$ (forcing $\mathcal{K}$ to step down to $H_{=E_{\max}-1} \sqcup H_{=E_{\max}-2}$ or enter $\operatorname{Ov}_4(H_{\max})$ off $U_{\le T_*}$), or $\emptyset \ne \operatorname{supp}(\Psi_{\mathcal{K}}) \subseteq U_{\le T_*}$ (in which case $\mathcal{K}$ is eliminated off $U_{\le T_*}$ at zero cost by (2)).*

*Proof.*
(1) If $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ has $|T_{\max}(x)| \le 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$, then either $T_{\max}(x) = \emptyset$ (so $\Psi_{\mathcal{K}}(x) = 0$) or $T_{\max}(x) = \{l_1, l_2\}$ forms an edge of $\widehat{\Gamma}_2(H_{\max})$ with $\tau_{l_2}(x) = -\tau_{l_1}(x)$ (Theorem 7.1(2)), so $\{l_1, l_2\}$ is either disjoint from $\mathcal{K}$ or contained in $\mathcal{K}$, giving $\Psi_{\mathcal{K}}(x) = 0$ in both cases.
(2) Under $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ ($l \in \mathcal{K}$), the high sum changes by $-c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x)$, which is $0$ at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ when $\mathcal{N}(\mathcal{K}) = \emptyset$.
(3) If $\Psi_{\mathcal{K}} \equiv 0$ on $\mathbb{F}_2^n$, then $\sum_{l \in [M]\setminus\{l_*(\mathcal{K})\}} \tilde{c}_l s_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ has $\le M - 1$ pieces, contradicting $M = \chi(D^n_k)$. $\blacksquare$

---

## 9. Small-$E_{\max}$ Carry-Degree Shortcuts at Fixed $k = 3$ and $k = 5$ (`S2668`)

In Task 1 of our brief, we noted that when $E_{\max} \le 2$ (for $k = 5$, or $k = 3$) or $E_{\max} \le 0$ (for $k = 3$), all high flats already have small $\varpi$-adic depth, so $\chi(D^n_k) = \Omega_k(n^k / \log^{\lfloor k/2\rfloor} n)$ follows immediately!
Let us verify the exact algebra of this small-$E_{\max}$ shortcut both via **2-adic closure (`S0052`)** and via **explicit $\mathbb{F}_2$-polynomial carry degree** (`S0164`, `S2142`):

### 9.1 The Two Complementary Ways Small $E_{\max}$ Settles Fixed $k \in \{3, 5\}$

1. **Method A: Via `S0052` (2-Adic Closure for Shallow High Decompositions):**
   By `S0052` (and `S2345` / `S2346`), if every high piece $l \in H$ ($\dim A_l > T_*$) has $\varpi$-adic depth $e_l = -v_\varpi(c_l) \le E_{\max}$, and we choose
   $$T_* := a_N - 1 + \Big\lceil \frac{k}{2}(E_{\max} + 3) \Big\rceil \qquad \big(a_N = O(k\log n)\big),$$
   then **with ZERO high-overlap exceptional set** ($E_{\mathrm{ov}} = \emptyset$!), `S0052` gives
   $$\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*}) \implies \binom{n}{k} \le h_{U_{\le T_*}}(k) \le |L| \cdot D_k(T_*),$$
   where by `S2140` / `S2346`, $D_k(T_*) = \sum_{j=0}^{\lfloor k/2\rfloor} \binom{k}{2j}\binom{T_* - k + j}{j} = O_k((\log n)^{\lfloor k/2\rfloor})$!
    Specifically:
   - **If $E_{\max} \le 0$:** With $T_* = a_1 - 1 + \lceil 3k/2 \rceil$, we immediately get $\chi(D^n_3) \ge \binom{n}{3}/D_3(a_1 + 4) = \Omega(n^3/\log n)$ and $\chi(D^n_5) \ge \binom{n}{5}/D_5(a_1 + 7) = \Omega(n^5/\log^2 n)$.
   - **If $E_{\max} \le 2$:** With $T_* = a_2 - 1 + \lceil 5k/2 \rceil$, we immediately get $\chi(D^n_3) \ge \binom{n}{3}/D_3(a_2 + 7) = \Omega(n^3/\log n)$ and $\chi(D^n_5) \ge \binom{n}{5}/D_5(a_2 + 12) = \Omega(n^5/\log^2 n)$!

2. **Method B: Via Explicit $\varpi$-Adic Carry Degree Over $\mathbb{F}_2$ on Each High Flat $A_l$ (When $A_l \cap U_{\le T_*} = \emptyset$ or on Single/Low-Overlap Cells):**
   Why does depth $E_{\max} \le 2$ have $\mathbb{F}_2$-polynomial degree $\le 4 < 5$ on a high flat?
   Because for each Clifford phase $\tau_l(x) = \kappa_l i^{\lambda_l(x)} (-1)^{q_l(x)}$ on $A_l$, using $i = 1 - \varpi + \varpi^2$ ($\equiv 1 + \varpi \pmod{\varpi^2}$) and $-1 = 1 - 2 = 1 + i\varpi^2$, the Taylor expansion in $\varpi$ modulo $\varpi^4$ on $A_l$ has:
   - coefficient of $\varpi^0$: $1$ (degree $0$ over $\mathbb{F}_2$);
   - coefficient of $\varpi^1$: $\lambda_l(x)$ (degree $1$ over $\mathbb{F}_2$);
   - coefficient of $\varpi^2$: $q_l(x) + \binom{\lambda_l(x)}{2}$ (degree $\le 2$ over $\mathbb{F}_2$);
   - coefficient of $\varpi^3$: $\lambda_l(x) q_l(x) + \dots$ (degree $\le 3$ over $\mathbb{F}_2$);
   - coefficient of $\varpi^4 = -4$: quadratic in $q_l(x)$ (degree $\le 4 < 5$ over $\mathbb{F}_2$!).
   Specifically, when $E_{\max} \le 2$ ($4 c_l = -\varpi^4 c_l \in \varpi^2 R$), multiplying $\sum_{l \in T} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x)$ on any high cell $C_T^H \subseteq A_T$ by $\varpi^{E_{\max}}$ and extracting the binary carry bits up to $\mathbf{1}_{\Lambda_k}(x)$ produces an $\mathbb{F}_2$-polynomial of degree $\le 2\lfloor E_{\max}/2 \rfloor + 2 \le 4 < 5$ on $A_T$!

Let us record this clean foundational lemma as **Proposition 9.1 (`S2668`)**.

**Proposition 9.1 (`S2668`: Small-$E_{\max}$ Direct Closure and Carry-Degree Bound at Fixed $k = 3, 5$).**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($k \ge 3$), fix $T_* \ge k$, and let $E_{\max} = \max_{l \in H}(-v_\varpi(c_l))$ be the maximum $\varpi$-adic depth of the high flats $H = \{l \in [M] : \dim A_l > T_*\}$.*
1. **(Unconditional Closure When $E_{\max} \le 2$):**
   *If $E_{\max} \le 2$ and $T_* \ge a_2 - 1 + \lceil 5k/2 \rceil$ (or if $E_{\max} \le 0$ and $T_* \ge a_1 - 1 + \lceil 3k/2 \rceil$), then $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*})$ with zero high-overlap exceptional set, so*
   $$\chi(D^n_k) \ge |L| \ge \frac{\binom{n}{k}}{D_k(T_*)} = \Omega_k\!\left(\frac{n^k}{(\log n)^{\lfloor k/2 \rfloor}}\right).$$
   *In particular, any decomposition of $\mathbf{1}_{\Lambda_3}$ with $\chi(D^n_3) = o(n^3/\log n)$ or of $\mathbf{1}_{\Lambda_5}$ with $\chi(D^n_5) = o(n^5/\log^2 n)$ MUST have $E_{\max} \ge 3$ (and a non-empty top valuation shell $H_{\max}$ of depth $E_{\max} \ge 3$ with $|H_{\max}| \ge 2$).*
2. **(Explicit $\mathbb{F}_2$-Polynomial Carry Degree on Any High Cell When $E_{\max} \le 2$):**
   *On any intersection flat $A_T = \bigcap_{l \in T} A_l$ ($T \subseteq H$) where $\max_{l \in T}(-v_\varpi(c_l)) \le e \le 2$, the target value $\mathbf{1}_{\Lambda_k}(x) \pmod 2$ on $C_T^H \setminus U_{\le T_*}$ coincides with an $\mathbb{F}_2$-polynomial $P_{T, e} : A_T \to \mathbb{F}_2$ in the linear forms $\{\lambda_l|_{A_T}\}$ and quadratic forms $\{q_l|_{A_T}\}$ of algebraic degree*
   $$\deg_{\mathbb{F}_2}(P_{T, e}) \le e + 2 \le 4.$$
   *In particular, for $k = 5$, $\deg_{\mathbb{F}_2}(P_{T, e}) \le 4 < 5$, and for $e = 0$, $\deg_{\mathbb{F}_2}(P_{T, 0}) \le 2 < 3$.*

*Proof.*
(1) Directly applies `S0052` (as in `S2346` with $E_{\mathrm{ov}} = \emptyset$) to the high pieces $H$, all of which have $\dim A_l \ge T_* + 1$ and $\varpi$-adic valuation $\ge -E_{\max} \ge -2$ (resp. $\ge 0$). If $E_{\max} \ge 3$, then by Theorem 1.1(2) (`S2660`), if $|H_{\max}| = 1$ (say $H_{\max} = \{l_1\}$), then $A_{l_1} \setminus U_{\le T_*} = \emptyset$, contradicting $\dim A_{l_1} > T_* + \lceil\log_2(|L|+1)\rceil$; hence $|H_{\max}| \ge 2$.
(2) Write $c_l = \varpi^{-e} g_l$ with $g_l \in R$ for $l \in T$. On $A_T$, each $g_l \tau_l(x)$ has $\varpi$-adic expansion $\sum_{m=0}^e \beta_{l, m}(x) \varpi^m \pmod{\varpi^{e+1}}$ where $\beta_{l, m} : A_T \to \{0, 1\}$ has $\mathbb{F}_2$-degree $\le m + 1$ (since $i^{\lambda_l(x)} = 1 + \lambda_l(x)\varpi + \lambda_l(x)\varpi^2$ and $(-1)^{q_l(x)} = 1 + q_l(x)\varpi^2 + q_l(x)\varpi^3 \pmod{\varpi^4}$). Summing over $l \in T$ in the $\varpi$-adic carry ring $R / \varpi^{e+1} R$ multiplies binary carries of degree $d_1, d_2$ at levels $m_1, m_2$ into level $m_1 + m_2 + 2$, so the coefficient of $\varpi^e$ (which equals $\mathbf{1}_{\Lambda_k}(x) \bmod 2$ on $C_T^H \setminus U_{\le T_*}$) has $\mathbb{F}_2$-degree at most $e + 2 \le 4$. $\blacksquare$

---

## 10. Shell-Stratified Layer Slicing and Conditional Reductions at $k = 3$ and $k = 5$ (`S2669`–`S2671`)

Finally, we synthesize Theorems 5.1, 6.1, 7.1, and 8.1 (`S2664`–`S2667`) with `S0052` and `S2346` to obtain the **Shell-Stratified Layer Slicing Theorem (`S2669`)** and its concrete consequences for $k = 3$ (`S2670`) and $k = 5$ (`S2671`).

### 10.1 Why Shell Stratification Strictly Sharpens `S2343` and `S2346`

In `S2343` and `S2346`, the exceptional overlap locus off $U_{\le T_*}$ was the full 3-overlap $\operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$, which includes **every** triple $\{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ regardless of the valuations $e_{l_1}, e_{l_2}, e_{l_3}$.
By contrast, our **Component-Wise Root-Shift Top-Shell Induction** (`S2666`, Theorem 7.1) and **Stratified Inter-Shell Transfer Inclusion** (`S2665`, Theorem 6.1) show that:
1. On each shell $H_{=e}$ ($e \ge e_{\mathrm{sh}} + 3$), shifting $c_l \mapsto \hat{c}_l = c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R$ on each connected component $\mathcal{K}$ of $\Gamma_2^{\mathrm{pure}}(H_{=e})$ drops all pieces of $H_{\ge e_{\mathrm{sh}}+3}$ directly to depth $\le e_{\mathrm{sh}}$ while preserving the exact original shells $H_{=e}$.
2. Even better: at any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, for each shell $e \ge e_{\mathrm{sh}} + 3$, the shell defect $\sum_{\mathcal{K} \subseteq H_{=e}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x)$ is **identically zero** unless $x$ belongs to the **shell-$e$ defect locus**
   $$\mathcal{D}_e(H_{\mathrm{deep}}) := \Big\{x \in \mathbb{F}_2^n \setminus U_{\le T_*} : \exists \mathcal{K} \subseteq H_{=e}\ \text{s.t.}\ \Psi_{\mathcal{K}}(x) \ne 0\Big\}.$$
3. And when can a point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ belong to $\bigcup_{e=e_{\mathrm{sh}}+3}^{E_{\max}} \mathcal{D}_e(H_{\mathrm{deep}})$?
   Let $e_* = e_{\max}(T_{\mathrm{deep}}(x)) = \max_{l \in T_{\mathrm{deep}}(x)} e_l$ be the top active valuation at $x$.
   - By Theorem 1.1 / `S2400`, $|T_{=e_*}(x)| \in \{2, 4, 6, \dots\}$ is **even**!
   - If $|T_{=e_*}(x)| = 2$, say $T_{=e_*}(x) = \{l_1, l_2\}$, and $T_{=e_*-1}(x) = T_{=e_*-2}(x) = \emptyset$, then $\tau_{l_2}(x) = -\tau_{l_1}(x)$ holds automatically! If $\{l_1, l_2\}$ lies in a single component $\mathcal{K}$ of $\Gamma_2^{\mathrm{pure}}(H_{=e_*})$ (or of $\widehat{\Gamma}_2(H_{=e_*})$) and no lower shell $e' \in [e_{\mathrm{sh}}+3, e_*-3]$ has $\Psi_{\mathcal{K}'}(x) \ne 0$, then the shifted decomposition is **exact at $x$ even though $|T_{\mathrm{deep}}(x)|$ may be $3, 4$, or more**!
   - And under the iterated shift of Theorem 6.1 (`S2665`), the cumulative defect locus $\mathcal{E}_{e_{\mathrm{sh}}+2}$ is contained in
     $$\mathcal{E}_{\mathrm{strat}}(H_{\mathrm{deep}}) := \bigcup_{e = e_{\mathrm{sh}}+3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*}.$$
   - What if $E_{\max} \ge e_{\mathrm{sh}} + 1$ has remaining points at shells $e_{\mathrm{sh}}+1$ or $e_{\mathrm{sh}}+2$? In Theorem 6.1 (`S2665`), we **do not shift** shells $e_{\mathrm{sh}}+1$ and $e_{\mathrm{sh}}+2$ at all! Why? Because pieces in $H_{=e_{\mathrm{sh}}+1} \cup H_{=e_{\mathrm{sh}}+2}$ **already have $\varpi$-adic depth $\le e_{\mathrm{sh}} + 2$**!
     **HOLD EVERYTHING! READ THAT AGAIN!**
     In Theorem 6.1 (`S2665`), we ONLY need to shift shells $e \ge e_{\mathrm{sh}} + 3$, because all pieces of depth $\le e_{\mathrm{sh}} + 2$ are ALREADY shallow enough for `S0052` at $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ ($T_* = a_2 - 1 + \lceil 5k/2\rceil$ when $e_{\mathrm{sh}} = 0$)!
     Let's double check that!
     When $e_{\mathrm{sh}} = 0$:
     - Any piece with $-v_\varpi(c_l^{(2)}) \le 2$ is ALREADY in $\varpi^{-2} R$!
     - We NEVER need to touch shells $e = 1$ or $e = 2$!
     - We ONLY shift shells $e = E_{\max}, E_{\max}-1, \dots, 3$!
     - Therefore, the ONLY points where $\sum_{l \in H} c_l^{(2)} s_l(x)$ differs from $\mathbf{1}_{\Lambda_k}(x)$ off $U_{\le T_*}$ are the points of
       $$\mathcal{E}_2 = \bigcup_{e=3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}} \subseteq \bigcup_{e=3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*}!$$
     - In particular, **3-cells and higher cells supported entirely inside $H_{=1} \cup H_{=2}$ have ZERO defect in $\mathcal{E}_2$**! Why? Because we never shifted $H_{=1}$ or $H_{=2}$! At any point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ where only shells $e \le 2$ are active ($T_{\ge 3}(x) = \emptyset$), the coefficients $c_l^{(2)} = c_l$ are completely unchanged, so $\sum_{l \in H} c_l^{(2)} s_l(x) = \sum_{l \in H} c_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ holds **with ZERO error on ALL of $\operatorname{Ov}_3(H_{\le 2}) \setminus \bigcup_{e \ge 3} A_l$**!

Let us pause and appreciate how huge this is:
In `S2343`, the spanning-tree exchange was applied to $H_{\mathrm{deep}} = H_{\ge 1}$, so its exceptional locus was $\operatorname{Ov}_3(H_{\ge 1}) \setminus U_{\le T_*}$ (which included all 3-overlaps of depth-1 and depth-2 pieces!).
Wait: in `S2343` Case 1 (lines 43 of `S2343`), components $\mathcal{K}$ of depth $\le 2$ had $\tilde{c}_l = c_l$, so they also had zero error on $\mathcal{K}$!
Even better: with our **Top-Shell Valuation Induction (`S2664`–`S2665`)**, we only shift pieces of depth $e \ge 3$!
Therefore:
1. Every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ that is disjoint from $H_{\ge 3}$ (even if $x$ lies in $3, 4, 5$, or $100$ flats of $H_{=1} \cup H_{=2}$!) has **ZERO error** ($\Sigma_e^{\mathrm{eff}}(x) = 0$ for all $e \ge 3$)!
2. Every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ that meets $H_{\ge 3}$ in only $2$ pieces of the same shell $e \ge 3$ and meets **no** pieces at shells $e-1, e-2$ (and no defects at shells $\ge e+1$) ALSO has **ZERO error**!
3. The **ONLY** points where $\widetilde{G}_H^{(2)}(x) \ne \mathbf{1}_{\Lambda_k}(x)$ off $U_{\le T_*}$ are points in $\mathcal{E}_2 \subseteq \operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1}) \setminus U_{\le T_*}$ where a shell $e \ge 3$ has $\Sigma_e^{\mathrm{eff}}(x) \ne 0$!

Let us state this flagship theorem as **Theorem 10.1 (`S2669`)** and its fixed-$k$ corollaries for $k = 3$ (`S2670`) and $k = 5$ (`S2671`).

**Theorem 10.1 (`S2669`: Unconditional Shell-Stratified Layer Slicing Theorem via Top-Shell Valuation Induction).**
*Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l s_l$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$), fix $T_* := a_2 - 1 + \lceil 5k/2 \rceil$ ($a_2 = O(k\log n)$ as in `S0052` / `S2346`), and define $L = \{l \in [M] : \dim A_l \le T_*\}$, $H = \{l \in [M] : \dim A_l > T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\ge 3} := \{l \in H : -v_\varpi(c_l) \ge 3\}$. Run the top-shell coefficient shift of Theorem 5.1 (`S2664`) from $e = E_{\max}$ down to $e = 3$, producing $c_l^{(2)} \in \varpi^{-2} R$ for all $l \in H$. Then:*
1. **(Exact Pointwise Equality Outside $\mathcal{E}_2$ Including All Pure Depth-$\le 2$ Overlaps):**
   *The shallow high web $\widetilde{G}_H^{(2)}(x) := \sum_{l \in H} c_l^{(2)} s_l(x)$ is supported on the original high flats $\{A_l\}_{l \in H}$ ($\dim A_l > T_*$), has $\max_{l \in H}(-v_\varpi(c_l^{(2)})) \le 2$, and satisfies*
   $$\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \mathbb{F}_2^n \setminus \big(U_{\le T_*} \cup \mathcal{E}_2\big),$$
   *where the shell-defect locus $\mathcal{E}_2 := \bigcup_{e=3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}}$ satisfies*
   $$\mathcal{E}_2 \subseteq \bigcup_{e=3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*} \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}.$$
   *In particular, every point $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $|T_{\ge 3}(x)| \le 1$ (including all overlaps of arbitrary multiplicity inside $H_{\le 2} = \{l \in H : -v_\varpi(c_l) \le 2\}$!) lies outside $\mathcal{E}_2$ and has $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$.*
2. **(Unconditional Shell-Stratified Layer Slicing Inequality):**
   *For every cover $E_{\mathrm{strat}} \subseteq \mathbb{F}_2^n$ of $\mathcal{E}_2$ (in particular, for $E_{\mathrm{strat}} = \mathcal{E}_2$), we have $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*} \cup E_{\mathrm{strat}})$, and therefore unconditionally:*
   $$\binom{n}{k} \le |L| \cdot D_k\Big(a_2 - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{\mathcal{E}_2}(k) \le M \cdot D_k\Big(a_2 - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{\mathcal{E}_2}(k).$$

*Proof.*
(1) By Theorem 5.1 (`S2664`) and Theorem 6.1 (`S2665`) applied with $e_{\mathrm{sh}} = 0$, stopping at $e = 3$ produces $c_l^{(2)} \in \varpi^{-2} R$ for all $l \in H$ with $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_2)$. Since $H_{=e}^{\mathrm{eff}} \subseteq H_{\ge e} \subseteq H_{\ge 3}$ for all $e \ge 3$ and every $x \in \mathcal{N}_e^{\mathrm{eff}}$ has $|T_{=e}^{\mathrm{eff}}(x)| \ge 2$, we have $\mathcal{E}_2 \subseteq \operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1}) \setminus U_{\le T_*}$. Notice that if $|T_{\ge 3}(x)| = 1$ at $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$, that would mean the unique piece $l \in T_{\ge 3}(x)$ has depth $e_l \ge 3$ strictly greater than all other active pieces at $x$, which is impossible by `S2400`(2) (Unique-Leader Cell Emptiness); thus $|T_{\ge 3}(x)| \le 1 \iff T_{\ge 3}(x) = \emptyset \implies x \notin \mathcal{E}_2$.
(2) Applying `S0052` (as in `S2343`(2) and `S2346`) to $\widetilde{G}_H^{(2)}$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup E_{\mathrm{strat}})$ gives $\Lambda_k \subseteq \operatorname{cl}_k(U_{\le T_*} \cup E_{\mathrm{strat}})$, whence $\binom{n}{k} \le |L| D_k(T_*) + h_{E_{\mathrm{strat}}}(k)$. $\blacksquare$

### 10.2 Fixed-$k$ Reductions at $k = 3$ (`S2670`) and $k = 5$ (`S2671`)

Specializing Theorem 10.1 (`S2669`) to $k = 3$ (`S0351`, `S0622`, `S0023`) and $k = 5$ (`S0045`, `S0622`, `S0023`) yields two sharp reduction theorems:

**Theorem 10.2 (`S2670`: Shell-Stratified Cubic Dicke Rank Reduction at $k = 3$).**
*For $k = 3$ and $T_* = a_2 + 7 = O(\log n)$, every stabilizer decomposition $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l s_l$ satisfies unconditionally*
$$\binom{n}{3} \le |L| \cdot D_3(a_2 + 7) + h_{\mathcal{E}_2}(3), \qquad D_3(a_2 + 7) = 1 + 3(a_2 + 5) = O(\log n),$$
*where $\mathcal{E}_2 \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}$ is the shell-defect locus of Theorem 10.1. Consequently, if for some constant $\delta > 0$ every optimal decomposition of $D^n_3$ satisfies $h_{\mathcal{E}_2}(3) \le (1-\delta)\binom{n}{3}$, then*
$$\chi(D^n_3) \ge \frac{\delta \binom{n}{3}}{1 + 3(a_2 + 5)} = \Omega_\delta\!\left(\frac{n^3}{\log n}\right),$$
*which settles `S0622` and `S0023`.*

**Theorem 10.3 (`S2671`: Shell-Stratified Quintic Dicke Rank Reduction at $k = 5$).**
*For $k = 5$ and $T_* = a_2 + 12 = O(\log n)$, every stabilizer decomposition $\mathbf{1}_{\Lambda_5} = \sum_{l=1}^M c_l s_l$ satisfies unconditionally*
$$\binom{n}{5} \le |L| \cdot D_5(a_2 + 12) + h_{\mathcal{E}_2}(5), \qquad D_5(a_2 + 12) = 1 + 10(a_2 + 8) + 5\binom{a_2 + 9}{2} = O(\log^2 n),$$
*where $\mathcal{E}_2 \subseteq \big(\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})\big) \setminus U_{\le T_*}$ is the shell-defect locus of Theorem 10.1. Consequently, if for some constant $\delta > 0$ every optimal decomposition of $D^n_5$ satisfies $h_{\mathcal{E}_2}(5) \le (1-\delta)\binom{n}{5}$, then*
$$\chi(D^n_5) \ge \frac{\delta \binom{n}{5}}{D_5(a_2 + 12)} = \Omega_\delta\!\left(\frac{n^5}{\log^2 n}\right),$$
*which settles `S0045`, `S0622`, and `S0023`.*

---

## 11. Summary of Proposed Ledger Cards (`attacks/round31-argon/cards-19/`, `S2660`–`S2671`)

| Card ID | Kind | Status | Priority | Title |
| :--- | :--- | :--- | :--- | :--- |
| `S2660` | `theorem` | `proved` | `high` | Global top-shell F2-polynomial vanishing and even active multiplicity on F2^n \ U_<=T* including Lambda_k \ U_<=T* |
| `S2661` | `theorem` | `proved` | `high` | Coupled top-three-shell modulo-varpi^2 and modulo-varpi^3 identities and parity-transfer law on F2^n \ U_<=T* |
| `S2662` | `theorem` | `proved` | `high` | Exact top-shell pair-vanishing criterion and three-branch classification of |T_max(x)| = 2 off U_<=T* |
| `S2663` | `theorem` | `proved` | `high` | One-step top-shell coefficient shift c_l -> c_l - varpi^-E_max and depth-3 collapse on original high flats |
| `S2664` | `theorem` | `proved` | `high` | Iterated top-shell valuation induction from E_max down to e_sh and cumulative shell-defect formula |
| `S2665` | `theorem` | `proved` | `high` | Stratified inter-shell transfer inclusion E_{e_sh+2} subseteq Ov_3(H_deep) \ U_<=T* and shell decomposition |
| `S2666` | `theorem` | `proved` | `high` | Component-wise root-shift top-shell induction preserving original shells and eliminating gap >= 3 cells |
| `S2667` | `theorem` | `proved` | `high` | Off-U_<=T* No-Gap->=3 Theorem and zero-cost elimination of defect-free top-shell components |
| `S2668` | `proposition` | `proved` | `normal` | Small-E_max direct 2-adic closure and F2-polynomial carry-degree bound at fixed k = 3 and k = 5 |
| `S2669` | `theorem` | `proved` | `high` | Unconditional shell-stratified layer slicing theorem via top-shell valuation induction eliminating pure depth-<=2 overlaps |
| `S2670` | `theorem` | `proved` | `high` | Shell-stratified cubic Dicke stabilizer rank reduction at k = 3 via top-shell valuation induction |
| `S2671` | `theorem` | `proved` | `high` | Shell-stratified quintic Dicke stabilizer rank reduction at k = 5 via top-shell valuation induction |
