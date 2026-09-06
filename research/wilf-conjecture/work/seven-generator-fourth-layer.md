# 七生成元 primitive conductor 的第四层支付

记录日期：2026-09-07。本文完整重读 [探索入口](../ENTRY.md)，继续第27批已经归档的 [七生成元有限窗口](seven-generator-primitive-window.md)。本稿只处理其中唯一右 primitive 的第四层，并保留同一预研中得到的实际左链加强。作者与唯一理论子任务全部采用纸面推导；没有运行数学程序、参数或形状扫描，没有研究联网或 Git 操作。本路线只新增此稿，不修改上一批证明或主文。

设 \(T\) 为数值半群，\(m,c,e\) 分别为 multiplicity、conductor 和嵌入维数，\(P\) 为最小生成元集，记

\[
n=|T\cap[0,c)|,\qquad W=en-c,\qquad q=\lceil c/m\rceil,\qquad
R=|(P\setminus\{m\})\cap[c,c+m)|.
\]

右 primitive 数 \(R\) 不计 multiplicity。

**定理 1：第四层严格支付。** 若 \(e=7\)、\(c>m\) 为 primitive、\(R=1\) 且 \(q=4\)，则

\[
\boxed{W=7n-c\ge1.}
\tag{1}
\]

证明覆盖全部四次层，包括任意混合四次族及 \(W=0\) 的反设。只有一个四次支持轴时，证明从该四次点的真实边界质量中去掉一单位；不要求该点是最大 Apéry 值。

**定理 2：更新后的必要窗口。** 若 \(e=7\)、\(c>m\) 为 primitive，并反设 \(W=-k\le0\)，其中 \(k\in\mathbb Z_{\ge0}\)，则

\[
\boxed{
R=1,\qquad 5\le q\le13,\qquad n\ge2q+2,\qquad
c+\frac{6mk}{m-7}\le14m-21-\frac{42}{m-7}.
}
\tag{2}
\]

原 multiplicity 还必须在下表相应区间内。

| \(q\) | \(m\) 的必要下界 | \(m\) 的必要上界 |
| --- | ---: | ---: |
| 5 | 19 | 253 |
| 6 | 17 | 463 |
| 7 | 17 | 793 |
| 8 | 16 | 1288 |
| 9 | 16 | 140 |
| 10 | 16 | 50 |
| 11 | 16 | 32 |
| 12 | 16 | 25 |
| 13 | 16 | 21 |

第27批已证明全部 \(R\ge2\) 严格支付、\(R=1\) 的第二和第三层排除以及 \(q\le13\) 与表中上界。本稿新增第四层的完整排除及表中下界。九层参数仍是必要域；没有证明其中存在真实非正半群，也没有完成域内排除。一般七生成元及一般 Wilf 猜想仍未解决。

## 原 Apéry 截面与保留顶部

本节固定 \(e=7,c>m\) 为 primitive，且 \(R=1\)。唯一右 primitive 就是 \(c\)，其余五个非 multiplicity primitive 记为 \(a_1,\ldots,a_5\)，均满足 \(m+1\le a_i<c\)。

每个非 multiplicity primitive 属于原 \(\operatorname{Ap}(T,m)\)：否则从该 primitive 减去 \(m\) 仍在 \(T\)，与其不可分解性矛盾。不同 primitive 的原模标签互异，因此 \(e\le m\)。

每个 Apéry 值都只需使用六个非 multiplicity primitive 分解。对每个值取字典序最小分解，得到完整 canonical 集 \(B\subseteq\mathbb N^6\)。其任一除子的值仍在 Apéry 集；若该除子有更小的同值分解，用它替换会使原分解更小。因此 \(B\) 下闭，实际值与模 \(m\) 标签都单射，并且

\[
\boxed{
\operatorname{wt}(B)=\operatorname{Ap}(T,m),\qquad
|B|=m,\qquad \max\operatorname{Ap}(T,m)=M:=c+m-1.
}
\tag{3}
\]

最大值的最后一个等式也可直接验证：\(c-1\notin T\) 而 \(c+m-1\in T\)，故 \(c+m-1\) 在 Apéry 集；任何 \(w\ge c+m\) 都有 \(w-m\in T\)，不能再属于 Apéry 集。

