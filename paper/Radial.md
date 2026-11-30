# 随半径和附加坐标变化的线性评分 / Linear scores varying with radius and auxiliary coordinates

## 中文

**定理。** 设 $d\ge3$，$q\ge0$，$(X,Z),(Y,W)$ 是 $\mathbb R^d\times\mathbb R^q$ 中的标准联合高斯噪声对，两份输入之间的协方差为 $\rho I$，其中 $0<\rho<1$。给定 $\theta=(|X|,Z)$，用四个依赖 $\theta$ 的向量对 $X/|X|$ 作齐次线性评分，最大得分决定标签。要求评分向量依赖可测，且对几乎每个 $\theta$，球面均匀方向的胜者几乎处处唯一，四个胜率均为 $1/4$。对第二份输入使用同一规则。那么，一个固定正四面体分割使同标签概率最大。等号当且仅当几乎每个参数对应同一个带标签的正四面体分割（忽略球面零测集）。规则允许改变权重、旋转、承载评分的三维子空间以及标签排列。

**问题的边界。** 一般猜想只要求四块的总高斯质量相等，也允许每个方向截面有任意可测形状。这里的逐截面平衡和线性评分是额外假设。

### 1. 固定半径对的球面核

记 $\sigma$ 为 $S^{d-1}$ 上的均匀概率测度。给定 $\theta=(r,z),\phi=(s,w)$，两个方向相对于 $\sigma\otimes\sigma$ 的密度为
$$
k_\lambda(x,y)=\frac{e^{\lambda x\cdot y}}{Z_d(\lambda)},\qquad
\lambda=\frac{\rho rs}{1-\rho^2},\qquad
Z_d(\lambda)=\int e^{\lambda x\cdot y}\,d\sigma(y).
$$
这是联合高斯密度的极坐标公式；归一化常数与 $x$ 无关。记 $K_\lambda$ 为相应积分算子，对标签指标向量 $F=(1_{F_i})_{i=1}^4$ 记
$$
E_\lambda(F,G)=\sum_i\int F_i K_\lambda G_i\,d\sigma.
$$

### 2. 每个球面核上使权重相等

减去共同评分并投影到评分差向量张成的空间，维数至多为三。平衡的秩三情形可经正交变换和标签重排写成四个评分向量 $(\pm a,\pm b,\pm c)$，取符号积为正的四组，其中 $a,b,c>0$。秩二情形是正交象限。几何分类及其展开证明见[齐次评分研究笔记](../Disphenoid.md)。该分类适用于球面，因为标准高斯方向均匀且与半径独立。

固定 $\lambda>0$。令 $F$ 是上述秩三分割。考察 $i=(+++)$ 和 $j=(+--)$ 之间的面，定义 $D=(b^2+c^2)^{1/2}$。面上 $bx_2+cx_3=0$，$a x_1\ge |h|$，其中 $h=bx_2=-cx_3$。设
$$
s_y=(by_2+cy_3)/D,\qquad v_y=(cy_2-by_3)/D,\qquad
\kappa=(b^2-c^2)/D^2,\qquad \nu=2bc/D^2.
$$
在这些正交坐标中，比较四个评分直接得到
$$
1_{F_i}(y)-1_{F_j}(y)
=\operatorname{sgn}(s_y)\,
1_{\{2ay_1+D|s_y|\ge D|\kappa s_y+\nu v_y|\}}
\quad(\sigma\text{-几乎处处}).
$$
面上 $s_x=0$，$v_x$ 与 $h$ 同号。把积分中 $(s_y,v_y)$ 的四种符号配对，在 $s=s_y>0$、$v=v_y>0$ 上，除了公共正因子，和为
$$
(e^{\lambda v_xv}-e^{-\lambda v_xv})
\left[1_{\{Q\ge D|\kappa s+\nu v|\}}-
1_{\{Q\ge D|\kappa s-\nu v|\}}\right],\qquad Q=2ay_1+Ds .
$$
这是因为两次反射保持球面测度，且 $s_x=0$。方括号各处与 $-\kappa$ 同号或为零。若 $\kappa\ne0$，任选 $s,v>0$，取 $y_1$ 使 $Q$ 严格介于两个阈值之间，再将整个向量缩放到单位球面。严格不等式在球面开邻域中保持。故
$$
\operatorname{sgn} K_\lambda(1_{F_i}-1_{F_j})(x)
=-\operatorname{sgn}(h\kappa). \tag{1}
$$

