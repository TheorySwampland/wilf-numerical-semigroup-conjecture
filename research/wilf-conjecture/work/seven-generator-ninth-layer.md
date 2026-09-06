# 七生成元 primitive conductor 的第九层支付

记录日期：2026-09-07。本文完整重读 [探索入口](../ENTRY.md)，在第29批证明七生成元、唯一右 primitive 的第九层严格支付。证明自足重建原 Apéry 截面、实际左链、边界矩、混合除子盒、一般变量数的弱影子引理及整数容量截断，再处理全部最高次数分支。没有使用旧的 \(m\le140\) 上界，也没有运行数学程序、参数或形状扫描及研究联网。

设 \(T\) 为数值半群，\(m,c,e\) 分别为 multiplicity、conductor 和嵌入维数，\(P\) 为最小生成元集。记

\[
n=|T\cap[0,c)|,\qquad W=en-c,\qquad q=\lceil c/m\rceil,\qquad
R=|(P\setminus\{m\})\cap[c,c+m)|.
\]

右 primitive 数 \(R\) 不计 multiplicity。

**定理 1：第九层严格支付。** 若 \(e=7\)、\(c>m\) 为 primitive、\(R=1\)，且 \(q=9\)，则

\[
\boxed{W=7n-c\ge1.}
\tag{1}
\]

证明反设 \(W\le0\)，因此也完整排除零余量。所有容量削减都只舍弃实际存在的非负成本质量，不假设任一顶点位于真实最高值，也不假设各位置同时达到其容量上界。

**合并推论。** 仅在与 [七生成元旧窗口](seven-generator-primitive-window.md)、[第四层支付](seven-generator-fourth-layer.md) 及 [第十至第十三层支付](seven-generator-upper-layer.md) 合并时，得到：七生成元、\(c>m\) 为 primitive 的任意非正情形必须满足

\[
\boxed{R=1,\qquad 5\le q\le8.}
\tag{2}
\]

式 (2) 是新的剩余必要范围，没有排除第五至第八层的全部参数，也没有断言其中存在真实非正半群。本文不研究这些层数，不修改第28批冻结正文或主文。定理 1 的证明不依赖上述旧窗口的 multiplicity 上界。

## 原 Apéry 截面

原 Apéry 集定义为 \(\operatorname{Ap}(T,m)=\{w\in T:w-m\notin T\}\)。每个原模标签都有属于 \(T\) 的最小非负代表；该代表减去 \(m\) 不属于 \(T\)，而同标签的更大元素减去 \(m\) 仍属于 \(T\)。因此 Apéry 集恰好包含每个标签的一个代表，共有 \(m\) 个点。

每个非 multiplicity primitive 都属于原 \(\operatorname{Ap}(T,m)\)：若 \(a-m\in T\)，则 \(a=m+(a-m)\) 可分解。不同此类 primitive 具有不同的非零原模标签；同余时较大者会是较小者加正倍数 \(m\)，同样可分解。因此 \(e\le m\)，这里有 \(m\ge7\)。

因为 \(c>m\) 为 primitive，\(c\) 不是 \(m\) 的倍数。在第九层写 \(c=8m+\varepsilon\)；若 \(\varepsilon=1\)，则 Frobenius 数 \(c-1=8m\) 属于 \(T\)，矛盾。所以

\[
\boxed{c=8m+\varepsilon,\qquad 2\le\varepsilon\le m-1.}
\tag{3}
\]

若 \(m=7\)，零列 \(0,m,\ldots,8m\) 已贡献九个左元素，故 \(W\ge63-c\ge1\)。以后在非正反设 \(W=-k\le0\)、\(k\in\mathbb Z_{\ge0}\) 下固定 \(m>7\)。

所有非 multiplicity primitive 都小于 \(c+m\)，因为 \(a\ge c+m\) 会使 \(a-m\in T\)。唯一右 primitive 是已知的 \(c\)，另外五个非 multiplicity primitive 记为 \(a_1,\ldots,a_5\)，满足 \(m+1\le a_i<c\)。

