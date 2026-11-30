# 任意位置的小范围改动 / Arbitrary changes in one localized region

**定理。** 设 $0<\rho<1$，$\sigma=\sqrt{1-\rho^2}$。在 $\mathbb R^3\times\mathbb R^q$ 中作标准正四面体分割 $T$，标签只依赖前三个坐标 $x$。固定任意中心 $p\in\mathbb R^3$ 和 $r=\sigma/12$。令 $A$ 为任意四个标签各占 $1/4$ 总高斯质量的可测分割，仅在 $B(p,r)\times\mathbb R^q$ 内改动 $T$。定义 $m(z)=\gamma_3\{x:A(x,z)\ne T(x)\}$，$b=(|p|-r)_+^2/2$。则
$$
 S_\rho(T)-S_\rho(A)\ \ge\ 2\rho\sigma^{-3}e^b\,\mathbb E m(Z)^2.
 \tag{1}
$$
这里 $\mathbb E m(Z)^2$ 表示 $\mathbb E[(m(Z))^2]$。每个半径或每个 $z$ 上的标签质量都可变化。特别地，在三维中，改动可发生于任意一个上述半径的球内，且可把四个标签任意重排或切碎。若 $q=0,p=0$，半径可放宽到 $\sigma/3$，下界改为 $\rho\sigma^{-3}m^2/8$。常数旨在给出明确的充分条件。

**Theorem.** For standard Gaussian observations with cross-covariance $\rho I$, take a tetrahedral partition on a three-dimensional active subspace. An arbitrary measurable globally balanced replacement inside any one cylinder of active radius $\sqrt{1-\rho^2}/12$ satisfies (1). The auxiliary coordinates are unrestricted. The labels can change on arbitrary measurable sets inside the cylinder. In three dimensions the centered ball admits the larger radius stated above.

## 得分差 / A lower bound on the score loss

用 $E=\{x\in\mathbb R^4:\sum_i x_i=0\}$ 作为等距的三维坐标，标签取最大坐标。对给定 $x$，条件标签概率 $Q_i=T_\rho1_{T_i}(x)$ 等于在四个相互独立、方差为一、均值为 $\mu_k=\rho x_k/\sigma$ 的高斯评分中第 $i$ 个获胜的概率。减去四个评分的公共平均不改变顺序。

For $x\in T_i$ and a competing $j$, let $t=\mu_i-\mu_j\ge0$. Replacing both other means by $\mu_i$ can only decrease $Q_i-Q_j$. Indeed, integrate over a winning score $v$ and a losing score $w<v$ for the labels $i,j$. Reflection interchanging their two scores gives the nonnegative factor
$$
 \varphi(v-\mu_i)\varphi(w-\mu_j)-\varphi(w-\mu_i)\varphi(v-\mu_j).
$$
The other two scores contribute the product of their distribution functions at $v$, which decreases when either mean increases. With three equal larger means, symmetry gives the resulting difference
$$
 D(t)=\tfrac13\left(1-4\int\varphi(z)\Phi(z-t)^3\,dz\right).
$$
It vanishes at zero and increases. Differentiating and completing the square gives
$$
 D'(t)=\frac{2e^{-t^2/4}}{\sqrt\pi}\,\mathbb E[\Phi(W)^2],
 \qquad W\sim N(-t/2,1/2).
$$
Jensen bounds the expectation below by $\Phi(-t/\sqrt6)^2$. For $0\le t\le1/2$, this is at least $(5/12)^2$ since $\Phi(-u)\ge1/2-u/\sqrt{2\pi}$ and $\pi>3$. Also $e^{-t^2/4}\ge15/16$ and $2/\sqrt\pi>1$. Thus $D'(t)>1/7$ on this interval and, for every $t\ge0$,
$$
                   Q_i-Q_j\ge \tfrac17\min(t,1/2). \tag{2}
$$

## 从改动质量得到一次项下界 / The linear term at fixed auxiliary input

For a changed point let $h(x)$ be its distance to the bisector of its old and new labels. Then $t=\sqrt2\rho h/\sigma$. The six possible bisectors are planes through the origin. In $B(p,r)$ the Gaussian density is at most $(2\pi)^{-3/2}e^{-b}$. A section parallel to a bisector has Euclidean area at most $\pi r^2$. The mass of changed points with $h\le u$ is at most $Lu$, where $L=C r^2 e^{-b}$ and $C=6/\sqrt{2\pi}<5/2$. The ball volume gives $m(z)/L\le r/9$. In particular $m(z)/L\le\sigma/(2\sqrt2\rho)$ for $r\le\sigma/3$. By integrating $m(z)-Lu$ from zero to $m(z)/L$, (2) gives
$$
 2\int (Q_{T(x)}-Q_{A(x,z)})\,d\gamma_3(x)
 \ge \frac{\sqrt2\rho e^b}{7\sigma C r^2}m(z)^2. \tag{3}
$$
这里即使球心远离原点也适用，因为得分差达到截断值后仍有正下界。一次项之所以呈质量平方，是因为最便宜的改动会把质量堆在两个标签接近打平的界面附近。

