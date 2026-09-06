# 至多两个左 Apéry 分解元素的加法预算

记录日期：2026-09-06。本批从已同步基线继续，完整重读 [探索入口](../ENTRY.md)，未搜索研究文献或操作 Git。本文证明一个适用于任意 conductor 的区域，不声称文献新颖性，也不把它称为一般 Wilf 猜想的解决。

**定理。** 若数值半群 \(S\) 的 multiplicity Apéry 集在 conductor 以下至多有两个可分解的非零元素，则

\[
e|S\cap[0,c)|\ge c.
\tag{1}
\]

证明先分类右窗口中无法写成两个 primitive 之和的元素，再用左链长度支付它们。即使某个元素有三项或四项表达，只要同时有二项 primitive 表达，就优先按二项计数；高次表达本身不会自动产生额外收费。

## 记号与已证端点

记最小生成元集为 \(P\)，并令

\[
L=S\cap[0,c),\qquad n=|L|,\qquad e=|P|,
\qquad W=en-c.
\]

记 \(p=|P\cap L|\) 为左 primitive 数，\(k=p-1\) 为除 \(m\) 外的左 primitive 数。本文的 \(h\) 始终表示非零左 Apéry 分解元素的数量，不表示链长度；链长度统一写作 \(L_z\) 或 \(\ell_a\)。

