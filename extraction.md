# How many edges can extraction cost?

Juanfran Alcántara · Companion proof for [Theorem 2](proof.md) on Erdős problem 600.

We construct, for each sufficiently large $r$, a finite tripartite graph with every edge in $1$ to $r$ triangles in which lowering the maximum to $r-1$ requires deleting at least a constant times $(\log\log r)/r$ of the edges. This remains true if some surviving edges can lie in zero triangles. We then put copies on a graph with one triangle per edge to reach the order of magnitude of $F_{r+1}(n)$ for fixed $r$.

The main issue is a two-sided covering problem. A row and a column may each choose a few coordinates among their ones. They cover their common cell if either choice hits a one on the opposite side. Both choices may use the entire pair of matrices. We prove that many cells necessarily escape.

## 1. Random incidence lemma

Let $r$ tend to infinity through integers, let $1\le m\le4r$, and take independent fair bits $A_{xi},B_{yi}$ for $x,y\in[r]$, $i\in[m]$. Write $A_x,B_y$ for the sets of coordinates carrying a one. Set

$$
 L=\log r,\quad k=\lfloor (\log L)/100\rfloor,\quad
 d=\lfloor L^{1/2}\rfloor,\quad
 \delta=L^{-1/3},\quad \tau=L^{-4},\quad \epsilon=L^{-1/10}.
$$

**Lemma.** With probability tending to one, simultaneously for all choices $S_x\subseteq A_x$, $T_y\subseteq B_y$ with $\sum_x |S_x|+\sum_y |T_y|\le rk/100$, at least $r^{2-o(1)}$ pairs satisfy

$$
 S_x\cap B_y=\varnothing,\qquad T_y\cap A_x=\varnothing .
 \tag{1}
$$

The lower bound below is explicitly $r^2 2^{-2d-2k}/16$. The asymptotic notation is uniform in $m$.

### 1.1. Restrictions and weights

A restriction fixes the same $j\le d$ coordinates on both sides, with opposite prescribed bits at each coordinate. Let $X,Y$ be the sets of rows matching the prescriptions, $a=|X|, b=|Y|$. With probability tending to one, all these sizes are $(1\pm r^{-1/5})r2^{-j}$. Indeed each size is binomial and the usual multiplicative Chernoff bound beats the $\exp(O(d\log r))$ possible prescriptions. For a fixed restriction, conditional on the identities of $X,Y$, all remaining coordinates on them are still independent fair bits.

The following estimates are simultaneous over those restrictions with the stated sizes. Take arbitrary weights $u_x,v_y\in\{0,1\}$, and sets $S_x,T_y$ on the remaining coordinates with sizes at most $k$. For now these sets need not be supported on ones. For $x\in X,y\in Y$ define

$$
 U_{xy}={\bf1}_{B_y\cap S_x=\varnothing},\qquad
 V_{xy}={\bf1}_{A_x\cap T_y=\varnothing}.
$$

Write $\langle Z\rangle=(ab)^{-1}\sum_{x\in X,y\in Y}u_x v_y Z_{xy}$, with pointwise products. Assume each coordinate belongs to at most $\delta a$ of the $S_x$ and at most $\delta b$ of the $T_y$. We claim that with probability tending to one, uniformly under these conditions,

$$
 \left|\langle UV\rangle-
 \left\langle 2^{-|S_x|-|T_y|}\right\rangle\right|\le 4\epsilon.
 \tag{2}
$$

### 1.2. Removing the dependence on rare coordinates

Let $P$ consist of coordinates in more than $\tau a$ sets $S_x$, and $Q$ of coordinates in more than $\tau b$ sets $T_y$. Both have size at most $k/\tau$. Define

$$
 U'_{xy}=2^{-|S_x\setminus P|}{\bf1}_{B_y\cap S_x\cap P=\varnothing},\qquad
 V'_{xy}=2^{-|T_y\setminus Q|}{\bf1}_{A_x\cap T_y\cap Q=\varnothing}.
$$

For fixed deterministic choices of sets and weights, expose $A$ and the $B$ bits on $P$ within the restricted rows. The conditional expectation of $\langle UV\rangle$ is $\langle U'V\rangle$. Varying one unexposed bit $B_{yi}$ changes the average by at most $s_i/(ab)$, where $s_i$ counts the sets $S_x$ using $i$. The sum of squared sensitivities is at most

