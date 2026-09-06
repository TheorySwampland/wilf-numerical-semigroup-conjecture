# 混合分解的联合支持容量

记录日期：2026-09-06。本批完整重读 [探索入口](../ENTRY.md)，从 [实际和值的保留容量](additive-capacity.md) 出发，研究出现真实混合左三次后的交换森林与全局缺额。全文及独立子审均为纸笔工作，本批没有数学程序执行、参数扫描、联网或 Git 操作，也没有读取其他研究单元。

本文得到一个适用于一般半群的支持下界。它把左纤维的多父容量、右纤维的交换容量与非 Apéry 纤维的整份保留联合起来；每个左 composite 只需知道哪些实际 primitive 能从它减去。一个推论把旧充分条件 \(R_P\ge h\) 改进为

\[
R_P\ge\sum_{z\in Z}\frac1{|\operatorname{Supp}(z)|}.
\]

同时给出四生成元无限族，证明即使把**全部右与非 Apéry 交换森林**都计入，其容量仍可能比原缺额少一个二次增长量。该族的大量非 Apéry 对是交换图的孤立顶点，森林秩看不见它们；新的联合支持下界则能直接证明该族 \(t\ge6\) 时的 Wilf 不等式，不依赖低嵌入维数结论。

这些是一般 Wilf 问题的部分进展。支持下界自身并非总为非负，文中的真实 \(t=4,5\) 端点已给出负下界，因此它单独不足以证明一般 Wilf 不等式。本文也没有把普通 Wilf 结论扩张为附加 PF 树误差的支付，不作文献新颖性判断。

## 原缺额与实际支持

沿用 [全部左父对预算](left-parent-budget.md) 的记号。设 \(c>m\)，令 \(P\) 为全部最小生成元集，并记

\[
A=\operatorname{Ap}(S,m),\qquad
P_L^*=(P\cap[0,c))\setminus\{m\},\qquad |P_L^*|=p-1,
\]

\[
Z=(A\cap[1,c))\setminus P,\qquad h=|Z|,
\qquad R=R_P=|P\cap[c,c+m)|,
\]

\[
q=\left\lceil\frac cm\right\rceil,\qquad \rho=qm-c,
\qquad \lambda(x)=\left\lceil\frac{c-x}{m}\right\rceil,
\]

\[
N_P=\sum_{a\in P_L^*}\lambda(a),\qquad
N_D=\sum_{z\in Z}\lambda(z),\qquad
n=q+N_P+N_D,\qquad e=p+R,\qquad W=en-c.
\]

允许对池 \(\mathcal P\) 包括无序 PP 对，允许对角，以及角色不同的 PD 对 \((b,z)\in P_L^*\times Z\)。每对的权为两端链长之和。对实际和值 \(w\)，记其允许对纤维为 \(\mathcal P_w\)，总权为 \(T_w\)，最大单对权为 \(M_w\)，并记

\[
k_w=\left\lceil\frac{2c-w}{m}\right\rceil.
\]

同一纤维中每对的权属于 \(\{k_w,k_w+1\}\)。由于两个端点均小于 \(c\)，所有非空允许纤维都满足 \(k_w\ge1\)。

记右 Apéry composite 集为 \(\mathcal R\)。前稿定义的选择无关保留量为

\[
\Omega=\sum_{w\notin A}T_w
+\sum_{w\in\mathcal R}(T_w-M_w).
\tag{1}
\]

若 \(r_w=|\mathcal P_w|\)，全部左父对扣除每个左 composite 的一份最低基准后，精确满足

\[
E_{\rm par}+H_{\rm round}
=\sum_{w\in Z}\bigl(T_w-q-\lambda(w)+1\bigr).
\tag{2}
\]

因此已有精确余量给出

\[
\boxed{
W\ge(R-h)N_P+(R+2)N_D-h
 +E_{\rm par}+H_{\rm round}+\Omega.
}
\tag{3}
\]

这里仅丢掉右选对超额与异常尾窗的非负项。原待付缺额是

\[
\Delta=(h-R)N_P+h-(R+2)N_D
-E_{\rm par}-H_{\rm round}.
\tag{4}
\]

