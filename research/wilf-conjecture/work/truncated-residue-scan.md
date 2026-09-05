# 截断结构扫描

本记录保存研究负责人发现十四点实际残数反例的扫描范围和复现命令。后续完整无限族推导见 [maximal-residue-search.md](maximal-residue-search.md)，独立的正权与最短路边界审查见 [exposed-target.md](exposed-target.md)。这份扫描没有找到 Wilf 反例。

脚本 [scan_truncated_residue.py](scan_truncated_residue.py) 由小于截断点的加法成员关系直接构建

\[
\langle m,a,a+1\rangle\cup[qm,\infty),
\]

然后重算其真实最小生成元、Apéry 集和最大元处的模端点和。请求范围是 \(8\le m\le100\)、\(q\in\{4,5,6,8\}\)、\(\lceil7m/5\rceil\le a\le\lfloor9m/5\rfloor\)，总运行上限为 50 秒；在首次遇到实际残数失败时停止。

[truncated-residue-scan.json](truncated-residue-scan.json) 记录：第 107 个参数三元组 \((m,a,q)=(14,22,4)\) 产生反例，实际用时约 0.012 秒，没有完成请求网格。这 107 次是参数三元组计数，不保证代表互异半群，也没有证明该例具有任何全局最小性。

从仓库根目录运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run --no-project python research/wilf-conjecture/work/scan_truncated_residue.py --max-m 100 --seconds 50 --output research/wilf-conjecture/work/truncated-residue-scan.json
```

程序只依赖本单元现有标准库模块。重新运行会更新该 JSON 的计时字段；反例的精确点集、整数不变量与模亏损应保持一致。若只需离线核验证书而不重新扫描，可使用 [maximal-residue-search.md](maximal-residue-search.md) 中的 `--replay` 命令。
