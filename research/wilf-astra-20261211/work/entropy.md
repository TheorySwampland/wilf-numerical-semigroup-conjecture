# 与导子无关的任意次幂重数界

## 命题

对整数 $K\ge3$，设数值半群 $S$ 的嵌入维数为 $e=d+1$，重数为 $m$。以下是本轮纸面推导。

**定理。** 若 $4\le e<m$ 且 $W=e|L|-c\le0$，则

$$
\boxed{\quad d>(10^4\sqrt K)^{(K+1)^2}\quad\Longrightarrow\quad m>d^K.\quad}
\tag{1}
$$

特别地，任取 $0<b<2$，充分大的 $d$ 下非正例必须满足
$$
\log m>b\frac{(\log d)^{3/2}}{\sqrt{\log\log d}}.
$$
这是在 (1) 中取 $K=\lceil b\sqrt{\log d/\log\log d}\rceil$ 的直接结果，因为 $(K+1)^2(\log(10^4)+\tfrac12\log K)\sim (b^2/4)\log d$。

本命题给出明确的重数判据。在 [Svoray v1](https://arxiv.org/pdf/2612.15621v1#page=63) §8 的熵与分位数论证中，原定理 8.4 的输入上界限制 $Q=(c+m-1)/m$。这里直接从 $m\le d^K$ 得到次数集中。换入小字母只需控制左元素占据的剩余类数，最后在全相位上比较中心化的取整数，故两处都不损失 $Q$。换字母时将参与的字母随机排列，保留删除一个随机字母所带来的熵。本文不依赖该文的全局有限性定理或本单元的大导子界。若接受其全局有限性，任意纯渐近排除当然也随之成立。值得区分的是此处的显式阈值和独立依赖。

## 计数准备

除说明底数外取自然对数。采用[三次下界稿](cubic-bound.md)的记号，完整下闭 Apéry 分解截面为 $I$，$C=c/m$，字母成本 $t_i=p_i/m>1$，其中 $p_i$ 为非重数最小生成元。对 $x\in I$ 写
$$
D_x=\left\lfloor C+1-1/m-\sum_i t_i x_i\right\rfloor,
\quad J_x=D_x+\sum_i t_i x_i-C,
\quad R_x=D_x+\sum_i x_i\lceil t_i-J_x\rceil.
$$
$J_x$ 遍历 $0,1/m,\ldots,(m-1)/m$。令 $b(x)$ 为所有不能继续的方向的 $1+x_i$ 之和，$B=\sum_x b(x)D_x$。已有
$$
W=B+\sum_x(R_x-C),\qquad H_x:=\lceil C-J_x\rceil-R_x\le (|x|-2)_+.
\tag{2}
$$
记 $s_x$ 为正坐标数，$\sigma=m^{-1}\sum_x s_x$，$P=\{x:D_x\ge1\}$。$P$ 的大小等于 $L$ 占据的模 $m$ 类数。由[受阻方向的预算](band.md)式 (3) 的证明取全部方向（只需 $W\le0$），有 $B\le m\sigma$。一切能继续的点都在 $P$ 中，其合法方向数合计为 $m\sigma$，故
$$
d|P|\le B+m\sigma\le2m\sigma.
\tag{3}
$$
下闭性给 $s_x\le\log_2 m$。对 $U=\{x:|x|\ge r\}$，另有整段估计
$$
\sum_{x\in U} H_x\le (r+1)|F_r|+\sum_{|x|>r}(s_x+1),\qquad
F_r=\{x\in I:|x|=r\},\qquad r\ge3,
\tag{4}
$$
即三次下界稿 (7)。

## 次数集中

反设 $d>(10^4\sqrt K)^{(K+1)^2}$ 而 $m\le d^K$。记
$$
u=d^{-1/(K+1)},\qquad Z=K\log_2 d.
$$

非空 $F_r$ 的下影子 $\partial F_r$ 含于 $P$，不同次数的影子不交，并且
$$
|F_r|^{1-1/r}\le |\partial F_r|.
\tag{5}
$$
写成按字母排序的 $r$ 元组，对均匀随机元组应用删除一项的投影不等式即可。具体地，按原顺序展开各个投影的熵，缺少某个条件只会使条件熵增加。各投影熵之和至少为原熵的 $r-1$ 倍，同时至多是 $r\log|\partial F_r|$。因此对任何 $l\ge1$，
$$
\sum_{r>l}|F_r|\le m^{1/(l+1)}|P|.
\tag{6}
$$

取 $l=K$ 得次数超过 $K$ 的比例至多 $2\sigma u$。从而 $\sigma\le K+2\sigma u Z$，特别地 $\sigma\le1.01K$。故有 $1\le h\le K$ 使 $|F_h|\ge m/(K+1)$，这里 $|F_0|=1$。再用 (3)、(5) 得
$$
\frac{d^h}{(4K^2)^K}\le\frac{d^h}{(3K)^h(K+1)^{h-1}}\le m\le(K+1)d^h.
\tag{7}
$$
若 $h=1$，左边只需 $m>d$。

令 $F$ 为 $F_h$ 中满足 $D_x=0$ 且没有重复字母的全部点，$|F|=(1-\eta)m$。低于 $h$ 的点至多 $2d^{h-1}$。有重复的 $h$ 次点至多 $d^{h-1}$，因为可记录最小重复字母并删去它的两次出现。由 (3)、(6)、(7)，
$$
\eta\le3(4K^2)^K/d+3K/d+3K(K+1)u\le 10K^2u,
\qquad
\eta(Z+4K+5)<10^{-5}.
\tag{8}
$$
为使常数可直接核查，$u<10^{-4(K+1)}K^{-(K+1)/2}\le10^{-4(K+1)}/K^2$，且 $(4K^2)^K/d=(4K^2u)^K u$。函数 $v\log_2(1/v)$ 在 $0<v<1/4$ 递增，故 $u Z=u K(K+1)\log_2(1/u)\le10^{-4(K+1)}(K+1)(4(K+1)\log_2 10+2\log_2 K)/K$。这些界同时给出前面使用的 $2uZ<0.001$。次数 $h$ 因而至少为二，否则 $d\ge(1-\eta)m$。后者与 $W\le0,e<m$ 矛盾，因为有一个二次点的较小字母成本至多 $Q/2$，令 $q=\lfloor Q\rfloor\ge2$，原点及这个单位点贡献 $|L|\ge q+\lfloor q/2\rfloor\ge4q/3$，而 $c\le qm$。

从此可用 $\sigma\le h+\eta Z$，$|P|\le3hm/d$。再由 (5) 用 $F$ 的影子得到
$$
m\ge(d/(3h))^h(1-\eta)^{h-1}\ge (d/(4h))^h.
\tag{9}
$$

## 有序成本的比较

令
$$
\epsilon=\frac1{1000h},\qquad p=\frac{\epsilon}{4h}.
$$
对 $x\in F$ 将其字母成本递增排列为 $t_{(1)}(x),\ldots,t_{(h)}(x)$，取 $a_k$ 为 $F$ 上 $t_{(k)}$ 的第 $\lceil pm\rceil$ 小的值。

**引理。** 对任意 $k$，满足 $J_x<\epsilon$ 且 $t_{(k)}(x)>a_k+\epsilon$ 的 $x\in F$ 不足 $pm$ 个。

**证明。** 反设有至少 $pm$ 个，从这些点中均匀取 $X$。另从 $t_{(k)}\le a_k$ 的 $F$ 中独立均匀取 $Y$。以下求和均在模 $m$ 的循环群进行，字母用生成元的余数表示。截面内每个子词都由其总余数唯一确定。

记 $s=h-k+1$。从 $X$ 的最大 $s$ 个字母中均匀抽一个 $\xi$，记 $A=\sum X-\xi$。将 $Y$ 最小的 $k$ 个字母均匀随机排列为 $\zeta_1,\ldots,\zeta_k$，总和记 $Z_0$。对所有 $j$，$A+\zeta_j$ 都是左元素的余数，因为实际权重减少量严格大于 $m\epsilon$。故
$$
H(A+\zeta_j)\le\log|P|,\qquad
H(A)\ge H(X)+\log s-\log d.
\tag{10}
$$
第二式由 $(A,\xi)$ 可恢复 $X$ 及被删字母得到。这里 $H$ 表示 Shannon 熵，区别于点误差 $H_x$。

置 $D_0=k\log d-\log(k!)-H(Z_0)$。知道 $Z_0$ 后，其余 $h-k$ 个字母至多有 $d^{h-k}/(h-k)!$ 种选法。由 (9) 得
$$
0\le D_0\le h\log(4h)+\log(1/p)-\log(k!(h-k)!)
\le h\log24+\log(1/p).
\tag{11}
$$
最后用 $h!\ge(h/\exp(1))^h$ 及 $\binom hk\le2^h$。随机排列给出 $H(\zeta_1,\ldots,\zeta_k)=H(Z_0)+\log(k!)$。因而
$$
H(A+Z_0)\le k\log|P|-(k-1)H(A)+D_0.
\tag{12}
$$
这是 [Svoray 引理 8.2(2)](https://arxiv.org/pdf/2612.15621v1#page=64) 的应用。直接地，把 $\zeta_j$ 逐个加入 $A$。第 $j$ 步的熵增不超过 $H(\zeta_j)-H(\zeta_j\mid A+\zeta_j,\zeta_{<j})$。末项至少为 $H(\zeta_j\mid\zeta_{<j})+H(A)-H(A+\zeta_j)$，这是条件链式法则及独立性。求和后用 (10) 即得 (12)。

设 $S'=\sum X+Z_0$，$\Delta=H(S')-H(X)\ge0$，因为给定 $Z_0$ 后 $S'$ 确定 $X$。独立性给出 $H(X\mid S')=H(Z_0)-\Delta$。用 (10)、(12) 并从 $S'$ 减去已知的 $\xi$ 得

