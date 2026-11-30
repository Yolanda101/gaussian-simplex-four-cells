# 仅按半径分配四个标签 / Four labels determined by the Gaussian radius

## 定理 / Theorem

存在有限整数 $D$，使得对每个 $d\ge D$、每个 $0<\rho<1$，任意仅依赖 $|x|$、且各标签在整个空间测度为 $1/4$ 的可测划分 $\mathcal A$，均满足
$$
S_{\mathcal A}(\rho)<q(\rho)^2<S_T(\rho),
\qquad q(\rho)=1-\arccos(\rho)/\pi .
$$
这里 $q^2$ 是两个正交中心半空间划出的四象限的稳定性，$T$ 是正四面体。标签允许依赖于 $d,\rho$，每个标签的半径集合允许不连通。第二个不等式见[四象限比较](Product-Partitions.md)。该论证没有给出 $D$ 的数值。

There exists a finite integer $D$ such that in every dimension $d\ge D$, for every $0<\rho<1$, *every* measurable four-label rule determined by the radius and globally balanced has smaller agreement probability than the quadrants, hence also than the regular tetrahedron. The radial sets may be disconnected and chosen differently at every dimension and correlation. The dimension threshold is existential.

## 1. 平方半径的局部极限 / Local limit for squared radii

设 $X,Y$ 是标准 $d$ 维高斯，交叉协方差为 $\rho I_d$。令
$$
U=(|X|^2-d)/\sqrt{2d},\quad V=(|Y|^2-d)/\sqrt{2d},\quad
\delta=\sqrt{2(1-\rho^2)},\quad M=(U+V)/2,\quad H=(U-V)/\delta .
$$
If $d_j\to\infty$ and $\rho_j\to r\in[0,1]$, the density of $(M,H)$ converges uniformly, and in total variation, to the centered Gaussian density of covariance $\operatorname{diag}((1+r^2)/2,1)$. In particular, the normalization also works at the limiting correlation $r=1$.

Indeed, $(M,H)$ is a normalized sum of $d$ independent vectors. One summand, written using independent standard normals $G,L$, is
$$
\left(\frac{(1+\rho)(G^2-1)+(1-\rho)(L^2-1)}{2\sqrt2},\,GL\right).
$$
It has covariance $\operatorname{diag}((1+\rho^2)/2,1)$ and uniformly bounded third absolute moment. Its characteristic function at $(t,s)$ has modulus $\det(I+4B^2)^{-1/4}$, with $B_{11}=t(1+\rho)/(2\sqrt2)$, $B_{22}=t(1-\rho)/(2\sqrt2)$, $B_{12}=B_{21}=s/2$. Since $\det(I+4B^2)\ge1+4\operatorname{tr} B^2\ge 1+t^2+s^2$, for $d\ge8$ the normalized sum has characteristic function bounded by
$$
(1+(t^2+s^2)/d)^{-d/4}\le (1+(t^2+s^2)/8)^{-2}.
$$
This bound is integrable on $\mathbb R^2$. A second-order expansion using the third-moment bound gives pointwise convergence of the characteristic functions. Dominated convergence and Fourier inversion give uniform convergence of densities. The bounded second moments control the tails, giving total variation convergence.

上述表示把两半径的差除以自身的标准差。即使 $\rho\to1$，两个新坐标仍保有非退化的二维局部极限。证明利用特征函数的可积上界，所得局部密度收敛比普通中心极限定理更强。

## 2. 内部正相关 / Correlations away from the endpoints

