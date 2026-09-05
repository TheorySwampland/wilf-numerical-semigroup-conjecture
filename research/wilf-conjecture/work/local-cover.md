# 局部生成元覆盖预算

本批完整重读 [ENTRY.md](../ENTRY.md)、[极大缺口覆盖路线](gap-cover.md) 与 [终点整数层数](terminal-carry.md)，未检索研究文献。下面的局部预算从生成元交理想及加法封闭推出，不使用 canonical Apéry 分解形状或其纤维重数。

## 状态

本批建立了一个可反向递归的覆盖重数上下界，并证明如何用其逐缺口补足全局覆盖树。它在固定样本

\[
S=\langle89,169,170,179\rangle
\]

上把旧树证书的 \(-17\) 提高到 \(172\)，恢复了已存的树与全局重数配对组合的失败实例。该半群真实 \(W=515\)。这确实扩大了现有组合证书的适用范围，但没有证明新证书在所有半群上非负。

只记录局部分支是否相交仍有严格信息损失；下文给出真实半群中的局部失败实例。加入交理想的未来缺口计数后，损失显著缩小，但一般的正性预算仍未闭合。

## 缺口分支

设 \(S\ne\mathbb N\)，令 \(P\) 为最小生成元集、\(G=\mathbb N\setminus S\)、\(F=c-1\)、\(n=|L|\)、\(\operatorname{PF}=\operatorname{PF}(S)\)、\(t=|\operatorname{PF}|\)。对缺口 \(x\)，定义

\[
C(x)=\{f\in\operatorname{PF}:f-x\in S\},\qquad d(x)=|C(x)|,
\qquad P_x=\{p\in P:x+p\in G\}.
\]

由加法封闭，\(C(x+p)\subseteq C(x)\) 对所有 \(p\in P_x\) 成立。更强地，若 \(x\notin\operatorname{PF}\)，则

\[
\boxed{C(x)=\bigcup_{p\in P_x}C(x+p).} \tag{1}
\]

证明逆向包含只需取 \(f\in C(x)\)：\(f-x\) 是正半群元素，任选其分解中的一个生成元 \(p\)，则 \(f-x-p\in S\)。元素 \(x+p\) 必为缺口，否则 \(f\in S\)；故 \(p\in P_x\) 且 \(f\in C(x+p)\)。若 \(x\in\operatorname{PF}\)，则 \(P_x=\varnothing\)、\(C(x)=\{x\}\)。

式 (1) 在不超过 \(e\) 个生成元分支上成立，提供了自大缺口向小缺口递推的方向。

## 交理想的精确判据

令 \(a_r\) 为剩余类 \(r\pmod m\) 的最小半群元素。对非空 \(Q\subseteq P\)，定义

\[
v_r(Q)=\max_{p\in Q}\bigl(p+a_{[r-p]_m}\bigr).
\]

最大值中的所有项都同余于 \(r\)，所以生成元主理想的交恰为

\[
\boxed{
\bigcap_{p\in Q}(p+S)
=\bigcup_{r=0}^{m-1}\bigl(v_r(Q)+m\mathbb N\bigr).
} \tag{2}
\]

对 \(Q\subseteq P_x\)，共同覆盖非空当且仅当

\[
\boxed{
\bigcap_{p\in Q}C(x+p)\ne\varnothing
\quad\Longleftrightarrow\quad
\exists r:\ x+v_r(Q)\in G.
} \tag{3}
\]

**证明。** 若 \(f\) 共同覆盖所有分支，写 \(f-x=v_r(Q)+km\)。若 \(x+v_r(Q)\in S\)，便会推出 \(f\in S\)，矛盾。反之，从共同缺口 \(y=x+v_r(Q)\) 沿半群偏序扩展到某个极大缺口 \(f\)，则

\[
f-(x+p)=(f-y)+(v_r(Q)-p)\in S
\]

对每个 \(p\in Q\) 成立。证毕。

两生成元情形还有廉价但较弱的阈值。令

\[
\lambda(p,q)=\min_r v_r(\{p,q\}).
\]

对不同的 primitive \(p<q\)，

\[
q+m\le\lambda(p,q)\le p+q. \tag{4}
\]

上界来自 \(p+q\) 同时属于两个理想。下界来自 \(\lambda-q\in S\)：它不可能为零，否则 \(q-p\in S\)，与 \(q\) primitive 矛盾。因此 \(\lambda-q\ge m\)。特别地，\(\lambda(p,q)>F-x\) 保证两个子分支不相交。这种阈值会把某些实际上不相交的分支仍视为可能相交，式 (3) 则无此损失。

## 局部权预算

记 \(\mathcal H_x\) 为所有共同覆盖非空的非空 \(Q\subseteq P_x\)，可由式 (3) 确定。若非负权 \(\alpha_p\) 满足