对每个 \(z\in Z\)，定义它的**全部实际 primitive 支持**

\[
\operatorname{Supp}(z)=\{a\in P_L^*:z-a\in S\},
\qquad t_z=|\operatorname{Supp}(z)|\ge1.
\tag{5}
\]

因为 \(z\) 是 composite，而 \(a\) 是 primitive，\(z-a\) 必为正数。Apéry 因子闭性保证它也在左 Apéry 中。故式 (5) 恰收集至少在一份实际 primitive 分解中出现的根，不是选定一份 normal form 的支撑；不同表达的支持可以在这里合并。

## 从支持大小到纤维森林秩

对任意实际和值 \(w\)，以其 PD 表示为顶点。两个不同顶点 \((a,w-a)\)、\((b,w-b)\) 相连，当且仅当存在正交换核

\[
x=w-a-b\in S\setminus\{0\},
\qquad a+x,b+x\in Z.
\]

记所得图为 \(\Gamma_w\)。这就是前稿的实际交换图；本文也在非 Apéry 和上使用同一定义，便于准确比较森林容量。

**引理 1。** 若 \(w=b+z\in A\)，其中 \((b,z)\) 是 PD 对，则该顶点所在分量至少有

\[
s_{b,z}=|\operatorname{Supp}(z)\cup\{b\}|
\tag{6}
\]

个顶点。

**证明。** 对每个 \(a\in\operatorname{Supp}(z)\)，有正值 \(z-a\in S\)。又

\[
w-a=b+(z-a)
\]

是 composite。它是 Apéry 值 \(w\) 的正真因子，所以仍为 Apéry；若 \(w\) 在右窗口，则减去正 primitive 后小于 \(c\)，若 \(w\) 已在左侧则更直接。因此 \(w-a\in Z\)，对应的 PD 顶点确实存在。

当 \(a\ne b\) 时，正核 \(z-a\) 给出连接顶点 \(b\) 与 \(a\) 的交换边。故所有式 (6) 中的不同 primitive 方向属于同一分量。不同根对应不同实际 PD 对，不会按分解词重复计数。证毕。

令

\[
\theta_{b,z}=1-\frac1{s_{b,z}}.
\tag{7}
\]

若 \(b\in\operatorname{Supp}(z)\)，则 \(\theta_{b,z}=(t_z-1)/t_z\)；否则它为 \(t_z/(t_z+1)\)。

一个含 \(v\) 个顶点的连通分量有森林秩 \(v-1\)。引理 1 给出其中每个 PD 顶点的 \(s_{b,z}\le v\)，因此

\[
\sum_{(b,z)\text{ 在该分量}}\theta_{b,z}
\le v\left(1-\frac1v\right)=v-1.
\]

对分量求和，得到

\[
\boxed{
\operatorname{rank}\Gamma_w
\ge\sum_{\substack{(b,z)\in P_L^*\times Z\\b+z=w}}
\theta_{b,z}
\qquad(w\in A).
}
\tag{8}
\]

此处的分数是对分量秩的合法分配。三角形的三个顶点各分到至多 \(2/3\)，总量至多二；没有把三条交换边当成三份独立容量。

当 \(w\in A\) 时，也可以从全部分解理解这个图。每个至少三项的 primitive 表达，其不同支持方向在 \(\Gamma_w\) 中构成团；分量由这些团沿共同 primitive 方向连接得到。PP 表达不形成 PD 顶点，且不能与另一份不同表达共享一个 primitive，否则消去它后会把剩余 primitive 分解。因此 PP 的存在不会破坏式 (8)，它只会给完整允许池增加容量。

## 联合支持下界

**定理 2。** 对一般数值半群，定义

\[
\mathcal B_{\rm supp}
=\sum_{z\in Z}\sum_{b\in P_L^*}
\left(1-\frac1{|\operatorname{Supp}(z)\cup\{b\}|}\right)
\left\lceil\frac{2c-b-z}{m}\right\rceil.
\tag{9}
\]

则

\[
\boxed{
E_{\rm par}+H_{\rm round}+\Omega\ge\mathcal B_{\rm supp}.
}
\tag{10}
\]

从而

