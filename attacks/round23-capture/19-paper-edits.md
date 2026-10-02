# Route 19: proposed paper edits from route 08, as refereed by 16

**Status:** DONE (2026-09-27). **W PAPER: READY** (Part I). Dicke part (Part II) complete as a proposal (not approved by the user). Nothing in `writeup/` has been edited by this route.

Conventions of this file.
- "OLD (line N)" is quoted verbatim from the current file. Where a paragraph is long, the quoted OLD string is the exact substring to replace (it is unique in the file).
- "NEW" is ready-to-paste LaTeX in the paper's own macros.
- Labels introduced here are new and do not clash with existing labels (checked by reading the files; no grep was available).

---

# PART I. W PAPER (`writeup/wstate/main.tex`)

Macros used below are all defined in the W paper preamble: `\F`, `\C`, `\bone`, `\supp`, `\ip`, `\abs`, `\norm`, `\ket`, `\Span`. The Weyl operator is written `\sigma_q` (W paper convention), $\Pi_{\epsilon Q}=\tfrac12(1+\epsilon Q)$, and (P1)–(P3) are the W paper's `\ref{P1}`–`\ref{P3}`.

**Numbering check.** The new theorem goes into Section 1 after `prop:approx`, so it becomes Theorem 1.7; nothing earlier in Section 1 moves. The new lemmas go into Section 7 (`sec:approx`), so nothing in Sections 1–6 or 8 is renumbered. In particular `prob:approx` stays Problem 8.1 and `prob:dicke` stays Problem 8.2.

## I.1 Edits to existing text

### W1. Abstract, last sentence (line 48)

OLD (substring of line 48):
```latex
Two variants follow from the same induction: a depth-three $\Sigma\Pi\Sigma$ circuit over $\F_2$ computing the indicator of the unit vectors has top fan-in exactly $\lceil n/2\rceil$, and the approximate stabilizer rank of $W_n$ is linear for exponentially small error.
```
NEW:
```latex
Two variants follow from the same induction: a depth-three $\Sigma\Pi\Sigma$ circuit over $\F_2$ computing the indicator of the unit vectors has top fan-in exactly $\lceil n/2\rceil$, and the approximate stabilizer rank of $W_n$ is linear for exponentially small error. Choosing the Pauli after seeing the error, from the stabilizer group of the term being removed, makes the induction stable at constant error, and gives $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3}$ for every $\delta<1$.
```

### W2. Introduction, sentence before `prop:approx` (line 105)

Referee 16, item W-2/3: the doubling is a feature of the worst-case accounting, not of the induction.

OLD (line 105):
```latex
For the approximate rank $\chi_\delta(\psi)=\min\{\chi(\phi):\norm{\psi-\phi}\le\delta\}$ (for unit $\psi$) each step of the induction doubles the relative error, which yields:
```
NEW:
```latex
For the approximate rank $\chi_\delta(\psi)=\min\{\chi(\phi):\norm{\psi-\phi}\le\delta\}$ (for unit $\psi$), running the induction with the error propagated in the worst case, so that each step doubles the relative error, yields:
```

### W3. Introduction, sentence after `prop:approx` (line 111): replace by the new theorem

Referee 16, item W-4: outdated.

OLD (line 111):
```latex
At constant $\delta$ the question is open, and we know of no lower bound that grows with $n$ (Problem~\ref{prob:approx}).
```
NEW:
```latex
The doubling is not intrinsic to the induction. It comes from a projection fixed before the error is examined. The Pauli $Q$ may instead be chosen from the whole stabilizer group of the term to be removed, after seeing the error. Averaged over that group, the projection halves the squared norm of the error, just as it halves that of the target. Moreover the first restriction halves the projected error exactly, for every choice of $Q$. With this accounting, removing a term of support dimension $d$ costs a factor $1+O(2^{-d})$ in the relative error, and the terms of small support dimension are counted directly. The result is linear up to a logarithm at every constant error.

\begin{theorem}\label{thm:approxlin}
Let $n\ge2$ and let $V\subseteq\C^{2^n}$ be spanned by $M$ stabilizer states, with orthogonal projection $P_V$. Then
\[
\norm{P_VW_n}^2\ \le\ \frac{8(\log_2n+3)}3\cdot\frac Mn .
\]
Consequently, for every $\delta\in[0,1)$,
\[
\chi_\delta(W_n)\ \ge\ \frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3} .
\]
\end{theorem}

In terms of the fidelity $F(W_n)=9/(4n)$ of Corollary~\ref{cor:fidelity}, the first inequality reads $\norm{P_VW_n}^2\le\frac{32}{27}(\log_2n+3)\,M\,F(W_n)$. So a span of $M$ stabilizer states captures at most $O(\log n)$ times what $M$ orthogonal stabilizer states of maximal overlap would capture. Whether the logarithm can be removed is Problem~\ref{prob:approx}.
```

### W4. Organisation paragraph (line 114)

OLD (substring of line 114):
```latex
and Proposition~\ref{prop:approx} in Section~\ref{sec:approx}.
```
NEW:
```latex
and Proposition~\ref{prop:approx} and Theorem~\ref{thm:approxlin} in Section~\ref{sec:approx}.
```

### W5. Opening of Section 7 (line 346)

Referee 16, item W-2.

OLD (line 346):
```latex
We now run the induction of Section~\ref{sec:lower} with an error budget. Each projection halves the squared norm of the target while the error is only known not to grow, which is the source of a factor $2$ per step in the relative error.
```
NEW:
```latex
We now run the induction of Section~\ref{sec:lower} with an error budget, in two ways. First, the error is propagated in the worst case: each projection halves the squared norm of the target, and the error is only used not to grow. This costs a factor $2$ per step in the relative error and gives Proposition~\ref{prop:approx}. Second, in Section~\ref{sec:constdelta}, the Pauli is chosen after the error is known. This removes the loss almost entirely and gives Theorem~\ref{thm:approxlin}.
```

### W6. Paragraph after the proof of `prop:approx` (line 362): replace

Referee 16, item W-1: the first sentence is refuted, and so is the last ("$O(\log(1/\delta))$ ceiling"). The fidelity sentence is correct and is kept.

OLD (line 362, whole line):
```latex
The loss of a factor $2$ per step is intrinsic to every one-term-per-projection induction, whatever replaces the restrictions: $\norm{\Pi_{\epsilon Q}g_n}^2=\frac12(n+1)+O(1)$ for every $Q$ with nonzero $X$-part, since $(E_n\cup\{0\})+a$ meets $E_n\cup\{0\}$ in at most two points, and the restriction halves the squared norm again, while the absolute error is only known not to grow. At constant $\delta$ the bound is therefore $O(1)$. The stabilizer fidelity does not help either: a vector of rank $k$ within distance $\delta$ of $W_n$ has a stabilizer overlap bounded below in terms of $k$ alone \cite{KS}, but this is compatible with $F(W_n)=9/(4n)$ as soon as that lower bound drops below about $\delta^2$, which again bounds $k$ only by a constant depending on $\delta$. This $O(\log(1/\delta))$ ceiling is why Proposition~\ref{prop:approx} says nothing at constant $\delta$, and why all other bounds in this paper concern the exact rank (Problem~\ref{prob:approx}).
```
NEW:
```latex
In this proof the target loses a factor $2$ in squared norm at the projection, since $\norm{\Pi_{\epsilon Q}g_n}^2=\frac12(n+1)+O(1)$ for every $Q$ with nonzero $X$-part ($(E_n\cup\{0\})+a$ meets $E_n\cup\{0\}$ in at most two points), and another factor $2$ at the first restriction. The error is only bounded by its norm before the step. At constant $\delta$ this accounting gives $O(1)$. The stabilizer fidelity of the approximant does not help either: a vector of rank $k$ within distance $\delta$ of $W_n$ has a stabilizer overlap bounded below in terms of $k$ alone \cite{KS}. But this is compatible with $F(W_n)=9/(4n)$ as soon as that lower bound drops below about $\delta^2$, which bounds $k$ only by a constant depending on $\delta$. Neither obstruction is intrinsic to the induction, as we now show.

\subsection{Constant error}\label{sec:constdelta}

Two observations remove the loss. The first is deterministic: the projected error is antisymmetric under $Q$, so the first restriction halves it exactly, as it does the target (Lemma~\ref{lem:halving}). The second uses the freedom in choosing $Q$. Lemma~\ref{lem:sep} only needs $Q$ to stabilize the term being removed, and the stabilizer group of that term is a group of $2^n$ commuting Paulis whose average is the rank-one projector onto the term. So the average projection halves the error, and some $Q$ with nonzero $X$-part does at least as well, up to a factor $1+O(2^{-d})$ (Lemma~\ref{lem:isotropic}). Together these make the relative error essentially invariant under one step of the induction.
```
(The body of the new subsection continues in I.2 below; paste I.2 directly after this paragraph, i.e. still before `\section{Discussion}`.)

## I.2 New material: body of `\subsection{Constant error}` (paste after W6)

Source: route 08 §2–§3, with referee 16's fix to Lemma 3.1 (the case $e_p\notin E$) built in. Simplifications relative to 08:
- only the $B=\{0\}$ case of the averaging lemma is needed;
- the odd-weight step is done as multiplication by the odd-weight indicator on the same qubits, with no CNOT;
- dimension monotonicity is folded into the one-step lemma.