\[
\sum_{p\in Q}\alpha_p\le1
\qquad(Q\in\mathcal H_x),
\]

则逐个极大缺口计数给出

\[
\boxed{d(x)\ge\sum_{p\in P_x}\alpha_p d(x+p).} \tag{5}
\]

具体地，每个 \(f\in C(x)\) 出现的分支集 \(Q_f\) 非空且属于 \(\mathcal H_x\)，它在右端的总权重至多为 1。这个线性规划的变量数不超过 \(e\)，但本批没有调用数值 LP。

无需 LP 的一族权重已经给出严格下界。对非空 \(B\subseteq P_x\)，令

\[
K_x(B)=\max\{|Q|:Q\subseteq B,\ Q\in\mathcal H_x\}.
\]

给 \(B\) 中每个分支权重 \(1/K_x(B)\)，其余权重置零，得到

\[
d(x)\ge
\left\lceil\frac{\sum_{p\in B}\ell(x+p)}{K_x(B)}\right\rceil
\tag{6}
\]

只要未来缺口已有下界 \(\ell(y)\le d(y)\)。向上取整安全，因为左端是整数。两两不交的 \(B\) 有 \(K_x(B)=1\)，所以式 (6) 同时包含独立分支求和；singleton 包含沿单分支传播。

### 相交与交的大小不可混同

在 \(S=\langle89,169,170,179\rangle\) 中，\(x=1100\) 只有两个缺口子分支，分别为

\[
\begin{aligned}
C(1269)&=\{1438,1439\},\\
C(1270)&=\{1439,1440\}.
\end{aligned}
\]

因此 \(d(1100)=3\)，但即使两个子重数都精确给成 2，式 (5) 的完整局部 LP 也只能给 2：非空共同交强制 \(\alpha_{169}+\alpha_{170}\le1\)。这不是仅因选用式 (6) 的等权松弛造成的误差。还必须区分一个点的交和两个点的交。

## 用未来缺口限制交的大小

对一对子分支 \(p,q\in P_x\)，取

\[
Y_x(p,q)=\{x+v_r(\{p,q\}):x+v_r(\{p,q\})\in G\}.
\]

若 \(y,z\in Y_x(p,q)\) 且 \(y-z\in S\setminus\{0\}\)，删除较大的 \(y\)；记剩下的半群偏序极小元集为 \(Y_x^{\min}(p,q)\)。因为 \(C(y)\subseteq C(z)\)，删除保留了如下精确并集：

\[
\boxed{
C(x+p)\cap C(x+q)
=\bigcup_{y\in Y_x^{\min}(p,q)}C(y).
} \tag{7}
\]

证明与式 (3) 相同，但不丢弃各个共同终点。式 (4) 保证每个这样的 \(y\) 都严格大于 \(x+p\) 和 \(x+q\)，因此反向递归可以使用已经得到的未来计数。

假设已有 \(\ell(y)\le d(y)\le u(y)\)。定义局部交的下上界

\[
\begin{aligned}
L_x(p,q)&=\max_{y\in Y_x^{\min}(p,q)}\ell(y),\\
U_x(p,q)&=\min\left\{
\sum_{y\in Y_x^{\min}(p,q)}u(y),\ u(x+p),\ u(x+q)
\right\}.
\end{aligned}
\tag{8}
\]

空集时最大值及空和均约定为 0。由式 (7)，

\[
L_x(p,q)\le|C(x+p)\cap C(x+q)|\le U_x(p,q).
\]

对每个非空 \(B\subseteq P_x\)，二阶 Bonferroni 给出另一个严格的局部下界：

\[
d(x)\ge
\sum_{p\in B}\ell(x+p)-
\sum_{\{p,q\}\subseteq B}U_x(p,q).
\tag{9}
\]

另一方面，在 \(P_x\) 上任选树 \(T_x\)。逐共同终点计数可得并集上界

\[
d(x)\le
\sum_{p\in P_x}u(x+p)-
\sum_{\{p,q\}\in E(T_x)}L_x(p,q).
\tag{10}
\]

这里容斥方向与式 (9) 不同：树在一个覆盖支持上的诱导边数至多为顶点数减一，故从单集总数扣掉树边交仍是并集的上界。选择以 \(L_x\) 为边权的最大权树可收紧式 (10)。

由此定义完整双向递归：

* 在 \(x\in\operatorname{PF}\) 处令 \(\ell(x)=u(x)=1\)。
* 在其余缺口处，令 \(\ell(x)\) 为 1、所有式 (6) 的右端以及所有式 (9) 的右端的最大值。
* 令 \(u(x)\) 为式 (10) 的最优树右端与 \(|\operatorname{PF}\cap[x,F]|\) 的较小值。