对每个原 Apéry 值，取其在这六个非 multiplicity primitive 中的字典序最小分解，得到 \(B\subseteq\mathbb N^6\)。分解中不能使用 \(m\)，否则该值减去 \(m\) 仍属于 \(T\)。每个实际值的分解数有限，所以最小分解存在。

若 \(y\in B\) 且 \(0\le x\le y\)，则 \(x\) 的实际值仍是 Apéry 值：否则从该值减去 \(m\) 后再加上 \(y-x\) 的值，会使原值减去 \(m\) 属于 \(T\)。若 \(x\) 有字典序更小的同值分解，替换后会使 \(y\) 的分解更小。因此 \(B\) 下闭。其实际值及原模标签都单射，且每个 primitive 的单位向量属于 \(B\)。

真实最大 Apéry 值是 \(M=c+m-1\)。该值属于 \(T\)，减去 \(m\) 得到不属于 \(T\) 的 \(c-1\)；而每个 \(w\ge c+m\) 都满足 \(w-m\in T\)。含右 primitive \(c\) 的分解若还有一个非 multiplicity 因子，其值至少为 \(c+m+1>M\)。所以右轴仅以孤立单位出现。

删去这个孤立单位及其坐标，得到仍然下闭的集合

\[
\boxed{
C\subseteq\mathbb N^5,\qquad N:=|C|=m-1,\qquad
0,e_1,\ldots,e_5\in C,\qquad
\operatorname{wt}(y)=\sum_{i=1}^5a_i y_i,\qquad
\max\operatorname{wt}(C)=M=c+m-1.
}
\tag{4}
\]

被删值 \(c<M\)，所以真实顶部没有下降。全过程仍使用原模 \(m\)，没有把 \(C\) 当作模 \(N\) 的新 Apéry 集。每个轴权重至少 \(m+1\)，而 \(M\le10m-2<10(m+1)\)，所以最高次数 \(h:=\max_{y\in C}|y|\) 满足 \(h\le9\)。

## 原链与边界矩

原 Apéry 值 \(w\) 的实际左链长度是

\[
\boxed{
\ell(w)=\left\lceil\frac{c-w}{m}\right\rceil\ge0,\qquad
\ell(0)=9,\qquad \ell(a_i)\ge1,\qquad
n=\sum_{y\in C}\ell(\operatorname{wt}(y)).
}
\tag{5}
\]

确实，原模各列互不相交，且被删点 \(c\) 的链长为零。以 \([z]_m\) 表示最小非负余数，由 \(m\ell(w)=c-w+[w-c]_m\)，完整原 Apéry 集的余数和为 \(m(m-1)/2\)。删去 \(c\) 只删去余数零，故

\[
\boxed{
\Sigma_C:=\sum_{y\in C}\operatorname{wt}(y)
=(m-1)c-mn+\frac{m(m-1)}2.
}
\tag{6}
\]

给每条缺失上升边 \(y\to y+e_i\notin C\) 权重 \(y_i+1\)，定义

\[
\boxed{
\begin{aligned}
b(y)&=\sum_{\substack{1\le i\le5\\y+e_i\notin C}}(y_i+1),\\
E:=\sum_{y\in C}b(y)&=5(m-1),\\
D:=\sum_{y\in C}b(y)\bigl(M-\operatorname{wt}(y)\bigr)
&=5(m-1)M-6\Sigma_C.
\end{aligned}
}
\tag{7}
\]

总质量恒等式来自全部出权减去内部入权：在点 \(y\) 处全部出权为 \(|y|+5\)，而终点 \(x\) 的内部入权为 \(|x|\)。一阶矩同样可逐终点核对。终点 \(x\) 的内部入边在起点处的加权值和为

\[
\sum_{i:x_i>0}x_i\bigl(\operatorname{wt}(x)-a_i\bigr)
=(|x|-1)\operatorname{wt}(x).
\]

全部出边在起点处的加权值为 \((|y|+5)\operatorname{wt}(y)\)。相减得 \(\sum_C b(y)\operatorname{wt}(y)=6\Sigma_C\)，从而得到式 (7) 的亏损恒等式。

