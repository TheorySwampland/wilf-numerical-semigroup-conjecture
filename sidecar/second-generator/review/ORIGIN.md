# 审阅交接

本记录供版本追溯，独立导出时由 [Git 属性](../.gitattributes) 排除本目录。成稿和复现入口见 [README](../README.md)，结论、证据等级及外部证明范围分别见 [MAP](../MAP.md) 和 [PRIOR](../PRIOR.md)。截至 2026-12-12 UTC，稿件按部分结果交审。未给出一般 Wilf 猜想的解答或反例，未公开发布。

## 输入快照

* 题目登记为 `research-task` 的 `04c8d54a0360cb69a1a367f75580c1c4d5343076`，`problem/wilf/status.toml` 的 SHA-256 为 `e4c747cf782d69b83096e7f676c0ae804363436b94bafaae95f19a7f80daf18e`。登记中的 arXiv:2310.07742v1 是按属的历史验证。核对了同仓旧单元的题面、输入、结论与导子通量。本文的 $p$ 在全部最小生成元中排第二，$e$ 包括右侧生成元，$L$ 含零但不含导子，$S=\mathbb N$ 时 $L$ 为空。
* 新单元以 `3e2ef2e0c23f6cac0a98f07f936c0dd3d81eb1d1` 的 [交接](../../../research/wilf-astra-20261211/README.md) 为范围快照。[来源表](source.tsv) 固定 13 份同仓输入的完整提交、相对仓根路径与 SHA-256，已将原提交的 Git 对象逐一与工作副本比对。
* 只读查重记录 `research-task/task/research-swarm/lean/screen/discrete.md` 的 SHA-256 为 `81a7a2b77350eb105d808a77473f7dde879183ce0004cea408b259d80d667624`。审读记录 `research-task/task/research-swarm/lean/review/discrete-update.md` 的 SHA-256 为 `f761e75d7861cfbf3be9a16b12494aa91669a8b6dfef7ccc0dd0723ffa8f664e`。二者只作交叉核对。正文可以脱离这些记录独立审查。
* 核过 Spirito 的刊本与作者修订稿，采用刊本的定理 5.2 和命题 5.3、5.5。作者修订稿证明开头所用的不等式在刊本中已改为先分出 $c\le3m$。Svoray v1 的总体有限性和 Collier 的有限证书均未用作证明前提。检索当日未见 Svoray 后继版、Yu 的更新归档或覆盖主结论的勘误。
* 未新增或运行 Lean。此稿没有本地 Lean 已编译或 Comparator 已接受的结论。已核对公开声明及登记边界，没有重放外部证明。

## 证明与原稿

| 论文 | 输入 | 实际处理 |
| --- | --- | --- |
| 定义 2.1、引理 2.2、引理 2.3 | `edecdd8` 的导子通量，`4971393` 的整数恒等式，`be34e97` 中单独的影子引理 | 写出全部证明，说明 Zhai、Svoray 与 Bekmetjev 等人的归属。由式 (2.4) 一并重得已知的浅层情形。 |
| 定理 1.1，大深度 | `c358da4` | 保留两次分配。引理 3.1–3.2 减少了少邻居方向所需的边数，单列平方额外的一份。由此直接覆盖 $d=1,2,3$，无需引用四生成元定理。 |
| 定理 1.2，第四层 | `4971393`、`4d5ddd3` 及上述审读记录 | 交叉复算删点和边数，把 $3s\ge h$ 与 $h\le4s+1$ 的重新分配合并。式 (4.5) 给出组内单射，式 (4.6) 显式核算回绕，式 (4.7) 保留唯一的端点例外。 |
| 定理 1.3，重数 | `bc581e4`、`c0fffb9` | 后一稿在研究交接中标为待复核。本文重新推导式 (5.4) 的共同位置平均，并以统一截断证明所用各档，未依赖原参数表。原命题只写 $W<0$。本文对 $e<m$ 还证明了 $W=0$ 的版本，三次临界值处使用全体一次点或共同位置估计，三次层为空时用有序差排除满二次层。 |
| 定理 1.3，导子 | `95e3ad2` 的阈值与线段估计，`8537e74` 的步长比较和条带计数 | 仅用所需部分。引理 6.1 自证足用的高生成元特例。保留 $\sigma_G\le gA$ 简化末段，按 $g=3$ 与 $g\ge4$ 比较凹多项式端点。 |
| 第 7 节 | 由审读记录的三位数构造扩展，另算逐次删点小例 | 同一构造实现两个阈值，手工证明一般参数，另以 `check.py` 核算 $b=14$ 的两个实例及 $m=24$ 的非空保留图。 |

