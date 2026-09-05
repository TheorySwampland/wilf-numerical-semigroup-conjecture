# 以最小生成元为 Apéry 模数

后续更新：第十三批的 [conductor-flux.md](conductor-flux.md) 已在指定正权单项式序下构造最大最小生成元模数的 \(U_a<g\) 反例。本文默认升序 lex 候选仍未判定；“所有单项式序”与“所有下闭截面”的加强已被否定，详见 [review-conductor-order.md](review-conductor-order.md)。下文保留原批次结果与其固定数值范围。

记录日期为 2026-09-06。本批完整读取 `ENTRY.md`，未联网检索研究文献。结论是：原纤维恒等式对任意最小生成元模数都成立；取最大最小生成元时，纯剩余类候选精确等价于下文的 \(U\ge g\)。目前既没有证明这个候选，也没有找到反例；“至少存在一个最小生成元模数满足纯剩余类界”的更弱候选同样未解决。

本批保留了最大生成元最小性所增加的明确限制，证明了一个无限等号族，并给出两个不能直接沿用的推理：旧的 \(K\ge C\) 在新模数下可以失败，\(H_a\) 也不随所选生成元 \(a\) 单调下降。定向计算仅作诊断，实际总耗时约 \(13.662\) 秒，未将样本成功提升为一般结论。

\(R_a\) 依赖 canonical 分解规则，讨论候选时应预先固定这套规则。本文的数值表默认将其余生成元升序排列后使用字典序最小分解；降序及其他次序是额外的定向检查。要求候选对每个坐标次序成立是更强的量词版本，本批同样未能判定。以下恒等式与无限等号族证明对任意固定次序都成立。

## 任意最小生成元的精确式

设 \(S\ne\mathbb N\)，其最小生成元为 \(a,\lambda_1,\ldots,\lambda_d\)，其中 \(d=e-1\)，但暂不要求 \(a=m(S)\)。令

\[
A_a=\operatorname{Ap}(S,a),\qquad
B_a\subseteq\mathbb N^d,
\qquad w(y)=\lambda\cdot y.
\]

每个 Apéry 元素的最小生成元分解都不含 \(a\)，否则可减去 \(a\) 留在 \(S\)。用固定、平移相容的字典序选取每个元素的唯一分解，所得 \(B_a\) 仍是下闭集：若一个前驱权重不在 Apéry 集中，它减去 \(a\) 后仍在 \(S\)，从而原权重减去 \(a\) 也在 \(S\)，矛盾；若前驱有更小的等权分解，添加被删去的单位向量又会违反原点的 canonical 性。\(B_a\) 包含全部单位向量，且 \(|B_a|=a\)，权重双射到 \(A_a\)。

令 \(F=c-1\)。因为 \(F+a\in S\) 而 \(F\notin S\)，并且任何 Apéry 元素 \(w\) 都满足 \(w-a\le F\)，故

\[
M_a:=\max A_a=F+a=c+a-1.
\tag{1}
\]

按剩余类计数缺口还给出

\[
g=\frac1a\sum_{w\in A_a}w-\frac{a-1}{2}.
\tag{2}
\]

这些结论只要求 \(a\in S\setminus\{0\}\)；将 \(d\) 识别为 \(e-1\)，则用到了 \(a\) 确为一个最小生成元。

记 \(T_i(x)\) 为 \(B_a\) 中第 \(i\) 方向的纤维顶端，并定义

\[
b(y)=\sum_{i:y+e_i\notin B_a}(y_i+1),\qquad
D_a=\sum_y b(y)(M_a-w(y)).
\]

在每条坐标纤维上，\(\sum_x((T_i(x))_i-x_i)=\sum_xx_i\)。乘以 \(\lambda_i\) 并对方向求和，得到

\[
\sum_{i,x}w(T_i(x))=(d+1)\sum_xw(x),
\qquad \sum_y b(y)=da.
\]

因此

\[
D_a=daM_a-(d+1)\sum_{w\in A_a}w.
\]

将式 (1)、(2) 代入 \(W=e(c-g)-c\)，便得到所提任意生成元版本

\[
\boxed{W=\frac{D_a}{a}-\frac{(d-1)(a-1)}2.}
\tag{3}
\]

