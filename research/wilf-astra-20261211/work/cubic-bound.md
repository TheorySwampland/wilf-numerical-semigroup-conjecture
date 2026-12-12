# 任意导子下反例重数的三次下界

## 结论

**定理。** 设数值半群 $S$ 的重数为 $m$，嵌入维数 $e=d+1\ge18$。若 $e|L|<c$，则

$$
\boxed{
m>\binom{(3d+10)/4}{3}
=\frac{(3e-1)(3e+3)(3e+7)}{384}
>\frac9{128}e^3.
}
\tag{1}
$$

无需限制导子、属、第二生成元或分解的最大次数。本稿的纸面推导已作一轮只读交叉检查，包括交界层修正、实参数比较与端点。没有进行形式化核验。结合 [Collier v1 定理 1.1](https://hexagonmath.org/pdf/2612.01104v1#page=1) 的纸面二次界，所有嵌入维数下负例都满足 $m>e^3/50$。确实，$e\le17$ 时 $(8e^2+12e)/25>e^3/50$。

证明把低次数的逐点取整误差与高次数的坐标线求和相接。前者至多是次数减二，后者按支撑大小计费，只有交界层要另计。各层的可用贡献由下影子控制。

## 各次数的受阻重数

取完整下闭 Apéry 分解截面 $I\subseteq\mathbb N^d$，其权重 $w(x)=\sum_i p_i x_i$ 在模 $m$ 下双射，$p_i$ 是所有非重数最小生成元。记
$$
M=c+m-1,\qquad D_x=\left\lfloor\frac{M-w(x)}m\right\rfloor,
\qquad J_x=\frac{w(x)+mD_x-c}m\in[0,1).
$$
$J_x$ 遍历 $0,1/m,\ldots,(m-1)/m$。令 $t_i=p_i/m$，$C=c/m$，
$$
b(x)=\sum_{i:x+\mathbf e_i\notin I}(x_i+1),\qquad
B=\sum_x b(x)D_x,\qquad
H_x=\lceil C-J_x\rceil-D_x-\sum_i x_i\lceil t_i-J_x\rceil.
$$
[导子区间计数](depth-four.md)中沿各方向求和的证明无需第四层假设，且 $\sum_x\lceil C-J_x\rceil=c$。因此
$$
W=B-\sum_{x\in I}H_x.
\tag{2}
$$

记次数为 $r$ 的集合为 $F_r$，其大小为 $A_r$。$\partial F_r$ 是所有从 $F_r$ 中一点减去一个出现的坐标单位所得的不同向量。每个 $y\in\partial F_r$ 均有 $D_y\ge1$，因为还有一个大于 $m$ 的合法步长。计算这些点发出的合法边总权，每条边取起点该坐标加一为权，按终点求和即 $rA_r$。因各次影子不交，

$$
B\ge\sum_{r\ge2}\big((d+r-1)|\partial F_r|-rA_r\big).
\tag{3}
$$

对每个非空 $F_r$ 写 $A_r=\binom{r+a_r-1}r$，$1\le a_r\le d$。用 [实参数影子引理及其推导](terminal.md)（也见 [Svoray v1 引理 7.1](https://arxiv.org/pdf/2612.15621v1#page=44)），

$$
|\partial F_r|\ge\binom{r+a_r-2}{r-1},\qquad
m\ge\sum_{j=0}^r\binom{j+a_r-1}j=\binom{r+a_r}r.
\tag{4}
$$

第二式使用同一族的逐次下影子。故 (3) 每个非空层的贡献至少为

$$
A_r \frac{r(d-a_r)}{r+a_r-1}.
\tag{5}
$$

## 误差的两种计数

由 $C+J_x=D_x+\sum_i t_i x_i$，若 $x$ 的次数为 $r$，则
$$
H_x\le\lceil C-J_x\rceil-\lceil C-(r-1)J_x\rceil\le (r-2)_+.
\tag{6}
$$
这里 $r=0,1$ 直接由单调性成立，$r\ge2$ 时两个天花板函数的自变量相差 $(r-2)J_x\le r-2$。

再取整数 $R\ge3$，令 $U=\bigcup_{r\ge R}F_r$，$s_x=|\operatorname{supp}x|$。$x_i>0$ 时
$$
t_i-\lceil t_i-J_x\rceil=J_x-J_{x-\mathbf e_i},
$$
由此
$$
H_x=\lceil C-J_x\rceil-C-J_x+
\sum_{i:x_i>0}x_i(J_x-J_{x-\mathbf e_i}).
$$

第一项至多为一。固定一条 $i$ 方向的坐标线，其正坐标部分与 $U$ 的交若非空，就是 $k=a,\ldots,l$，其中 $a\ge1$。沿该线简写 $J_k$，则
$$
\sum_{k=a}^l k(J_k-J_{k-1})
=lJ_l-\sum_{k=a}^{l-1}J_k-aJ_{a-1}
\le(l-a+1)+(a-1).
$$

第一项按正坐标计数。第二项仅当 $a>1$ 时非零，此时起点次数恰为 $R$。对该起点 $x$，沿所有方向这类额外项总计至多 $\sum_{i:x_i>0}(x_i-1)=R-s_x$。所以

$$
\boxed{\sum_{x\in U}H_x\le (R+1)A_R+\sum_{x:\,|x|>R}(s_x+1).}
\tag{7}
$$

这个结论针对整个高次数部分。直接对每点取两个独立总量上界的较小值并不足以得到 (7)。

## 参数比较

假设 $m\le M_d:=\binom{(3d+10)/4}3$。取
$$
R=8\quad(d=17),\qquad R=\lceil d/2\rceil\quad(d\ge18).
$$

先看 $3\le r<R$。使 (5) 至少为 $(r-2)A_r$ 的充要条件是
$$
a_r\le b_r:=\frac{rd}{2(r-1)}-\frac{r-2}{2}.
$$
在 $r=3$，$b_3=(3d-2)/4$，由 (4) 与 $m\le M_d$ 即得此界。其余情形由下表的比较及 (4) 得到。

| 次数 | $b_r$ 的下界 $z$ | $\binom{z+r}r$ 的下界 |
| --- | --- | --- |
| $4$ | $d/2$ | $\binom{d/2+4}4>M_d$ |
| $5\le r\le7$ | $2d/5$ | $\binom{2d/5+5}5>M_d$ |
| $8\le r<R$ | $d/4$ | $\binom{d/4+8}8>M_d$ |

第一列比较只需注意 $b_r$ 随次数递减，且 $r<R$ 时 $r\le d/2$。第一行最后的严格不等式通分等价于 $(d+2)(d^3-9d^2-4d+132)>0$。后两行将下界分别除以 $M_d$，在 $d=17$ 均大于一，此后递增。确实，分子的对数导数分别至少 $5/(d+7.5)$、$8/(d+18)$，由倒数函数凸性即得，均大于分母对数导数的上界 $3/d$。

现在看 $r\ge R$。有
$$
m\le M_d<\binom{R+4}4<2^{R+1}.
$$
$d=17$ 时直接比较 $M_{17}<495<512$。$d\ge18$ 时用表中第一行，再由 $\binom{13}4=715<1024$ 及相邻项比 $(R+5)/(R+1)<2$ 得到。于是 (4) 给 $a_r<4$。另外每个点的方盒下闭，故 $2^{s_x}\le m$，从而 $s_x\le R$。最后

$$
\frac{r(d-a_r)}{r+a_r-1}\ge\frac{R(d-4)}{R+3}\ge R+1.
$$

末式等价于 $d\ge R+8+3/R$，由 $R\ge8$ 及 $d-R\ge9$ 成立。故 (5) 在高次数上合计足以覆盖 (7)，低次数则覆盖 (6)。由 (2) 得 $W\ge0$，证明 (1)。

## 剩余缺口

若第三次层的实参数大于 $(3d-2)/4$，单靠该层的受阻重数不再保证支付每点至多一的误差。这里保留了高次数尾项，没有证明第三次层一定稀疏。下影子取实际大小及结合原模标签都可能改变该层的判断。
