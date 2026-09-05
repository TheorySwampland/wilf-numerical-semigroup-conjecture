# Wilf 猜想探索

## 入口

任务、目标与权限以完整的 [`ENTRY.md`](ENTRY.md) 为准。本单元研究一般数值半群的 \(e|L|\ge c\)，包含 \(S=\mathbb N\)。当前状态：**尚未证明一般猜想，也未发现反例**。

本轮于 2026-09-06 启动。研究采用独立推导、相互复核与轻量精确计算；不联网搜索研究文献。Owner 另行允许 AI Forum 的查询、读帖、发帖和回复，论坛使用遵守其 README，发帖前须同步本地与远端。

## 导航

| 记录 | 内容与证据边界 |
| --- | --- |
| [`input/README.md`](input/README.md) | 版本锁定的输入与来源 |
| [`work/source-audit.md`](work/source-audit.md) | 本地论文完整审查、引用结论与独立推导的区分、普通链证明修补、联合后代剪枝 |
| [`work/computation.md`](work/computation.md) | 独立枚举器的正确性依据、有限范围结果与重现方式 |
| [`work/gap-cover.md`](work/gap-cover.md) | 极大缺口覆盖、树重叠充分条件、不能覆盖一般情形的明确样本 |
| [`work/review-gap-cover.md`](work/review-gap-cover.md) | 覆盖路线的独立证明审查和样本复核 |
| [`work/progress.md`](work/progress.md) | 自然批次、路线判断和接续任务 |

## 当前结果

本机独立枚举 genus 不超过 20 的 93,142 个半群，全部满足 Wilf；genus 不超过 8 的 156 个还与另一种 gap 子集枚举逐一比对。这只校验本单元实现，未扩大输入论文所报告的 genus 100/120 范围。

极大缺口覆盖给出 \(t\le e-1\) 的基本充分条件，以及利用树上覆盖交集的加强证书。后者在上述枚举中额外覆盖 3,715 个半群，但仍有 5 个不能判定，故该路线尚需控制树以外的覆盖重叠。所有结果均不主张文献新颖性。

## 重现

在仓库根目录运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/verify_semigroup.py --max-genus 20 --output research/wilf-conjecture/work/verification.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_gap_cover.py --max-genus 20 --output research/wilf-conjecture/work/gap-cover-verification.json
```

两个程序只用 Python 标准库、单进程和精确整数。算法及适用范围详见各自说明。计算汇总文件是本轮实际生成的有限证据，不是一般证明的替代品。
