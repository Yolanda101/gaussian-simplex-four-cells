# 伸缩极限与复现 / Tangent partitions and recurrence under dilation

## 中文

固定 $d\ge3$ 和 $0<\rho<1$，设 $A=(A_1,\ldots,A_4)$ 是一个四等分全局最大化分区，$a$ 是其标签函数。本节给出关于一般可测极值者的结论，以及一个与原猜想等价的标量条件。

**切向分区定理。** 在每个固定点 $z\in\mathbb R^d$ 都有唯一的可测原点锥分区 $B^z$（允许部分标签为空，唯一性忽略零测集），使 $x\mapsto a(z+tx)$ 当 $t\downarrow0$ 时在每个有界球上依勒贝格测度、同时在全空间依标准高斯测度收敛到 $B^z$ 的标签。下面的证明还给出依赖该点和极值者的局部收敛速率。

**证明。** 记 $Q_i=T_\rho 1_{A_i}$。称标签 $i$ 在 $z$ 处出现，若 $A_i$ 在 $z$ 的每个邻域都有正测度，令 $I$ 为这些标签的集合。由于标签有限，某个 $z$ 的开邻域几乎处处只含 $I$ 中的标签。若 $|I|=1$，结论即得。对于 $i,j\in I$，全局等质量交换给出

$$
\operatorname*{ess\,inf}_{A_i}(Q_i-Q_j)\ge \operatorname*{ess\,sup}_{A_j}(Q_i-Q_j).
$$

交换论证使用 $T_\rho=T_{\sqrt\rho}^2$ 的正半定性，详见[锥形极值者分类，第 2 步](Conical-Optimizers.md)。两格均在 $z$ 处出现，连续性迫使上式两边都等于 $Q_i(z)-Q_j(z)$。故在上述邻域，标签几乎处处最大化有限个得分 $Q_i(x)-Q_i(z)$，其中 $i\in I$。这里允许 $Q_i(z)$ 随标签变化。

每个 $Q_i$ 都实解析。事实上，将高斯卷积写为复自变量的积分后，任意紧复邻域上的被积函数绝对值均有可积的高斯控制。对 $i\ne j$，$Q_i-Q_j$ 不可能是常数，因为在 Hermite 基下 $T_\rho$ 的第 $n$ 阶特征值为 $\rho^n>0$，而 $1_{A_i}-1_{A_j}$ 不是常数。令 $H_{ij}(x)$ 为

$$
(Q_i-Q_j)(z+x)-(Q_i-Q_j)(z)
$$

在 $x=0$ 的首个非零齐次 Taylor 多项式，次数为 $m_{ij}\ge1$。有限个非零多项式的零集之并是零测集。对其外任意 $x$，当 $t>0$ 足够小时，每对中心化得分之差在 $z+tx$ 的符号等于 $H_{ij}(x)$ 的符号。于是比较结果给出一致的严格全序。胜者只取决于方向，因为各 $H_{ij}$ 齐次。这定义了 $B^z$，可在例外的锥形零集上任意指定一个标签。选取邻域内逐点最大得分的代表后，标签沿几乎每条射线对所有充分小的正半径恒定。对任意代表，固定 $t$ 的伸缩都保留零测性，所以支配收敛给出所述两种依测度收敛。解析性在这里施加于平滑得分，原分区不需要先验界面正则性。

**局部速率。** 若 $|I|\ge2$，取 $M=\max_{i\ne j\in I}m_{ij}$。在每个固定球 $\|x\|\le R$ 内，错误标签的勒贝格测度是 $O_{A,z,R,\rho}(t^{1/M})$。具体地，第 $i,j$ 对的归一化 Taylor 余项在球内至多 $C_Rt$；该对可能误判只在 $|H_{ij}(x)|\le C_Rt$ 上。对任意非零 $m$ 次齐次多项式 $H$，选单位向量 $v$ 使 $H(v)\ne0$。沿每条平行于 $v$ 的直线，$s\mapsto H(y+sv)$ 都是首项系数 $H(v)$ 的 $m$ 次多项式。若其绝对值至多 $\varepsilon$，则 $s$ 与某个复根的距离至多 $(\varepsilon/|H(v)|)^{1/m}$。逐线积分给出球内次水平集测度 $O_{H,R}(\varepsilon^{1/m})$。对有限个标签对求和即得。指数随首项退化程度而变，本估计没有给出对所有极值者一致的 $M$。

