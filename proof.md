# Large gaps on a set of divergent harmonic sum

**Juanfran Alcántara · December 2026**  
A partial result on [Erdős problem 600](https://erdosproblemaday.com/problem/600). Prepared using OpenAI Codex (GPT-6). Unrefereed.

## 1. Questions and results

For a finite simple graph, the book size of an edge is the number of common neighbors of its ends. Let $F_r(n)$ be the largest edge count of an $n$-vertex graph with every edge in between $1$ and $r-1$ triangles, inclusive. We allow isolated vertices. Following the modern formulation [1], $e(n,r)$ is the least $t$ such that every $n$-vertex graph with at least $t$ edges, each in a triangle, has an edge in at least $r$ triangles. Thus $e(n,r)=1+F_r(n)$. For every fixed integer $r\ge2$ Erdős asked whether, as $n\to\infty$,

$$
 g_r(n):=e(n,r+1)-e(n,r)\longrightarrow\infty,\qquad
 e(n,r+1)/e(n,r)\longrightarrow 1.
$$

We obtain a large-gap result for **each** fixed $r$, and a uniform ratio estimate as $r$ grows. Neither fixed-$r$ limit is decided.

**Theorem 1.** Put $\alpha_2=1$ and $\alpha_r=1/2$ for $r\ge3$. Then for all $N\ge3$,

$$
 \log\frac{N^2}{F_r(N)}
 \le O_r(1)+O_r(1)\sum_{n=3}^{N}\frac1n
       \left(\frac{g_r(n)}{F_r(n)}\right)^{\alpha_r}.
 \tag{1}
$$

In particular, for every $\epsilon>0$ the set of $n\ge3$ with

$$
 g_r(n)\ge \frac{F_r(n)}{(\log n)^{1/\alpha_r+\epsilon}}
 \tag{2}
$$

has divergent sum of reciprocals. Along that set the gap is at least $n^2\exp(-O_r(\sqrt{\log n}))$. In particular $\limsup \log(1+g_r(n))/\log n=2$. More strongly, (2) holds throughout intervals $|j-n|\le n/(\log n)^{1/\alpha_r+\epsilon}$ for a set of centers $n$ of divergent harmonic sum, with (2) evaluated at $j$.

**Theorem 2.** Uniformly in $n$,

$$
 1\le \frac{e(n,r+1)}{e(n,r)}\le 1+O\left(\frac{\log r}{r}\right)
 \qquad(r\to\infty).
 \tag{3}
$$

There is a limitation to proving this by taking subgraphs. Write $\rho_r$ for the supremum, over nonempty graphs with book sizes in $[1,r]$, of the smallest fraction of edges one must delete to leave all book sizes in $[1,r-1]$. Then

$$
 \Omega\left(\frac{\log\log r}{r}\right)\le \rho_r
 \le O\left(\frac{\log r}{r}\right).
 \tag{4}
$$

The lower bound holds even if one only requires book sizes at most $r-1$ after deletion. For each sufficiently large fixed $r$, examples exist for all sufficiently large $n$ with $\Omega_r(F_{r+1}(n))$ edges. They need not be extremizers. **No lower bound for the threshold ratio above 1 follows from this obstruction.**

The July working report [2] discusses full blow-ups of graphs with one triangle per edge, fixed-order computations, insertions and a proposed extraction route. We vary the order of the graph using random partial duplication and control a running minimum of a logarithmic density parameter. The separate [proof of the lower bound in (4)](extraction.md) uses random incidences and completes the triangle counts exactly.

## 2. Two basic estimates

For fixed $r$,

$$
 n^2\exp(-O(\sqrt{\log n}))\le F_2(n)\le F_r(n)=o_r(n^2).
 \tag{5}
$$

These are classical consequences of Behrend's construction and Ruzsa–Szemerédi [3,4]. Indeed take a set $S\subset[1,m]$ without nonconstant three-term arithmetic progressions of size at least $m\exp(-O(\sqrt{\log m}))$. In three disjoint parts of sizes $m,2m,3m$ insert triangles $(x,x+s,x+2s)$ for $1\le x\le m$, $s\in S$. Each edge specifies one listed triangle, and any triangle gives $s_1+s_2=2s_3$ in $S$, so there are no others. Use $m=\lfloor n/6\rfloor$ and isolated vertices. For the upper bound, a graph counted by $F_r$ with $M$ edges has between $M/3$ and $(r-1)M/3$ triangles. By the triangle removal lemma [4] all triangles can be hit with $o_r(n^2)$ edges, each in at most $r-1$ triangles. This proves (5).

We also need $F_{r+1}(n)\le C_r F_2(n)$ with $C_r$ independent of $n$. In a graph with all books in $[1,r]$, make a graph on its triangles joining triangles sharing an edge. Its maximum degree is at most $D=3(r-1)$. Greedily choose at least a $1/(1+D^2)$ fraction of the triangles at pairwise distance at least three, removing radius-two balls measured in the original graph on triangles. Their union has book sizes one. In fact a spurious triangle would use edges from at least two chosen triangles, giving distance at most two between those triangles. Since there were at least $M/3$ triangles, $C_r=1+D^2$ works. For a related extraction by sampling vertices see Fox and Zhao [5, Lemma 3.2].

## 3. Partial duplication

For $n\ge3$ abbreviate

$$
 f(n)=\log(n^2/F_r(n)),\qquad q(n)=\log(F_{r+1}(n)/F_r(n)).
$$

All logarithms are natural. We have $0\le q(n)\le\log C_r$ and $f(n)\to\infty$. We claim that for $3\le m\le n$, writing $t=\log(n/m)$,

$$
 f(n)\le f(m)+q(n)+K_r t^2 .
 \tag{6}
$$

For $m\le n\le2m$, duplicate a uniformly chosen set of $l=n-m$ vertices of an $F_r(m)$ extremizer. Every vertex has one or two independent copies. Each original edge is replaced by all edges between the corresponding two classes. With $\theta=l/m$, an original edge produces on average

$$
 1+2\theta+\frac{l(l-1)}{m(m-1)}
 =(1+\theta)^2-\frac{\theta(1-\theta)}{m-1}
$$

edges. For $l>0$ the last loss is at most $2\theta^2$. A lifted edge has one page per copy of each original common neighbor. Its book size can exceed $r$ only if at least two of those neighbors were duplicated. For each original edge this has probability at most $\binom{r-1}{2}\theta^2$.

Delete all lifts of such overloaded edges and then every remaining edge in no triangle. This last operation destroys no triangle. Each initially deleted lift is in at most $2(r-1)$ triangles before any deletion, so at most $4(r-1)$ other edges can be charged to it by choosing a lost witness triangle for each newly unsupported edge. There are at most four lifts per original edge. Hence, with $A_r=2+4(1+4(r-1))\binom{r-1}{2}$,

$$
 F_{r+1}(n)\ge F_r(m)((1+\theta)^2-A_r\theta^2).
 \tag{7}
$$

For sufficiently small $\theta$ this implies (6) by taking logarithms, using $\theta\le2t$ and $-\log(1-u)\le2u$ for $0\le u\le1/2$. For all larger $t$, including $n>2m$, monotonicity of $F_r$ under adjoining isolates gives $f(n)-f(m)\le2t$. Increase $K_r$ as needed, taking $K_r\ge1$.

For $r=2$ there is no overload. Retaining the exact expectation gives the stronger estimate

$$
 f(n)\le f(m)+q(n)+O(1/m)\qquad(m\le n\le2m).
 \tag{8}
$$

## 4. Accumulating the losses

A direct sum over successive integers in (6) would count $q(n)$ too often. Instead put $K=K_r$ and

$$
 B(n)=\min_{3\le m\le n}\bigl(f(m)+2K\log^2(n/m)\bigr).
$$

For a minimizer $m$, comparison with (6) gives

$$
 K\log^2(n/m)\le q(n),\qquad B(n)\le f(n)\le B(n)+q(n).
$$

Use the same $m$ as a competitor at $n+1$. Then

$$
 B(n+1)-B(n)
 \le 4\sqrt K\,\frac{\sqrt{q(n)}}n+\frac{2K}{n^2}.
$$

Summing proves (1) with exponent $1/2$ because $q(n)$ is bounded and $q(n)\le g_r(n)/F_r(n)$.

For $r=2$ use (8) with $m=\lceil n/2\rceil$ for $n\ge6$. Multiply by $1/n$ and sum through $N$. In the sum of $f(\lceil n/2\rceil)/n$, an interior $m$ has weight $1/(2m-1)+1/(2m)=1/m+O(1/m^2)$. Endpoint errors and the summed errors are $O(1)$ as $0\le f(m)\le2\log m$. Thus

$$
 \sum_{N/2<n\le N}\frac{f(n)}n\le O(1)+\sum_{n=3}^N\frac{q(n)}n .
$$

Since $f(n)\ge f(N)-2\log 2$ on this range, this gives (1) with exponent one.

By (5) the series on the right of (1) diverges. Outside (2) its terms are bounded by $1/(n(\log n)^{1+\alpha_r\epsilon})$, a summable sequence. Inside (2) they are $O_r(1/n)$ by §2. This proves the claimed divergent harmonic sum and (5) gives the size assertion.

To obtain intervals, note that for $3\le a\le b$ and $s\ge2$,

$$
 F_s(a)\ge F_s(b)\binom{a}{3}/\binom{b}{3}.
$$

Fix a witness triangle for each edge of an extremizer on $b$ vertices. Sample $a$ vertices uniformly, take the induced graph and delete all edges in no triangle there. Every edge whose witness is sampled survives. This gives the inequality by expectation. Take centers satisfying (2) with $\epsilon/2$, and write $\beta=1/\alpha_r+\epsilon$. Throughout $|j-n|\le n/(\log n)^\beta$, monotonicity and the sampling inequality give $F_s(j)/F_s(n)=1+O((\log n)^{-\beta})$ for both $s=r,r+1$. The ratio $F_{r+1}/F_r$ is bounded, so its excess above 1 changes by $O_r((\log n)^{-\beta})$, negligible against the guaranteed $(\log n)^{-\beta+\epsilon/2}$ at the center. This proves the interval assertion after discarding finitely many centers.

## 5. Upper bound by extraction

Suppose all books in a graph of $M$ edges have sizes in $[1,r]$. Independently delete each edge with probability $p=(\log r)/r$. A given original edge with $r$ pages survives with all pages intact with probability $(1-p)^{2r+1}$, since these pages use distinct pairs of side edges. Delete every such edge, then remove all edges left without a triangle.

For each original edge fix a witness triangle. The expected number losing some edge of this witness in the first round, including themselves, is at most $3pM$. Every further loss is either an edge removed in the second round or in a triangle with such an edge. The expected total lost fraction is at most

$$
 3p+(2r+1)(1-p)^{2r+1}=O((\log r)/r).
$$

No new triangle is created. This bounds $\rho_r$ above and gives $F_r(n)\ge(1-O((\log r)/r))F_{r+1}(n)$, proving (3) after restoring the $+1$. The [companion argument](extraction.md) proves the lower bound in (4).

## 6. Scope and references

For fixed $r$, (1) allows long stretches of small gaps. The extraction bound (3) tends to one when $r$ grows. Its error need not vanish for fixed $r$. The examples for (4) obstruct a uniform subgraph argument, leaving open the behavior of actual maximizers and of modifications that add edges.

One can see the limitation of the order comparison even in the case $r=2$. For $t\ge0$ let $w(t)$ be the total length of $[0,t]$ inside the union of the intervals $[j^2,j^2+1]$ for integers $j\ge2$. Consider two real functions $P(n)=n^2\exp(-w(\log n))$ and $Q(n)=n^2\exp(-w(\log(n/2)))$ for $n\ge3$. Both are increasing, have the growth window (5), and for $m\le n\le2m$ satisfy $Q(n)\ge(n/m)^2P(m)$, even stronger than the duplication comparison. Yet $Q(n)=P(n)$ whenever $[\log(n/2),\log n]$ lies in one plateau of $w$, while $Q(n)/P(n)=2$ whenever it lies in one of the unit intervals. Both occur for arbitrarily large integers $n$, since $1-\log 2>0$. These functions are only a test of the inequalities. To settle either limit one needs more information about the extremal graphs.

1. P. Erdős, [Some problems on finite and infinite graphs](https://www.renyi.hu/~p_erdos/1987-28.pdf), Contemporary Mathematics 65 (1987), 223–228, problem 11 on pp. 226–227. See also [Formal Conjectures, 600](https://github.com/google-deepmind/formal-conjectures/blob/daa7111b30e488af33b96f5d0b11922a2a83d446/FormalConjectures/ErdosProblems/600.lean).
2. Erdős Problem a Day, [working report for 600](https://erdosproblemaday.com/report/600), 28 July 2026.
3. I. Z. Ruzsa and E. Szemerédi, Triple systems with no six points carrying three triangles (1978). For the graph construction and the Behrend bound see Y. Zhao, [MIT 18.225 lecture notes](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf), §2.5.
4. D. Conlon and J. Fox, [Graph removal lemmas](https://www.cambridge.org/core/books/abs/surveys-in-combinatorics-2013/graph-removal-lemmas/09C09AB33F6DC2EC895C460F6A31A353), Surveys in Combinatorics 2013.
5. J. Fox and Y. Zhao, [Removal lemmas and approximate homomorphisms](https://arxiv.org/abs/2104.11626), Lemma 3.2.
