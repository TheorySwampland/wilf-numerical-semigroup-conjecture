# 局部覆盖预算的独立复核

## 结论

完整重读 [ENTRY.md](../ENTRY.md)，逐式审查 [local-cover.md](local-cover.md)、完整审查 [local-cover-check.py](local-cover-check.py) 的数据依赖，并解析核对 [local-cover-verification.json](local-cover-verification.json) 后，结论为：**交理想递归、局部上下界与全局逐缺口补偿均成立；没有发现循环使用真实覆盖重数来制造下界的问题。**

另用不导入原半群模块或原核验脚本的标准库实现，独立重构 \(S=\langle89,169,170,179\rangle\)。在尚未构造任何真实覆盖集合 \(C(x)\) 或重数 \(d(x)\) 时，先算出完整递归界与数值证书 \(172\)；随后才构造真实覆盖进行对照。全部上下界、10,700 个非空交判据、4,258 个未来缺口交并表示，以及 157 条非零补偿见证均通过。原作者的三个文件未作修改，未重跑搜索，未联网。

该结果证明了给定充分条件的有效性及本例的适用性；没有证明新证书对所有数值半群非负。

## 证明审查

### 缺口分支与交理想

对非 PF 缺口 \(x\)，集合 \(P_x\) 必非空。若 \(f\in C(x)\)，则 \(f-x>0\) 属于 \(S\)，从其生成元分解取一个 \(p\) 可得 \(f-(x+p)\in S\)。\(x+p\) 若属于 \(S\)，将迫使 \(f\in S\)，所以它必为缺口。因此

\[
C(x)=\bigcup_{p\in P_x}C(x+p)
\]

确实为等号。PF 基例中 \(P_x=\varnothing\)、\(C(x)=\{x\}\)：若还覆盖其他 \(f\ne x\)，则 \(f-x\in S\setminus\{0\}\)，与 PF 性质矛盾。

每个主理想 \(p+S\) 在剩余类 \(r\) 中是从 \(p+a_{[r-p]_m}\) 开始、步长为 \(m\) 的射线。交理想的起点因此是这些同余起点的最大值，原式 (2) 正确。若 \(f\) 共同覆盖分支 \(p,q\)，则

\[
f-x=v_r(\{p,q\})+km,
\qquad k\ge0.
\]

令 \(y=x+v_r(\{p,q\})\)。\(y\in S\) 会推出 \(f\in S\)，所以 \(y\) 为缺口，且 \(f\in C(y)\)。反向包含由交理想定义直接得到。故未来缺口并集的原式 (7) 为精确等式。

若 \(y-z\in S\setminus\{0\}\)，则 \(C(y)\subseteq C(z)\)，删除较大的 \(y\) 保留并集。不同 primitive \(p<q\) 的任意共同理想元素 \(v\) 满足 \(v-q\in S\setminus\{0\}\)：若该差为零，则 \(q-p\in S\)，违反 \(q\) 的最小性。因此

\[
v\ge q+m>q,p.
\]

这保证未来缺口严格大于两个子缺口，更不会依赖当前或更小的缺口。

### 双向递归的方向

对子分支集合 \(B\)，\(K_x(B)\) 确为一个共同终点最多出现的分支数量。对每个终点计数，得到 \(\sum_{p\in B}d(x+p)\le K_x(B)d(x)\)。代入未来下界并向上取整，原式 (6) 正确。singleton 有 \(K_x(B)=1\)，所以递归始终至少可传播单分支的已证下界。

原式 (7) 是若干未来覆盖集合的并，因此其基数下界可取最大未来下界，上界可取未来上界之和；交还分别包含于两个分支，故再取两者上界的较小值安全。这正是原式 (8)。候选集为空时，最大值和空和都取零，得到精确的空交界。

Bonferroni 下界必须减去交的**上界**，原式 (9) 的 \(U_x(p,q)\) 方向正确。局部树上界则必须减去交的**下界**，原式 (10) 的 \(L_x(p,q)\) 方向也正确：每个实际终点出现在 \(k\ge1\) 个子分支上，局部树在这些分支中诱导的边数不超过 \(k-1\)，所以从单集计数中减去树边交后仍至少计它一次。

取最大权局部树仅使这个有效上界更紧。单个子分支的树没有边；没有子分支的情形已由 PF 基例处理。再与 \(|\operatorname{PF}\cap[x,F]|\) 取最小值也安全，因为每个覆盖 \(x\) 的 PF 数都至少为 \(x\)。全部依赖严格指向更大缺口，故反向归纳给出

