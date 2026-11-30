# Reproducing the certificates / 计算证书复核

All seven programs completed with exit status 0 on 30 November 2026 using CPython 3.12.3 and its standard library. The run used a clean copy of the eight Python source files in `experiments/`, including the shared angular integration module. The programs use exact integer or fraction arithmetic for assertions. Decimal approximations below are identified where applicable. The mathematical reductions from general partitions to the finite computations are proved in the manuscript and its supplements.

2026 年 11 月 30 日，在仅含八个 Python 源文件的独立目录中，使用 CPython 3.12.3 标准库复算，七个程序均正常退出。程序使用整数或有理数作出严格判断。论文与证明附录给出每项判断所依据的数学归约及适用条件。

## Commands / 运行命令

Run from the repository root. Keep Python assertions enabled. 在仓库根目录执行，保留 Python 的断言检查。

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 experiments/check_product.py
python3 experiments/check_octant_grid.py
python3 experiments/check_quartile_maps.py
python3 experiments/check_unrestricted_grid.py
python3 experiments/check_quartile_angles.py
python3 experiments/check_scalar_bounds.py
python3 experiments/check_median_ball.py
```

## Results / 复算结果

| Program / 程序 | Verified result / 核验结果 |
| --- | --- |
| [check_product.py](experiments/check_product.py) | Six rational lower bounds on the tetrahedral Hermite energies. The endpoint gap over the quadrant value exceeds 0.0008 at $\rho=23/27$. 前六阶 Hermite 系数下界均通过，端点处超过四象限的差值严格大于 0.0008。 |
| [check_octant_grid.py](experiments/check_octant_grid.py) | Of the 105 balanced octant matchings, 9 are optimal and 8 are runners-up. At $\rho=1/2$ their values are $4/9$ and $5/12$. 三维八个卦限的 105 种匹配中，9 个最优、8 个次优，半相关时的对应值如左。 |
| [check_quartile_maps.py](experiments/check_quartile_maps.py) | All $4^{15}$ even-sign-flip-equivariant assignments (up to label translation) lie strictly below the tetrahedron for $0<\rho\le11/20$. At $\rho=1/2$ their maximum lies between $557256008037/1250000000000$ and $17835854371327/40000000000000$. 证书覆盖全部偶数坐标变号等变标记，半相关时最大值的严格包围区间由左侧两个分数给出。 |
| [check_unrestricted_grid.py](experiments/check_unrestricted_grid.py) | All balanced quartile-grid labelings satisfy $H_4(1/2)\le0.451115075413575$. Enumeration gives 9,714 reflection-ordered single-color shapes and 729 layer profiles. Rational bounds at 13 anchors, together with interpolation, cover $0<\rho\le0.96$. 全部均衡四分位网格标记均适用，覆盖区间内无对称性假设。 |
| [check_quartile_angles.py](experiments/check_quartile_angles.py) | All 24 angle intervals passed. The smallest certified endpoint margin was approximately 0.001996478. Subadditivity extends the estimate to $0<\theta\le9/25$. Combined with the previous program, the full grid comparison holds for $0<\rho<1$. 24 个角度区间均通过，结合前项覆盖所有正相关系数。 |
| [check_scalar_bounds.py](experiments/check_scalar_bounds.py) | All nine strict scalar inequalities passed, including the radial perimeter gap (reported lower endpoint 0.12229264) and the final slab derivative comparison (0.01399968). 径向分割和平行条带证明所用的九项标量估计均通过。 |
| [check_median_ball.py](experiments/check_median_ball.py) | The squared median radius lies strictly between 2.36 and 2.37. Four interval comparisons for the derivative bound give gaps greater than 0.00607, 0.02462, 0.03835 and 0.01921. 三维中位球的半径平方及四段导数下界均通过。 |

The [angular integration module](experiments/quartile_angle_weights.py) supplies certified quartile transition probabilities for the fifth program. The full-grid theorem concerns the three-dimensional $4\times4\times4$ quantile grid. The conjecture for arbitrary measurable partitions remains open.

[角度积分模块](experiments/quartile_angle_weights.py)为第五个程序提供带误差界的网格转移概率。完整网格定理适用于三维的 64 个四分位网格单元。任意可测四等分的猜想仍待解决。
