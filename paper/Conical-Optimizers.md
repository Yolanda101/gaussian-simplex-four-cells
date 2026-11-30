# 原点锥极值者的分类 / Classification of conical global maximizers

## 中文

**命题。** 固定 $d\ge3$、$0<\rho<1$，令 $T$ 为标准四面体分区。若一个四等分可测分区 $A$ 在所有四等分中达到高斯噪声稳定性的全局最大值，并且其单元在相差零测集的意义下为原点锥，则 $A$ 是 $T$ 的正交像，允许重标。这里“原点锥”仅要求正数伸缩不变，可没有凸性或光滑性。因此，固定 $(d,\rho)$ 后，原猜想的上界成立，当且仅当至少存在一个可选为原点锥的全局最大化分区。全局最大化分区的存在性见 Heilman–Tarter 的引理 2.3。此命题留下的任务是证明某个最大化分区具有伸缩不变性。它也没有解决仅在所有锥形竞争者中最大化的问题，因为证明用到了任意等质量变分。[Heilman–Tarter, arXiv v2](https://arxiv.org/pdf/2011.05583)

**1. 有效空间由质心张成。** 设 $m_i=\int_{A_i} x\,d\gamma_d$ 以及 $E=\mathrm{span}\{m_1,m_2,m_3,m_4\}$，记 $q=\dim E\le3$，其中 $\sum_i m_i=0$。Heilman–Tarter 定理 1.9 的证明比其降至三维的陈述更精确。该文式 (38) 表明，对于使每个单元的一阶体积变化为零的平移方向 $v$，每个界面的法向与 $v$ 几乎处处垂直。该体积变化正是

$$
\left.\frac{d}{dt}\gamma_d(A_i+tv)\right|_{t=0}=-\langle v,m_i\rangle.
$$

因此全部允许方向恰为 $E^\perp$。沿该空间一组基向量的分布导数均为零，故每个单元几乎处处是 $B_i\times E^\perp$。这是该文式 (38) 后的柱集结论，取其平移核的完整空间。若 $A_i$ 是锥，则对每个固定 $t>0$，由 Fubini 定理，$tB_i=B_i$ 在 $E$ 上几乎处处成立。取 $B_i$ 的勒贝格密度一点代表，因为伸缩保持密度一，此代表对所有正伸缩同时不变。剩余零测集可统一归入一个单元。于是有效空间中的分区仍为锥，质量和稳定性均保持。在 $q\le1$ 时，原点以外至多有两个正测度射线方向，无法分成四个正测度锥。[Heilman–Tarter, §6, (37)–(38), arXiv v2, p. 24](https://arxiv.org/pdf/2011.05583#page=24)

**2. 从 OU 得分读出线性得分。** 现在在 $E$ 中工作，以 $A_i$ 表示投影后的锥。令 $Q_i=T_\rho 1_{A_i}$，其中 $T_\rho f(x)=\mathbb E f(\rho x+\sqrt{1-\rho^2}Z)$。对每对 $i\ne j$ 有

$$
\operatorname*{ess\,inf}_{A_i}(Q_i-Q_j)\ \ge\ \operatorname*{ess\,sup}_{A_j}(Q_i-Q_j). \tag{1}
$$

若 (1) 失败，就能从 $A_i$ 和 $A_j$ 中分别选出等正高斯测度的两组点，使前者的得分差严格低于后者，并将两组互换。高斯测度无原子保证可以使两组质量完全相等。以 $e_k$ 记每个指标函数的改变量，目标增量为 $2\sum_k\langle e_k,Q_k\rangle+\sum_k\langle e_k,T_\rho e_k\rangle$。第一项严格正，第二项非负，因为 $T_\rho=T_{\sqrt\rho}^2$ 且 $T_{\sqrt\rho}$ 自伴。该变分在原空间可作柱状延拓，故与全局最大化矛盾。

每个正测度锥在原点的每个邻域中都有正测度，而 $Q_i$ 连续且 $Q_i(0)=1/4$。因此 (1) 两边同为零，在 $A_i$ 上几乎处处有 $Q_i\ge Q_j$。沿几乎所有属于 $A_i$ 的方向，此不等式对几乎所有半径成立，连续性使其对所有正半径成立。对平滑高斯密度求导，再用锥的伸缩不变性，得

$$
\nabla Q_i(0)=\frac{\rho}{\sqrt{1-\rho^2}}m_i.
$$

沿这些射线在原点取单侧导数，便得到 $A_i\subseteq\{x:\langle m_i,x\rangle\ge\langle m_j,x\rangle\;\forall j\}$，允许零测例外。

**3. 排除质心重合。** 若 $q=3$，四质心具有三维仿射张成空间，因为它们张成 $E$ 且均值为零。因此它们两两相异。若 $q=2$ 而有重合质心，则恰有三个不同质心且不共线。重复质心对应两个单元，总质量为 $1/2$。按第 2 步，这两个单元的并集包含在三角形对应顶点的外法锥内。其张角为 $\pi$ 减去该顶点的内角，严格小于 $\pi$，故标准平面高斯测度严格小于 $1/2$，矛盾。

**4. 分类与等价性。** 质心既然两两不同，线性得分的平局仅发生在有限个零测超平面上。因四个单元覆盖全空间，第 2 步的包含关系给出几乎处处相等。现可应用四等质量齐次线性评分的严格比较。秩二时只能形成四个正交象限，柱状延拓后的稳定性严格低于 $T$。秩三时仅正四面体达到该类上界。由于 $T$ 本身也是原问题的竞争者，全局极值只能落在等号情形。反向推论直接成立：若目标上界成立，$T$ 本身就是一个锥形全局最大化分区。[齐次线性评分的比较及秩二极限](../Disphenoid.md)

## English

**Proposition.** Fix $d\ge3$ and $0<\rho<1$. If a global maximizer among all equal-mass four-cell Gaussian partitions has representatives invariant under all positive dilations about the origin, then it is the regular tetrahedral partition $T$, up to an orthogonal map, relabeling and null sets. Thus the proposed upper bound at these parameters is equivalent to the existence of at least one conical global maximizer. Existence of a global maximizer follows from Heilman–Tarter, Lemma 2.3. Proving that some maximizer has the dilation symmetry remains open. The argument uses competitors obtained by arbitrary equal-mass exchanges and therefore does not classify maximizers of the optimization restricted to cones. [Heilman–Tarter, arXiv v2](https://arxiv.org/pdf/2011.05583)

**Proof.** Put $m_i=\int_{A_i}x\,d\gamma_d$ and $E=\mathrm{span}\{m_i\}$. Since $\sum_i m_i=0$, its dimension $q$ is at most three. The derivative of the volume of $A_i+tv$ at zero is $-\langle v,m_i\rangle$, by differentiating the translated Gaussian density. In the proof of Theorem 1.9, Heilman and Tarter show that every translation direction preserving all volumes to first order is tangent to every interface almost everywhere. Consequently the distributional derivatives of each indicator vanish along $E^\perp$ and $A_i=B_i\times E^\perp$ up to null sets. Conicality of $A_i$ gives $tB_i=B_i$ almost everywhere by Fubini for every fixed $t>0$. Taking the points of Lebesgue density one gives a representative invariant under all $t>0$ simultaneously, because the density-one operator commutes with every dilation. The leftover null set can be assigned to one cell. The projected partition has the same masses and objective. Four positive-mass cones require $q\ge2$, since a line has only two open rays. [Heilman–Tarter, §6, (37)–(38), arXiv v2, p. 24](https://arxiv.org/pdf/2011.05583#page=24)

Work on $E$ and write $Q_i=T_\rho 1_{B_i}$. For any two labels $i,j$, inequality (1) holds with $B_i,B_j$. Otherwise one can swap equal positive masses from two subsets strictly separated in the reverse score order. The change $e_k$ in each indicator contributes $2\sum_k\langle e_k,Q_k\rangle>0$ to the linear term. The quadratic term is $\sum_k\|T_{\sqrt\rho}e_k\|_2^2\ge0$. This produces a strict improvement and lifts to a competitor in the original dimension. Every cone has positive measure in every neighborhood of zero and $Q_i(0)=1/4$ for every $i$. Continuity now forces both sides of (1) to be zero. On almost every winning ray, $Q_i(ru)\ge Q_j(ru)$ first holds for almost every $r$ by Fubini, then for every $r>0$ by continuity. Gaussian differentiation at zero gives $\nabla Q_i(0)=\rho m_i/\sqrt{1-\rho^2}$, using conicality. Taking the right derivative along the ray yields $\langle m_i,u\rangle\ge\langle m_j,u\rangle$ for every $j$.

If $q=3$, the four centroids are affinely independent because their affine hull contains their mean zero and has dimension three. If $q=2$ and two centroids coincide, there are exactly three distinct, noncollinear centroids. The two cells sharing a centroid have combined measure $1/2$, yet they lie in the outer normal cone of the corresponding triangle vertex by the linear inequalities just proved. The cone has angle strictly less than $\pi$ and hence measure less than $1/2$, a contradiction. The centroids are therefore pairwise distinct in every possible rank. Ties for their linear scores have measure zero, so the cells agree almost everywhere with the four winning regions of these homogeneous scores. The strict homogeneous-score comparison excludes the rank-two quadrant partition in $d\ge3$ and forces equality only for $T$ in rank three. Conversely, if the proposed upper bound holds then $T$ itself supplies a conical global maximizer. [Homogeneous-score comparison and rank-two limit](../Disphenoid.md)
