# Apéry 亏损的整数层数下界

2026-09-06，完整重读根入口 `ENTRY.md` 后独立推导，并由子任务复核局部边恒等式与全 Apéry 加法图的终点识别。未检索研究文献。本文证明整数层数的几何下界及其递推加强，把剩余误差精确集中到 pseudo-Frobenius 元素与最大缺口的距离；没有证明一般 Wilf 猜想。

本批收到并独立核验了 \(m=14\) 的实际 Apéry 残数反例。因此不仅任意目标剩余类版本失败，单独要求实际最大元满足残数下界也已经失败。保留整数层数确有必要，下面的结构界在该反例上提供严格有效的补偿。

## 定义与精确目标

\(S=\mathbb N\) 时 Wilf 等号平凡成立。以下设 \(m\ge2\)，最小生成元为 \(m,\lambda_1,\ldots,\lambda_d\)，其中 \(d=e-1\)。令 \(B\subseteq\mathbb N^d\) 是字典序最小 Apéry 分解下闭集，\(|B|=m\)，权重 \(w(y)=\lambda\cdot y\) 双射到 \(A=\operatorname{Ap}(S,m)\)。记

\[
M=\max A,\qquad F=M-m,\qquad
\lambda_i=q_i m+\rho_i,
\quad q_i\ge1,\quad 1\le\rho_i<m.
\]

所有非 \(m\) 最小生成元均严格大于 \(m\)，且不可能是 \(m\) 的倍数，故上述 \(q_i,\rho_i\) 范围正确。对 \(y\in B\)，定义

\[
\delta_y=M-w(y)=mk_y+r_y,
\quad k_y=\left\lfloor\frac{\delta_y}{m}\right\rfloor,
\quad r_y=[\delta_y]_m.
\]

纤维顶端的重数为

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1).
\]

确实，若 \(y+e_i\notin B\)，则 \(y\) 是其第 \(i\) 方向纤维顶端，该纤维有 \(y_i+1\) 个点；反之该方向不把任何点送至 \(y\)。因此

\[
\sum_{y\in B}b(y)=dm,
\qquad D=\sum_y b(y)\delta_y,
\qquad R=\sum_y b(y)r_y,
\qquad K=\sum_y b(y)k_y.
\]

于是 \(D=R+mK\)。写

\[
Q=\frac{(d-1)m(m-1)}2,
\qquad H=\frac{Q-R}{m}\in\mathbb Z,
\]

则精确 Wilf 余量为

\[
\boxed{W=e|L|-c=K-H.}
\]

整除关系与纤维亏损恒等式的推导见 [apery-route.md](apery-route.md)。本批的目标是给 \(K\) 下界以补偿正的 \(H\)，而非继续要求 \(H\le0\)。

## 已证明的几何下界

定义点 \(y\) 上方的最大链长

\[
h(y)=\max_{z\in B,\ z\ge y}|z-y|_1.
\]

这里逐坐标比较 \(z\ge y\)。任意从 \(y\) 到 \(z\) 的逐坐标增长路径都在下闭集 \(B\) 中，因而 \(0\le h(y)\le m-1\)。取达到最大长度的 \(z\)，由 \(\lambda_i\ge m+1\) 得

\[
\delta_y\ge w(z)-w(y)\ge(m+1)h(y).
\]

所以

\[
k_y\ge h(y),
\qquad
\boxed{K\ge C:=\sum_y b(y)h(y).}
\tag{1}
\]

这是所提几何界的完整证明，无需假设某个上方点恰为全局最大权重点。保留 \(\delta_y\) 的剩余类可严格加强：

\[
k_y\ge h(y)+\left\lceil\frac{h(y)-r_y}{m}\right\rceil
=h(y)+\mathbf1_{\{r_y<h(y)\}}.
\]

最后一个等号使用 \(0\le h(y),r_y\le m-1\)。因此

\[
\boxed{K\ge C_1:=\sum_y b(y)
\bigl(h(y)+\mathbf1_{\{r_y<h(y)\}}\bigr)\ge C.}
\tag{2}
\]

\(C\ge H\) 和 \(C_1\ge H\) 都是已证明有效的充分条件。它们是否对每个真实 Apéry 下闭集自动成立，仍是额外候选，不能从 (1) 或 (2) 单独推出。

## 保留每次模回绕的递推

若 \(y+e_i\in B\)，则 \(\delta_y=\delta_{y+e_i}+\lambda_i\)。逐项比较整数商与剩余类给出精确边恒等式