右轴 \(c\) 不可能和任何非 multiplicity 因子共同出现在 \(B\) 中，因为相应值至少为 \(c+m+1>M\)。它只以孤立单位点出现。删去这个单位及其坐标，得到

\[
\boxed{
C\subseteq\mathbb N^5,\qquad N:=|C|=m-1,\qquad
0,e_1,\ldots,e_5\in C,\qquad
\max\operatorname{wt}(C)=M.
}
\tag{4}
\]

这里 \(C\) 仍下闭，仍使用原模 \(m\) 的单射标签。由于被删的 \(c<M\)，真实顶部 \(M\) 保留；没有把 \(C\) 看作模 \(m-1\) 的新 Apéry 集。

若 \(m=7\)，零剩余类本身就贡献 \(q\) 个左元素。primitive \(c>m\) 不可能是 \(m\) 的倍数，因此 \(W\ge7q-c\ge1\)。任何非正反设均可固定 \(m\ge8\)，并写成

\[
\boxed{
c=(q-1)m+\varepsilon,\qquad
2\le\varepsilon\le m-1,\qquad q\ge2.
}
\tag{5}
\]

其中 \(\varepsilon=1\) 会使 Frobenius 数 \(c-1=(q-1)m\) 属于 \(T\)，而 \(\varepsilon=m\) 会使 primitive \(c\) 成为 \(m\) 的非平凡倍数。

## 原左链与准确矩

对原 Apéry 值 \(w\)，定义实际左链长

\[
\boxed{
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil\ge0,\qquad
n=\sum_{w\in\operatorname{Ap}(T,m)}\ell(w)
=\sum_{y\in C}\ell(\operatorname{wt}(y)).
}
\tag{6}
\]

最后一个等号使用被删点 \(c\) 的链长为零。以 \([z]_m\) 表示最小非负余数，则 \(m\ell(w)=c-w+[w-c]_m\)。完整原 Apéry 集的余数和是 \(m(m-1)/2\)，而删点值恰为 \(c\)，所以

\[
\boxed{
\Sigma_C:=\sum_{y\in C}\operatorname{wt}(y)
=(m-1)c-mn+\frac{m(m-1)}2.
}
\tag{7}
\]

给上升边 \(y\to y+e_i\) 权重 \(y_i+1\)，并记缺失上升边的总权为

\[
b(y)=\sum_{\substack{1\le i\le5\\y+e_i\notin C}}(y_i+1).
\]

全部出权为 \(|y|+5\)，内部入权为 \(|y|\)。相减得到

\[
\boxed{E:=\sum_{y\in C}b(y)=5(m-1).}
\tag{8}
\]

对于终点 \(x\)，内部入边在起点的加权值和为 \(\sum_i x_i(\operatorname{wt}(x)-a_i)=(|x|-1)\operatorname{wt}(x)\)。从所有出边的一阶矩中减去内部项，得到 \(\sum_C b(y)\operatorname{wt}(y)=6\Sigma_C\)。因此真实亏损是

\[
\boxed{
D:=\sum_{y\in C}b(y)\bigl(M-\operatorname{wt}(y)\bigr)
=5(m-1)M-6\Sigma_C.
}
\tag{9}
\]

代入式 (7) 与 \(W=7n-c\)，准确得到

\[
\boxed{
7D=6mW-(m-7)c+14m^2-49m+35.
}
\tag{10}
\]

在非正反设 \(W=-k\le0\) 下，\(c=7n+k\)，所以式 (10) 进一步成为

\[
\boxed{
\begin{aligned}
D&=2m^2-7m+5-(m-7)n-(m-1)k,\\
(m-7)n+D&\le2m^2-7m+5.
\end{aligned}
}
\tag{11}
\]

式 (11) 保留同一个实际 \(n\)、原模 \(m\) 和真实顶部 \(M\)。后面的链下界与容量下界都进入这一条准确矩。

## 实际整数位置的容量

由于每个轴权重至少为 \(m+1\)，而 \(M\le qm+m-1\)，次数至少 \(q+1\) 的点会有权重至少 \((q+1)(m+1)>M\)。因此实际最高次数 \(h\) 满足 \(h\le q\)。

对次数 \(t\ge1\) 的点，选一条从零点到它的祖先路径。路径有 \(t+1\) 点，恰含一个单位；其余四个单位不在路径上，故 \(t+5\le N\)。零点的边界质量也至多五。因此

