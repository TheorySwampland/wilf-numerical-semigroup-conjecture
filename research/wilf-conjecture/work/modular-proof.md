# 模端点候选的等价式、反例复核与成立子类

## 状态

一般模端点不等式已被否定。本文保留其精确等价式，独立复核 [`modular-adversary.json`](modular-adversary.json) 中的 83 点反例，并证明二维情形、坐标轴并及完整子群柱体扩张成立。这些结论不构成一般 Wilf 猜想的证明，也没有产生 Wilf 反例。

本文的推导来自本轮独立组合研究，没有查阅联网研究文献。二维证明由几何子任务提出，另一个审查子任务独立逐步复核；主任务及反例分支的理论子任务再次检查了分类、格指数和端点和置换三个环节。坐标轴并证明由反例分支的两个子任务独立得到，再由本文负责分支复核。矩形与柱体证明由两个分支独立得到并交叉核对。

## 定义

设 \(B\subseteq\mathbb N^d\) 是非空有限下闭集，\(m=|B|\)，且

\[
\phi(x)=u\cdot x\pmod m
\]

在 \(B\) 上双射。下文选取 \(0\leq u_i<m\)，记 \([a]_m\in\{0,\ldots,m-1\}\) 为最小非负剩余。\(T_i(x)\) 表示保持其他坐标不变的第 \(i\) 条纤维的最大点。定义

\[
C_m=\frac{m(m-1)}2,
\qquad
P_i(B,r)=\sum_{x\in B}[r-\phi(T_i(x))]_m,
\qquad
P(B,r)=\sum_{i=1}^dP_i(B,r).
\]

被否定的一般候选是

\[
P(B,r)\geq(d-1)C_m
\qquad\text{对每个 }r\in\mathbb Z/m\mathbb Z.
\tag{R}
\]

以下 \(d\geq1\)。当 \(m=1\) 时所有相关量为零。

## 离散散度与圆周覆盖

对 \(y\in B\) 令

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1).
\]

每个方向的一条长度为 \(y_i+1\) 的纤维把其所有点映到顶点 \(y\)，因此

\[
P(B,r)=\sum_{y\in B}b(y)f_r(y),
\qquad
f_r(y)=[r-u\cdot y]_m,
\qquad
\sum_{y\in B}b(y)=dm.
\]

沿长度为 \(L\) 的纤维有恒等式

\[
L f(L-1)=\sum_{k=0}^{L-1}f(k)
+\sum_{k=0}^{L-2}(k+1)\bigl(f(k+1)-f(k)\bigr).
\]

逐纤维求和，利用 \(\sum_B f_r=C_m\)，得到

\[
P(B,r)=dC_m+
\sum_i\sum_{x:x+e_i\in B}(x_i+1)
\bigl(f_r(x+e_i)-f_r(x)\bigr).
\tag{1}
\]

由于 \(0\leq u_i<m\)，

\[
f_r(x+e_i)-f_r(x)
=-u_i+m\,\mathbf 1_{f_r(x)<u_i}.
\]

令

\[
A=\sum_{x\in B}\left\lfloor\frac{u\cdot x}{m}\right\rfloor,
\qquad
Q_r=\sum_i\sum_{\substack{x:x+e_i\in B\\ f_r(x)<u_i}}(x_i+1).
\]

每条内部边 \(x\to x+e_i\) 的权为 \(x_i+1\)，并覆盖圆周上的 \(u_i\) 个剩余位置 \(\phi(x),\phi(x)+1,\ldots,\phi(x)+u_i-1\)。\(Q_r\) 就是位置 \(r\) 的总覆盖权。

另一方面，逐纤维计算给出

\[
\sum_i u_i\sum_{x:x+e_i\in B}(x_i+1)
=\sum_{x\in B}u\cdot x
=mA+C_m.
\]

代入式 (1)，得到精确恒等式

\[
\boxed{P(B,r)-(d-1)C_m=m(Q_r-A).}
\tag{2}
\]

因此 (R) 等价于要求每个圆周位置至少被覆盖 \(A\) 次。反例说明仅凭下闭、格基本域和模线性双射，不能从这些内部边中保证取得 \(A\) 个完整圆周覆盖。