对 \(y\in B_a\)，写

\[
M_a-w(y)=ak_y+f_y,\qquad 0\le f_y<a,
\]

\[
K_a=\sum_yb(y)k_y,\qquad
R_a=\sum_yb(y)f_y,\qquad
Q_a=\frac{(d-1)a(a-1)}2.
\]

于是

\[
\boxed{
D_a=R_a+aK_a,\qquad
H_a:=\frac{Q_a-R_a}{a}\in\mathbb Z,\qquad W=K_a-H_a.
}
\tag{4}
\]

整数性也直接来自 \(H_a=K_a-W\)。因此任意一个最小生成元满足 \(R_a\ge Q_a\) 都足以证明该半群满足 Wilf，最大生成元版本则是一个更强的待证候选。仅仅把 \(a\) 换成任意足够大的半群元素不能继续使用原来的 \(e\)：若 \(a\) 冗余，保留全部最小生成元将有 \(d=e\)，式 (3) 计算的是增加一个形式生成元后的数量，而非原 \(W\)。

## 最大生成元给出的等价计数

现在令 \(a\) 为最大的最小生成元，故所有 \(0<\lambda_i<a\)。沿每条坐标边，

\[
f_{y-e_i}=f_y+\lambda_i-a\mathbf1_{\{f_y\ge a-\lambda_i\}}.
\tag{5}
\]

定义

\[
U=\sum_{y\in B_a}\sum_{i=1}^d
y_i\,\mathbf1_{\{f_y\ge a-\lambda_i\}}.
\tag{6}
\]

利用 \(b(y)=d+|y|-\sum_{i:y+e_i\in B_a}(y_i+1)\) 换序求和，并令 \(T=a(a-1)/2=\sum_y f_y\)，有

\[
\begin{aligned}
R_a
&=dT+\sum_y|y|f_y-\sum_{y\ne0}\sum_{i:y_i>0} y_i f_{y-e_i}\\
&=dT-\sum_yw(y)+aU\\
&=Q_a+a(U-g).
\end{aligned}
\]

所以最大的生成元候选精确化为

\[
\boxed{R_a\ge Q_a\iff U\ge g,\qquad H_a=g-U.}
\tag{7}
\]

若令 \(n=|L|\)，由 \(W=dn-g\) 与式 (4) 又有

\[
\boxed{K_a=dn-U.}
\tag{8}
\]

由于 \(M_a=c+a-1\)，还有 \(f_y=a-1-[w(y)-c]_a\)。因此式 (6) 可以写成

\[
U=\sum_{i=1}^d
\sum_{\substack{w\in A_a\\ {}[w-c]_a<\lambda_i}}y_i(w).
\tag{9}
\]

即在 conductor 区间 \([c,c+a)\) 的前 \(\lambda_i\) 个剩余类位置上，计数 canonical 分解的第 \(i\) 个坐标。一般证明需要说明这个加权计数至少为 genus；式 (7)—(9) 自身没有提供这个方向的不等式。

任意生成元模数也有相同的换序公式，只须把式 (6) 的指示量换成 \(\lfloor(f_y+\lambda_i)/a\rfloor\)。最大生成元的特殊性是每个这样的商都只有 \(0\) 或 \(1\)，而不是某种已经证明的正性。

### 旧几何层数不能直接使用

在最小模数 \(m\) 下，旧证明利用其他生成元 \(\lambda_i\ge m+1\) 推出 \(K\ge C\)。现在 \(\lambda_i<a\)，边上的整数商可以不增长，旧下界确实可能失败。

例如 \(S=\langle3,4,5\rangle\) 取 \(a=5\)、\(\lambda=(3,4)\)，有

\[
B_5=\{(0,0),(1,0),(0,1),(2,0),(1,1)\},\qquad M_5=7.
\]

其 \(b(0,1)=2\)，且 \((0,1)\) 上方仍有一步，因此原几何量 \(C=2\)。但所有具有正 \(b\) 的点距最大权重均小于 \(5\)，故

\[
K_5=0<C=2,\qquad R_5=Q_5=10.
\]

这一失败不影响式 (3)—(9)，也没有否定最大模数的纯剩余类候选。

## 从删除最大生成元得到的限制

记