\[
\boxed{k_y=k_{y+e_i}+q_i+\mathbf1_{\{r_y<\rho_i\}}.}
\tag{3}
\]

在坐标极大点上置 \(\ell(y)=0\)，再按坐标和递减的顺序计算

\[
\ell(y)=\max_{i:y+e_i\in B}
\left(\ell(y+e_i)+1+\mathbf1_{\{r_y<\rho_i\}}\right).
\tag{4}
\]

由于 \(q_i\ge1\) 且终点 \(k_y\ge0\)，对图逆序归纳得到 \(k_y\ge\ell(y)\)。故

\[
\boxed{K\ge L_B:=\sum_y b(y)\ell(y)\ge C_1\ge C.}
\tag{5}
\]

为核验中间不等式，沿任一通往坐标极大点 \(z\ge y\) 的路径累加模回绕，可把其总边权写成

\[
|z-y|_1+
\left\lceil\frac{\rho\cdot(z-y)-r_y}{m}\right\rceil.
\]

取链长达到 \(h(y)\) 的 \(z\)，再用 \(\rho_i\ge1\)，即得 \(\ell(y)\ge h(y)+\mathbf1_{r_y<h(y)}\)。坐标图最多有 \(dm\) 条边，因此在已有 \(B\) 与残数标签后，式 (4) 可用 \(O(dm)\) 次整数运算计算；它保留完整模回绕次数，而不是只统计是否出现回绕。

\(L_B\ge H\) 是更强的有效充分条件。它也不是本文已证明对所有半群自动成立的结论。

### 递推损失的精确位置

令 \(\operatorname{Max}_y(B)\) 是 \(y\) 上方的坐标极大点。利用式 (3) 沿路径望远镜相消，可得

\[
\boxed{
k_y-\ell(y)=
\min_{z\in\operatorname{Max}_y(B)}
\left(k_z+\sum_i(q_i-1)(z_i-y_i)\right).
}
\tag{6}
\]

若把 (4) 中的 \(1\) 换为实际 \(q_i\)，所得 \(\ell_q(y)\) 满足更简单的恒等式

\[
k_y-\ell_q(y)=\min_{z\in\operatorname{Max}_y(B)}k_z.
\]

因此被舍去的信息明确来自生成元实际商 \(q_i-1\)，以及上方极大点自身已有的整数层数；无需把误差笼统地归因于“更深层结构”。

## 全 Apéry 加法图与 pseudo-Frobenius 终点

可进一步扩大图，使结论不受某个 canonical 分解的坐标邻接限制。节点改为全部 \(w\in A\)，只要 \(w+\lambda_i\in A\)，就加入边

\[
w\longrightarrow w+\lambda_i.
\]

图按数值严格递增，是有向无环图。它包含原坐标图，但允许加法结果采用不同的 canonical 分解。式 (3) 对这些新边同样精确成立。把终点置零，在全图使用边权 \(1+\mathbf1_{r_w<\rho_i}\) 或 \(q_i+\mathbf1_{r_w<\rho_i}\) 分别得到 \(\ell^A\)、\(\ell_q^A\)。沿用 canonical 分解给出的 \(b(w)=b(y)\)，便有

\[
\boxed{
K\ge L_q^A:=\sum_{w\in A}b(w)\ell_q^A(w)
\ge L^A:=\sum_{w\in A}b(w)\ell^A(w)
\ge L_B.
}
\tag{7}
\]

这些图也至多有 \(dm\) 条边，建立 Apéry 元素的查找表后可在线性于边数的时间内处理。

全图的可达关系恰是 Apéry 半群序：\(w\leadsto z\) 当且仅当 \(z-w\in S\)。一边由加法显然成立。另一边取 \(z-w\) 的生成元分解；该分解不能含 \(m\)，否则 \(z-m\in S\)。每个中间点都必须在 Apéry 集中，否则也会推出 \(z-m\in S\)。所以省略 \(m\) 不会丢失路径，canonical 分解改变也不影响可达性。

令 \(\operatorname{PF}(S)\) 为 pseudo-Frobenius 集，即缺口 \(f\) 满足 \(f+s\in S\) 对一切正 \(s\in S\) 成立。全图终点恰是 \(f+m\)，其中 \(f\in\operatorname{PF}(S)\)：终点条件等价于对每个 \(\lambda_i\) 有 \(f+\lambda_i\in S\)，再加上 \(f+m\in S\)，即覆盖全部最小生成元。由此，尚未控制的误差有精确公式