```latex
\begin{lemma}[antisymmetric halving]\label{lem:halving}
Let $Q=\sigma_{(a,b)}$ with $a_p=1$, let $\epsilon=\pm1$ and $v\in\C^{2^m}$, and put $w=\Pi_{\epsilon Q}v$. Then $\norm{w|_{x_p=0}}^2=\tfrac12\norm w^2$.
\end{lemma}

\begin{proof}
Since $Q^2=1$ we have $Q\Pi_{\epsilon Q}=\epsilon\Pi_{\epsilon Q}$, so $Qw=\epsilon w$, and by \eqref{eq:weyl} $\abs{w(x)}=\abs{(Qw)(x)}=\abs{w(x+a)}$ for every $x$. Translation by $a$ maps $\{x_p=0\}$ bijectively onto $\{x_p=1\}$, so the two halves of $w$ have equal squared norm.
\end{proof}

\begin{remark}\label{rem:sqrt2}
Lemma~\ref{lem:halving} applies to the error in the proof of Proposition~\ref{prop:approx}. There it shows that \eqref{eq:approxrec} holds with $\sqrt2\eta$ in place of $2\eta$. So the worst-case accounting loses only a factor $\sqrt2$ per step in the relative error. That factor comes from bounding $\norm{\Pi_{\epsilon Q}(g_n-u)}$ by $\norm{g_n-u}$ for a $Q$ fixed in advance, and the next lemma removes it. We keep Proposition~\ref{prop:approx} as stated. It is the only statement here giving $\chi_\delta(W_n)=\chi(W_n)$ exactly, and at $\delta=2^{-cn}$ it is linear without the logarithm of Theorem~\ref{thm:approxlin}.
\end{remark}

\begin{lemma}[choosing the Pauli after the error]\label{lem:isotropic}
Let $s$ be a stabilizer state on $m$ qubits whose support has dimension $d\ge1$, and let $v\in\C^{2^m}$. Then there are $q=(a,b)\in L_s$ with $a\ne0$ and a sign $\epsilon$ such that $\Pi_{\epsilon\sigma_q}s=0$ and
\[
\norm{\Pi_{\epsilon\sigma_q}v}^2\ \le\ \frac{\norm v^2}{2(1-2^{-d})} .
\]
\end{lemma}

\begin{proof}
For $q\in L_s$ let $\epsilon_q$ be the sign with $\sigma_qs=\epsilon_qs$, and let $G=\{\epsilon_q\sigma_q:q\in L_s\}$. A product of two elements of $G$ is a Hermitian Pauli operator fixing $s$, so $G$ is an abelian group of $2^m$ Hermitian Pauli operators not containing $-1$. Hence $P=\abs G^{-1}\sum_{g\in G}g$ is Hermitian with $P^2=P$, and $\mathrm{tr}\,P=1$ because $\mathrm{tr}\,\sigma_q=0$ for $q\ne0$. Since $Ps=s$, $P$ is the orthogonal projection onto $\C s$. For $g\in G$ the operator $\Pi_{-g}=\frac12(1-g)$ is an orthogonal projection that kills $s$, and
\[
\sum_{g\in G}\norm{\Pi_{-g}v}^2=\sum_{g\in G}\ip v{\Pi_{-g}v}=\frac{\abs G}2\big(\norm v^2-\ip v{Pv}\big)\le\frac{2^m}2\norm v^2 .
\]
The elements of $G$ with zero $X$-part are the $\pm Z^b$ fixing $s$. Since $(Z^bs)(x)=(-1)^{b\cdot x}s(x)$, the operator $Z^b$ fixes $s$ up to sign if and only if $b\cdot x$ is constant on $\supp s$. That holds if and only if $b$ is orthogonal to the direction space of $s$, so there are exactly $2^{m-d}$ such elements. Their terms in the sum are nonnegative, so the remaining $2^m(1-2^{-d})$ terms also sum to at most $\frac{2^m}2\norm v^2$, and one of them is at most the average. That is, some $g=\epsilon_q\sigma_q$ with $q=(a,b)$ and $a\ne0$ has $\norm{\Pi_{-g}v}^2\le\norm v^2/(2(1-2^{-d}))$. Take $\epsilon=-\epsilon_q$.
\end{proof}

In the next lemma the target is $\bone_E$ for a set $E$ of unit vectors that need not contain all of them, which is the form in which the induction reproduces it.

\begin{lemma}[one step]\label{lem:onestep}
Let $E$ be a nonempty set of unit vectors of $\F_2^m$, let $u=\sum_{l\le r}c_ls_l$ with stabilizer states $s_l$ whose supports have dimensions $d_l$, and put $v=\bone_E-u$. Suppose $d_j\ge1$. Then there are:
\begin{itemize}[leftmargin=2em]
\item $m'\in\{m-1,m-2\}$;
\item a set $E'$ of unit vectors of $\F_2^{m'}$ with $\abs{E'}\ge\abs E-2$;
\item a vector $u'=\sum_{l\ne j}c_l's_l'$, in which each $s_l'$ is a stabilizer state on $m'$ qubits, or $0$, whose support has dimension at most $d_l$;
\end{itemize}
such that
\[
\norm{\bone_{E'}-u'}^2\ \le\ \frac{\norm v^2}{1-2^{-d_j}} .
\]
\end{lemma}

\begin{proof}
Lemma~\ref{lem:isotropic} applied to $s_j$ and $v$ gives $Q=\sigma_{(a,b)}$ with $a\ne0$, and a sign $\epsilon$, such that $\Pi=\Pi_{\epsilon Q}$ kills $s_j$ and $\norm{\Pi v}^2\le\norm v^2/(2(1-2^{-d_j}))$. Pick $p$ with $a_p=1$. Let $R_p$ be restriction to $\{x_p=0\}$ followed by deletion of the coordinate $p$, and let $\bar a$ be $a$ with coordinate $p$ deleted.

\emph{The target.} We have $\Pi\bone_E=\frac12(\bone_E+\epsilon Q\bone_E)$, and by \eqref{eq:weyl} $Q\bone_E$ is supported on $E+a$ with values of modulus $1$. The point $e_i+a$ has $p$-th coordinate $[i=p]+1$, so it lies in $\{x_p=0\}$ only if $i=p$. Hence, with $E_0=E\setminus\{e_p\}$ regarded as a set of unit vectors of $\F_2^{m-1}$,
\[
R_p\Pi\bone_E=\tfrac12\big(\bone_{E_0}+\epsilon\theta\,[e_p\in E]\,\delta_{\bar a}\big)\qquad\text{for some }\theta\in\{\pm1,\pm i\}.
\]
Now apply a second map $T$:
\begin{itemize}[leftmargin=2em]
\item if $e_p\notin E$, let $T$ be the identity, so $m'=m-1$ and $E'=E_0=E$;
\item if $e_p\in E$ and $\bar a=e_k$, let $T=R_k$; it removes the point $e_k$ whatever its coefficient, so $m'=m-2$ and $E'=E_0\setminus\{e_k\}$;
\item if $e_p\in E$ and $\abs{\bar a}\ge2$, let $T=R_q$ for some $q$ with $\bar a_q=1$; it removes $\bar a$ and at most the point $e_q$ of $E_0$, so $m'=m-2$ and $E'=E_0\setminus\{e_q\}$;
\item if $e_p\in E$ and $\bar a=0$, let $T=\Pi_{-Z^{\bone}}$, the multiplication by the indicator of the odd-weight vectors of $\F_2^{m-1}$; it keeps $E_0$ and removes $\delta_0$, so $m'=m-1$ and $E'=E_0$.
\end{itemize}
In every case $TR_p\Pi\bone_E=\frac12\bone_{E'}$ with $E'$ a set of unit vectors of $\F_2^{m'}$ and $\abs{E'}\ge\abs E-2$. Put $u'=2TR_p\Pi u$.

\emph{The terms.} $\Pi s_j=0$. For $l\ne j$, $TR_p\Pi s_l$ is a stabilizer state or $0$ by \ref{P1} and \ref{P2}. Its support has dimension at most $d_l$, for the following reason. Let $A_l=\supp s_l$. Then $\Pi s_l$ is supported in $A_l\cup(A_l+a)\subseteq A_l+\Span(a)=:A_l''$, an affine subspace of dimension at most $d_l+1$. The coordinate $x_p$ takes both values on $A_l''$, because it differs at $x$ and $x+a$, so $A_l''\cap\{x_p=0\}$ has dimension $\dim A_l''-1\le d_l$. The support of $R_p\Pi s_l$ is an affine subspace of it, and $T$ only intersects further.

\emph{The error.} $\bone_{E'}-u'=2TR_p\Pi v$. The map $T$ is a contraction by \ref{P3}, and $\norm{R_p\Pi v}^2=\frac12\norm{\Pi v}^2$ by Lemma~\ref{lem:halving}. Hence $\norm{\bone_{E'}-u'}^2\le4\cdot\frac12\norm{\Pi v}^2\le\norm v^2/(1-2^{-d_j})$.
\end{proof}

\begin{lemma}[coverage]\label{lem:Wcoverage}
Let $E$ be a set of unit vectors of $\F_2^m$ and let $u=\sum_{l\le r}c_ls_l$ with stabilizer states whose supports all have dimension less than $D$. Then $\norm{\bone_E-u}^2\ge\abs E-rD$.
\end{lemma}

\begin{proof}
$E$ is affinely independent, so an affine subspace of dimension $d$ contains at most $d+1\le D$ points of $E$, as in the proof of Proposition~\ref{prop:FW}. So at most $rD$ points of $E$ lie in the support of some $s_l$. At each of the others $u$ vanishes and $\bone_E-u$ equals $1$.
\end{proof}

\begin{proof}[Proof of Theorem~\ref{thm:approxlin}]
Let $V$ be spanned by stabilizer states $s_1,\dots,s_M$ and put $\kappa=\norm{P_VW_n}^2$. We must show $M\ge3\kappa n/(8(\log_2n+3))$. We may assume $\kappa>0$ and $n\ge8$, since for $n<8$ the claimed bound on $\kappa$ exceeds $1$. Put $u=\sqrt n\,P_VW_n=P_V\bone_{E_n}$, a linear combination of $s_1,\dots,s_M$ with $\norm{\bone_{E_n}-u}^2=n-\norm u^2=n(1-\kappa)$.

Put $K=\lfloor\kappa n/8\rfloor$. If $K=0$ then $3\kappa n/(8(\log_2n+3))<3/(\log_2n+3)<1\le M$. So let $K\ge1$; then $K\ge\kappa n/16$. Put $D=\lceil\log_2(32K/\kappa)\rceil$. Since $2n\le32K/\kappa\le4n$, we have $1\le D\le\log_2n+3$ and $2^{-D}\le\kappa/(32K)\le\frac12$.

Apply Lemma~\ref{lem:onestep} repeatedly, starting from $(E_n,u)$ on $n$ qubits. At each step take for $j$ a term whose support has dimension at least $D$. Stop after $K$ steps, or earlier as soon as no such term is left. Let $i\le K$ be the number of steps and $(E_i,u_i)$ the final pair. Each step removes a term and creates none, so $u_i$ has at most $M-i$ terms, and
\[
\abs{E_i}\ \ge\ n-2i\ \ge\ n-2K\ \ge\ n(1-\kappa/4)\ \ge\ \tfrac34n .
\]
Each step multiplies the squared error by $(1-2^{-d_j})^{-1}\le(1-2^{-D})^{-1}\le e^{2\cdot2^{-D}}$, using $(1-x)^{-1}\le e^{2x}$ for $0\le x\le\frac12$. As $2i\,2^{-D}\le\kappa/16$,
\[
\norm{\bone_{E_i}-u_i}^2\ \le\ n(1-\kappa)\,e^{\kappa/16}\ \le\ \abs{E_i}\,\frac{(1-\kappa)\,e^{\kappa/16}}{1-\kappa/4}\ \le\ \abs{E_i}\,(1-\kappa/2).
\]
The last inequality is trivial at $\kappa=1$. For $0\le\kappa<1$ put $h(\kappa)=\ln(1-\kappa/2)+\ln(1-\kappa/4)-\ln(1-\kappa)-\kappa/16$. Then $h(0)=0$ and $h'(0)=\frac3{16}$. Also $h''(\kappa)\ge(1-\frac14-\frac1{16})(1-\kappa)^{-2}>0$, because $(2-\kappa)^{-2}\le\frac14(1-\kappa)^{-2}$ and $(4-\kappa)^{-2}\le\frac1{16}(1-\kappa)^{-2}$. Hence $h\ge0$.

If $i=K$ then $M\ge K\ge\kappa n/16\ge3\kappa n/(8(\log_2n+3))$, the last step because $\log_2n+3\ge6$. If $i<K$, every term of $u_i$ has support of dimension less than $D$, and Lemma~\ref{lem:Wcoverage} gives $\abs{E_i}-(M-i)D\le\abs{E_i}(1-\kappa/2)$. Hence $M\ge\kappa\abs{E_i}/(2D)\ge3\kappa n/(8(\log_2n+3))$.

For the second statement, let $\phi=\sum_{l\le M}c_ls_l$ with $\norm{W_n-\phi}\le\delta$ and let $V=\Span(s_1,\dots,s_M)$. Then $1-\norm{P_VW_n}^2=\norm{W_n-P_VW_n}^2\le\delta^2$, and the first statement gives $1-\delta^2\le\frac83(\log_2n+3)M/n$.
\end{proof}

\begin{remark}\label{rem:logn}
Four features of the proof are worth recording.
\begin{itemize}[leftmargin=2em]
\item It never inspects how the terms overlap or cancel. The high-dimensional terms can place most of their mass off $E_n$ and cancel one another there. They are removed by the induction at a relative cost of $1+O(2^{-d})$ each, and the low-dimensional remainder is counted by coverage.
\item The logarithm comes only from balancing the two phases. About $\kappa n/8$ steps can be afforded, which forces $D\approx\log_2n$, and coverage then pays a factor $D$. The argument is tight against order $n/\log n$ terms of support dimension about $\log_2n-\log_2\log_2n$. We do not know whether an approximant of $W_n$ of that shape exists.
\item The induction still removes one term per projection at a cost of at most two qubits, so it is linear by design, like Theorem~\ref{thm:main} (Section~\ref{sec:discussion}). What has changed is only the error accounting.
\item Unlike the proof of Theorem~\ref{thm:main}, the choice of $Q$ depends on the coefficients $c_j$, through the error. The count of removed terms does not.
\end{itemize}
\end{remark}
```

