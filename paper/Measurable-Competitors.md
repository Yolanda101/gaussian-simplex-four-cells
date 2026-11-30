# 可测竞争分割的三个检验 / Three tests for measurable competitors

设 $T$ 是标准正四面体分割，$S_\rho$ 是同标签概率，$T_\rho$ 是 Ornstein–Uhlenbeck 算子，内积取自 $L^2(\gamma_d)$。下列比较都允许可测单元，具体假设逐项列出。

## 1. 任意反例必须克服的相互作用 / An exact deficit

写 $f_i=1_{T_i}$，$d_i=1_{A_i}-f_i$，并令 $q_i=T_\rho f_i$。展开平方，使用自伴性，得到恒等式
$$
S_\rho(T)-S_\rho(A)=2\int(q_{T(x)}(x)-q_{A(x)}(x))\,d\gamma_d(x)
-\sum_i\|T_{\sqrt\rho}d_i\|_2^2.
$$
在 $T_i$ 内，$q_i\ge q_j$。证明是用交换顶点 $i,j$ 的镜面对 $T_i,T_j$ 配点。$x$ 在 $i$ 一侧时，$Y\mid X=x$ 的密度在同侧的镜像配点较大，位于内部时为严格不等式。故任一严格反例都必须使右端的二次项超过前面的得分损失。对于一般可测等分，目前缺少反向控制这两项的统一估计。

The displayed identity holds for every measurable labeling. Reflection across the bisector pairs $T_i$ with $T_j$ and gives the pointwise order of their OU scores in the winning cell. A strict counterexample must make the quadratic interaction of the changed labels larger than twice the integrated score loss. This identity alone gives no sign for the total deficit.

## 2. 一阶质心检验 / A centroid test through correlation 0.579

对任意可测四等分定义未归一化质心 $m_i=\int_{A_i}x\,d\gamma_d(x)$，置 $B=\sum_i\|m_i\|^2$。其 Hermite 能量 $W_k\ge0$ 满足 $W_0=1/4$，$W_1=B$，$\sum_{k\ge0}W_k=1$。因此
$$
S_\rho(A)\le 1/4+\rho B+\rho^2(3/4-B).
$$
取[六阶系数的有理下界](Product-Partitions.md)，记
$$
(l_1,\ldots,l_6)=(35320,10132,3848,3377,1739,1801)/100000.
$$
若 $S_\rho(A)\ge S_\rho(T)$，则
$$
B>\frac{g(\rho)}{1-\rho},\qquad
g(t)=\sum_{k=1}^6 l_k t^{k-1}-3t/4.
$$
例如 $\rho=1/2$ 时必有 $B>0.088701875$。对于 $0\le t\le1$，
$g'(t)\le\sum_{k=2}^6(k-1)l_k-3/4<0$，而 $g(579/1000)>19/100000$。所以凡四个质心都为零的分割，在所有 $0<\rho\le0.579$ 上均严格输给正四面体。这涵盖每个单元均关于原点中心对称的分割，包括仅按半径贴标签的任意等分。本界没有计算临界相关系数。

For a balanced measurable partition, total positive-degree Hermite energy is $3/4$. Assigning all energy above degree one to degree two gives the upper bound just displayed for $S_\rho(A)$. Subtracting the certified degree-six minorant for $T$ yields the strict lower bound on $B$ required to tie or beat $T$. The rational polynomial decreases on $[0,1]$ and is positive at $0.579$. This excludes all four-cell labelings with zero centroids on the stated interval, in every dimension. The proof allows arbitrary dependence on the radius and does not require shellwise balance.

## 3. 两对标签的镜面互换 / Reflection-pair switches

保持 $D=T_1\cup T_2$ 和 $D'=T_3\cup T_4$ 的归属。对第一对，令 $R$ 是互换其顶点的正交反射，取 $B=D\cap H^+$，其中 $H^+$ 是标签 1 的半空间。每个 $x\in B$ 可自由选择保留或互换 $x,Rx$ 上的 1、2 标签，选择是任意可测函数，记为 $b(x)\in\{0,1\}$。对另一对，以其自己的镜面独立作同样操作。每格质量自动保持为 $1/4$，分界允许弯曲或不连通。

令 $p_\rho$ 是 $(X,Y)$ 的联合 Lebesgue 密度，则第一对的稳定性损失恰为
$$
2\int_{B\times B}1_{b(x)\ne b(y)}
  [p_\rho(x,y)-p_\rho(x,Ry)]\,dx\,dy .
$$
对另一对加上相同形式的项即得总损失。为证明，枚举 $x,Rx$ 与 $y,Ry$ 的四种配对。两处选择相同挑出同侧两项，两处选择不同挑出异侧两项。在半空间内部，若 $n$ 是单位内法向，
$$
\frac{p_\rho(x,y)}{p_\rho(x,Ry)}
   =\exp\left(\frac{2\rho(x\cdot n)(y\cdot n)}{1-\rho^2}\right)>1.
$$
因此对所有 $0<\rho<1$，任何实质上改变分割的这种互换都严格降低稳定性。等号仅在每一对的选择各自几乎处处为常数时成立。若允许给一对镜像点同时贴同一标签，此论证的假设就失效。

Keep membership in each of the disjoint pairs of cells fixed. Within each pair, freely swap the two labels on any measurable collection of reflection orbits. The formula gives the exact stability loss for a pair. The four combinations of representatives and their reflections give either two same-side or two opposite-side joint densities. Their difference is strictly positive in the open halfspace. A nonconstant choice on a set of positive measure therefore costs stability at every positive correlation. Null-set changes and whole-pair relabelings describe equality. The same argument applies in any ambient dimension.