代入式 (6) 并使用 \(W=7n-c\)，得到准确原矩。在 \(W\le0\) 下，由 \(m>7\) 与式 (3)，还有

\[
\boxed{
\begin{aligned}
7D&=6mW-(m-7)c+14m^2-49m+35,\\
7D&\le U(m):=6m^2+5m+49.
\end{aligned}
}
\tag{8}
\]

后文每处成本都是实际整数 \(M-\operatorname{wt}(y)\ge0\)，不同点的成本互异。容量下界因此始终作用于原截面及真实顶部。

## 纯轴与最低 multiplicity

定义五个纯轴高度及其总和

\[
\boxed{
h_i=\max\{j:je_i\in C\}\ge1,\qquad h_i\le h\le9,\qquad
P_{\rm ax}=\sum_{i=1}^5h_i.
}
\tag{9}
\]

允许同时存在任意混合点。对 \(1\le j\le h_i-1\)，实际值 \(h_i a_i\le M\)，所以

\[
\boxed{
\ell(ja_i)+\ell((h_i-j)a_i)
\ge\left\lceil\frac{2c-h_i a_i}{m}\right\rceil
\ge\left\lceil\frac{c-m+1}{m}\right\rceil=8.
}
\tag{10}
\]

对 \(j\) 求和时，每个内部纯轴点恰计两次。端点链长非负；\(h_i=1\) 时内部和为空。五条非零纯轴互不相交，再加零列，得到

\[
\boxed{
\sum_{j=1}^{h_i}\ell(ja_i)\ge4(h_i-1),\qquad
n\ge9+4(P_{\rm ax}-5)=4P_{\rm ax}-11.
}
\tag{11}
\]

若 \(C\) 没有混合点，则 \(P_{\rm ax}=m-2\)，于是 \(n\ge4m-19\)。与 \(7n\le c\le9m\) 比较会得到 \(19(m-7)\le0\)，与 \(m>7\) 矛盾。因此 \(C\) 必含混合点，下闭性又给出一个混合二次点 \(e_i+e_j\)，其中 \(i\ne j\)。

这两根的实际值和不超过 \(M\)，故它们的链长和至少八。另外三根各贡献至少一条链，零列贡献九条，所以

\[
\boxed{n\ge20,\qquad 140\le7n\le c<9m,\qquad m\ge16.}
\tag{12}
\]

这直接证明后文所用的 multiplicity 下界，没有调用旧窗口。

## 混合点的完整除子盒

取任意混合点 \(\alpha\in C\)，记 \(t=|\alpha|\ge2\)、\(s=|\operatorname{supp}\alpha|\ge2\)。其完整除子盒 \(\mathcal Q_\alpha=\{\beta:0\le\beta\le\alpha\}\) 属于同一个 \(C\)，且体积满足

\[
\boxed{
V_\alpha:=|\mathcal Q_\alpha|
=\prod_{i\in\operatorname{supp}\alpha}(\alpha_i+1)
\ge2t+s-2.
}
\tag{13}
\]

两坐标指数 \(a,b\ge1\) 时，\((a+1)(b+1)-2(a+b)=(a-1)(b-1)\ge0\)。假设已有 \(s_0\ge2\) 个坐标、总次数 \(u\ge s_0\)，且体积至少 \(2u+s_0-2\)。加入指数 \(v\ge1\) 后，该体积下界乘以 \(v+1\)，与目标 \(2(u+v)+(s_0+1)-2\) 的差为 \(v(2u+s_0-4)-1\ge1\)。按支持数归纳即得式 (13)。

下面的实际链界适用于任意非零 \(\alpha\in C\)，不要求它混合。仍记 \(t=|\alpha|\)，若 \(\beta\le\alpha\)，令 \(j=t-|\beta|\)。当 \(j\ge1\) 时，

\[
\operatorname{wt}(\beta)\le M-j(m+1)
=c-(j-1)m-j-1<c-(j-1)m,
\]

故 \(\ell(\operatorname{wt}(\beta))\ge j\)。当 \(j=0\) 时，链长非负也给同样的结论。因此

\[
\boxed{\ell(\operatorname{wt}(\beta))\ge t-|\beta|
\qquad(\beta\in\mathcal Q_\alpha).}
\tag{14}
\]

