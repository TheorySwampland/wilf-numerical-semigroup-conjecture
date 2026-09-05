# 最大生成元模数的层结构

记录日期为 2026-09-06。本批完整读取 `ENTRY.md`，未联网检索研究文献，也未修改先前批次文件。下文给出最大生成元候选的精确 conductor 层分解，证明一个任意维数、唯一 Apéry 分解的混合进位族满足该候选，并在固定四生成元的子族中证明单层亏损可以无界。一般最大模数候选仍未解决；单层计数和逐元素自由选择分解都不能代替其全局相容性条件。

## 精确层分解

沿用 [generator-modulus.md](generator-modulus.md) 的记号。设数值半群的全部最小生成元为

\[
\lambda_1,\ldots,\lambda_d,a,
\qquad 0<\lambda_i<a,\qquad e=d+1,
\]

其中 \(a\) 是最大的最小生成元。令 \(A=\operatorname{Ap}(S,a)\)，用预先固定的、平移相容的分解次序得到下闭集 \(B\subseteq\mathbb N^d\)，并写

\[
w(y)=\lambda\cdot y,\qquad M=c+a-1,
\qquad f_y=[M-w(y)]_a,
\]

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1),
\qquad
U=\sum_{y\in B}\sum_{i=1}^d
y_i\mathbf1_{\{f_y\ge a-\lambda_i\}}.
\]

这里 \([x]_a\in\{0,\ldots,a-1\}\)。上一批已经证明

\[
R_a-Q_a=a(U-g),\qquad H_a=g-U,
\qquad W=K_a-H_a,
\tag{1}
\]

因此待证候选是 \(U\ge g\)。默认次序为其余生成元升序后的字典序；要求对每个次序成立是更强的版本。以下层恒等式对任意固定下闭分解截面成立。

对每个正阈值

\[
\theta=c-ja>0,\qquad j\in\mathbb N,
\]

定义

\[
N_\theta=\#\{y\in B:w(y)<\theta\},
\qquad B_\theta=\sum_{w(y)<\theta}b(y),
\qquad \ell_\theta=\min(a,\theta).
\]

则有精确式

\[
\boxed{
U=\sum_\theta(dN_\theta-B_\theta),\qquad
g=\sum_\theta(\ell_\theta-N_\theta),\qquad
U-g=\sum_\theta(eN_\theta-B_\theta-\ell_\theta).
}
\tag{2}
\]

证明第一式时，定义跨过阈值的加权边数

\[
U_\theta=
\sum_{i=1}^d\sum_{\substack{y\in B\\y_i>0}}
y_i\mathbf1_{\{w(y)-\lambda_i<\theta\le w(y)\}}.
\]

固定第 \(i\) 方向的一条纤维。若其顶端仍低于 \(\theta\)，该纤维没有跨阈值边，而它在 \(B_\theta\) 中的第 \(i\) 方向贡献恰为整条纤维的点数。若顶端不低于阈值，记低于阈值的前缀点数为 \(k\)：当 \(k>0\) 时有唯一跨阈值边，其上端坐标为 \(k\)，贡献也为 \(k\)；当 \(k=0\) 时没有跨阈值边，两侧贡献均为零。对全部纤维求和，得到

\[
U_\theta=dN_\theta-B_\theta.
\]

又因 \(0<\lambda_i<a\)，区间 \((w(y)-\lambda_i,w(y)]\) 至多含一个与 \(c\) 同余的整数；含有时，恰好满足 \([w(y)-c]_a<\lambda_i\)，也即 \(f_y\ge a-\lambda_i\)。所有这样的整数均为上述正阈值：边的下端非负，而 \(w(y)\le c+a-1\) 排除了 \(c+a\)。于是 \(U=\sum_\theta U_\theta\)。

第二式来自区间

\[
I_\theta=[\max(0,\theta-a),\theta)\cap\mathbb N.
\]

当 \(\theta\ge a\) 时，每个剩余类在该区间恰有一个位置；该位置属于 \(S\) 当且仅当其 Apéry 代表小于 \(\theta\)。当 \(\theta<a\) 时，属于 \(S\) 的位置自身就是小于 \(\theta\) 的 Apéry 代表。因此 \(I_\theta\) 中成员数恰为 \(N_\theta\)，缺口数为 \(\ell_\theta-N_\theta\)。各 \(I_\theta\) 无交地覆盖 \([0,c)\)，证明式 (2)。

这一恒等式没有给出逐层正性。例如

\[
S=\langle7,10,11\rangle,
\qquad a=11,
\qquad (c,g,W,U)=(27,15,9,15).
\]

取坐标权重 \((7,10)\)，其唯一分解形状为

