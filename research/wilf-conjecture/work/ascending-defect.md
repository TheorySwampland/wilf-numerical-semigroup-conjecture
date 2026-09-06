# 默认升序正规形的重置缺额

最大 primitive 模数的默认升序 lex 正规形，可以由删除最小、最大生成元后的子幺半群的到达点精确恢复。本文给出有限柱分解、一个直接计算默认收费的公式，以及把完整重置损失与原有余量比较的充分条件。它们适用于该子幺半群不是数值半群、甚至只含零的情形。

但“优先减少最小生成元指数的完整合法交换，总使收费不下降”不成立。真实例子 \(S=\langle4,6,7\rangle\) 中，唯一一次完整重置使收费由 \(7\) 降至 \(6\)。默认值仍大于 genus \(5\)，所以这不是默认最大模数候选或 Wilf 猜想的反例。一般默认候选仍未解决。

本批完整重读 `ENTRY.md`，未联网检索文献。一般公式与小例由独立纸面子任务复核，并通过 [完整独立审查](review-ascending-defect.md)；固定程序只核验三个预先选定的边界例，资源和记录见文末。

## 固定次序与子幺半群

设 \(S\ne\mathbb N\) 为数值半群，其全部 primitive 按大小排列为

\[
m<\lambda_1<\cdots<\lambda_k<a,
\qquad c=c(S),\quad g=g(S),\quad M=c+a-1.
\tag{1}
\]

允许 \(k=0\)。删去最大生成元 \(a\) 后，本文的默认次序始终是坐标 \((m,\lambda_1,\ldots,\lambda_k)\) 的字典序：先最小化 \(m\) 指数，再依次最小化后面的坐标。令

\[
A_a=\operatorname{Ap}(S,a),\qquad
T=\langle\lambda_1,\ldots,\lambda_k\rangle.
\]

这里 \(T\) 可能有非平凡 gcd，也可能是 \(\{0\}\)；不假设其余有限。对 \(t\in T\)，用 \(\rho(t)\in\mathbb N^k\) 表示只使用 \(\lambda_i\) 的升序 lex 最小分解。\(k=0\) 时，\(\rho(0)\) 是空向量。

记 \([z]_b\) 为 \(z\) 模 \(b\) 的最小非负剩余。实际最大目标 \(M\) 的收费指示量是

\[
\chi_\lambda(w)
=\mathbf1_{\{[w-c]_a<\lambda\}},
\qquad 0<\lambda<a.
\tag{2}
\]

若默认分解为 \((j(w),x(w))\)，则 [generator-modulus.md](generator-modulus.md) 的等价式为

\[
U_{\rm asc}
=\sum_{w\in A_a}
\left(j(w)\chi_m(w)+\sum_{i=1}^k x_i(w)\chi_{\lambda_i}(w)\right),
\qquad H_a=g-U_{\rm asc}.
\tag{3}
\]

因此这里的目标是 \(U_{\rm asc}\ge g\)。下文没有改变目标、模数或默认次序。

## 由最小模数给出的有限列

对 \(0\le r<m\)，令 \(\alpha_r\) 是 \(\operatorname{Ap}(S,m)\) 中剩余类 \(r\) 的代表，并定义

\[
E_r=a+\alpha_{[r-a]_m},
\qquad L_r=\frac{E_r-\alpha_r}{m}.
\tag{4}
\]

则 \(L_r\) 是非负整数，而且

\[
A_a\cap(r+m\mathbb Z)
=\{\alpha_r+vm:0\le v<L_r\},
\qquad \sum_{r=0}^{m-1}L_r=a.
\tag{5}
\]

证明只需比较同一剩余类中的两个集合。\(S\) 从 \(\alpha_r\) 开始连续包含每个后继，而 \(a+S\) 从 \(E_r\) 开始连续包含每个后继；\(a+S\subseteq S\) 保证 \(E_r\ge\alpha_r\)。二者之差恰是式 (5)。

