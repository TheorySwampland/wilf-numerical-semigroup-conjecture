# 形变与固定 multiplicity 的有限边界

本路线按 `ENTRY.md` 独立推进，未联网检索研究文献。记录日期为 2026-09-06。核心结果是一个显式的固定 multiplicity 归约：若存在 Wilf 反例，则在每个固定 \(m\) 下，其 conductor 必须位于下述有限窗口。这个结论尚未排除随 \(m\) 增大的窗口，因此不是一般 Wilf 猜想的证明。

推导利用 [Apéry 路线](apery-route.md) 中已独立建立的纤维顶端恒等式，不依赖已被反例否定的实际最大元残数猜测。本路线先考察整数射线的零斜率，再将严格性定量化；因此最终的 conductor 界不需要多面体极点代表实际半群的假设。

## 记号与精确恒等式

设 \(S\ne\mathbb N\)，multiplicity 为 \(m\)，embedding dimension 为 \(e=d+1\)，除 \(m\) 外的最小生成元为 \(\lambda_1,\ldots,\lambda_d\)。对每个 Apéry 元素选择字典序最小分解，得到下闭集

\[
B\subseteq\mathbb N^d,\qquad |B|=m,
\qquad \operatorname{Ap}(S,m)=\{\lambda\cdot a:a\in B\}.
\]

每个单位向量 \(e_i\) 都属于 \(B\)：最小生成元 \(\lambda_i\) 是 Apéry 元素，且其唯一分解是对应单位向量。映射 \(a\mapsto\lambda\cdot a\pmod m\) 在 \(B\) 上双射。

令 \(t_i(a)\) 是包含 \(a\) 的第 \(i\) 个坐标纤维的顶端，并写

\[
M=\max_{a\in B}\lambda\cdot a=c+m-1,
\qquad
D=\sum_{i=1}^d\sum_{a\in B}\bigl(M-\lambda\cdot t_i(a)\bigr),
\qquad
Q=\frac{(d-1)m(m-1)}2.
\]

所有求和项非负。逐纤维计算给出

\[
D=dmM-(d+1)\sum_{a\in B}\lambda\cdot a,
\qquad
W:=e(c-g)-c=\frac{D-Q}{m}.
\tag{1}
\]

另记

\[
\Lambda=\max_i\lambda_i,
\qquad
h=\max_{a\in B}|a|,
\qquad |a|=\sum_i a_i.
\]

由于 \(B\) 包含每个单位向量，有 \(M\ge\Lambda>0\) 和 \(M\le h\Lambda\)。从达到总次数 \(h\) 的点向原点取一条饱和链，链含 \(h+1\) 个点但只含一个单位向量；另外 \(d-1\) 个单位向量也在 \(B\) 中。因此

\[
1\le h\le m-d.
\tag{2}
\]

## 完整单纯形不能提供所需残数代表

定义完整离散单纯形

\[
\Delta_n^d=\{a\in\mathbb N^d:|a|\le n\}.
\]

**引理 1。** 若 \(d,n\ge2\)，则不存在从 \(\mathbb Z^d\) 到阶数 \(|\Delta_n^d|\) 的有限阿贝尔群 \(G\) 的同态，使其在 \(\Delta_n^d\) 上单射。

**证明。** 假定有此同态 \(\phi\)，并取

\[
C=\Delta_1^d-\Delta_{n-1}^d.
\]

它在 \(C\) 上也单射。事实上，若 \(p-q,p'-q'\in C\) 的像相等，则 \(\phi(p+q')=\phi(p'+q)\)；两个加号表达式均在 \(\Delta_n^d\) 中，所以 \(p+q'=p'+q\)，即 \(p-q=p'-q'\)。

集合 \(C\) 是负单纯形 \(-\Delta_{n-1}^d\) 与 \(d\) 个互不相交的附加部分之并。第 \(i\) 部分的第 \(i\) 坐标为 \(1\)，其他坐标非正，且负部总次数至多 \(n-1\)。所以

\[
\begin{aligned}
|C|
&=\binom{d+n-1}{d}+d\binom{d+n-2}{d-1},\\
|C|-|\Delta_n^d|
&=(n-1)\binom{d+n-2}{n}>0.
\end{aligned}
\]

这与 \(|G|=|\Delta_n^d|\) 及 \(\phi|_C\) 单射矛盾。证毕。

因此，对 \(3\le e<m\) 的实际 Apéry 下闭集，\(B\) 不可能是任何完整单纯形：这里 \(d\ge2\)，而 \(n=1\) 会给出 \(m=d+1=e\)。此处用到的仅是完整残数双射，未用最短路或权重最大点的更强性质。