\[
1\le\ell(x)\le d(x)\le u(x).
\]

这一部分另交由未读取数值程序的独立子任务审查，得到相同结论。

### 全局逐缺口补偿

PF 树 \(T\) 在非空覆盖支持 \(C(x)\) 上诱导的是森林，所以

\[
k_T(x)\le d(x)-1.
\]

同时 \(\ell(x)-1\le d(x)-1\)。原式 (12) 的右端逐点恰为

\[
k_T(x)+\max\{0,\ell(x)-1-k_T(x)\}
=\max\{k_T(x),\ell(x)-1\}
\le d(x)-1.
\]

求和即得所需重叠下界，没有把两个全局下界重复相加。局部分支树的顶点是生成元，全局树的顶点是 PF 数；原程序也明确将两者分开。

## 实现的数据依赖

原程序在开始就建立 `support`，但逐行检查表明，真实重数不参与递归值的生成：

* 局部交是否非空由 `common_gap_mask` 与 Apéry 交理想起点决定；`common_support` 只用于断言一致性。
* `pair_lower`、`pair_upper` 只读取未来缺口的 `two_sided_lower`、`two_sided_upper`；实际交重数只出现在核验断言中。
* `two_sided_lower[x]` 由等权分支界与 Bonferroni 界取最大得到；`two_sided_upper[x]` 由局部树和已知 PF 位置得到。`support[x].bit_count()` 只用于检查或选取诊断样本，不回写这些界。
* 全局树选取需要终点对的交计数，\(k_T(x)\) 需要逐条树边的两个成员判断。这是该树证书明确允许的数据，不是拿 \(d(x)-1\) 当作补偿。最终新增项只使用已证的 \(\ell(x)\) 与树边计数。

因此原程序确实保留了真实覆盖作为验证工具，但可以在不读取真实 \(d(x)\) 的情况下生成同一份下界。下面的不同实现按这一顺序实际完成了计算。它仍使用半群成员关系、PF 集及给定树的终点对关系；没有声称这些输入本身免费，也没有把该方法描述成不访问任何覆盖关系的算法。

## 独立重构

独立实现从四个生成元做有限成员闭包，发现从 1441 开始的完整 89 个连续成员。结合加 89 的闭包，这一段证明后面再无 gap；1440 确为 gap，故 conductor 正确。Apéry 元素随后从成员表逐剩余类读取，没有使用原模块的 Dijkstra、gap 位掩码或原脚本的交判据实现。

递归使用普通集合及显式子集枚举；局部最大权树改用 Kruskal。全局阶段把已保存的 15 条 PF 树边作为待核验的有限证书，重新检查它们构成生成树，重新计算每条边权，并独立确认其总权达到完整 PF 图的最大生成树权。全局树可以依赖终点对交；递归界不读取这些值。

| 量 | 独立结果 |
| --- | ---: |
| \(m,e,c,g,n,t\) | \(89,4,1441,952,489,16\) |
| \(R_{\rm gap}\) | 872 |
| 固定项 \((e-1-t)n+R_{\rm gap}\) | −5485 |
| 仅等权非空交的重叠下界 | 1813 |
| 双向递归的重叠下界 | 5240 |
| 全局树权 \(B_T\) | 5468 |
| 非零逐缺口补偿数 | 157 |
| 补偿总额 | 189 |
| 旧树 Wilf 下界 | −17 |
| 新 Wilf 下界 | 172 |
| 最后才计算的实际 \(O,W\) | \(6000,515\) |

具体算术为

\[
-5485+5468=-17,
\qquad -5485+5468+189=172.
\]

952 个缺口全部满足 \(\ell\le d\le u\)，其中 322 个缺口的上下界相等。独立程序的 157 条补偿记录与 JSON 的 `topup_witness` 完整列表逐项一致，并非只核对总和。原文的局部损失点 \(x=1100\) 也被新递归恢复为 \(\ell(1100)=u(1100)=3\)；仅使用非空相交信息的旧界为 2。

此次只对 \(S_{89}\) 做了不同实现的完整递归。另对原 JSON 的四个固定例逐项核对表格、补偿列表的求和及源文件哈希，合计 73,363 个非空交检查的记载一致；没有把这些元数据核对说成四例的全部独立重算。