**从复现到刚性。** 令 $a_t(x)=a(tx)$，$b$ 为 $B^0$ 的标签，$X\sim\gamma_d$。由上述定理得到确切极限

$$
\lim_{t\downarrow0}\Pr(a_t(X)\ne a(X))=\Pr(b(X)\ne a(X)).
$$

若有 $t_n\downarrow0$ 使左侧沿该列趋于零，则 $A=B^0$ 几乎处处；由[锥形极值者分类](Conical-Optimizers.md)可知 $A$ 是正四面体。结论也允许随 $n$ 采用不同的正交变换与重标：若 $\Pr(a(t_nR_nX)\ne\pi_n(a(X)))\to0$，用 $O(d)$ 的紧性取 $R_n\to R$ 的子列并固定重标，得到 $\pi\circ a=b\circ R$ 几乎处处。这里用到高斯旋转在 $L^1$ 上的强连续性，由有界连续函数的稠密性得到。特别地，任何在单一离散相似变换 $x\mapsto cRx$（$0<c<1$）下重现标签、允许固定重标的全局极值者都是正四面体；只须迭代该变换。

**只比较质量与目标值。** 写 $A_t=(t^{-1}A_i)_i$。只要一个全局极值者与某列 $t_n\downarrow0$ 满足

$$
\gamma_d(t_n^{-1}A_i)\longrightarrow 1/4\quad(1\le i\le4),\qquad
\liminf_n S_\rho(A_{t_n})\ge S_\rho(A),
$$

就能证明固定 $(d,\rho)$ 处的原上界。理由是切向分区 $B^0$ 继承极限质量，且各指标的高斯 $L^1$ 收敛使稳定性收敛（两份观察中任一标签变化的概率至多为单份变化概率的两倍）。因此 $B^0$ 是锥形的全局极值者，分类定理给出 $B^0=T$ 到正交变换与重标。这个标量条件对原上界也是必要的：若上界成立，取 $A=T$ 即可。现有推导仅证明这种等价性。任意极值者的切向分区可能损失标签或者损失稳定性，尚需从最优性证明至少存在一个满足这两项条件的极值者。

## English

Fix $d\ge3$, $0<\rho<1$, and a globally maximizing balanced measurable partition $A$ with label function $a$. For every fixed $z$, there is a unique conical partition $B^z$, up to null sets, such that $a(z+t\,\cdot)$ converges to its labels as $t\downarrow0$, both in local Lebesgue measure and in Gaussian measure on the full space. A tangent partition may have empty labels.

**Construction.** Let $I$ contain those labels having positive measure in every neighborhood of $z$. In a sufficiently small neighborhood the other labels occupy a null set. If $I$ is a singleton the claim follows at once. For any $i,j\in I$, swapping equal masses between cells gives the essential-infimum versus essential-supremum inequality displayed above. Indeed, a swap that increases the linearized objective also increases the full objective, since the quadratic remainder is nonnegative. Both essential bounds equal $(Q_i-Q_j)(z)$ by continuity and positive mass of both cells arbitrarily close to $z$, where $Q_i=T_\rho1_{A_i}$. Consequently $a$ almost everywhere maximizes $Q_i(x)-Q_i(z)$ over $i\in I$ near $z$. [Equal-mass exchange argument](Conical-Optimizers.md)

Gaussian convolution extends the scores to entire functions by Gaussian domination on compact subsets of the complex domain. No $Q_i-Q_j$ is constant for distinct positive-mass cells, since all Hermite multipliers $\rho^n$ are positive. Denote the first nonconstant homogeneous Taylor term of $Q_i-Q_j$ at $z$ by $H_{ij}$ and its degree by $m_{ij}$. Off the union of the zero sets of those nonzero polynomials, their signs determine the strict order of the centered scores at $z+tx$ for all sufficiently small $t>0$. For each fixed ray the comparisons are consistent, since they agree with the order of actual scores for small $t$. The winning label is invariant under positive dilations of $x$. This constructs the conical tangent. For the score-maximizing representative the labels converge pointwise away from the exceptional set. Other representatives differ on a null set for each fixed dilation, so dominated convergence yields the same limits in measure.

