# Four Equal Gaussian Cells · 四等分高斯空间

[**English paper (PDF) / 英文论文**](paper/four-gaussian-cells.pdf) · [LaTeX source / 论文源码](paper/four-gaussian-cells.tex) · [Verification / 计算复核](VERIFICATION.md) · [Literature / 文献](Literature.md)

**English.** This repository accompanies *Noise Stability of Four Equal Gaussian Cells: Convex Rigidity and Certified Grid Bounds*, a research preprint on the four-cell standard simplex conjecture. For every positive correlation strictly below one, any global maximizer with convex cells must be the regular tetrahedral partition. On the complete three-dimensional quartile grid, all balanced labelings have strictly lower stability than the tetrahedron. The continuous inequality for arbitrary measurable partitions remains open. The paper, detailed proofs and exact-arithmetic programs are available below.

**中文。** 本仓库收录四等分高斯空间标准单纯形猜想的独立研究预印本。对任意 $0<\rho<1$，若一个全局最大化分割的四个单元均为凸集，则它必为正四面体分割。在完整三维四分位网格上，所有平衡标记的稳定性都严格低于正四面体。任意可测四等分的全局上界仍待证明。

## Paper and proof materials / 论文与证明材料

| Material / 内容 | Where to read it / 入口 |
| --- | --- |
| English manuscript and editable source / 英文正文及可编辑源码 | [PDF](paper/four-gaussian-cells.pdf) · [Main LaTeX file](paper/four-gaussian-cells.tex) · [Sections](paper/sections/) |
| Convex global maximizers and conical competitors / 凸极值者与凸锥比较 | [Convex global maximizers](paper/Convex-Optimizers.md) · [Full convex-cone proof](Disphenoid.md) |
| Local changes, dilation and radial rules / 局部改动、伸缩与径向分割 | [Local comparison](paper/Localized-Changes.md) · [Dilation](paper/Dilation-Identity.md) · [Additional proof notes](paper/) |
| Finite certificates and their limits / 网格证书与局限 | [Complete quartile grid](Unrestricted-Quartile-Grid.md) · [General finite approximation](Grid.md) · [Polarization obstruction](paper/Polarization-Limit.md) |
| Reproducible calculations / 可复算程序 | [Commands and checked bounds](VERIFICATION.md) · [All programs](experiments/) |

To build the manuscript, run the following commands from the repository root with a LaTeX installation. 在仓库根目录执行以下命令可重新编译英文论文。

```sh
cd paper
latexmk -pdf four-gaussian-cells.tex
```

## 本轮进展 / Latest results

| 研究对象 | 结果 |
| --- | --- |
| 连续空间的全局极值者 | 若某个全局极值者的四个单元都是凸集，则它必为正四面体，无须预设单元为锥。因此一般上界等价于存在一个凸的全局极值分割。证明用到了不限于凸集的变分。[凸极值者的分类](paper/Convex-Optimizers.md) |
| 三维完整四分位网格 | 对所有 $0<\rho<1$，64 个格子中任选四组各 16 个格子的标记都严格输给正四面体。在 $\rho=1/2$，网格上界为 0.451115075413575，正四面体严格下界为 0.45967546875。有限搜索与角度区间传播均有有理数证书。[完整网格定理](Unrestricted-Quartile-Grid.md) |
| 球内任意改动 | 在任意球心、半径 $\sqrt{1-\rho^2}/12$ 的球内，任意可测且保持总质量的改动都不能改善正四面体。结论允许附加坐标、非凸形状和球壳质量不平衡，并给出严格亏损项。[局部改动定理](paper/Localized-Changes.md) |
| 一般极值者的伸缩 | 给出伸缩与相关参数混合导数的符号及等号刻画；证明在任一点放大极值分割都存在唯一的锥形切向分割。切向分割的标签质量和稳定性未必继承原极值者的值。[混合导数判据](paper/Dilation-Identity.md) · [切向分割与尺度复现](paper/Scale-Recurrence.md) |
| 细网格方法的界限 | 单独反射整理一色可以提高其自身稳定性，同时形成颜色重叠。此构造证明仅保留轨道总量的上界在充分细的网格上严格超过正四面体。另给出一个使优化值精确等于原问题的重叠罚项。[反射上界的障碍与修正](paper/Polarization-Limit.md) |

**English.** An unrestricted global maximizer with convex cells must be tetrahedral. This conditional classification uses variations outside the convex class. Every balanced labeling of the entire three-dimensional quartile grid has lower stability than the tetrahedron throughout $0<\rho<1$. The continuous comparison remains open. Separate-color polarization bounds the grid objective, but we exhibit a continuous overlap obstruction proving that this relaxation ceases to certify the sharp upper bound on sufficiently fine meshes. An exact penalty restores the mutual exclusion of colors.

