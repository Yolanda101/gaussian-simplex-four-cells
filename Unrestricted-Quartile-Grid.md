# 全部四分位网格等分割的严格上界 / Bound for every balanced quartile-grid partition

把三维标准高斯空间的每条坐标轴按四分位点切开，得到 64 个等概率小格。任意给每种标签分配 16 个小格，即得一个四等分。对这个完整候选族有
$$
    H_4(1/2)\le0.451115075413575,\qquad S_T(1/2)>0.45967546875.
$$
这里只对区域在每个小格内取同一标签有要求。**不需要等变性、对称性、连通性或每条轨道出现四个不同标签。** 第 3、4 节合起来证明同一族在整个 $0<\rho<1$ 都严格低于正四面体。此处的 $H_4$ 只代表四分位网格；再细分单元可带来新的候选。

## 1. Reflection sorting of one color

Write grid cells as $u\in\{0,1,2,3\}^3$. The one-dimensional joint quartile probabilities are $D_{ij}$. For $0<\rho<1$, the correlated normal density is totally positive of order two. For $x>x'$ and $y>y'$ the logarithm of the ratio of the direct and crossed products of densities is $\rho(x-x')(y-y')/(1-\rho^2)>0$. Integrating over ordered pairs of disjoint bins shows $D_{ij}D_{i'j'}\ge D_{ij'}D_{i'j}$ when $i\ge i'$ and $j\ge j'$; also $D_{ij}=D_{3-i,3-j}$.

Consider the nine grid reflections in the hyperplanes $x_i=0$ and $x_i=\pm x_j$. For any one of these reflections $R$, the full kernel $W_{uv}=\prod_{j=1}^{3}D_{u_jv_j}$ is invariant under simultaneous application of $R$. For $u,v$ in the same preferred half of the reflection, $W_{uv}\ge W_{u,Rv}$. For a swap this is exactly the two-by-two minor inequality. A signed swap is conjugate to a swap by a sign flip. For a single sign flip the inequality follows from $D_{ij}^2\ge D_{i,3-j}^2$ when $i,j$ are both above the median, by taking reflected indices in the same minor inequality.

For a single color $A$, sort the two indicator values at $(u,Ru)$ so the larger value is on the preferred side. This polarization preserves its cardinality and increases its quadratic energy $\sum_{u,v\in A}W_{uv}$ weakly. Indeed, in each pair of reflection orbits in the double sum the coefficient of directly paired bits is at least that of cross-paired bits, so sorting both pairs together cannot decrease their total; fixed points are unaffected.

Choose the preferred half by increasing $L(u)=7u_1+4u_2+u_3$. The score difference for each reflection is a positive constant times the signed distance to its reflection plane; all non-fixed reflection pairs have distinct scores. Each nontrivial polarization strictly increases $\sum_{u\in A}L(u)$. Since the grid is finite, repeatedly polarizing any unsorted reflection terminates. At termination, if $u\in A$ then $Ru\in A$ whenever $L(Ru)>L(u)$. Call sets satisfying these nine closure conditions **reflection-ordered**.

Each reflection preserves the layer $k(u)=\#\{j:u_j\in\{0,3\}\}$. Thus one can sort each of the four original colors *separately*, preserving the number of its cells in each layer and bounding its self-agreement from above. The four sorted sets may overlap. Keeping just their layer totals is a relaxation in the correct direction.

The same reasoning applies to the total first Hermite energy $a_1$. For one color its kernel on cells is $m_u\cdot m_v$, where $m_u=\int_{Q_u}x\,d\gamma_3$. These vectors transform equivariantly under every reflection. Their coordinates are proportional to the one-dimensional conditional means of the four bins, hence are strictly increasing with the bin index and antisymmetric about zero. Vectors for cells on the same preferred side lie in the same Euclidean halfspace. Therefore $m_u\cdot(m_v-Rm_v)\ge 0$, as required by the pairing inequality.

## 2. Finite upper certificate

