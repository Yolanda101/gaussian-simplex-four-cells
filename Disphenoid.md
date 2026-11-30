# 四个等测度凸锥的高斯噪声稳定性 / Gaussian noise stability of four equal-measure convex cones

**主结果。** 对每个 $d\ge3$ 和每个 $0<\rho<1$，在四个等测度凸锥构成的分割中，正四面体分割唯一最大化同标签概率。下文先证明四个齐次线性评分的情形，然后对凸锥分割作几何分类，并处理剩余的两层半空间分割。

**Main result.** For every $d\ge3$ and $0<\rho<1$, the regular tetrahedral partition uniquely maximizes agreement among four equal-measure convex cones. We first treat homogeneous linear scores and then classify convex conical partitions, including the remaining partitions formed by two successive halfspace cuts.

## 中文

**定理。** 固定 $0<\rho<1$，$d\ge3$。令 $X,Y$ 为标准高斯向量，满足联合高斯和 $\operatorname{Cov}(X,Y)=\rho I$。取四个向量 $v_i\in\mathbb R^d$，按 $v_i\cdot x$ 最大者划分空间，要求几乎处处有唯一最大者，且四个区域各有高斯测度 $1/4$。在这个类中，同标签概率严格地由正四面体分割最大化，等号允许正交变换、标签重排和零测集修改。各评分加上同一线性形式、共同乘以正数也不会改变分割。结论涵盖任意维数中满足上述条件的四组评分。一般可测分割以及带不同截距的评分仍超出本定理。

### 1. 为什么只须考虑三个正权重

平移全部 $v_i$ 使其质心为零，然后投影到差向量张成的空间，维数至多为三。每个正测度且有唯一胜者的格子对应评分向量凸包的一个暴露顶点。秩三时凸包是一个四面体，格子是相应的外法锥。在单位球面上，顶点法锥是一个球面三角形。设该顶点三个欧氏面角为 $\alpha,\beta,\gamma$，球面三角形的三个内角是它们的补角：相邻两条边界大圆的向内法向对应两条从该顶点出发的棱。球面超额公式给法锥面积 $2\pi-(\alpha+\beta+\gamma)$。高斯方向在球面上均匀，平衡条件等价于每个顶点的三个面角之和等于 $\pi$。

