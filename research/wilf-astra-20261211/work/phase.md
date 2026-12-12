# 在所有次数共用导子位置时的三次下界

## 定理

对任意数值半群，若 $e=d+1\ge21$ 且 $W<0$，则

$$
\boxed{
m>\frac{(6e-7)(6e)(6e+7)}{2058}
=\frac{36}{343}e^3-\frac17e>\frac{e^3}{10}.
}
\tag{1}
$$

证明强化[三次下界](cubic-bound.md)的常数，只引用其中已给出的计数恒等式、实参数影子界及尾部估计。不使用外部有限检查。以下为纸面推导。

## 同一组位置上的平均值

沿用三次下界稿的 $C=c/m,J_x,R_x^{\rm cost}:=D_x+\sum_i x_i\lceil t_i-J_x\rceil$，令 $r=|x|$。导子位置 $mJ_x$ 恰遍历 $0,\ldots,m-1$，所以对整数 $l\ge2$ 有

$$
\sum_x\left(\lceil C-J_x\rceil-\lceil C-(l-1)J_x\rceil\right)
\le\frac{(l-2)(m-1)+\gcd(l-1,m)-1}{2}.
\tag{2}
$$

事实上每一项 $\lceil(c-aj)/m\rceil$ 等于 $(c-aj+[aj-c]_m)/m$，其中方括号为最小非负余数。令 $g=\gcd(a,m)$，$j$ 遍历时的余数是 $[-c]_g+gk$，$0\le k<m/g$，每个恰出现 $g$ 次。两和相减得到 (2) 的右边再减去 $[-c]_{\gcd(l-1,m)}$。

由 $R_x^{\rm cost}\ge\lceil C-(r-1)J_x\rceil$，有
$$
\lceil C-(l-1)J_x\rceil-R_x^{\rm cost}\le(r-l)_+.
$$
特别地，$l=3$ 时 (2) 的右边至多 $m/2$。令 $R=\lceil d/2\rceil$，三次下界稿的 $H_x=\lceil C-J_x\rceil-R_x^{\rm cost}$ 满足

$$
\sum_x H_x\le\frac m2+\sum_{4\le r<R}(r-3)A_r+
\sum_{|x|\ge R} H_x.
\tag{3}
$$

这里可以将最后一项仍按原 $H_x$ 求和，因为 $\lceil C-J\rceil-\lceil C-2J\rceil\ge0$。式 (3) 只把所有位置用一次，避免将每个三次点都按可能的最大损失计入。

## 假设重数不超过阈值

设
$$
u=\frac{6d-8}{7},\qquad M=\binom{u+3}{3}=\frac{(6e-7)(6e)(6e+7)}{2058}.
$$
假设 $m\le M$。非空次数层令 $A_r=\binom{a_r+r-1}r$，由[三次下界稿 (3)–(5)](cubic-bound.md) 有

$$
m\ge\binom{a_r+r}r,\qquad
B\ge\sum_{r\ge2:A_r>0} B_r,\qquad
B_r=A_r\frac{r(d-a_r)}{r+a_r-1}.
\tag{4}
$$

空层置 $B_r=0$。以下两个估计对 $d\ge20$ 成立。

* 当 $4\le r<R$，$B_r\ge(r-2)A_r$。
* 对 $r\ge R$，
    $$
    \sum_{r\ge R} B_r\ge\sum_{|x|\ge R}H_x+\frac12\sum_{r\ge R}A_r.
    $$

证明第一项仍用 $b_r=rd/(2(r-1))-(r-2)/2$。当 $r=4$、$5\le r\le7$、$8\le r<R$ 时，$b_r$ 分别至少为 $d/2,2d/5,d/4$。相应的

$$
\binom{d/2+4}{4},\quad\binom{2d/5+5}{5},\quad\binom{d/4+8}{8}
$$

均大于 $M$。在 $d=20$ 时三者分别为 $1001,1287,1287$，而 $M=969$。此后分别除以 $M$ 的比值递增，因为分子的对数导数由凸性分别至少为 $4/(d+5),5/(d+7.5),8/(d+18)$，均大于分母对数导数的上界 $3/(d-1/6)$。故 $a_r\le b_r$，证得第一项。

又有 $m\le M<\binom{R+4}4<2^{R+1}$，最后一步在 $R=10$ 时成立且相邻比小于二。故 $a_r<4$ 对 $r\ge R$ 成立，所有支撑数至多 $R$。此时

$$
B_r\ge A_r\frac{R(d-4)}{R+3}\ge (R+1.5)A_r,
$$

因为 $d-R\ge10>8.5+4.5/R$。用[三次下界稿 (7)](cubic-bound.md) 即得第二项。

## 三次层

若 $F_3$ 为空或 $a_3\le(3d-2)/4$，则 $B_3\ge A_3$，用原逐点估计 $H_x\le(r-2)_+$ 处理 $r<R$ 即得 $W\ge0$。否则令 $a=a_3$，由 (4) 有 $(3d-2)/4<a\le u$。前两次与零次合计最多有 $1+d+\binom{d+1}2=(d+1)(d+2)/2$ 个点。由 (3)、(4) 和两项估计，

$$
2W\ge 2B_3-A_3-\frac{(d+1)(d+2)}2
=\frac{a(a+1)(6d-7a-2)}6-\frac{(d+1)(d+2)}2.
$$

区间内 $6d-7a-2\le a+2$，而 $(2a+1)(a+2)<7a(a+1)$，所以第一项在 $a=u$ 时最小，等于 $u(u+1)$。由于 $d\ge20$，有 $u\ge4d/5$，故 $u(u+1)>(d+1)(d+2)/2$。这排除了 $W<0$，得到 (1)。

前一稿中当 $d\ge17$ 时成立的结论仍覆盖 $18\le e\le20$。两稿都未判定重数大于相应三次界时的符号。
