# 终点整数层数与缺口尾部的锐界

记录日期为 2026-09-06。本路线完整读取 `ENTRY.md` 与当前 [RESULT.md](../output/RESULT.md)，未联网检索研究文献。本批把 [完整 Apéry 图的终点误差](carry-bound.md) 与 [极大缺口覆盖公式](gap-cover.md) 联系起来，证明

\[
0\le\mathcal T:=K-L_q^A\le(e-1)R_*\le(e-1)R_{\rm gap},
\qquad
R_*=n-|S\cap[0,f_*]|,\quad f_*=\min\operatorname{PF}(S).
\]

这里 \(R_*\) 只使用最小极大缺口的尾部；\(R_{\rm gap}\) 是所有极大缺口尾部的总和。常数 \(e-1\) 在每个固定 \(e\ge3\) 下均不可统一减小。这是被递推遗漏的非负补偿的**上界**，不是所需的 \(K\ge H\) 下界，因而没有解决一般 Wilf 猜想。下文还给出覆盖开始出现的准确整数高度，并用一个真实无限族说明：只保留 Apéry 图的终点可达关系会漏掉全部覆盖重叠，漏项相对于 \(\mathcal T\) 甚至可以无界增长。

## 两种分解及符号

设 \(S\ne\mathbb N\)，\(m=m(S)\)，\(e=d+1\)，\(d\ge1\)，并令

\[
A=\operatorname{Ap}(S,m),\quad M=\max A,\quad F=M-m,
\quad n=|S\cap[0,F]|.
\]

取 canonical Apéry 分解下闭集 \(B\subseteq\mathbb N^d\)，把其纤维顶端重数 \(b(y)\) 按权重双射视作 \(b(w)\)，\(w\in A\)。对 \(U\subseteq A\)，记 \(b(U)=\sum_{w\in U}b(w)\)。于是 \(b(A)=dm\)。写

\[
M-w=mk_w+r_w,\qquad 0\le r_w<m.
\]

记 \(Z=\{f+m:f\in\operatorname{PF}(S)\}\)，\(t=|Z|\)，并令 \(Z(w)\) 为全 Apéry 加法图中从 \(w\) 可达的终点集。它非空，且 \(z\in Z(w)\) 等价于 \(z-w\in S\)。这些终点及可达关系的识别已在 [carry-bound.md](carry-bound.md) 中证明，这里直接使用其精确式

\[
\mathcal T=K-L_q^A
=\sum_{w\in A}b(w)\min_{z\in Z(w)}k_z,
\qquad
W=L_q^A-H+\mathcal T.
\tag{1}
\]

终点 \(z=f+m\) 的 \(k_z\) 正是 \(\lfloor(F-f)/m\rfloor\)。另一方面，令

\[
I_f=\{f-s:s\in S,\ 0\le s\le f\},\qquad n_f=|I_f|,
\]