本文没有把 `26e68a7` 的熵估计、`3122b10` 的五生成元结果或 `9807598` 的中间区间推导列为定理。三者在上游交接中均属待复核材料，且本文的同一证明链不需要它们。没有引入右侧原子、粘合和一般放大推论，也没有假设这些方向的未决步骤成立。

## 原文指纹

| 版本 | PDF SHA-256 |
| --- | --- |
| Spirito，期刊版，Udine IRIS | `89fd4df12cc83aabccdc243ed6c79bb1f4caf18d6c32d90203e7c9d087f8b56c` |
| Eliahou，JEMS 2018 | `cea07503b8f2415bfd25f11537bae9664e93cf3796fc0dded7d10826b79c7506` |
| Svoray，arXiv:2612.15621v1 | `0804675abb5dd07af3c3608e0a295b77793293b973404b07c618d44cee9b37a4` |
| Yu，Zenodo 24804505 | `8c91dc7ac7c5306ce4a9bed37fcb3b3addb16d17ff67d8d9fc34d54378c49300` |
| Collier，Hexagon 2612.01104v1 | `29c44108e26fcc5c246b64b433c5877eb7b531233d96938f27d18c4b39bd8d8c` |
| Tanaka，Hexagon 2612.01240v1 | `a7628033dccb3e2c87976ba4e10a70643c1f15cc45438e3cdd9fa3425a888287` |

## 恢复与独立导出

从本材料根目录读 [README](../README.md) 和 [结论对照](../MAP.md)。以 `git log -1 -- sidecar/second-generator` 在仓根定位本稿提交，勿用可能已移动的全仓最近提交作证据。若后续有更强结论，先核准其独立证明与依赖，再同步两种语言和说明。本机重排单份时，从本材料根目录用下列前缀，不重复获取锁。

```sh
root=$(cd ../../../.. && pwd -P)
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
/usr/bin/lockf -k "$root/research-task/.state/lock/tex.lock" /usr/bin/nice -n 12 latexmk -halt-on-error -interaction=nonstopmode -file-line-error tex/paper-zh.tex
```

按需替换最后一个入口文件。四份编译后运行 `uv run --no-project python -B check.py --build`。本次检查四份最终日志无警告、缺字、溢出或未解析引用。两版 59 个标签的编译编号逐项相同，按段比较行内公式多重集，逐一比对陈列公式和引用标记。另在无本机定理包的独立副本上以 `-norc -cd -xelatex` 重建中文论文，20 页及 59 个标签编号均一致。未逐页目检长稿。

独立审阅目录由 Git 树导出，不带上级仓库、版本记录、缓存、日志或本目录。稿件提交为 `6cc1a016c0c6d01688e36e393126843dac5f73b5`。已验证独立副本共 38 个文件。若要从本材料根目录再导出一个新的本地副本，可运行以下命令。

```sh
set -e
mkdir -p .check
copy_dir=$(mktemp -d .check/standalone.XXXXXXXX)
revision=$(git -C ../.. log -1 --format=%H -- sidecar/second-generator)
git -C ../.. archive --format=tar "$revision":sidecar/second-generator | tar -xf - -C "$copy_dir"
test -f "$copy_dir/README.md"
test ! -e "$copy_dir/review"
(cd "$copy_dir" && uv run --no-project python -B check.py)
printf '%s\n' "$copy_dir/README.md"
```

新副本以 `README.md` 为入口。此命令只产生本地目录，无须发布仓库或上传材料。
