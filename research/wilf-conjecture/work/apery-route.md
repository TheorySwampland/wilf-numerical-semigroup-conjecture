# Apéry 与 Kunz 坐标路线

本记录按根入口 `ENTRY.md` 的权限边界独立推导，未检索互联网研究文献，也未以输入论文中的计算范围代替证明。记录日期为 2026-09-06。当前成果是精确约化、可验证的充分条件，以及对“任意目标剩余类”加强式的已核验反例。后续批次也已否定实际 Apéry 最大元对应的残数候选，完整证据见 [maximal-residue-search.md](maximal-residue-search.md) 与 [exposed-target.md](exposed-target.md)；整数层数补偿见 [carry-bound.md](carry-bound.md)。Wilf 猜想本身没有被证明或否定。

## 精确坐标

先排除平凡情形 \(S=\mathbb N\)：此时 \(m=e=1\)、\(c=g=|L|=0\)，Wilf 等号成立。下文设 \(m\ge2\)。

令

\[
\operatorname{Ap}(S,m)=\{w_0=0,w_1,\ldots,w_{m-1}\},
\qquad w_i=mx_i+i,
\qquad x_0=0.
\]

这里 \(w_i\) 是 \(S\) 在剩余类 \(i\) 中的最小元素。整数向量 \((x_1,\ldots,x_{m-1})\) 对应 multiplicity 恰为 \(m\) 的数值半群，当且仅当 \(x_i\ge1\)，且对所有 \(1\le j,k<m\)、\(j+k\not\equiv0\pmod m\)，有

\[
x_j+x_k+\left\lfloor\frac{j+k}{m}\right\rfloor
\ge x_{(j+k)\bmod m}.
\]

必要性来自加法封闭；充分性可直接检查集合 \(\{km:k\ge0\}\cup\bigcup_{i=1}^{m-1}\{w_i+km:k\ge0\}\) 对加法封闭。\(x_i\ge1\) 保证正元素没有小于 \(m\) 的数。

写 \(M=\max_iw_i=w_r=mq+r\)，其中 \(1\le r<m\)、\(q=x_r\)。则

\[
x_i\le q\quad(i<r),
\qquad x_i\le q-1\quad(i>r),
\]

\[
c=M-m+1=m(q-1)+r+1,
\qquad g=\sum_{i=1}^{m-1}x_i,
\qquad |L|=c-\sum_{i=1}^{m-1}x_i.
\]

逐个剩余类计数还给出

\[
|L|=\sum_{i=0}^{m-1}\left\lfloor\frac{M-w_i}{m}\right\rfloor.
\]

对 \(1\le i<m\)，\(w_i\) 是最小生成元，当且仅当所有满足 \(j+k\equiv i\pmod m\)、\(1\le j,k<m\) 的 Kunz 不等式都严格。确实，\(w_i\) 的分解不能含正的 \(m\) 倍数，否则违反 Apéry 最小性；任一非平凡分解可整理为两个非零 Apéry 元素的和。因此若 \(P\) 是这些严格指标的集合，则

\[
e=1+|P|,
\qquad
W:=e|L|-c=(e-1)\bigl(m(q-1)+r+1\bigr)-e\sum_{i=1}^{m-1}x_i.
\]

这给出固定 \((m,e,r)\) 的精确整数可行性问题：选取 \(e-1\) 个严格指标，并为每个其余指标指定至少一个等式分解；附加 \(W\le-1\)。每次固定这些离散选择后，剩下的约束都是整数线性的。它没有给出统一于所有 \(m\) 的不可行性证书；该统一步骤仍是实质缺口。

## 下闭集恒等式

令 \(\lambda_1,\ldots,\lambda_d\) 是除 \(m\) 外的最小生成元，\(d=e-1\)。对每个 \(w\in\operatorname{Ap}(S,m)\)，选取其关于 \(\lambda\) 的字典序最小分解。所得 \(B\subseteq\mathbb N^d\) 是有限下闭集，\(|B|=m\)，且 \(a\mapsto\lambda\cdot a\) 将 \(B\) 双射到 Apéry 集。

下闭性需要同时使用两个事实。第一，Apéry 分解的任一子分解仍为 Apéry 元素，否则其减去 \(m\) 的表示可以代回原分解。第二，若子分解有字典序更小的等权替代，则代回后产生原分解的更小替代。字典序在固定权重的有限分解集上有最小元，且在同时加上同一向量时保持严格次序。

