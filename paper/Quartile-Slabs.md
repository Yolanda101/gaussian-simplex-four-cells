# 一维四分位平行条带 / Four parallel Gaussian quartile slabs

Let $X,Y$ be standard Gaussian vectors with cross-covariance $\rho I$, $0<\rho<1$. Give each input the quartile label of its projection onto a fixed line, obtaining four parallel equal-mass slabs. With $q(\rho)=1-\arccos(\rho)/\pi$, the slab agreement probability satisfies
$$
S_{\rm slab}(\rho)<q(\rho)^2<S_T(\rho).
$$
The middle expression is the quadrant stability. The right-hand inequality is [proved separately](Product-Partitions.md). The result concerns all four-cell equal-measure slab partitions with consecutive intervals along one projection, up to null boundaries and permutation of labels.

在任一固定直线投影上按四分位数分配标签，得到四个各占 $1/4$ 高斯测度的平行条带。对所有正相关系数，它的稳定性严格低于两个正交半空间产生的四象限，因此也低于正四面体。

## Proof / 证明

Put $a=\Phi^{-1}(3/4)$, $c=a^2$, so the cuts are $-a,0,a$. Denote the standard bivariate normal density by $p_\rho$. Integrating $\partial_\rho p_\rho=\partial_x\partial_y p_\rho$ over each interval squared gives
$$
S_{\rm slab}'(\rho)
=2p_\rho(0,0)+4p_\rho(a,a)-4p_\rho(a,0)
=\frac{1+2K(\rho)}{\pi\sqrt{1-\rho^2}},
$$
where $K(r)=e^{-c/(1+r)}-e^{-c/(2(1-r^2))}$. The derivative of $q^2$ is $(1+2\arcsin(r)/\pi)/(\pi\sqrt{1-r^2})$. Hence the derivative difference has the sign of $F(r)=K(r)-\arcsin(r)/\pi$. The function $K$ is strictly increasing.

* On $(0,1/2]$ the exponents give $K\le0$. On $[1/2,0.70]$, $K\le K(0.70)<1/6\le\arcsin(r)/\pi$.
* On $[0.70,0.91]$, put $t=c/(2(1-r^2))$. Differentiating the negative exponential term alone gives
  $$
  \pi\sqrt{1-r^2}\,K'(r)\ \ge\
  \frac{\pi cr}{(1-r^2)^{3/2}}\exp\!\left(-\frac c{2(1-r^2)}\right).
  $$
  The right-hand side is a positive constant times $r\,t^{3/2}e^{-t}$, which increases on this interval since $t<3/2$. Its value at $0.70$ exceeds one. Consequently $F$ increases strictly there.
* On $[0.91,1)$, $K(r)\ge K(0.91)>1/2\ge\arcsin(r)/\pi$.

Thus $F$ crosses zero exactly once, from below. Since $S_{\rm slab}-q^2$ tends to zero at both endpoints, it is strictly negative inside. The constants follow by enclosing $a$ between $0.67$ and $0.68$ and evaluating elementary Taylor polynomials with rational remainder bounds. [Rational certificate](../experiments/check_scalar_bounds.py)

对二维高斯密度使用 $\partial_\rho p_\rho=\partial_x\partial_y p_\rho$，再在每个条带的直积上积分，可把导数转为三个阈值的边界贡献。与四象限导数相减后只需判定 $F$ 的符号。它在 $r\le0.70$ 时为负，在 $0.70$ 至 $0.91$ 之间严格递增，在 $r\ge0.91$ 时为正。两种稳定性在 $r=0,1$ 取相同端点值，遂有开区间内的严格比较。