\[
\boxed{
h\le q,\qquad b(y)\le\min(|y|+5,N)\le\min(h+5,N).
}
\tag{12}
\]

不同点的整数位置 \(z_y=M-\operatorname{wt}(y)\) 非负且互异。若在这些位置上保留整数质量 \(0\le\beta_y\le b(y)\)，总质量为 \(E_\beta\)，且每处 \(\beta_y\le B_0\)，其中 \(B_0\in\mathbb Z_{>0}\)，则 \(D\ge\sum_y\beta_yz_y\)。作整数除法 \(E_\beta=B_0a+s_0\)，其中 \(a\ge0\)、\(0\le s_0<B_0\)。将高位置的一单位质量移到未填满的低位置，会减小该和；依次填满低位置给出

\[
\boxed{
\begin{aligned}
D&\ge\Phi(E_\beta,B_0)
:=\frac{B_0a(a-1)}2+s_0a\\
&=\frac{E_\beta(E_\beta-B_0)}{2B_0}
+\frac{s_0(B_0-s_0)}{2B_0}
\ge\frac{E_\beta(E_\beta-B_0)}{2B_0}.
\end{aligned}
}
\tag{13}
\]

这里允许实际位置有缺口；缺口只会加强下界。也允许先删去某一真实位置的部分质量，因为其成本非负。没有断言任何最大容量分布能够在原半群中同时实现。

特别地，不删质量并取 \(B_0=N\)，总质量 \(E=5N\) 恰填满五个位置。结合式 (10)，在 \(W=-k\le0,m>7\) 下得到

\[
\boxed{
D\ge10(m-1),\qquad
c+\frac{6mk}{m-7}\le14m-21-\frac{42}{m-7}.
}
\tag{14}
\]

这也在本稿中重新给出了定理 2 的 conductor 上界。

## 同一截面的影子链

若 \(\beta\le\alpha\in C\)，次数差为 \(j\ge1\)，则

\[
\boxed{
\operatorname{wt}(\beta)\le M-j(m+1)<c-(j-1)m,
\qquad \ell(\operatorname{wt}(\beta))\ge j.
}
\tag{15}
\]

令 \(F_j=\{\alpha\in C:|\alpha|=j\}\)。一个 \(j\) 次点族若只使用 \(d_0\) 个轴，其每个点收到总权 \(j\)，直接影子中每点的总出权至多 \(j+d_0-1\)。所以

\[
\boxed{
j|F_j|\le(j+d_0-1)|\partial F_j|.
}
\tag{16}
\]

后面每个 \(d_0\) 都来自同一个点族的实际支持，不把五个轴的最坏影子率同时套给不使用全部轴的点族。

以后固定 \(q=4\)。由式 (12)，\(C\) 的次数至多四。记二、三、四次层的大小为 \(v,u,t\)。令 \(\mathcal P\) 为有平方 \(2e_i\in F_2\) 的轴集合，\(p=|\mathcal P|\)；令 \(\mathcal S_3\) 为 \(F_3\) 的支持，并记 \(s=|\mathcal P\cup\mathcal S_3|\)。四次层支持数记为 \(r\)，其二次、三次影子大小记为 \(v_4,u_4\)，三次层的二次影子大小记为 \(v_3\)。令 \(E_0\) 为交叉二次点数，则

\[
\boxed{
m=7+p+E_0+u+t,\qquad
E_0\le10,\qquad p\le s\le5,\qquad r\le s.
}
\tag{17}
\]

这里 \(m=7+v+u+t\) 中的七来自完整原截面的零点和六个单位；它不是更换后的模数。

若 \(2e_i\in C\)，则 \(2a_i\le M\)。由于 \(c>3m\)，有 \(c-a_i\ge(c-m+1)/2>m\)，该根至少有两条左链。三次活跃根也由式 (15) 至少有两条链。这两类根取并集，恰以 \(s\) 领取第二条链。

四次支持属于三次支持，因而 \(r\) 领取这些根的第三条链。三次二影和四次二影分别领取二次点的第一、第二条链；四次三影领取三次点的第一条链。四次二影包含于三次二影，全部计数使用同一个 \(C\)。加上零列的四条链和五根各一条基线，得到