## 非单纯形的定量亏损

**引理 2。** 设 \(B\subseteq\mathbb N^d\) 是有限下闭集，包含所有单位向量，且不是完整离散单纯形。对任意严格正权重 \(\lambda\)，以上记号满足

\[
\boxed{
D\ge\frac{\Lambda}{h+1}
\ge\frac{M}{h(h+1)}.
}
\tag{3}
\]

这个引理不要求残数双射，也不要求 \(B\) 来自实际半群。

**证明。** 假设 \(D<\Lambda/(h+1)\)。记每个顶端的亏损为

\[
\delta_i(a)=M-\lambda\cdot t_i(a).
\]

因为 \(D\) 是所有非负亏损的和，每个 \(\delta_i(a)\) 都在 \([0,D]\) 内。设第 \(j\) 条坐标轴顶端为 \(n_je_j\)。由 \(1\le n_j\le h\)，得到

\[
\lambda_j=\frac{M-\delta_j(0)}{n_j}
\ge\frac{M-D}{h}
\ge\frac{\Lambda-D}{h}>D.
\tag{4}
\]

选取 \(\lambda_i=\Lambda\) 的坐标。对 \(j\ne i\)，把第 \(i\) 个方向在 \(0\) 和 \(e_j\) 处的纤维顶端分别写成 \(n_ie_i\) 和 \(n_{ij}e_i+e_j\)。下闭性给出 \(n_i\ge n_{ij}\)，且相减得

\[
\lambda_j=(n_i-n_{ij})\Lambda+\delta_i(0)-\delta_i(e_j).
\tag{5}
\]

由式 (4)，整数 \(n_i-n_{ij}\) 不能为零。因此 \(\lambda_j\ge\Lambda-D\)。连同 \(\lambda_j\le\Lambda\) 及 \(j=i\) 的平凡情形，所有权重都满足

\[
\Lambda-D\le\lambda_j\le\Lambda.
\tag{6}
\]

所有纤维顶端的权重都落在区间 \([M-D,M]\)。若两个顶端总次数分别为 \(\ell>k\)，则它们的权重之差至少为

\[
\ell(\Lambda-D)-k\Lambda
=(\ell-k)\Lambda-\ell D
\ge\Lambda-hD>D,
\]

与同一区间的长度为 \(D\) 矛盾。因此所有纤维顶端的总次数相同，记为 \(n\)。每个点都在某个纤维顶端之下，故 \(B\subseteq\Delta_n^d\)。若 \(\Delta_n^d\setminus B\) 非空，取其中总次数最小的点 \(a\)，并选 \(a_i>0\)。前驱 \(a-e_i\) 属于 \(B\)，但其第 \(i\) 个方向不能继续到 \(a\)，所以它就是一个总次数小于 \(n\) 的纤维顶端，矛盾。于是 \(B=\Delta_n^d\)，与假设矛盾。

故 \(D\ge\Lambda/(h+1)\)。再由 \(M\le h\Lambda\) 得式 (3) 的第二个不等式。证毕。

## 显式 conductor 窗口

**定理。** 对任何 \(3\le e<m\) 的数值半群，令 \(d=e-1\)，并令 \(h\) 为任一上述 Apéry 分解下闭集的最大总次数。则

\[
\boxed{
W\ge\frac{c+m-1}{m h(h+1)}-\frac{(e-2)(m-1)}2,
\qquad h\le m-e+1.
}
\tag{7}
\]

特别地，下述完全显式条件足以保证 Wilf：

\[
\boxed{
c+m-1\ge
\frac{(e-2)m(m-1)(m-e+1)(m-e+2)}2.
}
\tag{8}
\]

**证明。** 引理 1 排除了完整单纯形，引理 2 给出 \(D\) 下界，代入式 (1)，最后使用式 (2)。证毕。

利用 \(W\) 为整数，还可把潜在反例窗口缩小一整层。如果 \(W<0\)，则 \(W\le-1\)，从而

\[
D\le Q-m
\quad\Longrightarrow\quad
c+m-1\le (Q-m)h(h+1).
\]

因此每个潜在反例都必须满足

\[
\boxed{
c\le
\left(\frac{(e-2)m(m-1)}2-m\right)
(m-e+1)(m-e+2)-m+1.
}
\tag{9}
\]

记 \(q=m-e+1\)，式 (9) 的右端就是 \((Q-m)q(q+1)-m+1\)。它只约束中间范围 \(3\le e<m\)。端点 \(e=2\) 已由二维生成元公式证明；\(e=m\) 可直接由 \(L\) 中所有小于 \(c\) 的 \(m\) 倍数给出 \(m|L|\ge m\lceil c/m\rceil\ge c\)。\(S=\mathbb N\) 仍是平凡等号情形。