\[
T_0=\langle\lambda_1,\ldots,\lambda_d\rangle,
\qquad S=T_0+a\mathbb N.
\]

\(T_0\) 可能具有大于一的 gcd，不必自身是数值半群。\(a\) 的最小生成元性质给出

\[
a\notin T_0.
\tag{10}
\]

\(A_a\) 是 \(T_0\) 在模 \(a\) 各剩余类中的最小权重代表；这些代表仍全部存在，因为 \(\gcd(a,\lambda_1,\ldots,\lambda_d)=1\)。设其为 \(a_r\)，则对 \(1\le r<a\)，\(a_r+a_{a-r}\) 是 \(T_0\) 中一个正的 \(a\) 倍数。式 (10) 禁止它等于 \(a\)，所以

\[
\boxed{a_r+a_{a-r}\ge2a.}
\tag{11}
\]

此外，\(T_0\cap[1,a-1]\) 与其关于 \(a\) 的反射不相交；当 \(a\) 为偶数时，\(a/2\) 也不属于这个集合。因而

\[
d\le|T_0\cap[1,a-1]|\le\left\lfloor\frac{a-1}{2}\right\rfloor,
\qquad a\ge2e-1.
\tag{12}
\]

式 (11) 求和还能给出 \(g\ge(a-1)/2\)。这些是最大模数候选真正拥有的额外限制，不能把其他模数反例的权重直接取剩余类而假定仍保留它们：取模后的生成元可能已经生成了 \(a\)，且 canonical Apéry 形状也可能改变。

目前的结构缺口是，式 (10) 只禁止总成本恰为 \(a\) 的正组合；总成本为 \(2a,3a,\ldots\) 的组合以及等权分解仍然存在。它们决定式 (6) 的坐标分布。尚未从式 (11)、(12) 推出 \(U\ge g\) 的有效计数或注入。

## 最大模数的无限等号族

对整数 \(m\ge2\)、\(k\ge1\)，令

\[
S=\langle m,km+1,\ldots,km+m-1\rangle
=m\mathbb N\cup[km,\infty).
\]

这些生成元均最小，\(e=m\)、\(c=km\)、\(n=k\)，所以 \(W=0\)。最大生成元是

\[
a=(k+1)m-1.
\]

只有左元素可能对 \(K_a\) 有贡献，因为 \(w\ge c\) 时 \(M_a-w<a\)。左元素恰为 \(jm\)、\(0\le j<k\)。它们的每个坐标后继仍是具有唯一分解的 Apéry 元素：

* 加上 \(m\) 后，权重不超过 \(km<a\)，分解只能使用 \(m\)。
* 加上 \(km+r\)、\(1\le r\le m-2\) 后，权重是 \((k+j)m+r<2km\)，因此不可能包含两个高生成元；剩余类又确定了唯一的高生成元。该权重减去 \(a\) 等于 \((j-1)m+r+1\)，若非负，则是小于 conductor 的非 \(m\) 倍数，故为缺口。

因此这些左点的全部坐标后继均在 canonical \(B_a\) 中，\(b(jm)=0\)。于是

\[
\boxed{K_a=0,\qquad H_a=0,\qquad R_a=Q_a.}
\tag{13}
\]

该族说明，即使最大生成元候选成立，其不等号也不能普遍加强为严格大于。这是一个已有 Wilf 等号族上的新模数核验，不主张扩大已知 Wilf 范围。

## 定向 gluing 核验

为避免重复一般随机样本，本批检查

\[
S'=qS_0+b\mathbb N,\qquad
q\ge2,\quad b\in S_0,\quad\gcd(q,b)=1,
\quad b>q\max\operatorname{Gen}(S_0).
\tag{14}
\]

这里 \(b\) 自动成为最大的最小生成元：它不被 \(q\) 整除，不能由其余生成元生成；所有 \(q\) 倍的原生成元都小于 \(b\)，原来的最小性也得以保留。由 \(b\in S_0\) 和模 \(b\) 乘以 \(q\) 的双射，有