如果 \(L_r>0\)，则 \(\alpha_r\in A_a\)。它的分解既不能含 \(m\)，也不能含 \(a\)，所以

\[
\alpha_r\in T\qquad(L_r>0).
\tag{6}
\]

还存在一个不需要 conductor 上界的有限性限制。令 \(d_0=\gcd(m,a)\)，则

\[
0\le L_r\le\frac{a}{d_0},
\tag{7}
\]

因为 \(\alpha_r+(a/d_0)m-a=\alpha_r+(m/d_0-1)a\in S\)，所以该后继最迟已经离开 \(A_a\)。

在每个非空列中，按大小列出全部 \(T\) 到达点：

\[
t_{r,0}=\alpha_r<t_{r,1}<\cdots<t_{r,b_r}<E_r,
\qquad t_{r,j}\equiv r\pmod m.
\tag{8}
\]

对 \(w\in A_a\)，任何分解都不含 \(a\)，因此最小 \(m\) 指数为

\[
j(w)=\min\{v\ge0:w-vm\in T\}.
\]

也就是说，默认次序选择不超过 \(w\) 的**最后一个**同列 \(T\) 到达点。若它是 \(t\)，则完整默认分解恰为

\[
\boxed{\left(\frac{w-t}{m},\rho(t)\right).}
\tag{9}
\]

这一步只使用有限区间内的 \(T\) 元素，无须给 \(T\) 定义 conductor 或通常的有限 Apéry 集。

## 下闭根集与柱高

令

\[
\Gamma=\{\rho(t):t\in T\cap A_a\}.
\]

这是有限下闭集。事实上，canonical 分解的每个坐标前驱仍是 \(T\) 内的 canonical 分解；而 \(A_a\) 元素的任意半群因子仍在 \(A_a\)。

对根 \(x=\rho(t)\in\Gamma\)，定义

\[
\ell(x)=\min\{h\ge1:t+hm\in T\ \text{或}\ t+hm-a\in S\}.
\tag{10}
\]

由式 (7) 的同一论证，最小值存在，且 \(1\le\ell(x)\le a/d_0\)。前一个条件是下一次 \(T\) 到达，后一个条件是离开真实 \(A_a\)；两者谁先出现，谁终止当前柱。式 (9) 给出整个默认下闭截面：

\[
\boxed{
B_a^{\rm asc}
=\{(j,x):x\in\Gamma,\ 0\le j<\ell(x)\},
\qquad \sum_{x\in\Gamma}\ell(x)=a.
}
\tag{11}
\]

柱高还满足

\[
x'\le x\ \Longrightarrow\ \ell(x')\ge\ell(x).
\tag{12}
\]

若 \(h=\ell(x')\) 由式 (10) 的任一条件见证，将 \(\lambda\cdot(x-x')\in T\) 加到该见证上，就得到 \(x\) 的同类见证。因此 \(\ell(x)\le h\)。

这一结构包括完整的分解约束。具体说，令

\[
\begin{aligned}
I_T&=\{x\in\mathbb N^k:\exists y<_{\rm lex}x,
\ \lambda\cdot y=\lambda\cdot x\},\\
J_a&=\{x\in\mathbb N^k:\lambda\cdot x-a\in S\}.
\end{aligned}
\]

二者均对添加非负坐标封闭，分别记录 \(T\) 的等权分解关系和实际模数的退出条件。根集精确等于

\[
\Gamma=\mathbb N^k\setminus(I_T\cup J_a).
\tag{13}
\]

所以只知道 \(T\) 的剩余类标签或几个局部改写，不足以确定默认柱。还必须保留 \(I_T\)、\(J_a\) 与式 (10) 的全部到达信息。

## 直接收费公式

对 \(L\ge0\)，定义有限算术列上的收费数及最小轴收费为

\[
\begin{aligned}
A_\lambda(t,L)&=\sum_{v=0}^{L-1}\chi_\lambda(t+vm),\\
J_m(t,L)&=\sum_{v=0}^{L-1}v\chi_m(t+vm).
\end{aligned}
\tag{14}
\]