\[
\boxed{n\ge9+s+r+v_3+v_4+u_4.}
\tag{18}
\]

由式 (16)，三次点族使用至多 \(s\) 轴，四次点族使用 \(r\) 轴，因此

\[
\boxed{
3u\le(s+2)v_3,\qquad
4t\le(r+3)u_4,\qquad
v_3\le\frac{s(s+1)}2,\qquad
u\le\binom{s+2}{3}.
}
\tag{19}
\]

## 至少两个四次支持轴

由式 (17)—式 (19)，有

\[
\boxed{
7n-4m\ge
-5+3s+7r+7v_4+\frac{13-4s}{3}v_3+(4-r)u_4.
}
\tag{20}
\]

其中 \(35-4E_0\ge-5\)，\(7s-4p\ge3s\)，而三次、四次层各自按其真实支持的影子界扣除。对 \(0\le s\le5\)，

\[
\boxed{
-5+3s+\frac{13-4s}{3}v_3\ge-25.
}
\tag{21}
\]

确实，\(s\le3\) 时 \(v_3\) 系数非负；\(s=4\) 时使用 \(v_3\le10\) 得到至少 \(-3\)；\(s=5\) 时使用 \(v_3\le15\) 得到至少 \(-25\)。

若 \(r=3\) 或 \(r=4\)，式 (20) 的最后一项非负，且 \(v_4\ge1\)，故余量严格为正。若 \(r=2\)，必须有 \(v_4\ge2\)。否则唯一二次影子若是交叉点 \(e_i+e_j\)，每个四次点只能使用这两个轴且指数均至多一，无法达到次数四；唯一二次影子若是平方 \(2e_i\)，所有四次点都只能使用轴 \(i\)，又与 \(r=2\) 矛盾。因此

\[
\boxed{
\begin{aligned}
r\in\{3,4\}&\quad\Longrightarrow\quad
7n-4m\ge-25+7r+7v_4>0,\\
r=2&\quad\Longrightarrow\quad
7n-4m\ge-25+14+14=3.
\end{aligned}
}
\tag{22}
\]

若 \(r=5\)，对四次三影再用式 (16)，得到 \(3u_4\le7v_4\)。所以

\[
\boxed{
r=5\quad\Longrightarrow\quad
7n-4m\ge-25+35+7v_4-u_4
\ge10+\frac{14}{3}v_4>0.
}
\tag{23}
\]

因 \(c<4m\)，以上所有情形都严格 \(W=7n-c>0\)。

## 没有四次点与三次点

现在 \(r=0,u=0\)，所以实际 \(h\le2\)。式 (12) 允许使用容量 \(B_0=7\)。用式 (13) 的全部质量，并把 \(c\ge3m+2\) 代入式 (10)，在非正反设下得到

\[
\boxed{
\frac{25m^2-85m+60}{2}
\le7D\le11m^2-30m+49.
}
\tag{24}
\]

这要求 \(3m^2-25m-38\le0\)。另一方面，\(n\ge9\) 与 \(7n\le c<4m\) 迫使 \(m\ge16\)。写 \(m=16+z\)，则

\[
\boxed{
3m^2-25m-38=330+71z+3z^2>0
\qquad(z\ge0),
}
\tag{25}
\]

矛盾。

## 有三次点而没有四次点

现在 \(r=0,u>0\)，实际最高次数为三。容量 \(B_0=8\) 与式 (11) 给

\[
\boxed{
D\ge\frac{25m^2-90m+65}{16},
\qquad
16(m-7)n\le7m^2-22m+15.
}
\tag{26}
\]

有 \(s\ge1,v_3\ge1\)。式 (17)—式 (19) 给 \(m\le17+s+(s+2)v_3/3\)，因此

\[
\boxed{
n\ge10+s,\qquad
n\ge9+s+\frac{3(m-17-s)}{s+2}.
}
\tag{27}
\]

非正反设及点数上界又给

\[
\boxed{
m>\frac{7(10+s)}4,\qquad
m\le17+s+\binom{s+2}{3}\le57.
}
\tag{28}
\]

若 \(s=1\)，第一界要求 \(m\ge20\)，第二界却给 \(m\le19\)，矛盾。其余四种支持数的链下界如下。

