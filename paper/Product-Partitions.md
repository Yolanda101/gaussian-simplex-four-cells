# 正四面体与两级二分 / The tetrahedron versus two successive binary decisions

## 中文

在标准高斯空间中，令四个标签由正四面体四个顶点的最大内积确定。记噪声稳定性为 $S_T(\rho)$，即相关系数为 $\rho$ 的两份输入标签相同的概率。忽略有零高斯测度的并列。以下证明在整个 $0<\rho<1$ 上，正四面体严格优于由两个正交符号产生的四个象限。还可允许第二次切分随第一次观察到的坐标变化。

**定理。** 设输入有独立标准高斯块 $(u,z)$。第一位标签由 $u$ 的任意均衡二分确定。第二位标签在给定 $u$ 后由 $z$ 的任意均衡二分确定，允许分割本身是 $u$ 的可测函数。这样的四个标签自动等测度。令 $q=1-\arccos(\rho)/\pi$，则
$$
S_{\rm two\ bits}(\rho)\le q^2<S_T(\rho).
\tag{1}
$$
两条独立的中心半空间达到第一式的上界。这个类要求几乎每个纤维均衡；仅在两大分支中平均均衡会得到更大的类。

固定两次观察的第一坐标块 $u,u'$，第二次切分可以是不同的均衡二分。将其记为取值 $\pm1$ 的 $h,h'$。对 Ornstein–Uhlenbeck 算子，$\langle h,T_\rho h'\rangle=\langle T_{\sqrt\rho}h,T_{\sqrt\rho}h'\rangle$。用柯西不等式，再用 Borell 定理约束两个范数，得第二位相同的条件概率至多为 $q$。第一位相同的概率同样至多为 $q$，证明第一个不等式。[Borell 定理及其直接证明](https://arxiv.org/abs/1210.4126)

**较大相关系数。** 取独立标准三维高斯向量 $X,Z$，沿 $X(s)=X\cos s+Z\sin s$ 从 $0$ 走到 $\theta=\arccos\rho$。任意一对顶点得分相等的时刻由法向的一维正弦过程决定。在长度小于 $\pi$ 的区间中至多有一次，其存在概率为 $\theta/\pi$。该时刻的切平面投影是独立于法向过程的条件标准二维高斯向量（先固定法向轨迹，此时时刻已定）。并列的两个标签同时居首还要求投影在张角 $\alpha=\arccos(-1/3)$ 的扇区内。三重交会的概率为零。标签变化必穿过六个面之一，故
$$
S_T\ge 1-\frac{3\alpha}{\pi}\frac{\theta}{\pi}.
\tag{2}
$$
与 $q^2$ 比较，若 $\theta<2\pi-3\alpha$，(2) 已严格足够。由三倍角公式，$\cos(2\pi-3\alpha)=23/27$，因此这一段涵盖 $23/27<\rho<1$。

**较小相关系数。** 使用概率型 Hermite 多项式 $H_j$，以 $+1$ 符号乘积的四个立方体顶点作四面体方向。正号顶点的区域是 $C=\{x+y\ge0,x+z\ge0,y+z\ge0\}$。Mehler 展开给出 $S_T=1/4+\sum_{j\ge1} W_j\rho^j$，$W_j\ge0$。设 $\mathbf E_C H_aH_bH_c$ 是关于全空间高斯测度在 $C$ 内的积分。四个锥对称，故
$$
W_j=4\sum_{a+b+c=j}\frac{(\mathbf E_C H_aH_bH_c)^2}{a!b!c!}.
$$

| $j$ | $W_j$（约） | 采用的有理下界 $l_j$ |
| ---: | ---: | ---: |
| 1 | 0.3532045528 | 0.35320 |
| 2 | 0.1013211836 | 0.10132 |
| 3 | 0.0384888132 | 0.03848 |
| 4 | 0.0375263643 | 0.03377 |
| 5 | 0.0173955738 | 0.01739 |
| 6 | 0.0192635337 | 0.01801 |

有理数列故意在 $j\ge2$ 时也小于等于 $q^2=(1/2+\arcsin(\rho)/\pi)^2$ 对应的系数。该函数所有非常数系数均为正。因此
$$
D(\rho)=\frac{1/4+\sum_{j=1}^6 l_j\rho^j-q^2}{\rho}
$$
除了常数项外各项系数都非正，在 $(0,1)$ 上单调递减。在 $\rho=23/27$ 处 $q=3\alpha/\pi-1$，验证
$$
1/4+\sum_{j=1}^6 l_j(23/27)^j-(3\alpha/\pi-1)^2>8/10000.
\tag{3}
$$
这证明从零到 $23/27$ 的严格不等式。式 (2)、(3) 合起来覆盖整个开区间。

**复核常数。** 设 $\beta=\arctan\sqrt2=\alpha/2$。面 $x+y=0$ 参数化为 $(r\sin t/\sqrt2,-r\sin t/\sqrt2,r\cos t)$，$|t|\le\beta$。将高斯密度乘面积元后，单项 $x^a y^b z^c$ 的面积积分为
$$
\frac{(-1)^b R_m A_{a+b,c}}{2^{(a+b)/2}(2\pi)^{3/2}},\quad m=a+b+c,\quad
R_m=\int_0^\infty r^{m+1}e^{-r^2/2}dr,\quad
A_{i,j}=\int_{-\beta}^\beta\sin^i t\cos^j t\,dt .
$$
若 $a>0$，对 $x$ 分部积分，把 $\mathbf E_C H_aH_bH_c$ 写成两面 $x+y=0,x+z=0$ 上 $H_{a-1}H_bH_c$ 的面积积分各乘 $1/\sqrt2$。其余情形轮换坐标。这里 $R_0=1,R_1=\sqrt{\pi/2},R_m=mR_{m-2}$，正余弦幂积分用分部积分。脚本给出完整递推，用向外取整的有理区间作每一步运算。$\pi$ 用 Machin 公式，$\beta=\pi/4+\arctan((\sqrt2-1)/(\sqrt2+1))$，两个反正切计算均有交错级数余项界。脚本验证 $W_j>l_j$、所需的 $q^2$ 系数以及式 (3)，显示用的小数不参与判断。[有理区间证书](../experiments/check_product.py)

## English

Split a standard Gaussian input into independent blocks $(u,z)$. Make the first bit any balanced measurable function of $u$. Given $u$, the second bit can be any balanced measurable sign function of $z$, depending measurably on $u$. Both observations have correlation $\rho I$ across the corresponding blocks. For $0<\rho<1$, their agreement probability is bounded by $q^2<S_T(\rho)$, with $q=1-\arccos\rho/\pi$. The product of centered halfspaces attains $q^2$. The fiberwise balance condition is imposed for almost every $u$.

For fixed first-block observations, Cauchy–Schwarz applied to $T_{\sqrt\rho}h,T_{\sqrt\rho}h'$ bounds the cross-correlation of the two second-bit functions by their individual self-correlation bounds, each at most $2q-1$ by Borell. Independence of the blocks permits this conditioning. The chance of first-bit agreement is itself at most $q$, proving the upper bound. [Halfspace optimality](https://arxiv.org/abs/1210.4126)

For the strict comparison rotate between correlated inputs through the Gaussian path $X\cos s+Z\sin s$, with $X,Z$ independent and $0\le s\le\theta=\arccos\rho$. Each of the six score-tie planes is met with probability $\theta/\pi$. Conditional on the scalar normal trajectory and on its crossing, the standard Gaussian tangential projection belongs to the facet with probability $\alpha/(2\pi)$. The facet angle $\alpha=2\arctan\sqrt2$ follows from the displayed parametrization. A union bound gives (2), which exceeds $q^2$ for $\rho>23/27$.

For the other interval use the nonnegative Hermite energy expansion of the four congruent cells. The displayed Gaussian surface integration recursion, obtained from $(H_{a-1}\phi)'=-H_a\phi$, yields the six certified minorants in the table. The coefficients of $q^2$ at levels 2 through 6 are $1/\pi^2,1/(6\pi),1/(3\pi^2),3/(40\pi),8/(45\pi^2)$, respectively. Each dominates the chosen minorant. Subsequent coefficients of $q^2$ are positive. Consequently $D(\rho)$ decreases, so the single strict rational enclosure (3) proves the comparison on the entire remaining interval. The certificate expands the Hermite polynomials explicitly and evaluates only interval arithmetic with rational endpoints. The trigonometric inputs are enclosed by alternating arctangent sums and certified integer square roots. [Runnable certificate](../experiments/check_product.py)

This argument establishes an all-correlation comparison for the specified class. A general four-way equipartition need not admit the balanced two-stage representation.