\[
B=\{(x,y):x\in\{0,1\},\ 0\le y\le3\}
\cup\{(2,y):0\le y\le2\}.
\]

| \(\theta\) | \(N_\theta\) | \(B_\theta\) | \(\ell_\theta\) | \(eN_\theta-B_\theta-\ell_\theta\) |
|---:|---:|---:|---:|---:|
| 5 | 1 | 0 | 5 | −2 |
| 16 | 4 | 3 | 11 | −2 |
| 27 | 7 | 6 | 11 | 4 |

总和为零，但前两层都亏损。下面给出固定 \(e=4\) 时亏损无界的真实族。

## 混合进位族

**命题。** 设 \(d\ge2\)，整数 \(L_1,\ldots,L_d\ge2\)，且 \(q:=L_d\ge3\)。记

\[
\beta_1=1,\qquad
\beta_i=\prod_{j<i}L_j,
\qquad B_0=\beta_d,
\qquad a=qB_0-1,
\]

\[
\lambda_i=a-\beta_i,\qquad
S=\langle a,\lambda_1,\ldots,\lambda_d\rangle,
\]

以及

\[
v=(L_1-1,\ldots,L_d-1),
\qquad h_0=\sum_{i<d}(L_i-1),
\qquad h=h_0+q-1.
\]

则这些生成元全部最小，\(a\) 为最大者；每个模 \(a\) 的 Apéry 元素都有唯一生成元分解，形状为

\[
\boxed{
B=\left(\prod_{i=1}^d\{0,\ldots,L_i-1\}\right)\setminus\{v\}.
}
\tag{3}
\]

并且

\[
\boxed{
M=(h-2)a+B_0,\qquad
g=\frac{(h-2)(a-1)}2,\qquad
U-g=B_0-h_0-1\ge0.
}
\tag{4}
\]

最后一个不等式当且仅当 \(d=2\) 取等号。所有分解次序都给出同一个 \(B\)，故该族同时满足最大模数候选的全部次序版本。

**证明。** 由 \((q-2)B_0>1\)，所有 \(\lambda_i>a/2\)；因此任意两个正生成元之和都大于 \(a\)，全部给定生成元均不可约。它们互不相同，且 \(\gcd(a,a-1)=1\)，所以确实构成 embedding dimension 为 \(d+1\) 的数值半群。

对式 (3) 的盒点定义混合进位数

\[
s(y)=\sum_i\beta_i y_i,
\qquad w(y)=a|y|-s(y).
\]

完整盒内的 \(s\) 恰好遍历 \(0,\ldots,a\)，被删除的 \(v\) 对应 \(s=a\)。因此 \(B\) 内的权重模 \(a\) 恰好各异且完备。

式 (3) 外的全部极小禁点，以及严格降成本的同余替换为

| 禁点 | 替换点 | 权重下降除以 \(a\) |
|---|---|---:|
| \(L_i e_i\)，\(i<d\) | \(e_{i+1}\) | \(L_i-1\) |
| \(q e_d\) | \(e_1\) | \(q-2\) |
| \(v\) | \(0\) | \(h-1\) |

其中第一类使用 \(L_i\beta_i=\beta_{i+1}\)，第二类使用 \(qB_0=a+1\)，第三类使用 \(s(v)=a\)。任意盒外或被删除点的非负向量都包含某个禁点，替换后仍非负，且权重严格下降一个正的 \(a\) 倍数。由于权重是非负整数，反复替换必终止于 \(B\)。剩余类完备性于是证明，\(B\) 的权重恰是各类的最小值；任何其他分解若有相同权重，也会严格下降到同一个类的更小盒点，矛盾。因此所有 Apéry 分解唯一。

\(B\) 的坐标极大点恰为 \(v-e_i\)，其权重为

\[
w(v-e_i)=(h-2)a+\beta_i.
\]

\(\beta_d=B_0\) 严格最大，故 \(M\) 在 \(v-e_d\) 唯一取得。完整盒的点数为 \(a+1\)，平均次数为 \(h/2\)，删去次数 \(h\) 的角点后

\[
\sum_{y\in B}|y|=\frac{h(a-1)}2.
\]

利用 \(s(y)\) 遍历 \(0,\ldots,a-1\)，从 Apéry genus 公式得到

\[
g=\frac1a\sum_yw(y)-\frac{a-1}{2}
=\sum_y|y|-(a-1)
=\frac{(h-2)(a-1)}2.
\]

最后计算 \(U\)。这里

\[
f_y=[B_0+s(y)]_a,
\qquad
\mathbf1_{\{f_y\ge a-\lambda_i\}}
=\mathbf1_{\{f_y\ge\beta_i\}}.
\]