另有多项式表述。令

\[
R_m(z)=1+z+\cdots+z^{m-1},
\qquad
F_B(z)=\sum_{x\in B}z^{u\cdot x}.
\]

剩余双射给出

\[
F_B(z)=R_m(z)+(z^m-1)H(z),
\qquad H(z)\in\mathbb N[z],\qquad H(1)=A.
\]

其中每个单项式 \(z^{qm+s}\) 对 \(H\) 贡献 \(z^s(1+z^m+\cdots+z^{(q-1)m})\)。定义

\[
E(z)=\sum_i\sum_{x:x+e_i\in B}(x_i+1)z^{u\cdot x}
(1+z+\cdots+z^{u_i-1}),
\]

约定 \(u_i=0\) 时对应几何和为零。\(E(z)\) 模 \(z^m-1\) 的第 \(r\) 个系数正是 \(Q_r\)；故原候选也等价于这些系数全部不小于 \(H(1)\)。

## 反例的独立核验

读取 [`modular-adversary.json`](modular-adversary.json) 中保存的完整点集，并另行实现逐点下闭检查、剩余检查、逐纤维顶点枚举与圆周覆盖计算，得到

\[
m=83,\qquad d=6,\qquad
u=(60,82,76,78,70,61),\qquad r=22.
\]

\(B\) 恰有 83 个不同点；每个正坐标减一后仍在 \(B\)；\(\{u\cdot x\bmod83:x\in B\}=\{0,\ldots,82\}\)。各方向的独立核验数值如下。

| 方向 \(i\) | \(P_i(B,22)\) | 对 \(Q_{22}\) 的贡献 |
| --- | ---: | ---: |
| 1 | 2395 | 24 |
| 2 | 3428 | 25 |
| 3 | 3438 | 5 |
| 4 | 2177 | 176 |
| 5 | 3481 | 6 |
| 6 | 2013 | 20 |
| 合计 | 16932 | 256 |

又有

\[
(d-1)C_{83}=17015,
\qquad
A=257,
\qquad
P(B,22)-(d-1)C_{83}=-83=83(256-257).
\]

此例不能通过增加“由正权最短路得到”这一前提排除。其正权为

\[
a=(558,580,823,161,817,559)\equiv u\pmod{83}.
\]

使用独立 Dijkstra 实现计算 83 个剩余类的最小权后，核验了每个 \(x\in B\) 的 \(a\cdot x\) 都等于对应剩余的最短路距离。直接检查生成元的可分解性也确认

\[
S=\langle83,558,580,823,161,817,559\rangle
\]

的七个生成元均为最小生成元。故该点集确可用作这个数值半群的 Apéry 最小权代表下闭集。

不过反例取的 \(r=22\) 不是实际最大 Apéry 权所指定的位置。独立核验得到

\[
M=\max_{x\in B}a\cdot x=2320,
\qquad [M]_{83}=79,
\qquad P(B,79)=22659.
\]

因此实际位置的模端点余量为 \(22659-17015=5644\)。真实端点亏损

\[
D=\sum_i\sum_{x\in B}\bigl(M-a\cdot T_i(x)\bigr)=371010
\]

也远大于阈值。半群不变量为

\[
c=2238,\qquad g=1309,\qquad |L|=929,\qquad e|L|-c=4265.
\]

这只能否定“任意 \(r\)”的强化命题。它没有否定仅在 \(r=[M]_m\) 处的命题，也没有否定允许真实亏损中的整倍 \(m\) 商项参与补偿的命题。

## 二维定理

**定理。** 对 \(d=2\)，满足本文前提的每个 \(B\) 和每个 \(r\) 都满足 (R)。更精确地，令

\[
a_x=[r-\phi(T_1(x))]_m,
\qquad b_x=[r-\phi(T_2(x))]_m,
\]

则

\[
P(B,r)=C_m+m\,\bigl|\{x\in B:a_x+b_x\geq m\}\bigr|.
\tag{3}
\]

### 下闭基本域的形状

令 \(\Lambda=\ker(\phi:\mathbb Z^2\to\mathbb Z/m\mathbb Z)\)。因为 \(B\) 在剩余类上双射，\([\mathbb Z^2:\Lambda]=m\)，且 \(B\) 是 \(\Lambda\) 的横截面。