所有依赖均指向更大的缺口，故从大到小的归纳证明

\[
\boxed{1\le\ell(x)\le d(x)\le u(x).} \tag{11}
\]

这套递归可以舍弃一部分候选 \(B\)、使用任何局部树或放宽交上界，而仍保持有效；只是数值下界会变弱。

## 全局树的逐缺口补偿

沿用 [覆盖路线](gap-cover.md) 的

\[
R_{\rm gap}=\sum_{f\in\operatorname{PF}}(n-|I_f|),
\qquad W=(e-1-t)n+R_{\rm gap}+O.
\]

先从式 (11) 得到 \(O\ge\sum_{x\in G}(\ell(x)-1)\)。更有效的组合方式是对一棵全局 PF 树 \(T\) 定义

\[
k_T(x)=|E(T[C(x)])|,
\qquad B_T=\sum_{x\in G}k_T(x).
\]

两项 \(k_T(x)\) 与 \(\ell(x)-1\) 都至多为 \(d(x)-1\)，所以

\[
\boxed{
O\ge B_T+
\sum_{x\in G}\max\{0,\ell(x)-1-k_T(x)\}.
} \tag{12}
\]

将式 (12) 代入精确 \(W\) 公式，得到新的严格充分条件。它不是把两个全局下界简单相加，而是仅在具体缺口处补足树没有计入、而局部递归已经保证的部分。局部交树 \(T_x\) 与全局 PF 树 \(T\) 的顶点集不同，不能混用。

本批先最大化旧的 \(B_T\) 再计算补偿；这保证证书有效，但未必最大化式 (12) 的整个右端。

## 固定核验

完整脚本为 [local-cover-check.py](local-cover-check.py)，输出为 [local-cover-verification.json](local-cover-verification.json)。脚本复用已有整数半群构造器，从生成元产生实际半群；局部递归通过式 (2) 的交理想判据运行，再用显式 PF 覆盖独立核对式 (1)、(3)、(7)、所有下上界及式 (12)。同一个文件还保存仅用式 (4) 的独立分支阈值版本，以及仅用式 (6) 的版本，便于定位每个加强的贡献。

这批只检查已有四个固定样本，没有随机搜索：

\[
\begin{aligned}
S_{14}&=\langle14,22,23,57,61,62,63\rangle,\\
S_{73}&=\langle73,74,177,322,948\rangle,\\
S_{83}&=\langle83,161,558,559,580,817,823\rangle,\\
S_{89}&=\langle89,169,170,179\rangle.
\end{aligned}
\]

| \(m\) | 真实 \(W\) | 仅非空交的等权递归 | 双向局部递归 | 旧全局树 | 树的局部补偿 | 最终下界 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 14 | 35 | 28 | 35 | 18 | 17 | 35 |
| 73 | 1292 | 127 | 1200 | 1163 | 111 | 1274 |
| 83 | 4265 | 3064 | 4135 | 3810 | 450 | 4260 |
| 89 | 515 | −3672 | −245 | −17 | 189 | 172 |

四例共核对 73,363 个局部分支交是否非空的判据；所有检查通过。最后一例的计算是

\[
(4-1-16)\cdot489+872+5468+189=172>0.
\]

输出 JSON 保存所用全局树、各个非零补偿的缺口、\(\ell(x)\)、树在该覆盖支持中的边数及补偿额，另有源文件 SHA-256。运行预算由脚本限制在单进程至多 15 秒；最近一次完整运行约 0.4 秒。从仓库根目录复现：

```sh
UV_CACHE_DIR=/private/tmp/wilf-counting-uv-cache uv run --no-project python research/wilf-conjecture/work/local-cover-check.py --seconds 15
```

局部分支与权预算由子任务 `layer_bound` 独立推导；双向交计数、Bonferroni 方向、局部树上界、未来依赖及全局补偿式又经该子任务只读复核，未发现错误。有限核验的四例边界不应外推为一般结论。

## 尚未闭合的预算

式 (11) 和式 (12) 给出了实际新增的下界，而没有迫使其对所有半群支付 \((t-e+1)n-R_{\rm gap}\)。当前仍缺少从生成元或加法关系出发、统一控制局部递归累计损失的论证。

式 (7) 已说明值得进一步研究的损失来源：一个共同理想可能有多个互不支配的最小缺口，式 (8) 只用最大下界和求和上界来处理它们；高阶共同覆盖也未进入双向交计数。本批不把精确展开所有覆盖直至重新得到 \(d(x)\) 视为一般证明。后续若加强这一步，需要给出结构性预算或一个明确的新证书，而不是单纯重算 \(W\)。

目前没有一般证明，也没有 Wilf 反例。