Write $a=\Phi^{-1}(3/4)$, $c=a^2$, and $J_t(p,p)=\mathbb P(Z\le\Phi^{-1}(p),W\le\Phi^{-1}(p))$ for standard normal variables of correlation $t$. For $d_j\to\infty,\rho_j\to r\in(0,1)$, the first section and the invertible transformation back to $(U,V)$ give total variation convergence to the standard normal pair of correlation $r^2$. To account for the varying linear transformation, first compare to the same transformation applied to the limiting Gaussian, whose nonsingular covariance converges. A rule given by sets of $U$ of mass $1/4$ therefore has masses $1/4+o(1)$ under a standard Gaussian. Borell's two-set inequality bounds the resulting agreement by $\sum_i J_{r^2}(p_i,p_i)$ for those four masses. The error from total variation is uniform over the choice of the sets. Thus
$$
\limsup_j S_{\mathcal A_j}(\rho_j)\le 4J_{r^2}(1/4,1/4)<q(r)^2 .
\tag{1}
$$
[Borell's inequality, with proof](https://arxiv.org/abs/1210.4126)

For the strict inequality, differentiating the bivariate distribution function in the correlation gives $\partial_t J_t(1/4,1/4)=e^{-c/(1+t)}/(2\pi\sqrt{1-t^2})$. This follows by integrating $\partial_t p_t(x,y)=\partial_x\partial_y p_t(x,y)$ for the bivariate Gaussian density. The sign of the derivative of $4J_{r^2}-q(r)^2$ is the sign of $h(r)-q(r)$, where
$$
h(r)=\frac{2r}{\sqrt{1+r^2}}e^{-c/(1+r^2)},\qquad
h'(r)=\frac{2e^{-c/(1+r^2)}}{(1+r^2)^{3/2}}
       \left(1+\frac{2cr^2}{1+r^2}\right).
$$
For clarity, set $b=0.70$, $e=0.90$, $c_0=0.67^2$, $c_1=0.68^2$. Here $c_0<c<c_1$. On $[0,b]$, $h'\ge 2e^{-c_1}/(1+b^2)^{3/2}>q'(b)$. On $[b,e]$,
$$
h'\ge\frac{2e^{-c_1/(1+b^2)}}{(1+e^2)^{3/2}}
             \left(1+\frac{2c_0b^2}{1+e^2}\right)>q'(e).
$$
On $[e,1]$, $h(r)\ge h(e)>1\ge q(r)$. Thus $h-q$ crosses zero once, from negative to positive. Since the difference of agreement probabilities vanishes at both endpoints, it is strictly negative inside. All displayed strict numerical comparisons are verified with rational interval arithmetic. [Verification](../experiments/check_scalar_bounds.py)

在内部相关区间，总变差收敛允许半径集合随维数任意变化。对每一格应用 Borell 不等式，再用导数只变号一次证明式 (1)。这一步在任意远离端点的紧区间上一致。

## 3. 接近完全相关 / The endpoint of perfect correlation

For any $d_j\to\infty$, $\rho_j\to1$, and globally balanced radial rules, we claim
$$
\liminf_j\frac{1-S_{\mathcal A_j}(\rho_j)}{\delta_j}
   \ \ge\ 2\sqrt{2/\pi}\,\phi(a)
   \ >\ \sqrt2/\pi
   \ =\lim_j\frac{1-q(\rho_j)^2}{\delta_j}.
\tag{2}
$$
Here $\phi$ is the standard normal density. The strict inequality is equivalent to $\sqrt2 e^{-c/2}>1$ and is verified in the same certificate.

To prove (2), pass to a subsequence realizing a finite lower limit; an infinite one already suffices. Let $f_{i,j}$ be the four cell indicators in the real coordinate $U$, extended arbitrarily as a partition outside its support. Let $p_j(m,h)$ be the joint density in section 1. With $\delta=\delta_j$ the normalized loss equals
$$
\frac{1}{2}\sum_i\iint p_j(m,h)
\frac{|f_{i,j}(m+\delta h/2)-f_{i,j}(m-\delta h/2)|}{\delta}\,dm\,dh .
\tag{3}
$$
We give the compactness details because both the sets and the correlation may vary. On every fixed rectangle in $(m,h)$ the density converges uniformly to $\phi(m)\phi(h)>0$. Using $|h|<1$ in (3), the integral of $|f_{i,j}(x-\delta h)-f_{i,j}(x)|$ over $x$ in a fixed bounded interval and $|h|<1$ is $O(\delta)$, by the change of midpoint variable and enlarging the interval by one. Take a smooth nonnegative mollifier $\psi$ supported in $(-1,1)$ of integral one. The $L^1$ distance on each such interval from $f_{i,j}$ to $\int\psi(h)f_{i,j}(x-\delta h)\,dh$ is $O(\delta)$. The mollification's derivative has bounded $L^1$ norm there, by the same bound multiplied by $\|\psi'\|_\infty/\delta$ and $\int\psi'=0$. One-dimensional compactness for functions of bounded variation and a diagonal subsequence then give local $L^1$ convergence to four indicators $f_i=\mathbf1_{A_i}$. The marginal laws of $U$ converge in total variation to standard normal (its law is independent of $\rho$, so section 1 may be applied at $\rho=0$). It follows that $\gamma(A_i)=1/4$.

For each fixed $h$, the signed difference quotients in (3) converge distributionally to $h\,Df_i$. Indeed, move the two translations onto a smooth test function and use local $L^1$ convergence. On $|m|<R$ this gives, by testing with smooth functions bounded by $\phi(m)$,
$$
\liminf_j\int_{-R}^{R}\phi(m)
 \frac{|f_{i,j}(m+\delta h/2)-f_{i,j}(m-\delta h/2)|}{\delta}\,dm
 \ \ge\ |h|\int_{(-R,R)}\phi\,d|Df_i|.
$$
On $|m|,|h|\le R$ replace $p_j$ from below by $(1-o(1))\phi(m)\phi(h)$. Fatou's lemma followed by $R\to\infty$ bounds (3) from below in the limit by $\frac12\sqrt{2/\pi}\sum_i\int\phi\,d|Df_i|$. Each integral is at least $\phi(a)$ by one-dimensional Gaussian isoperimetry. For an elementary verification, in quantile coordinates write $I(u)=\phi(\Phi^{-1}(u))$, extended by zero at the endpoints. This profile is symmetric and concave (its second derivative is $-1/I$), hence $I(u)+I(v)\ge I(u+v)$ if $u+v\le1$. An interval $(u,v)$ of mass $v-u$ contributes $I(u)+I(v)=I(u)+I(1-v)\ge I(v-u)$ to the perimeter. Locally finite-perimeter sets on the line are countable unions of disjoint interval components up to null sets, with coincident endpoints merged. Summing and using the same inequality gives perimeter at least $I(1/4)=\phi(a)$. This proves (2).

相关趋近 $1$ 时，单用总变差误差可能盖过噪声损失。式 (3) 把损失化为指标函数的一维平移差。若归一化损失有界，卷积紧性给出仍然均衡的极限划分。高斯加权周长的下半连续性与一维高斯等周不等式给出系数 $2\sqrt{2/\pi}\phi(a)$，严格高于四象限的 $\sqrt2/\pi$。该步骤允许四个半径集合在随维数和相关系数变化时产生细小振荡。

## 4. 小相关与合并 / Small correlation and conclusion

Each radius rule is invariant under central reflection, so its centered indicators have Hermite levels at least two. Parseval gives $S_{\mathcal A}(\rho)\le1/4+3\rho^2/4$. Since $q^2>1/4+\rho/\pi$, the quadrants strictly dominate for $0<\rho\le4/(3\pi)$, in every dimension. If no common $D$ existed, choose violations with $d_j\to\infty$ and pass to a convergent subsequence of correlations. The small-correlation bound, (1), and (2) exclude all possible limits.

小相关部分对每个维数成立。倘若不存在统一的 $D$，便可选取维数趋于无穷的一串违反例。取相关系数的收敛子列，三个区间分别排除其全部极限。这仍留下有限维中相关系数较大时任意径向划分的问题，以及维数不受限的一般非径向划分问题。
