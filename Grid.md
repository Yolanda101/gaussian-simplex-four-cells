# 一般可测分割的有限逼近 / Finite approximation for arbitrary measurable partitions

设 $0<\rho<1$，$X,Y$ 是三维标准高斯向量，且 $\operatorname{Cov}(X,Y)=\rho I_3$。以 $M(\rho)$ 表示四个高斯体积均为 $1/4$ 的可测区域所能达到的同标签概率的上确界。下述方法在三维中不对区域的边界、连通性或对称性作要求。

Fix $0<\rho<1$. Let $M(\rho)$ be the supremum of the agreement probability over all measurable balanced four-label partitions of standard Gaussian space in dimension three, with cross-covariance $\rho I_3$. The approximation below applies to every measurable partition in that dimension.

## 定理 / Theorem

Let $m=2^k$, $k\ge1$, $q_j=\Phi^{-1}(j/m)$, and let $I_j=(q_{j-1},q_j]$. Use the $N=m^3$ cells $Q_u=I_{u_1}\times I_{u_2}\times I_{u_3}$. Write $H_m(\rho)$ for the maximum agreement over all assignments of $N/4$ cells to each of four labels. Put $\sigma=\sqrt{1-\rho^2}$ and, with $\varphi(\pm\infty)=0$, let
$$
 e_m=1-m\sum_{j=1}^m[\varphi(q_{j-1})-\varphi(q_j)]^2 .
$$
Then
$$
 H_m(\rho)\le M(\rho)\le H_m(\rho)+
 2\left[2\Phi\!\left(\frac{\rho\sqrt{6e_m}}{2\sigma}\right)-1\right]
 \le H_m(\rho)+\sqrt{12/\pi}\,\frac{\rho\sqrt{e_m}}{\sigma}.
$$
In particular $H_m(\rho)\uparrow M(\rho)$ along powers of two. The upper certificate requires the grid **maximum**, or a certified upper bound on it. The value of any single grid labeling gives a lower bound.

对每个固定的 $\rho$，网格最优值从下方单调收敛到一般可测分割的最优值。若存在严格优于正四面体的可测分割，某个有限网格上必有严格优于它的等体积标记。反过来，在若干有限网格上找不到反例，仍不足以证明原猜想。

## 推导 / Proof

**1. Fractional labels on the cells.** For any balanced partition $A_i$, put $p_{ui}=N\gamma_3(A_i\cap Q_u)$. The row sums are 1 and the column sums are $N/4$. Write $W_{uv}=\Pr(X\in Q_u,Y\in Q_v)$. Independently redraw $X,Y$ in their respective cells from the conditional standard Gaussian measures. The agreement probability after both redraws is
$$
 F(p)=\sum_{i=1}^4 p_{\bullet i}^{\mathsf T}W p_{\bullet i}.
$$
For the Ornstein–Uhlenbeck operator $T_t f(x)=\mathbf E[f(tx+\sqrt{1-t^2}G)]$, $W$ is the Gram matrix of $T_{\sqrt{\rho}}1_{Q_u}$ in Gaussian $L^2$. Thus $F$ is convex. Every feasible $p$ is a convex combination of deterministic balanced assignments. Indeed, replace each column by $N/4$ identical columns of size $4p_{\bullet i}/N$ to obtain a doubly stochastic $N\times N$ matrix. Decompose it into permutation matrices and merge the column groups back. Convexity gives $F(p)\le H_m(\rho)$.

按网格记录原分割中各标签的体积比例。高斯半群的半群性质使离散二次型半正定；把每一列等分成 $N/4$ 列后可用双随机矩阵的排列分解。由此，网格上的随机标签不会比某个确定性的平衡标记更优。