## I.3 Edits to the Discussion (Section 8)

### W7. Paragraph "Approximate rank" (line 369)

Referee 16, item W-4: outdated.

OLD (line 369):
```latex
Proposition~\ref{prop:approx} is linear only at exponentially small $\delta$ (Section~\ref{sec:approx}). Exact and approximate rank can differ by an arbitrary factor in general \cite[Lemma~A.5]{MT}, even for product states \cite{LS}, and for $W_n$ at constant $\delta$ we know of no lower bound on $\chi_\delta(W_n)$ that grows with $n$ (Section~\ref{sec:approx}).
```
NEW:
```latex
Proposition~\ref{prop:approx} is linear only at exponentially small $\delta$. Theorem~\ref{thm:approxlin} is linear up to a factor $\log_2n+3$ at every $\delta<1$. Exact and approximate rank can differ by an arbitrary factor in general \cite[Lemma~A.5]{MT}, even for product states \cite{LS}. For $W_n$ at constant error they differ by at most a logarithmic factor. The logarithm enters only at the end of the proof of Theorem~\ref{thm:approxlin}, where the terms of support dimension below $\log_2n+3$ are counted by coverage (Remark~\ref{rem:logn}), and we do not know whether it is real.
```

### W8. Problem `prob:approx` (lines 371–373)

Referee 16, item W-6: answered up to $\log n$; restate.

OLD (line 372):
```latex
Is $\chi_\delta(W_n)=\Omega(n)$ at constant $\delta$, or is there a state of rank $o(n)$ within constant distance of $W_n$?
```
NEW:
```latex
Can the logarithm in Theorem~\ref{thm:approxlin} be removed? That is, is $\chi_\delta(W_n)=\Omega(n)$ at every constant $\delta<1$, or is there a state of rank $o(n)$, necessarily $\Omega(n/\log n)$, within constant distance of $W_n$? The uniform form of the question is whether $\norm{P_VW_n}^2\le CM/n$ for every span $V$ of $M$ stabilizer states, with $C$ an absolute constant.
```

### W9 (optional). "The magic state" paragraph, limitation (line 392)

Not required by the referee. It records that robustness is not what limits the method, which the old text left implicit.

OLD (substring of line 392):
```latex
The limitation of the method is quantitative. The lemma removes one term per projection, so it is linear by design:
```
NEW:
```latex
The limitation of the method is quantitative, and not a matter of robustness: Section~\ref{sec:constdelta} shows that, with the Pauli chosen after seeing the error, the induction is stable at constant error. The lemma removes one term per projection, so it is linear by design:
```

### W10 (optional, user's call). "Use of AI" (line 396)

If the user wants the AI statement to cover the new section, append after the first sentence:
```latex
The constant-error argument of Section~\ref{sec:constdelta} was found and checked in the same way.
```

## I.4 W paper: application order, checks, notes

**Application order (all independent; line numbers are those of the current file).**
1. W1 (abstract).
2. W2 (line 105).
3. W3 (line 111, which becomes the new theorem plus two paragraphs).
4. W4 (line 114).
5. W5 (line 346).
6. W6 (line 362, which becomes a paragraph plus `\subsection{Constant error}` and its first paragraph), with I.2 pasted directly after it.
7. W7 (line 369), W8 (line 372).
8. Optionally W9 and W10.

No preamble change is needed: `enumitem` is already loaded (for `itemize[leftmargin=2em]`), and `\eqref{eq:weyl}`, `\ref{P1}`–`\ref{P3}`, `prop:FW`, `lem:sep`, `thm:main`, `sec:discussion` and `cor:fidelity` all exist.

**Coordinator check list (the proof in I.2 against 08/16).**
- Lemma `lem:halving` is 08 Lemma 2.2, which referee 16 found Correct.
- Lemma `lem:isotropic` is 08 Lemma 2.1(iii) with $B=\{0\}$ (16: Correct). The count $2^{m-d}$ of $Z$-type elements is proved directly, so 08's (ii) is not needed.
- Lemma `lem:onestep` is 08 Lemma 3.1 with the referee's $e_p\notin E$ case written in as the first bullet, and 08 Lemma 2.3 (dimension monotonicity) folded in.
  - The only change of mechanism: 08 restricts to the odd hyperplane and keeps $m-1$ qubits; here that is the projection $\Pi_{-Z^{\bone}}$ on the same $m-1$ qubits, which is the same map.
  - I use the cruder factor $(1-2^{-d})^{-1}$ and not 08's refined $\theta_j$. The theorem only needs the cruder one.
- Lemma `lem:Wcoverage` is 08 Lemma 3.2.
- The theorem's proof is 08 Thm 3.3 line by line, with every step 16 checked. In addition:
  - $h''$ is proved, where 08 only asserts it;
  - $D\ge1$ and $2^{-D}\le\frac12$ are made explicit;
  - the case $i<K$ uses $M-i$ rather than $M$ terms.
- Remark `rem:sqrt2`: 16's side observation, re-derived here. The first restriction in the proof of `prop:approx` halves $\norm{\Pi(g_n-u)}^2$, so the recursion holds with $\sqrt2\eta$.
  - I state this only as a remark and do not change the proposition. Changing it would alter the displayed bound in `prop:approx` (roughly doubling the $\log_2(1/\delta)$ term); **user decision** whether to upgrade it.

**Notes and points of (mild) disagreement with referee 16 on the W paper.**
1. **Items the referee's list did not name, added here:**
   - the Organisation paragraph (W4);
   - the need to say in the Discussion that the logarithm is the only gap (W7);
   - the optional W9, because line 392 "linear by design" now reads as if linearity and robustness were one issue;
   - the new Remark bullet on coefficient dependence. The Discussion (line 366) stresses that Lemma `lem:sep` never looks at the $c_j$, and the new argument does, through the error. Honesty requires saying so.
2. **Superseded or not.** Referee 16 says `prop:approx` is "superseded at constant and polynomial $\delta$". Agreed, but it is *not* superseded at $\delta=2^{-cn}$: there it gives $\min(\lfloor(n-1)/2\rfloor,\approx cn)$, with no logarithm. It is also the only exact-equality statement. The text of W3 and `rem:sqrt2` says this, so that the proposition does not look obsolete.
3. **The $\Omega(\log n/\log\log n)$ remark (08 §1, 16 §D).** I did **not** add a sentence crediting the extent route plus Kalra–Sinha with a growing constant-$\delta$ bound.
   - The W paper never introduces $\Xi(M)$.
   - I could not check within this route that the $\ell_1$ estimate is stated in [KS] in the form needed; only its fidelity corollary, Theorem 2, is cited in the paper.
   - Since W3/W7 delete the sentence "we know of no lower bound that grows with $n$" outright, no retraction is needed.
   - **User decision:** add a footnote only if the KS locus is confirmed.
4. **Referee's wording of W-1.** 16 suggests keeping "At constant $\delta$ the bound is therefore $O(1)$" only for `prop:approx`. W6 keeps it in the form "At constant $\delta$ this accounting gives $O(1)$", which makes the scope explicit.
5. **Cross-paper numbering (FYI for the Dicke part).** The current W paper has only two problems in Section 8 (`prob:approx` = 8.1, `prob:dicke` = 8.2), and `lem:sep` is Lemma 3.5, not 3.4 (Lemma 3.1 `lem:upper`, Remark 3.2, Example 3.3, Lemma 3.4 `lem:reduce`). Yet the Dicke paper cites "\cite[Problem 8.3]{LabibW}", "\cite[Lemma 3.4]{LabibW}" and "\cite[Remark 6.4(ii)]{LabibW}", and none of these match the current W file.
   - These edits change none of these numbers.
   - The mismatch predates this route and is listed again in Part II.

