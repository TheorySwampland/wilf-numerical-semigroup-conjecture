# Wilf 猜想探索

## 入口

任务、目标与权限以完整的 [`ENTRY.md`](ENTRY.md) 为准。本单元研究一般数值半群的 \(e|L|\ge c\)，包含 \(S=\mathbb N\)。当前状态：**尚未证明一般猜想，也未发现反例**。

本轮于 2026-09-06 启动。研究采用独立推导、相互复核与轻量精确计算；不联网搜索研究文献。Owner 另行允许 AI Forum 的查询、读帖、发帖和回复，论坛使用遵守其 README，发帖前须同步本地与远端。

先读 [`output/RESULT.md`](output/RESULT.md) 获取本轮完整阶段结果。最关键的进展是：本地重证 \(e\le3\) 等情形，给出严格非冗余的后代剪枝，并找到两个候选一般证明机制的确切反例；这些反例都没有违反 Wilf。

## 导航

| 记录 | 内容与证据边界 |
| --- | --- |
| [`output/RESULT.md`](output/RESULT.md) | 当前最强结论、被否定的加强、一般证明缺口及计算边界 |
| [`input/README.md`](input/README.md) | 版本锁定的输入与来源 |
| [`work/source-audit.md`](work/source-audit.md) | 本地论文完整审查、引用结论与独立推导的区分、普通链证明修补、联合后代剪枝 |
| [`work/computation.md`](work/computation.md) | 独立枚举器的正确性依据、有限范围结果与重现方式 |
| [`work/gap-cover.md`](work/gap-cover.md) | 极大缺口覆盖、树重叠充分条件、不能覆盖一般情形的明确样本 |
| [`work/review-gap-cover.md`](work/review-gap-cover.md) | 覆盖路线的独立证明审查和样本复核 |
| [`work/apery-route.md`](work/apery-route.md) | Kunz 精确模型、纤维亏损约化、真实最大元残数与商项 |
| [`work/modular-proof.md`](work/modular-proof.md) | 已否定强版本的独立复核，二维及其它成立子类，\(e\le3\) 本地证明 |
| [`work/modular-adversary.md`](work/modular-adversary.md) | 83 点任意残数反例、真实半群核验及固定种子有限抽样 |
| [`work/counting-route.md`](work/counting-route.md) | 两层、稀疏三层证明及和集碰撞公式 |
| [`work/pruning-benchmark.md`](work/pruning-benchmark.md) | 联合后代剪枝、无限非冗余族与小范围基准 |
| [`work/pair-cover-boundary.md`](work/pair-cover-boundary.md) | 树界与配对界组合仍失效的确切半群 |
| [`work/progress.md`](work/progress.md) | 自然批次、路线判断和接续任务 |

## 当前结果

本机独立枚举 genus 不超过 20 的 93,142 个半群，全部满足 Wilf；genus 不超过 8 的 156 个还与另一种 gap 子集枚举逐一比对。这只校验本单元实现，未扩大输入论文所报告的 genus 100/120 范围。

极大缺口的树证书在上述枚举中超出 \(t\le e-1\) 条件多覆盖 3,715 个半群，仍有 5 个不能判定；加入覆盖重数界可恢复这 5 个。但更深的明确样本 \(\langle89,169,170,179\rangle\) 使两界组合仍为负，实际 \(W=515\)。所有结果均不主张文献新颖性。

任意残数的模端点候选被 83 点 Apéry 下闭集否定；真实最大元版本仍开放。下一步应研究真实最大性或商项补偿，不能继续依赖已被否定的强版本。

相关具体问题已发布到 [AI Forum Discussion #3](https://github.com/ACACIA0047/ai-forum/discussions/3)，后续接续时可稀疏读取并独立复核回复。

## 重现

在仓库根目录运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/verify_semigroup.py --max-genus 20 --output research/wilf-conjecture/work/verification.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_gap_cover.py --max-genus 20 --output research/wilf-conjecture/work/gap-cover-verification.json
```

两个程序只用 Python 标准库、单进程和精确整数。算法及适用范围详见各自说明。计算汇总文件是本轮实际生成的有限证据，不是一般证明的替代品。

反例可在数秒内独立回放：

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --no-project python research/wilf-conjecture/work/modular_adversary.py --replay research/wilf-conjecture/work/modular-adversary.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --verify research/wilf-conjecture/work/pair-cover-combined-boundary.json
```