先处理边界。\(S=\mathbb N\) 时 \(n=c=0\)；普通半群 \(c=m\) 时 \(n=1,e=m,W=0\)。[上一批加法预算](additive-cover-budget.md) 已证明 \(h\le1\) 和 \(p\le2\) 的全部 conductor 区域；本地 [嵌入维数至多三的证明](modular-proof.md#嵌入维数至多三的-wilf-推论) 已覆盖 \(e\le3\)。这些结果不依赖本文。

因此以下只需处理

\[
c>m,\qquad h=2,\qquad p\ge3,\qquad e\ge4.
\tag{2}
\]

设非零左 Apéry primitive 为 \(a_1,\ldots,a_k\)，两个左 Apéry 分解元素组成集合 \(Z=\{z_1,z_2\}\)。令

\[
q=\left\lceil\frac cm\right\rceil,\qquad
\rho=qm-c,\qquad 0\le\rho<m,
\]

\[
\ell_i=\left\lceil\frac{c-a_i}{m}\right\rceil,\qquad
L_j=\left\lceil\frac{c-z_j}{m}\right\rceil,
\qquad N_P=\sum_i\ell_i,\qquad N_D=L_1+L_2.
\tag{3}
\]

所有这些链长都是正整数。按模 \(m\) 剩余类计数有

\[
n=q+N,\qquad N=N_P+N_D.
\tag{4}
\]

右窗口指 \(R=[c,c+m)\)。记 \(D\) 为该窗口中的 decomposable 数，\(R_P=m-D\) 为右 primitive 数。所有 primitive 小于 \(c+m\)，故

\[
e=p+R_P,\qquad
\boxed{W=R_PN+pn-qD+\rho.}
\tag{5}
\]

特别地，在范围 (2) 中，若 \(p=3\)，就有 \(R_P\ge1\)。这个右 primitive 容量在下文不能提前丢弃。

## 二项和的链长预算

对任意非零左 Apéry 元素 \(u\)，统一写

\[
\lambda_u=\left\lceil\frac{c-u}{m}\right\rceil,
\qquad u=c-\lambda_um+r_u,\qquad 0\le r_u<m.
\]

若两个这样的元素之和属于右窗口，则

\[
u+v<c+m
\quad\Longrightarrow\quad
\lambda_u+\lambda_v\ge q-1.
\tag{6}
\]

等于 \(q-1\) 的和值必落在

\[
[c+m-\rho,c+m).
\tag{7}
\]

因此，对不同右和值各选一个无序二项表示时，链权为 \(q-1\) 的异常对至多有 \(\rho\) 个。一个固定无序对只有一个实际和值，故不会被不同右元素重复使用。

全部 \(k\) 个左 primitive 的无序对，包括对角对，具有总链权

\[
\sum_{1\le i\le j\le k}(\ell_i+\ell_j)
=(k+1)N_P=pN_P.
\tag{8}
\]

对角对只选一次，但在同一个 primitive 上使用两份链权。若为某些左分解元素预先保留互不相同的 primitive 对，其总链权为 \(Q_{\rm keep}\)，再给 \(d_2\) 个右元素各选一个 primitive 对，则

\[
\boxed{qd_2\le pN_P-Q_{\rm keep}+\rho.}
\tag{9}
\]

左、右实际和值不同，保证被保留的对不会又用于右元素。式 (9) 不要求所有可用对都形成 Apéry 元素。

若左分解元素 \(z=a_i+a_j\) 的链长为 \(L_z\)，其保留对权重还有下界

\[
\ell_i+\ell_j
\ge\left\lceil\frac{2c-z}{m}\right\rceil
\ge q+L_z-1.
\tag{10}
\]

两个基本上取整不等式即可证明 (10)，没有用链长乘积或额外密度假设。

## 由两个左分解元素强制的分类

任意 Apéry 元素的 primitive 分解都不含 \(m\)。其每个非零子分解仍是 Apéry 元素，否则母元素也可以减去 \(m\)。若母元素 \(w\) 在右窗口，真子分解 \(u\) 还满足

\[
u\le w-m<c.
\tag{11}
\]

所以右元素的每个至少二项、且非完整的 primitive 子和都属于两个元素组成的 \(Z\)。

### 次数上界

左 Apéry 分解元素的任意 primitive 表达至多有三项。若有四项，取其二项前缀、三项前缀和母元素，便得到三个不同的左分解元素。

右 Apéry 元素的任意 primitive 表达至多有四项。若有五项，二项、三项、四项前缀就是三个不同的左分解元素。

若某个左元素有三项表达 \(a+b+d\)，它的三个两项子和都必须是另一个左分解元素。相减得到 \(a=b=d\)，所以此时

\[
\boxed{Z=\{2a,3a\}.}
\tag{12}
\]

若右元素有四项表达，则每个三项子表达都是上述类型。先比较两个共享前两个因子的三项子表达，即知四个因子全部相同。因此右四次项只能是

\[
4a,\qquad Z=\{2a,3a\}.
\tag{13}
\]

### 没有左三次表达时

此时两个左分解元素的每个 primitive 表达都恰有两项，右侧至多有三项。三个不同 primitive 的三个两项和互不相同，因此右三项表达只能是

\[
3a,\qquad\text{或}\qquad 2a+b\quad(a\ne b).
\tag{14}
\]

纯立方 \(3a\) 要求 \(2a\in Z\)。若出现混合三次项 \(2a+b\)，则

\[
Z=\{2a,a+b\}.
\tag{15}
\]

此时这两个左元素的 primitive 对表达都唯一。证明如下。

* 若 \(2a=u+v\)，把这个表达放入右元素 \(2a+b=u+v+b\)，得到 \(b+u,b+v\in Z\)。两者之和为 \(2(a+b)\)，在两个不同数 \(2a,a+b\) 中只能同时取 \(a+b\)，故 \(u=v=a\)。
* 若 \(a+b=u+v\)，同样把它放入右元素 \(a+u+v\)，得到 \(a+u,a+v\in Z\)，且两者之和为 \(2a+(a+b)\)。两者必须各取 \(Z\) 的一个元素，故 \(\{u,v\}=\{a,b\}\)。

因为 \(a\ne b\)，\(a+b\) 不是某个 primitive 的平方。于是另一个右纯立方只可能是 \(3a\)；另一个混合三次项也只能仍是 \(2a+b\)。

所以，在没有左三次表达的分支中：

* 若存在右混合三次项，所有右高次实际值都包含在 \(\{3a,2a+b\}\) 中。
* 若不存在右混合三次项，右高次实际值至多是两个纯立方，分别由 \(Z\) 中的平方元素决定。

这里分类的是实际值，不声称每个右值总体分解唯一；它还可能具有二项 primitive 表达。

### 出现左三次表达时

现在 \(Z=\{2a,3a\}\)。右混合三次项 \(2u+v\)、\(u\ne v\) 不可能存在。若 \(2u=2a,u+v=3a\)，则 \(v=2a\) 不是 primitive；若 \(2u=3a,u+v=2a\)，则 \(a=2v\) 不是 primitive。

右纯立方 \(3u\) 也不可能存在。若 \(2u=2a\)，则 \(3u=3a<c\)。若 \(2u=3a\)，则

\[
3u=u+3a=u+a+a+a
\]

是一个四项 primitive 表达，其中 \(u\ne a\)，违反式 (13)。故这条分支中，右侧所有超过二项的表达只可能对应一个实际值 \(4a\)。

即使 \(4a\) 出现，它仍可能有二项 primitive 表达。例如纸面构造 \(\langle7,8,13,19\rangle\) 的两个左分解元素为 \(16,24\)，而右元素

\[
32=4\cdot8=13+19.
\tag{16}
\]

所以后面的额外项必须按“没有二项表达”定义，不能只检查 \(4a\) 是否在窗口。

## 没有左三次表达的预算

令 \(d_2\) 为右 Apéry decomposable 中有 primitive 对表达的数量。其余右 Apéry decomposable 组成集合 \(E\)，并记 \(\varepsilon=|E|\)。由上述分类，\(\varepsilon\le2\)；这两类严格不交。

左 Apéry 基点共有 \(p+2\) 个，包括 \(0\)、\(p-1\) 个 primitive 和两个分解元素。因此

\[
D=p+2+d_2+\varepsilon.
\tag{17}
\]

为两个左元素各保留一个 primitive 对，权重分别为 \(w_1,w_2\)。它们的和值不同，所以对也不同。把式 (9) 代入 (5)，得到

\[
\boxed{
W\ge R_PN+pN_D+w_1+w_2-q(2+\varepsilon).
}
\tag{18}
\]

### 没有额外项

若 \(\varepsilon=0\)，则由式 (10)

\[
W\ge R_PN+(p+1)N_D-2\ge0.
\tag{19}
\]

### 只有纯立方额外项

对一个右纯立方 \(3a\in[c,c+m)\)，写

\[
a=Km+r_a,\qquad K\ge1,\quad0<r_a<m.
\]

由 \(c>3a-m\) 及上取整差，得到

\[
L_{2a}\ge K,\qquad q-\ell_a\le K+1.
\tag{20}
\]

如果 \(E=\{3a\}\)，为 \(2a\) 保留对 \(\{a,a\}\)，另一个左元素 \(z\) 使用任意保留对 \(w_z\)。式 (18) 化为

\[
\begin{aligned}
W
&\ge R_PN+
  \bigl(pL_{2a}+2\ell_a-2q\bigr)
  +\bigl(pL_z+w_z-q\bigr)\\
&\ge R_PN+(p-2)K-2+(p+1)L_z-1\\
&\ge R_PN+2p-4\ge0.
\end{aligned}
\tag{21}
\]

若有两个纯立方 \(3a,3b\)，则两个左元素恰为 \(2a,2b\)。分别使用式 (20)，写两个整数部分为 \(K_a,K_b\ge1\)，便有

\[
\begin{aligned}
W
&\ge R_PN+(p-2)(K_a+K_b)-4\\
&\ge R_PN+2p-8.
\end{aligned}
\tag{22}
\]

当 \(p\ge4\) 时右边非负；当 \(p=3\) 时，式 (2)、(5) 给出 \(R_P\ge1\)，而 \(N\ge N_D\ge2\)，也足以支付至多两个单位的缺额。

### 有混合三次额外项

设 \(2a+b\in E\)、\(a\ne b\)。则两个左元素为 \(2a,a+b\)，保留对权重必须为

\[
w_1=2\ell_a,\qquad w_2=\ell_a+\ell_b.
\tag{23}
\]

写

\[
a=Km+r_a,\qquad b=Jm+r_b,
\qquad K,J\ge1,\quad0<r_a,r_b<m.
\]

由 \(2a+b<c+m\)，得到

\[
L_{2a}\ge J,\qquad L_{a+b}\ge K.
\tag{24}
\]

例如 \(c-2a>b-m=(J-1)m+r_b\)，所以第一条成立；第二条同理。上取整差还给出

\[
q-\ell_a\le K+1,\qquad q-\ell_b\le J+1.
\]

此时 \(\varepsilon\le2\)。即使实际只有一个额外项，也可以在式 (18) 中使用这个上界，保守支付 \(4q\)。于是

\[
\begin{aligned}
W
&\ge R_PN+p(L_{2a}+L_{a+b})+3\ell_a+\ell_b-4q\\
&\ge R_PN+(p-3)K+(p-1)J-4\\
&\ge R_PN+2p-8.
\end{aligned}
\tag{25}
\]

最后一步用 \(p\ge3\)，两个系数均非负。与式 (22) 完全相同，\(p\ge4\) 直接成立；\(p=3\) 时 \(R_P\ge1,N\ge2\) 补足缺额。

由此，没有左三次表达的分支全部闭合。

## 左幂链 \(2a,3a\) 的预算

设 \(Z=\{2a,3a\}\)。仍将有 primitive 对表达的右 Apéry 元素计入 \(d_2\)，其余额外项只可能是 \(4a\)，故 \(\varepsilon\in\{0,1\}\)。如果 \(4a\) 有二项表达，就计入 \(d_2\)，令 \(\varepsilon=0\)。

这里只为 \(2a\) 保留对 \(\{a,a\}\)，权重为 \(2\ell_a\)。即使 \(3a\) 也有二项表达，不使用它的额外保留容量仍然合法。式 (9)、(17) 给出

\[
\boxed{
W\ge R_PN+p(L_{2a}+L_{3a})+2\ell_a-q(2+\varepsilon).
}
\tag{26}
\]

写 \(a=Km+r_a\)，其中 \(K\ge1\)、\(0<r_a<m\)。一般都有

\[
L_{2a}\ge L_{3a}+K,\qquad
q-\ell_a\le K+1.
\tag{27}
\]

第一条是 \(\lceil x+y\rceil\ge\lceil x\rceil+\lfloor y\rfloor\)，不需要 conductor 整除 \(m\)。

若 \(\varepsilon=0\)，因为 \(L_{3a}\ge1\)，式 (26) 得

\[
\begin{aligned}
W
&\ge R_PN+p(L_{2a}+L_{3a})-2K-2\\
&\ge R_PN+(p-2)K+2p-2\ge0.
\end{aligned}
\tag{28}
\]

若 \(\varepsilon=1\)，则

\[
c\le4a<c+m.
\]

严格右端给出

\[
L_{2a}\ge2K,\qquad L_{3a}\ge K,
\tag{29}
\]

而左端给出

\[
q\le\left\lceil\frac{4a}{m}\right\rceil
=4K+\left\lceil\frac{4r_a}{m}\right\rceil\le4K+4.
\tag{30}
\]

于是

\[
\begin{aligned}
W
&\ge R_PN+3pK-2(K+1)-q\\
&\ge R_PN+3(p-2)K-6.
\end{aligned}
\tag{31}
\]

当 \(p\ge4\) 时右边非负。当 \(p=3\) 时，\(R_P\ge1\)，且 \(N\ge N_D\ge3K\)，因此右边至少为 \(6K-6\ge0\)。这也覆盖了最后一个分支，定理得证。

证明没有假设不同 Apéry 元素的分解互不碰撞；保留对的排除、右和值的单次计数，以及二项优先的分类正是处理这些碰撞的地方。

## 一般左分解元素数的误差恒等式

本节恢复任意数量 \(h\ge0\) 的左 Apéry 分解元素，仍假设 \(c>m\)。令 \(N_D\) 为它们的全部链长之和，\(N_P\) 为左 primitive 的链长之和，\(N=N_P+N_D\)，并保持 \(p=k+1\)。

每个右 Apéry decomposable 都可表示成“一个左 primitive 加一个非零左 Apéry 元素”：从 primitive 分解中抽出一个加项，其余部分是一个正真子分解，由式 (11) 在左侧。允许的表示对包括全部无序 primitive 对，以及全部“primitive、左分解元素”对。其总链权为

\[
\begin{aligned}
T
&=pN_P+hN_P+(p-1)N_D\\
&=pN+hN_P-N_D.
\end{aligned}
\tag{32}
\]

给每个不同的右 Apéry decomposable 选一个允许对，记数量为 \(d\)。令 \(U\ge0\) 为全部允许对的链权中未被这些选择使用的部分，\(V\ge0\) 为所选权重大于等于 \(q\) 的对的总超额，\(b\) 为权重等于 \(q-1\) 的异常对数。式 (6)、(7) 保证 \(b\le\rho\)，并有

\[
qd=T-U-V+b.
\]

此时 \(D=p+h+d\)。把以上等式代入 (5)，得到精确恒等式

\[
\boxed{
W=R_PN+N_D-h(N_P+q)+U+V+(\rho-b).
}
\tag{33}
\]

因此一般的粗下界为

\[
W\ge R_PN+N_D-h(N_P+q).
\tag{34}
\]

式 (34) 的右边未证明普遍非负。两个左分解元素的证明采用了更细的结构：排除已经用于左和值的 primitive 对，并单独控制所有非二项右值。若只保留全部允许对的总权重 \(T\)，这些共用限制会被丢掉。式 (33) 给出可继续研究的明确误差项，但不是一般 Wilf 的证明。

## 范围

定理直接推出其适用区域中的普通 Frobenius 双缺口预算。对 \(S\ne\mathbb N\)、\(F=c-1\)，若

\[
B_F=\{x\notin S:F-x\notin S\},
\]

则 \(|B_F|=c-2n\)，故 \(W\ge0\) 等价于 \(|B_F|\le(e-2)n\)。这里 \(x\) 取 \(\mathbb N\)，因 \(x\notin S\) 自动有 \(x\le F\)。本文没有控制此前局部覆盖误差的附加和 \(\sum_{x\in B_F}\delta_x\)，不推出 Frobenius 星树的强预算普遍成立。

与既有结果的关系也需明确。没有左三次表达、且没有非二项右值时，可以选择二次 Apéry 分解截面；若左侧存在只能用三项表达的元素，仅排除右侧高次值并不足以降为二次截面。低维及两左 primitive 已有本地证明。本文给出的是两个左分解元素强制的完整高次分类与直接链长预算，不声称已与所有既有充分条件完成严格范围比较。

## 固定核验与独立审查

从仓库根目录可运行：

```sh
uv run --no-project python research/wilf-conjecture/work/additive-two-composite-check.py
```

[固定脚本](additive-two-composite-check.py) 与 [机器记录](additive-two-composite-verification.json) 只处理四个预先声明的新半群。正式脚本运行一次，核验主体为 \(0.000443\) CPU 秒；本路线及子路线没有其他研究计算运行，也没有重复上一批的 13 个例子。

最终归档时仅删除脚本末尾多余的一个换行字节，解析后的 AST 完全相同，没有重跑数学主体。JSON 分别保存当前源码摘要与实际运行源码摘要；在当前文件末尾补回该换行，即精确恢复运行版本。所有计算结果与计时保持原记录。

成员判断分别由剩余类最短路和整数布尔闭包重建；程序再直接检查实际最小生成元、conductor、全部非零 Apéry 元素的所有 primitive 分解、所选及保留的二项对、各分支取整界，以及式 (33) 的恒等式。分解枚举没有预先施加次数至多四的截断，所以次数上界也接受了固定例核查。不存在参数扫描、随机抽样或 PF 树搜索。

| 实际最小生成元 | \(c\) | \(p\) | \(R_P\) | 非二项右值 \(E\) | \(W\) | 保留对下界 | 最后粗下界 |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| \(11,15,18,46,49,50,53\) | 44 | 3 | 4 | \(45,54\) | 47 | 41 | 34 |
| \(10,13,15,34,37,42\) | 33 | 3 | 3 | \(39,41\) | 27 | 16 | 16 |
| \(8,9,29,39\) | 32 | 3 | 1 | \(36\) | 12 | 10 | 4 |
| \(7,8,13,19\) | 26 | 4 | 0 | \(\varnothing\) | 26 | 10 | 8 |

第三个例子同时检验 \(p=3\) 与正的右 primitive 容量。第四个例子的 \(32=4\cdot8=13+19\) 同时有二项、四项表达，程序准确给出 \(\varepsilon=0\)。

一般粗式 (34) 在这两个例子中分别只有 \(-6\)、\(-17\)，而实际 \(W=12,26\)。这些负中间值原样保存在 JSON 中；式 (33) 的未用对链权及其他非负项准确补回差值。这说明保留全部允许对的总量会丢失本定理已经使用的结构，不是 Wilf 反例。

分类和全部预算先由协作子路线及其独立子审检查，再由负责人全文独立核对，并经 [独立全文审查](review-additive-two-composite.md) 通过。审查明确区分了左侧三次表达、右值是否有二项表达及低维端点；期间发现的一处二次截面范围比较措辞已收紧，不影响定理或预算。独立审查是纯纸面推导，不冒领上述四个例子的独立重跑。

固定核验仅用于查错。任意 conductor 的结论由正文完整证明及明确列出的已证端点承担；\(h\ge3\) 的一般区域和附加局部误差预算仍未闭合。