令三权重的对数为 $\ell_m(t)=(1-t)\ell_m(0)$，$0\le t\le1$。界面方程是 $bx_2+cx_3=0$，$F_i$ 位于正侧。它的外向法向速度为 $V=h(\dot\ell_2-\dot\ell_3)/D$。写 $d\omega=d\mathcal H^{d-2}/\mathcal H^{d-1}(S^{d-1})$，该面对 $dE_\lambda(F,F)/dt$ 的贡献是
$$
2\int_{\partial F_i\cap\partial F_j}
V K_\lambda(1_{F_i}-1_{F_j})\,d\omega . \tag{2}
$$
为验证 (2)，用线性对角映射将三个评分坐标分别乘以 $a_m(0)/a_m(t)$，其余坐标保持，再归一化到球面。这是随 $t$ 光滑变化的微分同胚，将初始格子映到当前格子。对双积分的两个变量分别换元、求导，在各格子的光滑面上用散度公式；两项由核对称性相等。多个面相交处的维数至多 $d-3$，不贡献通量。面上 $bx_2+cx_3$ 的球面梯度长度就是 $D$。

由 (1)，速度与平滑标签差同号或为零。其它五个面经坐标重排和翻转偶数个符号得到同样结论。只要有两个权重不同，其对应界面的相对内部存在 $h\ne0$ 的开集，便有严格正贡献。因此在 $t<1$ 权重不全等时，能量严格递增。秩二象限是 $(1,1,t)$ 在 $t\downarrow0$ 的极限。沿此路径 $0<t<1$ 时，所有由 $1,t$ 决定的面都有 $\dot\ell_{1}-\dot\ell_{t}=-1/t$，同一符号计算给出严格递增；两个单位权重之间的面不动。由支配收敛，象限的能量也严格小于正四面体的能量。于是对每个 $\lambda>0$，在此逐截面评分族中
$$
E_\lambda(F,F)\le E_\lambda(T,T),
$$
其中 $T$ 是任意固定的正四面体分割。等号恰好要求正四面体形状。

### 3. 截面之间的精确亏损

令 $F,G$ 是两个截面的带标签指标，$D_\lambda(F)=E_\lambda(T,T)-E_\lambda(F,F)$。由对称性，
$$
E_\lambda(T,T)-E_\lambda(F,G)
=\tfrac12 D_\lambda(F)+\tfrac12 D_\lambda(G)
 +\tfrac12 E_\lambda(F-G,F-G). \tag{3}
$$
最后一项非负。将指数核展开，对任意有界标量函数 $f$ 有
$$
\langle f,K_\lambda f\rangle
=\frac{1}{Z_d(\lambda)}\sum_{m\ge0}\frac{\lambda^m}{m!}
\left\|\int x^{\otimes m} f(x)\,d\sigma(x)\right\|^2 .
\tag{4}
$$
这里采用张量积欧氏范数；级数绝对一致收敛。若二次型为零，每个多项式矩都消失，球面上多项式稠密推出 $f=0$ 几乎处处。因此 (3) 中最后一项只在带标签的截面相同时为零。保留 $m=1$ 就得到该项的显式下界
$$
\frac{\lambda}{2Z_d(\lambda)}\sum_i
\left\|\int x\,(F_i-G_i)\,d\sigma(x)\right\|^2 .
$$
按 $(\theta,\phi)$ 的联合分布积分 (3) 得定理。联合参数分布与两个边际的乘积等价，因为 $0<\rho<1$ 时高斯密度处处正，取半径保持测度等价性。故等号时，由 Fubini 定理可固定一个正四面体截面，使几乎所有截面均与之相同。

## English

**Theorem.** Take a standard Gaussian noise pair $(X,Z),(Y,W)$ in $\mathbb R^d\times\mathbb R^q$ with cross-covariance $\rho I$, where $d\ge3$, $q\ge0$ and $0<\rho<1$. Given $\theta=(|X|,Z)$, label the direction $X/|X|$ by the largest of four homogeneous linear scores with measurable parameter-dependent coefficients. Suppose that for almost every parameter the winner is unique for almost every direction, and that each label has spherical probability $1/4$. Apply the same rule to $(Y,W)$. A single fixed regular tetrahedral partition maximizes the agreement probability. Equality holds precisely when almost every parameter gives the same labeled regular tetrahedral partition up to spherical null sets. Coefficients, rotations, active three-dimensional subspaces and label permutations can all vary with the parameter. The unrestricted conjecture allows arbitrary measurable sections and requires only global mass balance.

**Spherical comparison.** Conditional on $\theta=(r,z),\phi=(s,w)$, the Gaussian joint density in polar coordinates gives the angular kernel $k_\lambda$ of section 1 with $\lambda=\rho rs/(1-\rho^2)$. The [classification of the score vectors](../Disphenoid.md) reduces the full-rank case to the four even sign patterns of $(a,b,c)$ and the rank-two case to orthogonal quadrants. Directions are uniform under both surface measure and the standard Gaussian, so the classification applies on each sphere.

