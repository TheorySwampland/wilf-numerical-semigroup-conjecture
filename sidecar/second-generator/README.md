# 数值半群的第二生成元与 Wilf 不等式

**The second generator and Wilf’s inequality**

设 $m<p$ 为全部最小生成元中的前两项。若 $3p\ge c$，则 $e|S\cap[0,c)|\ge c$，深度不限。第四层 $3m<c\le4m$ 还可只检验删点后保留的生成元。一般 Wilf 猜想尚未解决。

For the first two minimal generators $m<p$, the condition $3p\ge c$ suffices at every depth. In depth four it suffices to have $4p_i\ge c+m-1$ on the surviving vertices of one downward closed Apéry section. The paper proves partial results and leaves the general conjecture open.

| 材料 · Document | 中文 | English |
| --- | --- | --- |
| 论文全文 · Paper | [PDF · 20 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 22 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| 重要性说明 · Significance | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

## 阅读入口 · Reading guide

* [结论对照 · Result map](MAP.md) gives the hypotheses, proof locations and evidence for each claim. 两版定理、引理与公式号相同，页码可不同。第 3 节处理删点及低维，第 4 节处理回绕和等号，第 7 节给出可复算的实例。
* [先行工作 · Prior work](PRIOR.md) records the versions consulted and the scope of nearby results. [使用说明 · Notice](NOTICE.md) identifies external dependencies and their licenses.
* 本文是纸面证明。所列 Lean 项目只用于核对先行工作。本文各定理均未附 Lean 证明、Lean 编译记录或 Comparator 接受报告。The proofs here are on paper. No Lean build or Comparator acceptance is claimed for these theorems.

## 独立复现 · Independent reproduction

The folder can be used on its own. No repository history, private files, external data, Lean installation or network access is needed once the tools and fonts below are installed. The Python program uses only the standard library. Run from this directory with Python 3.9 or later.

本目录可以独立使用。安装工具和字体后可离线复现，无须上级目录、私有依赖或 Lean。以下命令分别检查交付件和单独检查数学源码与算例。若未安装 `uv`，可将 `uv run --no-project python -B` 换成 `python3 -B`。

```sh
uv run --no-project python -B check.py
uv run --no-project python -B check.py --source
```

[The check](check.py) reconstructs the Apéry table by shortest paths modulo $m$, counts unordered factorizations, verifies the deletion example and two endpoint examples, and checks the rational constants and the correspondence of formulas, labels and references. The finite tests supplement the proofs. They do not prove a universally quantified statement. The default mode also checks the four delivered files against [SHA256SUMS](output/pdf/SHA256SUMS).

程序按余数求最短路，独立重建 Apéry 集及无序分解数，核对三个实例、若干精确分数运算及双语公式和引用结构。有限算例只检查证明中的具体步骤。默认模式还检查四份 PDF 的摘要。

## 排版 · Typesetting

Use XeLaTeX and `latexmk` with a full TeX Live installation, including STIX Two Text, STIX Two Math, Fandol and `xeCJK`. The review copies used TeX Live 2025. A separate build of the Chinese article with the optional package unavailable produced the same 59 label numbers. The [shared style](tex/style.tex) uses `yurie-thm` when present and otherwise defines the same theorem structure with `amsthm`. The [bibliography](tex/reference.tex) is typeset directly. A bibliography processor is unnecessary.

各主文件第一行指定 XeLaTeX。若 `latexmk` 已按引擎标记自动选择引擎并写入 `tex/.aux/`，可逐份执行 `latexmk tex/paper-zh.tex` 等命令。在标准环境中可用下面的命令逐份重建，再检查四份日志和中英文编号。

```sh
export SOURCE_DATE_EPOCH=1797033600 TZ=UTC
for name in paper-zh paper-en significance-zh significance-en
do
    latexmk -norc -cd -xelatex -outdir=.aux -halt-on-error "tex/$name.tex" || exit 1
done
uv run --no-project python -B check.py --build
```

The command leaves rebuilt copies in `tex/.aux/`. The files in `output/pdf/` are unchanged. Different engines, font revisions or theorem styles can affect pagination and binary hashes. The four checksums identify the supplied review copies. 构建目录可能含有本机路径，不属于匿名稿件。