一个四面体具有上述角和，当且仅当它的三对对棱分别等长（等面四面体、disphenoid）。展开证明如下。取中心面 $ABC$，将相邻三面分别沿 $AB,BC,CA$ 向外展平，得到顶点 $D$ 的三个副本。在 $A,B,C$ 各处，相邻外边与中心面给出的连续三个角加起来为 $\pi$，从而外边在这些点成一直线。三个外副本构成一个大三角形，而 $A,B,C$ 是各边中点，因为同一点到相邻两个副本的距离均是原来的同一条棱长。中位线定理给出 $AB=CD, AC=BD, BC=AD$。逆向可由四个面全等直接得到。此经典等价性亦见 Katsuura 的引理 5。[几何文献](https://www.heldermann-verlag.de/jgg/jgg25/j25h2kat2.pdf)

质心置零后，写四顶点为 $u+v+w,\ u-v-w,\ -u+v-w,\ -u-v+w$。这是可逆的线性参数化，例如 $u$ 为第一、第二顶点的中点。对棱等长给出 $|v+w|=|v-w|$ 以及另两条轮换等式，故 $u,v,w$ 两两正交且非零。用它们为坐标轴，以 $a,b,c>0$ 表示长度，四个评分便对应 $(\pm a,\pm b,\pm c)$ 中符号乘积为正的四个向量。记区域为 $C_{+++},C_{+--},C_{-+-},C_{--+}$。同时翻转任意两个坐标的符号可在四个格子间传递，故任意正权重都保持平衡。

### 2. 单个界面上的符号判断

记 $T_\rho f(x)=\mathbb E[f(Y)\mid X=x]$。取 $C_{+++}$ 与 $C_{+--}$ 的公共面。其相对内部满足 $b x_2+c x_3=0$ 与 $a x_1>|h|$，其中 $h=b x_2=-c x_3$。给定 $X=x$，定义
$$
U=aY_1,\qquad S=bY_2+cY_3,\qquad T=bY_2-cY_3,\qquad
\kappa=\frac{b^2-c^2}{b^2+c^2}.
$$
$U$ 独立于 $(S,T)$，$S$ 是中心高斯，且
$$
T\mid S=s\sim N(2\rho h+\kappa s,\tau^2),\qquad
\tau^2=\frac{4(1-\rho^2)b^2c^2}{b^2+c^2}>0 .
$$
直接比较四个评分得到：$S=s>0$ 时 $Y\in C_{+++}$ 等价于 $U>(|T|-s)/2$；$S=-s<0$ 时 $Y\in C_{+--}$ 也等价于 $U>(|T|-s)/2$。两个分支在条件分布中的 $U$ 相同。对固定 $s>0$，概率 $\Pr(U>(|T|-s)/2)$ 严格随高斯 $T$ 的均值绝对值减小而增大。事实上对 $z>0,\tau>0$，$\Pr(|N(m,\tau^2)|\le z)$ 对 $m>0$ 的导数为 $[\phi((z+m)/\tau)-\phi((z-m)/\tau)]/\tau<0$。再用 $U$ 的密度处处为正即可得到严格性。

比较 $|2\rho h+\kappa s|$ 与 $|2\rho h-\kappa s|$，并按 $S$ 的对称密度积分，得到
$$
\operatorname{sgn}\left[T_\rho(1_{C_{+++}}-1_{C_{+--}})(x)\right]
=-\operatorname{sgn}(h\kappa). \tag{1}
$$
其余五个面由翻转偶数个符号与坐标重排同样处理。

### 3. 使权重接近严格增加噪声稳定性

令权重随时间光滑变化，$l_i$ 为各权重的对数。对上述面，$C_{+++}$ 在 $b x_2+c x_3\ge0$ 的一侧，其向外法向速度为
$$
V(x)=\frac{h(\dot l_2-\dot l_3)}{\sqrt{b^2+c^2}}.
$$
定义 $J=\sum_i\Pr(X,Y\in C_i)$。若界面速度朝 $C_i$ 的外侧取正，其对 $J'$ 的贡献是
$$
2\int_{\partial C_i\cap\partial C_j}
 V(x)\,T_\rho(1_{C_i}-1_{C_j})(x)\,\phi_3(x)\,d\mathcal H^2(x). \tag{2}
$$
对所有无序相邻对求和即可。为说明 (2) 的正当性，在固定参数附近用可逆对角线性映射将所有格子同时拉回固定格子。对六维联合高斯密度及雅可比行列式求导，局部有多项式乘高斯尾的可积控制。对两个变量分别使用散度公式得到边界通量，两项由联合分布的交换对称性相等。多面体棱的二维面积为零，截断球面的项随半径趋于无穷而消失。

取 $l_i(t)=(1-t)l_i(0)$，$0\le t\le1$。只要当前一对权重不等，$\dot l_i-\dot l_j$ 与该对权重之差符号相反。因此 (1) 乘上速度后，每个面的被积函数非负，对相应权重不等且 $h\ne0$ 处严格为正。这样的面含二维正测度开集。初始权重不全等时，在 $0\le t<1$ 有 $J'(t)>0$，而 $t=1$ 是正四面体。这给出秩三情形的全局严格比较。

若有效秩为二，四个正测度格子必须是四边形各顶点的法锥。它们在圆上给出的连续弧分别长 $\pi/2$，故分割等价于两个正交符号位形成的四象限。这正是 $(a,b,c)=(1,1,c)$ 在 $c\downarrow0$ 的极限（对 $x_1x_2\ne0$ 标签稳定）。对 $0<c<1$，前述单调性说明增大 $c$ 严格改善稳定性。支配收敛给出 $J(0)\le J(1/2)<J(1)$。有效秩更低无法提供四个有几乎处处唯一胜者的正测度格子。定理得证。

## English

**Theorem.** Let the jointly Gaussian $X,Y$ have standard marginals and cross-covariance $\rho I_d$, where $d\ge3$ and $0<\rho<1$. Partition by the largest of four homogeneous linear scores $v_i\cdot x$, with an almost surely unique maximizer and all four probabilities equal to $1/4$. The regular tetrahedral partition uniquely maximizes the probability of agreement in this class up to isometries of the Gaussian space given by orthogonal maps, relabeling, and null sets.

**Geometry of the class.** Translate the score vectors by a common vector and project onto their difference span. Each positive cell corresponds to an exposed vertex. In rank three the score polytope is a tetrahedron. At a vertex, its spherical normal triangle has angles supplementary to the three incident plane face angles. Its area by spherical excess is $2\pi$ minus their sum, so equal Gaussian probabilities force that sum to be $\pi$ at every vertex. Unfold the three lateral faces about a fixed base triangle. At each base vertex the outer edges of the unfolded net lie on a straight line; the two adjoining segments have equal lengths, both being copies of one original edge. The base triangle therefore joins the midpoints of the three sides of the triangle of unfolded apices. The midsegment theorem gives equality of opposite edge lengths. The reverse implication follows from congruence of faces. [Katsuura, Lemma 5](https://www.heldermann-verlag.de/jgg/jgg25/j25h2kat2.pdf)

With centroid zero, write the vertices as $u+v+w,u-v-w,-u+v-w,-u-v+w$. The opposite-edge equalities give $|v+w|=|v-w|$ and its cyclic permutations, hence the three nonzero vectors are orthogonal. In their axes the four score vectors are $(\pm a,\pm b,\pm c)$ with sign product $+1$. Every choice of positive lengths is balanced by even-coordinate sign flips.

**Comparison on a moving interface.** On the face between $+++$ and $+--$, write $h=bx_2=-cx_3$ with $ax_1>|h|$ in the relative interior. Conditionally on $X=x$, use $U,S,T,\kappa$ from Section 2. $U$ is independent, $S$ is centered, and the conditional law of $T$ given $S=\pm s$, $s>0$, is Gaussian with mean $2\rho h\pm\kappa s$ and common positive variance $\tau^2$. Comparing the four scores, on the positive branch the label is $+++$ just when $U>(|T|-s)/2$. On the negative branch the label is $+--$ under that same inequality. The probability of this event strictly decreases with the magnitude of the conditional mean of $T$. This follows from the strict stochastic monotonicity of the folded normal demonstrated in Section 2 and the positive density of $U$. The symmetry of $S$ now gives (1). All six faces are covered by even sign flips and by permutations of coordinates and their associated weights.

For varying log weights $l_i$, the outward normal velocity on this face is $h(\dot l_2-\dot l_3)/\sqrt{b^2+c^2}$. The first variation of agreement is the sum of (2) over unordered interfaces. Indeed every cone moves by the same diagonal linear map. Pull back to fixed cones to differentiate the joint Gaussian density and determinant under an integrable polynomial-Gaussian bound. The divergence theorem in the two arguments gives identical fluxes by exchangeability. Codimension-two intersections have zero surface measure and Gaussian tails remove the outer boundary at infinity.

Take $l_i(t)=(1-t)l_i(0)$. Equation (1) makes each flux nonnegative and each face associated to unequal weights contributes strictly positively away from $h=0$. Consequently $J$ strictly increases throughout $0\le t<1$ whenever the three initial lengths are not all equal. At $t=1$ the score tetrahedron is regular. Rank two gives four consecutive arcs of length $\pi/2$ by balance, so its partition is the quadrant limit $a=b=1,c\downarrow0$. Along this family $J$ strictly increases as $c$ increases to 1. Dominated convergence gives the strict comparison to the rank-two limit via any intermediate $c$. In lower rank four positive cells with unique winners are impossible.

Arbitrary measurable cells and linear scores with separate affine offsets require additional arguments. This note makes no claim of priority for the comparison.

## 推论：任意四个凸锥 / Corollary for all four convex cones

**中文定理。** 在上述 $d\ge3$ 和 $0<\rho<1$ 的假设下，将标准高斯空间等分为四个凸锥，正四面体分割唯一最大化同标签概率（忽略零测集、正交变换和标签顺序）。这里的凸锥顶点取在原点，允许包含直线。证明不预设分割由四个评分产生。

忽略边界，令 $C_1,\dots,C_4$ 为闭的满维凸锥，内部两两不交、合并为空间。任意两个锥均可用过原点的超平面分离。对 $C_i$ 和三个邻项各取一个分离半空间。其交恰为 $C_i$：在三个严格半空间内的点不属于其余锥，必须属于 $C_i$；存在严格内点，故取闭包可得等式。因此每个锥至多有三个不可约的面不等式。其线性部分 $L_i=C_i\cap(-C_i)$ 是这些面法向量的公共正交补。用 $r_i=\operatorname{codim} L_i$ 表示有效维数。满空间与半空间的质量分别为 $1$ 和 $1/2$，于是各 $r_i$ 只能为 $2$ 或 $3$。

**所有 $r_i=3$。** 每个锥恰有三个面，法向线性独立。其每个面的相对内部都必须有一个相邻锥占据相对开片。固定的另一锥不能在两个不同面上都占据开片，否则它与 $C_i$ 的交不会包含在单个分离超平面内。三个面与三个其余锥遂一一对应。每个面整个包含于其对应相邻锥，因为其余相邻锥与该面至多交于低维集，该面的稠密子集从而属于对应邻锥，再取闭包即可。从相邻两边看，此交恰是两锥各自的整个面。每个面的线性部分与所在锥的线性部分相同，故四锥具有公共 $L$。

商去 $L$ 得到三维空间；单位球面由四个球面三角形逐面拼合。每个三角形有三个顶点和三条边，每条边有两个相邻三角形。球面欧拉公式给出六条边、四个顶点。以 $p_1,\dots,p_4$ 记四个顶点的单位方向。每个三角形使用一个不同的三元组，并生成对应的三维锥。四个方向正张成整个空间，因为锥覆盖空间；所以原点属于其凸包的内部。该凸包是四面体，其极体 $P=\{v:p_j\cdot v\le1,\ j=1,\dots,4\}$ 也是四面体。$P$ 各顶点的法锥正是上述四组三元方向张成的锥。因此原分割具有前文的四组齐次评分，结论随即成立。

**某个 $r_i=2$。** 在 $L_i^\perp$ 内，$C_i$ 对应的扇形由平衡条件必有张角 $\pi/2$。它的两个面中至少有一个完全由一个邻锥 $C_j$ 覆盖：若两个面均需至少两个邻锥占据相对开片，便需要四个不同邻锥。闭包论证同上。整个公共面含有 $L_i$，故 $L_i\subset L_j$。有效维数最少为二，因而 $L_i=L_j$。在共同二维商空间中两个直角扇形沿一条边相邻，合并恰为半空间。剩下两锥将互补半空间一分为二，二者同样由一个过原点的超平面分离。在这个半空间内，分离平面的两侧分别给出两锥的内部（取闭包得到两锥）。因此先取一个坐标的符号，再在其正负两侧分别取另一个线性形式的符号，即可得到这类分割。等质量要求两侧的第二方向各自垂直于第一方向，因为二维高斯方向均匀，两个半空间的交具有质量 $1/4$ 恰对应直角。

设 $p_\rho=1-\arccos(\rho)/\pi$ 为一对相关标准高斯符号相同的概率，由二维旋转对称性可得。第一坐标同为正或同为负各以概率 $p_\rho/2$ 发生。在任一固定分支内，第二坐标对应的一对相关高斯独立于第一坐标对，其符号相同的概率仍为 $p_\rho$，允许两分支使用不同的第二方向。因此此类分割的同标签概率恰为 $p_\rho^2$，等于四象限的值。前文的严格极限比较排除了它。推论得证。

**English theorem.** Among all partitions of standard Gaussian space into four equal-measure convex cones through the origin, the regular tetrahedral partition is the unique maximizer for every $d\ge3$ and $0<\rho<1$, up to orthogonal maps, relabeling, and null sets.

**Proof.** Pass to the full-dimensional closed cones $C_i$. Their boundaries are null, their interiors are disjoint, and they cover the ambient space. Separate $C_i$ from each rival by a hyperplane through the origin. The intersection of the three resulting closed halfspaces equals $C_i$: points satisfying all three inequalities strictly lie in no rival cone, hence belong to $C_i$, and a common strictly interior point allows passage to the closure. Each cone therefore has at most three facets. Its lineality space $L_i=C_i\cap(-C_i)$ is the common orthogonal complement of its facet normals. The codimension $r_i$ is two or three, since effective dimension zero or one would give the whole space or a halfspace.

Suppose first that each $r_i=3$. Each cone has exactly three facets with independent normals. Each facet must meet some rival cone in a relatively open patch, by finite coverage of its boundary. No rival meets two different facets in such patches because their common separating hyperplane contains the intersection of the two cones. Thus each facet has just one such rival and this rival contains its entirety by density and closure. Applying the same argument from the rival side shows that two adjacent cones share a whole facet of each. The lineality of a facet agrees with the lineality of its cone, so all four cones share a common $L$. Quotient by $L$ to obtain four spherical triangles meeting face to face on the two-sphere. They have six edges and hence four vertices by Euler's formula. Their four unit directions $p_j$ positively span three-space by coverage, so the origin lies in the interior of the tetrahedron they span. Each spherical triangle uses a distinct triple of these directions. The polar tetrahedron $P=\{v:p_j\cdot v\le1\text{ for every }j\}$ has as its vertex normal cones precisely the four cones generated by those triples. Its vertices supply the homogeneous score representation already treated above.

Suppose now that some $r_i=2$. In its effective plane, $C_i$ is a wedge of angle $\pi/2$ by balance. At least one of its two facets is wholly covered by a single rival $C_j$. Otherwise four distinct rivals would be needed for the two facets, since one rival cannot meet both in relatively open patches. This facet contains $L_i$, so $L_i\subset L_j$. The codimension bound implies equality. In their common effective plane these adjacent right-angle wedges fill a halfspace. The remaining two cones divide the complementary halfspace along one separating hyperplane. The whole partition thus first takes one coordinate sign and then a second linear sign on each branch. The second directions can differ between branches. Both are perpendicular to the first direction because the two halfspaces on either branch intersect in Gaussian measure $1/4$, which corresponds to a right angle by rotational symmetry in the effective plane.

Write $p_\rho=1-\arccos(\rho)/\pi$ for the probability that two standard Gaussian coordinates of correlation $\rho$ have the same sign. The two first-coordinate pairs of signs $(+,+)$ and $(-,-)$ each have probability $p_\rho/2$. On either branch the second pair of coordinates is independent of the first pair by orthogonality and joint Gaussianity; it agrees with probability $p_\rho$. Total agreement is therefore $p_\rho^2$, exactly the quadrant value already strictly excluded. This proves the corollary.

### 负相关附注 / Negative correlations

若 $-1<\rho<0$，界面公式 (1) 的右侧变为 $-\operatorname{sgn}(\rho h\kappa)$，因为判别两条件均值绝对值的平方差为 $8\rho h\kappa s$。因此趋向等权的路径严格降低同标签概率。四象限的极限比较随之反向，给出正四面体在所有**等测度**凸锥四分割中的唯一最小性。

When $-1<\rho<0$, the sign on the right of (1) is $-\operatorname{sgn}(\rho h\kappa)$ because the squared conditional means differ by $8\rho h\kappa s$. Thus equalizing unequal weights strictly decreases agreement and the strict quadrant comparison reverses. This proves unique minimality in the same class of **equal-measure** convex conical four-partitions.
