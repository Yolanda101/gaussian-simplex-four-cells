# 逐对重分配与总体平衡 / Globally balanced transfers within pairs of labels

## 中文

**定理。** 设 $0<\rho<1$。对三维高斯噪声对 $X,Y$ 作正四面体分割，得到旧标签 $I,J$。另有任意有限维标准高斯噪声对 $Z,W$，其相关系数同为 $\rho$，且 $(X,Y)$ 与 $(Z,W)$ 独立。固定将四个标签分为两对。在每对中给旧标签编码 $+1,-1$。保留标签所属的那一对，但允许用任意可测函数 $h_b(\text{旧符号},Z)\in\{-1,1\}$ 重定这一对内的标签，函数可随标签对 $b$ 而异。只要求最终每个标签的总高斯质量为 $1/4$。则新分割的同标签概率至多为原正四面体的值，且等号仅发生在每一对内使用固定置换时（忽略零测集）。

这包括会在部分球壳上合并标签的规则。例如取一个独立标量 $Z$，令 $m$ 为 $|Z|$ 的中位数，在第一对中单凭 $|Z|\le m$ 与否决定二者之一，第二对保持原样。四个标签总体平衡。在总半径 $|(X,Z)|<m$ 的球壳上，第一对却只使用其中一个标签。定理对这一分割给出严格不等式。