$$
 \frac{\sum_{i\notin P}s_i^2}{a^2 b}
 \le \frac{\tau k}{b}.
$$

By the bounded differences inequality, the probability of absolute deviation above $\epsilon$ is at most $2\exp(-2\epsilon^2 b/(\tau k))$. Here the inequality follows by revealing independent bits one by one and applying Hoeffding's exponential bound to the martingale increments, whose conditional ranges have the indicated lengths. The bound also holds after averaging over the exposed bits. For $\langle U'V\rangle-\langle U'V'\rangle$ exchange sides, exposing the full $B$ and the $A$ bits on $Q$. The tail bound now has $a$ in place of $b$.

The number of possible assignments on a fixed pair of row sets is at most $\exp(O((a+b)k\log r))$, including weights. Since $a/b$ stays between $1/2$ and $2$ and $\epsilon^2/(\tau k)\gg k\log r$ with ratio tending to infinity, both bounds survive the union over all assignments. This is a union over deterministic candidates, so even choices made after seeing every bit are covered.

### 1.3. Removing the remaining coordinates

In $U',V'$ only the sets $S_x\cap P,T_y\cap Q$ and coefficients in $\{2^{-j}:0\le j\le k\}$ are required. The number of such descriptions including $P,Q$ and weights is at most

$$
 \exp\left(O\left((k/\tau)\log r+(a+b)k\log(2+k/\tau)\right)\right).
$$

For each description expose $A$ and replace $U'$ in $\langle U'V'\rangle$ by its expectation $2^{-|S_x|}$, then expose $B$ instead and replace $V'$ in the resulting expression by $2^{-|T_y|}$. In each step the sum of squared sensitivities is at most $\delta k/\min(a,b)$, by the calculation in §1.2 now applied to the retained sets. Each step thus costs at most $\epsilon$ except with probability at most $2\exp(-2\epsilon^2\min(a,b)/(\delta k))$. The union bound works because

$$
 \epsilon^2/(\delta k)=L^{2/15}/k,\qquad k\log(2+k/\tau)=O((\log L)^2).
$$

The exponent also dominates $(k/\tau)\log r$ and $O(d\log r)$ since $\min(a,b)\ge r2^{-d}/2$. For both union bounds, conditioning on row identities for each fixed restriction gives estimates uniform in those identities whenever their sizes qualify. We can therefore average over the identities before summing over restrictions. This proves (2).

### 1.4. Opposite bits at frequently used coordinates

Fix matrices satisfying the size and uniform estimates. For any proposed choices in the lemma, give weight zero to rows with more than $k$ choices and replace their choices by the empty set. All other rows have weight one. The total number of weight-zero rows is at most $r/100$.

Starting with no restriction, while an unqueried coordinate occurs in more than a $\delta$ fraction of the current rows on either side, query one such coordinate. Toss a fresh fair coin for the prescribed bit on the $A$ side and prescribe the opposite bit on the $B$ side. Stop when there is no such coordinate or after $d$ queries. For this test count the truncated choices including empty choices, and take fractions over all current rows on the respective side.

Given the present restriction and a chosen next coordinate, the two halves on each side have relative sizes $1/2+O(r^{-1/5})$ by §1.1. Thus the expected new average of any fixed row function in $[0,M]$ differs from its current average by at most $O(Mr^{-1/5})$. This holds separately on each side despite the opposite bits.

Track the sum of the two averages of the number of unqueried choices per row, initially at most $2k$. Removing the queried coordinate before restricting the rows drops this sum by at least $\delta$. The expected change due to restricting is $O(kr^{-1/5})$, giving expected decrease at least $\delta/2$ at each actual query. Summing this inequality over the $d$ steps, leaving stopped paths unchanged, gives expected query count at most $4k/\delta$. The probability of reaching $d$ queries is $o(1)$. Likewise the expected final sum of the two fractions of weight-zero rows is at most $1/100+O(dr^{-1/5})$. By Markov's inequality some path stops before $d$ with both weight-one fractions at least $1/2$.

For pairs in its final rectangle a queried coordinate cannot cover the pair, as the bits are opposite and the original choices are supported on ones. Discard these coordinates from the choices. Apply (2) to what remains. The fraction of pairs satisfying (1) with both weights one is at least