\[
\boxed{
W\ge(R-h)N_P+(R+2)N_D-h+\mathcal B_{\rm supp}.
}
\tag{11}
\]

**证明。** 按实际和值分三类计数。

若 \(w\in Z\)，写 \(\ell_w=q+\lambda(w)-1\)。由 \(c=qm-\rho\) 及一次上取整，

\[
k_w=q+\left\lceil\frac{c-w-\rho}{m}\right\rceil
\ge q+\lambda(w)-1=\ell_w.
\]

故

\[
T_w-\ell_w\ge(r_w-1)k_w
\ge k_w\operatorname{rank}\Gamma_w
\ge k_w\sum_{b+z=w}\theta_{b,z}.
\]

第二步有效，因为 \(\Gamma_w\) 的顶点只是允许对的一部分；若图非空，秩至多顶点数减一，若为空则秩为零。左纤维的这份容量由式 (2) 支付，不能再算进 \(\Omega\)。

若 \(w\in\mathcal R\)，删去一个最大权对后至少保留 \(r_w-1\) 对，所以

\[
T_w-M_w\ge(r_w-1)k_w
\ge k_w\operatorname{rank}\Gamma_w
\ge k_w\sum_{b+z=w}\theta_{b,z}.
\]

若 \(w\notin A\)，全纤维都保留。由于 \(0\le\theta_{b,z}\le1\)，且每对权至少为 \(k_w\)，直接有

\[
T_w\ge k_w\sum_{b+z=w}\theta_{b,z}.
\]

这一步不要求非 Apéry 纤维有交换边；孤立 PD 对也能支付。三类和值互不相交，每个实际 PD 对只出现在一项中。联合式 (1)、(2)、(8) 即得式 (10)，再代入式 (3) 得式 (11)。证毕。

这个下界没有把 \(\Omega\) 单独替换为右侧，也没有声称每个 \(\theta\) 都来自非左森林。左内部交换必须由左多父容量支付；非 Apéry 孤立对则由原未用池直接支付。联合三处容量正是式 (10) 的要点。

## 支持倒数的充分条件

记

\[
J_{\rm supp}=\sum_{z\in Z}\frac1{t_z},
\qquad
F_{\rm supp}=\sum_{z\in Z}\left(1-\frac1{t_z}\right)(\lambda(z)-1).
\]

由 \(\theta_{b,z}\ge1-1/t_z\)、\(k_{b+z}\ge\lambda(b)+\lambda(z)-1\)，且这些量非负，得到

\[
\mathcal B_{\rm supp}
\ge(h-J_{\rm supp})N_P+(p-1)F_{\rm supp}.
\tag{12}
\]

因此

\[
\boxed{
W\ge(R-J_{\rm supp})N_P+(R+2)N_D-h
 +(p-1)F_{\rm supp}.
}
\tag{13}
\]

**推论 3。** 若

\[
\boxed{R\ge J_{\rm supp},}
\tag{14}
\]

则 \(W\ge(R+1)h\ge0\)。若每个 \(z\) 都有 \(t_z\ge s\)，较简单的条件 \(R\ge h/s\) 也足够。

证明只需在式 (13) 中使用 \(N_D\ge h\)、\(F_{\rm supp}\ge0\)。由于 \(J_{\rm supp}\le h\)，这确实包含旧 \(R\ge h\) 条件。\(h=0\) 时按空和理解，式 (13) 仍有效。\(S=\mathbb N\) 与普通半群 \(c=m\) 另有 \(W=0\)，不代入不适用的左 primitive 记号。

式 (12) 不是必须采用的简化。它会丢掉 \(b\notin\operatorname{Supp}(z)\) 时的额外系数；特别在 \(R=0,h>0\) 时，式 (14) 不可能成立，而完整式 (11) 仍可能有效。下面的无限族正展示这一点。

一个固定纸面例说明式 (14) 严格改善旧阈值。取

\[
S=\langle16,33,36\rangle\cup[110,\infty).
\]

其左 Apéry 集恰为 \(0\) 及 \(33,36\) 的全部一至三次单项式：三次及以下的余数 \(i+4j\)、\(i+j\le3\) 互异且小于十六，实际值都不超过 \(108\)；四次及以上的值至少为 \(132>110+16\)。\(109\) 的余数十三不在这些单项式中，故 conductor 确为 \(110\)。其余六个 Apéry 基点位于右窗口，且不可能分解，因为一至三次值已在左侧，四次值又越过窗口。因此

