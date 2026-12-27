# A prime-power obstruction on the cycles of a Steiner symmetry

Victor Munoz · 27 December 2026 · Partial result on [Erdős 835](https://www.erdosproblems.com/835)

Can the $k$-subsets of a $2k$-set be colored with $k+1$ colors so that each $(k+1)$-set sees every color, for some $k>2$? This remains open. We give a necessary condition on symmetries **of even a single color class**. We also locate failures of invariance without assuming any symmetry.

Every color class is a Steiner system $S(k-1,k,2k)$, meaning that every $(k-1)$-set lies in exactly one block of the class. Indeed its $k+1$ extensions are pairwise differently colored by considering their pairwise unions.

## Result

Let $m\ge1$, let $q$ be prime, let $1\le r\le q-2$ and set $k=mq+r$. Let $g$ consist of $2m$ disjoint cycles of length $q$ and $2r$ fixed points. Put

$$\mu=\frac{m+1}{r+1},\qquad 0\le a<q,\qquad (r+1)a\equiv m+1\pmod q.$$

**Theorem.** Suppose $a\ge\mu$. If a Steiner system $D=S(k-1,k,2k)$ is invariant under $g$, then $r+1$ is prime and $m+1$ is a positive power of $r+1$.

The hypothesis holds whenever $q>m+1$, since $(r+1)a$ is nonnegative and congruent to $m+1$. It also holds when $\mu$ is an integer less than $q$.

This excludes the corresponding symmetries even if colors may be permuted. In fact, a $(k+1)$-set made from $m$ cycles and $r+1$ fixed points identifies its deleted points bijectively and equivariantly with the colors, so exactly $r+1$ colors must be fixed.

**Local version.** Let $D$ be any such Steiner system, without assuming $gD=D$. Under $a\ge\mu$, assume that for some $1\le t\le m$,

$$r+1\nmid \binom{m+t}{t}.$$

For every choice of $m-t$ cycles, there exists a block in $D\setminus gD$ containing those cycles, exactly $m-1$ complete cycles in total and at least $r$ fixed points. In particular at least

$$\left\lceil \binom{2m}{m-1}\bigg/\binom{m+t}{t-1}\right\rceil$$

blocks in this specific stratum belong to $D\setminus gD$. The location of these blocks is part of the conclusion.

## Proof

Write $F$ for the fixed points and identify cycle labels with their point sets when taking unions. For an $(m-1)$-set of cycles $U$ and an $r$-set $R\subset F$, let $d(U,R)$ count individually invariant blocks of $D$ containing their union. An invariant completion must add exactly one whole cycle, since only $r<q$ fixed points remain.

**Packing.** For any $m$-set of cycles $M$, the $r$-sets of fixed points extending $M$ to a block pack the $(r-1)$-sets of $F$. Two sharing such a subset would repeat a $(k-1)$-set. Thus there are at most $\binom{2r}{r-1}/r=\binom{2r}{r}/(r+1)$ of them. Summing over the $m+1$ choices of $M$ extending $U$ yields

$$\frac{1}{\binom{2r}{r}}\sum_R d(U,R)\le\mu.$$

**Propagation.** Fix any $m-t$ cycles $C$. If no pair with $U\supseteq C$ has $d(U,R)<\mu$, the average bound forces equality for every such pair. Fix one $R$. Sum over $U\supseteq C$. Every invariant block extending $C$ and $R$ has exactly $m$ cycles and $r$ fixed points (there are fewer than $q$ other fixed points). It is counted $t$ times. The number of these blocks is therefore

$$\frac{\mu}{t}\binom{m+t}{t-1}=\frac{1}{r+1}\binom{m+t}{t}.$$

By the assumed nondivisibility this is impossible. Hence some pair has $d(U,R)<\mu$.

**Orbit count.** The total number of blocks extending this pair is

$$\lambda=\binom{k+q}{q}/(k+1).$$

Indeed each $(k-1)$-extension lies in one block and each containing block accounts for $q$ such extensions. Modulo $q$, the coefficient of $z^q$ in $(1+z)^{k+q}$ is $m+1$ by expanding $(1+z^q)^{m+1}(1+z)^r$. Thus $\lambda\equiv a\pmod q$. Since $0\le d(U,R)<\mu\le a<q$, the number of nonfixed blocks extending the pair is not divisible by $q$. On the space of all candidate extensions, at least one orbit of length $q$ is only partly occupied by $D$. Going around it gives a block in $D$ whose predecessor is absent. It contains $U,R$ and cannot contain an additional full cycle, since that would make it invariant. This proves the asserted location. Each such witness covers $\binom{m-1}{m-t}$ choices of $C$, so the bound follows by division of $\binom{2m}{m-t}$ by this number.

**Arithmetic.** Invariance now forces $r+1$ to divide every $\binom{m+t}{t}$ for $1\le t\le m$. Put $n=m+1$. Any prime $\ell$ in the common divisor divides $n$ by $t=1$. Write $n=b\ell^e$ with $\ell\nmid b$. If $b>1$, take $t=\ell^e\le m$. In the product

$$\binom{n-1+t}{t}=\frac nt\prod_{i=1}^{t-1}\frac{n+i}{i}$$

each ratio has $\ell$-adic valuation zero, as does $n/t$. Hence $b=1$. For $n=\ell^e$ the same argument with $t=\ell^{e-1}$ gives valuation exactly one. This proves the theorem. Conversely in this last case all the displayed binomial coefficients are divisible by $\ell$ since $t<n$ and the product has valuation $e-v_\ell(t)$. This converse concerns only the arithmetic test.

## Comparison and reproducibility

[Ethan Cheung Wang, iis:2612.01729, Theorems 4.1–4.2](https://isitsolved.com/journal/2612.01729/erdos-835-lucas-modular-automorphism-obstruction-and) uses modular counts for an equivariant coloring. We use the congruence at one level and propagate exact counts by incidence over cycle labels. The resulting divisibility tests have no size condition on the higher binomial coefficients.

For $m=5,r=1,q=7$ we have $k=36$, $a=\mu=3$. At $t=2$, $\binom72=21$ is odd, giving at least 30 witnesses in the specified stratum. To check the distinction from Wang's Theorem 4.1, an invariant set of size below $k$ consists of $j$ cycles and $b$ fixed points. With $b=0,1$ the number of invariant completions is $I=(2-b)\binom{10-j}{5-j}$, and with $b=2$ it is zero. The common extension count $\lambda'$ per color satisfies $2\lambda'\equiv I\pmod7$ by orbit counting all extensions. When $I\ge12$ the inequality $2(\lambda'\bmod7)\le I$ is automatic. All smaller values here are even, so it holds there too.

Run **python check.py** for an exact comparison for $16\le k\le500$, prime $k+1$, $r=1,2$ and the parameter range above. It finds **31** tuples passing Wang's Theorem 4.1 for every invariant subset of size below $k$ and excluded by the local version. For $k=210,q=19,m=11,r=1$ the first failure is at $t=4$ and the local bound is 1,422. These are counts of cycle types, not excluded values of $k$. Passing a test does not imply existence. No priority claim is made.

See the [formal statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/835.lean) and [background on earlier reductions](https://erdosproblems.ai/wiki/problems/set_systems/E0835). OpenAI Codex (GPT-6) developed this proof and code at Victor Munoz's request. A separate Codex agent reviewed the mathematical argument. No formal verification or human peer review is claimed.


### A separate restriction on full colorings

[José Bernabeu Navarrete, 23 December 2026](https://erdosproblemaday.com/submission/8n2wrv) gives the necessary condition $3\mid\binom{2k}{k}/(k+1)$ for three disjoint systems. Among the 31 tuples above this separately rules out full colorings for $k=36,280$. The remaining **29** tuples pass that test too, starting at $k=66,q=13,m=5,r=1$. The argument for a single system applies to all 31.
