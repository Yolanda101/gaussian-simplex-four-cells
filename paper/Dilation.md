# 保持四块质量的伸缩变分 / A volume-preserving dilation test

[锥形极值者的分类](Conical-Optimizers.md)把一般问题归结到极值者的伸缩不变性。本节构造一个实际可用的保体积伸缩，给出一阶、二阶检验，并指出该检验本身的局限。

## 三维满秩情形 / Full centroid rank in three dimensions

Let $A$ be any measurable balanced four-partition in $\mathbb R^3$, and let
$m_i=\int_{A_i}x\,d\gamma_3(x)$. Assume the $m_i$ span $\mathbb R^3$.
For $s$ close to zero there is a unique smooth translation $a(s)$ close to zero, with $a(0)=0$, such that
$$
                 A_i(s)=e^s A_i+a(s),\qquad \gamma_3(A_i(s))=1/4
$$
holds simultaneously for all labels. Indeed, after change of variables the four masses are integrals of $e^{3s}\varphi_3(e^s x+a)$ over fixed sets. Near $(0,0)$ their derivatives of any fixed order have integrable polynomial-Gaussian envelopes. The derivative in $a$ has rows $-m_i^\mathsf T$. Its range is the three-dimensional space of vectors with sum zero, since the rows sum to zero and have rank three. Apply the implicit function theorem to the first three masses, whose rows are independent; the fourth follows from their sum.

记 $b=a'(0)$、$c=a''(0)$，$u(x)=3-\|x\|^2-b\cdot x$。两次对换元后的体积求导，给出可计算的三元线性方程组
$$
\begin{aligned}
m_i\cdot b &=\int_{A_i}(3-\|x\|^2)\,d\gamma_3,\\
m_i\cdot c &=\int_{A_i}\bigl(u(x)^2-\|x+b\|^2-\|x\|^2\bigr)\,d\gamma_3 .
\end{aligned}
$$
每组四条方程相容且只有三个独立约束。第一组右端之和为零；第二组的相容性也可由全空间质量恒等于一直接得到。定义 $D_A=\{(x,y):\ell_A(x)=\ell_A(y)\}$，设 $Q$ 是六维高斯对的精度矩阵，
$$
Q=\frac{1}{1-\rho^2}\begin{pmatrix}I&-\rho I\\-\rho I&I\end{pmatrix}.
$$
以 $w=(x,y)$、$b_*=(b,b)$、$c_*=(c,c)$ 记
$$
 U(w)=6-(w+b_*)^\mathsf T Q w,\qquad
 V(w)=-(w+b_*)^\mathsf T Q(w+b_*)-(w+c_*)^\mathsf T Qw.
$$
若 $A$ 是全局极值者，则必须满足
$$
\int_{D_A} U\,d\gamma_\rho=0,\qquad
\int_{D_A}(U^2+V)\,d\gamma_\rho\le0 ,
$$
其中 $\gamma_\rho$ 是这对高斯输入的联合分布。

**Derivation.** Pull back the six-dimensional joint density to $D_A$ by applying the same similarity to each observation. Its log Jacobian is $6s$. Its quadratic exponent is $-\tfrac12(e^s w+(a(s),a(s)))^\mathsf TQ(e^s w+(a(s),a(s)))$. The first and second logarithmic derivatives at zero are $U$ and $V$, respectively. The ordinary second derivative of the density is the density times $U^2+V$. Stationarity and nonpositivity of the second derivative along a feasible path now give the two tests. Smooth or polyhedral boundaries are unnecessary. The analogous three-dimensional computation gives the systems for $b$ and $c$.

**能检验什么。** 满秩候选只要违反这两个积分条件的任意一个，就不是全局最优。导数取零仍不能推出关于原点的伸缩不变性。例如，若平衡分割本身是顶点位于 $z$ 的平移锥扇，则 $a(s)=(1-e^s)z$ 使每个集合保持原状，此路径提供不了进一步的排除。对有三个独立面法向的平移四面体锥扇，可另用界面解析延拓：最优时它必以原点为中心，再由[凸锥严格比较](../Disphenoid.md)推出正四面体。[Heilman–Mossel–Neeman, Corollary 5.1](https://www.stevenheilman.org/~heilman/papers/PluralityV5.pdf)

**Scope.** A violation rules out a full-rank candidate as a global maximizer. Satisfaction of these tests does not prove conicality. For a translated conical partition with apex $z$, the choice $a(s)=(1-e^s)z$ can keep the partition constant. In the full-rank tetrahedral fan case a separate interface-analyticity theorem forces centering at a global maximum. The implicit function argument requires full centroid rank. In smaller rank the four volume derivatives impose compatibility conditions that a translation in the effective space may not be able to meet.

**中文推导提要。** 对三个独立的质量约束，平移方向的雅可比恰好是三个未归一化质心取负组成的矩阵。满秩保证每次微小伸缩都有唯一的小平移补偿。固定原单元后，联合密度的对数导数可直接求出，无须假定界面光滑。一般问题缺少的是从全部允许变分推出某个极值者的射线方向上标签恒定；仅沿上述一条曲线考察二阶导数不足以给出这个推论。