\[
p=3,\quad R=6,\quad h=7,\quad
J_{\rm supp}=4+\frac32=\frac{11}{2}<6<7.
\]

四个纯二、三次 composite 各只有一个支持根，三个混合 composite 各有两个。这里已有真实混合左三次 \(2\cdot33+36=102\)。直接链数为 \(q=7,N_P=10,N_D=13,n=30,e=9,W=160\)。该例只说明新旧两个阈值的严格差别，没有声称它不在其他既有充分区域内。

## 森林单独支付的四生成元反例族

以下反驳的是一个自然加强：保留所有左父对之后，能否仅用全部非左纤维的交换森林支付式 (4) 的缺额？这不是 Wilf 反例。

对任意整数 \(t\ge4\)，设

\[
m=2t+1,\qquad a=m+1,\qquad b=m+2,
\qquad d=tm-2,
\]

\[
S_t=\langle m,a,b,d\rangle.
\tag{15}
\]

用 \(d\) 表示第四生成元，避免与 genus 或 conductor 混淆。

### 实际 Apéry 与 conductor

先看 \(T_t=\langle m,a,b\rangle\)。它满足

\[
2a=m+b.
\tag{16}
\]

故任何含两个 \(a\) 的表达都能减去一个 \(m\)，不会成为 Apéry 表达。对余数 \(0\le r<m\)，取

\[
w_r=\left\lceil\frac r2\right\rceil m+r.
\tag{17}
\]

偶数 \(r=2j\) 对应 \(jb\)，奇数 \(r=2j+1\) 对应 \(a+jb\)。它确为该剩余类最小值：任意非 \(m\) 表达 \(ia+jb\) 的剩余增量是 \(i+2j=r+km\)，其中 \(k\ge0\)，其项数至少为 \(\lceil(r+km)/2\rceil\ge\lceil r/2\rceil\)。因此其实际值至少为式 (17)。

式 (17) 的最大值是 \(tb=tm+m-1\)，所以 \(c(T_t)=tm\)。\(d=tm-2\) 的余数为 \(2t-1\)，而该剩余类的旧 Apéry 值是

\[
a+(t-1)b=tm+m-2=d+m.
\]

因此 \(d\) 是旧缺口。又 \(d+m>tm\)，所以向 \(T_t\) 加入 \(d\) 后，任何新出现的正延伸已经在旧 conductor 以上，得到

\[
S_t=T_t\cup\{d\}.
\]

旧缺口 \(tm-1\) 仍然保留，故 \(c(S_t)=tm\)。新的 Apéry 集只把 \(d+m\) 降为 \(d\)：

\[
A=\{jb:0\le j\le t\}
\ \dot\cup\ \{a+jb:0\le j\le t-2\}
\ \dot\cup\ \{d\}.
\tag{18}
\]

\(m,a,b\) 都小于 \(2m\)，因而仍为 primitive；\(d\) 是 \(T_t\) 的缺口，也必为 primitive。故 \(e=p=4,R=0\)。右 Apéry 只有一个值 \(tb\)，它是 composite。特别地，这个族不靠新增右 primitive 来支付预算。

### 左链与多父权

左 composite 集为不交的两条链

\[
Z=\{jb:2\le j\le t-1\}
\ \dot\cup\ \{a+jb:1\le j\le t-2\}.
\tag{19}
\]

由 \(c=tm\)，有

\[
q=t,\quad\rho=0,\quad
\lambda(a)=\lambda(b)=t-1,\quad\lambda(d)=1,
\]

\[
\lambda(jb)=t-j,\qquad
\lambda(a+jb)=t-j-1.
\]

直接求和得到

\[
h=2t-4,\quad N_P=2t-1,\quad
N_D=(t-2)(t-1),\quad n=t^2+1,
\]

\[
W=4(t^2+1)-t(2t+1)=2t^2-t+4.
\tag{20}
\]

每个左 Apéry 表达至多含一个 \(a\)，也不能含大于全部左 composite 的 \(d\)。因此左父对可完整列成：