**2. Distributional cost of redrawing.** Let $J$ be the cell-redrawing kernel. For one redraw on the first coordinate of the pair, couple $X,X'$ conditionally independently in the same cell. Their joint law is exchangeable. The total variation change of the pair is at most
$$
 \mathbf E\,d_{\rm TV}\big(N(\rho X,\sigma^2I),N(\rho X',\sigma^2I)\big)
 =\mathbf E\left[2\Phi\!\left(\frac{\rho\|X-X'\|}{2\sigma}\right)-1\right].
$$
Indeed, conditional on $X'$, the original Gaussian transition from $X'$ is compared to a mixture of transitions from $X$ in the same cell. The exact Gaussian TV formula follows by cutting at the perpendicular bisector of the two means. For the second redraw the same bound follows by symmetry and contraction of TV under the first redraw. The displayed function of distance is increasing and concave on the positive half-line. Conditional independence gives $\mathbf E\|X-X'\|^2=6e_m$, where $e_m=\mathbf E\operatorname{Var}(G\mid I(G))$ in one coordinate. Integration of $x\varphi(x)$ gives the stated closed form. Jensen and $2\Phi(t)-1\le\sqrt{2/\pi}\,t$ give the bounds. Total variation controls the agreement event for every labeling. The dyadic grids are nested, and conditional expectations of $G$ on the one-dimensional grids converge to $G$ in $L^2$, giving $e_m\to0$.

逐次在原网格单元内重采样两个向量。给定同一单元的两次取值，所需的距离界化为两个同协方差高斯分布之间的全变差。两步误差相加，再利用一维条件方差的精确公式即可。这个误差界在 $\rho$ 趋近 1 时变差，只保证对固定 $\rho<1$ 的收敛。

**3. Explicit matrix entries.** The three coordinate pairs are independent. The exact weights to be enclosed for a certified finite search are
$$
 W_{uv}=\prod_{h=1}^3D_{u_hv_h},\quad
 D_{ab}=\int_{I_a}\varphi(x)
 \left[\Phi\!\left(\frac{q_b-\rho x}{\sigma}\right)-
 \Phi\!\left(\frac{q_{b-1}-\rho x}{\sigma}\right)\right]dx.
$$
Each entry uses only one-dimensional normal probabilities and integrals. A strict gap survives rational perturbation of $\rho$, by continuity of the joint Gaussian law in TV at any interior parameter (also for the fixed tetrahedral labeling). Thus a search over dyadic grids and rational correlations detects any strict counterexample in principle. The number of balanced assignments grows rapidly, so convergence alone does not provide a feasible cost bound for such a search.

## 最粗网格的完整解 / Complete solution on the octant grid

For $m=2$, set $p=1-\arccos(\rho)/\pi$ and $q=1-p$. Each balanced partition is an unordered perfect matching of the eight octants. Conditional on the octant of $X$, the probability of the same octant for $Y$ is $p^3$; the probability of its matched partner at Hamming distance $d$ is $p^{3-d}q^d$. This follows by the planar angle formula for one Gaussian sign and coordinate independence. Since $p>q$, an optimum pairs only neighbors. Parallel cube edges realize this, giving
$$
                    H_2(\rho)=p^3+p^2q=p^2.
$$
Exhausting the 105 perfect matchings gives nine maximizers. The runner-up has distances $(1,1,1,3)$ and lies precisely $q(2p-1)/4$ below the optimum. To check this for all $\rho$, compare its single loss $p^2q-q^3$ to two losses of size at least $p^2q-pq^2$; their difference is $q(p-q)^2>0$ in the direction of the two losses. A single distance-two edge with three distance-one edges is impossible since opposite bipartition classes of the cube have equal size. The runner-up pattern occurs in eight matchings. For $\rho=1/2$, the optimum is $4/9$ and the runner-up is $5/12$.

最粗网格有 105 个无标号等分割，恰有 9 个达到最大值。把立方体的八个顶点两两匹配，而且每一对均沿立方体的一条棱，即为全部最优解。此结论只用于在每个卦限内标签恒定的分割。精确计数与若干有理数检验可用标准库脚本复核。

From this conjecture's directory, run `python3 experiments/check_octant_grid.py`. No third-party libraries are needed.

## 四分位网格的十亿种等变分割 / One billion equivariant quartile-grid rules

Fix $\rho=1/2$ and $m=4$. Let $V$ be the four-element group of sign flips on an even number of coordinates. Identify the labels with this group and require $\ell(vx)=v\ell(x)$ for $v\in V$. Each orbit of grid cells has precisely four members receiving distinct labels, so every such partition is balanced. The 16 orbits are indexed by the three bits indicating inner or outer absolute-coordinate bins and the parity of the coordinate signs. A labeling picks an arbitrary offset $c_i\in V$ on each orbit. Fixing the common translation of all labels gives $4^{15}=1,073,741,824$ cases.

Let $B$ be the maximum among these cases. The certificate yields
$$
  {557256008037\over1250000000000}\ \le B\le\
  {17835854371327\over40000000000000}<0.445897 .
$$
The first six tetrahedral Hermite levels certified in [Product-Partitions.md](paper/Product-Partitions.md) give $S_T(1/2)>0.45967546875$. Thus every partition in this finite family has a strict deficit greater than $0.01377$. This result concerns a symmetry class on the 64-cell grid; the bound on $B$ is not an upper bound on $H_4$.

**Certificate.** The one-coordinate cell moments are $h_{an}=\int_{I_a}\mathrm{He}_n(x)\varphi(x)\,dx$. For $n>0$ these are differences of $\varphi\,\mathrm{He}_{n-1}$ at the two endpoints. The degree-zero moments are exactly $1/4$. Evaluate the matrix with entries $\sum_{n=0}^{12}2^{-n}h_{an}h_{bn}/n!$ and take its threefold tensor product. This keeps exactly the tensor-Hermite modes with each index at most 12. The omitted modes have total degree at least 13. Since the four centered indicators have total squared norm $3/4$, the true stability exceeds this truncated energy by at most $(3/4)\,2^{-13}$. The local script encloses the quartile and the Gaussian densities by alternating series with rational endpoints and rounds matrix weights outwards.

The upper endpoint is certified by branch-and-bound. For an orbit pair $(i,j)$, summing over its $4\times4$ cell pairs gives a term that depends only on $c_i-c_j$ in $V$. At each partially assigned node the upper bound adds the exact contributions for assigned pairs, the maximum combined contribution from all assigned orbits to each free orbit, and independent maxima over remaining free pairs. Every omitted subtree is bounded by the best feasible value of the rounded upper problem. The search visits 650 nodes. A direct enumeration of $3^8=6561$ choices gives the lower endpoint, since even-sign cells may retain their input label while each odd-sign cell flips one of three bits depending on its three magnitude bins.

取 $\rho=1/2$，把每条坐标轴按四分位点划开。若偶数个坐标同时变号时标签也按同样的规则变换，就得到自动四等分的一族候选。去掉共同的标签平移，有 1,073,741,824 种选择。它们的最大同标签概率小于 0.445897，而正四面体大于 0.45967546875。证书对高斯积分作向外取整，并对所有高阶 Hermite 项统一控制余项。上述差距对这整族候选严格成立。完整四分位网格后来也得到全正相关系数严格比较，见[不带对称性限制的证明](Unrestricted-Quartile-Grid.md)。

Run `python3 experiments/check_quartile_maps.py` alongside the bundled `experiments/check_product.py` interval arithmetic.

### 整段相关系数的推广 / Extension to a correlation interval

Every one of the $4^{15}$ cases above has strictly smaller agreement than the regular tetrahedron throughout $0<r\le 11/20$, where $r$ denotes the correlation. Write the Hermite expansion as $S_A(r)=1/4+\sum_{k\ge1}a_k r^k$ with $a_k\ge0$ and $\sum_{k\ge1}a_k=3/4$. Let $U=17835854371327/40000000000000$ denote the preceding upper bound at $r=1/2$. The same orbit calculation for the first Hermite level gives
$$
 a_1\le A={82150073611\over250000000000}<0.328601 .
$$
For cells $u,v$ its matrix entries are $\sum_{j=1}^3 h_{u_j,1}h_{v_j,1}/256$ because each of the other four zero-degree factors equals $1/4$. This bound takes 466 branch-and-bound nodes.

For $0<r\le1/2$, positivity of the Hermite coefficients gives
$$
 S_A(r)\le 1/4+A(r-2r^2)+4r^2(U-1/4).
$$
The difference between the tetrahedral minorant $1/4+0.35320r+0.10132r^2$ and this upper bound, divided by $r$, is affine. It is positive both at $r=0$ by $0.35320>A$ and at $r=1/2$ by $1/4+0.35320/2+0.10132/4>U$.

For $1/2\le r\le11/20$, the elementary inequalities $k r^{k-1}\le2r$ for all $k\ge1$ give $S'_A(r)\le(3/2)r$. Hence $S_A(r)\le U+(3/4)(r^2-1/4)$. Let $P_6$ be the degree-six rational tetrahedral minorant from [Product-Partitions.md](paper/Product-Partitions.md). Its derivative increases and $P'_6(11/20)<3/4$. The difference $P_6(r)-U-(3/4)(r^2-1/4)$ is decreasing; it remains greater than $0.00050$ at the right endpoint. Both endpoint inequalities are checked using rational arithmetic in the script.

用同一程序可把所有候选的第一阶 Hermite 系数限制在 $0.328601$ 以下。结合 $\rho=1/2$ 的严格上界与各阶系数的非负性，便能连续地排除整段 $0<\rho\le 11/20$，无需在每个相关系数上分别搜索。

## 固定网格在大相关系数处的表现 / A fixed grid near perfect correlation

对任何固定的有限三维分位数网格，存在依赖网格的 $\rho_m<1$，使其中**全部**平衡标记在 $\rho_m<\rho<1$ 时严格输给正四面体。理由是每个这样的分割都具有有限高斯周长，它的界面只来自三个法向方向；正四面体的六个界面有六个不同的无向法向，不可能相差零测集而重合。Milman–Neeman 的唯一性定理因此给出严格的高斯周长差。固定分割的短时间噪声敏感度一阶项与周长成正比，这个严格差对充分接近 1 的相关系数保持。有限个标记取最大的阈值即可。此论证不给出随网格加密的一致阈值。[周长定理](https://annals.math.princeton.edu/2022/195-1/p02) · [周长与噪声稳定性的极限关系，§1.2](https://link.springer.com/article/10.1007/s00526-026-03408-z)

For each fixed finite quantile grid, every balanced labeling has finite Gaussian perimeter. Its interfaces use at most three unoriented normals, while the regular tetrahedral partition has six. By uniqueness in the Gaussian multi-bubble theorem, every grid labeling has strictly larger perimeter. The small-noise asymptotic for each fixed partition transfers this to a strict stability comparison sufficiently close to correlation one. Finiteness permits taking a common threshold for that particular grid. These thresholds need not be uniform across grids.