## 审查边界

结论是在原文设定的 \(S\ne\mathbb N\) 下成立；\(\mathbb N\) 不需要递归，Wilf 等号直接成立。本审查没有找到必须修复的数学或实现错误。

全局树先最大化 \(B_T\)，不保证同时最大化包含局部补偿后的总目标；原文已明确该限制。更关键的未闭合问题仍是：不能由目前递归保证所有半群均有 \((e-1-t)n+R_{\rm gap}+B_T+\text{补偿}\ge0\)。\(172>0\) 是固定实例的新证书，不是这一全局正性命题的证明。

## 复现

审查时原作者文件与 JSON 中记录的哈希一致：

* `local-cover-check.py`：`39edb98c1b3a74c76e41cbe1bacbe561d64ac0cbf85d377f4fba9a04bdcf87f1`。
* `verify_semigroup.py`：`bf6ebe6c8bfacd6c208434cbf12673ddbafe6740798d26487d0a76f5e3b40d88`。
* `local-cover-verification.json`：`4741c6d09ef5706eb12fc3d21ea977f0a8145632beca8d069c30a33d0a2c5dbb`。

下面是实际运行的完整独立脚本，SHA-256 为 `3508f22b44680db686059953287f4c510f88b9d594e2fab828aecaf34a3e472c`。保存为临时 Python 文件，在仓库根目录运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run --offline --no-project python <保存后的核验脚本路径>
```

脚本只用 Python 标准库；计算在单进程数秒内完成。代码先完成递归和证书，再进入标记清楚的实际覆盖审计阶段。预期输出 `status: passed`、`certificate: 172`、`local_intersection_checks: 10700`、`pair_union_checks: 4258`。检查使用 `assert`，故不要使用 `-O`。

```python
from itertools import combinations
import json
from pathlib import Path

P = (89, 169, 170, 179)
m = min(P)
member_table = [False] * 4096
member_table[0] = True
for value in range(1, len(member_table)):
    member_table[value] = any(value >= p and member_table[value - p] for p in P)
run = 0
for value, present in enumerate(member_table):
    run = run + 1 if present else 0
    if run == m:
        c = value - m + 1
        break
else:
    raise RuntimeError("No certified conductor block within the finite bound")

def member(value):
    return value >= 0 and (value >= c or member_table[value])

assert all(not any(member(a) and member(p-a) for a in range(1, p)) for p in P)
gap = tuple(x for x in range(c) if not member(x))
gap_set = set(gap)
PF = tuple(x for x in gap if all(member(x+p) for p in P))
apery = tuple(next(x for x in range(r, c+m, m) if member(x)) for r in range(m))

def subsets(items):
    return [part for count in range(1, len(items)+1) for part in combinations(items, count)]

def maximum_tree_weight(vertices, weights):
    if len(vertices) <= 1:
        return 0
    parent = {v: v for v in vertices}
    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v
    answer = 0
    for (a, b), weight in sorted(weights.items(), key=lambda item: (-item[1], item[0])):
        left, right = find(a), find(b)
        if left != right:
            parent[left] = right
            answer += weight
    assert len({find(v) for v in vertices}) == 1
    return answer

starts = {Q: tuple(max(p+apery[(r-p) % m] for p in Q) for r in range(m))
          for Q in subsets(P)}