The four layers have capacities $(8,24,24,8)$. The script recursively enumerates reflection-ordered subsets of at most 16 cells in each layer, in decreasing order of $L$. A cell can be included only after all its higher reflection neighbors have been included. There are respectively $10,92,82,10$ such subsets. Combining one chosen subset per layer gives precisely 9,714 reflection-ordered 16-cell sets, with 729 distinct size profiles.

For each profile keep an upper bound on the largest energy of one set having that profile. Add these bounds for four profiles whose sum equals $(8,24,24,8)$ and maximize. The implementation first maximizes over pairs of profiles and combines complementary pair totals. No assumption about the original four colors is used beyond equal sizes. As in [Grid.md](Grid.md), cell weights come from rational outward intervals for the tensor-Hermite expansion up to index 12 in each coordinate. Terms omitted at $\rho=1/2$ contribute at most $(3/4)2^{-13}$ summed over the four separately sorted sets, since each set has measure $1/4$. Polarization applies to the **exact** kernel before truncation. This gives
$$
  S_A(1/2)\le 0.451115075413575,\qquad a_1(A)\le 0.339301815072 .
$$
The second quantity uses the exact degree-one matrix with outward rounding and has no Hermite tail.

## 3. Positive correlation interval

Set $U=0.451115075413575$ and $B=0.339301815072$. For $0<r\le1/2$, nonnegative Hermite coefficients and the bounds at $1/2$ and at level one give
$$
 S_A(r)\le 1/4+B(r-2r^2)+4r^2(U-1/4).
$$
The tetrahedral lower bound $1/4+0.35320r+0.10132r^2$ strictly exceeds this expression. After division of the difference by $r$, check the two endpoints of an affine function. For $1/2\le r\le0.96$, use rational anchors
$$
 0.5,0.55,0.60,0.65,0.70,0.75,0.80,0.85,0.875,0.90,0.925,0.95,0.96 .
$$
At each anchor compute a full-grid upper bound $U_r$ by the profile method, using tensor indices up to 55, 100 or 180 as specified in the script and a tail $(3/4)r^{N+1}$. At the leftmost anchor use the preceding cutoff-12 bound. Let $P$ be the tetrahedral polynomial using the rational lower endpoints of each of the first 24 Hermite energies from the integration recurrence in [Product-Partitions.md](paper/Product-Partitions.md). All 24 coefficients are positive. At $r=0.96$, for example, $U_r<0.827954$ and $P(r)>0.831639$.

For neighboring anchors $a,b$, convexity of each partition's Hermite series places it below the chord joining $U_a$ to $U_b$. Meanwhile $P$ lies below its own chord by at most $P''(b)(b-a)^2/8$ because $P''$ is increasing. The script checks with rational arithmetic that
$$
 \min\{P(a)-U_a,\;P(b)-U_b\}>P''(b)(b-a)^2/8
$$
on every interval. This certifies all intermediate parameters and excludes every balanced quartile-grid partition on $0<r\le0.96$.

对于 $1/2$ 到 $0.96$ 的相关系数，程序在 13 个有理数节点上给出严格上下界，再利用非负 Hermite 系数保证的凸性和多项式二阶导数上界，覆盖节点间的整个区间。

**中文说明。** 对任意一种颜色，可分别沿九个反射平面把颜色往指定一侧归拢。二维高斯密度的二阶全正性保证每次归拢都不减少该颜色的自相交概率，且保留它在四个“外侧坐标数”层的占格数。九种归拢都不能再改变的 16 格形状只有 9,714 个。逐个计算，再以四种颜色的合计占格数为约束求上界。把颜色分开归拢允许它们重叠，因此给出原问题可用的上界。该上界距正四面体的严格下界仍有 $0.00856$ 以上的差距（$\rho=1/2$）。

Reproduce with `python3 experiments/check_unrestricted_grid.py` (standard library; keep the bundled quartile and product scripts alongside it).

