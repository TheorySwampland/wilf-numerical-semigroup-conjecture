# 群商的矩约束

日期：2026-09-06。本记录给完整群代表集增加一组非线性的必要条件，与 [饱和差集的强制核格](packing-allocation.md) 互补。低阶矩能把某些剩余群系数限制为发生碰撞的有限集合；两个应用均为已排除的三次形状，不据此声称新增 Wilf 参数范围或一般证明。

## 任意素阶商的必要条件

设有限点集 \(B\subseteq\mathbb Z^d\) 大小为 \(m\)，群同态 \(\phi:\mathbb Z^d\to G\) 在 \(B\) 上双射，\(G\) 是 \(m\) 阶有限阿贝尔群。取素数 \(p\mid m\)，并令 \(q=m/p\)。有限阿贝尔群有满射 \(\chi:G\to\mathbb F_p\)；写复合同态为

\[
\chi\phi(x)=v\cdot x,
\qquad v\in\mathbb F_p^d\setminus\{0\}.
\]

每个商标签必须出现恰好 \(q\) 次，所以对 \(1\le k\le p-1\)，必有

\[
\boxed{
\sum_{x\in B}(v\cdot x)^k
=q\sum_{a\in\mathbb F_p}a^k
=\begin{cases}
0,&1\le k<p-1,\\
-q,&k=p-1
\end{cases}
\quad\text{在 }\mathbb F_p\text{ 中}.
}
\tag{1}
\]

\(p=2\) 时第一行的次数范围为空，只有第二行。幂和公式可直接证明：对 \(1\le k<p-1\)，存在 \(b\ne0\) 且 \(b^k\ne1\)，乘以 \(b\) 置换非零域元素，迫使幂和为零；\(k=p-1\) 时每个非零元素的幂为一。

第一阶给总向量和约束；第二阶给矩阵约束

\[
v^\mathsf{T}\left(\sum_{x\in B}xx^\mathsf{T}\right)v.
\]

当 \(p>3\) 时它必须为零；当 \(p=3\) 时它必须为 \(-q\)。若找不到任何非零 \(v\) 同时满足必要条件，便排除该群代表集。这里不要求原群循环，也不要求不同单位向量在商中有不同标签。

## 模矩何时等价于精确均匀

对任意大小为 \(pq\) 的点集和固定 \(v\)，令

\[
n_a=|\{x\in B:v\cdot x=a\}|.
\]

式 (1) 的全部 \(p-1\) 个条件，连同自动成立的零阶总数条件，等价于

\[
n_a\equiv q\pmod p\qquad(a\in\mathbb F_p).
\tag{2}
\]

证明只需注意：\(k=0,\ldots,p-1\) 与 \(a\in\mathbb F_p\) 组成的 Vandermonde 矩阵可逆，因为各个 \(a\) 互异。它把 \((n_a-q)_a\) 送到零，故每个分量在域中为零。

若另外 \(1\le q<p\)，写 \(n_a=q+p\ell_a\)。非负计数强制每个整数 \(\ell_a\ge0\)，而总数给出 \(\sum_a\ell_a=0\)，于是

\[
\boxed{q<p\quad\Longrightarrow\quad
\text{全部模矩条件等价于 }n_a=q\text{ 对所有 }a.}
\tag{3}
\]

这只证明给定商标签的均匀性，不证明标签可提升到原群双射，更不证明正成本的 canonical 可实现性。若 \(q\ge p\)，仅有式 (2) 通常不足，下文十八点例提供实际点集上的明确说明。

## 十七点例的二阶排除

考虑

\[
B=\Delta_3^3\setminus\{x^2y,xy^2,xyz\},
\qquad |B|=17.
\]

记三个轴标签为 \(a,b,c\)。原群只能是 \(\mathbb F_{17}\)，且 \(z\) 与零的标签不同，故 \(c\ne0\)，可以归一为 \(c=1\)。一阶矩是

\[
11a+11b+14=0\pmod{17},\qquad b=8-a.
\]

直接按完整点集求得

\[
\sum_{x\in B}xx^\mathsf{T}
=\begin{pmatrix}21&1&5\\1&21&5\\5&5&26\end{pmatrix}.
\]

代入 \((a,8-a,1)\)，二阶矩成为

\[
40a^2-320a+1450
\equiv6a^2+3a+5
=6(a-3)(a-5)\pmod{17}.
\]

式 (1) 强制 \(a=3\) 或 \(a=5\)，所以 \((a,b)=(3,5)\) 或 \((5,3)\)。两种都使一个轴点与保留的 \(z^3\) 具有标签三，违反原群双射。这样一阶与二阶矩就排除此例，无需枚举先前四对剩余轴标签。

## 十八点例与模矩的限度

考虑

\[
B=\Delta_3^3\setminus\{x^2z,xy^2\},\qquad |B|=18.
\]

取任意原群的三阶商，令轴标签为 \((a,b,c)\in\mathbb F_3^3\setminus\{0\}\)。此时 \(q=6\)，所以一阶和二阶矩都必须为零。坐标和 \((12,13,14)\) 先给出 \(b=c\)。代入后，二阶矩为

\[
22a^2+16ac+61c^2
\equiv a^2+ac+c^2=(a-c)^2\pmod3.
\]

因此 \(a=b=c\)。全零向量不可能定义满射，所以剩下 \((1,1,1)\)、\((2,2,2)\)。保留点的次数分布为 \((1,3,6,8)\)，于是商标签零至少包含原点与八个三次点，共九个，超过要求的六个，矛盾。

注意，两个非零等轴标签均通过了全部两个模矩条件；其实际标签计数分别为 \((9,3,6)\)、\((9,6,3)\)，均与 \((6,6,6)\) 逐项模三同余。这正说明当 \(q\ge p\) 时，不能把模矩通过当作均匀性通过。本例最后仍用了精确次数计数；另一条排除来自饱和差集的整数核关系，见 [packing-allocation.md](packing-allocation.md)。

## 核验与接续

独立脚本 [quotient_moment_check.py](quotient_moment_check.py) 直接生成两个完整点集，重算矩阵、多项式和所有剩余系数解，并核验对应碰撞与精确商计数；不导入旧形状或群排除辅助函数。[保存证书](quotient-moment-verification.json) 包含全部点集和源码 SHA-256，复现命令为：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run --offline --no-project python research/wilf-conjecture/work/quotient_moment_check.py --output research/wilf-conjecture/work/quotient-moment-verification.json
```

独立纸面审查见 [review-quotient-moment.md](review-quotient-moment.md)。式 (1)–(3) 由上述一般证明支持，两个有限实例只核验其应用。它们提供的是非法群标签的排除方法；从这些约束统一控制 \(V\)、\(C-H\) 或实际 \(K-H\) 的步骤仍未知。
