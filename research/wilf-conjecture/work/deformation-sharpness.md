# 纤维亏损的锐常数

本记录是 [形变路线](deformation-route.md) 的独立深化，保留其原始文件与原始核验结果。记录日期为 2026-09-06，未联网检索研究文献。原有 \(D\ge\Lambda/(h+1)\) 可以改进为最优的普遍常数界 \(D\ge\Lambda/2\)，进而缩小固定 multiplicity 的潜在反例窗口。

## 更强的顶端刚性

设 \(B\subseteq\mathbb N^d\) 是有限下闭集，包含每个单位向量；\(\lambda_i>0\)。记

\[
\Lambda=\max_i\lambda_i,
\qquad M=\max_{a\in B}\lambda\cdot a,
\qquad
\delta_i(a)=M-\lambda\cdot t_i(a),
\]

\[
\Delta=\max_{i,a}\delta_i(a),
\qquad D=\sum_{i,a}\delta_i(a).
\]

其中 \(t_i(a)\) 是第 \(i\) 个方向上包含 \(a\) 的纤维顶端。由于所有亏损非负，\(D\ge\Delta\)。

**定理。** 如果 \(B\) 不是完整总次数单纯形，那么

\[
\boxed{D\ge\Delta\ge\frac{\Lambda}{2}.}
\tag{1}
\]

**证明。** 反设 \(\Delta<\Lambda/2\)。选 \(i\) 使 \(\lambda_i=\Lambda\)，并把 \(B\) 按第 \(i\) 个坐标写成投影及高度：

\[
C=\{a\in B:a_i=0\},
\qquad
q(a)=\max\{t\in\mathbb N:a+t e_i\in B\}.
\]

投影 \(C\) 下闭。所有方向的纤维顶端权重都在 \([M-\Delta,M]\) 内，所以任意两个顶端的权重差绝对值都不超过 \(\Delta\)。

对任意 \(j\ne i\)，令 \(n_j e_j\) 为第 \(j\) 条坐标轴的端点。必有

\[
q(n_j e_j)=0.
\tag{2}
\]

否则 \(n_j e_j\) 与 \(n_j e_j+e_i\) 都在 \(B\) 中，并且都是第 \(j\) 个方向的纤维顶端。后一断言来自下闭性：若其中任一点能沿 \(j\) 方向继续，便会推出 \((n_j+1)e_j\in B\)，与轴端点定义矛盾。但这两个顶端权重相差 \(\Lambda>\Delta\)，不可能同属上述区间。

令 \(n=q(0)\ge1\)。沿 \(j\) 轴，整数高度从 \(q(0)=n\) 降到式 (2) 的零，故至少有一次正的相邻下降。若下降量为 \(r\ge1\)，则对应两个第 \(i\) 个方向的纤维顶端权重差为 \(r\Lambda-\lambda_j\)。因此

\[
|r\Lambda-\lambda_j|\le\Delta<\frac\Lambda2
\quad\Longrightarrow\quad
\lambda_j>\frac\Lambda2.
\tag{3}
\]

现在取任意相邻的 \(a,a+e_j\in C\)。下闭性给出整数落差

\[
r=q(a)-q(a+e_j)\ge0,
\qquad
|r\Lambda-\lambda_j|\le\Delta.
\]

式 (3) 排除 \(r=0\)；\(\lambda_j\le\Lambda\) 排除 \(r\ge2\)。故每条投影邻边上的落差都恰为 \(1\)。从原点沿任一坐标路径到 \(a\)，得到

\[
q(a)=n-|a|.
\tag{4}
\]

于是 \(C\subseteq\{a:a_i=0,\ |a|\le n\}\)。如果包含关系严格，选择右边不在 \(C\) 中、总次数最小的点 \(b\)。取 \(b_j>0\) 并令 \(a=b-e_j\)，则 \(a\in C\)，且由式 (4)，\(q(a)\ge1\)。因为 \(a+e_j\notin C\)，\(a\) 与 \(a+e_i\) 都是第 \(j\) 个方向的纤维顶端：任何向前延长经下闭性都会把 \(a+e_j\) 放回 \(C\)。两顶端权重又相差 \(\Lambda\)，矛盾。

所以 \(C\) 是完整的 \((d-1)\) 维总次数单纯形，式 (4) 随即给出

\[
B=\{a\in\mathbb N^d:|a|\le n\}.
\]

这与非单纯形假设矛盾。若 \(d=1\)，每个有限下闭集本来就是完整单纯形，非单纯形假设无实例。证毕。

## 常数不能再提高

抽象下闭集

\[
B=\{(0,0),(1,0),(2,0),(0,1)\},
\qquad \lambda=(1,2)
\]

只有一项非零顶端亏损：第二个方向在 \((1,0)\) 处的亏损为 \(1\)。因此 \(D=\Delta=1=\Lambda/2\)。这个特定权重例不是实际 Apéry 代表，因为 \((2,0)\) 与 \((0,1)\) 等权。

即使限制到实际半群，常数也不能统一改成任何大于 \(1/2\) 的数。考虑