* \(2b\) 的 PP 父对 \(\{b,b\}\)，以及 \(jb\)、\(3\le j\le t-1\) 的唯一 PD 父对 \(\{b,(j-1)b\}\)。
* \(a+b\) 的 PP 父对 \(\{a,b\}\)，以及 \(a+jb\)、\(2\le j\le t-2\) 的两个 PD 父对 \(\{a,jb\}\)、\(\{b,a+(j-1)b\}\)。

第一组总权为 \((t-2)(3t-1)/2\)，第二组总权为 \(3(t-2)(t-1)-2\)。后者的首点 \(a+b\) 只有一个 PP 父对，不能按后续两份 PD 父对的形式计算。故

\[
Q_L=\frac{9t^2-25t+10}{2}.
\tag{21}
\]

额外父对只出现在第二组的 \(j\ge2\) 部分；每个左父对的取整补偿恰为一。因此

\[
E_{\rm par}=\frac{(t-3)(3t-4)}2,
\qquad H_{\rm round}=3t-7.
\tag{22}
\]

也可从 \(Q_L=h(q-1)+N_D+E_{\rm par}+H_{\rm round}\) 直接检查这两个量的和。式 (4) 的精确缺额为

\[
\boxed{\Delta=\frac{t^2+3t-6}{2}>0.}
\tag{23}
\]

该族确实已经离开非环父图两两相交的区域：\(a+2b\in Z\)，于是 \(\{a,2b\}\) 与 \(\{b,a+b\}\) 是两条不交的实际非环左父边。

### 全部非左森林只有一条边

右 Apéry 值 \(tb\) 有且仅有两个允许对：

\[
\{a,d\}\quad\text{是 PP},\qquad
\{b,(t-1)b\}\quad\text{是 PD}.
\]

两对权均为 \(t\)。右交换图只有一个 PD 顶点，故其森林秩为零，但完整纤维仍保留权 \(t\)。PP 不应被误画成第二个 PD 交换顶点。

旧值 \(d+m=a+(t-1)b\) 现为非 Apéry，因为减去 \(m\) 得到新增生成元 \(d\)。它的 PD 表示恰为

\[
\{a,(t-1)b\},\qquad
\{b,a+(t-2)b\}.
\]

两顶点由正核 \((t-2)b\) 相连，两对权均为 \(t\)。这是唯一的非左交换边。

其余非 Apéry PD 对可以完整列为：

* \(\{a,a+jb\}\)，\(1\le j\le t-2\)。由式 (16)，其和能减去 \(m\)；每个纤维只有这一 PD 顶点。
* \(\{d,z\}\)，\(z\in Z\)。其实际和值至少为 \(c+2m+1\)，而所有只用根 \(a,b\) 与 \(Z\) 的 PD 和都不超过 \(c+m-1\)。这些高和值彼此不同，因此也是单点纤维。

第一组的纤维不会合并：它们按 \(j\) 严格增长；若出现根 \(b\) 的同值 PD 表示，余部将含两个 \(a\)，由式 (16) 不在 Apéry 中。两组又由数值区间分开。于是，全部右与非 Apéry 纤维的交换森林总秩恰为一，最大森林权恰为 \(t\)。

因此

\[
\boxed{
\Delta-\text{全部非左森林权}
=\frac{(t+3)(t-2)}2>0.
}
\tag{24}
\]

右 PP 所带来的额外保留权也恰为 \(t\)。即便另加这份容量，遗漏仍为

\[
\Delta-2t=\frac{(t-3)(t+2)}2>0.
\]

特别地，不存在一个与 \(t\) 无关的常数倍森林权，能普遍支付这些精确缺额。问题不只是同一纤维的交换环太多；这里多数未用容量处于完全没有交换边的纤维中。这不反驳前稿的森林不等式，因为该式另外保留了全部非 Apéry 对权；反例指出的是这份整池不能删除后只留下森林。

### 未用池的完整核对

非 Apéry 的 PP 对恰为 \(\{a,a\},\{b,d\},\{d,d\}\)，总权为 \(3t\)。上述第一组孤立 PD 总权为 \(3(t-2)(t-1)/2\)，第二组为