| \(s\) | 必须满足的 \(m\) 范围 | 式 (27) 的链下界 |
| --- | --- | --- |
| 2 | \(m\ge22\) | \(n\ge(3m-13)/4\) |
| 3 | \(m\ge23\) | \(n\ge3m/5\) |
| 4 | \(m\ge25\) | \(n\ge(m+5)/2\) |
| 5 | \(27\le m\le57\) | \(n\ge(3m+32)/7\) |

将各行链下界代入式 (26)，清除正分母后分别要求

\[
\boxed{
\begin{array}{ll}
s=2:& 5m^2-114m+349\le0,\\
s=3:& 13m^2-226m-75\le0,\\
s=4:& m^2+6m-295\le0,\\
s=5:& -m^2+330m-3689\le0.
\end{array}
}
\tag{29}
\]

这些要求与相应范围逐一矛盾。前三行分别写 \(m=22+z,23+z,25+z\)，最后一行写 \(m=27+z\)；准确展开为

\[
\boxed{
\begin{array}{ll}
s=2:&261+106z+5z^2>0,\quad z\ge0,\\
s=3:&1604+372z+13z^2>0,\quad z\ge0,\\
s=4:&480+56z+z^2>0,\quad z\ge0,\\
s=5:&4492+z(276-z)>0,\quad 0\le z\le30.
\end{array}
}
\tag{30}
\]

最后一个多项式的二次项为负，因此明确使用了式 (28) 的有限上界 \(m\le57\)，没有把它误当作全区间递增结论。

## 恰有一个四次支持轴

现在 \(r=1\)。唯一四次点必为某个 \(4e_{i_0}\)，记该轴的权重为 \(a=a_{i_0}\)。其二次、三次影子分别是 \(2e_{i_0},3e_{i_0}\)，所以

\[
\boxed{t=r=v_4=u_4=1,\qquad b(4e_{i_0})=9.}
\tag{31}
\]

其他点次数至多三，边界质量均至多八。只从 \(4e_{i_0}\) 的边界质量中去掉一单位，记剩余质量为 \(\beta_y\)。有 \(\beta_y\le8\)、总质量 \(5(m-1)-1=5m-6\)。被去掉单位的真实成本为 \(M-4a\ge0\)，因此

\[
\boxed{
D\ge\sum_y\beta_y\bigl(M-\operatorname{wt}(y)\bigr)
\ge\Phi(5m-6,8)
\ge\frac{25m^2-100m+84}{16}.
}
\tag{32}
\]

式 (32) 不要求 \(4a=M\)，也没有将顶部改成 \(4a\)。结合式 (11)，得到

\[
\boxed{16(m-7)n\le7m^2-12m-4.}
\tag{33}
\]

实际链与点数现在满足

\[
\boxed{
\begin{aligned}
n&\ge12+s+v_3\ge13+s,\\
n&\ge12+s+\frac{3(m-18-s)}{s+2},\\
m&>\frac{7(13+s)}4,\qquad
m\le18+s+\binom{s+2}{3}\le58.
\end{aligned}
}
\tag{34}
\]

这里 \(s\ge1,v_3\ge1\)，因为四次点本身有三次祖先。若 \(s=1\)，式 (34) 要求 \(m\ge25\)，却有 \(m\le20\)；若 \(s=2\)，要求 \(m\ge27\)，却有 \(m\le24\)。剩余三种支持数如下。

| \(s\) | 必须满足的 \(m\) 范围 | 式 (34) 的链下界 |
| --- | --- | --- |
| 3 | \(m\ge29\) | \(n\ge(3m+12)/5\) |
| 4 | \(m\ge30\) | \(n\ge(m+10)/2\) |
| 5 | \(32\le m\le58\) | \(n\ge(3m+50)/7\) |

代入式 (33)，分别要求

\[
\boxed{
\begin{array}{ll}
s=3:&13m^2-84m-1324\le0,\\
s=4:&m^2+36m-556\le0,\\
s=5:&-m^2+548m-5572\le0.
\end{array}
}
\tag{35}
\]

分别写 \(m=29+z,30+z,32+z\)，得到

\[
\boxed{
\begin{array}{ll}
s=3:&7173+670z+13z^2>0,\quad z\ge0,\\
s=4:&1424+96z+z^2>0,\quad z\ge0,\\
s=5:&10940+z(484-z)>0,\quad0\le z\le26.
\end{array}
}
\tag{36}
\]