weak, lower, upper = {}, {}, {}
pair_representation = {}
common_predicate = {}
for x in reversed(gap):
    children = tuple(p for p in P if x+p in gap_set)
    if not children:
        assert x in PF
        weak[x] = lower[x] = upper[x] = 1
        continue
    parts = subsets(children)
    common = {Q: any(x+v in gap_set for v in starts[Q]) for Q in parts}
    common_predicate[x] = common
    capacity = {B: max(len(Q) for Q in subsets(B) if common[Q]) for B in parts}
    weak[x] = max([1] + [(sum(weak[x+p] for p in B)+capacity[B]-1)//capacity[B]
                         for B in parts])
    pair_lower, pair_upper = {}, {}
    for p, q in combinations(children, 2):
        Y = {x+v for v in starts[p, q] if x+v in gap_set}
        minimal = tuple(sorted(y for y in Y if not any(z != y and member(y-z) for z in Y)))
        assert all(y > x+q and y > x+p for y in minimal)
        pair_representation[x, p, q] = minimal
        pair_lower[p, q] = max((lower[y] for y in minimal), default=0)
        pair_upper[p, q] = min(sum(upper[y] for y in minimal), upper[x+p], upper[x+q])
    candidates = [1, weak[x]]
    for B in parts:
        total = sum(lower[x+p] for p in B)
        candidates.append((total+capacity[B]-1)//capacity[B])
        candidates.append(total-sum(pair_upper[p, q] for p, q in combinations(B, 2)))
    lower[x] = max(candidates)
    upper[x] = min(sum(f >= x for f in PF),
                   sum(upper[x+p] for p in children)-maximum_tree_weight(children, pair_lower))

# Recursion is now complete: no C(x), d(x), or overlap count was used above.
saved_document = json.loads(Path(
    "research/wilf-conjecture/work/local-cover-verification.json").read_text())
saved = next(row for row in saved_document["example"] if row["m"] == m)
tree = tuple(tuple(edge["pf_pair"]) for edge in saved["terminal_tree"])
assert len(tree) == len(PF)-1
assert maximum_tree_weight(PF, {tuple(sorted(edge)): 1 for edge in tree}) == len(PF)-1
edge_weights = {(f, h): sum(member(f-x) and member(h-x) for x in gap)
                for f, h in combinations(PF, 2)}
tree_weight = sum(edge_weights[tuple(sorted(edge))] for edge in tree)
assert tree_weight == maximum_tree_weight(PF, edge_weights)
topups = []
for x in gap:
    counted = sum(member(f-x) and member(h-x) for f, h in tree)
    amount = max(0, lower[x]-1-counted)
    if amount:
        topups.append({"gap": x, "local_lower_bound": lower[x],
                       "induced_tree_edge_count": counted, "topup": amount})
left = tuple(x for x in range(c) if member(x))
tail = sum(len(left)-sum(a <= f for a in left) for f in PF)
common_term = (len(P)-1-len(PF))*len(left)+tail
certificate = common_term+tree_weight+sum(row["topup"] for row in topups)

# Only this audit phase forms exact coverage sets and multiplicities.
cover = {x: {f for f in PF if member(f-x)} for x in gap}
assert all(1 <= lower[x] <= len(cover[x]) <= upper[x] for x in gap)
for x, common in common_predicate.items():
    for Q, value in common.items():
        exact = set.intersection(*(cover[x+p] for p in Q))
        assert bool(exact) == value
for (x, p, q), minimal in pair_representation.items():
    represented = set().union(*(cover[y] for y in minimal))
    assert represented == cover[x+p] & cover[x+q]
overlap = sum(len(value)-1 for value in cover.values())
assert tree_weight+sum(row["topup"] for row in topups) <= overlap
assert common_term+overlap == len(P)*len(left)-c
assert topups == saved["topup_witness"]
for key, value in {
        "c": c, "g": len(gap), "left_count": len(left), "type": len(PF),
        "tail": tail, "overlap": overlap,
        "subset_uniform_overlap_lower_bound": sum(value-1 for value in weak.values()),
        "two_sided_overlap_lower_bound": sum(value-1 for value in lower.values()),
        "terminal_tree_weight": tree_weight,
        "tree_local_topup": sum(row["topup"] for row in topups),
        "tree_local_wilf_lower_bound": certificate,
        "two_sided_exact_gap_count": sum(lower[x] == upper[x] for x in gap),
    }.items():
    assert value == saved[key], (key, value, saved[key])
print(json.dumps({
    "status": "passed", "m": m, "c": c, "g": len(gap), "L": len(left),
    "type": len(PF), "PF": PF, "common_term": common_term,
    "subset_uniform_overlap_lower_bound": sum(value-1 for value in weak.values()),
    "two_sided_overlap_lower_bound": sum(value-1 for value in lower.values()),
    "tree_weight": tree_weight, "topup": sum(row["topup"] for row in topups),
    "positive_topup_gap_count": len(topups), "certificate": certificate,
    "actual_overlap_audit_only": overlap, "actual_W_audit_only": len(P)*len(left)-c,
    "local_intersection_checks": sum(len(row) for row in common_predicate.values()),
    "pair_union_checks": len(pair_representation),
    "exact_interval_count": sum(lower[x] == upper[x] for x in gap),
    "gap1100": {"lower": lower[1100], "upper": upper[1100],
                "cover_audit_only": sorted(cover[1100])},
}, indent=2))
```
