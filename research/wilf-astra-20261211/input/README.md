# Wilf 原题与输入

## 题目

[研究登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/wilf/status.toml) 的量词及端点已写入[入口](../ENTRY.md)。登记所引 [arXiv:2310.07742v1](https://arxiv.org/abs/2310.07742v1) 是 genus 至多 100 的计算验证。登记的本地状态为 Partial。

## 本机记录

* 旧单元最后变动为 `edecdd8ba1250fe7d86b93eca7108d71ad992115`。[原题](../../wilf-conjecture/ENTRY.md)、[汇总](../../wilf-conjecture/output/RESULT.md)和[进度](../../wilf-conjecture/work/progress.md)均未宣称解决一般情形。旧稿包括固定重数的有限约化、低维与密度充分条件以及若干加强命题的反例。
* [六生成元复核](../../wilf-conjecture/work/review-six-generator-primitive-conductor.md)确认 $e=6$ 且 $c>m$ 为最小生成元时 $W\ge1$。[七生成元复核](../../wilf-conjecture/work/review-seven-generator-ninth-layer.md)与汇总合读，在 $e=7$ 且 $c>m$ 为最小生成元时，非正余量只剩恰有一个不小于 $c$ 的最小生成元且 $5\le\lceil c/m\rceil\le8$ 的必要窗口。两篇被审正文的 SHA-256 已比对复核记录。后续第八层草稿不自动升级为已复核结果。
* 2026-12-12 UTC 启动时核对 Research 下的 `research-discussion/zoo/atlas/STATUS.state.md` 及 `research-discussion/zoo/lean/screen/discrete.md`，后者 SHA-256 为 `81a7a2b77350eb105d808a77473f7dde879183ce0004cea408b259d80d667624`。筛查放行全称原题。该判断只涉及当时查阅范围，未重建 Lean 或复跑外部证书。

## 公开输入

* [Svoray，arXiv:2612.15621v1](https://arxiv.org/abs/2612.15621v1) 宣称 $4\le e<m$ 且 $W\le0$ 的半群总体有限，并处理导子以下至多四个最小生成元的情况。全局有限性本身允许存在负例。
* [Hexagon 2612.01104v1](https://hexagonmath.org/2612.01104v1) 针对 $m\le4e$，[Hexagon 2612.01240v1](https://hexagonmath.org/2612.01240v1) 及[关联形式化](https://github.com/truth-mines/wilf-asymptotic-density-gap/blob/aa7f5881edacdd676a4834eaec435edde710855a/WilfDensityGap/Main.lean)涉及固定嵌入维数的有限性及导子充分条件。[四生成元声明](https://github.com/LckyLke/wilf-four/blob/6e65e89c714dbd759db54e09fc6afec1ddb94e4d/Wilf/WilfFourAll.lean)也只涵盖子类。
* 筛查所查 [OpenAI](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[Anthropic](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) 及 [DeepMind 题面](https://github.com/google-deepmind/formal-conjectures/blob/9c07ad104a66d835e6318480010d5c17f940adec/FormalConjectures/Wikipedia/WilfNumericalSemigroupConjecture.lean)未见全称证明。DeepMind 的 [TypeBound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/NumericalSemigroup/Wilf/TypeBound.lean#L823) 与 [EliahouBound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/NumericalSemigroup/Wilf/EliahouBound.lean#L1236) 分别覆盖 $e\le3$、$c\le3m$。

以上为启动时的来源与范围，论文或代码的存在不等于本单元独立核验。使用时按精确命题与版本说明依赖。
