# 用高斯球的中位半径重分配标签 / Transferring labels by the median Gaussian radius

## 中文

**定理。** 在三维标准高斯空间，固定正四面体的四个标签，并将其分为两对。选其中一对或两对。在每个选中的标签对内，完全改按 $|X|\le R$ 或 $|X|>R$ 来分配两个标签，其中 $R$ 是 $|X|$ 的中位数；各对可各自选择内外对应的标签。保留输入所属的标签对。其余标签沿用原规则。四个标签总体等概率。在每个 $0<\rho<1$，这种变形的同标签概率严格小于正四面体的值。这里的半径来自决定旧标签的同一个三维高斯向量。

另有一个不依赖内外阈值的结论。在 $0<\rho\le3/5$，每个选中的标签对可使用半径的任意可测均衡二分，仍有严格比较。

**将问题化为一个二值相关系数。** 写 $s=S_\rho(T)$，$c=(4s-1)/3$，$\zeta=2\arcsin(\rho)/\pi$，$c_Q=(2\zeta+\zeta^2)/3$。由[四象限比较](../Disphenoid.md)，$c>c_Q$。给定两半径 $r,t$，对应的四面体方向标签仍具有对角项相等、非对角项相等的联合分布，核为 $e^{\lambda x\cdot y}/Z_3(\lambda)$，其中 $\lambda=\rho rt/(1-\rho^2)$。写该分布的参数为 $c_{rt}$，则 $\mathbb E c_{rt}=c$ 且 $c_{rt}\ge0$。后一式由[球面核的正定展开](Radial.md)应用于各中心化标签指标得到。固定标签对 $b$，给定两半径，两点都属于该对的概率为 $(1+c_{rt})/4$。对半径的均衡二值函数 $g$，令 $B(\rho)=\mathbb E[g(|X|)g(|Y|)]$。用 $g$ 重分配 $b$ 前后，该对带来的同标签概率之差为
$$
\frac{2c-B(\rho)-\mathbb E[c_{rt}g(r)g(t)]}{8}
\ \ge\ \frac{c-B(\rho)}8. \tag{1}
$$
这是因为原来属于该对且同标签的概率为 $(1+3c)/8$，新规则还要求两个半径获得同一符号。方向与本身半径独立保证每个最终标签的质量为 $1/4$。不同标签对的贡献可以相加。

### 中位球二值相关系数的上界

**命题。** 若 $g$ 是三维中位球的内外符号，则每个 $0<\rho<1$ 都有 $B(\rho)<c_Q(\rho)$。

先考虑 $0<\rho\le 3/5$。任意均衡半径符号函数的 Hermite 展开只含正偶次项。在旋转不变的二次空间，唯一标准化基函数是 $(|x|^2-3)/\sqrt6$。等质量集合中，$|x|^2-3$ 的积分在最大的一半或最小的一半上分别取极值（比较两个集的差集）。因此任意均衡半径符号的二次权重不超过中位球的二次权重。三维半径密度 $p(r)=\sqrt{2/\pi}\,r^2e^{-r^2/2}$ 满足 $(rp(r))'=(3-r^2)p(r)$。令 $A=R^2$，直接积分算得
$$
\beta=\frac{2R^2p(R)^2}{3}=\frac{4A^3e^{-A}}{3\pi}
\le\frac{36}{\pi e^3}<\frac23.
$$
Parseval 给出 $B(\rho)\le(2/3)\rho^2+(1/3)\rho^4\le(59/75)\rho^2$。同时 $\zeta\ge2\rho/\pi>3\rho/5$，故 $c_Q>(2/5)\rho+(3/25)\rho^2\ge(59/75)\rho^2$。

以下固定 $g$ 为中位球符号。令 $p_\rho(x,y)$ 为三维噪声对的联合密度，$n_x=x/R$ 为球面外法向。密度满足 $\partial_\rho p_\rho=\sum_j\partial_{x_j}\partial_{y_j}p_\rho$，可由高斯特征函数直接验证。对双球积分用两次散度公式，得
$$
 B'(\rho)=4\int_{\partial B_R}\int_{\partial B_R}
 (n_x\cdot n_y)p_\rho(x,y)\,dS_y\,dS_x .
$$
固定一个法向，另一个均匀法向与它的内积在 $[-1,1]$ 上均匀。利用 $\tfrac12\int_{-1}^1u e^{zu}du=(z\cosh z-\sinh z)/z^2$ 并代入 $z=A\rho/(1-\rho^2)$，得
$$
\frac{\pi}4\sqrt{1-\rho^2}\, B'(\rho)
=F_A(\rho)+\left(\frac A\rho-1+\frac1{\rho^2}\right)e^{-A/(1-\rho)},
\qquad F_A(x)=\left(\frac A x+1-\frac1{x^2}\right)e^{-A/(1+x)} . \tag{2}
$$
第二项为正。对 $G(x)=(1+2\arcsin(x)/\pi)/3$，有 $(\pi/4)\sqrt{1-\rho^2}\,c_Q'(\rho)=G(\rho)$。可用有理数界 $2.36<A<2.37$。在 $3/5\le x\le1$，$F_A'(x)$ 的符号由
$$
2+(4-2A)x+(2-2A+A^2)x^2>0
$$
给出。$G$ 也递增。因此下表每个区间 $[u,v]$ 只需验证 $F_A(u)-G(v)>0$。