**证明。** 正四面体的对称性使所有同标签有序对概率相等，所有异标签有序对概率也相等。记 $s=\Pr(I=J)$，$c=(4s-1)/3$。因此
$$
\Pr(I=i,J=j)=
\begin{cases}
(1+3c)/16,&i=j,\\
(1-c)/16,&i\ne j .
\end{cases}
$$
在事件 $I,J\in b$ 上，两个旧符号 $B,B'$ 边际均匀，相关系数为
$$
\eta=\mathbb E[BB'\mid I,J\in b]=\frac{2c}{1+c}.
\tag{1}
$$
该事件的概率为 $(1+c)/4$。条件化不改变独立的 $(Z,W)$。总体平衡恰好要求各 $h_b$ 对独立的均匀旧符号和标准高斯 $Z$ 均值为零，这也正是双份输入都在 $b$ 内时所需的边际条件。

令 $\zeta=(2/\pi)\arcsin\rho$。两个正交符号给出的四象限分割的同标签概率为 $(1+\zeta)^2/4$。[正四面体与四象限的严格比较](../Disphenoid.md)给出
$$
c>\frac{2\zeta+\zeta^2}{3}>
\frac{\zeta}{2-\zeta},
\qquad
\frac{2\zeta+\zeta^2}{3}-\frac{\zeta}{2-\zeta}
=\frac{\zeta(1-\zeta^2)}{3(2-\zeta)}>0 .
$$
由 (1)，$\eta>\zeta$。令 $r=\sin(\pi\eta/2)$，于是 $\rho<r<1$。取一对相关系数为 $r$ 的标准高斯 $U,V$，独立于 $(Z,W)$。两个符号 $(\operatorname{sgn}U,\operatorname{sgn}V)$ 边际均匀、相关系数为 $\eta$，因此具有 $(B,B')$ 的完整条件联合分布。

固定一对 $b$，写 $f(u,z)=h_b(\operatorname{sgn}u,z)$。其高斯均值为零。在关于 $u,z$ 的标准正交 Hermite 基底中以 $\widehat f_{k,\alpha}$ 记系数。于是
$$
\mathbb E[f(U,Z)f(V,W)]
=\sum_{k,\alpha} r^k\rho^{|\alpha|}\,|\widehat f_{k,\alpha}|^2
\le \sum_{k,\alpha} r^{k+|\alpha|}\,|\widehat f_{k,\alpha}|^2
\le \frac2\pi\arcsin r=\eta. \tag{2}
$$
第一步来自 $r>\rho$。最后一步是均值为零的二值函数的 [Borell 高斯噪声稳定性定理](https://arxiv.org/abs/1210.4126)。因此在同一对之内，新符号相同的条件概率至多为 $(1+\eta)/2$，恰由旧符号达到。在不同对中标签绝不相同，按两对求和即得结论。若达到等号，(2) 第一个不等式迫使所有 $|\alpha|>0$ 的系数为零。故 $h_b$ 几乎处处只依赖旧符号，平衡又迫使它是恒等或翻转。

另一个等价说法是，在一个公平二值噪声源的相关系数 $\eta$ 严格大于 $(2/\pi)\arcsin\rho$ 时，额外提供相关系数为 $\rho$ 的独立高斯观测，无法改善平衡二值输出的同符号概率。以上论证逐个标签对使用了这一事实。

## English

**Theorem.** Let $I,J$ be the labels of a standard tetrahedral partition evaluated on a three-dimensional Gaussian noise pair of correlation $0<\rho<1$. Let $Z,W$ be an independent Gaussian noise pair of any finite dimension and of the same correlation. Group the four labels into two fixed pairs and encode the labels of each pair by signs. Retain the pair identity, but replace the sign in pair $b$ by any measurable $h_b(\text{old sign},Z)\in\{-1,1\}$. Assume only that the four resulting labels have global mass $1/4$. The agreement probability is bounded by the original tetrahedral value. Equality requires a fixed permutation within each pair, up to null sets.

Sections of a sphere can be unbalanced. For instance, let $Z$ be scalar and let $m$ be the median of $|Z|$. Decide the first pair's output by the test $|Z|\le m$ alone, leaving the second pair unchanged. All four outputs have equal global mass. At every total radius $|(X,Z)|<m$, one member of the first pair has zero mass. This example falls strictly below the tetrahedral value.

**Proof.** Write $s=\Pr(I=J)$ and $c=(4s-1)/3$. Tetrahedral symmetry gives joint probabilities $(1+3c)/16$ for each diagonal entry and $(1-c)/16$ for each off-diagonal entry. Conditional on $I,J\in b$, an event of probability $(1+c)/4$, the old signs are individually fair and their correlation is $\eta=2c/(1+c)$. The auxiliary Gaussian pair is independent of this conditioning. Since each coarse pair has mass $1/2$, global balance says that $h_b$ has mean zero for a fair old sign and an independent standard Gaussian auxiliary input.

Set $\zeta=2\arcsin(\rho)/\pi$. The [strict comparison with quadrants](../Disphenoid.md) gives $s>(1+\zeta)^2/4$. Thus $c>(2\zeta+\zeta^2)/3>\zeta/(2-\zeta)$ and $\eta>\zeta$. Choose $r=\sin(\pi\eta/2)>\rho$. A standard Gaussian pair $U,V$ of correlation $r$ has signs of correlation $\eta$ and fair marginals. These two conditions determine the whole binary joint distribution, so the signs have exactly the conditional law of the old signs in pair $b$. Take $U,V$ independently of $Z,W$.

Lift the new sign rule to the balanced Gaussian function $f(u,z)=h_b(\operatorname{sgn}u,z)$. In its orthonormal Hermite expansion, the expectation of the product of the two outputs equals the left sum in (2), where $k$ is the degree in $u$ and $\alpha$ the multi-index in $z$. Raising the auxiliary correlation from $\rho$ to $r$ increases each nonconstant auxiliary term. At this isotropic correlation the [Gaussian noise stability theorem of Borell](https://arxiv.org/abs/1210.4126) bounds the resulting correlation by $2\arcsin(r)/\pi=\eta$. Consequently the conditional agreement probability is at most $(1+\eta)/2$, attained by the old signs. Inputs from different coarse pairs have different labels. Summing over the two same-pair cases proves the comparison. Equality forces every Hermite coefficient with $|\alpha|>0$ to vanish since $0<\rho<r$. The new rule then depends only on the old sign, and balance makes it the identity or a reversal.

The comparison applies to transfers driven by the old label and independent auxiliary Gaussian observations. A rule that also observes the exact position of the input within its old tetrahedral cell carries additional information beyond these hypotheses.

## 允许观察单元内部位置的纤维比较 / A comparison with access to the position inside a cell

**中文定理。** 固定 $0<\rho<1$，写 $\sigma^2=1-\rho^2$。仍保留旧标签对的归属。在一对 $i,j$ 中，取 $t$ 为该对平分面的单位法坐标，$z$ 为所有切向坐标，法向朝向旧标签 $i$。该对的并集 $D$ 在每条法线上是 $|t|\ge L(z)$，其中 $L(z)\ge0$；旧标签由 $t$ 的符号决定。这是因为该对的得分最大值为切向线性函数加上正常数倍的 $|t|$，其它两标签的得分只依赖 $z$。

令 $h(t,z)\in\{-1,1\}$ 为 $D$ 内任意可测的新标签，在 $D$ 外置为零。若几乎每个 $z$ 满足
$$
\int_{\mathbb R} h(t,z)e^{-t^2/(2\sigma^2)}\,dt=0, \tag{3}
$$
则重分配后该对贡献的同标签概率不超过原值。等号恰好允许整对恒等或翻转。两对可分别应用此结论。条件 (3) 中的权重随 $\rho$ 变化；对每个 $z$，新标签可使用法向距离和任意切向信息。

**证明。** 对 $r\ge L(z)$ 写 $h(\pm r,z)=b_z(r)\pm a_z(r)$，于是 $|a_z(r)|+|b_z(r)|=1$，且两者只有一个非零。固定双份切向坐标 $z,w$，将两个法向高斯坐标按符号配对。在正半径 $r,s$ 上，除公共正因子和乘积测度 $e^{-(r^2+s^2)/(2\sigma^2)}\,dr\,ds$ 外，带符号的双积分为
$$
a_z(r)a_w(s)\sinh(\tau rs)+b_z(r)b_w(s)\cosh(\tau rs),
\qquad \tau=\rho/\sigma^2 .
$$
由 (3)，将 $\cosh$ 减去 1 后积分相同。因为 $0\le\cosh u-1<\sinh u$ 对 $u>0$ 成立，新的被积式逐点至多为 $\sinh(\tau rs)$，它正是旧符号给出的值。同标签概率对该对的贡献为 $[\Pr(X,Y\in D)+\mathbb E h(X)h(Y)]/2$。若 $b$ 在正测度集上非零，取两点均在其中可得严格亏损；若 $b=0$ 几乎处处而 $a$ 非恒定，取相反符号的两点也得到严格亏损。高斯核为正，所以等号刻画成立。

**极值者推论。** 若一个全局四等分最大者只在这些固定标签对内改动，且在某有界集之外与正四面体分割一致，则它就是原分割（忽略零测集）。理由如下。写 $Q_i=T_\rho 1_{A_i}$。极值者的 $Q_i-Q_j$ 在 $i,j$ 的每个光滑公共面片上为常数：否则从两侧互换两块等高斯质量的集合可严格改进一阶项，而二次项由正定性非负。原标签在有界集外给出未改动的相对开面片。$Q_i-Q_j$ 的高斯卷积在该平分面上实解析，故为常数于整张平分面。沿平分面趋于无穷远，有界支集改动的高斯卷积趋零，而原四面体的得分差在此面为零，故该常数为零。在平面上，$Q_i-Q_j$ 正是 (3) 左端作为 $z$ 的函数再作切向高斯卷积及坐标缩放，差一个正的常数。高斯卷积在有界函数上单射（在分布意义下傅里叶乘子处处非零），因此得到 (3)。逐对比较，任何非平凡改动都严格低于正四面体，与全局最大性矛盾；整对翻转也不可能在有界集外保持原标签。

**English theorem.** Fix a pair $i,j$ and preserve its union $D$. Write $t$ for the unit normal coordinate to its tetrahedral bisector and $z$ for the tangent coordinates. Its own scores have maximum equal to a tangential linear score plus a positive multiple of $|t|$, and both competing scores depend only on $z$. Hence $D$ has fibers $|t|\ge L(z)$, and the old sign is $\operatorname{sgn}(t)$. Allow any measurable new sign $h(t,z)$ in $D$, extended by zero elsewhere. If it satisfies the fiber centering (3) for almost every $z$, it cannot improve this pair's contribution. Equality allows only a fixed reversal or the identity. The condition uses the variance $1-\rho^2$.

To prove it, express $h(\pm r,z)=b_z(r)\pm a_z(r)$ on the two tails. Exactly one of $a,b$ has magnitude one at each positive radius in the domain. For the Gaussian pair of normal coordinates the joint density is a product of the two weights from (3) times $e^{\tau tt'}$ and a constant. Summing over the four normal signs gives the hyperbolic-function formula above. Centering allows replacing $\cosh(\tau rs)$ with $\cosh(\tau rs)-1$. This is strictly smaller than $\sinh(\tau rs)$ for $r,s>0$. The old sign therefore dominates the integrated product for every pair of tangent fibers. The pair-membership term in the agreement probability is fixed. Positivity of the joint Gaussian density gives strictness if $b$ is nonzero on a positive-measure set, or if $b=0$ but $a$ takes both signs on positive-measure sets.

**Optimizer consequence.** A global balanced four-cell maximizer obtained by reassigning labels only within the two fixed pairs, and agreeing with the tetrahedron outside a bounded set, must coincide with the tetrahedron almost everywhere. In fact the difference of two smoothed cell indicators is constant on their unchanged exterior bisector patch: equal-mass exchanges between the two cells give the score ordering by first variation, and the quadratic term is nonnegative. Restricting the analytic Gaussian convolutions to the bisector extends this constancy to the whole hyperplane. The constant is zero, since the original score difference vanishes there by reflection and the convolution of the bounded-support modification vanishes at infinity. The trace on the bisector is the tangential Gaussian convolution of the normal integral in (3), up to a positive constant and an invertible dilation. Convolution with a Gaussian is injective on bounded functions because its Fourier multiplier is nowhere zero. This proves (3) in each altered pair. The preceding strict comparison rules out a nontrivial modification, and agreement off a bounded set excludes a fixed reversal.

**标准高斯纤维平衡。** 另一个充分条件是每条法向纤维按标准高斯测度把 $D$ 等分。此时每个新标签截面的质量均为 $\gamma_1([L(z),\infty))$。固定 $z,w$ 后，对两个同标签截面应用允许质量不等的二集合 Borell 不等式，同时取上半线使联合概率最大。旧标签 $i$ 的截面都是上半线，$j$ 的截面都是下半线，分别达到两个上界。对 $z,w$ 积分即得比较。[二集合高斯不等式](https://arxiv.org/abs/1210.4126)

**Standard Gaussian fiber balance.** Another sufficient condition is that the reassignment bisect each fiber of $D$ under the standard one-dimensional Gaussian. Both new cell slices then have mass $\gamma_1([L(z),\infty))$. For fixed $z,w$ the two-set Borell inequality, allowing different masses, bounds each same-label probability by that of parallel half-lines. The old label $i$ attains its bound with upper half-lines and $j$ with lower half-lines. Integration gives the claimed comparison. [Two-set Gaussian inequality](https://arxiv.org/abs/1210.4126)
