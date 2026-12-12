# 使用说明 · Notice

This is an anonymous review copy. No public distribution license is assigned here to the manuscript, typesetting source or check program. The underlying mathematical literature is credited in the [bibliography](tex/reference.tex) and the [comparison](PRIOR.md). The folder contains no third-party article PDFs, Lean source trees, build caches of external projects, copied verification reports, standalone fonts or TeX package files.

审阅稿未为论文、排版源码或检查程序另设公开分发许可。引文、数学方法的归属和软件项目的版本见参考文献与先行工作对照。所列外部文献及代码只作引用，不随稿件转载。

## Typesetting

* The PDFs contain embedded subsets of [STIX Two Text and STIX Two Math](https://ctan.org/pkg/stix2-otf). The STIX Fonts Project Authors distribute these fonts under the [SIL Open Font License](https://mirrors.ctan.org/fonts/stix2-otf/OFL.txt). See also the [OFL FAQ on use in documents](https://openfontlicense.org/ofl-faq/).
* Chinese text uses [Fandol](https://ctan.org/pkg/fandol), released under the GNU GPL v3 with the font exception. The installed distribution identifies the Fandol team and includes the [license and embedding exception](https://mirrors.ctan.org/obsolete/fonts/fandol/COPYING).
* The TeX sources call installed packages, with an `amsthm` alternative when the optional theorem package is absent. The example and consistency checks use Python’s standard library.

PDF 仅内嵌排版所需的字体子集。字体、TeX 包和 Python 环境各自沿用上游许可。文档内容与字体软件的许可范围分开。