**W PAPER: READY** (Part I is complete and self-contained; the coordinator can apply W1–W8 and I.2 now.)

---

# PART II. DICKE PAPER (`writeup/dicke/main.tex`) — NOT approved yet; proposal only

Dicke paper conventions:
- the Weyl operator is `W_{(a,b)}`, and (P1)–(P2) exist, but there is **no (P3)**, so contraction is said in words;
- the normalised state is written `\widehat{D^n_k}` (as in `prop:cap3231`), and $D^n_k=\bone_{\Lambda_k}$ is unnormalised;
- $\mathrm{cap}_M$ is defined for unit vectors.

New labels:
- `sec:robustlinear`, `lem:polyrigid`, `lem:isokill`, `lem:halving`, `lem:layerstep`;
- `thm:robustlinear`, `thm:mixed`, `cor:mixed`, `rem:adaptive`.

(`lem:halving` is also a label in the W paper, but the two files are compiled separately.)

**Placement.** Insert II.1 as a new subsection of Section `sec:capture`, between the end of `sec:dimrobust` (after line 818, the paragraph ending "…and not about $D^n_2$.") and line 820 (`\subsection{Conjecture H, robustly, on the disjoint class}`).
- This renumbers the theorems of `sec:capture` that come after it. All in-paper references use `\ref`, so nothing breaks.
- **User decision:** if the section numbers are frozen (e.g. already cited), put II.1 at the end of `sec:capture` instead. The text does not depend on the position.

## II.1 New subsection

```latex
\subsection{A robust linear bound at every layer, and a mixed-dimension class}\label{sec:robustlinear}

The bounds above are one-shot. The projection--separation induction of \cite{LabibW} is not, and with the error propagated in the worst case it survives only at $\delta=2^{-\Omega(n)}$ (Section~\ref{sec:robust}). That accounting is pessimistic. The Pauli used to remove a term may be chosen after the error is known, from the whole stabilizer group of that term. Averaged over the group, the projection halves the error as it halves the target. In this subsection we show that the induction is then robust at every constant $\delta$. Run at layer $k$, it gives the first unconditional robust bound for $D^n_k$, $k\ge2$, that is linear in $n$ (Theorem~\ref{thm:robustlinear}). Combined with coverage, it extends Corollary~\ref{cor:boundeddim} from approximants whose terms all have small affine dimension to approximants in which up to a constant fraction of $n$ terms have \emph{arbitrary} dimension (Theorem~\ref{thm:mixed}). For $k=1$ the same argument, with a finer end-game, is carried out in \cite{LabibW}; it gives $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3}$ for every $\delta<1$.

Throughout, $\binom d{\le j}=\sum_{i\le j}\binom di$, and
$$\beta_k(d)\ :=\ \binom d{\le2k}2^{-d}.$$
Since $\binom{d+1}{\le2k}=\binom d{\le2k}+\binom d{\le2k-1}\le2\binom d{\le2k}$, $\beta_k$ is non-increasing. Moreover $\binom d{\le j}\le(d+1)^j$ (list the elements of a set of size at most $j$, padded by a symbol $\ast$), so $\beta_k(d)\le(d+1)^{2k}2^{-d}$. We write $\Lambda_k^{(m)}$ for the weight-$k$ layer of $\F_2^m$ when the number of qubits matters.

\begin{lemma}[polynomial rigidity]\label{lem:polyrigid}
Let $A\subseteq\F_2^m$ be an affine subspace of dimension $d$. Then $A$ contains at most $\binom d{\le j}$ points of weight at most $j$. In particular $\abs{A\cap\Lambda_k}\le\binom d{\le k}$.
\end{lemma}

\begin{proof}
Put a basis of the direction space of $A$ in reduced echelon form, with pivot set $S$, $\abs S=d$. The coordinate projection $\pi_S\colon\F_2^m\to\F_2^S$ is injective on the direction space, hence on $A$, and it does not increase weight. So it maps the points of $A$ of weight at most $j$ injectively into the $\binom d{\le j}$ points of $\F_2^S$ of weight at most $j$.
\end{proof}

This is much stronger than \eqref{eq:rigid} for large $d$ (polynomial instead of $2^{d/2}$). It does not replace \eqref{eq:rigid} for small $d$, where the latter is sharp.

\begin{lemma}[choosing the Pauli after the error]\label{lem:isokill}
Let $s$ be a stabilizer state on $m$ qubits with support of dimension $d$ and direction space $V$. Let $B\subseteq V$ with $0\in B$ and $\abs B<2^d$, and let $v\in\C^{2^m}$. Then there are $q=(a,b)\in L_s$ with $a\notin B$ and a sign $\epsilon$ such that $\Pi_{\epsilon W_q}s=0$ and
$$\norm{\Pi_{\epsilon W_q}v}^2\ \le\ \frac{\norm v^2}{2\,(1-\abs B2^{-d})} .$$
\end{lemma}

\begin{proof}
For $q\in L_s$ let $\epsilon_q$ be the sign with $W_qs=\epsilon_qs$, and let $\mathcal G=\{\epsilon_qW_q:q\in L_s\}$. This is an abelian group of $2^m$ Hermitian Pauli operators fixing $s$ and not containing $-1$. So $P=\abs{\mathcal G}^{-1}\sum_{g\in\mathcal G}g$ is an orthogonal projection of trace $1$, since $\mathrm{tr}\,W_q=0$ for $q\ne0$, and $Ps=s$; hence $P$ is the projection onto $\C s$. Each $\Pi_{-g}=\tfrac12(1-g)$, $g\in\mathcal G$, is an orthogonal projection killing $s$, and
$$\sum_{g\in\mathcal G}\norm{\Pi_{-g}v}^2=\sum_{g\in\mathcal G}\ip v{\Pi_{-g}v}=\frac{2^m}2\big(\norm v^2-\ip v{Pv}\big)\le\frac{2^m}2\norm v^2 .$$
The map $g\mapsto a_g$ sending $g$ to its $X$-part is a homomorphism $\mathcal G\to\F_2^m$. Its kernel consists of the $\pm Z^b$ fixing $s$. Since $(Z^bs)(x)=(-1)^{b\cdot x}s(x)$, these are the $Z^b$ with $b\perp V$, one sign each, $2^{m-d}$ in all. So every fibre has $0$ or $2^{m-d}$ elements, and at most $\abs B2^{m-d}$ elements have $a_g\in B$. Their terms are nonnegative, so the remaining $2^m(1-\abs B2^{-d})$ terms also sum to at most $\frac{2^m}2\norm v^2$, and one of them is at most the average. Write it as $g=\epsilon_qW_q$ and take $\epsilon=-\epsilon_q$. Then $a\notin B$, and in particular $a\ne0$.
\end{proof}

\begin{lemma}[antisymmetric halving]\label{lem:halving}
Let $Q=W_{(a,b)}$ with $a_p=1$, $\epsilon=\pm1$, $v\in\C^{2^m}$ and $w=\Pi_{\epsilon Q}v$. Then $\norm{w|_{x_p=0}}^2=\frac12\norm w^2$.
\end{lemma}

\begin{proof}
$Qw=\epsilon w$ since $Q^2=1$, so $\abs{w(x)}=\abs{w(x+a)}$ for all $x$. Translation by $a$ exchanges $\{x_p=0\}$ and $\{x_p=1\}$.
\end{proof}

Lemma~\ref{lem:halving} is deterministic. For the composite $R_p\Pi_{\epsilon Q}$ of the projection with the restriction to $\{x_p=0\}$ it says $(R_p\Pi_{\epsilon Q})^\dagger(R_p\Pi_{\epsilon Q})=\frac12\Pi_{\epsilon Q}$. Lemma~\ref{lem:isokill} is where the choice after seeing the error enters.
```

(II.1 continued; paste directly after the block above.)