| $u$ | $v$ | $F_A(u)-G(v)$ 的严格下界 / rigorous lower bound |
|---:|---:|---:|
| $3/5$ | $13/20$ | $0.00607$ |
| $13/20$ | $3/4$ | $0.02462$ |
| $3/4$ | $9/10$ | $0.03835$ |
| $9/10$ | $1$ | $0.01921$ |

[有理数核查程序](../experiments/check_median_ball.py)以确切分数验证表中各项和中位数范围。对中位数，半径分布函数在 $\sqrt a$ 的值是 $\sqrt{2/\pi}\,a^{3/2}\int_0^1 t^2e^{-at^2/2}dt$，被积函数的指数可用交错 Taylor 级数上下夹住。对表中数值，程序用 $A>2.36$ 代入 $F_A$ 的正前因子，$A<2.37$ 给出指数因子的下界；正弦下界给出所需的反正弦上界。由 (2) 得 $B'(\rho)>c_Q'(\rho)$ 于 $3/5\le\rho<1$。两者在 $\rho\uparrow1$ 都趋于 1（球面边界的高斯测度为零），故 $B(\rho)<c_Q(\rho)$。结合 (1) 即得严格不等式。

## English

**Theorem.** Pair the four labels of the regular tetrahedral partition in three-dimensional standard Gaussian space. In either or both pairs, replace the choice between the two labels by the comparison of $|X|$ to its median $R$. Allow either labeling of the two outcomes. Pair membership and the labels in any other pair are retained. Each resulting cell has global mass $1/4$. The new agreement probability is strictly smaller than the tetrahedral value at every $0<\rho<1$. For $0<\rho\le3/5$, any measurable balanced binary function of the active radius may replace the median threshold, independently in either selected pair.

**Proof.** Let $c=(4S_\rho(T)-1)/3$ and $c_Q=(2\zeta+\zeta^2)/3$ with $\zeta=2\arcsin(\rho)/\pi$. The [quadrant comparison](../Disphenoid.md) gives $c>c_Q$. Conditional on the two input radii $r,t$, tetrahedral symmetry gives a four-label channel with diagonal entries $(1+3c_{rt})/16$ and off-diagonal entries $(1-c_{rt})/16$. Averaging gives $\mathbb E c_{rt}=c$. Applying the [angular kernel positivity](Radial.md) to centered label indicators shows $c_{rt}\ge0$. On one replaced pair, the original contribution was $(1+3c)/8$. The new contribution is the expectation of $(1+c_{rt})(1+g(r)g(t))/8$, since the conditional probability that both old labels are in the pair is $(1+c_{rt})/4$. This proves (1). Marginal independence of radius and direction ensures balance.

We show that $B(\rho)=\mathbb E[g(|X|)g(|Y|)]<c_Q(\rho)$ for the median threshold. Every balanced radial sign is even. Its only possible degree-two Hermite component is along $(|X|^2-3)/\sqrt6$. Among sets of fixed mass $1/2$, the upper and lower median halves maximize and minimize the integral of $|X|^2-3$. Thus every balanced radial sign has degree-two weight at most that of the median threshold. Integrating $(rp(r))'=(3-r^2)p(r)$ for the three-dimensional radial density gives this weight as $4A^3e^{-A}/(3\pi)$, where $A=R^2$. The maximum of $A^3e^{-A}$ occurs at $A=3$, which bounds the weight strictly below $2/3$. The remaining Hermite mass starts at degree four. For $\rho\le3/5$ this gives $B\le(59/75)\rho^2$, while $\zeta>3\rho/5$ gives $c_Q>(2/5)\rho+(3/25)\rho^2\ge(59/75)\rho^2$. This argument covers all balanced radial signs.

For the median threshold, differentiate the double integral of the Gaussian density over the ball and use $\partial_\rho p_\rho=\sum_j\partial_{x_j}\partial_{y_j}p_\rho$. Two applications of the divergence theorem leave the boundary integral above. The inner product of a fixed unit vector with a uniform direction on the two-sphere is uniform on $[-1,1]$. Integrating this scalar variable yields (2). The second term there is positive. Direct differentiation shows that $F_A$ is increasing on $[3/5,1]$, since the sign of its derivative is given by the positive quadratic displayed above for $2.36<A<2.37$. Also $G$ is increasing. On the four rational intervals in the table, the strictly positive lower bound for $F_A(u)-G(v)$ proves $B'>c_Q'$. The [exact arithmetic verification](../experiments/check_median_ball.py) encloses the median using the alternating exponential expansion under the radial integral, encloses the exponentials and the endpoint sines by Taylor bounds, and checks all four strict inequalities with rational arithmetic. Both correlations tend to 1 at the upper endpoint. Integration back from 1 proves $B<c_Q$ on $[3/5,1)$, and (1) finishes the proof.