**Rate on bounded balls.** For at least two active labels set $M=\max_{i\ne j\in I}m_{ij}$. On $\|x\|\le R$ the normalized remainder after the leading homogeneous term is $O_{A,z,R,\rho}(t)$. Disagreement therefore requires $|H_{ij}(x)|\le C_Rt$ for some pair. Given a homogeneous polynomial $H$ of degree $m$ choose a unit vector $v$ with $H(v)\ne0$. On each line parallel to $v$ the univariate polynomial has leading coefficient $H(v)$. Its $\varepsilon$-sublevel set lies within $(\varepsilon/|H(v)|)^{1/m}$ of its $m$ complex roots. Integrating over lines meeting the ball and summing over pairs gives local disagreement measure $O_{A,z,R,\rho}(t^{1/M})$. The order $M$ is specific to the scores at the given point.

**Rigidity from recurrence.** For $a_t(x)=a(tx)$ and the tangent label $b$ at zero, the mismatch probability with $a$ tends to $\Pr(b(X)\ne a(X))$. If it vanishes along one sequence $t_n\downarrow0$, the original partition agrees with a cone and the conical maximizer classification forces it to be tetrahedral. More generally, suppose $\Pr(a(t_n R_n X)\ne\pi_n(a(X)))\to0$ for orthogonal $R_n$ and permutations $\pi_n$. Pass to a subsequence with $R_n\to R$ and constant $\pi_n=\pi$. Gaussian rotation invariance controls the mismatch with $b(R_nX)$, and strong continuity of rotations in Gaussian $L^1$ gives $\pi\circ a=b\circ R$ almost everywhere. Iterating a single contraction $x\mapsto cRx$, $0<c<1$, handles exact discrete-scale invariance allowing a rotation and a relabeling. [Classification of conical global maximizers](Conical-Optimizers.md)

**A scalar criterion for the full upper bound.** It suffices that one global maximizer and one shrinking sequence satisfy the two displayed limits for the four masses and for the agreement probability. The tangent is then balanced. Since changing either observed label can change agreement, the absolute difference of the two agreement probabilities is at most twice the one-point mismatch probability. The tangent therefore attains the global maximum and, being conical, must be tetrahedral. Conversely, whenever the proposed upper bound holds, $A=T$ meets the criterion. Shape recurrence forces identification of the original maximizer; scalar recurrence only needs identification of its tangent to establish the upper bound. Establishing scalar recurrence for at least one maximizer at every correlation is the unresolved step.

## 有限正尺度的等号聚点 / Accumulation of exact maximizers at a positive scale

**命题。** 若某个可测四分区 $A$ 在无穷多个互异尺度 $t$ 上的 $A_t$ 都是平衡全局极值者，且这些尺度在 $(0,\infty)$ 内有聚点，则 $A$ 本身是正四面体分区，到正交变换与重标。

**证明。** 四个单元质量及 $S_\rho(A_t)$ 都是 $t>0$ 的实解析函数。换元后，对单元或同标签事件的固定区域积分，密度为常数乘 $\lambda^{k/2}\exp(-\lambda P/2)$，其中 $\lambda=t^{-2}$，$P$ 为正定二次型，$k=d$ 或 $2d$。这些积分在 $\mathrm{Re}\,\lambda>0$ 全纯。恒等定理说明每个 $A_t$ 都平衡并达到同一最大值。令 $p_{ij}=\Pr(a(X)=i,\ a(\rho X)=j)$。因 $A$ 与 $A_\rho$ 都平衡，该矩阵的行和与列和均为 $1/4$。若非对角项中有正数，则在去掉自环的正权有向边中存在一条有向环。

记 $\sigma=\sqrt{1-\rho^2}$。对环上每条边 $i\to j$，转移集合 $\{x:a(x)=i,\ a(\rho x)=j\}$ 有正测度。在其中几乎处处有

$$
T_\rho 1_{(A_t)_j}(x/t)=\mathbb E1_{A_j}(\rho x+t\sigma Z)\longrightarrow1,
\qquad T_\rho 1_{(A_t)_i}(x/t)\longrightarrow0 .
$$

