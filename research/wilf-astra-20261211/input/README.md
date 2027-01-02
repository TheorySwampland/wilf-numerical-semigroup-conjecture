# Wilf 原题与输入

本轮推导、证据状态和精确缺口见[研究与交接](../README.md)。

## 题目

[研究登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/wilf/status.toml) 的量词及端点已写入[入口](../ENTRY.md)。登记所引 [arXiv:2310.07742v1](https://arxiv.org/abs/2310.07742v1) 是 genus 至多 100 的计算验证。登记的本地状态为 Partial。

## 本机记录

* 旧单元最后变动为 `edecdd8ba1250fe7d86b93eca7108d71ad992115`。[原题](../../wilf-conjecture/ENTRY.md)、[汇总](../../wilf-conjecture/output/RESULT.md)和[进度](../../wilf-conjecture/work/progress.md)均未宣称解决一般情形。旧稿包括固定重数的有限约化、低维与密度充分条件以及若干加强命题的反例。
* [六生成元复核](../../wilf-conjecture/work/review-six-generator-primitive-conductor.md)确认 $e=6$ 且 $c>m$ 为最小生成元时 $W\ge1$。[七生成元复核](../../wilf-conjecture/work/review-seven-generator-ninth-layer.md)与汇总合读，在 $e=7$ 且 $c>m$ 为最小生成元时，非正余量只剩恰有一个不小于 $c$ 的最小生成元且 $5\le\lceil c/m\rceil\le8$ 的必要窗口。两篇被审正文的 SHA-256 已比对复核记录。后续第八层草稿不自动升级为已复核结果。
* 2026-12-12 UTC 启动时核对 research-task 的 [task/research-swarm/atlas/STATUS.state.md](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/atlas/STATUS.state.md) 及 [task/research-swarm/lean/screen/discrete.md](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/archive/lean/screen/discrete.md)，后者当时 SHA-256 为 `81a7a2b77350eb105d808a77473f7dde879183ce0004cea408b259d80d667624`。筛查放行全称原题。该判断只涉及当时查阅范围，未重建 Lean 或复跑外部证书。

## 公开输入

* [Svoray，arXiv:2612.15621v1](https://arxiv.org/abs/2612.15621v1) 宣称 $4\le e<m$ 且 $W\le0$ 的半群总体有限，并处理导子以下至多四个最小生成元的情况。全局有限性本身允许存在负例。
* [Hexagon 2612.01104v1](https://hexagonmath.org/2612.01104v1) 针对 $m\le4e$，[Hexagon 2612.01240v1](https://hexagonmath.org/2612.01240v1) 及[关联形式化](https://github.com/truth-mines/wilf-asymptotic-density-gap/blob/aa7f5881edacdd676a4834eaec435edde710855a/WilfDensityGap/Main.lean)涉及固定嵌入维数的有限性及导子充分条件。[四生成元声明](https://github.com/LckyLke/wilf-four/blob/6e65e89c714dbd759db54e09fc6afec1ddb94e4d/Wilf/WilfFourAll.lean)也只涵盖子类。
* 筛查所查 [OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[Anthropic](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 及 [DeepMind 题面](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean)未见全称证明。DeepMind 的 [TypeBound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/NumericalSemigroup/Wilf/TypeBound.lean#L823) 与 [EliahouBound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/NumericalSemigroup/Wilf/EliahouBound.lean#L1236) 分别覆盖 $e\le3$、$c\le3m$。

以上为启动时的来源与范围，论文或代码的存在不等于本单元独立核验。使用时按精确命题与版本说明依赖。

## 原文核对

2026-12-12 UTC 查了 arXiv、Hexagon、项目公开目录与代码。检索词包括 Wilf、numerical semigroup、proof、counterexample、Lean 和论文编号。未定位精确覆盖原题的解答。结论限于可见记录，以下不把论文主张升级为本端已验定理。

| 原文 | 版本及实际边界 |
| --- | --- |
| [Svoray](https://arxiv.org/pdf/2612.15621v1#page=2) | 定理 A(1) 对 $4\le e<m, W\le0$ 给可计算截断，A(3) 处理左生成元数至多四的情形。第 3 页明言负例集合是否为空仍未解决。§2 引理 2.6、2.7 及 §4.3 的轴反射是本单元可复用的初等方法。未复核 §§5–9 全部估计。 |
| [Collier](https://hexagonmath.org/pdf/2612.01104v1#page=1) | Hexagon v1 的正文标 Version 2。定理 1.1 为纸面必要条件 $25m>8e^2+12e$。定理 1.2 将反例限制到 $m>4e$，另依赖 [重数至多 24 的核算](https://doi.org/10.5281/zenodo.25055996) 与 §5 的有限检查，未复跑。 |
| [Tanaka](https://hexagonmath.org/pdf/2612.01240v1#page=4) | 定理 1.2 固定 $e$。定理 1.4 在 $e\ge3$ 且 $c+m-1\ge m(e-2)(m-1)$ 时充分。其固定维数结论不判定剩余的有限集合。 |
| [Chatterjee、Mandal、Mohan](https://arxiv.org/abs/2612.02495) | 以 $\rho=\lceil m/e\rceil$、第二生成元与 $m$ 的最大公约数等为条件的充分判据。 |
| [Marashdeh](https://arxiv.org/abs/2608.12531) | 改进 type 与 genus 的关系，给出等价约化。 |
| [Delgado、Eliahou、Fromentin](https://arxiv.org/abs/2310.07742v1) | 全体至 genus 100，$m\mid c$ 时至 genus 120。 |

逐项读取上节所列 OpenAI 目录与形式化清单、[ten-proofs](https://github.com/openai/ten-proofs/blob/94bc0feb6a9ff12c7d31d6de640a725c9d43d2b6/formalization.yaml) 和 Anthropic formal-math 的 main 版目录，未检出相同原题。直接读取 DeepMind 的一般声明仍含 `sorry`，另两份专项论文库声明有限定前提。Friedrichs 的 `Wilf.wilf_four_plain` 要求生成集基数至多四，Tanaka 的 `finite_wilf_counterexamples_fixed_embedding_dim` 结论为有限。仅核对声明及以上涉及的论文内容，Lean 构建另由协调端安排。

阅读用 PDF 的 SHA-256 如下。网络地址及版本足以重新取得，单元不分发原文。

* Svoray `0804675abb5dd07af3c3608e0a295b77793293b973404b07c618d44cee9b37a4`
* Collier `29c44108e26fcc5c246b64b433c5877eb7b531233d96938f27d18c4b39bd8d8c`
* Tanaka `a7628033dccb3e2c87976ba4e10a70643c1f15cc45438e3cdd9fa3425a888287`