\[
\boxed{
k_w-\ell_q^A(w)=
\min_{\substack{f\in\operatorname{PF}(S)\\w\leadsto f+m}}
\left\lfloor\frac{F-f}{m}\right\rfloor.
}
\tag{8}
\]

证明是对任一路径累加精确边权，得到 \(k_w-k_{f+m}\)，再对可达终点取最大；右端取最小的集合必非空。乘以 \(b(w)\) 后求和得到

\[
\boxed{
W=(L_q^A-H)+
\sum_{w\in A}b(w)
\min_{\substack{f\in\operatorname{PF}(S)\\w\leadsto f+m}}
\left\lfloor\frac{F-f}{m}\right\rfloor.
}
\tag{9}
\]

右侧第二项非负。这把一般缺口压缩为 pseudo-Frobenius 元素的高度及其可达覆盖，因而能与缺口覆盖路线连接。若所有 \(f\in\operatorname{PF}(S)\) 都满足 \(F-f<m\)，则所有终点层数为零，\(L_q^A=K\) 精确成立。更一般地，只需每个 \(b(w)>0\) 的节点可达至少一个满足该条件的终点。即使递推精确恢复了 \(K\)，仍须证明 \(K\ge H\)，所以该观察本身没有解决一般 Wilf 猜想。

## 真正需要补偿的反例

主任务发现的实际残数反例证书见 [truncated-residue-scan.json](truncated-residue-scan.json)。本路线独立重算并逐点比对确认

\[
S=\langle14,22,23,57,61,62,63\rangle,
\qquad (m,e,c,g,|L|)=(14,7,56,43,13).
\]

其 \(B\) 是前两个坐标中总度至多 3 的完整单纯形 10 点，加上其余四个坐标的单位向量。实际 \(M=69\)、\(r=13\)，但

\[
R=441<455=Q,\qquad H=1.
\]

因此实际最大元版本的纯残数充分条件确实不普遍。几何与递推结果却为

\[
C=C_1=28,\qquad
L_B=L^A=L_q^A=K=36.
\]

故基础几何界已经证明 \(W\ge28-1=27>0\)，完整递推准确给出 \(W=36-1=35\)。这些数也可人工核验：二维单纯形中两个总度 1 的点具有 \(b=4,h=2,k=3\)，三个总度 2 的点具有 \(b=4,h=1,k=1\)；其余有正 \(b\) 的点均 \(h=k=0\)。于是 \(C=2\cdot4\cdot2+3\cdot4=28\)，\(K=2\cdot4\cdot3+3\cdot4=36\)。

该例的 pseudo-Frobenius 集为

\[
\{43,47,48,49,52,53,54,55\},\qquad F=55.
\]

全部 \(F-f<14\)，正好满足全图终点层数为零的充分条件，解释了递推为何精确。

另两个固定实例显示不同加强步骤确有实际作用：

| 半群 | \(C\) | \(C_1\) | \(L_B\) | \(L^A\) | \(L_q^A\) | \(K\) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(\langle5,7,9\rangle\) | 2 | 2 | 4 | 4 | 4 | 4 |
| \(\langle14,22,23,57,61,62,63\rangle\) | 28 | 28 | 36 | 36 | 36 | 36 |
| \(\langle83,161,558,559,580,817,823\rangle\) | 760 | 765 | 1510 | 1570 | 2413 | 4197 |

最后一个是任意目标加强式的旧反例；实际目标的 \(H=-68\)，而任意目标中最大 \(H=1\)，基础几何补偿已足以覆盖它。该例全图的实际商递推尚余 \(4197-2413=1784\)，恰等于式 (8) 给出的终点层数加权和。

## 无限残数失败族的统一补偿

主任务与对抗路线独立得到如下无限族；半群构造、Apéry 形状与 \(H=1\) 的完整证明见 [maximal-residue-search.md](maximal-residue-search.md)。对任意整数 \(t\ge4\)，令

\[
m=3t+2,\qquad a=5t+2,\qquad a+1=5t+3,
\qquad S_t=\langle m,a,a+1\rangle\cup[4m,\infty).
\]

此族有 \(e=m-7\)、\(c=4m\)、\(|L|=13\)、\(M=5m-1=15t+9\)。其 canonical 下闭集由前两个坐标中总度至多 3 的 10 点单纯形，加上 \(\kappa=m-10=3t-8\) 个其他坐标单位向量组成。每个成员的实际目标都满足 \(R=Q-m\)，即 \(H=1\)。本节独立给出该整个族的几何补偿，而非仅逐项验证 Wilf 余量。

二维单纯形的两个总度 1 点与三个总度 2 点，分别有