最后一行同样保留有限上界 \(m\le58\)。全部分支矛盾。

至此，四次支持数 \(r=0,\ldots,5\) 均被覆盖；\(r=0\) 时又分别处理有无三次点。所有反设都允许 \(k=0\)，所以严格排除了第四层的零余量。定理 1 得证。

## 非正情形必须包含混合二次点

本节重新允许任意 \(q\ge2\)，仍固定 \(e=7,c>m\) 为 primitive、\(R=1,W\le0\)，所以 \(m>7\)。若 \(C\) 全部由纯轴组成，则存在 \(h_i\ge1\)，使 \(C=\{0\}\cup\bigcup_i\{je_i:1\le j\le h_i\}\)，且 \(\sum_i h_i=m-2\)。

对 \(1\le j\le h_i-1\)，两个原值 \(ja_i\) 与 \((h_i-j)a_i\) 的和为 \(h_i a_i\le M\)。两链和至少为 \(\lceil(2c-h_i a_i)/m\rceil\ge\lceil(c-m+1)/m\rceil=q-1\)。对所有 \(j\) 求和，每个非端点恰被计两次，而端点链长非负。因此

\[
\boxed{
\begin{aligned}
\sum_{j=1}^{h_i}\ell(ja_i)&\ge\frac{(h_i-1)(q-1)}2,\\
n&\ge q+\frac{(m-7)(q-1)}2.
\end{aligned}
}
\tag{37}
\]

与 \(7n\le c\le qm\) 比较，会得到 \((m-7)(5q-7)\le0\)，这与 \(m>7,q\ge2\) 矛盾。故 \(C\) 含混合点，下闭性又给一个混合二次点 \(e_i+e_j\in C\)。

对这两根，由 \(a_i+a_j\le M\) 同样得到链长和至少 \(q-1\)。另外三根各至少一条链，零列有 \(q\) 条，所以

\[
\boxed{
n\ge2q+2,\qquad
7(2q+2)\le c<qm,\qquad
m>14+\frac{14}{q}.
}
\tag{38}
\]

这是全部非正情形的必要条件；它不声称所有半群都必须具有这个左链下界。

## 根的额外链限制实际次数

继续使用上一节的非正范围，定义

\[
\boxed{
\sigma=n-q-5,\qquad
x_i=\ell(a_i)-1\in\mathbb Z_{\ge0},\qquad
\sum_{i=1}^5x_i\le\sigma.
}
\tag{39}
\]

每根 \(a_i\ge c-(x_i+1)m\)。对任意次数 \(t=|\alpha|\ge1\) 的 \(\alpha\in C\)，有 \(\operatorname{wt}(\alpha)\ge tc-m(t+\alpha\cdot x)\)，且 \(\operatorname{wt}(\alpha)\le c+m-1\)。代入式 (5)，准确得到

\[
m\bigl(t+\alpha\cdot x+1-(t-1)(q-1)\bigr)
\ge(t-1)\varepsilon+1>0.
\]

括号为整数，所以至少为一，故

\[
\boxed{\alpha\cdot x\ge(t-1)q-2t+1.}
\tag{40}
\]

同时 \(\alpha\cdot x\le t\sigma\)。因此只要 \(\sigma<q-2\)，就有

\[
\boxed{t(q-\sigma-2)\le q-1.}
\tag{41}
\]

这条界使用同一组五根的额外链预算；没有为不同点分别领取独立的根链。

当 \(\sigma\le2\) 时，只需区分一个根占两单位、两个根各占一单位，以及更小预算。更小预算可增加为前两种模式，式 (40) 允许的点只会增多，因此被这两种上界覆盖。

若 \(q=5\)，式 (40) 为 \(\alpha\cdot x\ge3t-4\)。若某个 \(x_i=2\)，记相应根为 \(a=a_i\)，该根指数为 \(j\)，其余根指数总和为 \(v\)，则 \(2j\ge3(j+v)-4\)，即 \(j+3v\le4\)。所以只可能有零点、\(a,a^2,a^3,a^4\)，以及另外四根 \(b\) 和各自的 \(ab\)。这里幂与乘积仅表示分解向量。若两根各有 \(x=1\)，在这两根上的总次数记为 \(j\)，其余总次数为 \(v\)，则 \(j\ge3(j+v)-4\)，即 \(2j+3v\le4\)。只有这两根上的次数至多二，以及其余三个单位。因此

