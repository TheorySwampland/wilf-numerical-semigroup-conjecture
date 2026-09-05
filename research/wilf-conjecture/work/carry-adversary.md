# 对整数层数补偿的定向审查

2026-09-06，本轮完整重读 `ENTRY.md`，未检索外部研究文献，未调用新的子任务。目标是区分一般候选 \(C\ge H\) 与更强的递推候选 \(L_B\ge H\)。结论是：本轮没有找到其中任何一个候选的反例；但获得了两个完整的结构性证明，说明现有截断形状及其 gluing 后代必然通过较弱的 \(C\) 证书。继续在这两个已覆盖结构中扩大搜索不能检验一般缺口。

记号沿用 [carry-bound.md](carry-bound.md)：\(m=|B|\)、\(d=e-1\)、\(b(y)\) 为纤维顶端重数，\(h(y)\) 为最大上方链长，\(C=\sum_yb(y)h(y)\)，\(Q=(d-1)m(m-1)/2\)，\(H(r)=(Q-R(r))/m\)。实际目标为 \(r=M\bmod m\)。已证明 \(K\ge L_B\ge C\)，而 \(W=K-H\)；因此任一补偿条件成立都足以推出 Wilf，但并未证明这些条件一般自动成立。

## 有针对性的计算

独立标准库脚本 [carry-adversary.py](carry-adversary.py) 调用已冻结的 Apéry 核验器，处理两个确定性集合；不使用随机采样。

* 截断集合为 \(\langle m,a,a+s\rangle\cup[c,\infty)\)，\(c=qm-o\)。优先检查已知出现实际正 \(H\) 的 \(m=14,17,20,23,26,29,32\)，再遍历其他 \(8\le m\le40\)；\(q\) 的顺序为 \(4,3,5,6,7\)，\(o\in\{0,1,\lfloor m/3\rfloor\}\)，\(m<a<2m\)，\(s\in\{1,2,3\}\)。若 \(c-1\) 已属于半群，则该输入不具有指定 conductor，直接跳过。保留前 5,000 个有效输入，未声称完成整个网格。
* gluing 集合包含 \(\langle5,7,9\rangle\) 和截断无限族的 \(t=4,5,10\) 三个成员，各用放大因子 \(2,3,5\) 及两个满足条件的附加生成元，共 24 个实例。

正式结果见 [carry-adversary-verification.json](carry-adversary-verification.json)。本轮用时约 1.84 秒；最长运行参数限定为 55 秒，实际先触及 5,000 个有效输入上限。截断输入中有 **78 个实际 \(H>0\)**，因此此次检验确实覆盖需要整数层数补偿的情形。没有发现 \(C<H\) 或 \(L_B<H\)。最小的正 \(H\) 情形几何余量仍是 \(m=14\) 实例的 \(C-H=27\)。

最大观察到的 \(H\) 为 3，来自

\[
S=\langle23,39,40\rangle\cup[138,\infty),
\quad C=128,\quad L_B=K=184,\quad W=181.
\]

最后检查的网格输入为 \((m,q,o,a,s)=(12,3,4,18,3)\)，完整遍历顺序与停止边界存于脚本及 JSON。统计是有效输入数，不声称半群全部互异。复现命令为：

```sh
UV_CACHE_DIR=/private/tmp/uv-apery-cache uv run --no-project python research/wilf-conjecture/work/carry-adversary.py --seconds 55 --max-cases 5000 --output research/wilf-conjecture/work/carry-adversary-verification.json
```

## 与标签无关的排序证书

将顶端重数降序排列为 \(b_0\ge b_1\ge\cdots\ge b_{m-1}\)。由于 \([r-\phi(y)]_m\) 在 \(y\in B\) 上恰遍历 \(0,\ldots,m-1\)，重排不等式立即给出

\[
R(r)\ge R_{\min}(B):=\sum_{j=0}^{m-1}j b_j.
\]

因此有完全已证的形状证书

\[
\boxed{R_{\min}(B)+mC\ge Q
\quad\Longrightarrow\quad C\ge H(r)\quad\text{对全部 }r.}
\tag{1}
\]