\[
S_k=\langle4,4k+1,8k+3\rangle,
\qquad k\ge1,
\qquad N=4k+1.
\]

模 \(4\) 的 Apéry 集为

\[
\operatorname{Ap}(S_k,4)=(0,N,2N,2N+1).
\]

四个值的残数依次为 \(0,1,2,3\)；检查非零值的两两相加即可验证每个和不小于对应残数的候选值。它们都属于半群，因此这是准确的 Apéry 集。\(N\) 与 \(2N+1\) 都是最小生成元：较小的 \(N\) 不能由 \(4\) 生成；若 \(2N+1\) 能由 \(4,N\) 生成，其 \(N\) 系数模 \(4\) 必为 \(3\)，但 \(3N>2N+1\)。所以上述四点下闭集确为实际 Apéry 分解集。

直接计算得到

\[
e=3,\quad c=8k,\quad g=5k,\quad W=k,
\]

\[
M=\Lambda=8k+3,
\qquad D=4k+6,
\qquad \Delta=4k+2.
\]

从而 \(D/\Lambda\to1/2\) 且 \(\Delta/\Lambda\to1/2\)。因此式 (1) 的常数对真实 Apéry 集也具有渐近锐性。这不是 Wilf 反例族；其余量明确为正。

## 改进后的有限窗口

沿用形变路线的记号 \(d=e-1\)、\(h=\max_{a\in B}|a|\le m-e+1\)，并令

\[
Q=\frac{(e-2)m(m-1)}2.
\]

当 \(3\le e<m\) 时，完整残数双射排除了完整单纯形，故式 (1) 适用。结合 \(M\le h\Lambda\) 与 \(W=(D-Q)/m\)，得到

\[
\boxed{
W\ge\frac{c+m-1}{2mh}-\frac{(e-2)(m-1)}2.
}
\tag{5}
\]

因此下面的显式条件保证 Wilf：

\[
\boxed{
c+m-1\ge(e-2)m(m-1)(m-e+1).
}
\tag{6}
\]

若 \(W<0\)，其整数性给出 \(D\le Q-m\)，所以

\[
M\le2h(Q-m)\le2(m-e+1)(Q-m).
\]

于是每个潜在反例都必须位于更小的窗口

\[
\boxed{
c\le2(Q-m)(m-e+1)-m+1.
}
\tag{7}
\]

这一乘法替换合法：在 \(3\le e<m\) 的范围内 \(m\ge4\)，且 \(Q-m=m((e-2)(m-1)-2)/2>0\)。原报告的 \(h(h+1)\) 因子被 \(2h\) 替代。对于固定 \(m\) 的最终稳定整数射线，同样由连续性可把 Wilf 斜率下界改为 \(\max_i b_i/2\)。

## 精确有限实验与独立审核

实验脚本 [deformation_sharpness.py](deformation_sharpness.py) 对维数 \(2\)、大小至多 \(30\)，以及维数 \(3\)、大小至多 \(10\) 的全部非单纯形且全轴出现的下闭集，精确最小化 \(D/\Lambda\)。所有带坐标标记的形状均被枚举，故将第一个权重归一化为最大值 \(1\)，其余权重限制在 \([0,1]\)，不丢失全局实例。

固定形状时，\(D\) 是有限多个线性函数最大值减去一个线性函数，因此在归一化区间或正方形上是凸的分段线性函数。二维枚举最大点权重线的交点及区间端点；三维枚举三点等权交点、两点等权线与正方形边的交点及四个角点。它们包含每个线性区域的顶点，所以覆盖该形状的精确最小值。零权重仅作为正权重域的连续边界处理，计算全程采用整数或有理数。

实验只运行单个进程，用时约 \(1.39\) 秒；共检查 \(126{,}562\) 个候选有理权重点，最小值为 \(1/2\)，没有低于它的实例，也未触发 \(50\) 秒观察上限。完整范围及一个取等实例见 [deformation-sharpness-verification.json](deformation-sharpness-verification.json)。从仓库根目录复现：

```sh
UV_CACHE_DIR=/private/tmp/uv-deformation-cache uv run --no-project python research/wilf-conjecture/work/deformation_sharpness.py --max-size-2 30 --max-size-3 10 --seconds 50 --output research/wilf-conjecture/work/deformation-sharpness-verification.json
```

锐界证明由独立子代理提出，本路线逐式审查，并由另一独立子代理对抗审核通过；重点补足了轴端点的双顶端论证、整数高度差只能为一的排除，以及投影最小缺点的合法性。计算用于核查极端形状与常数，不代替上述一般证明。

## 未闭合的问题

锐常数改进缩小了每个固定 \(m\) 的 conductor 窗口，但式 (7) 仍随 \(m\) 增长。它既没有给出跨全部 multiplicity 的统一有限检验，也未证明所有窗口内的 Wilf 不等式。进一步进展需要利用完整残数或实际最短表示的结构，控制其他纤维亏损，而不是再提高仅依赖 \(\Lambda\) 的普遍乘法常数。
