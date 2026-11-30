# 四等分高斯空间的文献与可检验的子问题 / Literature and testable subproblems for four Gaussian cells

核查日期 / Literature checked on **2026-11-30**.

设四个可测单元各有标准高斯测度 $1/4$。对于交叉协方差为 $\rho I$ 的联合标准高斯向量 $X,Y$，令 $S_\rho(A)=\Pr(\ell_A(X)=\ell_A(Y))$。$T$ 表示取与正四面体四个顶点内积最大的标签得到的分区。问题是对每个 $d\ge3$、每个 $0<\rho<1$ 和每个四等分 $A$ 证明 $S_\rho(A)\le S_\rho(T)$，或给出一组违反不等式的参数和分区。本次检索未找到解决这个完整命题的论文。

For four measurable cells of Gaussian mass $1/4$, the question asks whether the regular tetrahedral partition $T$ maximizes the agreement probability $S_\rho$ for every $d\ge3$ and every $0<\rho<1$. We found no proof or counterexample covering this full statement. The following distinctions determine which results apply.

## 文献与适用范围 / Results and their scope

| 文献 / Source | 对四等分问题的作用 / Relevance to four equal cells |
| --- | --- |
| [Isaksson & Mossel, *Maximally stable Gaussian partitions with discrete applications* (2012)](https://doi.org/10.1007/s11856-011-0181-7) | 标准单纯形猜想的原始表述及其与投票问题的联系。Formulates the Gaussian conjecture and connects it to plurality voting. |
| [Heilman & Tarter, *Three candidate plurality is stablest for small correlations* (2021), Theorem 1.9](https://doi.org/10.1017/fms.2021.56) | 对固定体积与正相关系数，最大化分区经旋转仅依赖至多 $m-1$ 个坐标。四单元问题可严格归约至 $\mathbb R^3$，分区的形状仍可任意。At fixed masses and positive correlation, every maximizer depends on at most $m-1$ coordinates after rotation. Three dimensions suffice for four cells. |
| [Milman & Neeman, *The Gaussian Double-Bubble and Multi-Bubble Conjectures* (2022)](https://doi.org/10.4007/annals.2022.195.1.2) | 四等分高斯周长的唯一最优形状为正四面体分区（允许正交变换和零测集修改）。周长给出固定有限周长分区在 $\rho\uparrow1$ 时的首项。Resolves the limiting perimeter problem. A fixed-$\rho$ theorem requires control of competitors that may vary with $\rho$. |
| [Heilman, *Stable Gaussian minimal bubbles* (2026)](https://doi.org/10.1007/s00526-026-03408-z) | 给出近最小高斯周长的定量稳定性。三单元结果无条件，多于三单元的相应定量结论以一个有限维优化问题为条件。Gives quantitative perimeter stability for three cells and a conditional extension to more cells. |
| [Heilman, *Hyperstable Sets with Voting and Algorithmic Hardness Applications* (2022)](https://arxiv.org/abs/2209.11216) | 四单元最大化分区若满足额外的超稳定性条件，则可分类。该条件要求沿保体积变形，关于 $\rho$ 的噪声稳定性导数也驻定。Under hyperstability, four-cell maximizers are classified. Showing the extra stationarity condition for general maximizers would close the gap. |
| [Heilman, Mossel & Neeman, *Standard Simplices and Pluralities are Not the Most Noise Stable* (2014 preprint)](https://arxiv.org/abs/1403.0885) | 对不全相等的指定质量，平移后的单纯形分区可被改进。文中构造依赖质量不等。Gives counterexamples for unequal prescribed masses. Its hypothesis excludes four cells of mass $1/4$. |
| [Heilman, *Three Candidate Plurality is Stablest for Correlations at most 1/10* (2023)](https://arxiv.org/abs/2306.03312) · [*Sharp Hardness for MAX-3-CUT and Quantum MAX-CUT* (2026 preprint)](https://arxiv.org/abs/2608.00333) | 前者逐半径分析球面噪声核和球谐能量。后者报告三单元相关区间 $[-1/2,2/5]$。可借鉴球面分析方法，迁移到四单元时球面从圆周变为 $S^2$。The latter manuscript reports the three-cell comparison on $[-1/2,2/5]$. Transferring the angular argument to four cells requires estimates on the two-sphere. |
| [Heilman, Jagannath & Naor, *Solution of the Propeller Conjecture in $\mathbb R^3$*](https://www.stevenheilman.org/~heilman/papers/PropR3.pdf) · [Heilman, *On the Propeller Conjecture* (2026 preprint)](https://arxiv.org/abs/2610.32158) | 不限制质量时，一阶高斯矩的平方和至多为 $9/(8\pi)$。等号来自三个 $120^\circ$ 扇形。后一稿处理所有维数并分类等号。The three-sector extremizer has only three positive-mass cells, and the unrestricted bound exceeds the tetrahedral first-moment value. |
| [R. van Rijn, *Quantitative Gaussian Simplex Stability at Small Positive Correlations*, Hexagon v1 (Nov. 2026)](https://hexagonmath.org/2611.01281v1) · [manuscript](https://hexagonmath.org/pdf/2611.01281v1) | 最新预印本声称，对于每个固定的 $k\ge2$ 存在 $c_k,\rho_k>0$，使 $S_\rho(T)-S_\rho(A)\ge c_k\rho\, d_k(A)^2$ 对 $d\ge k-1$ 及 $0<\rho\le\rho_k$ 成立。$d_k$ 是到单纯形分区的最小对称差测度之和。The constants are independent of dimension and unevaluated. The manuscript supplies a first-moment comparison in Proposition 2.1, credited to [Y. Zhang, *Equal Gaussian cells*, v2](https://doi.org/10.5281/zenodo.23250730). We read van Rijn's statement and its use of this input. We could not independently retrieve Zhang's deposit or verify the full small-correlation proof. Hexagon identifies van Rijn's manuscript as primarily AI-generated. |

两条补充方法直接用于笔记的比较和计算。Mossel–Neeman 的半群证明给出两单元半空间的最优性和唯一性，可逐个纤维用来处理两级二分。De–Mossel–Neeman 给出逼近最优值的可计算性与近似降维，之后 Heilman–Tarter 对正相关给出精确降维。结合这两方面，可直接在三维做保质量的有限搜索。The two-cell semigroup comparison controls nested balanced binary rules. Computability of near-optimal partitions and exact dimension reduction motivate the certified three-dimensional grid search. [Mossel–Neeman, *Robust optimality of Gaussian noise stability*](https://doi.org/10.4171/jems/507) · [De–Mossel–Neeman, *Noise Stability is Computable and Approximately Low-Dimensional*](https://www.theoryofcomputing.org/articles/v015a006/)

## 用一阶矩筛查反例 / A first-moment screen

令 $m_i=\int_{A_i}x\,d\gamma(x)$，$W_1(A)=\sum_i\|m_i\|^2$。指标函数的正交 Hermite 展开与 Parseval 恒等式给出下式。Here the degree-zero mass is $1/4$, the degree-one mass is $W_1$, and the remaining nonnegative coefficients sum to $3/4-W_1$.

$$
S_\rho(A)=\tfrac14+\rho W_1(A)+R_A(\rho),\qquad
0\le R_A(\rho)\le \rho^2\bigl(\tfrac34-W_1(A)\bigr).
$$

因此，若 $\delta=W_1(T)-W_1(A)>0$，则当 $\rho(3/4-W_1(A))<\delta$ 时，该 $A$ 严格输给 $T$。这个区间取决于竞争者。对于秩三正四面体，若 $Z_1,\dots,Z_4$ 是相互独立的标准正态变量，则 $W_1(T)=(\mathbb E\max_i Z_i)^2/3$。可用 $\mathbf1^\perp\subset\mathbb R^4$ 中的得分 $Z_i-\bar Z$ 验证此式。By permutation symmetry the centroid of cell $i$ is a multiple of $e_i-\mathbf1/4$. Summing its inner product with $e_i-\mathbf1/4$ over the four winning regions gives $\mathbb E\max_i Z_i$, which fixes the multiple. This gives an explicit interval excluding any particular competitor with positive first-moment deficit. Competitors approaching the tetrahedron can have arbitrarily small deficit.

还有一个与新预印本独立的特殊情形。若单元质心为 $m_i=aRv_i$，其中 $R$ 是正交变换、$v_i$ 是正四面体的单位顶点，则可选 $a\ge0$，且

$$
4a=\mathbb E\langle Rv_{\ell_A(X)},X\rangle\le \mathbb E\max_i\langle Rv_i,X\rangle=4a_T.
$$

最后一个等号以 $a_T$ 表示正四面体单元的质心长度。若达到上界，则几乎处处选择唯一的最大得分标签。In particular $W_1(A)\le W_1(T)$ with equality only for the tetrahedral partition in this centroid class. It includes all partitions equivariant under the tetrahedral symmetry group $S_4$ acting on the four labels, in three dimensions: the stabilizer of vertex $i$ fixes exactly its axis.

## 一个可精确求积的非线性竞争族 / An exact kernel for nonlinear competitors

取正四面体的四个顶点为三个符号乘积等于 $+1$ 的向量，忽略共同归一化。若 $x$ 的符号乘积为 $+1$，标签取其符号向量。若为 $-1$，选择可测指标 $h(|x|)\in\{1,2,3\}$ 并翻转该坐标的符号。任意这样的 $h$ 都使四个标签等概率，因为同时翻转任意两坐标在标签上传递。标准四面体对应 $h(a)=\arg\min_i a_i$。零坐标和平局均可作可测约定。

Use the four even-parity sign triples as labels. Keep each even sign triple and repair an odd triple by flipping coordinate $h(a)$, with $a$ the vector of coordinate magnitudes. Every measurable rule gives a balanced partition by the even-sign-flip symmetry. The tetrahedral rule flips the smallest magnitude. Fix $a=|X|$, $b=|Y|$ componentwise and set

$$
w_i=\exp\!\left(-\frac{2\rho a_i b_i}{1-\rho^2}\right),\quad P_0=\prod_{i=1}^3(1+w_i)^{-1},\quad k=h(a),\quad l=h(b).
$$

两点条件同标签概率为 / The conditional agreement probability is

$$
\begin{cases}
P_0(1+w_k), & k=l,\\[2mm]
\tfrac12P_0(1+w_k)(1+w_l), & k\ne l.
\end{cases}
$$

给定两组绝对值，各坐标的符号失配独立，恰好在坐标集 $H$ 失配的概率为 $P_0\prod_{i\in H}w_i$；$X$ 的初始奇偶独立且等可能。若 $k=l$，同标签需失配集为 $\varnothing$ 或 $\{k\}$。若 $k\ne l$，给定 $X$ 的奇偶，两种可能的失配集分别为 $\varnothing,\{l\}$（偶）和 $\{k,l\},\{k\}$（奇）。将四种情况按奇偶平均即得公式。

Conditionally, sign mismatches are independent across coordinates. Each mismatch set $H$ has probability $P_0\prod_{i\in H}w_i$, independently of the uniformly random starting parity. When $k=l$, either no mismatch or a single mismatch at $k$ yields agreement. When $k\ne l$, starting even allows $\varnothing$ and $\{l\}$, while starting odd allows $\{k,l\}$ and $\{k\}$. Averaging gives the formula. The integral over the two magnitude vectors tests nonlinear rules without generating signs. Comparing this integral for every measurable rule with the value for $h(a)=\arg\min_i a_i$ remains a restricted optimization problem.