\[
\boxed{
q=5,\ \sigma\le2
\quad\Longrightarrow\quad
|C|\le13,\qquad m\le14.
}
\tag{42}
\]

若 \(q=6\)，单根占两单位时式 (40) 给 \(2j+4v\le5\)，只允许该根平方及全部单位；两个根各一单位时给 \(3j+4v\le5\)，不再允许二次点。若 \(q=7\)，两种模式分别给 \(3j+5v\le6\) 与 \(4j+5v\le6\)，结论相同。

若 \(q\ge8\)，对任何 \(t\ge2\)，已有 \((t-1)q-2t+1\ge6t-7>2t\ge\alpha\cdot x\)，矛盾。因此

\[
\boxed{
\begin{aligned}
q\in\{6,7\},\ \sigma\le2&\quad\Longrightarrow\quad |C|\le7,\quad m\le8,\\
q\ge8,\ \sigma\le2&\quad\Longrightarrow\quad |C|=6,\quad m=7.
\end{aligned}
}
\tag{43}
\]

式 (42)、式 (43) 按总额至多二的整数链预算分类，并未搜索半群、参数或下闭形状。特别地，

\[
\boxed{
\begin{aligned}
q=5,\ m\ge15&\quad\Longrightarrow\quad n\ge13,\\
q\ge6,\ m\ge9&\quad\Longrightarrow\quad n\ge q+8.
\end{aligned}
}
\tag{44}
\]

## 九层窗口的接合

第27批 [有限窗口定理](seven-generator-primitive-window.md) 已经证明：七生成元、\(c>m\) 为 primitive 的全部非正情形都满足 \(R=1,m\ge8,4\le q\le13\)，并满足该稿的 multiplicity 上界。本稿定理 1 排除 \(q=4\)，没有重新把旧多项式比较作为新增结论。

对 \(q=5,6,7\)，式 (38) 给 \(m\ge17\)；对 \(q=8,\ldots,13\)，它给 \(m\ge16\)。第五层还有更强的直接接合：先有 \(m\ge17\)，再由式 (44) 得 \(n\ge13\)，所以

\[
\boxed{
q=5,\ W\le0
\quad\Longrightarrow\quad
91\le7n\le c<5m,\qquad m\ge19.
}
\tag{45}
\]

这些下界与旧上界逐层相交，得到开头的九层表；式 (14) 同时保留 conductor 上界。定理 2 得证。

## 普通端点与证据范围

若补入 \(c\le m\)，七生成元情形不可能有 \(c=0\)，因为此时 \(T=\mathbb N\)、\(e=1\)。若 \(0<c\le m\)，由 \(c\in T\) 和 multiplicity 的最小性，只能 \(c=m\)，于是 \(T=\{0\}\cup[m,\infty)\)。其 primitive 为 \(m,\ldots,2m-1\)，所以七生成元时恰有 \(m=c=e=7,n=1,W=0\)。这与要求 \(c>m\) 的严格定理并不冲突。本稿没有证明 \(c>m\) 的九层必要域中不存在零余量。

第四层证明的原矩、全部影子链、单位置减质量、八个端点二次式及有限区间均由作者与唯一理论子任务分别纸面重建。混合二次点下界和额外根链分类也经双方交叉核对；数学程序执行次数为零。全文没有使用一般五、六生成元 Wilf，也没有将有限参数域称作真实反例。

作者完整写后自读与唯一理论子任务的全文构造复核均已通过（PASS），无必要数学修订；该子任务参与推导，不计作未参与者的独立全文终审。未参与推导、写作或构造复核的审查者已完成 [独立全文终审](review-seven-generator-fourth-layer.md)，全部45式及未编号证明 PASS，负责人已完整阅读审查报告；主文转录仍由负责人安排。本稿的新增证明均在文内完整给出，旧依赖明确限于第27批已经归档的七生成元非正窗口及其上界。

本批只把唯一右 primitive 的第四层完整关闭，并加强余下九层的必要下界。域内尚未全部排除，后续研究不能把本稿改写成一般七生成元或一般 Wilf 猜想已经解决。