固定 \(m\) 后，式 (9) 对有限多个 \(e\) 给出有限 conductor 范围。对每个给定 conductor 上界，所有 Apéry 坐标均有上界，因而 Kunz 整数向量也只剩有限多个。这是理论上的有限归约，不声称本轮已枚举这些窗口。

## 整数射线的含义

为联系最初的形变问题，固定残数并考虑

\[
\lambda_i(t)=\lambda_i(0)+mtb_i,
\qquad b_i\in\mathbb N,
\]

假定从某个 \(t_0\) 直至无穷远都保持同一组最小生成元指标、同一 Apéry 分解下闭集 \(B\) 与同一最大点 \(p\)。这时最大点条件强迫 \(H=b\cdot p=\max_{a\in B}b\cdot a\)。式 (1) 直接给出整数斜率

\[
\frac{\mathrm dW}{\mathrm dt}
=dmH-(d+1)\sum_{a\in B}b\cdot a
=\sum_{i,a}\bigl(H-b\cdot t_i(a)\bigr)\ge0.
\tag{10}
\]

若 \(b\ne0\) 且 \(3\le e<m\)，则斜率严格为正。可以把引理 2 应用于 \(b+\varepsilon\mathbf1\) 并令 \(\varepsilon\downarrow0\)，得到

\[
\frac{\mathrm dW}{\mathrm dt}\ge\frac{\max_i b_i}{h+1}>0.
\]

这里极限过程中最大点可以改变，但 \(M(\lambda)=\max_{a\in B}\lambda\cdot a\) 和 \(D(\lambda)\) 连续，因此不影响结论。整数射线的非零斜率至少为 \(1\)。如果最终有效生成元的所有速度都是零，则半群可以最终保持不变，不能声称严格增长。

固定 \(m\) 的加权剩余最短路只需考虑长度至多 \(m-1\) 的简单路径；每条路径权重是 \(t\) 的仿射函数，候选路径有限。因此最短表示、最大 Apéry 元素及最小生成元指标在充分大的 \(t\) 后稳定，可以在最终区间应用式 (10)。这提供了“沿射线最终增加”的解释；式 (8) 则给出了不依赖寻找区间切换点的统一阈值。

不能从这个结论推断每个当前半群都能沿某个反向整数射线下降而保持相同 \(B\) 和 \(e\)。反向移动可能先碰到生成元变化、最短路变化或正性边界。本路线不使用这一未经证明的下降算法。

## 独立核验与复现

核心定量引理由独立子代理逐式审查，重点检查了高度差为零的排除、不同总次数顶端的权差、最小缺点论证以及 \(h\le m-d\) 的计数。完整单纯形的群论阻碍另经独立子审查。

独立有限检查枚举维数 \(d=2,3\)、大小至多 \(8\)、所有轴都出现且不是完整单纯形的全部下闭集；对每个形状测试权重集 \(\{1,2,5,11,37,100\}^d\)，共 \(37{,}404\) 个形状与权重实例。全部满足 \(D(h+1)\ge\Lambda\) 和 \(Dh(h+1)\ge M\)，且逐纤维求和与线性恒等式给出的 \(D\) 完全一致。另有 \(1\le d,n\le4\) 的 \(16\) 个直接集合枚举核验单纯形与差集的计数，包括 \(d=1\) 和 \(n=1\) 的边界情形。检查包含高度不平衡及权重不平衡的形状；这只是定义与常数的独立复核，证明本身是上述有限论证。

复现脚本和结果分别为 [deformation_bound.py](deformation_bound.py) 与 [deformation-bound-verification.json](deformation-bound-verification.json)。从仓库根目录执行：

```sh
UV_CACHE_DIR=/private/tmp/uv-deformation-cache uv run --no-project python research/wilf-conjecture/work/deformation_bound.py --output research/wilf-conjecture/work/deformation-bound-verification.json
```

## 剩余缺口

定理排除了固定 \(m\) 下 conductor 足够大的反例，但式 (9) 的窗口随 \(m\) 增长；它不构成跨全部 multiplicity 的有限搜索。本轮没有在这些窗口内统一证明 \(W\ge0\)，也没有发现 Wilf 反例。

下一步最有价值的问题是能否利用完整残数双射，把式 (3) 的弱线性亏损改进到所需常数 \(Q\)，或者把潜在反例窗口与独立的层数、primitive 密度或 Kunz 剪枝条件联合排除。单纯将固定 \(m\) 的有限窗口逐个算完，仍不能替代一般证明。