\[
b(y)=\kappa,
\qquad h(y)=2\ \text{或}\ 1.
\]

其余有正 \(b\) 的点均是坐标极大点，\(h=0\)；原点的 \(b=0\)。因此

\[
\boxed{C=2\kappa\cdot2+3\kappa\cdot1=7\kappa.}
\]

两类内部点的 \(\delta_y\) 分别是

\[
10t+7,\ 10t+6;
\qquad
5t+5,\ 5t+4,\ 5t+3.
\]

对 \(t\ge4\)，除以 \(m=3t+2\) 的整数商分别恒为 3 和 1。总度 3 点的权重为 \(15t+6,\ldots,15t+9\)，其余轴生成元均位于 \([4m,5m)\)。因此所有坐标极大点都在 \([M-m+1,M]\)，自身层数为零。沿二维单纯形的边，两个生成元的 \(q_i\) 均为 1，所以坐标递推已准确恢复所有对 \(K\) 有贡献的层数。由此

\[
\boxed{L_B=L^A=L_q^A=K=9\kappa.}
\]

基础几何充分条件就对整个无限族给出

\[
W\ge C-H=7\kappa-1=21t-57>0,
\]

完整递推则给出精确值

\[
\boxed{W=9\kappa-1=27t-73.}
\]

这里全部 Apéry 图终点都在同一顶部宽 \(m\) 的区间，故所有 pseudo-Frobenius 元素满足 \(F-f<m\)，与式 (8) 的零终点补偿情形一致。该族有 \(\kappa+4=m-6=e+1\) 个终点，因此仅凭 \(|\operatorname{PF}(S)|\le e-1\) 的基础缺口覆盖条件并不适用；本节直接利用层数结构补偿了残数失败。

独立脚本 [carry-bound-family.py](carry-bound-family.py) 先从截断定义重算成员关系、最小生成元与每个剩余类最小值，再调用通用递推交叉核验。结果见 [carry-bound-family-verification.json](carry-bound-family-verification.json)：

| \(t\) | \(m\) | \(C\) | \(K=L_B\) | \(H\) | \(W\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 14 | 28 | 36 | 1 | 35 |
| 5 | 17 | 49 | 63 | 1 | 62 |
| 6 | 20 | 70 | 90 | 1 | 89 |
| 10 | 32 | 154 | 198 | 1 | 197 |
| 100 | 302 | 2044 | 2628 | 1 | 2627 |

上述五个计算实例支持程序实现的正确性；无限范围由前述解析推导覆盖。重现命令为：

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/carry-bound-family.py --parameter 4 5 6 10 100 --output research/wilf-conjecture/work/carry-bound-family-verification.json
```

## 有限检验与未闭合候选

标准库脚本 [carry-bound-check.py](carry-bound-check.py) 重算 canonical Apéry 集，排除冗余生成元，逐项检查各层下界、精确边恒等式、Wilf 余量分解及全图终点误差。正式结果见 [carry-bound-verification.json](carry-bound-verification.json)。从仓库根目录重现：

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/carry-bound-check.py --iterations 12000 --seed 2026090617 --output research/wilf-conjecture/work/carry-bound-verification.json
```

固定种子 12,000 次尝试中，接受了 8,162 个最小生成元组，范围 \(m\le180\)、\(2\le d\le12\)。逐个样本检查全部任意目标剩余类，未发现 \(C<H(r)\) 的实例；所以这些样本也自动通过更强的残数递推补偿检查。**这些随机样本本身全部满足 \(\max_rH(r)\le0\)**，故这部分随机成功没有区分是否真正需要整数层数补偿。JSON 中单列的三个固定实例不混入随机计数；其中 \(m=14\) 实例才是对实际 \(H>0\) 的直接补偿检验。

仍未证明的候选包括实际目标下的 \(C\ge H\)、\(L_B\ge H\)、\(L^A\ge H\) 或 \(L_q^A\ge H\)。更强的任意目标 \(C\ge H(r)\) 也仅作搜索对象，未声称一般成立。若某一级候选失败，只能否定该级充分条件的普遍适用性；精确公式 (9) 还保留了非负的终点补偿项。

下一步更有鉴别力的工作，是围绕截断半群系统地产生实际 \(H>0\) 实例，检验几何补偿是否也会不足；同时利用式 (8) 的 pseudo-Frobenius 可达覆盖，寻找能够强迫补偿 \(H\) 的全局计数。不再以单纯扩大对 \(H\le0\) 常规样本的验证范围作为主要推进。
