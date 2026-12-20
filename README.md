# Erdős 600 · Large gaps between triangle thresholds

**Juanfran Alcántara · December 2026 · Partial result for review**

[Main proof](proof.md) · [Extraction lower bound](extraction.md) · [Research log in Spanish](RESEARCH.md) · [Problem](https://erdosproblemaday.com/problem/600)

Let $e(n,r)$ be the minimum edge threshold forcing some edge into at least $r$ triangles in an $n$-vertex graph in which every edge belongs to a triangle. Erdős asks whether the successive difference tends to infinity and the ratio tends to one for every fixed $r\ge2$.

**Both limits remain open here.** We prove that for every fixed $r\ge2$ the gap is at least $n^2\exp(-O_r(\sqrt{\log n}))$ throughout long intervals of consecutive orders. Their centers have divergent sum of reciprocals. More precisely, for every $\epsilon>0$ put $\beta=1+\epsilon$ for $r=2$ and $\beta=2+\epsilon$ otherwise. On each of these intervals, $|j-n|\le n/(\log n)^\beta$, one has

$$
 e(j,r+1)-e(j,r)\ge \frac{e(j,r)-1}{(\log j)^\beta}.
$$

We also show that $e(n,r+1)/e(n,r)=1+O((\log r)/r)$ uniformly in $n$ as $r$ grows. For some graphs already of the correct order of magnitude for fixed $r$, passing to a subgraph to reduce the maximum triangle count from $r$ to $r-1$ requires losing at least a fraction $c(\log\log r)/r$ of the edges. This obstruction does not imply a separation of the two extremal functions by a fixed factor.

## Reproduction

The proofs are independent of computation. Run in this directory with Python 3.10 or later, standard library only, with assertions enabled.

~~~sh
python -B check.py
python -B incidence.py
~~~

[check.py](check.py) enumerates 2,131,016 labelled graphs on three through seven vertices, compares three columns with the [July report](https://erdosproblemaday.com/report/600), and checks sampling and duplication. For every nonempty graph on three through five vertices with all edges supported, it tries all subsets of vertices for duplication, using the tight starting cap. There are 6,136 lifts, including 2,321 requiring repair.

[incidence.py](incidence.py) checks the finite construction, support cleanup and two bounds on the deletion cost for **specific examples**. To use small orders it takes $m=2r$ in place of the asymptotic formula. The two bounds allow edges left in no triangle. They use a packing of edge-disjoint books and a greedy hitting set.

| $r$ | Retained pairs | Private vertices without thinning | Private vertices used | Final edges | Deletions, lower to upper |
|---:|---:|---:|---:|---:|---:|
| 32 | 74 | 16,807 | 1,221 | 3,931 | 23–30 |
| 64 | 181 | 127,162 | 5,622 | 17,749 | 47–60 |
| 128 | 415 | 1,047,821 | 26,621 | 80,182 | 103–134 |
| 256 | 1,035 | 8,449,537 | 133,780 | 381,952 | 214–268 |

## Authorship and review

Juanfran Alcántara set the objective and authorized submission. OpenAI Codex (GPT-6) selected this problem, searched the literature, developed the arguments, wrote the notes and code, and ran the experiments. Two separate Codex agents were asked to refute the proofs. One contributed the interval extension. The other caught a counting error in an earlier completion step and proposed independent thinning before completion. They reviewed the corrected arguments. No human mathematical verification, formal proof or priority certification is claimed.