回到混合点 \(\alpha\)，盒中对应 \(\beta\leftrightarrow\alpha-\beta\) 给出平均次数 \(t/2\)。式 (14) 对零点只领取了 \(t\) 条链，可补其余 \(9-t\ge0\) 条；盒外还有 \(5-s\) 个原根单位，各至少一条链。没有重复计数，因而

\[
\boxed{
\begin{aligned}
n&\ge\frac{V_\alpha t}{2}+9-t+5-s\\
&\ge t^2-t+12+\frac{(s-2)(t-2)}2
\ge t^2-t+12.
\end{aligned}
}
\tag{15}
\]

后文使用的四个混合次数门槛为

| 混合次数 \(t\) | 4 | 6 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: |
| 必要链量 \(n\ge t^2-t+12\) | 24 | 42 | 68 | 84 |

函数 \(t^2-t+12\) 随整数 \(t\ge2\) 严格增加，故某个门槛不可能时，更高混合次数也不可能。

## 一般变量数的弱影子引理

**引理 2：一次下影子的弱下界。** 设 \(\mathcal F\subseteq\mathbb N^r\) 是有限的齐次次数 \(d\ge1\) 单项式族，\(r\ge1\)。一次下影子为

\[
\partial\mathcal F
=\{\alpha-e_i:\alpha\in\mathcal F,\ \alpha_i>0\}.
\]

则

\[
\boxed{|\partial\mathcal F|\ge\min(|\mathcal F|,d).}
\tag{16}
\]

这里 \(d\) 仅表示本引理的齐次次数，与原边界亏损 \(D\) 无关。证明不使用压缩定理或外部影子定理。

空族时结论显然。按变量数 \(r\) 归纳；一变量中非空齐次族只有一个点，其影子也只有一个点，结论成立。设 \(r\ge2\)，按最后变量的指数分层，令

\[
\mathcal F_k=\{\gamma\in\mathbb N^{r-1}:(\gamma,k)\in\mathcal F\},
\qquad f_k=|\mathcal F_k|,\qquad 0\le k\le d.
\]

同样把 \(\partial\mathcal F\) 按最后变量指数分层，记层大小为 \(g_k\)，其中 \(0\le k\le d-1\)。该层的前 \(r-1\) 个坐标包含 \(\mathcal F_{k+1}\)，因为原族的相应点可以减去最后变量；也包含 \(\mathcal F_k\) 在前 \(r-1\) 个变量中的下影子。归纳假设适用于次数 \(d-k\ge1\)，故

\[
\boxed{
g_k\ge f_{k+1},\qquad
g_k\ge\min(f_k,d-k),\qquad 0\le k\le d-1.
}
\tag{17}
\]

置 \(e_k=g_k-f_{k+1}\ge0\)。若 \(\sum_{k=0}^{d-1}g_k\ge\sum_{k=0}^d f_k\)，式 (16) 已得证。否则

\[
\boxed{
\sum_{k=0}^{d-1}g_k-\sum_{k=0}^d f_k
=\sum_{k=0}^{d-1}e_k-f_0<0,
\qquad
\sum_{k=0}^{d-1}e_k<f_0.
}
\tag{18}
\]

只在指标范围 \(0,\ldots,d-1\) 中寻找首次满足 \(f_k>d-k\) 的 \(k\)。在首次超限之前，式 (17) 给出 \(g_j\ge f_j\) 和 \(f_{j+1}=g_j-e_j\ge f_j-e_j\)，所以

\[
\boxed{
f_j\ge f_0-\sum_{i=0}^{j-1}e_i>0,\qquad g_j\ge f_j\ge1
\quad\text{在首次超限之前}.
}
\tag{19}
\]

若首次超限 \(k\in\{0,\ldots,d-1\}\) 存在，前 \(k\) 层各至少一，而第 \(k\) 层由式 (17) 至少为 \(d-k\)。若该指标范围内不存在超限，则式 (19) 对全部 \(d\) 层成立。两种情况分别给出