```latex
\begin{lemma}[one step at layer $k$]\label{lem:layerstep}
Let $u=\sum_{l\le r}c_ls_l$ with stabilizer states $s_l$ on $m$ qubits whose supports have dimensions $d_l$, and put $v=\bone_{\Lambda_k^{(m)}}-u$. Suppose $\beta_k(d_j)<1$. Then there is a vector $u'=\sum_{l\ne j}c_l's_l'$ on $m-k-1$ qubits, in which each $s'_l$ is a stabilizer state or $0$ with support of dimension at most $d_l$, such that
$$\norm{\bone_{\Lambda_k^{(m-k-1)}}-u'}^2\ \le\ \frac{\norm v^2}{1-\beta_k(d_j)} .$$
\end{lemma}

\begin{proof}
Let $V_j$ be the direction space of $s_j$ and $B=\{a\in V_j:\abs a\le2k\}$. By Lemma~\ref{lem:polyrigid} with $A=V_j$, $\abs B\le\binom{d_j}{\le2k}$, so $\abs B2^{-d_j}\le\beta_k(d_j)<1$. Lemma~\ref{lem:isokill} gives $Q=W_{(a,b)}$ with $\abs a\ge2k+1$ and a sign $\epsilon$ such that $\Pi=\Pi_{\epsilon Q}$ kills $s_j$ and $\norm{\Pi v}^2\le\norm v^2/(2(1-\beta_k(d_j)))$. Choose distinct $p_1,\dots,p_{k+1}$ with $a_{p_i}=1$. Let $R$ be the restriction to $\{x_{p_1}=\dots=x_{p_{k+1}}=0\}$ followed by deletion of these coordinates.

\emph{The target.} $\Pi\bone_{\Lambda_k}=\frac12(\bone_{\Lambda_k}+\epsilon Q\bone_{\Lambda_k})$, and $Q\bone_{\Lambda_k}$ is supported on $\Lambda_k+a$. A point $y+a$ with $y\in\Lambda_k$ survives $R$ only if $y_{p_i}=1$ for all $i\le k+1$, which is impossible since $\abs y=k$. And $R\bone_{\Lambda_k^{(m)}}=\bone_{\Lambda_k^{(m-k-1)}}$. So $R\Pi\bone_{\Lambda_k^{(m)}}=\frac12\bone_{\Lambda_k^{(m-k-1)}}$ exactly. Put $u'=2R\Pi u$.

\emph{The terms.} $\Pi s_j=0$, and for $l\ne j$, $R\Pi s_l$ is a stabilizer state or $0$ by \ref{P1}--\ref{P2}. $\Pi s_l$ is supported in $A_l+\Span(a)$, where $A_l=\supp s_l$; this is an affine subspace of dimension at most $d_l+1$ on which $x_{p_1}$ takes both values. So its intersection with $\{x_{p_1}=0\}$ has dimension at most $d_l$, and the further restrictions only intersect further.

\emph{The error.} $\bone_{\Lambda_k^{(m-k-1)}}-u'=2R\Pi v$. The first restriction halves $\norm{\Pi v}^2$ exactly by Lemma~\ref{lem:halving}, and the other $k$ are contractions. Hence the squared norm is at most $4\cdot\frac12\norm{\Pi v}^2\le\norm v^2/(1-\beta_k(d_j))$.
\end{proof}

\begin{theorem}[robust linear bound]\label{thm:robustlinear}
Fix $k\ge2$. For $n\ge1$ let $D_k(n)$ be the least $d$ with $\beta_k(d)\le k(k+1)/(4n)$; then $D_k(n)=\log_2n+O(k\log\log n)$. Let $n_0(k)$ be least such that every $n\ge n_0(k)$ satisfies $n\ge16k$ and $\binom{\lceil n/2\rceil}k\ge n\binom{D_k(n)}{\le k}$. Then for $n\ge n_0(k)$ and every $M$,
$$\mathrm{cap}_M\big(\widehat{D^n_k}\big)\ \le\ \frac{16k(k+1)\,M}n\ \le\ \frac{32k^2M}n,\qquad\text{hence}\qquad \chi_\delta(D^n_k)\ \ge\ \frac{(1-\delta^2)\,n}{32k^2}\quad\text{for every }\delta<1 .$$
\end{theorem}

\begin{proof}
Let $V$ be spanned by $M$ stabilizer states and $\kappa=\norm{P_V\widehat{D^n_k}}^2$. We show $M\ge\kappa n/(16k(k+1))$. Put $K=\lfloor\kappa n/(8k(k+1))\rfloor$; if $K=0$ there is nothing to prove, so let $K\ge1$, whence $K\ge\kappa n/(16k(k+1))$. Let $D$ be least with $K\beta_k(D)\le\kappa/32$. Since $\kappa/(32K)\ge k(k+1)/(4n)$, we have $D\le D_k(n)$. Put $u=P_V\bone_{\Lambda_k}$, so that $\norm{\bone_{\Lambda_k}-u}^2=\binom nk(1-\kappa)$.

Apply Lemma~\ref{lem:layerstep} repeatedly, each time to a term whose support has dimension at least $D$; such a term has $\beta_k(d_j)\le\beta_k(D)\le\frac1{32}$. Stop after $K$ steps, or earlier when no such term is left. Let $i\le K$ be the number of steps, $n_i=n-(k+1)i$, and $v_i$ the final error.
\begin{itemize}[leftmargin=2em]
\item \emph{Terms.} The final approximant has at most $M-i$ terms.
\item \emph{Qubits.} $n-n_i\le(k+1)K\le\kappa n/(8k)$, so $n_i\ge n(1-\frac1{8k})\ge\lceil n/2\rceil$ (it is an integer).
\item \emph{Target shrink.} Since $(n-t)/(n_i-t)$ increases with $t$, and $n_i-k+1\ge\frac78n$ for $n\ge16k$ and $k\ge2$,
$$\frac{\binom nk}{\binom{n_i}k}\ \le\ \Big(1+\frac{n-n_i}{n_i-k+1}\Big)^k\ \le\ e^{\kappa/7}\ \le\ (1-\kappa/4)^{-1}.$$
\item \emph{Kill factors.} Using $(1-x)^{-1}\le e^{2x}$ for $x\le\frac12$, the kill factors multiply to at most $e^{2K\beta_k(D)}\le e^{\kappa/16}$.
\end{itemize}
Hence
$$\norm{v_i}^2\ \le\ \binom{n_i}k\frac{(1-\kappa)e^{\kappa/16}}{1-\kappa/4}\ \le\ \binom{n_i}k\Big(1-\frac\kappa2\Big).$$
The last step holds because $h(\kappa)=\ln(1-\frac\kappa2)+\ln(1-\frac\kappa4)-\ln(1-\kappa)-\frac\kappa{16}$ has $h(0)=0$, $h'(0)=\frac3{16}$ and $h''\ge(1-\frac14-\frac1{16})(1-\kappa)^{-2}>0$ on $[0,1)$.

If $i=K$ then $M\ge K\ge\kappa n/(16k(k+1))$. If $i<K$, every remaining term has support of dimension at most $D-1<D_k(n)$. By Lemma~\ref{lem:polyrigid} each covers at most $\binom{D_k(n)}{\le k}$ points of $\Lambda_k^{(n_i)}$, and every uncovered point costs $1$, as in Lemma~\ref{lem:coverage}. So
$$M\ \ge\ \frac{(\kappa/2)\binom{n_i}k}{\binom{D_k(n)}{\le k}}\ \ge\ \frac{\kappa n}2\ \ge\ \frac{\kappa n}{16k(k+1)}$$
by the definition of $n_0(k)$. The bound on $D_k(n)$ follows from $\beta_k(d)\le(d+1)^{2k}2^{-d}$, and it shows that $n_0(k)$ is finite for $k\ge2$, since then $\binom{\lceil n/2\rceil}k/n$ grows like $n^{k-1}$. The bound on $\chi_\delta$ is Theorem~\ref{thm:capture}.
\end{proof}

At $k=1$ the end-game gives only $n/D$, which is where the logarithm in the bound of \cite{LabibW} for $W_n$ comes from; for $k\ge2$ the kill phase is always the binding case. The constant $32k^2$ is not optimised. Theorem~\ref{thm:robustlinear} is linear, and by Theorems~\ref{thm:alpha} and~\ref{thm:etastar} no mechanism of this kind can do better, at any $\delta$ including $\delta=0$. Through Corollary~\ref{cor:transferDicke} it returns only a linear bound for the magic state. Its interest is that it holds for \emph{every} approximant at constant $\delta$, and that the same induction proves the following super-linear statement on a class strictly larger than that of Corollary~\ref{cor:boundeddim}.

\begin{theorem}[mixed-dimension class]\label{thm:mixed}
Let $k\ge1$, $\delta\in[0,1)$, $\eta\in(0,1)$ and $D\ge1$ with $\beta_k(D)<1$. Let $\sum_{l\le M}c_ls_l$ be a $\delta$-approximant of $\widehat{D^n_k}$ in which at most $H=\lfloor\eta n/(k+1)\rfloor$ terms have support of dimension at least $D$, the others being arbitrary in number. Put $n'=n-(k+1)H\ge(1-\eta)n$ and
$$\lambda=\frac{\binom nk}{\binom{n'}k}\big(1-\beta_k(D)\big)^{-H}.$$
If $\delta^2\lambda<1$ then
$$M\ \ge\ (1-\delta^2\lambda)\,\binom{n'}k\Big/\binom{D-1}{\le k}.$$
If $k$ and $\eta$ are fixed and $D\ge(2k+2)\log_2n$, then $\lambda\le(1-\eta)^{-k}(1+o(1))$.
\end{theorem}

\begin{proof}
Rescale to $u=\binom nk^{1/2}\sum_lc_ls_l$, so $\norm{\bone_{\Lambda_k}-u}^2\le\delta^2\binom nk$. Apply Lemma~\ref{lem:layerstep} to terms of support dimension at least $D$ (each has $\beta_k(d_j)\le\beta_k(D)<1$) until none is left. Each step removes such a term, and dimensions never increase, so there are $i\le H$ steps. At the end the target is $\bone_{\Lambda_k^{(n_i)}}$ with $n_i\ge n'$, the approximant has at most $M-i$ terms, all of dimension at most $D-1$, and the squared error is at most $\delta^2\binom nk(1-\beta_k(D))^{-i}\le\delta^2\lambda\binom{n_i}k$. By Lemma~\ref{lem:polyrigid} and the coverage count of Lemma~\ref{lem:coverage}, $(M-i)\binom{D-1}{\le k}\ge(1-\delta^2\lambda)\binom{n_i}k$, and $\binom{n_i}k\ge\binom{n'}k$.

For the last claim, $\binom nk/\binom{n'}k\to(1-\eta)^{-k}$ at worst, and $H\beta_k(D)\le n(D_0+1)^{2k}2^{-D_0}=o(1)$ with $D_0=\lceil(2k+2)\log_2n\rceil$, since $\beta_k$ is non-increasing.
\end{proof}

\begin{corollary}\label{cor:mixed}
Fix $k\ge3$, $\epsilon\in(0,1-2/k)$, $\delta<1$ and $\eta\in(0,1)$ with $\delta^2(1-\eta)^{-k}<1$. Every $\delta$-approximant of $\widehat{D^n_k}$ in which at most $\eta n/(k+1)$ terms have support dimension at least $n^{1-2/k-\epsilon}$ has $\Omega_{k,\delta,\eta,\epsilon}(n^{2+k\epsilon})$ terms. In particular $n^{2+3\epsilon}$ at $k=3$ (dimension threshold $n^{1/3-\epsilon}$), and $n^{2+5\epsilon}$ at $k=5$ (threshold $n^{3/5-\epsilon}$).
\end{corollary}

\begin{proof}
Theorem~\ref{thm:mixed} with $D=\lceil n^{1-2/k-\epsilon}\rceil\ge(2k+2)\log_2n$ for large $n$, and $\binom{D-1}{\le k}\le D^k$.
\end{proof}

When no term has dimension at least $D$, no step is taken and Theorem~\ref{thm:mixed} is dimension--coverage with the polynomial rigidity of Lemma~\ref{lem:polyrigid} in place of \eqref{eq:rigid}. It adds that $\Omega(n)$ further terms of \emph{any} dimension, phase and overlap pattern cannot help. This sharpens Corollary~\ref{cor:subquadratic}. At $k=3$, a $\delta$-approximant with $O(n^{2+\epsilon'})$ terms, $\epsilon'<3\epsilon$, must contain more than $\eta n/4$ terms of affine dimension at least $n^{1/3-\epsilon}$, for every $\eta$ with $\delta^2(1-\eta)^{-3}<1$: not one large term, but a linear number of them. Like Corollary~\ref{cor:boundeddim}, this is a statement about a class of approximants, and it does not feed Corollary~\ref{cor:transferDicke}, which quantifies over all of them.
```