这里不需要权重的大小、实际最大点的位置，甚至不需要标签来自群同态；任意完整剩余类赋值都满足同一重排界。它是有效的搜索过滤器：若要否定一般 \(C\ge H\)，必须先找到违反左侧形状证书的下闭集。违反形状证书并不保证存在兼容的剩余类标签或真实 Apéry 实现。

对十四点反例，降序重数依次为四个 9、四个 7、五个 4 和一个 0。因此 \(R_{\min}=408\)，而

\[
R_{\min}+mC-Q=408+14\cdot28-455=345>0.
\]

所以这个固定形状在任意剩余类重新标记、任意目标下都不可能否定 \(C\)；只改变实际权重或循环群自同构没有帮助。

## 二维单纯形加额外轴的完整证明

考虑比当前反例族更宽的形状：前两个坐标中总度至多 \(s\) 的完整单纯形，再加 \(\kappa\ge1\) 个其他坐标的单位向量，其中 \(s\ge2\)。令

\[
N=\binom{s+2}{2},\qquad m=N+\kappa,\qquad d=2+\kappa.
\]

不论这个形状是否具有实际 Apéry 实现，只要它有完整剩余类赋值，几何补偿就对全部目标成立。

总度 \(s\) 的 \(s+1\) 个点各有重数 \(\kappa+s+2\)；额外 \(\kappa\) 个轴点各有重数 \(\kappa+3\)；原二维部分中非零、总度小于 \(s\) 的点各有重数 \(\kappa\)；原点重数为零。因为 \(s\ge2\)，这些组已经按重数降序排列。逐组求和给出

\[
Q-R_{\min}
=(s^2-1)\kappa+\frac{Ns(s-1)}4.
\tag{2}
\]

另一方面，只有二维部分的非零内部点对 \(C\) 有贡献，故

\[
C=\kappa\sum_{j=1}^{s-1}(j+1)(s-j)
=\frac{\kappa s(s-1)(s+4)}6
\ge\kappa s(s-1).
\tag{3}
\]

由 (2)、(3)，

\[
\begin{aligned}
mC-(Q-R_{\min})
&\ge(s-1)\left[\kappa s(N+\kappa)-\kappa(s+1)-\frac{Ns}4\right]\\
&\ge(s-1)\left(\frac{3Ns}4-1\right)>0.
\end{aligned}
\]

第二步使用 \(\kappa\ge1\) 及 \(\kappa[s(\kappa-1)-1]\ge-1\)。式 (1) 因而证明

\[
\boxed{C>H(r)\quad\text{对这一形状的全部完整剩余类赋值和全部目标成立。}}
\]

这是完整的无限形状类证明，不是有限无反例统计。\(s=3\) 正好覆盖已经发现的截断反例族。其特殊公式为 \(C=7\kappa\)、\(Q-R_{\min}=8\kappa+15\)；于是所有标签下 \(H(r)<8\)，而 \(C\ge7\)。边界 \(\kappa=0\) 没有被此证明覆盖；完整二维单纯形在 \(s\ge2\) 时本来就不能成为相同基数有限群的完整代表系，但本节没有借此替代上述正 \(\kappa\) 证明。

## Gluing 的精确变化与闭合性

设 \(S\) 的 canonical Apéry 下闭集为 \(B\)，\(|B|=m\)，维数为 \(d\)。取整数 \(a\ge2\)，以及

\[
b>\max\{M,am\},\qquad \gcd(a,b)=1.
\]