\[
\boxed{
\sum_{j=0}^{d-1}g_j\ge k+(d-k)=d,
\qquad\text{或}\qquad
\sum_{j=0}^{d-1}g_j\ge d.
}
\tag{20}
\]

这与前面影子不小于原族的情况一起证明式 (16)。整个证明不定义也不调用 \(g_d\)；即使 \(f_d>0\)，也由已列出的 \(d\) 个影子层完成论证。空族、一变量及 \(d=1\) 都已包含。

## 九次点的联合影子链量

令 \(\mathcal F_9=\{y\in C:|y|=9\}\)，\(\Delta\) 为其所有除子的联合，记 \(v_j=|\{y\in\Delta:|y|=j\}|\)。特别地，\(v_9=|\mathcal F_9|\)。若 \(v_9\ge5\)，对联合影子的各齐次层反复使用式 (16)，得到

\[
\boxed{v_j\ge\min(5,j+1),\qquad 0\le j\le8.}
\tag{21}
\]

每个 \(\Delta\) 中的 \(j\) 次点都除某个九次点，所以式 (14) 给它实际链长至少 \(9-j\)。上述最小层数对应的链量是

\[
\boxed{
\sum_{j=0}^8(9-j)\min(5,j+1)
=9+16+21+24+25+20+15+10+5=145.
}
\tag{22}
\]

设 \(\Delta\) 实际含 \(s\) 个单位。式 (21) 给 \(s\ge2\)。式 (22) 在一次层只计入两个单位，另外 \(s-2\) 个各再贡献至少八条链；原五根中的另外 \(5-s\) 个单位位于 \(\Delta\) 外，各贡献至少一条。因此

\[
\boxed{
v_9\ge5\quad\Longrightarrow\quad
n\ge145+8(s-2)+(5-s)=148+7(s-2)\ge148.
}
\tag{23}
\]

这里使用联合影子的实际点，每个点只计一次。没有把不同九次点的整个除子盒链量直接相加。

## 实际质量的容量截断

取整数 \(H\ge2\)，假设所有混合点的次数都至多 \(H\)，并令 \(B_0=H+5\)。各类点的边界质量满足

\[
\boxed{
\begin{array}{ll}
b(0)=0,&\\
b(je_i)\le4,&1\le j<h_i,\\
b(y)\le |y|+5\le B_0,&y\text{ 为混合点},\\
b(h_i e_i)\le h_i+5.&
\end{array}
}
\tag{24}
\]

纯轴内部点沿自身轴的上升边仍在 \(C\) 中，因而只有另外四个方向可能缺边，各至多一单位。纯轴顶点在其他方向仍可能有内部边，所以最后一行只给上界。

以 \(x_+=\max(x,0)\) 表示正部，定义实际超额

\[
\boxed{
\delta_i=(b(h_i e_i)-B_0)_+,\qquad
\tau=\sum_{i=1}^5\delta_i
\le\sum_{i=1}^5(h_i-H)_+.
}
\tag{25}
\]

从这些真实位置删去实际超额后，每个保留位置的质量至多 \(B_0\)，总保留量为 \(E-\tau\)。删去的成本都非负，所以保留成本之和仍不超过原 \(D\)。

对任意整数容量 \(B_0\ge1\) 和总整数质量 \(E_0\ge0\)，写 \(E_0=B_0a+s_0\)，其中 \(a\ge0\)、\(0\le s_0<B_0\)。互异非负整数位置上的最低成本由依次填满最小位置得到：

\[
\boxed{
\begin{aligned}
\Phi(E_0,B_0)
&=\frac{B_0a(a-1)}2+s_0a\\
&=\frac{E_0(E_0-B_0)}{2B_0}
+\frac{s_0(B_0-s_0)}{2B_0}
\ge\frac{E_0(E_0-B_0)}{2B_0}.
\end{aligned}
}
\tag{26}
\]

确实，只要较小位置尚有容量、较大位置仍有质量，把一单位向较小位置移动就不会增加成本。反复移动给出所列填充。实际位置若有缺口，只会使最低成本更大。此外，