## 二次相互作用 / Bounding the quadratic interaction

Let $d_i=1_{A_i}-1_{T_i}$ and $h_i(z)=\int |d_i(x,z)|d\gamma_3(x)$. Then $0\le h_i(z)\le m(z)$, $\sum_i h_i(z)=2m(z)$ and for a correlated auxiliary pair $(Z,W)$,
$$
 \sum_i\mathbb E[h_i(Z)h_i(W)]\le\sum_i\mathbb E h_i(Z)^2\le2\mathbb E[m(Z)^2].
$$
By the exact [score-deficit identity](Measurable-Competitors.md), the interaction to subtract from (3) is $I=\sum_i\langle d_i,T_\rho d_i\rangle$. The active three-dimensional joint Gaussian kernel relative to the product of its marginals is $\sigma^{-3}e^{V(x,y)}$, with
$$
 k=\frac{\rho}{1+\rho},\qquad
 V(x,y)=\frac{k}{2}(|x|^2+|y|^2)-\frac{\rho}{2\sigma^2}|x-y|^2.
$$
Put $s=|p|$. For $x,y$ in the ball, $V\le k(s+r)^2$.

**Case $\rho\ge1/4$.** Completing the square, for $s\ge r$,
$k(s+r)^2-(s-r)^2/2\le4\rho r^2/(1-\rho)$. The same bound for $s<r$ follows from $k(s+r)^2\le4kr^2$. At $r=\sigma/12$, it is at most $1/18$. Hence
$$
 I\le 2\sigma^{-3} e^b(18/17)\mathbb E[m(Z)^2]
 \le (144/17)\rho\sigma^{-3} e^b\mathbb E[m(Z)^2].
$$

**Case $\rho\le1/4$.** Set $M_i(z)=\int d_i(x,z)d\gamma_3(x)$. Global balance means $\mathbb E M_i(Z)=0$. The constant part $\sigma^{-3}e^{ks^2}$ of the active kernel contributes at most $2\rho\sigma^{-3}e^{ks^2}\mathbb E[m(Z)^2]$, by the auxiliary OU operator norm $\rho$ on mean-zero functions and $|M_i|\le h_i$. It vanishes if there are no auxiliary coordinates. For $r=\sigma/12$,
$$
 |V-ks^2|\le k(2sr+r^2)+2\rho r^2/\sigma^2
 \le\rho(s/6+1/48).
$$
The mean value theorem bounds the exponential difference by $e^{k(s+r)^2}|V-ks^2|$. To include the constant term, observe
$$
 (1+s/6+1/48)\exp(k(s+r)^2-b)<2.
$$
Indeed $k\le1/4$, $r\le1/12$, and $(s-r)_+^2\ge s^2-2sr$, so the exponent is at most $-s^2/4+s/8+1/576\le -s^2/8+1/16$. Use $s e^{-s^2/8}\le2$ and $e^{1/16}\le16/15$. Combining gives $I\le4\rho\sigma^{-3}e^b\mathbb E[m(Z)^2]$.

At $r=\sigma/12$, (3) has coefficient $144\sqrt2/(7C)>288/25$, after factoring out $\rho\sigma^{-3}e^b$. Subtraction of either interaction bound proves (1).

**Larger centered ball in three dimensions.** For $q=0$, $p=0$, and $r=\sigma/3$, each $\int d_i\,d\gamma_3$ vanishes. Subtract the constant kernel $\sigma^{-3}$ exactly. From the equivalent expression $V=(\rho x\cdot y-\rho^2(|x|^2+|y|^2)/2)/\sigma^2$, we have $|V|\le\rho(1+\rho)/9\le 2\rho/9$. Consequently $I\le (4/7)\rho\sigma^{-3}m^2$ using $e^{2/9}\le9/7$. In (3) the coefficient is now $9\sqrt2/(7C)>18/25$. Their difference exceeds $1/8$.

## 对反例的含义 / Leakage required of a counterexample

令 $m_{\rm in}$、$m_{\rm out}$ 为一个任意平衡分割相对 $T$ 的改动在圆柱内、外各占的高斯质量。若它打平或超过 $T$，则
$$
4m_{\rm out}\ \ge\ 2\rho\sigma^{-3}e^b\,(m_{\rm in}-m_{\rm out})_+^2.
$$
To see this, restore all exterior labels to $T$. The sum of positive label-mass errors is at most $m_{\rm out}$. Correct this amount inside the cylinder by transferring mass from excess labels to deficit labels; sufficient mass of each excess label is available there because the exterior already agrees with $T$. Nonatomicity permits the transfers. The resulting balanced rule $B$ differs from the given rule on mass at most $2m_{\rm out}$ and differs from $T$ on mass at least $(m_{\rm in}-m_{\rm out})_+$. Agreement probabilities of two rules differ by at most twice their disagreement mass. Apply (1) and Jensen to $B$. This is a local obstruction: simultaneous changes distributed across the space can still interact.
