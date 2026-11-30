# 为什么单色反射上界不能靠加密网格完成证明 / A limit of separate-color polarization

四分位网格证书先分别整理每一种标签，再以各反射轨道上的合计占用数给出上界。这个放宽在粗网格上足以排除所有竞争者。以下构造说明，对每个固定 $0<\rho<1$，在连续空间和充分细的对称分位数网格上，仅凭这种放宽会给出**严格超过**正四面体的值，即使保留每条反射轨道的精确总量。它指出一般证明需要保留什么信息。

**Construction.** Use the standard tetrahedral cell $C=\{x:x_1+x_2\ge0,\ x_1+x_3\ge0,\ x_2+x_3\ge0\}$. Take $n=(1,1,-2)/\sqrt6$, let $R$ reflect in $n^\perp$ and $H=\{x:x\cdot n>0\}$. Work in a rotated grid so that $R$ flips its first coordinate. Equivalently, fix the usual grid and rotate all tetrahedral cells by the inverse orthogonal map. Put $f=1_C$ and $s(x)=f(x)-f(Rx)$ for $x\in H$. Both signs of $s$ occur on sets of positive Gaussian measure. Indeed by permutation symmetry the Gaussian first moment of $C$ is parallel to $(1,1,1)$, whence
$$
 \int_H (n\cdot x)s(x)\,d\gamma_3(x)=0 .
$$
On the other hand $R$ does not preserve $C$. For example the inward face normal $(1,1,0)$ is mapped to $(1,1,4)/3$, which is not proportional to any of the three face normals. The distinct closed full-dimensional cones therefore differ on a positive-measure set. The zero integral forces both orientations of mismatched reflection pairs.

Replace $f$ on each pair $(x,Rx)$ by its two values in decreasing order toward $H$, calling the result $f^+$. This preserves mass and the occupancy of each such pair. Let $K$ be the Gaussian pair kernel relative to its product marginals. For $x,y\in H$ the strict inequality $K(x,y)>K(x,Ry)$ follows from the positive correlation. Grouping the four reflected pairs gives the exact gain
$$
 \langle f^+,T_\rho f^+\rangle-\langle f,T_\rho f\rangle
 =\tfrac12\int_{H\times H}(K(x,y)-K(x,Ry))
   (|s(x)s(y)|-s(x)s(y))\,d\gamma_3(x)d\gamma_3(y)>0 .
$$
The positive and negative subsets found above give positive measure to the strictly positive integrand. Keep the other three cells unchanged. The resulting four indicators still have individual masses $1/4$ and the correct total count on every orbit of the full signed-permutation group, since each reflected pair lies in one such orbit. Their summed self-energies are now strictly larger than $S_\rho(T)$. They overlap and leave holes. They therefore witness a strict gap in the relaxed **upper-bound method** alone.

**Fine grids.** For each nested equal-quantile grid, approximate the rotated tetrahedral rule by assigning each box its majority label. The mismatch tends to zero by convergence of conditional expectations on the refining grids. The four counts differ from the balanced counts by $o(N)$ boxes, where $N$ is the number of boxes. Reassign surplus boxes to deficit labels to make the counts exact while maintaining vanishing mismatch. Polarize just the first color across the first coordinate plane. This maps boxes to boxes and is nonexpansive in $L^1$ for one indicator, by sorting the two bits in each reflected pair. For a single indicator its energy changes by at most twice its $L^1(\gamma)$ change. The sums therefore tend to the strictly larger continuous relaxed value just constructed. Hence for this fixed $\rho$, all sufficiently fine dyadic grids have relaxed optimum above $S_\rho(T)$. Further single-color polarizations can only improve this relaxed value and preserve the same orbit counts. The true grid maxima, computed with all colors disjoint, remain valid lower approximations to the measurable maximum.

**中文结论。** 把正四面体相对网格转到上述方向，仅在一个单元内按反射成对整理，就能严格提高该单元的自身噪声稳定性，并保持所有轨道计数。然而有些位置随之被两个标签占用，另一些位置成为空白。以越来越细的平衡网格逼近这个构造，松弛问题也出现同样的严格差距。因此，更细网格上的一般证明必须增加能约束颜色彼此重叠或互斥的信息。[四分位网格的正向证书](../Unrestricted-Quartile-Grid.md)

## An exact penalty that restores disjointness / 恢复互斥性的精确罚项

For four arbitrary measurable candidate sets $F_i$ of individual mass $1/4$ define $N(x)=\sum_i1_{F_i}(x)$ and $h=\gamma\{N=0\}$. Then $\int(N-1)_+\,d\gamma=h$ and $\int|N-1|\,d\gamma=2h$. One has the exact variational identity
$$
 M(\rho)=\sup_{\gamma(F_i)=1/4}
 \left\{\sum_i\langle1_{F_i},T_\rho1_{F_i}\rangle
                 -\int|N(x)-1|\,d\gamma(x)\right\}.
$$
Keep one label at each multiply occupied point, removing total membership mass $h$. The decrease in the summed self-energies is at most $2h$: for $B\subset F$,
$$
 \langle1_F,T_\rho1_F\rangle-\langle1_B,T_\rho1_B\rangle
 =\langle1_{F\setminus B},T_\rho(1_F+1_B)\rangle\le2\gamma(F\setminus B).
$$
Fill the empty region with the missing amount of each label. This only increases the energy, by nonnegativity of the Gaussian kernel. The repaired partition has the original four masses, proving the upper bound on the penalized supremum. A genuine partition attains the original objective with zero penalty, giving the reverse inequality. The same argument works exactly on any equal-mass finite grid with integral color counts: for each membership removed, fill one empty box with that color. A computational upper bound using this penalty must control the overlaps *jointly* before the four colors are separately sorted.

在四个候选集合各占 $1/4$ 的条件下，空白处总质量恰等于重叠处的超额标签质量。先从重叠处删掉多余标签，再按删掉的各色质量填满空白。删除导致的稳定性损失至多为空白质量的两倍，填入只会增加稳定性。因此在单色能量和中扣去 $\int|N-1|$，所得优化问题与原问题有完全相同的最优值。这个恒等式给出了细网格上可保留的具体颜色耦合约束；目前仍缺对该耦合问题的单纯形上界。
