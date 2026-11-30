# 伸缩与相关参数导数 / Dilation and differentiation in the correlation

设四等分是固定 $0<\rho<1$ 时的全局最大化分割，在质心张成的有效空间内工作。先处理有效秩为三的投影估计，最后用一个独立高斯坐标给出适用于所有秩的判据。对三维法向平移取投影后，伸缩的剩余法向速度由 OU 得分对 $\rho$ 的导数控制。导数始终在**保持分割固定**时计算。下文给出体积分形式，避免假设界面上得分梯度的倒数有界。

Work in $\mathbb R^3$. Suppose the balanced partition $A$ globally maximizes agreement at a fixed $0<\rho<1$ and its four Gaussian centroids span $\mathbb R^3$. Write $Q_i=T_\rho1_{A_i}$. On the reduced interface $\Sigma_{ij}$ orient $N$ from cell $i$ into cell $j$. Put

$$
w=|\nabla(Q_i-Q_j)|,\qquad d=x\cdot N,\qquad t_v=v\cdot N,\qquad p=\partial_\rho(Q_i-Q_j).
$$

Interface integrals sum over $i<j$, with $d\sigma$ equal to Gaussian density times surface measure. Write $\langle h,k\rangle_w=\int w h k\,d\sigma$, and $P$ for orthogonal projection onto the three-dimensional space of translations $\{t_v\}$. Define $r=(I-P)d$. The normal relation $\nabla(Q_i-Q_j)=-wN$ holds on regular interfaces, with $w>0$ surface-almost everywhere for a maximizer. The interface regularity and the translation and dilation variation formulas appear in [Heilman, Lemmas 2.4, 4.6, 5.3 and 5.5](https://www.stevenheilman.org/~heilman/papers/hyper.pdf).

## 结论 / Result

For any $v\in\mathbb R^3$ one has

$$
\|r\|_w^2\le -\rho\int r p\,d\sigma,\qquad
\int t_v p\,d\sigma=-\frac{\langle t_v,d\rangle_w}{\rho(1+\rho)}. \tag{1}
$$

The unweighted signed fluxes here have the bulk or cutoff interpretation given below. If $h=p/w$ belongs to $L^2(w\,d\sigma)$, the integrals in (1) are absolutely convergent, and

$$
Pd=-\rho(1+\rho)Ph,\qquad
\|(I-P)d\|_w\le\rho\|(I-P)h\|_w. \tag{2}
$$

In particular, if $p=0$ on the interfaces, then $d=0$ almost everywhere there. Each cell is invariant, up to null sets, under dilations about the origin. The [classification of conical global maximizers](Conical-Optimizers.md) then gives regular tetrahedral cells. More generally, if $h=t_v$, the cells are conical about $z=-\rho(1+\rho)v$. Global maximality at a single correlation has yet to imply the vanishing hypothesis.

## 满秩证明 / Full-rank proof

For a vector field $W(x)$ of the form $ax+v$ and cellwise smooth functions $g_i$ with polynomial growth of the needed derivatives, define the signed flux by

$$
D_W(g)=\sum_i\int_{A_i}\big[W\cdot\nabla g_i+(\operatorname{div}W-x\cdot W)g_i\big]\,d\gamma_3.
$$

With a smooth compact cutoff $\eta$ this gives $D_{\eta W}(g)=\int\eta(W\cdot N)(g_i-g_j)\,d\sigma$ by Gauss–Green. Taking smooth radial cutoffs, equal to one on $B_R$ and zero beyond $B_{2R}$, recovers $D_W(g)$ by dominated convergence in the volume integral. In particular, for $f_W=W\cdot N$, choose $g_i=-W\cdot\nabla Q_i$. Monotone cutoffs and the interface normal relation show $\|f_W\|_w^2=D_W(g)<\infty$. Polarization gives the corresponding cross products. The flux against $p$ in (1) is $D_W(\partial_\rho Q)$ for any field $W(x)=ax+v$ with the indicated normal speed. These OU derivatives have at most polynomial growth by differentiating the Gaussian kernel. If $p=0$ on interfaces the cutoff fluxes all vanish.

Use the Lagrangian $\mathcal L=S_\rho/2-\sum_i\lambda_i\gamma(A_i)$ for which the maximizing partition is stationary. Indeed the derivative of the cell volumes in the three translation directions has rows $-m_i^\mathsf T$, where $m_i=\int_{A_i}x\,d\gamma_3$. It maps onto the three-dimensional zero-sum space. Perturbations can thus be corrected by translations using the implicit function theorem, yielding one choice of multipliers for which $D_W(Q-\lambda)=0$ for smooth compact fields, and by cutoff for polynomial fields. For the family of similarities $x\mapsto e^s x+b$, let $H$ denote the symmetric Hessian of $\mathcal L$ at the identity. The mass-preserving locus of this four-parameter family is smooth and its tangent has codimension three. $H$ is nonpositive on that tangent by maximality and stationarity.

For a similarity path $F_s$ with initial velocity $V$, let $G_{s,i}(x)=(T_\rho1_{F_s A_i})(F_s x)$ be its material score. Then

$$
H(W,V)=D_W(G'_0). \tag{3}
$$

To check (3), vary first along $F_s\circ F_t^W$ in $t$ and pull the volume integral back to the fixed cells. The flux at fixed $s$ is the sum of the integrals of $\operatorname{div}[W(G_{s,i}-\lambda_i)\phi_s]$ over $A_i$, with $\phi_s$ the pulled-back Gaussian density. When differentiating in $s$, the density term is $D_{(\partial_s\log\phi_s)|_0 W}(Q-\lambda)=0$ by stationarity. The remaining term gives (3). All derivatives of the densities here have locally uniform polynomial-Gaussian envelopes. Stationarity removes the mixed acceleration of the composed similarities.

Put $\alpha=\rho^{-2}-1$ and $\beta=\rho^{-1}-1$. Under translation by $sv$ the material score is $Q_i(x-\beta sv)$, hence $G'_{0,i}=-\beta v\cdot\nabla Q_i$. Under $F_s(x)=e^sx$ the exact material score is

$$
G_{s,i}(x)=T_{\rho_s}1_{A_i}((\rho/\rho_s)x),\qquad
\rho_s^2=1-e^{-2s}(1-\rho^2)
$$

for $s$ sufficiently close to zero. Differentiation gives $G'_{0,i}=\alpha(\rho\partial_\rho Q_i-x\cdot\nabla Q_i)$. Using (3) and the cutoff flux identity yields

$$
H(W,v)=\beta\langle f_W,t_v\rangle_w,\qquad
H(W,x)=\alpha\big[\langle f_W,d\rangle_w+\rho D_W(\partial_\rho Q)\big]. \tag{4}
$$

Here $x$ denotes the field $x\mapsto x$. The Gram matrix of translations is positive definite. If $\|t_v\|_w=0$, positivity of $w$ almost everywhere implies $v\cdot N=0$ surface-almost everywhere. Each first volume derivative under translation is then zero by cutoff, so $v\cdot m_i=0$ for all $i$. Full centroid rank implies $v=0$. Consequently $H$ is positive definite on the three-dimensional translation subspace.

Choose $z$ with $t_z=Pd$ and put $R(x)=x-z$. The first identity of (4) makes $R$ Hessian-orthogonal to every translation. If $H(R,R)>0$, its span with the translations is a positive four-dimensional subspace. It would intersect the zero-volume tangent nontrivially, contradicting nonpositivity on that tangent. Thus $H(R,R)\le0$. Equation (4) gives

$$
H(R,R)=H(R,x)=\alpha\big[\|r\|_w^2+\rho D_R(\partial_\rho Q)\big].
$$

This gives the first inequality of (1). Compute $H(x,v)=H(v,x)$ in (4) and use $\beta/\alpha=\rho/(1+\rho)$ to obtain the second identity. Orthogonal projection and Cauchy–Schwarz give (2).

Finally $r=0$ implies $(x-z)\cdot N=0$ at almost every interface. The Gauss–Green formula then gives $(x-z)\cdot\nabla 1_{A_i}=0$ distributionally. In polar coordinates about $z$ the radial distributional derivative vanishes away from the apex, so almost every radial section has a single label almost everywhere. This gives dilation-invariant representatives. When $p=0$, (1) gives $r=0$ and $Pd=0$, so $z=0$.

**中文说明。** 三个平移方向在拉格朗日函数的二阶型上严格为正。保持四个质量的切空间余维为三，其二阶型非正。因此从伸缩速度 $x\cdot N$ 中减去加权正交投影后，剩下的方向也必须具有非正二阶型。公式 (4) 再把该二阶型化成伸缩余项的平方加上一个相关参数导数。这一投影与直接求解体积方程组所得的补偿平移可以不同。式 (1) 在固定极值分割上成立。若能进一步证明某个满秩极值分割在所有界面上满足 $p=0$，它就只能是正四面体。低秩分割的平移方向少于三个，不能直接沿用这里的维数论证。

## 一个标量判据，适用于所有秩 / A scalar criterion in every rank

Let $A$ be any global four-cell maximizer in dimension $n\ge3$. Define the mixed derivative with the partition fixed as $\rho$ changes, and the dilation applied to every cell:

$$
M_\rho(A)=\left.\frac12\partial_\rho\partial_s S_\rho(e^s A)\right|_{s=0}=D_x(\partial_\rho Q).
$$

The last equality follows by applying the first-variation flux at each correlation before differentiating its bulk integral. The dilation alone can change the four masses. Nevertheless,

$$
-\rho M_\rho(A)\ \ge\ \frac{1}{1+\rho}
   \sum_{i<j}\int_{\Sigma_{ij}}|\nabla(Q_i-Q_j)|\,|x\cdot N_{ij}|^2\,d\sigma. \tag{5}
$$

At full centroid rank, (1) actually gives $-\rho M_\rho(A)\ge\|(I-P)d\|_w^2+\|Pd\|_w^2/(1+\rho)$ upon writing $d=r+Pd$. For every rank, (5) implies that a global maximizer is a centered cone if and only if $M_\rho(A)\ge0$. Indeed the inequality forces its radial normal speed to vanish. Conversely the pure dilation leaves every conical cell fixed, so its mixed derivative is zero. For fixed $n,\rho$ the original conjectured upper bound is therefore equivalent to the existence of a global maximizer with $M_\rho(A)\ge0$, by the [classification of conical maximizers](Conical-Optimizers.md).

**Proof of (5).** The cylinder $A\times\mathbb R$ is still globally maximizing. For four prescribed masses, the dimension reduction theorem gives the same optimum in every ambient dimension at least three. A better competitor in the lifted dimension would therefore yield a better competitor in the original one. [Heilman–Tarter, Theorem 1.9](https://arxiv.org/pdf/2011.05583)

At any such maximizer there are three independent compactly supported volume-correction fields, including at lower centroid rank. Indeed an annihilating coefficient vector $a$ for all volume derivatives makes the distributional gradient of $\sum_i a_i1_{A_i}$ zero: test the divergence formula against all compact smooth fields after absorbing the positive Gaussian density into the field. A function with zero distributional gradient on Euclidean space is constant. Since all four cells have positive mass, all $a_i$ coincide. Thus the derivative map is onto the three-dimensional zero-sum space. The implicit function theorem supplies exact volume corrections, and the stationary Lagrangian Hessian is nonpositive on any first-order volume-preserving direction. Use this argument on the cylinder.

For an extra coordinate $z$, take a bounded smooth odd $k$ and the velocity field $V(x,z)=(k(z)x,0)$. It has zero first volume derivative by oddness. Its flow is $(x,z)\mapsto(e^{sk(z)}x,z)$. The transported material score derivative at $(x,z)$ equals

$$
k(z)\,x\cdot\nabla Q_i(x)
+(T_\rho k)(z)\,[\alpha\rho\,\partial_\rho Q_i(x)-\rho^{-2}x\cdot\nabla Q_i(x)].
$$

To verify this, condition on the second observation's extra coordinate $u$. The cell inside the OU operator is then $e^{sk(u)}A_i$ and the score is evaluated at $e^{sk(z)}x$. The derivative at a fixed evaluation point for dilation of the cell is $\alpha\rho\partial_\rho Q_i-\rho^{-2}x\cdot\nabla Q_i$, by subtracting the derivative of the moving point from the material dilation formula above. Conditional expectation of $k(u)$ is $T_\rho k(z)$.

Apply the same transported-flux identity (3) to this flow. Its density derivative multiplying $Q-\lambda$ again vanishes by stationarity and cutoff. All differentiated fixed-domain integrals are dominated near zero by polynomial-Gaussian envelopes since $k$ is bounded; the velocity has no $z$ component. Setting $C_k=\langle k,T_\rho k\rangle_{L^2(\gamma_1)}$ and $V_k=\|k\|_{L^2(\gamma_1)}^2$ gives

$$
0\ge H(V,V)=\alpha\rho\,C_k M_\rho(A)+(\rho^{-2}C_k-V_k)\|d\|_w^2.
$$

Take $k(z)=j\tanh(z/j)$ and let $j\to\infty$. These functions converge to $z$ in $L^2(\gamma_1)$, so $V_k\to1$ and $C_k\to\rho$ by contraction and $T_\rho z=\rho z$. Rearrangement gives (5).

**中文结论。** 对任何全局极值者，纯伸缩在相关参数上的混合导数 $M_\rho(A)$ 都非正。只要它取零，式 (5) 就迫使所有界面的径向法向速度为零，进而得到正四面体。证明把分割延拓成柱集，再用新增坐标对伸缩速度作均值为零的调制，所以在质心秩低于三时也能保持一阶体积约束。仍缺少的是证明至少一个全局极值者取到这个零值。

## 同一个平衡分割可取两种符号 / One balanced partition exhibits both signs

Let $a=\Phi^{-1}(3/4)$ and label by the two bits $(1_{\{|x_1|\le a\}},1_{\{x_2\ge0\}})$. The four labels have mass $1/4$. Write $\phi,\Phi$ for the standard normal density and distribution function, $k=\sqrt{(1-\rho)/(1+\rho)}$, $b=1-\arccos(\rho)/\pi$, and $K=\Phi(ak)+\Phi(a/k)-1$. For this partition

$$
M_\rho(A)=2a\phi(a)\frac{d}{d\rho}\,[b(2K-1)] .
$$

Indeed the sign bit agrees with probability $b$, independently of the interval bit. With interval half-width $t$, the interval-bit agreement is $1-2\Pr(|X|\le t)+2\Pr(|X|,|Y|\le t)$ for correlated standard normals. Differentiation in $t$ at $a$ gives $4\phi(a)(2K-1)$, since $K=\Pr(|Y|\le a\mid X=a)$. Dilation changes $t$ at rate $a$.

Near $\rho=0$, put $u=\operatorname{artanh}(\rho)$. Taylor expansion of $\Phi(ae^u)+\Phi(ae^{-u})-1$ gives $K=1/2+a\phi(a)(1-a^2)u^2+O(u^4)$. Here $a<1$, so $M_\rho(A)>0$ for small positive $\rho$. As $\rho\uparrow1$, $k\downarrow0$, $b=1-2\arctan(k)/\pi$, and $dK/dk=a\phi(ak)-(a/k^2)\phi(a/k)\to a\phi(0)>0$. Since $K\to1/2$, the derivative of $b(2K-1)$ in $k$ is positive near zero, hence $M_\rho(A)<0$ near $\rho=1$. Balance alone permits either sign. 在这个例子里，两位标签分别记录是否落在中心区间和第二坐标的符号。四块质量在所有相关参数下都相等，而 $M_\rho$ 从正值变为负值。