## 4. Closing the interval at one / 覆盖全部正相关系数

**Full grid theorem.** For every $0<\rho<1$, every balanced labeling of the 64 three-dimensional Gaussian quartile boxes has strictly smaller stability than the tetrahedron. The proof also covers an arbitrary orthogonal image of the grid by Gaussian rotation invariance.

For a measurable labeling $A$ put $D_A(t)=1-S_{\cos t}(A)$, for $0\le t\le\pi/2$. With $G,G'$ independent standard Gaussians use the process $X_s=G\cos s+G'\sin s$. If two endpoints of $k$ consecutive steps of angle $t$ have different labels, at least one step has different labels. Every step has the same Gaussian pair law. Thus $D_A(kt)\le kD_A(t)$ whenever $kt\le\pi/2$. Also $D_A(t)$ is nondecreasing by the nonnegative Hermite energies. For the tetrahedron, counting crossings of its six interfaces along the same process gives
$$
 D_T(t)\le c_Tt,\qquad c_T=3\arccos(-1/3)/\pi^2 <581/1000
$$
as shown in [Product-Partitions.md](paper/Product-Partitions.md).

Cover $[9/50,9/25]$ by 24 intervals of width $3/400$ radians. On each interval $[a,b]$, the program encloses the exact Gaussian quartile transition probabilities at $\rho=\cos a$. It then applies the four-color profile upper bound from Sections 1–2, certifying $1-H_4(\cos a)>(581/1000)b$. Consequently $D_A(t)>(581/1000)t$ throughout this interval for every grid labeling. For any $0<t<9/50$, choose the smallest power of two $k$ such that $kt\ge9/50$. Then $kt<9/25$. The step inequality transfers the same strict lower bound to $t$. Finally $\cos(9/25)<24/25$, so this covers the rest of the correlation range beyond Section 3.

**Certifying the angle integrals.** For quartile cuts $h,l$ the joint lower-tail probability at angle zero is $\min(\Phi(h),\Phi(l))$. For finite cuts its derivative in $t$ equals $-1/(2\pi)$ times
$$
 \exp\!\left[-\frac{h^2-2hl\cos t+l^2}{2\sin^2 t}\right].
$$
This follows by differentiating the bivariate Gaussian distribution with respect to the correlation and using $\rho=\cos t$. With $q=\Phi^{-1}(3/4)$ the nonconstant integrands reduce to $\exp[-q^2/(2u^2)]$ for $u=\sin t,\sin(t/2),\cos(t/2)$. The program bounds the absolute second derivative by 200, and uses composite trapezoids of maximum width $1/4096$ with their explicit remainder. Integer Taylor bounds enclose all trigonometric and exponential values. Differences of distribution functions give the one-dimensional bin masses; multiplying in three independent coordinates gives the finite kernel. [Angle certificate](experiments/check_quartile_angles.py) · [Interval integration](experiments/quartile_angle_weights.py)

**中文证明要点。** 在同一条高斯旋转路径上，若走 $k$ 步后标签改变，则其中至少一步改变。这个概率不等式使我们只需在 $[0.18,0.36]$ 弧度的一段角度上验证网格损失大于 $0.581t$，即可控制一直趋向零的所有角度。正四面体在同一角度的损失小于 $0.581t$，两者严格分开。将本段与第三节的证书合并，全部 $0<\rho<1$ 已被覆盖。结论允许网格上的四种颜色各自不连通，也允许不同半径具有不同的标签比例。所有单元内部仍需标签恒定。

For $q$ independent auxiliary Gaussian coordinates one can further choose a different balanced quartile-grid labeling at each auxiliary observation. Conditional on two auxiliary values, the core contribution for rules $F,G$ is at most $\sqrt{S_\rho(F)S_\rho(G)}$ by $T_\rho=T_{\sqrt\rho}^2$ and Cauchy–Schwarz. Thus the same strict bound holds after averaging for any measurable family of such balanced rules.