\[
\boxed{
\Phi(E_0+1,B_0)-\Phi(E_0,B_0)
=\left\lfloor\frac{E_0}{B_0}\right\rfloor\ge0.
}
\tag{27}
\]

因此只要已知整数上界 \(\tau\le T_0\)、\(E-T_0\ge0\)，便有

\[
\boxed{
\begin{aligned}
D&\ge\Phi(E-\tau,B_0)\ge\Phi(E-T_0,B_0)\\
&\ge\frac{(5m-5-T_0)(5m-5-T_0-B_0)}{2B_0}.
\end{aligned}
}
\tag{28}
\]

也可从保留量中再舍弃多余单位，得到恰为 \(E-T_0\) 的质量。这里需要的只是削减量上界，实际削量无须等于 \(T_0\)。后文每次应用都从原总质量 \(E=5m-5\) 重新开始，不把不同阶段的削减量累加。所用 \(T_0\) 至多四，而 \(m\ge16\)，所以各次保留量 \(E-T_0\) 均为正整数。

还有一个直接按次数的截断。因为 \(h\le9\)，次数至多八的点都有 \(b(y)\le13\)；九次点的质量至多十四。因此降到容量十三时，只有九次点可能需要删去质量，且每点至多一：

\[
\boxed{
\tau_9:=\sum_{\substack{y\in C\\|y|=9}}(b(y)-13)_+
\le v_9.
}
\tag{29}
\]

式 (28) 同样适用于这项实际削减，只需取 \(B_0=13\) 和已证明的 \(v_9\) 上界。没有假定某个九次点一定达到质量十四。

## 整数窗口的共同换算

在任何得到的整数上界 \(m\le m_{\max}\) 下，式 (3)、\(7n\le c\) 及式 (11) 给出

\[
\boxed{
n\le\left\lfloor\frac{9m_{\max}-1}{7}\right\rfloor=:n_{\max},
\qquad
P_{\rm ax}\le\left\lfloor\frac{n_{\max}+11}{4}\right\rfloor,
\qquad
h_i\le P_{\rm ax}-4.
}
\tag{30}
\]

最后一个界保留另外四个轴的单位。下面所有窗口都由式 (30) 和严格正的移位二次式推出；没有逐个 \(m\) 或逐个形状扫描。

## 最高次数为九的第一次截断

先假设 \(h=9\)。某个九次点的实际值至少为 \(9(m+1)\)，故 \(M=c+m-1\ge9(m+1)\)。这比式 (3) 的 conductor 下界更强，代入准确原矩得

\[
\boxed{
c\ge8m+10,\qquad
7D\le U'(m):=6m^2-3m+105.
}
\tag{31}
\]

全部位置的质量至多十四。对原总量取 \(B_0=14,T_0=0\)，式 (28) 给出

\[
\boxed{
D\ge\frac{(5m-5)(5m-19)}{28},
\qquad
m^2-108m-325\le0.
}
\tag{32}
\]