Fix $\lambda>0$. At the face between $(+++)$ and $(+--)$ use the orthonormal coordinates $s_y,v_y$ of section 2. The first pair of competing labels has maximum score $ay_1+D|s_y|$ and the second pair has maximum score $-ay_1+D|\kappa s_y+\nu v_y|$. Inside the first pair the winner has the sign of $s_y$. At a boundary point $x$ one has $s_x=0$ and $\operatorname{sgn}(v_x)=\operatorname{sgn}(h)$. Reflect $s_y$ and $v_y$ independently. For $s_y=s>0,v_y=v>0$, the four reflected integrands in the smoothed indicator difference sum, up to a positive factor, to
$$
(e^{\lambda v_xv}-e^{-\lambda v_xv})
\big(1_{\{2ay_1+Ds\ge D|\kappa s+\nu v|\}}
     -1_{\{2ay_1+Ds\ge D|\kappa s-\nu v|\}}\big).
$$
The indicator difference has the weak sign of $-\kappa$. If $\kappa\ne0$, take any $s,v>0$ and choose $y_1$ to put $2ay_1+Ds$ strictly between the two thresholds. Scaling this vector to the sphere preserves the strict inequalities and produces a relatively open set of strict inequality. Integration gives the exact sign (1).

Write $\ell_m$ for the three log weights and follow $\ell_m(t)=(1-t)\ell_m(0)$. The outward face speed from $(+++)$ is $h(\dot\ell_2-\dot\ell_3)/D$. Formula (2) follows by transporting the initial cells by diagonal rescaling of their first three coordinates by the initial-to-current weight ratios and then normalizing each point to unit length. The resulting spherical diffeomorphism is smooth in time. Differentiation of the double integral followed by the surface divergence theorem on each cell gives the two equal kernel contributions. Face intersections have codimension at least two on the sphere. By (1) every face contribution is nonnegative. An unequal pair of weights gives strict positivity on a nonempty relatively open subset of its face. Thus self-energy increases strictly up to equal weights. Quadrants arise as $(1,1,t)$ tends to $(1,1,0)$. Along $0<t<1$ the log velocity difference of a unit weight and $t$ equals $-1/t$. It has the same sign required by (1), so the energy increases strictly on this path as well. Dominated convergence at $t=0$ gives a strict comparison for quadrants.

**Comparing different sections.** For one-hot label vectors $F,G$, identity (3) splits the loss into two within-section losses and an exact quadratic term in $F-G$. Each within-section loss is nonnegative by the spherical comparison. The tensor expansion (4) gives positivity of the quadratic term. Equality forces all polynomial moments of each $F_i-G_i$ to vanish, hence the two labeled partitions coincide almost everywhere by polynomial density. The first-degree term alone bounds this part of the loss below by $\lambda/(2Z_d(\lambda))$ times the sum of squared differences of the spherical first moments. Integrate (3) over the joint parameter law. That law is equivalent to its independent product counterpart by positivity of the nonsingular joint Gaussian density and passage to radii. In the equality case Fubini's theorem now fixes one regular tetrahedral section which agrees with almost every other section.

## 凸锥截面的推广 / Extension to convex conical sections

**中文推论。** 将定理中的线性评分假设放宽如下：对几乎每个 $(r,z)$，四个方向区域是四个凸锥与单位球面的交，球面质量各为 $1/4$；整体标签函数可测。则同样的上界、等号刻画和亏损公式 (3) 仍成立。[四个等质量凸锥的几何分类](../Disphenoid.md)给出两种情形。一类有四组齐次线性评分，已由第二节处理。另一类先用通过原点的超平面二分，再用两个方向分别二分两边，每个方向均垂直于第一次的法向。此时每个单独的格子都可用正交变换映为标准直角楔 $\{x_1\ge0,x_2\ge0\}$。由于球面核只依赖内积，所有此类格子的单项自能量 $\langle 1_C,K_\lambda1_C\rangle$ 都相等。于是四项之和恰为四象限的自能量，严格小于正四面体的值。由 (3) 比较不同截面，完成证明。此推论允许各截面自行选取上述两种类型。

**English corollary.** At almost every $(r,z)$, assume only that the four directional cells are intersections of convex cones with the unit sphere, each of spherical mass $1/4$, with a jointly measurable label function. The upper bound, equality characterization, and loss identity (3) continue to hold. The [classification of four balanced convex cones](../Disphenoid.md) gives either a homogeneous score fan or a halfspace bisected separately on its two sides by planes perpendicular to its boundary plane. In the latter case each individual cell is an orthogonal image of the right-angle wedge $\{x_1\ge0,x_2\ge0\}$. Each term $\langle 1_C,K_\lambda1_C\rangle$ is invariant under that orthogonal transformation. Their sum therefore equals the ordinary quadrant self-energy, which is strictly below the regular tetrahedral value at every $\lambda>0$. Apply (3) between sections. The two geometric types may vary from one section to another.