空和等于零。它们只依赖 \(m,a,c,t,L,\lambda\)，不依赖待选分解。特别地，

\[
A_\lambda(t,L)
=\sum_{v=0}^{L-1}
\left(
\left\lfloor\frac{t+vm-c}{a}\right\rfloor
-\left\lfloor\frac{t+vm-c-\lambda}{a}\right\rfloor
\right).
\tag{15}
\]

令 \(f_v=\lfloor(t+vm-c)/a\rfloor\)。因为 \(\lambda=m\) 时式 (15) 的单项是 \(f_v-f_{v-1}\)，对于 \(L\ge1\) 还有

\[
A_m(t,L)=f_{L-1}-f_{-1},
\qquad
J_m(t,L)=(L-1)f_{L-1}-\sum_{v=0}^{L-2}f_v.
\tag{16}
\]

对式 (11) 逐柱收费，得到

\[
\boxed{
U_{\rm asc}
=\sum_{x\in\Gamma}
\left(
J_m(\lambda\cdot x,\ell(x))
+\sum_i x_i A_{\lambda_i}(\lambda\cdot x,\ell(x))
\right).
}
\tag{17}
\]

结合

\[
g=\sum_{r=0}^{m-1}\frac{\alpha_r-r}{m},
\tag{18}
\]

式 (17) 是一般默认缺额的有限精确公式。它不把每个实际 Apéry 值的分解独立最优化，而是利用完整根集及其非增柱高恢复同一套 canonical 截面。

## 完整重置的损失预算

为了分离“列起点已经拥有的余量”与“默认重置造成的改变”，定义一个确实来自正权单项式序的辅助截面。给 \(m\) 坐标辅助权重 \(1\)，给其余坐标辅助权重 \(\lambda_i\)，相同辅助权重再按固定升序 lex 比较。对固定实际权重 \(w=jm+\lambda\cdot x\)，辅助成本是

\[
j+\lambda\cdot x=w-(m-1)j.
\]

因此辅助次序先最大化 \(m\) 指数，永远选择当前列的第一个到达点 \(\alpha_r\)；在 \(T\) 内仍使用相同的 \(\rho\)。记其收费为 \(U_{\rm first}\)。它可以只通过最小模数 Apéry 代表计算：

\[
U_{\rm first}
=\sum_{r:L_r>0}
\left(J_m(\alpha_r,L_r)
+\sum_i\rho_i(\alpha_r)A_{\lambda_i}(\alpha_r,L_r)\right).
\tag{19}
\]

这套辅助次序不等于默认次序，下面也不假定它满足 \(U_{\rm first}\ge g\)。