第二个必要式来自 \(7(5m-5)(5m-19)\le28U'(m)\)，化简为 \(7m^2-756m-2275\le0\) 后除以正数七。可是

\[
\boxed{
m^2-108m-325=8+114z+z^2>0,
\qquad m=111+z,\quad z\ge0.
}
\tag{33}
\]

所以 \(m\le110\)，式 (30) 给 \(n\le141\)。式 (23) 因此排除 \(v_9\ge5\)，得到 \(v_9\le4\)。按式 (29) 降到容量十三，实际总削减至多四，于是

\[
\boxed{
D\ge\frac{(5m-9)(5m-22)}{26},
\qquad
19m^2-1007m-1344\le0.
}
\tag{34}
\]

必要二次式由与同一个 \(U'(m)\) 比较得到。对 \(m=55+z\)，有

\[
\boxed{
19m^2-1007m-1344=746+1083z+19z^2>0
\qquad(z\ge0).
}
\tag{35}
\]

因此

\[
\boxed{m\le54,\qquad n\le69,\qquad P_{\rm ax}\le20.}
\tag{36}
\]

混合九次点由式 (15) 要求 \(n\ge84\)，与式 (36) 矛盾。同样，由 \(588\le7n\le c<9m\) 可知混合九次点会强制 \(m\ge66\)，而当前已得 \(m\le54\)。所以这个分支的全部九次点只能是纯轴顶点。

## 纯九次轴的剩余分支

仍假设 \(h=9\)。若有两个高度为九的轴，连同另外三个单位，便有 \(P_{\rm ax}\ge21>20\)。因此至多一个九次点，式 (29) 的实际总削减进一步至多一。重新从原质量取 \(B_0=13,T_0=1\)，得到

\[
\boxed{
D\ge\frac{(5m-6)(5m-19)}{26},
\qquad
19m^2-797m-1932\le0.
}
\tag{37}
\]

这里及本节后续仍使用式 (31) 的 \(U'(m)\)，因为九次点始终存在。对 \(m=45+z\)，有

\[
\boxed{
19m^2-797m-1932=678+913z+19z^2>0
\qquad(z\ge0).
}
\tag{38}
\]

所以

\[
\boxed{m\le44,\qquad n\le56,\qquad P_{\rm ax}\le16.}
\tag{39}
\]

混合八次点要求 \(n\ge68\)，故所有混合次数至多七。若有两个高度至少八的纯轴，则 \(P_{\rm ax}\ge19>16\)。因此至多一个轴能超过高度阈值七；其高度至多九，式 (25) 给实际总削减至多二。

取 \(H=7,B_0=12,T_0=2\)，得到

\[
\boxed{
D\ge\frac{(5m-7)(5m-19)}{24},
\qquad
31m^2-838m-1589\le0.
}
\tag{40}
\]

但

\[
\boxed{
31m^2-838m-1589=180+960z+31z^2>0,
\qquad m=29+z,\quad z\ge0.
}
\tag{41}
\]

于是 \(m\le28\)。另一方面，至少一条纯九次轴存在。对其 \(j=0,\ldots,9\) 的点使用式 (14) 的除子链推导，链长至少为 \(9-j\)，共贡献四十五条；另外四个原根单位不在该轴上，各至少一条链。因此

\[
\boxed{
n\ge\sum_{j=0}^9(9-j)+4=49,\qquad
343\le7n\le c<9m,\qquad m\ge39.
}
\tag{42}
\]

式 (14) 已对任意非零点证明，所以这里不需要混合支持假设。式 (42) 与 \(m\le28\) 矛盾。最高次数为九的全部情况至此排除。

## 最高次数至多八的第一次截断

现在假设 \(h\le8\)，使用式 (8) 的 \(U(m)=6m^2+5m+49\)。全部位置容量至多十三，无须削减。因此

\[
\boxed{
D\ge\frac{(5m-5)(5m-18)}{26},
\qquad
19m^2-935m-644\le0.
}
\tag{43}
\]

对 \(m=50+z\)，有

\[
\boxed{
19m^2-935m-644=106+965z+19z^2>0
\qquad(z\ge0).
}
\tag{44}
\]

故式 (30) 给出

\[
\boxed{m\le49,\qquad n\le62,\qquad P_{\rm ax}\le18.}
\tag{45}
\]

混合八次点要求 \(n\ge68\)，因此混合次数至多七。纯轴高度至多八；若有两个高度八的轴，则 \(P_{\rm ax}\ge19>18\)，不可能。所以取 \(H=7,B_0=12\) 时，实际总削减至多一。

## 最高次数至多八的第二次截断

重新从原总量取 \(B_0=12,T_0=1\)，得到

\[
\boxed{
D\ge\frac{(5m-6)(5m-18)}{24},
\qquad
31m^2-960m-420\le0.
}
\tag{46}
\]

这里与本分支后续都同式 (8) 的 \(U(m)\) 比较。对 \(m=32+z\)，有

\[
\boxed{
31m^2-960m-420=604+1024z+31z^2>0
\qquad(z\ge0).
}
\tag{47}
\]

从而

\[
\boxed{m\le31,\qquad n\le39,\qquad P_{\rm ax}\le12.}
\tag{48}
\]

混合六次点要求 \(n\ge42\)，故所有混合次数至多五。纯轴高度仍至多八；两个高度至少六的轴会要求 \(P_{\rm ax}\ge15>12\)。因此至多一个轴能超过阈值五，其超量至多三。

## 最高次数至多八的第三次截断

取 \(H=5,B_0=10,T_0=3\)，得到

\[
\boxed{
D\ge\frac{(5m-8)(5m-18)}{20},
\qquad
55m^2-1010m+28\le0.
}
\tag{49}
\]

对 \(m=19+z\)，有

\[
\boxed{
55m^2-1010m+28=693+1080z+55z^2>0
\qquad(z\ge0).
}
\tag{50}
\]

于是

\[
\boxed{
m\le18,\qquad n\le23,\qquad P_{\rm ax}\le8,\qquad h_i\le4.
}
\tag{51}
\]

混合四次点要求 \(n\ge24\)，故所有混合次数至多三。两个高度四的轴会要求 \(P_{\rm ax}\ge11>8\)，所以至多一个轴能超过阈值三，超量至多一。

## 最高次数至多八的最后截断

取 \(H=3,B_0=8,T_0=1\)，得到

\[
\boxed{
D\ge\frac{(5m-6)(5m-14)}{16},
\qquad
79m^2-780m-196\le0.
}
\tag{52}
\]

但对原必要范围 \(m\ge16\)，写 \(m=16+z\)，有

\[
\boxed{
79m^2-780m-196=7548+1748z+79z^2>0
\qquad(z\ge0).
}
\tag{53}
\]

这与式 (52) 矛盾。每个截断所得的整数上端点都完整进入后续窗口：最高次数至多八时依次保留 \(m\le49,31,18\)，最后排除全部原 \(m\ge16\)；最高次数为九时依次保留 \(m\le110,54,44,28\)，最后与必须 \(m\ge39\) 矛盾。没有遗漏任何整数端点。

两种最高次数分支覆盖全部 \(h\le9\)。所有比较都保留 \(W\le0\)，没有使用严格负例的密度条件，所以 \(W=0\) 同样不可能。\(W\) 为整数，定理 1 的 \(W\ge1\) 得证。

## 合并范围与证据边界

本文第九层定理只使用自身重建的原截面、实际链、边界矩及容量证明。旧的 \(m\le140\) 并非输入：最高次数为九时，第一次容量自行给出 \(m\le110\)；最高次数至多八时，自行给出 \(m\le49\)。

在合并层面，[第27批旧窗口](seven-generator-primitive-window.md) 已证明七生成元、\(c>m\) 为 primitive 时 \(R\ge2\) 的严格支付，并把 \(R=1\) 的非正情形限制在第四至第十三层。[第四层正文](seven-generator-fourth-layer.md) 排除第四层，[高层正文](seven-generator-upper-layer.md) 排除第十至第十三层，本文再排除第九层，遂得到式 (2)。这一合并不扩大本文的证明对象，也不研究第五至第八层。

若把普通 \(c=m\) 端点单独列出，半群为 \(\{0\}\cup[m,\infty)\)，primitive 恰为 \(m,\ldots,2m-1\)，七生成元时 \(m=c=e=7,n=1,W=0\)。该端点不在本文 \(c>m\) 的严格定理内。本文没有解决一般七生成元或一般 Wilf 猜想。

本稿的弱影子归纳、联合影子计数和两种最高次数分支，已在成稿前由作者、唯一理论子任务及负责人分别纸面重建。八个必要二次式及全部移位系数没有经过数学程序或扫描。本文所有质量截断都保留实际非负成本、原模 \(m\) 和真实顶部 \(M\)；每轮削减只给上界，并从原 \(E=5m-5\) 重新开始。

作者完整写后自读与唯一理论子任务的全文构造复核均已通过（PASS），无必要数学修订；该子任务已参与预研，不计作未参与者的独立全文终审。负责人已完整重建全文；未参与构造者已完成 [独立全文终审](review-seven-generator-ninth-layer.md)，五十三式、全部未编号证明及实际合并依赖均为 PASS，负责人也已完整阅读并重建审查报告。本路线只新建此稿，不修改第28批冻结正文、主文或报告。