## II.2 Edits to existing text of the Dicke paper

### D1. Abstract (line 81), four substrings

(a) Referee 16 item 12, and the one-shot/induction dichotomy.

OLD:
```latex
Both give $\chi_\delta(D^n_k)=\Omega_k(n^k)$ at constant $\delta$ on their class, and both are one-shot, hence free of the error amplification that confines every inductive mechanism.
```
NEW:
```latex
Both give $\chi_\delta(D^n_k)=\Omega_k(n^k)$ at constant $\delta$ on their class, and both are one-shot. Being one-shot is not necessary for robustness, however. If each Pauli projection is chosen after seeing the error, from the stabilizer group of the term it removes, the relative error stays essentially constant. This gives the first unconditional robust linear bound, $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$ for every $\delta<1$, $k\ge2$ and $n\ge n_0(k)$. The same induction extends the bounded-dimension class to approximants with up to a small constant times $n$ terms of arbitrary dimension, giving $\Omega(n^{2+k\epsilon})$ when all other terms have affine dimension at most $n^{1-2/k-\epsilon}$.
```

(b) OLD:
```latex
In the approximate category a second exponent appears, the norm exponent $\beta$, which fixes the window $\delta\le\delta_0n^{-\beta}$ in which such a bound survives;
```
NEW:
```latex
In the approximate category a second exponent appears, the norm exponent $\beta$, which fixes the window $\delta\le\delta_0n^{-\beta}$ in which such a bound survives when the error is propagated in the worst case, by maps fixed in advance;
```

(c) OLD:
```latex
--- so a robust mechanism must be, up to $O(1)$ generators, a Clifford image of an affine restriction.
```
NEW:
```latex
--- so a mechanism whose robustness rests on that worst-case accounting must be, up to $O(1)$ generators, a Clifford image of an affine restriction. The accounting is not the last word: the projection--separation induction has $\beta=\Theta(n)$ and is nevertheless robust at constant $\delta$ when its projections are chosen adaptively. What does confine it, at every $\delta$ including $0$, is the linear cap of the description-length barrier.
```

(d) OLD:
```latex
--- constant error is not needed, and is in fact unattainable ---
```
NEW:
```latex
--- constant error is not needed ---
```

### D2. Introduction, paragraph 3 (line 140)

OLD:
```latex
Neither bound contains the other --- the second needs no flatness and tolerates one overlap per term, the first has the sharp constant --- and both are one-shot, so unlike every mechanism of Section~\ref{sec:barriers} they survive at constant $\delta$.
```
NEW:
```latex
Neither bound contains the other --- the second needs no flatness and tolerates one overlap per term, the first has the sharp constant --- and both are one-shot. Section~\ref{sec:robustlinear} shows that one-shot is not necessary for robustness. The projection--separation induction of \cite{LabibW} survives at every constant $\delta$ once each Pauli is drawn from the stabilizer group of the term it removes, after the error is known. That group averages to the rank-one projector onto the term, so on average the error halves with the target. The first restriction halves it exactly. Run at layer $k$, this gives the unconditional $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$ for $n\ge n_0(k)$ and every $\delta<1$, linear and hence, by Section~\ref{sec:barriers}, the most such a mechanism can give. It also gives a super-quadratic bound, $\Omega(n^{2+k\epsilon})$ at $k=3,5$, for approximants in which at most $\eta n/(k+1)$ terms have affine dimension above $n^{1-2/k-\epsilon}$, the rest arbitrary. So a sub-$n^{2+\epsilon}$ approximant of $D^n_3$ must contain a \emph{linear number} of terms of dimension about $n^{1/3}$, not merely one.
```

### D3. Introduction, paragraph 5 (line 150), three substrings

(a) OLD:
```latex
Section~\ref{sec:robust} adds the second exponent, the norm exponent $\beta$, which decides the window $\delta\le\delta_0n^{-\beta}$ in which a bound of this shape survives an approximation;
```
NEW:
```latex
Section~\ref{sec:robust} adds the second exponent, the norm exponent $\beta$, which decides the window $\delta\le\delta_0n^{-\beta}$ in which a bound of this shape survives an approximation when the error is propagated in the worst case;
```

(b) OLD:
```latex
so that $\beta=O(1)$ forces a Clifford image of an affine restriction up to $O(1)$ generators.
```
NEW:
```latex
so that $\beta=O(1)$ forces a Clifford image of an affine restriction up to $O(1)$ generators. Adaptively chosen maps escape this accounting: Section~\ref{sec:robustlinear} obtains robust linear bounds from steps with $\beta=\Theta(n)$ (Remark~\ref{rem:adaptive}). The linear cap is unaffected.
```

(c) Referee 16 did not list this sentence. It is outdated by II.1, and was already inexact, since `cor:cluster` and `thm:dimcoverage` are also robust.

OLD:
```latex
The only $\delta$-robust bound we prove, Theorem~\ref{thm:disjointrobust}, is restricted to approximants with pairwise disjoint supports, so the hypothesis is not yet available unconditionally; supplying it is Problem~\ref{prob:approx}.
```
NEW:
```latex
The unconditional $\delta$-robust bound we prove, Theorem~\ref{thm:robustlinear}, is linear, and through the transfer a linear bound on $D^n_k$ returns only a linear bound on $\ket T^{\otimes m}$. The super-linear robust bounds (Theorem~\ref{thm:disjointrobust}, Corollary~\ref{cor:cluster}, Theorem~\ref{thm:dimcoverage}, Theorem~\ref{thm:mixed}) carry hypotheses on the approximant. So the hypothesis of the transfer is not yet available unconditionally; supplying it is Problem~\ref{prob:approx}.
```

### D4. Opening of Section `sec:capture` (lines 712–713; not in referee's list, same reason as D3(c))

OLD (spans the line break between 712 and 713):
```latex
That last statement is the only $\delta$-robust
lower bound in this paper, and the hypothesis is a real restriction; we say so plainly.
```
NEW:
```latex
It also proves, with no hypothesis, a robust bound linear in $n$ at every layer, and a super-quadratic bound on a class that allows $\Omega(n)$ terms of arbitrary dimension (Section~\ref{sec:robustlinear}). Every super-linear robust statement here carries a hypothesis on the approximant, and that is a real restriction; we say so plainly.
```

### D5. After `cor:disjointdicke` (line 845; not in referee's list)

OLD:
```latex
This is Conjecture~\ref{conj:H} on the layer-$k$ family, at \emph{constant} $\delta$, with the sharp constant, and it is the only $\delta$-robust lower bound we can prove.
```
NEW:
```latex
This is Conjecture~\ref{conj:H} on the layer-$k$ family, at \emph{constant} $\delta$, with the sharp constant.
```
(Side note: line 845 ends "So the residual content of Conjecture~\ref{conj:H} on flat targets is precisely:" and is followed directly by a `\subsection` heading, so the colon dangles. This is pre-existing; the user may want to finish or cut that sentence.)

### D6. Before `thm:master` (line 849; softening)

OLD:
```latex
Like Theorem~\ref{thm:disjointrobust}, and unlike everything in Section~\ref{sec:barriers}, it is one-shot: there is no induction, hence no error amplification, hence no $\delta$-window.
```
NEW:
```latex
Like Theorem~\ref{thm:disjointrobust}, and unlike everything in Section~\ref{sec:barriers}, it is one-shot: there is no induction and so no error to propagate.
```

### D7 (optional). After `prop:pathbasis` (line 923)

OLD:
```latex
since such a scheme re-acquires a norm exponent in the sense of Section~\ref{sec:robust};
```
NEW:
```latex
since under worst-case error propagation such a scheme re-acquires a norm exponent in the sense of Section~\ref{sec:robust}, and robustness has to be earned again, for instance by choosing the projections after seeing the error as in Section~\ref{sec:robustlinear};
```

### D8. Opening of `sec:robust` (line 1619; referee: soften)

OLD:
```latex
Everything proved in this paper and in \cite{LabibW} bounds the \emph{exact} rank. That is not a stylistic choice, and Section~\ref{sec:transfer} will show that it is the one thing standing between the Dicke family and the magic-state record. This subsection says exactly how much an Efficiency-Principle mechanism costs in the approximate category, and exactly which primitives are affordable.
```
NEW:
```latex
Outside Section~\ref{sec:capture}, everything proved in this paper bounds the \emph{exact} rank. The only unconditional robust bounds we have, here (Theorem~\ref{thm:robustlinear}) and in \cite{LabibW}, are linear. Section~\ref{sec:transfer} will show that a super-linear robust bound is the one thing standing between the Dicke family and the magic-state record. This subsection says how much an Efficiency-Principle mechanism costs in the approximate category when the error is propagated in the worst case, and which primitives are affordable in that accounting. Remark~\ref{rem:adaptive} explains why this accounting is not the last word.
```

### D9. `thm:robusteff` (line 1628; referee item 1)

OLD:
```latex
the error amplification is exactly $A_N=\prod_j\nu_j^{-1}$, which depends only on the composite,
```
NEW:
```latex
the error amplification is at most $A_N=\prod_j\nu_j^{-1}$ --- the worst case over errors, for maps fixed in advance --- which depends only on the composite,
```

### D10. After `eq:window` (line 1641; referee item 2)

OLD:
```latex
and at larger $\delta$ the induction must stop after $\ln(\delta_0/\delta)/\ln(1/\nu)$ steps.
```
NEW:
```latex
and at larger $\delta$ this worst-case accounting stops after $\ln(\delta_0/\delta)/\ln(1/\nu)$ steps. Maps chosen after seeing the error are not bound by it (Remark~\ref{rem:adaptive}).
```

### D11. `thm:nu1`, italic conclusion (line 1644; referee item 3)

The $\nu$ formula and "$\nu=1$ forces loss $0$" are correct and kept.

OLD:
```latex
So every mechanism with $\eta>0$ has $\nu<1$ and $\beta>0$: \emph{no mechanism of this class proves a bound at constant $\delta$ that grows with $n$.}
```
NEW:
```latex
So every mechanism with $\eta>0$ has $\nu<1$ and $\beta>0$, and for a scale-free mechanism whose error is propagated as in Theorem~\ref{thm:robusteff}, the bound \eqref{eq:window} is $O(1)$ at constant $\delta$.
```