对每次相邻到达 \(t'=t_{r,j-1}\to t=t_{r,j}\)，其中 \(j\ge1\)，记

\[
h=\frac{t-t'}m>0,
\qquad \delta=\rho(t)-\rho(t'),
\qquad Q=\frac{E_r-t}{m}>0.
\]

等权关系为 \(hm+\lambda\cdot\rho(t')=\lambda\cdot\rho(t)\)，所以 \(\lambda\cdot\delta=hm\)。定义这一重置的完整后缀贡献

\[
\mathcal E(t',t)
=\sum_i\delta_i A_{\lambda_i}(t,Q)-hA_m(t,Q).
\tag{20}
\]

这里后缀包含 \(t,t+m,\ldots,E_r-m\)，包括下一次重置以后的点，不能只截取当前根的柱。准确公式是

\[
\boxed{
U_{\rm asc}-g
=U_{\rm first}-g
+\sum_{r:L_r>0}\sum_{j=1}^{b_r}
\mathcal E(t_{r,j-1},t_{r,j}).
}
\tag{21}
\]

证明如下。若 \(w\) 的最后到达点是 \(t_{r,j}\)，它的默认分解与起点分解之差是

\[
\left(-\frac{t_{r,j}-\alpha_r}{m},
\rho(t_{r,j})-\rho(\alpha_r)\right).
\]

这等于前 \(j\) 次到达差向量之和。逐点与 \((\chi_m(w),\chi_{\lambda_1}(w),\ldots)\) 配对，再交换有限求和顺序，每一次差向量恰作用于它开始之后的整个后缀，于是得到式 (21)。这里是在两套最终正规形之间求差：中间选择不必下闭，也不必来自单项式序，不能把各后缀项自动视为独立合法交换。

可以进一步得到只使用每次重置的正负长度与极端权重的充分条件。写

\[
P=\sum_i(\delta_i)_+,
\qquad N=\sum_i(-\delta_i)_+,
\qquad p=\min_{\delta_i>0}\lambda_i.
\]

由于 \(\lambda\cdot\delta=hm>0\)，总有 \(P>0\)，所以 \(p\) 存在。若 \(N>0\)，再令 \(q=\max_{\delta_i<0}\lambda_i\)。定义

\[
C(t',t)=P A_p(t,Q)-N A_q(t,Q)-hA_m(t,Q),
\tag{22}
\]

其中 \(N=0\) 时直接删去中间项，无须定义 \(q\)。因为 \(A_\lambda(t,Q)\) 随 \(\lambda\) 非减，式 (20) 逐项给出 \(\mathcal E(t',t)\ge C(t',t)\)。所以

\[
U_{\rm asc}-g
\ge U_{\rm first}-g+\sum C(t',t)
\ge U_{\rm first}-g-\mathcal B,
\qquad
\mathcal B=\sum(-C(t',t))_+.
\tag{23}
\]

特别地，以下是一个可直接检验的充分条件：

\[
\boxed{U_{\rm first}-g\ge\mathcal B
\quad\Longrightarrow\quad U_{\rm asc}\ge g.}
\tag{24}
\]

式 (21) 精确记录 conductor 切口和完整分解关系造成的缺额；式 (24) 允许真实重置具有负贡献，只要求起点余量足以支付总损失。它仍需要有限根数据，尚未得到对所有半群控制 \(\mathcal B\) 的一般上界。

## 完整交换单调性的真实反例

取

\[
S=\langle4,6,7\rangle,
\qquad m=4,\quad a=7,\quad c=10,\quad g=5,\quad M=16.
\tag{25}
\]

三个显示的生成元都 primitive。\(10,11,12,13\in S\) 且 \(9\notin S\)，故 conductor 确为 \(10\)；缺口是 \(1,2,3,5,9\)。实际 Apéry 集为

\[
A_7=\{0,4,6,8,10,12,16\}.
\]

这些元素模 \(7\) 两两不同，减去 \(7\) 后均不在 \(S\)，因此已是完整的真实 Apéry 集。

此时 \(T=6\mathbb N\)。最小模数数据是

\[
(\alpha_0,\alpha_1,\alpha_2,\alpha_3)=(0,13,6,7),
\quad(E_0,E_1,E_2,E_3)=(20,13,14,7),
\quad(L_0,L_1,L_2,L_3)=(5,0,2,0).
\]

第零列的到达点是 \(0,12\)，第二列只有 \(6\)。用 \((x,y)\) 表示 \(4x+6y\)，辅助截面和默认截面分别是

\[
\begin{aligned}
B^{\rm first}
&=\{(x,0):0\le x\le4\}
\cup\{(x,1):0\le x\le1\},\\
B^{\rm asc}
&=\{(x,0):0\le x\le2\}
\cup\{(x,y):0\le x\le1,\ 1\le y\le2\}.
\end{aligned}
\tag{26}
\]

默认根 \(y=0,1,2\) 的柱高是 \(3,2,2\)，满足式 (12)。两套截面都来自合法单项式序，并且都下闭。

唯一完整交换是 \(3\cdot4\to2\cdot6\)，共同上下文只有 \(0,4\)：

\[
12:(3,0)\longmapsto(0,2),
\qquad 16:(4,0)\longmapsto(1,2).
\]

它同时替换了旧截面中所有可以应用该关系的点，每个上下文只应用一次。两个新增点的所有坐标前驱都在新截面中。

| \(w\) | \([w-c]_7\) | 起点分解 | 默认分解 | 起点收费 | 默认收费 |
| --- | --- | --- | --- | --- | --- |
| \(0\) | \(4\) | \((0,0)\) | \((0,0)\) | \(0\) | \(0\) |
| \(4\) | \(1\) | \((1,0)\) | \((1,0)\) | \(1\) | \(1\) |
| \(6\) | \(3\) | \((0,1)\) | \((0,1)\) | \(1\) | \(1\) |
| \(8\) | \(5\) | \((2,0)\) | \((2,0)\) | \(0\) | \(0\) |
| \(10\) | \(0\) | \((1,1)\) | \((1,1)\) | \(2\) | \(2\) |
| \(12\) | \(2\) | \((3,0)\) | \((0,2)\) | \(3\) | \(2\) |
| \(16\) | \(6\) | \((4,0)\) | \((1,2)\) | \(0\) | \(0\) |

所以

\[
\boxed{U_{\rm first}=7,\qquad U_{\rm asc}=6,\qquad
U_{\rm asc}-U_{\rm first}=-1.}
\tag{27}
\]

权重 \(12\) 处两轴都收费，分解长度由三降至二；被强制一同改变的最高 Apéry 值 \(16=M\) 两轴都不收费，因而没有补偿。

用式 (20) 复算：唯一到达差为 \(\delta=2,h=3,Q=2\)，后缀是 \(12,16\)，而 \(A_4(12,2)=A_6(12,2)=1\)。因此 \(\mathcal E=C=2-3=-1\)，\(\mathcal B=1\)。起点余量 \(U_{\rm first}-g=2\) 仍能支付它，所以式 (24) 在这个交换单调性反例上给出正确的严格正余量 \(U_{\rm asc}-g\ge1\)。

这个反例只否定完整交换的单调性。它没有否定默认最大模数候选，也没有改变此前辅助次序反例与默认次序之间的量词区别。

## 固定核验

配套 [程序](ascending-defect-check.py) 仅使用三个事先固定的输入：\(\langle4,6,7\rangle\) 核验唯一负重置，\(\langle6,8,27\rangle\) 同时覆盖 \(\gcd(m,a)>1\) 与一列中的多次到达，\(\langle5,8\rangle\) 覆盖 \(T=\{0\}\)。程序先独立枚举有限权重下的全部分解，选取真正的默认升序及辅助次序分解，再检验有限列、全部到达点、完整后缀公式、柱高非增和预算界；没有参数扫描、次序搜索或推广样本结论。

| 半群 | \(g\) | \(U_{\rm first}\) | \(U_{\rm asc}\) | \(\sum\mathcal E\) | \(\mathcal B\) | 默认余量 |
| --- | --- | --- | --- | --- | --- | --- |
| \(\langle4,6,7\rangle\) | \(5\) | \(7\) | \(6\) | \(-1\) | \(1\) | \(1\) |
| \(\langle6,8,27\rangle\) | \(19\) | \(26\) | \(26\) | \(0\) | \(2\) | \(7\) |
| \(\langle5,8\rangle\) | \(14\) | \(14\) | \(14\) | \(0\) | \(0\) | \(0\) |

第二例的每个非空列都有三次到达；重置贡献可以在全局相消，所以精确总变化为零，而舍弃正贡献后的损失预算仍为二。三个输入都满足式 (24)，但这一数值记录没有证明更大的参数族。

唯一一次数学核验运行使用 \(0.000536\) CPU 秒，全部断言通过；精确记录与源码摘要见 [verification JSON](ascending-defect-verification.json)。程序设定整次执行的 CPU 硬限为十秒，并在禁用断言时立即退出。纸面子审没有运行数学程序。

从仓库根目录可用以下命令重现；本批实际运行另将 `UV_CACHE_DIR` 指向 `/private/tmp/wilf-uv-cache`，并添加 `--offline`。

```bash
uv run --no-project python research/wilf-conjecture/work/ascending-defect-check.py
```