当 \(s<a-B_0=(q-1)B_0-1\) 时，\(f_y\ge B_0\)，全部坐标均被计入。紧接的点 \(s=a-B_0\) 恰是 \(v-e_d\)，其 \(f_y=0\)，丢失全部 \(h-1\) 个次数。余下的尾部写成

\[
s=(q-1)B_0+t,\qquad 0\le t\le B_0-2.
\]

这些点最高位为 \(q-1\)，且 \(f_y=t+1<B_0\)，所以最高坐标全部不计。每个非零低位坐标 \(y_i\) 都使 \(t\ge\beta_i\)，故低位次数全部保留。因此相对总次数，精确丢失量为

\[
(h-1)+(B_0-1)(q-1).
\]

于是

\[
U-g=(a-1)-(h-1)-(B_0-1)(q-1)
=B_0-h_0-1.
\]

最后

\[
B_0=\prod_{i<d}\bigl(1+(L_i-1)\bigr)
\ge1+\sum_{i<d}(L_i-1)=1+h_0.
\]

所有 \(L_i-1\ge1\)，故只有一个低位因子，即 \(d=2\)，时等号成立。证毕。

这个命题证明了最大模数候选的一整个无界维数类别。它使用具体的严格约化与数字结构，不构成从一般的 \(a\notin\langle\lambda_i\rangle\) 推出候选的证明，也不主张扩大已有 Wilf 结果的文献范围。

## 固定四生成元的无界单层亏损

在上一命题中取 \((L_1,L_2,L_3)=(2,2,t+1)\)，\(t\ge2\)，并把坐标按权重升序排列。得到

\[
S_t=\langle4t-1,4t+1,4t+2,4t+3\rangle,
\qquad a=4t+3,
\]

\[
B=\bigl(\{0,\ldots,t\}\times\{0,1\}^2\bigr)
\setminus\{(t,1,1)\}.
\]

所有 Apéry 分解唯一，且

\[
\begin{gathered}
M=ta+4,\qquad c=(t-1)a+5=4t^2-t+2,\\
g=2t^2+t,\qquad U=g+1,\qquad H_a=-1,\\
W=4t^2-7t+6.
\end{gathered}
\tag{5}
\]

这族的最大次数为 \(t+1\)，没有固定次数上界。其阈值按升序为

\[
\theta_h=ha+5,\qquad 0\le h\le t-1.
\]

层质量可以显式计算：

| 层 | \(N_{\theta_h}\) | \(B_{\theta_h}\) | 层余量 \(eN_{\theta_h}-B_{\theta_h}-\ell_{\theta_h}\) |
|---|---:|---:|---:|
| \(h=0\) | \(1\) | \(0\) | \(-1\) |
| \(1\le h\le t-2\) | \(4h\) | \(8h-4\) | \(8h-4t+1\) |
| \(h=t-1\) | \(4t-3\) | \(9t-11\) | \(3t-4\) |

当 \(t=2\) 时中间行为空。为核对计数，写

\[
w(x,y,z)=(x+y+z)a-(4x+2y+z).
\]

对 \(1\le h\le t-2\)，低于阈值的点恰为 \(x+y+z\le h\)，其点数为

\[
(h+1)+2h+(h-1)=4h.
\]

这些点的边界质量只来自 \(y,z\) 的上边界，每个方向贡献 \(4h-2\)，故总和为 \(8h-4\)。在最高层，先取 \(x+y+z\le t-1\)，再多出一个点 \((t,0,0)\)；后者贡献边界质量 \(t+1\)，得到表中最后一行。第零层只含原点，\(\ell_{\theta_0}=5\)；其余层长都为 \(a\)。

表中层余量总和恰为 \(1\)，与式 (5) 一致。但对 \(t\ge3\)，第一完整层的余量为

\[
9-4t\longrightarrow-\infty.
\tag{6}
\]

因此即使 \(e=4\) 固定、全部生成元 primitive、全部 Apéry 分解唯一、整体 \(U-g\) 始终等于 \(1\)，单个 conductor 层的亏损仍然无界。若要沿式 (2) 证明一般候选，必须允许层间补偿；等权分解选择不是这个障碍的来源。

## 等权关系的切换式