\[
\sum_{z\in Z}(1+\lambda(z))=h+N_D=(t-2)(t+1).
\]

唯一两点非 Apéry 纤维再贡献 \(2t\)。因此

\[
\Omega_0:=\sum_{w\notin A}T_w
=\frac{5t^2-t+2}{2},
\qquad
\Omega=\Omega_0+t.
\tag{25}
\]

右选对权恰为 \(q\)，且 \(\rho=0\)，故没有被删去的右超额或尾窗项；准确恢复

\[
W=\Omega-\Delta=2t^2-t+4.
\]

这独立核对了缺额符号、PP／PD 分类、第四生成元及全部未用对，没有把森林下界的失败误认为 Wilf 失败。

## 联合支持界在该族上的实际作用

式 (19) 中纯链的支持恰为 \(\{b\}\)，混合链的支持恰为 \(\{a,b\}\)。式 (16) 排除含两个 \(a\) 的 Apéry 表达，\(d=c-2\) 又大于全部左 composite，故这里使用的是全部实际支持，不是人为删去其他表达。

对纯值 \(z=jb\)、\(2\le j\le t-1\)，根 \(b\) 的系数为零，根 \(a,d\) 的系数均为 \(1/2\)。其所需取整值为

\[
k_{a+jb}=2t-j-1,\qquad k_{d+jb}=t-j.
\]

故纯链对 \(\mathcal B_{\rm supp}\) 的总贡献为

\[
\sum_{j=2}^{t-1}\frac{(2t-j-1)+(t-j)}2
=(t-2)(t-1).
\]

对混合值 \(z=a+jb\)、\(1\le j\le t-2\)，根 \(a,b\) 的系数为 \(1/2\)，根 \(d\) 的系数为 \(2/3\)，并有

\[
k_{a+z}=k_{b+z}=2t-j-2,\qquad
k_{d+z}=t-j-1.
\]

所以混合链总贡献为

\[
\sum_{j=1}^{t-2}\left(2t-j-2+\frac23(t-j-1)\right)
=\frac{11}{6}(t-2)(t-1).
\]

这些 \(d+z\) 的取整值比实际对权少一，已经保留该进位损失，不能将 \(k_{d+z}\) 偷换为 \(\lambda(d)+\lambda(z)\)。联合得到

\[
\boxed{\mathcal B_{\rm supp}=\frac{17}{6}(t-2)(t-1).}
\tag{26}
\]

式 (11) 中不含额外容量的基项为 \(-2(t-2)(t+1)\)，从而

\[
\boxed{
W\ge\frac{(t-2)(5t-29)}6\ge0
\qquad(t\ge6).
}
\tag{27}
\]

因此同一族既反驳纯非左森林支付，又实际检验了联合支持界的用途。\(t=4,5\) 时式 (11) 的完整支持下界，即式 (27)，分别为 \(-3,-2\)，而真实式 (20) 分别为 \(32,49\)。所以这两个端点反驳的是“该下界普遍非负”的加强，并不是 Wilf 反例；它们不影响式 (24) 对全部 \(t\ge4\) 的森林反例结论。

## 证据与剩余缺口

支持引理、联合式 (10)、倒数阈值，以及四生成元族的实际 Apéry、全部允许纤维、森林秩与支持取整和，均已经过独立纸笔复核。本批数学执行次数为零，没有新增核验脚本或计算 JSON；所有族公式都有正文中的符号证明。

新的桥梁是：由每个 \(z\) 的实际支持规模，给各 Apéry 纤维的交换分量一个局部可计算的秩下界，再把左多父容量与非 Apéry 整池同时纳入。仅用非左森林秩不能替代这三处联合预算，四生成元族给出了明确的二次缺口。

式 (11) 单独不足以覆盖全部半群：真实 \(t=4,5\) 端点已经否定其右边普遍非负的候选。因此后续需要从尚未计入的左、右或非 Apéry 容量补回不足，或采用更精确的权重分配，不能再把同一式的普遍非负当作待证结论。式 (14) 仍只是充分条件；\(R=0\) 时完整式 (9) 虽比该简化有效，也仍需要这种额外补偿。