固定方向 \(i\)，定义纤维高度及顶端

\[
h_i(a_{-i})=\max\{b_i:b\in B,\ b_{-i}=a_{-i}\},
\qquad
t_i(a)=a+\bigl(h_i(a_{-i})-a_i\bigr)e_i.
\]

若 \(T=\sum_{a\in B}\lambda\cdot a\)、\(T_i=\sum_{a\in B}\lambda_i a_i\)，则每条纤维是 \(0,\ldots,h\)，所以

\[
\sum_{a\in B}\lambda_i h_i(a_{-i})=2T_i,
\qquad
\sum_{a\in B}\lambda\cdot t_i(a)=T+T_i.
\]

由每个顶端权重不超过 \(M\)，得到精确恒等式

\[
D:=\sum_{i=1}^d\sum_{a\in B}\bigl(M-\lambda\cdot t_i(a)\bigr)
=dmM-(d+1)T\ge0.
\]

结合 \(g=T/m-(m-1)/2\)，Wilf 精确等价于

\[
W=\frac Dm-\frac{(d-1)(m-1)}2\ge0,
\qquad\text{即}\qquad
D\ge\frac{(d-1)m(m-1)}2.
\]

因此通常的加权下闭集均值界 \(T\le dmM/(d+1)\) 本身不够。一般下闭集确实不能补出所需修正：取完整离散单纯形 \(\{a:|a|\le k\}\) 和相等正权重时，每个纤维顶端的权重都是 \(M\)，故 \(D=0\)。当 \(d\ge2\)、\(k\ge1\) 时所需右端为正；但这种例子的等权轴点具有相同剩余类，不能作为 Apéry 反例。这明确指出剩余类互异这一条件不可丢弃。

## 剩余类证书与被否定的强候选

记 \([z]_m\in\{0,\ldots,m-1\}\) 为最小非负剩余类。对实际 Apéry 下闭集定义

\[
R(B,\lambda,r)
=\sum_{i=1}^d\sum_{a\in B}
\bigl[r-\lambda\cdot t_i(a)\bigr]_m,
\qquad r=M\bmod m.
\]

每个整数 \(M-\lambda\cdot t_i(a)\) 非负，所以 \(D\ge R\)。这已经给出一个严格成立的、有限可计算的充分条件：

\[
\boxed{R(B,\lambda,r)\ge\frac{(d-1)m(m-1)}2\quad\Longrightarrow\quad W\ge0.}
\]

第一批研究曾提出如下更强纯组合候选；第二批发现的反例已将它否定。保留其准确表述，以区分失败的加强式与仍然有效的充分条件。设 \(B\subseteq\mathbb N^d\) 为有限下闭集，\(|B|=m\)，且群同态

\[
\phi(a)=u_1a_1+\cdots+u_da_d\pmod m
\]

在 \(B\) 上是到 \(\mathbb Z/m\mathbb Z\) 的双射。原候选声称对每个 \(r\in\mathbb Z/m\mathbb Z\) 都有

\[
\boxed{
\sum_{i=1}^d\sum_{a\in B}[r-\phi(t_i(a))]_m
\ge\frac{(d-1)m(m-1)}2.
}
\tag{R}
\]

若某坐标在 \(B\) 中恒为零，则该方向 \(t_i(a)=a\)，恰为两边各增加 \(m(m-1)/2\)，因此可约去这种坐标。若所有方向都出现，则 \(u_i\) 必须非零且两两不同。候选 (R) 不要求 \(B\) 是任何权重的最短剩余表示集，也不要求 \(r\) 来自最大权重；因此其声称覆盖的范围超过当前证明链实际需要的范围。下面的反例具有真实 Apéry 实现，但失败的目标剩余类不来自最大权重，所以它未否定“实际 Apéry 下闭集且 \(r=M\bmod m\)”这一较弱候选。

一维情形右端为零，显然成立。对于 \(S=\langle3,4,5\rangle\)，有 \(B=\{(0,0),(1,0),(0,1)\}\)、\(M=5\)。第一方向顶端亏损为 \(1,1,0\)，第二方向为 \(0,1,0\)，所以 \(D=R=3\)，恰等于所需右端 \(3\)。由此也可直接核验 \(c=3\)、\(|L|=1\)、\(W=0\)。