此时 \(b\in S\)，且 \(b\) 大于原全部最小生成元。半群 \(S'=aS+b\mathbb N\) 的 multiplicity 为 \(am\)，最小生成元数增加 1，其 canonical 下闭集为

\[
B'=B\times\{0,\ldots,a-1\}.
\]

这里保留 \(b>M\) 以保证固定字典序的指数乘积；仅有 Apéry 数值集合的乘积不够。该条件及乘积构造的细节见 [maximal-residue-search.md](maximal-residue-search.md)。令 \(U(B)=\sum_{x\in B}h(x)\)。逐点有

\[
b_{B'}(x,j)=b_B(x)+a\mathbf1_{j=a-1},
\qquad h_{B'}(x,j)=h_B(x)+a-1-j.
\]

乘开并求和得到形状量的精确公式

\[
\boxed{C(B')=aC(B)+dm\frac{a(a-1)}2+aU(B).}
\tag{4}
\]

残数缺额也有适用于任意目标 \(r'\bmod am\) 的精确式：

\[
\boxed{
H_{B'}(r')=
\sum_{j=0}^{a-1}
H_B\!\left(\left\lfloor\frac{r'-jb}{a}\right\rfloor\bmod m\right)
-[r'-(a-1)b]_a.
}
\tag{5}
\]

证明时对每个旧方向先分解

\[
[r'-aw-jb]_{am}
=a\left[\left\lfloor\frac{r'-jb}{a}\right\rfloor-w\right]_m+[r'-jb]_a.
\]

因 \(\gcd(a,b)=1\)，末项对全部 \(j\) 求和为 \(a(a-1)/2\)。新方向的端点固定在最后一层，其总贡献为

\[
a^2\frac{m(m-1)}2+am[r'-(a-1)b]_a.
\]

将两部分合并，并扣除新阈值 \(d(am)(am-1)/2\)，即得 (5)。特别地，实际最大值是 \(M'=aM+(a-1)b\)，所以

\[
H_{B'}(M'\bmod am)
=\sum_{j=0}^{a-1}H_B\!\left(M+\left\lfloor\frac{jb}{a}\right\rfloor\bmod m\right).
\tag{6}
\]

若另外 \(b\equiv1\pmod{am}\)，每个被求和的目标都等于 \(M\bmod m\)，恢复已知的 \(H'=aH\)。对于一般 \(b\)，不能省掉 (5)、(6) 中的目标混合。

式 (4)、(5) 立即给出完整闭合性结论：

\[
\boxed{
C(B)\ge\max_r H_B(r)
\quad\Longrightarrow\quad
C(B')\ge\max_{r'}H_{B'}(r').
}
\]

因为 \(H_{B'}(r')\le a\max_rH_B(r)\)，而 \(C(B')\ge aC(B)\)。它可以反复迭代。因此，上节形状的任何此类 gluing 后代都不能成为 \(C\) 或 \(L_B\) 的反例。二维残数定理已覆盖的低 embedding dimension 基础半群也一样：基础 \(H(r)\le0\) 时，全目标几何补偿条件自动成立，随后可反复使用这个闭合性结论。

对指定实例

\[
S'=\langle28,44,46,85,114,122,124,126\rangle,
\]

独立重建确认 \(B'=B_{14}\times\{0,1\}\)。基础 \(C=28\)、\(U(B)=10\)、\(d=6\)，所以

\[
C'=2\cdot28+6\cdot14+2\cdot10=160.
\]

实际 \(H'=2\)、\(L_B'=182\)、\(K'=350\)、\(W'=348\)。因此几何界给出余量至少 158，坐标递推给出至少 180，使用实际生成元商的全图递推则准确恢复全部 350 个层数。JSON 中 24 个 gluing 实例均独立重建，并检查了 (4) 及实际目标式 (6)。一般任意目标式 (5) 的依据是上面的解析证明，未声称该批逐目标数值重跑了 (5)。

## 两种候选的判断与剩余任务

本轮没有证据要求放弃 \(C\ge H\)。它对现有残数失败形状及其 gluing 后代已经有完整证明，且具有明确的排序过滤器和乘积公式，便于继续做结构分析。\(L_B\ge H\) 作为数值证书严格更强，能够识别 \(C\) 丢掉的模回绕；但本轮没有找到“\(C\) 失败而 \(L_B\) 成功”的实例，所以不能据本轮数据宣称一般证明必须切换到 \(L_B\)。

下一项有区分力的任务是寻找同时满足

\[
R_{\min}(B)+mC<Q
\]

且拥有真实 Apéry 实现的形状，再专门比较其实际 \(C-H\) 与 \(L_B-H\)。现有二维单纯形加额外轴以及已闭合的 gluing 类已经解析排除，应避免继续只在这些类中放大参数。一般 \(C\ge H\)、一般 \(L_B\ge H\)，以及完整 Wilf 猜想仍然未解决。