$$
\begin{aligned}
H(\xi\mid S')
&\le \log d+H(A+Z_0)-H(S')\\
&\le \log s +k\log\frac{3h}{sp}+D_0-\Delta.
\end{aligned}
\tag{13}
$$

另一方面，$X$ 的前 $k-1$ 项至多有 $d^{k-1}/(k-1)!$ 种选择。其余 $s$ 个字母均匀随机打乱后，每项的条件分布正是 $\xi$ 给定 $S'$ 的条件分布。所以
$$
H(X\mid S')\le(k-1)\log d-\log((k-1)!)+s H(\xi\mid S')-\log(s!).
$$
代入 (13)，利用 $s\log s-\log(s!)\le s$ 并舍去 $-(s-1)\Delta$，得到
$$
\log d\le\log k+s+sk\log\frac{3h}{sp}+(s+1)D_0.
\tag{14}
$$
右侧严格小于 $(K+1)^2(\log 10^4+\tfrac12\log K)$。可将两边除以 $(K+1)^2$ 检查。用 $sk\le(h+1)^2/4$，$s\log(h/s)\le h/\exp(1)$，(11) 及 $p^{-1}=4000h^2$，右侧除后至多为
$$
\frac{\log K+K}{(K+1)^2}
+\tfrac14\log12000+\tfrac12\log K+
\frac1{\exp(1)}+\log24+\frac{\log(4000K^2)}{K+1}.
$$
首尾两个分式在 $K\ge3$ 分别小于 $0.3,2.63$，其余常数项之和小于 $6$。这与对 $d$ 的假设矛盾。引理得证。

$F$ 内至少 $(\epsilon-\eta)m$ 个点有 $J_x<\epsilon$。上面引理排除的例外合计不足 $hpm$，故至少有一个早位置的点在所有字母上都有 $t_{(k)}\le a_k+\epsilon$。另一方面，除不足 $hpm$ 个点外，$F$ 上所有 $t_{(k)}\ge a_k$。因此
$$
C-h\epsilon\le\sum_k a_k\le C+1.
\tag{15}
$$

## 删除字母后的严格增量

令 $d|\partial F|=h|F|(1+\gamma)$。当各字母互异时，按 (5) 的投影方法计入所有排列，得
$$
(h!|F|)^{h-1}\le((h-1)!|\partial F|)^h,\qquad
\Lambda:=\frac{h!|F|}{d^h}\ge(1+\gamma)^{-h}.
$$

证明 $\Lambda<1-1/64$。否则独立均匀抽取 $h$ 个字母，落在 $F$ 的某个排列上的概率至少 $1-1/64$，条件分布在 $F$ 上均匀。因此成本和减去 $C$ 距全相位均匀分布的总变差至多 $1/64+\eta<0.016$。全相位在频率 $2\pi$ 的特征函数为零，在频率 $\pi$ 的模为 $1/[m\sin(\pi/(2m))]\ge 2/\pi$。记单个独立字母成本的特征函数在这两个频率的模分别为 $v,u$，则
$$
u^h>0.63-0.032=0.598,\qquad v^h<0.032.
$$
旋转单位复随机变量使其均值非负实，实部平方的均值至少是均值的平方，故 $2u^2\le1+v$。由凸性 $u^h\le(1+v^{h/2})/2$，推出 $v^h>0.196^2>0.032$，矛盾。这沿用 [Svoray 引理 5.1](https://arxiv.org/pdf/2612.15621v1#page=25) 的两频率思路。于是 $h\gamma\ge-\log\Lambda>1/64$。

从 $\partial F$ 出发的 $d|\partial F|$ 次单位延伸中，进入 $F$ 的恰为 $h|F|$ 次。进入其他 $h$ 次点的至多 $h\eta m$ 次，其余都受阻，且起点深度至少一。因此
$$
B/m\ge(1-\eta)/64-h\eta.
\tag{16}
$$

## 用全相位消去导子

令 $G(J)=\sum_k\lceil a_k-J\rceil$。每个 $ma_k$ 是整数，故 $G$ 在完整相位网格上的平均值恰为 $\sum a_k$。由 (15)，$G-C\le h+1$。在除不足 $hpm$ 个点外的 $F$ 上有 $R_x\ge G(J_x)$。对其他 $h$ 次及以下的点，用 (2) 得 $R_x-C\ge-h$。对次数高于 $h$ 的全部点，用 (4) 及 $s_x\le Z$，得到这些点的 $C-R_x$ 总和至多为 $(h+Z+3)\eta m$。综合即得
$$
\frac1m\sum_x(R_x-C)
\ge -h\epsilon-(2h+1)hp-(Z+3h+5)\eta.
$$
与 (16) 合并，用 (8)、$h\epsilon=1/1000$、$p=1/(4000h^2)$，推出 $W>0$。这证明了 (1)。

## 范围

该证明只在 $m\le d^K$ 且 $d$ 超过显式阈值时排除非正例。若 $K$ 随 $d$ 大到违反阈值，或固定 $d$ 而任由 $m$ 变化，则没有得到全称结论。