若 \(p\notin B\) 是坐标序下的极小禁点，\(q\in B\) 是与 \(p\) 同余的唯一代表，则 \(p\) 与 \(q\) 的支撑不相交。否则对某个共同正坐标 \(i\)，极小性与下闭性分别给出 \(p-e_i,q-e_i\in B\)，这两个点同余却不同，矛盾。

因此任何两坐标均正的极小禁点属于 \(\Lambda\)。这样的极小禁点至多有一个：若有 \((a,b),(a',b')\) 且 \(a<a'\)、\(b>b'\)，则

\[
(a'-a,0)\equiv(0,b-b')\pmod\Lambda,
\]

而两点均为 \(B\) 中的不同轴点，违背双射。

所以 \(B\) 要么是矩形，要么是一个 L 形。L 形写作

\[
B=([0,l)\times[0,h))\setminus([u,l)\times[v,h)),
\qquad 0<u<l,\quad 0<v<h,
\]

其中区间都取整数点。令 \(w=l-u>0\)、\(y=h-v>0\)，则 \(m=lh-wy\)，且 \((u,v)\in\Lambda\)。

轴禁点 \((l,0)\)、\((0,h)\) 的代表分别为 \((0,s)\)、\((t,0)\)，其中 \(0\leq s<h\)、\(0\leq t<l\)。若 \(s<y\)，则由 \((l,-s),(u,v)\in\Lambda\) 得 \((w,0)\equiv(0,s+v)\)，两点仍在 \(B\)，矛盾。因此 \(s\geq y\)，同理 \(t\geq w\)。

子格 \(\Lambda_0=\langle(l,-s),(-t,h)\rangle\subseteq\Lambda\) 的行列式满足

\[
0<lh-st\leq lh-wy=m.
\]

严格正性来自 \(s<h\)、\(t<l\)。又因 \([\mathbb Z^2:\Lambda_0]\) 是 \(m\) 的正整数倍，必有 \(lh-st=m\)，进而 \(s=y\)、\(t=w\)。于是

\[
\Lambda=\langle(l,-y),(-w,h)\rangle.
\tag{4}
\]

### 两个纤维顶点之和仍遍历剩余类

令 \(F(x)=T_1(x)+T_2(x)\)。矩形情形中，\(F(x)=x+(l-1,h-1)\)，所以 \(\phi\circ F\) 显然双射。

对 L 形令 \(c=(l-1,h-1)\)，把 \(B\) 分成

\[
A=[0,u)\times[0,v),\qquad
R=[u,l)\times[0,v),\qquad
U=[0,u)\times[v,h).
\]

直接代入纤维最大点得到

\[
F(x)-c=
\begin{cases}
x,&x\in A,\\
x-(0,y),&x\in R,\\
x-(w,0),&x\in U.
\end{cases}
\]

根据式 (4)，把第二块再减去 \((l,-y)\)，第三块再减去 \((-w,h)\)，得到同余的、互不相交的三个块

\[
A,\qquad [-w,0)\times[0,v),\qquad [0,u)\times[-y,0).
\]

它们的并恰为反射集 \((u-1,v-1)-B\)。反射和平移都保留剩余双射，故 \(\phi(F(x))\) 也恰好遍历所有剩余类。

现在逐点有

\[
a_x+b_x=[2r-\phi(F(x))]_m
+m\,\mathbf1_{a_x+b_x\geq m}.
\]

求和即为式 (3)，二维定理得证。

### 有限核验的用途

另行枚举所有 \(m\leq15\) 的二维下闭形状及全部模线性系数，共有 3661 个满足双射前提的实例。每个实例都通过矩形或 L 形分类、\(\phi\circ F\) 双射以及全部 \(r\) 的不等式检查。这是推导的有限交叉核验；一般二维结论的依据是上述证明。

在仓库根目录执行以下完整命令可复现该计数及全部检查；代码不写入研究数据文件。