## 强候选反例及独立核验

对抗搜索发现并保存的完整证书见 [modular-adversary.json](modular-adversary.json)，其中第二个批次的 `counterexample` 给出了全部 83 个指数向量。参数为

\[
m=83,\quad d=6,\quad
u=(60,82,76,78,70,61),
\]

\[
\lambda=(558,580,823,161,817,559),\qquad
\lambda_i\equiv u_i\pmod{83}.
\]

Apéry 路线另用标准库整数计算独立核验了以下事项：证书中的 \(B\) 有 83 个不同点且下闭；\(u\cdot a\bmod83\) 在 \(B\) 上双射；重新求解模 83 的带权最短路并对等权分解取字典序最小值，得到的指数集合与证书逐点相同；所有六个 \(\lambda_i\) 都是 primitive。因此它正是

\[
S=\langle83,161,558,559,580,817,823\rangle
\]

的真实 Apéry 分解下闭集，而不仅是抽象剩余类标签。

重新逐个点、逐个方向寻找纤维顶端，并对全部 83 个目标剩余类直接求和，只有 \(r=22\) 失败：

\[
R(22)=16932<17015
=\frac{(d-1)m(m-1)}2.
\]

缺口恰为 \(83\)。因此任意目标剩余类版本 (R) 已被否定。真实最大 Apéry 元素却是

\[
M=4\cdot580=2320,\qquad M\bmod83=79,
\qquad R(79)=22659>17015.
\]

较弱的实际最大元版本在这个半群上仍成立。以下是不变量与精确亏损的独立核验值：

| 量 | 值 |
| --- | ---: |
| \(\sum\operatorname{Ap}(S,83)\) | 112050 |
| \(e\) | 7 |
| \(c\) | 2238 |
| \(g\) | 1309 |
| \(|L|\) | 929 |
| \(W=e|L|-c\) | 4265 |
| \(D\) | 371010 |
| \(R(M\bmod83)\) | 22659 |
| \(K=\sum_{i,a}\lfloor(M-\lambda\cdot t_i(a))/83\rfloor\) | 4197 |

这里 \(371010=22659+83\cdot4197\)。正式 JSON 的 `actual_semigroup_from_cost` 字段及本节不变量都使用证书中的 `cost` 权重 \(\lambda\)。探索期间曾出现的另一组权重 \(83+u_i\) 对应不同半群，其临时字段已删除，不能与当前证书混用。

失败的剩余类 22 在 \(B\) 中唯一对应

\[
p=(2,0,0,3,0,0).
\]

它甚至不可能在这个固定 \(B\) 上成为任何正线性权重的最大点。证书同时包含

\[
q=(3,0,0,2,0,0),\qquad s=(1,0,0,8,0,0),
\]

而 \((q+s)/2=p+2e_4\)。对任意各分量严格为正的权重 \(\mu\)，都有 \((\mu\cdot q+\mu\cdot s)/2>\mu\cdot p\)，故至少一个 \(q,s\) 的权重更大。这排除了仅在同一 \(B,u\) 上改变正权重便把现有失败目标变成实际最大元的做法。

## 保留整数层数的精确公式

对实际 Apéry 权重与实际最大值 \(M\)，令

\[
\delta_i(a)=M-\lambda\cdot t_i(a)\ge0,
\qquad
K=\sum_{i=1}^d\sum_{a\in B}\left\lfloor\frac{\delta_i(a)}m\right\rfloor.
\]

逐项欧几里得除法给出无损分解

\[
\boxed{D=R(M\bmod m)+mK,\qquad K\ge0.}
\]

记阈值 \(Q=(d-1)m(m-1)/2\)。对任何目标剩余类 \(r\)，都有整除关系 \(R(r)\equiv Q\pmod m\)：利用纤维顶端和的恒等式及完整剩余类性质，

\[
R(r)\equiv-(d+1)\sum_{a\in B}\lambda\cdot a
\equiv-(d+1)\frac{m(m-1)}2
\equiv Q\pmod m.
\]

因此

\[
H(r):=\frac{Q-R(r)}m\in\mathbb Z,
\qquad
\boxed{W=K-H(M\bmod m).}
\]