其他已比较的模型包括[独立坐标驱动的换标](paper/Within-Pair-Transfers.md)、[按三维中位半径换标](paper/Median-Ball-Transfers.md)、[全部一维四分位条带](paper/Quartile-Slabs.md)、[充分高维的纯半径分割](paper/Radial-Labels.md)和[轨道上的标签重排](Orbit-Rounding.md)。

## 首轮结果 / Earlier results

1. **凸锥四等分。** 任意维数 $d\ge3$，四个单元若都是以原点为顶点的凸锥，则对每个 $0<\rho<1$，正四面体唯一最优，允许旋转或反射、重标与零测集修改。证明先对四面体评分锥进行几何分类，再用界面两侧条件高斯概率的严格比较，证明均匀化权重会提高稳定性。几何分类还覆盖由两层半空间切出的四个直角楔。[凸锥定理与完整证明](Disphenoid.md)
2. **允许边界随半径变化。** 若在几乎每个半径上，四个方向区域是各占球面面积 $1/4$ 的凸锥截面，则所有半径共用一个带标签的正四面体最优。不同半径上的形状、朝向和标签可任意变化。关键是先逐个证明球面指数核的比较，再用核的正定性控制不同球面间的相互作用。[球面核与等号条件](paper/Radial.md)
3. **一般问题的归约。** 固定 $d,\rho$ 后，原不等式成立当且仅当存在一个关于原点正伸缩不变的全局最大化分割。这个条件不预设凸性。利用 Heilman–Tarter 的平移变分，极值者仅依赖于单元质心张成的空间；对锥形极值者作等质量标签交换，再在原点沿射线求导，可恢复四个齐次线性评分的分割，应用第一项即得结论。一般极值者的伸缩不变性仍待证明。[归约证明](paper/Conical-Optimizers.md) · [保体积伸缩与二阶检验](paper/Dilation.md)
4. **可复核的反例搜索。** 在 $\rho=1/2$，把每条坐标轴用四分位点分段，对 $4^3=64$ 个盒子贴标签。考察同时改变偶数个坐标符号时标签相应变换的所有规则。除去共同标签平移，共 $4^{15}=1{,}073{,}741{,}824$ 种。其最大稳定性小于 $0.445897$，正四面体大于 $0.45967546875$。这族规则在整个 $0<\rho\le 11/20$ 也可严格排除。一般三维可测分割另有逐层收敛的无对称限制网格逼近，其误差可显式控制。[有限逼近定理、搜索与误差界](Grid.md)

[文献脉络及精确的非线性竞争族](Literature.md) · [两级二分与六阶 Hermite 系数证书](paper/Product-Partitions.md) · [任意可测竞争者的稳定性亏损、质心检验及镜面互换](paper/Measurable-Competitors.md)

## English summary

For any balanced four-cell partition of standard Gaussian space, the conjecture asks whether $S_\rho(A)$, the probability that a pair of $\rho$-correlated inputs agree on their label, is bounded by the regular tetrahedral partition's agreement probability. The full upper bound and a counterexample both remain out of reach in this note.

For every $0<\rho<1$, we prove strict optimality among origin-centered convex conical partitions up to orthogonal transformations, relabeling and null sets. The comparison extends to varying shapes and orientations on spherical shells when every directional section is a balanced convex conical partition. For an unrestricted global maximizer, the weaker assumption of invariance under positive dilation already implies that it is a regular tetrahedral partition. The proof uses a volume-preserving exchange and the first derivative at the origin of the four conditional label probabilities. The unresolved step is to show that some global maximizer has this dilation symmetry. The dilation note gives necessary integral tests when the cell centroids have full rank in three dimensions.

For a separately verifiable comparison at $\rho=1/2$, we certify an upper bound below $0.445897$ on all $4^{15}$ even-sign-flip-equivariant assignments of a three-dimensional quartile grid, up to common label translations. The tetrahedral value exceeds $0.45967546875$. Hermite bounds exclude that finite family throughout $0<\rho\le11/20$. For unrestricted measurable partitions, an explicit sequence of balanced grid maxima converges from below and detects any strict counterexample on some finite grid. The finite computation covers the stated symmetry class. The analytic results and the computational certificates are documented separately in the links above.

## 复核 / Reproduction

在本目录中依次运行下列命令。全部程序仅依赖 Python 3.10+ 的标准库。第二个程序枚举全部 105 个卦限匹配，第三个程序处理变号对称模型，第四、第五个程序共同覆盖没有对称性约束的完整四分位网格。连续空间的变分证明见上方各篇 Markdown 文章。

Run from this directory with Python 3.10 or later. The scripts certify the numerical constants, the octant optimization and the quartile-grid comparison. The geometric and variational proofs are in the linked notes.

```sh
python3 experiments/check_product.py
python3 experiments/check_octant_grid.py
python3 experiments/check_quartile_maps.py
python3 experiments/check_unrestricted_grid.py
python3 experiments/check_quartile_angles.py
python3 experiments/check_scalar_bounds.py
python3 experiments/check_median_ball.py
```