```sh
UV_CACHE_DIR=/private/tmp/lacia-uv-cache uv run --no-project python - <<'PY'
def partitions(n, cap=None):
    if n == 0:
        yield ()
        return
    for a in range(min(n, cap or n), 0, -1):
        for p in partitions(n - a, a):
            yield (a,) + p

cases = 0
for m in range(1, 16):
    for rows in partitions(m):
        B = [(x, y) for y, width in enumerate(rows) for x in range(width)]
        heights = [sum(width > x for width in rows) for x in range(rows[0])]
        for a in range(m):
            for b in range(m):
                if len({(a*x + b*y) % m for x, y in B}) < m:
                    continue
                cases += 1
                assert len(set(rows)) <= 2
                F = [(a*(rows[y] - 1 + x) + b*(y + heights[x] - 1)) % m
                     for x, y in B]
                assert len(set(F)) == m, (m, rows, a, b, F)
                for r in range(m):
                    value = sum((r - a*(rows[y] - 1) - b*y) % m
                                + (r - a*x - b*(heights[x] - 1)) % m
                                for x, y in B)
                    assert value >= m*(m - 1)//2, (m, rows, a, b, r, value)
print({'max_size': 15, 'bijective_cases': cases,
       'all_F_bijective': True, 'all_inequalities': True})
PY
```

实际输出为

```text
{'max_size': 15, 'bijective_cases': 3661, 'all_F_bijective': True, 'all_inequalities': True}
```

## 坐标轴并

**定理。** 设

\[
B=\{0\}\cup\bigcup_{i=1}^d\{ke_i:1\leq k\leq a_i\},
\qquad a_i\geq1,
\qquad m=1+\sum_i a_i.
\]

若满足模线性双射，则对每个 \(r\) 满足 (R)。没有点的惰性轴可以先删除；恢复一个惰性轴会使两边同时增加 \(C_m\)。

取 \(0\leq r<m\)，记 \(h(x)=[r-\phi(x)]_m\)、\(z_i=h(a_ie_i)\)。逐纤维计算可得

\[
P(B,r)-(d-1)C_m
=\sum_i(a_i+1)z_i-(d-1)r.
\tag{7}
\]

对 \(1\leq k<a_i\) 定义反射误差

\[
\varepsilon_{ik}
=\frac{h(ke_i)+h((a_i-k)e_i)-r-z_i}{m}
\in\{-1,0,1\}.
\]

分子是 \(m\) 的倍数，因为 \(ke_i+(a_i-k)e_i=a_ie_i\)。若 \(\varepsilon_{ik}=1\)，则另一项至多为 \(m-1\)，从而 \(h(ke_i)>r\)。所有内点的 \(h\) 标签不同，因此

\[
E:=\sum_{i,k}\varepsilon_{ik}
\leq\#\{\text{内点 }x:h(x)>r\}
\leq m-1-r.
\]

每条轴反射求和后，再把末端项加入，得到

\[
2(C_m-r)
=(m-1-d)r+\sum_i(a_i+1)z_i+mE.
\]

所以式 (7) 的右端恰为

\[
m(m-1-r-E)\geq0,
\]

定理得证。

## 完整子群柱体

设

\[
B=B'\times\{0,\ldots,h-1\},
\qquad |B'|=n,\quad m=hn,
\]

且第 \(d\) 个系数 \(u_d\) 在 \(\mathbb Z/m\mathbb Z\) 中的阶恰为 \(h\)。于是 \(u_d\) 生成由 \(n\) 的倍数组成的子群，\(B'\) 在模 \(n\) 的商群中也是下闭双射横截面。后一断言来自：若两个 \(B'\) 点模 \(n\) 同余，则其模 \(m\) 差可以由某个第 \(d\) 坐标差抵消，违背 \(B\) 的双射。

对任意整数 \(a\)，完整子群求和为

\[
\sum_{k=0}^{h-1}[a-ku_d]_m
=h[a]_n+\frac{nh(h-1)}2.
\]