\[
R_{\rm gap}=\sum_{f\in\operatorname{PF}(S)}(n-n_f),
\qquad
O=\sum_{x\notin S}\left(\#\{f:x\in I_f\}-1\right).
\]

覆盖路线的精确式为

\[
W=(d-t)n+R_{\rm gap}+O.
\tag{2}
\]

下标用于区分缺口尾部 \(R_{\rm gap}\) 与原 Apéry 剩余类加权和 \(R\)。平凡半群 \(S=\mathbb N\) 的 \(W=0\) 单独成立。

## 缺口尾部的精确层数

每个剩余类中不超过 \(F\) 的半群元素恰有

\[
\max\left(0,\left\lfloor\frac{F-w}{m}\right\rfloor+1\right)
=\left\lfloor\frac{M-w}{m}\right\rfloor=k_w
\]

个。因此

\[
n=\sum_{w\in A}k_w.
\tag{3}
\]

同理，对 \(z=f+m\in Z\)，

\[
\begin{aligned}
n_f
&=\sum_{w\in A}\left(\left\lfloor\frac{z-w}{m}\right\rfloor\right)_+\\
&=\sum_{w\in A}\bigl(k_w-k_z-\mathbf1_{\{r_w<r_z\}}\bigr)_+.
\end{aligned}
\tag{4}
\]

其中 \(x_+=\max(x,0)\)。于是

\[
R_{\rm gap}
=\sum_{w\in A,z\in Z}\min\bigl(k_w,k_z+\mathbf1_{\{r_w<r_z\}}\bigr).
\]

对整数 \(h\ge1\)，定义

\[
N_h=\#\{w\in A:k_w\ge h\},\qquad
t_h=\#\{z\in Z:k_z\ge h\}.
\]

利用 \(\min(a,b)=\sum_{h\ge1}\mathbf1_{a\ge h}\mathbf1_{b\ge h}\)，可得精确分层式

\[
\boxed{
R_{\rm gap}=\sum_{h\ge1}N_h t_h
+\#\{(w,z)\in A\times Z:k_w>k_z,\ r_w<r_z\}.
}
\tag{5}
\]

第二项不是可以普遍删除的等式误差；它非负，所以第一项只是尾部的一个下界。

## 终点误差与尾部的锐桥梁

定义

\[
V_h=\{w\in A:Z(w)\subseteq\{z\in Z:k_z\ge h\}\}.
\]

即 \(V_h\) 中的点只能到达深度至少为 \(h\) 的终点。由式 (1) 分层得到

\[
\mathcal T=\sum_{h\ge1}b(V_h).
\tag{6}
\]

**引理。** 对每个 \(h\ge1\)，有 \(b(V_h)\le dN_h\)。

**证明。** 若 \(w\in V_h\)，任选其可达终点 \(z\)。因为 \(z\ge w\)，所以 \(k_w\ge k_z\ge h\)。现在按 canonical 下闭集的纤维解释 \(b(V_h)\)：它恰计数所有有序对 \((i,x)\)，其中 \(x\in B\)，且第 \(i\) 方向的纤维顶端 \(T_i(x)\) 的权重属于 \(V_h\)。

设该顶端权重为 \(w\)。从 \(x\) 到顶端的坐标路径权重递增，故 \(k_{\lambda\cdot x}\ge k_w\ge h\)。因此被计入的 \(x\) 只能是 \(N_h\) 个满足该层数限制的点之一；每个 \(x\) 只有 \(d\) 个方向。故总数至多 \(dN_h\)。证毕。

令

\[
f_*=\min\operatorname{PF}(S),\qquad
h_*:=\left\lfloor\frac{F-f_*}{m}\right\rfloor=\max_{z\in Z}k_z,
\]

\[
N_*:=\sum_{w\in A}\min(k_w,h_*),\qquad
R_*:=n-n_{f_*}=\max_f(n-n_f).
\]

**定理。** 对每个非平凡数值半群及上述 canonical 分解，

\[
\boxed{0\le\mathcal T\le dN_*\le dR_*\le dR_{\rm gap}.}
\tag{7}
\]

**证明。** 若 \(h>h_*\)，则没有深度至少为 \(h\) 的终点，故 \(V_h\) 为空。由引理和式 (6)，

\[
\mathcal T=\sum_{h=1}^{h_*}b(V_h)
\le d\sum_{h=1}^{h_*}N_h=dN_*.
\]

把式 (4) 用于终点 \(f_*+m\)，有

\[
R_*=\sum_{w\in A}\min\bigl(k_w,h_*+\mathbf1_{\{r_w<r_{f_*+m}\}}\bigr)
\ge N_*.
\]

因为 \(n_f\) 随 \(f\) 单调不减，\(R_*\) 确为最大的单项尾部，因而 \(R_*\le R_{\rm gap}\)。非负性已经包含在式 (1) 中。证毕。

较弱的 \(\mathcal T\le dR_{\rm gap}\) 也直接来自逐层比较：\(V_h\ne\varnothing\) 时必有 \(t_h\ge1\)，所以 \(b(V_h)\le dN_ht_h\)，再使用式 (5)。独立审查据同一个纤维计数提出了上述 \(R_*\) 加强，本路线重推确认。

于是两套结构量给出的确切限制是

\[
L_q^A-H\le W\le L_q^A-H+dN_*\le L_q^A-H+dR_*.
\tag{8}
\]

左侧是已有递推下界，右侧是本批得到的补偿上界。式 (8) 没有迫使左侧或 \(W\) 为非负，也不能把式 (7) 反向当成正补偿来源。

## 全 Apéry 图以外何时开始覆盖

设 \(a_r\) 是剩余类 \(r\) 的 Apéry 代表。对 \(w\in A\setminus\{0\}\)，令 \(q_w=\lfloor w/m\rfloor\)。该剩余类中的缺口恰为

\[
w-jm,\qquad 1\le j\le q_w.
\]

对 \(z\in Z\)，定义整数

\[
\eta(w,z)=\frac{a_{[z-w]_m}-(z-w)}m.
\tag{9}
\]

它非负，因为 \(w+a_{[z-w]_m}\in S\)，且与最小代表 \(z\) 同余，故 \(w+a_{[z-w]_m}\ge z\)。差 \(z-w\) 可以为负，式 (9) 仍然成立。

对缺口 \(x=w-jm\)，直接按剩余类判定 \(z-m-x\in S\)，得到

\[
\begin{aligned}
x\in I_{z-m}
&\iff z-w+(j-1)m\ge a_{[z-w]_m}\\
&\iff j>\eta(w,z).
\end{aligned}
\tag{10}
\]

特别地，\(\eta(w,z)=0\) 当且仅当 \(z-w\in S\)，亦即 \(z\in Z(w)\)。因此全 Apéry 终点可达关系只记录了最上方缺口 \(w-m\) 已经拥有的覆盖。对更低的 \(w-jm\)，正的 \(\eta\) 会引入额外终点覆盖。

逐剩余类求和，得到不丢失这些信息的精确式

\[
\boxed{
O=\sum_{w\in A\setminus\{0\}}
\left(\sum_{z\in Z}(q_w-\eta(w,z))_+-q_w\right).
}
\tag{11}
\]

只保留 \(\eta=0\) 时，所得下界为

\[
O_0=\sum_{w\in A\setminus\{0\}}q_w\bigl(|Z(w)|-1\bigr)\le O,
\]

而被遗漏的重叠具有精确公式

\[
\boxed{
E:=O-O_0
=\sum_{\substack{w\in A\setminus\{0\},\ z\in Z\\\eta(w,z)>0}}
(q_w-\eta(w,z))_+.
}
\tag{12}
\]

这里的 \(E\) 与式 (1) 的 \(\mathcal T\) 是不同的舍弃量。前者来自没有被零进位可达关系记录的正加法进位；后者来自已可达终点距最大点的整数层数。下面的无限族排除了把二者直接相互控制的朴素方案。

## 锐常数与遗漏重叠的真实无限族

取整数 \(u\ge1\)、\(d\ge2\)，记

\[
\kappa=d-1,\qquad m=u+d,\qquad a=2m+1,
\qquad c=(2u+1)m,
\]

\[
S=\langle m,a\rangle\cup[c,\infty).
\tag{13}
\]

其 Apéry 集为

\[
A=\{ia:0\le i\le u\}
\ \cup\
\{c+r:u+1\le r\le m-1\}.
\tag{14}
\]

**真实 Apéry 与最小生成元。** 第一部分的残数为 \(0,\ldots,u\)，各权重均小于 \(c\)。任何含至少 \(u+1\) 个 \(a\) 的和满足

\[
(u+1)a=(2u+2)m+u+1>c+m-1.
\]

因此它不可能改善式 (14) 中的任何代表。添加正倍数的 \(m\) 也不会改善权重。对其余残数 \(r>u\)，最小元素只能来自被加入的尾部，恰为 \(c+r\)。这证明了式 (14)。最大值为 \(M=c+m-1\)，故实际 conductor 确为 \(c\)。

最小生成元恰为 \(m,a\) 及第二部分的 \(\kappa\) 个高元素：高元素不可能由 \(m,a\) 表出，而任何高元素再加一个正半群元素都大于 \(M\)。因此 \(e=d+1\)，且分解唯一，canonical 形状是一条长度 \(u\) 的坐标轴加 \(\kappa\) 个其他轴单位点。

全 Apéry 图只有这条轴上的邻边及从原点到各高元素的孤立分支。其低终点 \(ua\) 的深度为 \(1\)，全部高终点深度为零。由此

\[
t=d,\qquad V_1=\{ia:1\le i\le u\},
\qquad N_1=u+1,\qquad t_1=1,
\]

且其余 \(V_h\) 为空。对 \(1\le i<u\)，有 \(b(ia)=\kappa\)；轴顶端有 \(b(ua)=u+1+\kappa=m\)。因此

\[
\boxed{\mathcal T=\kappa(u-1)+m=du+1.}
\tag{15}
\]

层数为 \(k_0=2u+1\)、\(k_{ia}=2(u-i)+1\)（\(1\le i\le u\)），高元素层数为零，所以 \(n=(u+1)^2\)。低终点对应的极大缺口 \(ua-m\) 以下恰有 \(u(u+1)\) 个半群元素；每个高终点对应的极大缺口都大于最大的左元素 \(ua\)。因此

\[
\boxed{N_*=R_*=R_{\rm gap}=(u+1)^2-u(u+1)=u+1.}
\tag{16}
\]

在式 (5) 中，残数指示修正也恰为零。这给出

\[
\frac{\mathcal T}{R_{\rm gap}}
=\frac{du+1}{u+1}
=d-\frac{d-1}{u+1}\longrightarrow d
\quad(u\to\infty).
\]

故式 (7) 的常数对每个固定 \(d\ge2\) 都是锐的。同时，这个真实族逐项否定了更强的 \(\mathcal T\le R_{\rm gap}\)，也否定了逐层猜测 \(b(V_h)\le N_h t_h\)。

每个非零 Apéry 元素只可达一个终点，所以 \(O_0=0\)。由式 (14) 求和得

\[
g=u(u+1)+\kappa(2u+1),\qquad
W=u+1+\kappa u^2.
\]

因为 \(t=d\)，式 (2) 化为 \(W=R_{\rm gap}+O\)。于是

\[
\boxed{O=E=\kappa u^2,\qquad O_0=0.}
\tag{17}
\]

固定 \(d\ge2\) 而令 \(u\to\infty\)，有 \(E/\mathcal T\to\infty\)。因此不存在只依赖 \(e\) 的有限常数，能普遍用 \(\mathcal T\) 上界式 (12) 的遗漏重叠。该族实际 \(K=W\)、\(H=0\)，且已满足基础 type 条件；它的用途是证明桥梁常数及失效机制，不能把它当作新的 Wilf 难例。

最小结构的子族 \(u=1\) 为

\[
S=\langle m,2m+1\rangle\cup[3m,\infty),\qquad m\ge3.
\]

此时所有非零 Apéry 元素都是终点，却有

\[
\mathcal T=m,\qquad R_{\rm gap}=2,\qquad O=m-2,\qquad O_0=0.
\]

因而这一障碍甚至不要求复杂的 Apéry 内部可达图。

## 指定样本的独立核验

固定核验以下四个已存样本；没有扩大随机样本数量：

\[
\begin{aligned}
S_{14}&=\langle14,22,23,57,61,62,63\rangle,\\
S_{73}&=\langle73,74,177,322,948\rangle,\\
S_{83}&=\langle83,161,558,559,580,817,823\rangle,\\
S_{89}&=\langle89,169,170,179\rangle.
\end{aligned}
\]

其中 \(83\) 点样本沿用已有坐标次序 \((558,580,823,161,817,559)\)，以使 canonical 重数及整数递推量可直接对照。

| \(m\) | \(e\) | \(t\) | \(H\) | \(L_q^A\) | \(\mathcal T\) | \((e-1)N_*\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | 7 | 8 | 1 | 36 | 0 | 0 |
| 73 | 5 | 9 | 1 | 1113 | 180 | 1376 |
| 83 | 7 | 14 | −68 | 2413 | 1784 | 4890 |
| 89 | 4 | 16 | −8 | 391 | 116 | 243 |

按相同顺序，四组 \((h_*,N_*,R_*)\) 为 \((0,0,5)\)、\((6,344,346)\)、\((14,815,824)\)、\((1,81,137)\)。

| \(m\) | \(n\) | \(R_{\rm gap}\) | \(O\) | \(O_0\) | \(E=O-O_0\) | 仅用 \(O_0\) 的 Wilf 下界 | 实际 \(W\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | 13 | 11 | 50 | 13 | 37 | −2 | 35 |
| 73 | 504 | 1263 | 2549 | 585 | 1964 | −672 | 1292 |
| 83 | 929 | 6028 | 5669 | 1096 | 4573 | −308 | 4265 |
| 89 | 489 | 872 | 6000 | 1792 | 4208 | −3693 | 515 |

这里“仅用 \(O_0\) 的 Wilf 下界”为 \((d-t)n+R_{\rm gap}+O_0\)。四个样本全部为负，说明把终点可达关系直接用作缺口覆盖已经在这些固定样本上损失过多。尤其 \(14\) 点样本具有 \(\mathcal T=0\)、\(R_{\rm gap}=11\)、\(E=37\)：递推已经准确恢复 \(K\)，但缺口尾部及延迟重叠仍非零。这同时排除了任何正的普遍比例下界 \(\mathcal T\ge\alpha R_{\rm gap}\)、\(\alpha>0\)。

式 (5) 中“层数部分 + 指示部分”的四组结果分别是

\[
11=0+11,\quad
1263=1126+137,\quad
6028=5461+567,\quad
872=648+224.
\]

脚本 [terminal-carry-check.py](terminal-carry-check.py) 先由已有精确 Apéry 程序取得 canonical 重数，再从生成元用独立逐整数加法闭包重构 conductor、缺口、最小生成元、Apéry 代表和 PF 覆盖。它逐缺口、逐终点比对式 (10)，并检查式 (1)—(7)、(11)、(12) 的全部恒等式。另固定检查无限族的六组参数

\[
(u,d)=(1,2),(1,8),(2,2),(4,2),(3,4),(20,4).
\]

全部 \(42{,}996\) 个缺口—终点覆盖比较通过，所有六组解析公式一致。运行采用单进程、至多 \(30\) 秒预算，本次实际约 \(0.024\) 秒。数据与脚本、辅助文件 SHA-256 见 [terminal-carry-verification.json](terminal-carry-verification.json)。从仓库根目录重现：

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/terminal-carry-check.py --seconds 30 --output research/wilf-conjecture/work/terminal-carry-verification.json
```

无限族由式 (13)—(17) 的解析推导覆盖，有限计算用于检查实现和符号边界。本批确立了两条路线之间的锐定量关系及其直接合并的障碍，没有产生已经验证扩大适用范围的新 Wilf 充分条件。尚缺的是利用正加法进位 \(\eta\) 的相关性，或其他半群结构，给出真正支付实际正缺额 \(H\) 的下界。

完整正文、最强不等式链、无限族与覆盖偏移公式均已通过 [独立复核](review-terminal-carry.md)。复核另从成员关系重构六个不同选择的族成员及 \(14\) 点样本，并给出不经分层的直接纤维求和证明；该独立批次与本脚本的十例批次分别记录，不合并为同一次运行。
