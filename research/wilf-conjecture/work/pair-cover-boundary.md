# 配对覆盖证书的适用边界

日期：2026-09-06。本轮以固定种子、有界单进程搜索检验 [`review-gap-cover.md`](review-gap-cover.md) 中的最大重数配对界。结果否定了该配对证书以及它与最大权树证书组合的普遍性；以下两个半群的真实 Wilf 数均严格为正。

## 定义

沿用 [`gap-cover.md`](gap-cover.md) 的 \(n,t,R,O\)，记

\[
A=\sum_{f<h}|I_f\cap I_h|,
\qquad D=\max_{x\in G}d(x),
\qquad Q=\left\lceil\frac{2A}{D}\right\rceil.
\]

两个下界及其组合为

\[
\begin{aligned}
W_{\rm pair}&=(e-1-t)n+R+Q,\\
W_{\rm tree}&=(e-1-t)n+R+B_{\max},\\
W_{\rm combined}&=\max\{W_{\rm pair},W_{\rm tree}\}.
\end{aligned}
\]

它们都是有效下界，但下面给出 \(W_{\rm combined}<0<W\) 的确切实例。

## 样本

| 量 | 配对单独失败 | 组合失败 |
| --- | --- | --- |
| 最小生成元 | \(91,94,126,139,147,161\) | \(89,169,170,179\) |
| \(m,e\) | \(91,6\) | \(89,4\) |
| \(c,g,n\) | \(640,410,230\) | \(1441,952,489\) |
| \(t\) | 16 | 16 |
| \(R\) | 1,099 | 872 |
| \(O\) | 2,171 | 6,000 |
| \(A\) | 9,990 | 29,058 |
| \(D\) | 16 | 16 |
| \(Q\) | 1,249 | 3,633 |
| \(B_{\max}\) | 1,816 | 5,468 |
| 真实 \(W\) | 740 | 515 |
| \(W_{\rm pair}\) | −182 | −1,852 |
| \(W_{\rm tree}\) | 385 | −17 |
| \(W_{\rm combined}\) | 385 | −17 |

组合失败例的 pseudo-Frobenius 集具有清晰的两块形式：

\[
P_F=\{1280+9j:0\le j\le7\}\cup\{1433,1434,\ldots,1440\}.
\]

前八个覆盖的大小依次为 \(352,360,\ldots,408\)，后八个覆盖大小均为 \(489\)，从而 \(R=872\)。公共项为

\[
(e-1-t)n+R=-13\cdot489+872=-5485.
\]

于是精确重叠给出 \(-5485+6000=515\)，而最大权树只能给出 \(-5485+5468=-17\)。这直接排除了“最大权树和全局最大重数配对两界至少一个总能闭合”的猜测。

这两个样本都满足 \(c\ge4g/3\)，因此仍由输入论文的简单密度充分条件覆盖。它们确定了这两种覆盖证书的局限，并不表示样本位于所有已有 Wilf 充分条件之外。

## 损失机制

记 \(h_d=|\{x\in G:d(x)=d\}|\)。在取整前，配对估计的精确损失为

\[
O-\frac{2A}{D}
=\frac1D\sum_{d=1}^{D}h_d(d-1)(D-d).
\]

当 \(d=1\) 或 \(d=D\) 时该项为零；处于中间重数的缺口才产生损失。两个样本的分布为：

| \(d\) | 配对单独失败的 \(h_d\) | 组合失败的 \(h_d\) |
| --- | --- | --- |
| 1 | 42 | 35 |
| 2 | 51 | 62 |
| 3 | 36 | 81 |
| 4 | 48 | 93 |
| 5 | 18 | 97 |
| 6 | 24 | 94 |
| 7 | 37 | 83 |
| 8 | 27 | 64 |
| 9 | 23 | 49 |
| 10 | 17 | 51 |
| 11 | 33 | 53 |
| 12 | 28 | 56 |
| 13 | 15 | 59 |
| 14 | 9 | 63 |
| 15 | 1 | 11 |
| 16 | 1 | 1 |

配对单独失败例只有缺口 \(34\) 达到 \(d=16\)，组合失败例只有缺口 \(8\) 达到 \(d=16\)。一个极高重数缺口决定了全局分母，但大量缺口的重数远低于它；将所有缺口都用这个全局上界估计，分别损失

\[
2171-1249=922,
\qquad 6000-3633=2367.
\]

组合失败例的树损失也有 \(6000-5468=532\)，超过真实 Wilf 裕量 \(515\)。因此局部重数信息和树连通性损失在这里都不可忽略。可继续检验按覆盖子族分块或使用多个重数阈值的证书，但本轮没有推导声称覆盖所有半群的改进。

## 搜索与复核

脚本为 [`check_pair_boundary.py`](check_pair_boundary.py)，随机种子为 `20260906`。搜索的 multiplicity 位于 \([20,100]\)，提议生成元个数为 4–6，混合一般随机生成元、短区间生成元及 \(\langle m,m+a,m+a+1,2m+b\rangle\) 等结构。删除冗余生成元后再计算真正的 \(e\)。已满足 \(t\le e-1\) 的候选无需计算覆盖证书。

* 第一次以 `pair_bound < 0` 为停止条件：51 个提议、50 个余有限半群候选、35 次覆盖计算，在约 0.10 秒找到第一例后立即停止。原始结果为 [`pair-cover-boundary.json`](pair-cover-boundary.json)。
* 随后经负责人明确要求，以 `combined_bound < 0` 为新的停止条件，重置相同种子：2,686 个提议、2,633 个余有限半群候选、1,524 次覆盖计算，在约 5.86 秒找到第二例后立即停止。原始结果为 [`pair-cover-combined-boundary.json`](pair-cover-combined-boundary.json)。

两次运行分别设 55 秒上限，均为单进程并提前终止。候选计数不表示互不同构半群的完备枚举；这里也不主张 genus 或 multiplicity 最小性。时间只是本机该次运行的记录。

搜索使用既有模块中的 Dijkstra 构造和最大版 Prim 树。脚本还提供独立重构入口：从生成元逐个整数递推可达性，直到发现连续 \(m\) 个可达整数，再直接重建 conductor、缺口、最小生成元、pseudo-Frobenius 元、覆盖和重数；最大权树改用 Kruskal 算法。所有保存字段均一致，分别见 [`pair-cover-boundary-verification.json`](pair-cover-boundary-verification.json) 和 [`pair-cover-combined-boundary-verification.json`](pair-cover-combined-boundary-verification.json)。此重构不依赖随机搜索的完整性。

在仓库根目录可运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --target pair --seed 20260906 --seconds 55
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --target combined --seed 20260906 --seconds 55
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --verify research/wilf-conjecture/work/pair-cover-boundary.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --verify research/wilf-conjecture/work/pair-cover-combined-boundary.json
```