故对 \(j<d\)，记 \(r'=[r]_n\)，有

\[
P_j(B,r)=hP_j(B',r')+\frac{n^2h(h-1)}2.
\tag{5}
\]

第 \(d\) 方向满足

\[
P_d(B,r)
=h\sum_{x'\in B'}[r-u'\cdot x'-(h-1)u_d]_m
\geq h\frac{n(n-1)}2,
\tag{6}
\]

因为求和的 \(n\) 个模 \(m\) 剩余，其模 \(n\) 剩余恰为 \(0,\ldots,n-1\)。

若 \(B'\) 已满足维数 \(d-1\) 的 (R)，把式 (5)、(6) 相加便得

\[
P(B,r)
\geq\frac{(d-1)hn(n-1)}2
+\frac{(d-1)n^2h(h-1)}2
=(d-1)C_m.
\]

因此每个已证基类都可以沿完整子群柱体升维。特别地，能反复剥离这种柱体而降到二维或一维的下闭横截面满足 (R)。若 \(h=1\)，新增惰性坐标贡献恰为 \(C_m\)，同一公式仍然成立。

## 矩形推论

**推论。** 任意维数的矩形

\[
B=\prod_{i=1}^d\{0,\ldots,a_i-1\}
\]

只要满足模线性双射，就对每个 \(r\) 满足 (R)。

证明时可删除 \(a_i=1\) 的惰性维。若 \(m>1\)，令 \(\zeta=e^{2\pi i/m}\)。双射给出

\[
\prod_i\bigl(1+\zeta^{u_i}+\cdots+\zeta^{(a_i-1)u_i}\bigr)
=\sum_{s=0}^{m-1}\zeta^s=0.
\]

所以某个因子为零，\(u_i\) 的模 \(m\) 群阶整除 \(a_i\)。另一方面，轴上的 \(a_i\) 个点都在 \(B\) 且剩余不同，该群阶至少为 \(a_i\)。因此群阶恰为 \(a_i\)，该轴正是一个完整子群柱体。剥离后仍是商群上的矩形双射横截面，可以归纳。最终的一维情形只要求 \(P\geq0\)，显然成立。

## 嵌入维数至多三的 Wilf 推论

**推论。** 每个 \(e\leq3\) 的数值半群满足 Wilf 猜想。本段提供本地独立推导，不主张这一结论或证明具有新颖性。

若 \(e=1\)，余有限性强制 \(S=\mathbb N\)，于是 \(c=g=|L|=0\)。设 \(e\geq2\)，取除 \(m\) 外的最小生成元向量 \(a\)，令 \(d=e-1\)。按 [`apery-route.md`](apery-route.md) 中的下闭集构造，为每个 Apéry 元素选取字典序最小分解，得到 \(|B|=m\) 且模线性双射的下闭集；取 \(M=\max_B a\cdot x\)。该文的逐纤维恒等式给出

\[
D=\sum_i\sum_{x\in B}(M-a\cdot T_i(x)),
\qquad
e|L|-c=\frac{D-(d-1)C_m}{m}.
\]

每项真实亏损非负，因此

\[
D\geq P(B,[M]_m).
\]

当 \(e=2\) 时，\(d=1\)，\(B\) 只有一条纤维，其顶点权重恰为 \(M\)，故 \(D=0\)，从而 \(e|L|-c=0\)。当 \(e=3\) 时，\(d=2\)，本文二维定理在实际 \([M]_m\) 处给出 \(P(B,[M]_m)\geq C_m\)，从而 \(D\geq C_m\) 并推出 \(e|L|-c\geq0\)。

这使本研究中使用的 \(e\leq3\) 剪枝前提具有本地证明依据；它不验证其他依赖文献的剪枝前提。

## 对后续路线的约束

式 (2) 给出了失败的精确规模，而非模糊的平均不足：83 点实例恰缺一个圆周覆盖单位。一般证明不能再使用“\(Q_r\geq A\) 对每个 \(r\)”作为引理。

实际 Apéry 应用还有被任意位置候选舍弃的信息：\(r\) 来自最大真实权，且每个真实顶点亏损包括非负的整倍 \(m\) 商项。后续批次的 [exposed-target.md](exposed-target.md) 已证明：即使实际最大点唯一、最短路边界条件全部严格成立，残数下界仍会失败。因此剩余补偿必须允许整数商参与，见 [carry-bound.md](carry-bound.md)。二维的端点和置换机制以及完整子群柱体递推只覆盖明确陈述的子类；它们不自动推广到一般高维基本域。