\[
\operatorname{Ap}(S',b)=q\operatorname{Ap}(S_0,b).
\tag{15}
\]

canonical 等权分解的次序不受共同乘以 \(q\) 影响，因此可以先精确构造 \(S_0\) 的模 \(b\) 代表，再缩放权重。这一步没有假设 standard 下闭集是某个旧 Apéry 集的直积；即使数值代表形成柱体，等权分解选择也必须另行核验。

第一阶段 [generator-modulus-check.py](generator-modulus-check.py) 先对七个固定半群的全部 \(38\) 个最小生成元模数核验式 (3)、(4)，逐半群确认 \(c,g,W\) 均相同。随后以固定的七个基半群、八个 \(q\) 和明确偏移集合执行式 (14)，模数限制为 \(6000\)。\(1200\) 个参数提议中共完成 \(1300\) 次升序或降序 canonical 核验，未发现 \(H_b>0\)。最接近失败的是

\[
S'=\langle52,56,64,68,69\rangle,\qquad b=69,
\]

\[
(g,U,H_b,K_b,W)=(202,204,-2,428,430).
\]

第二阶段 [generator-modulus-focus.py](generator-modulus-focus.py) 围绕十三点基半群及固定低 \(W\) 基半群继续检查连续 \(q\)，并对两组 \(q=4\) 的十三点邻域检查全部 \(24\) 个坐标次序。\(2124\) 个参数提议得到 \(2848\) 次 canonical 核验，仍无失败，但达到真实的正 Wilf 余量边界

\[
S'=\langle8,10,12,14,15\rangle,\qquad b=15,
\]

\[
(c,g,n,e)=(22,13,9,5),\qquad
U=g=13,\quad R_b=Q_b=315,\quad K_b=W=23.
\]

因此 \(H_b=0\) 也可能发生在 \(W>0\) 的半群上。

两阶段实际耗时分别约 \(10.005\) 秒与 \(3.657\) 秒，均完成预设网格，合计 \(13.662\) 秒，小于本批允许的 \(20\) 秒计算预算。上述次数包含坐标次序，阶段之间也可能重复同一半群，不能视为 \(4148\) 个互不相同的半群。完整参数、最优记录及源码 SHA-256 分别见 [generator-modulus-verification.json](generator-modulus-verification.json)、[generator-modulus-focus.json](generator-modulus-focus.json)。

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/generator-modulus-check.py --seconds 20 --output research/wilf-conjecture/work/generator-modulus-verification.json
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/generator-modulus-focus.py --seconds 8 --output research/wilf-conjecture/work/generator-modulus-focus.json
```

第二阶段是在第一阶段提前完成后，使用剩余预算执行；在不同机器上重现时，应同样遵守总预算，而非无条件将两个时间上限相加。

## 模数选择并不单调

固定样本还显示，不能通过一个未经证明的单调性把最小模数结论传到最大模数。对

\[
S=\langle14,22,23,57,61,62,63\rangle,
\]

按其余生成元升序选择 canonical 分解，有

\[
\begin{array}{c|rrrrrrr}
a&14&22&23&57&61&62&63\\\hline
H_a&1&-3&-3&-11&-14&-15&-14
\end{array}
\]

其中 \(H_{63}>H_{62}\)。另一例 \(\langle83,161,558,559,580,817,823\rangle\) 具有 \(H_{83}=-68\)、\(H_{161}=-48\)，同样随模数增大而上升。十三点半群 \(\langle13,14,16,17\rangle\) 则对所有四个生成元都有 \(H_a=0\)、\(K_a=W=17\)。这些结果均未否定“最大模数非正”或“至少一个模数非正”，但排除了简单的逐生成元单调下降论证。

任意模数的代数、最大模数的进位计数及式 (10)—(13) 已由另一条不执行计算的独立推导交叉检查。剩余工作仍是证明 \(U\ge g\)，或找到违反它的真实 primitive 生成元组与 canonical 下闭集；本批有限定向成功没有关闭这个缺口。

根路线另完整复核正文与两个脚本，并用有限成员闭包及按整数权重递推的字典序分解，独立重构 \(\langle3,4,5\rangle\)、\(\langle8,10,12,14,15\rangle\)、\(\langle52,56,64,68,69\rangle\) 的最大模数实例。三者的 \((U,g)\) 分别为 \((2,2)\)、\((13,13)\)、\((204,202)\)，\((K_a,W)\) 分别为 \((0,0)\)、\((23,23)\)、\((428,430)\)，全部与本文一致。
