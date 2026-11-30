# 无需等变性的轨道比较 / Orbit rounding without equivariance

设 $V$ 为改变三维坐标中偶数个符号的四元群。高斯相关对 $(X,Y)$ 的联合分布对于同时作用 $(X,Y)\mapsto(vX,vY)$ 不变。除去零测集，每个 $V$ 轨道恰有四个点。考虑只要求**每个轨道的四个点分别取四个不同标签**的分割。标签随符号变化的方式可以在每个轨道单独选择。下述平均公式把这一大类的上确界精确化为 $V$ 等变分割的上确界。此结论对联合分布的其余性质没有要求。

## 定理及证明 / Theorem and proof

Let a four-element group $V$ act measurably and freely almost surely on a space, and assume $(X,Y)$ has a law invariant under the diagonal group action. Index labels by $V$. Suppose a measurable labeling $\ell$ takes every label exactly once on almost every orbit with respect to both marginals. Write $A_k=\{\ell=k\}$. For each $k\in V$, form another partition by the four translates $(v A_k)_{v\in V}$ and label each translate by $v$. These sets partition the space up to null sets because $A_k$ contains exactly one point of each orbit. Each new labeling obeys $\ell_k(vx)=v\ell_k(x)$ and is balanced when the common marginal is $V$-invariant. Its stability satisfies
$$
 S(\ell_k)=\sum_{v\in V}\Pr(X\in v A_k,\ Y\in v A_k)=4\Pr(X\in A_k,\ Y\in A_k).
$$
Consequently
$$
                   S(\ell)=\frac14\sum_{k\in V} S(\ell_k).
$$
At least one equivariant partition attains the original stability or better. Conversely every equivariant partition has the required orbit property. The corresponding suprema are equal. On a finite invariant grid, every rounding still uses unions of the same grid cells. All equalities hold for any correlation for which the simultaneous group action preserves the joint law.

**中文证明。** 固定原来的一个标签 $k$，取它的整个区域 $A_k$。每条轨道恰有一个点属于 $A_k$，故四个平移像 $vA_k$ 两两不交且覆盖空间。同步变号不改变联合分布，四个平移像各自的自相交概率相同。新分割的同标签概率因此恰是原来标签 $k$ 的贡献的四倍。对四个 $k$ 平均，恰好恢复原来的同标签概率。

## 四分位网格推论 / Quartile-grid corollary

The grid from [Grid.md](Grid.md) has 16 orbits, each with four cells. One may put any of the $4!$ permutations on each orbit, entirely independently. Modulo a simultaneous permutation of the four labels this gives $(4!)^{15}=504{,}857{,}282{,}956{,}046{,}106{,}624$ distinct partitions. The exact maximum at any correlation equals the maximum over the smaller equivariant family. The preceding certificate therefore proves
$$
   S_A(\rho)<S_T(\rho)\qquad (0<\rho\le11/20)
$$
for **all orbitwise bijective grid labelings**, including those that obey no global sign equivariance. At $\rho=1/2$, their maximum belongs to the same interval
$$
 \left[{557256008037\over1250000000000},\
       {17835854371327\over40000000000000}\right].
$$
The argument also applies to arbitrary measurable labelings with one point of each label on almost every continuous $V$ orbit. In that setting a global comparison still requires a bound for all measurable equivariant fundamental domains. A general equal-volume partition may use one label more than once on an orbit and omit it on another.

四分位网格的这个结论适用于超过 $5\times10^{20}$ 种无标号等分割。一般四等分只约束每个标签的总体积，允许同一轨道上有的标签重复、有的缺失。这一情形尚未由轨道平均公式覆盖。