一般 Apéry 元素可能有多个分解，因而还需要处理下闭性与次序。设非负向量 \(v,v'\) 满足

\[
\lambda\cdot v=\lambda\cdot v'=w_0,
\qquad r=v'-v,
\qquad \lambda\cdot r=0.
\]

定义这个关系在剩余类 \(f\) 上的代价变化

\[
q_r(f)=\sum_i r_i\mathbf1_{\{f\ge a-\lambda_i\}}.
\]

若把某个权重的分解从 \(v+z\) 换为 \(v'+z\)，其对 \(U\) 的精确变化为

\[
q_r([M-w_0-\lambda\cdot z]_a).
\tag{7}
\]

更一般地，若同一关系在权重 \(w\) 处应用整数次数 \(j_w\)，得到非负向量的新截面，则

\[
\Delta U=\sum_{w\in A}j_wq_r([M-w]_a).
\tag{8}
\]

关系的平均代价确实为零：

\[
\sum_{f=0}^{a-1}q_r(f)
=\sum_i r_i\lambda_i=0.
\tag{9}
\]

但这是均匀遍历全部剩余类的平均；实际强迫切换的上下文通常只占其中一部分，式 (9) 没有推出其和非负。

对一个有限下闭上下文 \(C\subseteq\mathbb N^d\)，若 \(v+C\) 到 \(v'+C\) 的同步替换确实给出两个合法分解截面，记

\[
F(z)=[M-w_0-\lambda\cdot z]_a.
\]

将 \(F\) 用同一公式定义到整个 \(\mathbb Z^d\)，便有

\[
F(z-e_i)=F(z)+\lambda_i
-a\mathbf1_{\{F(z)\ge a-\lambda_i\}}.
\]

利用 \(\lambda\cdot r=0\)，得到精确边界式

\[
\boxed{
a\Delta U
=\sum_i r_i\sum_{z\in C}\bigl(F(z)-F(z-e_i)\bigr).
}
\tag{10}
\]

在第 \(i\) 方向的一条上下文纤维 \(\{z_0+ke_i:0\le k\le L\}\)，内和望远镜消去为

\[
F(z_0+Le_i)-F(z_0-e_i).
\]

式 (10) 把同步换序的效果变成实际上下文边界的加权余数差，但这些差仍可正可负。实际下闭截面还会强迫传播：删去一个分解时，其被保留的倍数不能继续存在；插入一个分解时，它的所有因子也必须存在。所以不能独立挑选使式 (7) 最小的每个权重分解。

[factorization-coherence.md](factorization-coherence.md) 给出这项独立选择放松的真实失败，包括 \(\langle8,10,12,14,15\rangle\) 的局部成本下降与强迫补偿，以及固定五生成元的无界放松亏损族。那项失败不否定相容下闭截面的最大模数候选；这里的混合进位族则因分解唯一而完全避开该量词问题。

## 核验与范围

新脚本 [max-modulus-structure-check.py](max-modulus-structure-check.py) 只检查预先指定实例，没有执行搜索。它调用冻结的 [generator-modulus-check.py](generator-modulus-check.py) 构造 canonical 点，再独立用有限整数成员闭包核对最小生成元、conductor、genus、左元素和全部 Apéry 元素；逐条边核对式 (2)，并以按生成元更新的整数 coin-change 递推独立核对 Apéry 分解的唯一性。

最终检查包含：

* 固定三生成元层障碍 \(\langle7,10,11\rangle\)。
* 四生成元族的 \(t=2,3,4,10,30,100\)，逐一核对形状、全部禁点关系、式 (5) 与整张层公式表。
* 混合进位长度 \((2,3),(4,3),(2,2,3),(3,4,3),(2,3,4),(2,2,2,3),(2,3,2,4),(2,100)\)，核对真实形状、唯一分解、全部严格约化与式 (4)。

共 \(15\) 个实例，包含不同构造之间的重合；最终运行约 \(0.196\) 秒。加入一般盒检查前的一次运行约 \(0.157\) 秒，两次合计约 \(0.353\) 秒，小于本批允许的单进程 \(15\) 秒计算预算。完整点集、逐层计数、参数、源码与 helper 的 SHA-256 见 [max-modulus-structure-verification.json](max-modulus-structure-verification.json)。复现命令为

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/max-modulus-structure-check.py --seconds 15 --output research/wilf-conjecture/work/max-modulus-structure-verification.json
```

混合进位族的最小性、完整严格约化、最大点、genus 和尾部损失已由独立子路线纯纸面重推；根路线也独立重算了同一族的公式。另一条纯纸面子路线推导了式 (7)—(10)，并复核独立分解放松的无限族。有限核验只用于检查这些解析结论的实现与端点，不是它们成立的依据。

目前仍缺少在任意真实 primitive 生成元组、相容 canonical 下闭集上证明 \(U\ge g\) 的全局机制。式 (2) 证明层间补偿不可省略，式 (7)—(10) 保留关系切换的精确变化，而命题 (3)—(4) 只关闭了一个明确的数字结构类别。一般 Wilf 猜想和最大模数候选均保持未解决状态。