### D12. After `thm:nu1` (line 1651; referee item 4), plus a new remark

OLD:
```latex
So the honest output of the whole class is a shrinking-$\delta$ statement, and the only question is how fast $\delta$ must shrink. That is decided by the primitive, not by the target.
```
NEW:
```latex
So, under worst-case error propagation, the output of the whole class is a shrinking-$\delta$ statement, and how fast $\delta$ must shrink is decided by the primitive, not by the target. That qualification matters.

\begin{remark}[maps chosen after seeing the error]\label{rem:adaptive}
Theorem~\ref{thm:robusteff} bounds $\norm{\Pi e}$ by $\norm\Pi_{\mathrm{op}}\norm e$ for a map fixed before the error is examined. But $e=\psi-\sum_jc_js_j$ is a function of the decomposition, and a mechanism may choose $\Pi$ depending on the decomposition; Lemma~\ref{lem:greedy} already does.

The proof of Theorem~\ref{thm:robusteff} gives the following, with the same two lines. Suppose that for every decomposition there is a finitely supported probability measure $\mu$ on stabilizer-preserving maps such that:
\begin{itemize}[leftmargin=2em]
\item each map in the support has $\mathrm{loss}\ge\ell$;
\item $\E_\mu\norm{\Pi e}^2\le\bar\nu^2\norm e^2$;
\item $\norm{\Pi\psi}\ge\nu_0\norm\psi$ on the support.
\end{itemize}
Then some $\Pi$ in the support has $\chi_{\delta\bar\nu/\nu_0}(\Pi\psi)\le r-\ell$. The amplification is $\bar\nu/\nu_0$, against the worst case $\norm\Pi_{\mathrm{op}}/\nu_0=1/\nu$.

For the step of Lemma~\ref{lem:layerstep}, take $\mu$ uniform on the elements of the stabilizer group of the removed term with $X$-part of weight at least $2k+1$, each followed by the $k+1$ restrictions.
\begin{itemize}[leftmargin=2em]
\item By the proof of Lemma~\ref{lem:isokill} and by Lemma~\ref{lem:halving}, $\bar\nu^2\le\frac14(1-\beta_k(d))^{-1}$.
\item Since the target returns exactly to $\frac12D^{n-k-1}_k$, $\nu_0^2=\frac14\binom{n-k-1}k/\binom nk$.
\item So $\bar\nu/\nu_0=1+O(k^2/n)+O(\beta_k(d))$.
\end{itemize}
The worst-case figure for the same step is different. $\Lambda_k$ and $\Lambda_k+a$ are disjoint when $\abs a\ge2k+1$, so $\norm{\Pi_{\epsilon Q}D^n_k}^2=\frac12\norm{D^n_k}^2$, $\nu^2=\frac12$ for the projection, and $\beta=\Theta(n)$ at cost $(k+1)/n$ per step. That is the value computed below for the projection--separation lemma. So a mechanism with $\beta=\Theta(n)$ is robust at every constant $\delta$ (Theorem~\ref{thm:robustlinear}).

The norm exponent measures the worst-case accounting of a mechanism, not its robustness. The statements of this subsection are correct as statements about $\nu$ and $\beta$, and they are criteria for robustness for maps fixed in advance. This concerns Theorem~\ref{thm:nu1}, Proposition~\ref{thm:beta}, Proposition~\ref{prop:paulibeta} and Corollary~\ref{cor:restrictonly}. What no accounting changes is Theorem~\ref{thm:etastar}: the whole class is linear at every $\delta$, including $\delta=0$.
\end{remark}
```

### D13. Paragraph after `cor:restrictonly` (line 1697; referee item 6)

The computation is kept; the conclusion is replaced.

OLD:
```latex
By \eqref{eq:window} that induction therefore delivers its full strength only at $\delta=2^{-\Omega(n)}$ and only $\Omega(\log(1/\delta))=\Omega(\log n)$ at $\delta=n^{-C}$: \emph{polynomially small $\delta$ does not rescue it either}, and only arguments with $\beta=O(1)$ --- or with no induction at all, like Theorem~\ref{thm:disjointrobust} --- are in scope.
```
NEW:
```latex
By \eqref{eq:window}, with the error propagated in the worst case, that induction delivers its full strength only at $\delta=2^{-\Omega(n)}$, and only $\Omega(\log n)$ at $\delta=n^{-C}$; this is the approximate bound of \cite{LabibW} for $W_n$. The same induction with $Q$ drawn from the stabilizer group of the removed term, after the error is known, is robust at every constant $\delta$. It gives $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3}$ \cite{LabibW} and Theorem~\ref{thm:robustlinear} at every layer (Remark~\ref{rem:adaptive}). So $\beta=\Theta(n)$ does not exclude a mechanism from the constant-$\delta$ regime; what excludes the whole class from super-linear bounds, at every $\delta$, is Theorem~\ref{thm:etastar}.
```

### D14. Paragraph "The consequence is a concrete instruction" (line 1699; referee item 7: unsupported, restrict to non-adaptive maps)

(a) OLD:
```latex
The consequence is a concrete instruction, and Corollary~\ref{cor:restrictonly} makes it exact: \emph{a super-linear mechanism for a fixed Dicke layer that is to be robust at polynomially small error must be, at every step and up to $O(1)$ generators, a Clifford image of a restriction to an affine subspace.} Nothing else survives.
```
NEW:
```latex
For maps fixed in advance, Corollary~\ref{cor:restrictonly} turns this into a concrete instruction. A mechanism whose robustness at polynomially small error is to follow from the worst-case accounting of Theorem~\ref{thm:robusteff} must be, at every step and up to $O(1)$ generators, a Clifford image of a restriction to an affine subspace. For adaptively chosen maps the instruction does not apply (Remark~\ref{rem:adaptive}), and no super-linear mechanism of either kind is known.
```
(b) OLD:
```latex
one has $\alpha/\beta=2$ for every calibrated mechanism, so \eqref{eq:window} returns only $\Omega(\delta^{-2})$ at constant $\delta$, whatever $k$ is.
```
NEW:
```latex
one has $\alpha/\beta=2$ for every calibrated mechanism, so the worst-case window \eqref{eq:window} returns only $\Omega(\delta^{-2})$ at constant $\delta$, whatever $k$ is; an adaptive accounting is not subject to this.
```

### D15. `sec:transfer`, paragraph after `cor:transferDicke` (line 1853; referee item 10)

(a) OLD:
```latex
By Theorem~\ref{thm:nu1} a bound at \emph{constant} $\delta$ is unattainable by any Efficiency-Principle mechanism; but by \eqref{eq:window} such a mechanism delivers its full strength at every $\delta\le\delta_0n^{-\beta}$,
```
NEW:
```latex
Constant $\delta$ is not needed: by \eqref{eq:window} an Efficiency-Principle mechanism delivers its full strength at every $\delta\le\delta_0n^{-\beta}$ even under worst-case error propagation,
```
(b) OLD:
```latex
So what a Dicke lower bound must be is not robust at constant error --- which is impossible --- but robust at polynomially small error, which nothing we know excludes.
```
NEW:
```latex
So a Dicke lower bound need only be robust at polynomially small error. Robustness at constant error is attainable too (Theorem~\ref{thm:robustlinear}), but that bound is linear. Through Corollary~\ref{cor:transferDicke} a linear bound on $D^n_k$ returns only $\chi(\ket T^{\otimes m})=\tilde\Omega(m/k)$, which is known. What is missing is not robustness but the exponent.
```

### D16. End of `sec:transfer` (line 1877; referee item 11), two substrings

(a) Not in referee's list; outdated in the same way as D3(c).

OLD:
```latex
The only $\delta$-robust lower bound we prove is Theorem~\ref{thm:disjointrobust}, and it carries a hypothesis on the approximant --- pairwise disjoint supports --- which the transfer principle cannot use, since Proposition~\ref{prop:transfer} quantifies over all approximants.
```
NEW:
```latex
The super-linear $\delta$-robust lower bounds we prove (Theorem~\ref{thm:disjointrobust}, Corollary~\ref{cor:cluster}, Theorem~\ref{thm:dimcoverage}, Theorem~\ref{thm:mixed}) all carry a hypothesis on the approximant, which the transfer principle cannot use, since Proposition~\ref{prop:transfer} quantifies over all approximants.
```
(b) OLD:
```latex
\emph{Every unconditional lower bound proved here, and every one in \cite{LabibW}, is a bound on the exact rank $\chi$.} Theorem~\ref{thm:spanmax} is exact-rank by construction (the scope remark after Remark~\ref{rem:LStools}), and the mechanisms of Section~\ref{sec:barriers} have $\beta=\Theta(n)$ (Proposition~\ref{thm:beta}(ii)), which is exactly why none of them survives an approximation. What is needed is a super-linear bound for one fixed Dicke layer, assembled out of affine restrictions and Cliffords --- the primitives with $\beta=O(1)$.
```
NEW:
```latex
\emph{The only unconditional robust lower bounds, here and in \cite{LabibW}, are linear} (Theorem~\ref{thm:robustlinear}), and a linear bound transfers to nothing new. Theorem~\ref{thm:spanmax} is exact-rank by construction (the scope remark after Remark~\ref{rem:LStools}). The mechanisms of Section~\ref{sec:barriers} are capped at linear at every $\delta$, including $\delta=0$, by Theorem~\ref{thm:etastar}. Their norm exponent $\beta=\Theta(n)$ (Proposition~\ref{thm:beta}(ii)) is a feature of the worst-case accounting, and not what stops them (Remark~\ref{rem:adaptive}). What is needed is a super-linear bound for one fixed Dicke layer, robust at polynomially small error.
```

### D17. `prob:restated`, escape (b) (line 1910; referee item 8, missed by 08)

OLD:
```latex
does not apply and which is also the only shape compatible with a constant-$\delta$ conclusion (Theorem~\ref{thm:nu1} and \eqref{eq:window}).
```
NEW:
```latex
does not apply.
```

### D18. `prob:approx` (line 1914; referee item 9)