这是高斯近似恒等核在勒贝格点的收敛。因此对所有充分小的 $t$，每条边都有正测度点 $x/t$，其标签为 $i$，而改到 $j$ 的得分增益大于 $1/2$。在每条边上任选等正高斯测度的子集，沿简单有向环重新分配，四质量保持。线性增益严格为正，正半定二次余项非负，这与 $A_t$ 的最优性矛盾。故 $a(\rho x)=a(x)$ 几乎处处；迭代并用前述伸缩复现结论即得命题。

**Proposition.** Suppose $A_t$ is a balanced global maximizer for infinitely many distinct $t$ accumulating at a point of $(0,\infty)$. Then $A$ itself is tetrahedral up to orthogonal maps and relabeling. To prove this, put $\lambda=t^{-2}$. Each mass and the agreement probability are integrals over fixed sets of a constant times $\lambda^{k/2}\exp(-\lambda P/2)$, where $P$ is positive definite and $k=d$ or $2d$. They are holomorphic for $\mathrm{Re}\,\lambda>0$, so the identity theorem makes all these quantities constant at every scale. In particular the labels $a(X)$ and $a(\rho X)$ are both uniform. If their transition matrix has a positive off-diagonal entry, the off-diagonal positive flow contains a directed cycle because inflow equals outflow at every vertex. For any edge $i\to j$ of a simple such cycle, the displayed approximate-identity limits hold almost everywhere on its positive-measure transition set. Thus, for all sufficiently small $t$, at a positive-measure set of points $x/t$ reassignment from $i$ to $j$ gains more than $1/2$ in OU score. Select the same positive Gaussian mass on each edge and cycle the labels. This preserves all masses and strictly improves the objective because its quadratic remainder is nonnegative. Hence the transition matrix is diagonal and $a(\rho x)=a(x)$ almost everywhere. Discrete-scale rigidity identifies $A$.

**趋零的精确等号尺度。** 另设 $A$ 本身平衡，某列 $t_n\downarrow0$ 的 $A_{t_n}$ 都是平衡全局极值者。则仍有 $A=T$ 到对称变换。取其中一个极值者的切向分区，即得 $A$ 在零点的唯一切向分区 $B$，因为更换初始尺度仅是将 $t$ 乘固定常数。沿 $t_n$ 的质量极限给出 $B$ 平衡。先前的近似恒等核与沿环交换适用于这列精确极值者，说明 $a(x)\to a(\rho x)$ 的非对角正测转移图无有向环，无需先假定 $A_\rho$ 平衡。选取图的严格拓扑序 $r$。则 $r(a(\rho^k X))$ 随 $k$ 几乎处处非减，并依测度趋于 $r(b(X))$。它有界，且 $a(X)$ 与 $b(X)$ 均匀，故其期望从起点到极限相等，每一步只能不变。于是 $a(\rho x)=a(x)$ 几乎处处，并且 $A=B$。任取 $A_{t_n}$ 即得这个锥形分区是全局极值者，应用分类即可。

**Exact maximizing scales tending to zero.** Suppose $A$ is balanced and $A_{t_n}$ are balanced global maximizers for $t_n\downarrow0$. One such maximizing copy has a conical tangent at zero, so $A$ has the same tangent $B$ by a fixed change of scale. Its masses are uniform by convergence along $t_n$. The preceding cycle exchange on the maximizing copies excludes every directed cycle of nontrivial positive-measure transitions $a(x)\to a(\rho x)$. Choose a strict topological order $r$ for that directed graph. Then $r(a(\rho^kX))$ is almost surely nondecreasing with $k$ and converges in probability to $r(b(X))$. Its initial and limiting expectations coincide because both label distributions are uniform. All steps are therefore almost surely equal. Discrete scaling and tangent convergence give $A=B$; any maximizing copy now identifies this cone as tetrahedral.

**Relation to the variational literature.** Heilman–Tarter's translation argument classifies inactive directions of global maximizers. Heilman's hyperstability theorem obtains dilation invariance from an additional mixed stationarity condition and classifies maximizers satisfying it for $m=3,4$. The tangent argument above uses ordinary equal-mass swaps. Its extra global input is recurrence under shrinking scales. [Heilman–Tarter, §6](https://arxiv.org/pdf/2011.05583#page=24) · [Heilman, Theorem 1.5 and Lemma 8.2](https://arxiv.org/pdf/2209.11216)