Wilf 精确等价于 \(K\ge H(M\bmod m)\)。保留残数而丢掉全部整数层数的充分条件是 \(H(M\bmod m)\le0\)；实际最大元版本现已被后续十四点反例否定，仍须比较正的 \(H\) 与 \(K\)，才能判断 Wilf。在本节的旧八十三点反例中，\(H(22)=1\)，但 \(H(79)=-68\)，故真实余量为 \(4197-(-68)=4265\)。十四点反例则有实际 \(H=1\)、\(K=36\)、\(W=35\)。

还可用纤维顶端的残数分布定位 \(H\) 的变化。令

\[
N_s=|\{(i,a):\lambda\cdot t_i(a)\equiv s\pmod m\}|,
\qquad \sum_sN_s=dm.
\]

则循环地有

\[
H(r+1)-H(r)=N_{r+1}-d,
\qquad
\sum_{r=0}^{m-1}H(r)=-\frac{m(m-1)}2.
\]

第一式来自每个残数差增加 1、并在目标越过相应端点残数时减去 \(m\)；第二式来自每个固定端点对全部目标的残数和均为 \(m(m-1)/2\)。负的平均值允许个别目标出现正的 \(H\)，这正是任意目标加强式可能失败的机制。

## 有限检验

以下是 2026-09-06 第一批独立探索性计算，均用单个 `uv run --no-project python` 进程。这些明确的低维有限范围内没有发现 (R) 的反例；第二批在 \(m=83,d=6\) 发现的上述反例已经否定其一般版本。保留历史范围与统计便于复现，不再将它们作为一般 (R) 成立的依据。

* 二维：枚举 \(3\le m\le18\) 的全部整数分拆形状；枚举所有非零残数 \((u,v)\)，要求完整剩余；检查所有能由正线性权重唯一取最大值的角点所对应的 \(r\)。共检查 7,836 个有效的形状、残数与角点组合，没有失败。
* 二维附加检查：\(3\le m\le16\)，相同形状与残数范围，改查所有任意 \(r\)，没有失败；该次未累计有效组合数量。
* 三维：枚举 \(m\le16\) 的全部下闭形状，要求三个坐标均出现；检查所有严格递增非零残数三元组和全部任意 \(r\)。全部形状已包含所有坐标置换，因此将残数排成严格递增没有丢失反例。累计检查 198,526 个有效的形状、残数与 \(r\) 组合，没有失败。大小恰为 16 的三维下闭形状共有 11,297 个，包含未进入残数检查的低维形状。

三维计算已提取为独立标准库脚本 [check_modular_downset.py](check_modular_downset.py)，正式结果见 [modular-downset-verification.json](modular-downset-verification.json)。脚本接口为 `--max-size <整数>`（默认 16）、`--dimension <整数>`（默认 3）、`--output <JSON 路径>`；本记录正式复跑的独立脚本范围是默认三维至大小 16，其他维度选项的存在不代表已完成对应范围验证。

从仓库根目录重现本次结果：

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/check_modular_downset.py --max-size 16 --output research/wilf-conjecture/work/modular-downset-verification.json
```

JSON 逐层保存形状数、完整剩余映射数、目标剩余类实例数及最小双倍余量，并记录脚本 SHA-256。预期 `total_target_cases` 为 `198526`、`counterexample` 为 `null`。若找到反例，脚本保存完整形状、残数和目标，并以非零状态退出；不会仅依赖可被 Python 优化模式移除的 `assert`。

## 后续缺口

任意目标剩余类版本 (R) 已被否定，不再列为待证结论。剩余的精确问题是：实际 Apéry 最大元是否总满足 \(H(M\bmod m)\le0\)；若它也失败，最短剩余表示与加法封闭如何强迫 \(K\ge H(M\bmod m)\)。当前反例的失败点不能由正线性权重暴露为最大点，因此下一批须把最大点条件显式纳入搜索和推导，或者直接研究层数 \(K\) 与残数缺口 \(H\) 的关系。

另一个可行方向是对固定 \((m,e,r)\) 的 Kunz 线性分支输出可独立复核的不可行性证书；它有机会揭示如何从等式分解强迫纤维亏损。单纯增加 genus 或 conductor 的穷举上界不会填补一般证明的缺口。