$$
 2^{-2k}/4-4\epsilon\ge 2^{-2k}/8
$$

for large $r$. Since $ab\ge (1-r^{-1/5})^2 r^2 2^{-2d}$, this gives the explicit bound and completes the lemma.

## 2. Completing the triangles

Use disjoint parts $X,Y$ of size $r$ and a third part $Z$ of size

$$
 m=\left\lfloor 4r-40\sqrt{r\log r}\right\rfloor .
$$

Join $X$ completely to $Y$. Insert edges from $X,Y$ to $Z$ according to $A,B$ in the lemma. The number of common neighbors of a pair $xy$ across $X,Y$ is binomial with parameters $m,1/4$. With probability tending to one, every such count lies between $r-20\sqrt{r\log r}$ and $r$, by Hoeffding's bound and a union over $r^2$ pairs. Indeed the mean is within one of $r-10\sqrt{r\log r}$, and a deviation of $9\sqrt{r\log r}$ has probability at most $2r^{-40}$. Also every vertex of $Z$ sees both sides with high probability. Fix a realization satisfying all these properties and the lemma.

Put $D_{xy}=r-|A_x\cap B_y|$. Completing every pair separately would cost too many edges. First thin $X\times Y$ by retaining each pair independently with probability $r^{-3/4}$. With high probability at most $2r^{5/4}$ pairs are retained, by Chernoff's bound.

For each choice $S_x,T_y$ in the lemma, the number of retained pairs satisfying (1) is binomial of mean at least

$$
 \mu=r^{5/4}2^{-2d-2k}/16=r^{5/4-o(1)}.
$$

It is below $\mu/2$ with probability at most $\exp(-\mu/8)$. There are at most $\exp(O(rk\log r))$ possible choices, since together they specify at most $rk/100$ of $2rm$ incidences. Thus we can fix the thinning so that the size bound and this lower bound hold for every choice at once.

For each retained pair $xy$ add $D_{xy}$ private vertices to the third part, each adjacent just to $x,y$. Then remove edges lying in no triangle, an operation destroying no triangles. Each retained $xy$ now has exactly $r$ pages, each surviving original edge to $Z$ has between one and $r$ pages since the opposite part has size $r$, and each new edge has one page. This tripartite graph $H$ has at most

$$
 2rm+2r^{5/4}(1+40\sqrt{r\log r})\le 10r^2
$$

edges for large $r$.

Suppose at most $rk/100$ edges of $H$ are deleted. For each $x,y$ let $S_x,T_y$ list the deleted original edges to $Z$ at the respective vertex, indexed by their other ends. At least $\mu/2$ retained pairs lose no original page through those deletions. The initial removal of unsupported edges had no effect on any page of these pairs. Each direct deletion in $X\times Y$ or deletion of a private edge affects only one pair. Since $rk/100=o(\mu)$, some surviving edge still has $r$ pages. Dividing by $10r^2$ proves the claimed lower bound for $\rho_r$.

## 3. Large examples at fixed $r$

Fix this $H$, let $h=|V(H)|$ and take $t=\lfloor n/h\rfloor$. In an $F_2(t)$ extremizer every edge lies in just one triangle. Replace each vertex by an independent class of $h$ vertices. For each triangle place one copy of $H$, assigning its three parts to the three classes in any order. Ignore unused positions for that copy. Copies share no edge. Any triangle in the resulting graph projects to a base triangle, and all three projected edges belong only to that base triangle. Hence there are no additional triangles. Add isolated vertices up to $n$.

The deletion lower bound holds separately in every copy and therefore for their union. There are $F_2(t)/3$ copies. For $t\ge3$, sampling a uniform $t$-set of the vertices of an $F_2(n)$ extremizer and keeping just the triangles wholly sampled gives

$$
 F_2(t)\ge F_2(n)\binom{t}{3}/\binom{n}{3}.
$$

Indeed the triangles share no edge and their union cannot create a new triangle. For fixed $r$ this is $\Omega_r(F_2(n))$ as $n\to\infty$, which is $\Omega_r(F_{r+1}(n))$ by [§2 of the main proof](proof.md). This establishes the promised size of the examples.