OLD:
```latex
Constant $\delta$ is \emph{not} needed and, by Theorem~\ref{thm:nu1}, is not available; what is needed is a mechanism of norm exponent $\beta=O(1)$, which by Proposition~\ref{thm:beta} means one built from affine restrictions and Cliffords.
```
NEW:
```latex
Constant $\delta$ is \emph{not} needed, and it is not the obstacle either. Theorem~\ref{thm:robustlinear} is robust at constant $\delta$ but linear. By Theorem~\ref{thm:etastar}, an Efficiency-Principle mechanism cannot be super-linear at any $\delta$, including $\delta=0$, although such mechanisms do give robust linear bounds at constant $\delta$. By Theorem~\ref{thm:mixed}, at $k=3$ it would suffice to price the terms of affine dimension at least $n^{1/3-\epsilon}$ beyond the first $\eta n/4$: an approximant with $O(n^{2+\epsilon'})$ terms, $\epsilon'<3\epsilon$, must contain more of them than that.
```

### D19. Cross-reference drift to the W paper (pre-existing; not caused by these edits)

The Dicke paper cites numbered items of \cite{LabibW} that do not match the current `writeup/wstate/main.tex`:
- "\cite[Lemma 3.4]{LabibW}" for projection--separation, at `lem:sep` (line 175) and in the table (line 1585). In the current W file, `lem:sep` is Lemma 3.5, and 3.4 is `lem:reduce`.
- "Problem~8.3 of \cite{LabibW}" (line 150, `prob:restated`, line 1907): the current W file has only Problems 8.1 (`prob:approx`) and 8.2 (`prob:dicke`).
- "\cite[Problem 8.1]{LabibW}" called "the cost-free separating functional" (line 1092): the current 8.1 is the approximate-rank problem.
- "\cite[Remark 6.4(ii)]{LabibW}" for $\Xi(r)\ge(r/2)^{1.263}$ (lines 1018, 1092; and line 769 cites the bound): the current Section 6 of the W file is the $\F_2$ analogue and has no such remark.

Presumably the Dicke paper was written against an earlier W draft. The W edits of Part I renumber none of these. **User decision:** point these citations at the right statements, or restore the missing items to the W paper.

### D20 (optional). "Use of AI" (line 1919)

If desired, add after "…and the robust disjoint-support theorem of Section~\ref{sec:capture} from another.":
```latex
The adaptive, constant-error form of the projection--separation induction (Section~\ref{sec:robustlinear}) came from a route of a later round and was refereed by a separate route before being written down.
```

## II.3 Dicke paper: application order, checks, notes

**Application order.**
1. Insert II.1 (between lines 818 and 820).
2. Then D1–D18 in any order; each OLD string is a unique substring.
3. D7, D20 are optional; D19 is a to-do, not a text edit.

**Dependencies.**
- II.1 cites existing labels only: `thm:capture`, `lem:coverage`, `eq:rigid`, `cor:boundeddim`, `cor:subquadratic`, `thm:alpha`, `thm:etastar`, `cor:transferDicke`, and (P1)–(P2).
- `rem:adaptive` (D12) cites `lem:layerstep`, `lem:isokill`, `lem:halving`, `thm:robustlinear` from II.1. So D12 must not be applied without II.1.
- The same holds for D2, D3, D4, D8, D10, D13, D14, D15, D16 and D18, which cite `sec:robustlinear`, `rem:adaptive`, `thm:robustlinear` or `thm:mixed`.
- `enumitem` is loaded.

**Coordinator check list (II.1 against 08/16).**
- `lem:polyrigid` is 04 Lemma 2.1 (Verified by the coordinator), in the form 16 checked for $B$.
- `lem:isokill` is 08 Lemma 2.1(iii) (16: Correct). The fibre count uses only the kernel, so (ii) is not needed.
- `lem:layerstep` is 08 Lemma 4.1 (16: Correct), with Lemma 2.3 folded in.
- `thm:robustlinear` is 08 Thm 4.2, in 16's explicit form. Details:
  - $n_0(k)$ is made explicit;
  - the $e^{\kappa/7}$ bound is 16's version (valid for $n\ge16k$), and I checked $n_i-k+1\ge\frac78n$ for $k\ge2$;
  - the end-game uses the uniform $D\le D_k(n)$, as 16 required.
- `thm:mixed` is 08 Thm 4.3 with the exact error factor $\lambda$ in place of "$(1-\eta)^{-k}e^{2\eta}(1+o(1))$". This drops 16's superfluous $e^{2\eta}$ and makes the statement non-asymptotic.
- `cor:mixed` covers 08's $k=3,5$ instances, for every $k\ge3$.
- `rem:adaptive` is 08 Remark 2.4 (16: Correct), with the step-specific numbers computed here: $\nu^2=\frac12$ exactly for the projection at layer $k$, because $\Lambda_k\cap(\Lambda_k+a)=\emptyset$ for $\abs a\ge2k+1$.

**Agreements and disagreements with referee 16 after reading the Dicke paper.**
1. **Agree** with every refutation in 16 §E and with its "unsupported, not refuted" verdict on line 1699. D14 restricts the claim to maps fixed in advance, and does not withdraw it.
2. **Referee too lenient on "the only $\delta$-robust bound".** 16 calls line 150's "Theorem `thm:disjointrobust` is the only $\delta$-robust bound we prove" "true of the paper". It was not true even before route 08. `cor:cluster`, `thm:dimcoverage` and `cor:multiplicity` are robust at constant $\delta$, and the paper itself says "two of the three robust statements" (line 907). The same inaccuracy is at lines 712–713, 845 and 1877. I fix all four (D3(c), D4, D5, D16(a)); 16 listed none of them.
3. **Two softenings 16 did not list:** lines 849 and 923 (D6, D7). Both tie "induction" to "error amplification" as if the link were forced.
4. **`thm:nu1`.** 16 suggests deleting the italic conclusion or restricting it "to error propagated by $\norm\Pi_{\mathrm{op}}$". I restrict it (D11), and also make it precise: the operative statement is about scale-free mechanisms and `eq:window`, since $\nu<1$ alone says nothing without the scale-free hypothesis.
5. **`prob:approx`.** 16's replacement ("An Efficiency-Principle mechanism cannot supply it at any $\delta$") has an ambiguous "it". D18 spells out what cannot be supplied (a super-linear bound). It also adds the reduced problem from 08 §7, which is the constructive content.
6. **Brief fact 6** (16 §E, last paragraph) is not in either paper, so there is nothing to edit. 16's verdict stands: the implication "$\beta>0$ per step, hence not robust" is refuted, and the advice "think one-shot" stays right, for the reason of `thm:etastar`.
7. **"First" claims.** I claim `thm:robustlinear` is "the first unconditional robust bound for $D^n_k$, $k\ge2$, that is linear in $n$" (16 confirms it is new). I do **not** claim it is the first that grows with $n$. 08 §1 and 16 §D note that $\mathrm{cap}_M\le F\,\Xi(M)$ plus a Kalra–Sinha $\ell_1$ bound already gives $\Omega(\log n/\log\log n)$, and the Dicke paper does not state this.
   - **User decision:** add one sentence after `prop:gersh` recording that consequence, if the KS locus is confirmed (`\cite{KS}` may need adding to the Dicke bibliography; I did not see it in the part I read).

---

## Hand-back

**Size of the proposal.**

*W paper (READY; user-approved in principle).*
- 8 required replacements: W1 abstract, W2 line 105, W3 line 111, W4 line 114, W5 line 346, W6 line 362, W7 line 369, W8 line 372.
- 2 optional: W9 line 392, W10 Use of AI.
- One new subsection, `sec:constdelta` (about 60 lines of LaTeX), with:
  - Lemmas `lem:halving`, `lem:isotropic`, `lem:onestep`, `lem:Wcoverage`;
  - Remarks `rem:sqrt2`, `rem:logn`;
  - the full proof of the new Theorem `thm:approxlin` (stated in the introduction as Theorem 1.7): $\norm{P_VW_n}^2\le\frac83(\log_2n+3)M/n$, hence $\chi_\delta(W_n)\ge\frac{3(1-\delta^2)}8\cdot\frac n{\log_2n+3}$.
- No renumbering of existing items. No preamble change.

*Dicke paper (NOT approved; proposal).*
- One new subsection, `sec:robustlinear` (about 90 lines), with:
  - Lemmas `lem:polyrigid`, `lem:isokill`, `lem:halving`, `lem:layerstep`;
  - Theorem `thm:robustlinear`: $\mathrm{cap}_M\le16k(k+1)M/n$, hence $\chi_\delta(D^n_k)\ge(1-\delta^2)n/(32k^2)$ for $n\ge n_0(k)$, with $n_0(k)$ explicit;
  - Theorem `thm:mixed`, non-asymptotic, and Corollary `cor:mixed`: $n^{2+k\epsilon}$ for every $k\ge3$.
- 18 text replacements, D1–D18. They cover every sentence 16 marked, plus six 16 missed: D3(c), D4, D5, D6, D16(a), and the optional D7.
- One new remark, `rem:adaptive`: the adaptive error-propagation principle, with the step's numbers.
- D19 lists pre-existing citation drift to the W paper.
- Inserting the subsection renumbers later theorems of `sec:capture`.

**What the user must decide.**
1. Dicke paper: whether to apply Part II at all, and where to place II.1: after `sec:dimrobust` (logical) or at the end of `sec:capture` (no renumbering).
2. W paper: whether to upgrade `prop:approx` using `rem:sqrt2`. The recursion holds with $\sqrt2\eta$, which roughly doubles the $\log_2(1/\delta)$ term. The proposal only remarks on it.
3. Whether to credit the $\Omega(\log n/\log\log n)$ extent-route bound (Kalra–Sinha $\ell_1$ estimate) in either paper. This needs the exact KS locus checked, and I did not add it.
4. The D19 citation drift: the Dicke paper cites W-paper items (Lemma 3.4, Problems 8.1/8.3, Remark 6.4(ii)) that do not match the current W file.
5. The optional items: W9, W10, D7, D20.

**Disagreements with referee 16.** None on mathematics. On the edit list:
- 16 missed four places where the Dicke paper already wrongly called `thm:disjointrobust` its only robust bound (lines 150, 712–713, 845, 1877).
- 16 missed two "induction implies amplification" softenings (lines 849, 923).
- On `thm:nu1` and `prob:approx` I sharpen 16's wording rather than follow it verbatim.
- `prop:approx` of the W paper is not superseded at $\delta=2^{-cn}$, which the proposal says explicitly.
