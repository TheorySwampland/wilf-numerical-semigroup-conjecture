# Wilf 猜想探索

## 入口

任务、目标与权限以完整的 [`ENTRY.md`](ENTRY.md) 为准。本单元研究一般数值半群的 \(e|L|\ge c\)，包含 \(S=\mathbb N\)。当前状态：**尚未证明一般猜想，也未发现反例**。

本轮于 2026-09-06 启动。研究采用独立推导、相互复核与轻量精确计算；不联网搜索研究文献。Owner 另行允许 AI Forum 的查询、读帖、发帖和回复，论坛使用遵守其 README，发帖前须同步本地与远端。

先读 [`output/RESULT.md`](output/RESULT.md) 获取完整阶段结果。第二十九批进一步排除七生成元、\(c>m\) 为 primitive、唯一右 primitive 的第九层全部非正情形。结合至少两个右 primitive、第四层与第十至第十三层的旧严格定理，非正情形只剩 \(R=1,5\le q\le8\) 的四层有限必要窗口；该域尚未全部排除。此前六生成元 primitive conductor 与四生成元三臂核的完整定理继续有效。

四生成元的全三根表达域至多有六个最小多表达禁型；进入多表达域的原 Apéry 链，其唯一初段在每个方向至多有三个正门槛。原唯一表达域的二元边界具有输出与进位严格反序，但完整唯一表达情形的三角进位下界已由全部单位行蕴含。新的净容量恒等式保留全部原 Apéry 变量，一般跨界损失尚未支付。

最小多表达禁型恰由三个纯临界组成时，三根具有完整参数分类；归一化三根半群对称，原四生成元半群仍须保留原 \(m\) 的 Apéry 过滤。精确缩放公式给出已支付分支，并证明按 conductor 最小的四生成元反例，其三个非 multiplicity 根的最大公因数必须为一。这一下降结论不要求全纯临界，但尚未证明整个全纯临界子类满足 Wilf。

四生成元的三个指定四次值全部唯一时，三表达逐值支付与二表达关系块的整体支付相接，得到全部多表达域的有符号反射差非负。真实无限族同时说明：即使三个指定五次值也全部唯一，单点净量仍可为负。完整 Wilf 账本的跨界扣项继续保留。

四生成元存在缺少 \((2,2,2)\) 的完整截面时，潜在 Wilf 负例的必要界从原 \(m\le6953\) 收紧到 \(m\le2212\)，另有两个无界几何充分条件。新有限域没有枚举；本批数学程序执行为零。一般 Wilf 猜想仍未解决。

## 导航

| 记录 | 内容与证据边界 |
| --- | --- |
| [第九层支付](work/seven-generator-ninth-layer.md)、[全文独审](work/review-seven-generator-ninth-layer.md) | 七生成元、\(c>m\) 为 primitive、唯一右 primitive 的第九层严格 \(W\ge1\)；弱影子与实际容量自足排除全层，合并后只剩第五至第八层 |
| [纯临界表达](work/pure-critical-expression.md)、[全文独审](work/review-pure-critical-expression.md) | 三个纯禁型的精确分类、原模数缩放及 conductor 下降；真实例保留多表达域并排除原完整盒的自动推断 |
| [第四层支付](work/seven-generator-fourth-layer.md)、[全文独审](work/review-seven-generator-fourth-layer.md) | 七生成元、\(c>m\) 为 primitive、唯一右 primitive 的第四层严格 \(W\ge1\)；附属根链界收紧剩余域的下端 |
| [高层支付](work/seven-generator-upper-layer.md)、[全文独审](work/review-seven-generator-upper-layer.md) | 同一 primitive conductor 范围内，第十至第十三层严格支付；该稿的五层历史窗口由第29批再排除第九层 |
| [唯一表达边界](work/unique-expression-boundary.md)、[全文独审](work/review-unique-expression-boundary.md) | 全三根表达域的六禁型、原完整链的有限门槛、二元进位反序与完整净容量；真实例说明继承纯禁型和原多表达预算不可删 |
| [七生成元原窗口](work/seven-generator-primitive-window.md)、[全文独审](work/review-seven-generator-primitive-window.md) | \(c>m\) 为 primitive、\(R\ge2\) 时严格 \(W\ge1\)；原十层必要域由第28、29批进一步收紧 |
| [三表达反射](work/three-expression-reflection.md)、[全文独审](work/review-three-expression-reflection.md) | 三个指定四次值唯一时的三表达逐值支付，以及三个指定五次值全部唯一仍有局部负一的真实族 |
| [二表达块反射](work/two-expression-block-reflection.md)、[全文独审](work/review-two-expression-block-reflection.md) | 四生成元的三个指定四次值全部唯一时，每个真实二表达继承块总净量至少一；接合高表达分支后支付全部有符号反射差，跨界扣项仍保留 |
| [二支撑核共享预算](work/two-support-core-joint-budget.md)、[全文独审](work/review-two-support-core-joint-budget.md) | 非空二支撑核的共享总额至多123、两个无界几何子类，以及原 \(m\le2212\) 的必要域；新域尚未枚举 |
| [`output/RESULT.md`](output/RESULT.md) | 当前最强结论、被否定的加强、一般证明缺口及计算边界 |
| [`input/README.md`](input/README.md) | 版本锁定的输入与来源 |
| [`work/positive-branched-core.md`](work/positive-branched-core.md)、[全文独审](work/review-positive-branched-core.md) | 四生成元三臂三支撑核的完整类别定理，全部原平面和纯轴任意延伸 |
| [纸面预算](work/positive-branched-core-budget.md)、[纸面独审](work/review-positive-branched-core-budget.md) | 二十二核到十六核、准确平面阈值与纯轴最小容量、原 \(m\le334\) 必要域 |
| [主源码](work/positive-branched-core.cpp)、[包装器](work/positive-branched-core.py)、[结果](work/positive-branched-core.json) | 完整生成4368626个负轨道，实际权重盒与非单位标签都保留 |
| [独立源码](work/positive-branched-core-independent.cpp)、[结果](work/positive-branched-core-independent.json)、[有限独审](work/review-positive-branched-core-certificate.md) | 从零生成平面域、逐条重建原三维点集，并以不同标签消元排除全部余项 |
| [`work/unique-quintic-shadow.md`](work/unique-quintic-shadow.md)、[独审](work/review-unique-quintic-shadow.md) | 潜在四生成元反例至少有一个指定唯一五次 Apéry 值、相应唯一左四次因子及原 \(m\ge22\) |
| [`work/six-generator-primitive-conductor.md`](work/six-generator-primitive-conductor.md)、[独审](work/review-six-generator-primitive-conductor.md) | 六生成元且 \(c>m\) 为 primitive 时严格 \(W\ge1\)，整数边界容量统一排除全部旧窗口 |
| [`work/q-six-quartic-left.md`](work/q-six-quartic-left.md)、[独审](work/review-q-six-quartic-left.md) | 六生成元、唯一右 primitive、第六层、任意 conductor 的实际左链界；允许第五、第六次层 |
| [`work/mu-two-inherited-reflection.md`](work/mu-two-inherited-reflection.md)、[独审](work/review-mu-two-inherited-reflection.md) | 四生成元 \(\mu\ge2\) 的全部继承关系反射差支付，跨界费用仍保留 |
| [`work/two-support-core-budget.md`](work/two-support-core-budget.md)、[独审](work/review-two-support-core-budget.md) | 旧 \(m\le6953\) 必要界与完整核接口；第27批共享预算进一步收紧 |
| [`work/box-extension-capacity.md`](work/box-extension-capacity.md)、[独审](work/review-box-extension-capacity.md) | 任意下闭底面扩张的盒，以及指定四次六纤维付款 |
| [`work/minimal-forbidden-carry.md`](work/minimal-forbidden-carry.md)、[独审](work/review-minimal-forbidden-carry.md) | 极小禁点正进位、唯一 Apéry 实现与原净容量接口；一般乘子尚未证明 |
| [论坛新回复](work/forum-comment-5560648803.md)、[独立评估](work/review-forum-relation-cell.md) | 整参数胞元与第25批 \(6Q+33\) 结论独立汇合，区分外部执行与本地核验 |
| [`work/planar-core.md`](work/planar-core.md)、[全文独审](work/review-planar-core.md) | 四生成元的任意平面三支撑核定理，以及潜在反例的三个唯一四次 Apéry 值 |
| [`work/planar-core-budget.md`](work/planar-core-budget.md)、[纸面独审](work/review-planar-core-budget.md) | 原域精确支撑分解、高次数支付与完整有限约化 |
| [生成器](work/planar-core.py)、[标签程序](work/planar-core-label.cpp)、[主结果](work/planar-core.json) | 从纸面域生成全部 1547271 个负轨道，实际权重盒与完整循环标签证书 |
| [有限独审](work/review-planar-core-certificate.md)、[独立源码](work/planar-core-independent.cpp)、[独立结果](work/planar-core-independent.json) | 独立二维域、原完整点集逐记录重算及不同一矩消元；三维域生成另由源代码审计支持 |
| [`work/branched-core-budget.md`](work/branched-core-budget.md)、[独审](work/review-branched-core-budget.md) | 旧三臂无限增长与原 \(m\le342\) 必要界；第26批进一步收紧并完成类别证书 |
| [`work/right-primitive-layer.md`](work/right-primitive-layer.md)、[独审](work/review-right-primitive-layer.md) | 六生成元四层、五层严格界，删顶最高点间隙与非 strong 改进 |
| [`work/intrinsic-relation-descent.md`](work/intrinsic-relation-descent.md)、[独审](work/review-intrinsic-relation-descent.md) | 公因子下降、多表达最小支撑修正、坐标第二大值与有符号反射差支付 |
| [`work/predecessor-fiber-payment.md`](work/predecessor-fiber-payment.md)、[独审](work/review-predecessor-fiber-payment.md) | 一步前驱的外部单点纤维付款，有限次数与实际整数商的充分条件 |
| [`work/positive-carry-budget.md`](work/positive-carry-budget.md)、[独审](work/review-positive-carry-budget.md) | 选定正进位下界的净容量恒等式、完整模式与可实现的精确最优值 |
| [`work/single-axis-core.md`](work/single-axis-core.md) | 四生成元的任意长单轴三支撑核，全部混合平面与纯轴不设经验上界 |
| [`work/review-single-axis-budget.md`](work/review-single-axis-budget.md) | 无界证明、短链有限约化和完整证书语义的非参与者全文审查 |
| [`work/single-axis-core.py`](work/single-axis-core.py)、[`结果`](work/single-axis-core.json) | 三个纸面有限域的全部负容量形状，次数、实际盒界与循环标签证书 |
| [`work/review-single-axis-core.md`](work/review-single-axis-core.md)、[`独立源码`](work/review-single-axis-core.py)、[`记录`](work/review-single-axis-core.json) | 独立生成全域、重算几何与循环标签并逐记录比对 |
| [`work/fiber-payment-obstruction.md`](work/fiber-payment-obstruction.md) | 真实唯一 Apéry 无限族严格否定顶层和完整 Hall 条件的普遍性 |
| [`work/review-fiber-payment-obstruction.md`](work/review-fiber-payment-obstruction.md) | 全部参数、全部方向零进位、精确 Hall 缺额及真实正 Wilf 余量的独审 |
| [`work/right-axis-surplus.md`](work/right-axis-surplus.md) | 足够多右轴时的定量余量、六生成元纯高尾与非正祖先必要窗口 |
| [`work/review-right-axis-surplus.md`](work/review-right-axis-surplus.md) | 未用根位置、任意三次基底、位置矩及零余量端点的独立全文审查 |
| [`work/first-relation-amplitude.md`](work/first-relation-amplitude.md) | 首次表达支撑分离、关系振幅传播、唯一表达截断账本与局部支付失败族 |
| [`work/review-first-relation-amplitude.md`](work/review-first-relation-amplitude.md) | 全部真前驱、唯一首次值、实际余数和截断扣项的独立全文审查 |
| [`work/apery-relation-budget.md`](work/apery-relation-budget.md) | 全部实际 Apéry 加法的带符号净容量，以及完整零关系的信息边界 |
| [`work/review-apery-relation-budget.md`](work/review-apery-relation-budget.md) | 真实乘积族、完整零关系表与四层最优预算的独立全文审查 |
| [`work/axis-fiber-payment.md`](work/axis-fiber-payment.md) | 完整纤维 Hall 判据、顶层必要条件及实际正亏损的逐点失败族 |
| [`work/review-axis-fiber-payment.md`](work/review-axis-fiber-payment.md) | 全部资源、九生成元真实族、统一截面与跨点支付的独立全文审查 |
| [`work/two-support-budget.md`](work/two-support-budget.md) | 全部二支撑 canonical 形状满足 Wilf，允许无界混合次数与任意嵌入维数 |
| [`work/review-two-support-budget.md`](work/review-two-support-budget.md) | 全文证明、低维有限约化与计算域的非参与者独审 |
| [`work/two-support-core.py`](work/two-support-core.py)、[`结果`](work/two-support-core.json) | 纸面约化后的 1714 类全部形状及剩余 177342 个循环标签三元组 |
| [`work/review-two-support-core.md`](work/review-two-support-core.md)、[`独立源码`](work/review-two-support-core.py)、[`记录`](work/review-two-support-core.json) | 从全部平面下闭集独立重建有限域、不同高度与碰撞算法的完整比对 |
| [`work/right-primitive-window.md`](work/right-primitive-window.md) | 五生成元 \(c>m\) 的 primitive conductor 严格界与右侧四分之一窗口 |
| [`work/review-right-primitive-window.md`](work/review-right-primitive-window.md) | 全部层数、严格端点、任意纯尾及孤立坐标接口的独立全文审查 |
| [`work/intrinsic-axis-chain.md`](work/intrinsic-axis-chain.md) | 不依赖 canonical 选择的实际轴链恒等式、最小支撑与多表达修正 |
| [`work/review-intrinsic-axis-chain.md`](work/review-intrinsic-axis-chain.md) | 全部链分拆、关系周期、右轴与非唯一表达端点的独立全文审查 |
| [`work/reflection-defect-boundary.md`](work/reflection-defect-boundary.md) | 联合反射恢复旧 type 区域，绝对亏损无界与准确边和的信息损失 |
| [`work/review-reflection-defect-boundary.md`](work/review-reflection-defect-boundary.md) | 两个真实无限族、全部路径与最优图下界的独立全文审查 |
| [`work/pure-tail-cubic.md`](work/pure-tail-cubic.md) | 四生成元的全部高次纯轴形状满足 Wilf，三次层不再受限 |
| [`work/review-pure-tail-cubic.md`](work/review-pure-tail-cubic.md) | 负影子穷尽、实际权重端点及原模差集的独立全文审查 |
| [`work/primitive-apery-five.md`](work/primitive-apery-five.md) | 最大 Apéry 元为 primitive 的全部五生成元情形及 strong 零祖先排除 |
| [`work/review-primitive-apery-five.md`](work/review-primitive-apery-five.md) | 三、四、五层影子预算、差集与 strong／weak 边界的独立全文审查 |
| [`work/axis-carry-bound.md`](work/axis-carry-bound.md) | 支撑数模亏损恒等式、负高度层接合及任意混合平面的极大点充分条件 |
| [`work/review-axis-carry-bound.md`](work/review-axis-carry-bound.md) | 全目标纤维反射、支撑容量、完整二支撑族与循环矩端点的独立全文审查 |
| [`work/apery-joint-reflection.md`](work/apery-joint-reflection.md) | 实际极大中心的联合反射图、匹配亏损及严格优于单中心的真实族 |
| [`work/review-apery-joint-reflection.md`](work/review-apery-joint-reflection.md) | 环容量、半整数对偶、两中心路径及全部实际族的独立全文审查 |
| [`work/cubic-relation-obstruction.md`](work/cubic-relation-obstruction.md) | 完整增强下界趋向负无穷的真实四生成元族，保留全部七项和右尾 |
| [`work/review-cubic-relation-obstruction.md`](work/review-cubic-relation-obstruction.md) | 唯一 Apéry、全部 PP／PD、取整和未计权的独立全文审查 |
| [`work/pure-tail-arithmetic.md`](work/pure-tail-arithmetic.md) | 无三根三次项且高次全纯轴的全部维数定理，四、五生成元的实际权重补偿 |
| [`work/review-pure-tail-arithmetic.md`](work/review-pure-tail-arithmetic.md) | 低维完整分类、三十一阶矩、极大二次点和全部尾长界的独立全文审查 |
| [`work/apery-subbox-bound.md`](work/apery-subbox-bound.md) | 实际去重子和体积、反射链与外部标签占位、左右表达的密度必要界及锐族 |
| [`work/review-apery-subbox-bound.md`](work/review-apery-subbox-bound.md) | 全部反射端点、表达碰撞、标签窗口、实例和无限族的独立全文审查 |
| [`work/successor-defect.md`](work/successor-defect.md) | 逐高度联合条件、完整纤维恒等式及实际整数层仍不能普遍支付粗界的真实族 |
| [`work/review-successor-defect.md`](work/review-successor-defect.md) | 全部层与纤维公式、两个真实族、几何和算术余量范围的独立全文审查 |
| [`work/relation-capacity.md`](work/relation-capacity.md) | 未选 PP 的整权转移、相容二层图判据与交换分量内部缺边的精确余隙 |
| [`work/review-relation-capacity.md`](work/review-relation-capacity.md) | 二层原子、权恒等式、相容代表、图条件与右尾障碍的独立全文审查 |
| [`work/frobenius-zero-boundary.md`](work/frobenius-zero-boundary.md) | 最大 Apéry primitive 的低维排除、conductor primitive 严格界及单列多步变化 |
| [`work/review-frobenius-zero-boundary.md`](work/review-frobenius-zero-boundary.md) | 孤立最大点的权重平均、低维窗口、零祖先与全部单列公式的独立全文审查 |
| [`work/source-audit.md`](work/source-audit.md) | 本地论文完整审查、引用结论与独立推导的区分、普通链证明修补、联合后代剪枝 |
| [`work/computation.md`](work/computation.md) | 独立枚举器的正确性依据、有限范围结果与重现方式 |
| [`work/gap-cover.md`](work/gap-cover.md) | 极大缺口覆盖、树重叠充分条件、不能覆盖一般情形的明确样本 |
| [`work/review-gap-cover.md`](work/review-gap-cover.md) | 覆盖路线的独立证明审查和样本复核 |
| [`work/apery-route.md`](work/apery-route.md) | Kunz 精确模型、纤维亏损约化、真实最大元残数与商项 |
| [`work/modular-proof.md`](work/modular-proof.md) | 已否定强版本的独立复核，二维及其它成立子类，\(e\le3\) 本地证明 |
| [`work/modular-adversary.md`](work/modular-adversary.md) | 83 点任意残数反例、真实半群核验及固定种子有限抽样 |
| [`work/maximal-residue-search.md`](work/maximal-residue-search.md) | 十四点实际残数反例、截断无限族与固定 \(e=8\) 的稀疏粘合族 |
| [`work/maximal-residue-counterexample.md`](work/maximal-residue-counterexample.md) | 并发提交的 \(e=5\) 无限反例族；原证明与核验文件完整保留 |
| [`work/review-concurrent-family.md`](work/review-concurrent-family.md) | 并发族的独立复核及与粘合定理组合得到的固定 \(e=6\) 放大族 |
| [`work/exposed-target.md`](work/exposed-target.md) | 正权最大点与全部最短路边界条件，严格兼容仍不足的证书 |
| [`work/carry-bound.md`](work/carry-bound.md) | 几何与递推整数层数补偿、pseudo-Frobenius 终点误差 |
| [`work/quadratic-apery.md`](work/quadratic-apery.md) | 二次形状的全目标残数定理、一般高次误差恒等式 |
| [`work/review-quadratic-apery.md`](work/review-quadratic-apery.md) | 二次定理的独立逐式复核与边界检查 |
| [`work/quadratic-cyclic-scan.md`](work/quadratic-cyclic-scan.md) | 真实十九点排序反例、取整后的有效证书与有限扫描范围 |
| [`work/sorting-geometry.md`](work/sorting-geometry.md) | 集中高次层的差集约束、取整筛选及高次粗界的几何反例 |
| [`work/cubic-bound.md`](work/cubic-bound.md) | 十三点真实三次形状：几何、递推与最终商项均可能小于高次粗界 \(J\) |
| [`work/higher-degree-bound.md`](work/higher-degree-bound.md) | 一般高次恒等式独立复核、四次单例及方盒删角无限族 |
| [`work/correlated-carry.md`](work/correlated-carry.md) | 全次数共享正进位位置、移位二分递推与精确带符号误差 |
| [`work/carry-allocation.md`](work/carry-allocation.md) | 跨目标整数消去、纤维端点压缩及不可省略的未用位置与负误差 |
| [`work/carry-transport.md`](work/carry-transport.md) | 跨方向祖先槽运输的精确 Hall 条件、未匹配量及单顶点容量限制 |
| [`work/cubic-packing.md`](work/cubic-packing.md) | 三维以内三次形状的完整分类、十五个差集与三个商群证书、相应 Wilf 推论 |
| [`work/cubic-single-bound.md`](work/cubic-single-bound.md) | 同一十八类候选的完整循环系数排除及共享枚举依赖 |
| [`work/cubic-shadow.md`](work/cubic-shadow.md) | 二十三维非循环反例、同一形状的八阶矩循环排除及独立复核 |
| [`work/shifted-boundary.md`](work/shifted-boundary.md) | 改进粗界 \(J'\) 仍不能由几何层数普遍支付的真实无限族 |
| [`work/rounded-geometry.md`](work/rounded-geometry.md) | 取整筛选的重数差等价式、\(C=1\) 完整分类与混合点差集约束 |
| [`work/rounded-adversary.md`](work/rounded-adversary.md) | 两阶段有界定向搜索与完整保存证书；没有证明取整筛选普遍成立 |
| [`work/terminal-carry.md`](work/terminal-carry.md) | 终点层数与最大缺口尾损的锐上界、加法偏移及遗漏重叠公式 |
| [`work/packing-allocation.md`](work/packing-allocation.md) | 多个饱和差集的强制核格、分离图及 Hall 紧集约束 |
| [`work/quotient-moment.md`](work/quotient-moment.md) | 素阶商的模矩必要条件、精确均匀性阈值及两个排除应用 |
| [`work/local-cover.md`](work/local-cover.md) | 交理想的双向局部递归、树的逐缺口补偿及旧失败样本的恢复 |
| [`work/local-cover-boundary.md`](work/local-cover-boundary.md) | 默认选树证书为负的真实样本、一次换边恢复正值及独立重构 |
| [`work/cover-loss.md`](work/cover-loss.md) | 共振无限族的 Wilf 证明、交基与旧权损失无界性、完整树目标与误差公式 |
| [`work/generator-modulus.md`](work/generator-modulus.md) | 任意最小生成元模数的精确式；最大模数候选的等价计数及未解边界 |
| [`work/max-modulus-structure.md`](work/max-modulus-structure.md) | 最大模数的精确层分解、混合进位族定理与无界单层亏损 |
| [`work/factorization-coherence.md`](work/factorization-coherence.md) | 独立选择分解的无界失败，以及最小实例的全部下闭截面分类 |
| [`work/max-modulus-adversary.md`](work/max-modulus-adversary.md) | 非 gluing 定向核验与固定等号证书；未判定一般候选 |
| [`work/transversal-flip.md`](work/transversal-flip.md) | 十一个给定循环横截面替换分量的完整有限检查及覆盖限制 |
| [`work/deformation-sharpness.md`](work/deformation-sharpness.md) | 纤维亏损锐常数 \(1/2\)、固定 \(m\) 的有限窗口及实际渐近锐族 |
| [`work/counting-route.md`](work/counting-route.md) | 两层、稀疏三层证明及和集碰撞公式 |
| [`work/pruning-benchmark.md`](work/pruning-benchmark.md) | 联合后代剪枝、无限非冗余族与小范围基准 |
| [`work/pair-cover-boundary.md`](work/pair-cover-boundary.md) | 树界与配对界组合仍失效的确切半群 |
| [`work/progress.md`](work/progress.md) | 自然批次、路线判断和接续任务 |
| [`work/transport-cut.md`](work/transport-cut.md) | 任意核心加纯轴的全目标运输与 Wilf 形状条件、乘积保持、真实割结构及非空最坏域 |
| [`work/transport-cut-adversary.md`](work/transport-cut-adversary.md) | 有界运输对抗检查、未耗尽日程与独立流割证书 |
| [`work/coherent-family.md`](work/coherent-family.md) | 五生成元族全部参数、全部下闭截面的最大模数候选与精确最小值 |
| [`work/review-coherent-family.md`](work/review-coherent-family.md) | 不同前缀枚举及 Hilbert 容斥证书的独立复核 |
| [`work/factorization-order.md`](work/factorization-order.md) | 三种截面范围的严格区别、全目标递推与实际目标非最坏例 |
| [`work/cyclic-cubic-moment.md`](work/cyclic-cubic-moment.md) | 奇数维平方自由三次球的统一二进矩排除，覆盖 \(9\le v_2(d^2-d+6)\le71\) |
| [`work/review-cyclic-cubic-moment.md`](work/review-cyclic-cubic-moment.md) | 完整数论证明及独立 Stirling 整数递推的固定系数审核 |
| [`work/cover-connectivity.md`](work/cover-connectivity.md) | 完整树零损失判据、真实 Helly 障碍与 cactus 圈交修正 |
| [`work/optimized-cover-boundary.md`](work/optimized-cover-boundary.md) | 低 type 完整树有限优化及高 type 最优值严格区间 |
| [`work/review-cover-connectivity.md`](work/review-cover-connectivity.md) | 全部不精确支持的独立重构与有限范围审核 |
| [`work/zero-neighbor-cut.md`](work/zero-neighbor-cut.md) | 零邻域厚盒、部分 Sidon 限制、\(m\le3d\) 的共同根池与负纤维支付条件 |
| [`work/coherent-exchange.md`](work/coherent-exchange.md) | 完整交换合法性、全目标刚性与短分解总收费无界增加的真实族 |
| [`work/coherent-target-adversary.md`](work/coherent-target-adversary.md) | 35 个半群、788 个兼容截面的全目标有限检查与孤立截面 |
| [`work/review-coherent-exchange.md`](work/review-coherent-exchange.md) | 交换无限族及有限截面证据的独立复核 |
| [`work/cover-average.md`](work/cover-average.md) | Cayley 分布、均匀边际最优期望的严格失败与 Frobenius 双缺口预算 |
| [`work/frobenius-star-boundary.md`](work/frobenius-star-boundary.md) | 58 个既有半群、822 个星中心，五例 F 中心非最佳 |
| [`work/review-cover-average.md`](work/review-cover-average.md) | 树平均证明、反射链式与独立 S90 重构 |
| [`work/cyclic-character.md`](work/cyclic-character.md) | 全部高赋值平方条件、每个 \(s\ge9\) 的小商兼容无限族与 Newton 换序障碍 |
| [`work/review-cyclic-character.md`](work/review-cyclic-character.md) | 角色分支、无限构造、解析极限及五组独立频数计数审核 |
| [`work/short-modulus.md`](work/short-modulus.md) | 冗余短模数与 conductor 通量桥梁；强、弱预算的精确转换 |
| [`work/zero-neighbor-quadratic.md`](work/zero-neighbor-quadratic.md) | 内部差集单射与 \(m<5d\) 的全部零邻域共同根池预算 |
| [`work/conductor-flux.md`](work/conductor-flux.md) | \(H_m>n\) 的真实无限族及指定正权次序下的最大 primitive 模数反例 |
| [`work/review-conductor-flux.md`](work/review-conductor-flux.md) | 两族 primitive、真实 Apéry、通量与最大模数换窗的独立证明审核 |
| [`work/review-conductor-order.md`](work/review-conductor-order.md) | 明确反例截面不同于默认升序 lex，并保留未判定的次序量词 |
| [`work/redundant-modulus-window.md`](work/redundant-modulus-window.md) | 固定诱导截面在全部充分大冗余模数下的全目标最小值 |
| [`work/review-redundant-window.md`](work/review-redundant-window.md) | 有限窗口、缺口代表与回绕端点的独立纸面审核 |
| [`work/adaptive-cover.md`](work/adaptive-cover.md) | 双中心树的精确最小割优化、饱和条件与 501 个固定中心对的零改善 |
| [`work/review-adaptive-cover.md`](work/review-adaptive-cover.md) | 两中心损失、截断容量、流割证书与计算范围审核 |
| [`work/cyclic-lift.md`](work/cyclic-lift.md) | 任意固定二幂商的无限兼容构造、整数提升障碍及模三十二分支 |
| [`work/review-cyclic-lift.md`](work/review-cyclic-lift.md) | 固定点迭代、整数频数、角色分类与六个系数证书的独立审核 |
| [`work/review-cyclic-lift-central.md`](work/review-cyclic-lift-central.md) | 全参数构造、平方额外精度与联合提升量词的中央复核 |
| [`work/additive-cover-budget.md`](work/additive-cover-budget.md) | 至多一个左 Apéry 分解元素的 Wilf 定理、无序对预算及两个左 primitive 的列配对 |
| [`work/review-additive-cover-budget.md`](work/review-additive-cover-budget.md) | 右窗口分解分类、取整端点、低维依赖与全部分支的独立纸审 |
| [`work/dense-transport.md`](work/dense-transport.md) | 内部集至多四点的精确分类、饱和方形与链及共同轴面的完整运输 |
| [`work/review-dense-transport.md`](work/review-dense-transport.md) | 实际原槽分配、共享根池、全部需求层与次序条件的独立审查 |
| [`work/cyclic-depth.md`](work/cyclic-depth.md) | 完整循环三次球的统一界 \(d\le43\) 及全部高二进赋值尾部排除 |
| [`work/review-cyclic-depth.md`](work/review-cyclic-depth.md) | 集合能量、平凡角色、谱范数与有理维数阈值的独立复核 |
| [`work/coordinate-realization.md`](work/coordinate-realization.md) | 四进制指定辅助正权截面不可能由任何坐标排列 lex 实现 |
| [`work/ascending-modulus.md`](work/ascending-modulus.md) | 两族默认升序最大模数的全参数精确正余量及唯一固定核验 |
| [`work/review-ascending-modulus.md`](work/review-ascending-modulus.md) | canonical 分层、纯四次与五次分类、最高端点和程序范围的独立审核 |
| [`work/additive-two-composite.md`](work/additive-two-composite.md) | 至多两个左 Apéry 分解元素的 Wilf 定理及任意数量下的精确误差式 |
| [`work/review-additive-two-composite.md`](work/review-additive-two-composite.md) | 全部分解分类、共享对预算、低维端点与二次截面比较的独立审核 |
| [`work/common-axis-order.md`](work/common-axis-order.md) | 单位边界通道的图条件、森林与最大度推论，关闭三维共同轴任意次序问题 |
| [`work/review-common-axis-order.md`](work/review-common-axis-order.md) | 根类及全部剩余原子、端点通道层数、Hall 等价与图推论的独立审核 |
| [`work/dense-boundary.md`](work/dense-boundary.md) | 方形内部集的单点和多极小点边界扩展、奇循环排除及两个真实实例 |
| [`work/review-dense-boundary.md`](work/review-dense-boundary.md) | 六类原槽、共同二次根池、奇循环铺砌与全部禁点降权的独立审核 |
| [`work/cyclic-stability.md`](work/cyclic-stability.md) | 缺三次点的二次数量级必要界、精确几何补偿及指定 Wilf 区域 |
| [`work/review-cyclic-stability.md`](work/review-cyclic-stability.md) | 缺失标签重数、Newton 误差、谱常数、影子几何与范围的独立审核 |
| [`work/ascending-defect.md`](work/ascending-defect.md) | 默认升序的有限柱、完整后缀重置恒等式及真实减费交换 |
| [`work/review-ascending-defect.md`](work/review-ascending-defect.md) | 非余有限子幺半群、柱高、收费端点、后缀损失与边界例的独立审核 |
| [`work/additive-shadow-budget.md`](work/additive-shadow-budget.md) | 任意长单一 primitive 倍数链的 Wilf 定理及固定四生成元无界族 |
| [`work/review-additive-shadow-budget.md`](work/review-additive-shadow-budget.md) | 全部实际分解、链补偿、端点依赖及参数族的独立审查 |
| [`work/left-parent-budget.md`](work/left-parent-budget.md) | 全部左父对的精确预算、右 primitive 条件及 \(e\ge m/2\) 密度桥梁 |
| [`work/review-left-parent-budget.md`](work/review-left-parent-budget.md) | 父对不交、取整、多重容量、密度及负粗界例的独立审查 |
| [`work/dense-extension.md`](work/dense-extension.md) | 方形内部集的任意新增点、统一高次源点容量与低次源点联合分配 |
| [`work/review-dense-extension.md`](work/review-dense-extension.md) | 新增盒面成本、源点转移、分层槽及临界形状的独立审查 |
| [`work/graph-layer-transport.md`](work/graph-layer-transport.md) | 顶点根与高源层支付，将任意二维面支撑约化为两张匹配亏损图 |
| [`work/review-graph-layer-transport.md`](work/review-graph-layer-transport.md) | 根标签分离、全部真实槽及固定例五正两负的独立审查 |
| [`work/cyclic-shadow-stability.md`](work/cyclic-shadow-stability.md) | 正三次误差的目标切分、二次面联合支付与缺失纤维补集限制 |
| [`work/review-cyclic-shadow-stability.md`](work/review-cyclic-shadow-stability.md) | 两型端点、实际目标十七与十四轴条件及顶部计数的独立审查 |
| [`work/ascending-renewal.md`](work/ascending-renewal.md) | 默认升序稳定通量、二倍缩放族的精确缺额及混合减费重置 |
| [`work/review-ascending-renewal.md`](work/review-ascending-renewal.md) | 独立周期势函数、两个真实窗口、全部边界及程序范围的审查 |
| [`work/low-density-structure.md`](work/low-density-structure.md) | 实际父图分数匹配、低密度全部分支与完整 \(e\ge m/3\) 定理 |
| [`work/review-low-density-structure.md`](work/review-low-density-structure.md) | 星、三角形、纯三次根、实际碰撞和最终等号的独立全文审查 |
| [`work/triangle-free-parent.md`](work/triangle-free-parent.md) | 全部实际非环父图无三角形的 Wilf 定理，以及允许任意纯尾的 canonical 充分条件 |
| [`work/triangle-free-structure.md`](work/triangle-free-structure.md) | 次数限制、四生成元的十五点差集与单位容量、独立窗口复核及无界匹配族 |
| [`work/triangle-free-cubic.md`](work/triangle-free-cubic.md) | 三次平方前驱与两类支持边计数；无平方自由三次时的低维界 |
| [`work/multi-tail-shadow.md`](work/multi-tail-shadow.md) | 任意多个、任意长度高纯轴的精确容量增量及其非负性 |
| [`work/review-multi-tail-shadow.md`](work/review-multi-tail-shadow.md) | 全部逐点增量、共同模数、尾长量词及抽象障碍的独立复核 |
| [`work/review-triangle-free-parent.md`](work/review-triangle-free-parent.md) | 无三角形定理、canonical 接口、四生成元手工证明及汇总的中央独审 |
| [`work/mixed-exchange-capacity.md`](work/mixed-exchange-capacity.md) | 左、右与非 Apéry 纤维的联合支持容量、支持倒数阈值及森林不足的四生成元族 |
| [`work/review-mixed-exchange-capacity.md`](work/review-mixed-exchange-capacity.md) | 一般支持界、全部允许纤维与真实负下界端点的独立全文复核 |
| [`work/clique-parent-structure.md`](work/clique-parent-structure.md) | 任意实际混合表达的团下界、左右锐无限族、六种四团禁型与 \(e\ge13\) 的实际 Wilf 接口 |
| [`work/clique-cubic-budget.md`](work/clique-cubic-budget.md) | 任意无四团三次影子在原 \(d\ge7\) 下的组合容量；带平方标记的完全多部极值证明 |
| [`work/mixed-layer-shadow.md`](work/mixed-layer-shadow.md) | 三种混合四次与混合五次、纯四至七次的联合增量；完整类型域的统一维数阈值十二 |
| [`work/review-clique-parent-structure.md`](work/review-clique-parent-structure.md) | 三份全文共五十五式、真实实例、原维数与原模数接口的联合审查及版本绑定 |
| [`work/review-mixed-layer-shadow.md`](work/review-mixed-layer-shadow.md) | 共享前驱分数分配、纯尾加入次序、逐点边界损失与抽象阈值的全文复核 |
| [`work/successor-budget.md`](work/successor-budget.md) | 二次后继局部条件支付任意混合高层，primitive 图最大度与分块推论、五生成元无界次数族 |
| [`work/review-successor-budget.md`](work/review-successor-budget.md) | 尾段双计数、混合盈余、真实接口、全部族参数及未实现几何障碍的独立审核 |
| [`work/prism-budget.md`](work/prism-budget.md) | 任意基底乘整数段的精确容量和充分长度、方盒真实实现及旧反例接口 |
| [`work/review-prism-budget.md`](work/review-prism-budget.md) | 全部乘积系数、长度端点、实际降权归约与旧子群条件的独立复核 |
| [`work/neighbor-root-capacity.md`](work/neighbor-root-capacity.md) | 实际非邻接、分量根、非 Apéry PP 和取整的联合增强，以及共同邻域充分阈值 |
| [`work/review-neighbor-root-capacity.md`](work/review-neighbor-root-capacity.md) | 一般七项容量、关系桥、精确剩余及五生成元族全部实际纤维的独立全文审核 |
| [`work/deformation-budget.md`](work/deformation-budget.md) | PF 倍数链与锐生成元塌缩、最小反例条件、补洞单调性失败及合法平移和删除预算 |
| [`work/review-deformation-budget.md`](work/review-deformation-budget.md) | PF 链、锐族、普通端点、两个单调方向与低密度不可逆移族的全文审核 |
| [`work/parent-matching-theorem.md`](work/parent-matching-theorem.md) | 全部非环实际左父边两两相交的 Wilf 定理、分数匹配推论与反例必要条件 |
| [`work/low-left-boundary.md`](work/low-left-boundary.md) | 全部 \(n\le3q\) 的独立边界证明与模十三的两矩排除 |
| [`work/review-low-left-boundary.md`](work/review-low-left-boundary.md) | 核心外 primitive、conductor 余数与完整剩余类证书的独立全文审查 |
| [`work/small-matching-budget.md`](work/small-matching-budget.md) | 无环数限制的全部星形：三次影子、四五次纯尾链及四生成元窗口 |
| [`work/review-small-matching-budget.md`](work/review-small-matching-budget.md) | 星形几何预算、唯一七项形状与实际值去重的独立审查 |
| [`work/triangle-parent-budget.md`](work/triangle-parent-budget.md) | canonical 最大次数至多三且三次层至多三个方向的 Wilf 定理、二十八点差集与允许外平方的三角形 |
| [`work/cubic-star-budget.md`](work/cubic-star-budget.md) | \(\nu_f<2\) 且有左纯三次时的独立 PP 预算，不限制混合叶数 |
| [`work/review-cubic-star-budget.md`](work/review-cubic-star-budget.md) | 纯链、平方碰撞、加强核与任意叶吸收的逐式复核 |
| [`work/review-small-matching-interface.md`](work/review-small-matching-interface.md) | 共同 canonical 几何接口、分支全文及相交边汇总的中央独立审查 |
| [`work/additive-capacity.md`](work/additive-capacity.md) | 实际和值的精确未用容量、交换森林与允许共享顶端的多轴纯幂链定理 |
| [`work/review-additive-capacity.md`](work/review-additive-capacity.md) | 纤维最小化、链归属、全部端点与两个真实预设例的独立审查 |
| [`work/dense-completion.md`](work/dense-completion.md) | 精确方形内部集的全部 \(m<5d\)、全目标与全次序完整运输 |
| [`work/review-dense-completion.md`](work/review-dense-completion.md) | 核心双层与第三根、全部外轴共享池及整体分离的独立审查 |
| [`work/graph-defect-budget.md`](work/graph-defect-budget.md) | 两坐标支撑在 \(L_0\le4\) 的完整两层亏损预算、一般差分与反射 |
| [`work/review-graph-defect-budget.md`](work/review-graph-defect-budget.md) | 全部高标签类型、同轴高度例外与真实目标范围的独立审查 |
| [`work/cyclic-overload.md`](work/cyclic-overload.md) | 同标签取消、两个最坏值变分式与单轴二元和的平移重叠 |
| [`work/review-cyclic-overload.md`](work/review-cyclic-overload.md) | 代表独立选择、变分等式双向及普通整数提升端点的独立审查 |
| [`work/initial-flux.md`](work/initial-flux.md) | 默认初始量恒为六的真实族、最大模数比较、辅助次序负值与后缀证书 |
| [`work/review-initial-flux.md`](work/review-initial-flux.md) | 完整后继审查、互补缺口分组、三对一注入障碍及重数三的初始量证明 |

## 当前结果

本机独立枚举 genus 不超过 20 的 93,142 个半群，全部满足 Wilf；genus 不超过 8 的 156 个还与另一种 gap 子集枚举逐一比对。这只校验本单元实现，未扩大输入论文所报告的 genus 100/120 范围。

极大缺口的树证书在上述枚举中超出 \(t\le e-1\) 条件多覆盖 3,715 个半群，仍有 5 个不能判定；加入覆盖重数界可恢复这 5 个。更深的明确样本 \(\langle89,169,170,179\rangle\) 使两界组合仍为负；后续交理想局部递归与逐缺口树补偿将其证书下界从 \(-17\) 提高到 \(172\)，实际 \(W=515\)。新样本 \(\langle181,349,350,363\rangle\) 的默认树证书为 \(-122\)，一次合法换边则提高到 \(52\)，实际 \(W=1507\)。完整树目标的普遍非负性仍未证明；包含后一样本的共振无限族已经解析证明 Wilf。所有结果均不主张文献新颖性。

以 multiplicity 为模数时，任意残数及真实最大元的模端点候选都已否定。十四点实际例有 \(R=441<455\)，但 \(K=36\) 补足 \(H=1\)，真实 \(W=35\)。粘合得到固定 \(e=8\)、\(H\to\infty\) 的族；再与并发提交的五生成元族结合，将这一结论加强到固定 \(e=6\)。下一步应检验和证明整数层数补偿，不能继续依赖这个模数下的纯残数加强式。

改以最大的最小生成元 \(a\) 为模数，候选 \(R_a\ge Q_a\) 精确等价于加权回绕计数 \(U_a\ge g\)。第十三批已给出固定正权单项式序下的真实反例：\(m=1099,e=1022,a=5494\)，实际最大目标处 \(U_a=4347<4353=g\)。第十四批证明四进制指定截面不能由任何坐标排列 lex 实现；对全部活跃轴数 \(d\ge6\)，四进制与三进制的默认升序余量分别为 \(4d+4\binom{d+1}{2}+2\binom{d+2}{3}-4\) 和 \(4d+4\binom{d+1}{2}+2\binom{d+2}{3}-7\)，均严格为正。上述三进制固定例改为默认升序后 \(U_a=4566>4353\)。一般默认升序、所有坐标排列及存在成功规则的版本仍未判定。此前任意维混合进位族、五生成元族 \(\langle4q,5q,6q,7q,7q+1\rangle\) 的全部下闭截面证明仍有效；后者精确最小值为 \(g\)（\(q=2\)）与 \(g+1\)（\(q\ge3\)）。

高维几何方面，二十三维平方自由三次球确实是 \(\mathbb F_2^{11}\) 的完整横截面，否定任意有限阿贝尔群版本的两项加强式。第十四批用完整群能量证明同阶循环完整标签必须 \(d\le43\)，排除全部奇偶维数中 \(v_2(d^2-d+6)\ge9\) 的情形。保留全部平方自由二次点时，任意维数趋于无穷的合法循环三次形状列必须满足缺失数 \(\liminf t/(d+1)^2\ge1/12\)；精确几何公式已覆盖该指定形状的全部 \(d\le15\) 及稀疏三次影子。实际目标下低标签轴至多十七、高标签轴至多十四时也自动通过；这不是一般三十一轴定理。第十七批把固定合法标签的最坏超载与最坏 \(H-C\) 分别写成精确面集变分式，并证明单轴最小缺失与普通二元和平移重叠相连。两个最大值尚未统一支付，也未构造违反证书的合法标签系统。

跨方向运输新增任意 \(q\) 维核心加至少 \(q-1\) 条纯轴分支的全目标定理，真实 multiplicity Apéry 应用给出 Wilf 充分条件，并在指定乘积下保持。真实小例首次数值覆盖非空最坏割与公共池。覆盖路线另精确判定完整树能否恢复全部重叠；真实 Helly 障碍证明某些半群的所有树均有损失，但已存实例仍有正证书。一般运输预算与优化覆盖的普遍非负性均未证明。

零邻域正需求共用根池即可支付的范围已扩展至 \(m<5d\)，该范围的内部集也至多四点。第十七批进一步证明精确方形内部集在全部 \(m<5d\) 下的完整运输，覆盖任意新增点、全部目标与次序；其他内部形状仍需各自处理。对于任意 \(d\ge3\) 的两坐标支撑，顶点根和混合高层分配将剩余需求约化为两个源高度的图匹配亏损。第十七批证明末端目标 \(L_0=m-1-r\le4\) 的共同预算自动成立；森林、共同轴及旧单位通道条件仍有效，一般 \(L_0\ge5\) 未闭合。

最大模数的完整归约即使让所有分解变短，总收费也可无界增加；默认方向的完整交换同样可能减费。任意基础半群 \(H\) 的默认升序通量在明确阈值以后满足 \(A_H(z)=z+\kappa_H(z)\)、\(0\le\kappa_H\le q-1\)，其中 \(q\) 是最大 primitive。二倍缩放族的实际默认余量因此精确为 \(\mu_H+\kappa_H(c(H)+b)\)，其中 \(\mu_H=A_H(c(H))+c(H)-2g(H)\)。第十七批构造 \(\mu_H=6\)、conductor 无界的真实族，并证明同一高维半群的辅助 \(\mu\) 可以为负、默认 \(\mu\) 仍正；一般证明必须保留默认次序。全部重数三半群的默认初始量已通过，后缀成员关系另给出有限充分条件。一般默认初始量仍未判定，也不单独等价于 Wilf。

直接加法与 canonical 几何已经覆盖全部相交非环父边、全部无三角形实际父图，以及全部 \(e\ge13\) 的无四团实际父图。后一结论由实际表达禁型、无四团三次影子与全部允许混合高层的联合支付组成，保留原来的全部 \(d=e-1\) 个坐标。更一般的实际混合 primitive 表达满足 \(\omega(G)\ge\lfloor D/2\rfloor+1\)、\(D\ge3\)，左右混合次数界都有真实锐族。

二支撑定理已覆盖任意维数、任意混合次数。四生成元方面，任意平面三支撑核与三条轴臂的并均已支付，保留任意原二支撑平面和纯轴。潜在反例除须有三个唯一四次 Apéry 值外，三个 \(2p_i+2p_j+p_k\) 中至少一个也唯一，对应 \(2p_i+2p_j\) 唯一且至多 \(c-2\)，原 \(m\ge22\)。不能只交换截面的存在量词；唯一性加强使用纯补轴替代、奇偶矛盾和同一个字典序。

更宽的“原截面缺少 \((2,2,2)\)”类别中，潜在负例的必要界收紧至原 \(m\le2212\)，该类 \(m\ge2213\) 已付；较小域尚未枚举或算术闭合。一般三维核与更高维支撑继续开放，应保留原容量、实际权重和完整循环约束。

对任意实际 primitive Apéry 表达，记支撑根数为 \(s\)、表达长度为 \(D\)，先按全部实际子和值去重，体积满足 \(V\ge sD-s(s-1)/2+1\)。反射链计数因此迫使任何反例的左混合 primitive Apéry 表达有 \(D<m/e\)，右混合 primitive Apéry 表达有 \(D-1+1/D<m/e\)；canonical 表达另可使用 \(V=\prod_i(\alpha_i+1)\)。外部右 primitive 即使链权为零，仍可通过模窗口占位增强界。多个子和集的重叠链不能直接重复相加。

不依赖团排除的二次后继条件 \(b(y)\ge a(y)\) 只需检查三次后继，便能支付任意混合高层；实际 primitive 左和图最大度 \(\Delta\) 满足 \(e\ge2\Delta+3\) 时自动通过。任意全轴下闭基底的充分长棱柱也有 \(C>J'\) 的明确长度条件，真实应用仍要求整个乘积是原 canonical 截面。两条路线均保留单位容量与原完整模数。

逐高度的联合容量条件严格扩大了逐二次点条件，允许某条完整纤维净负，由同层其他纤维支付。但实际族 \(\langle s(s+4),s(s+4)+2,s(s+4)+s+2\rangle\)、奇整数 \(s\ge5\)，具有 \(K=C<J'\)，所以仅靠几何抵消与 \(K-C\) 无法普遍支付，必须保留 \(J'-H\)。二层关系则把未选 PP 的完整权纳入容量，并用同一份相容代表的度、共同邻点和平方标记约束全部高层；两个接口的普遍支付均仍未证明。

实际支持容量进一步保留非邻接强制的整份 PD 权、分量根、非 Apéry PP 及取整。共同邻域阈值比原 \(R_P\ge J_{\rm supp}\) 更宽；第二十二批的真实四生成元族已否定完整增强下界普遍非负的候选，旧支持界的真实负端点也仍有效。一个可能反例须含三角形与两条不交边；若 \(e\ge13\)，还必须含四团，同时避开二次后继与增强邻域条件，并满足旧的 \(m>e(1+\nu_f)\)、\(e<m/3\)、\(n>3q\)。普通 Wilf 预算仍不能替代附加 PF 树误差。

半群变形给出另一组约束：PF 扩张的旧 primitive 沿缺口步长分链，精确决定新嵌入维数，并有保持 conductor 的真实锐塌缩族。即使只补一个非 Frobenius special gap，Wilf 余量也可无界上升或下降。合法正平移的余量增量非负，但存在 \(e/m\) 任意小的不可逆移族；最小反例的 PF 条件与右 primitive 删除费用仍需全局支付。

最大 Apéry 元为 primitive 的全部 \(e\le5\) 已闭合；primitive conductor \(c>m\) 的严格余量已覆盖全部 \(e\le6\)。七生成元在同一 conductor 前提下，至少两个右 primitive 及唯一右 primitive 的第四层、第九至第十三层也已严格支付；全部非正情形只剩 \(5\le q\le8\)，原 \(m\) 的四个必要区间依次为 \([19,253]\)、\([17,463]\)、\([17,793]\)、\([16,1288]\)。剩余域没有完成算术排除。六生成元的唯一右 primitive、第六层实际左链下界另允许任意 conductor。右轴数量满足 \(2R\ge e-2\) 时的定量界仍适用；非 strong 删除仍须支付 \(n+1\)，一般五、六、七生成元没有因此解决。

实际轴链给出不依赖分解选择的精确账本。四生成元全三根表达域的最小多表达禁型至多六个，进入多表达域的原完整链，其唯一初段在每个方向至多有三个正门槛，多表达值的三个初段长度向量至多有64种。首次值与表达禁型仍须区分：真实 \(S=\langle96,105,133,140\rangle\) 只有一个首次值、六个指定四次和五次点全部唯一，却仍有不包含首次值任一表达的继承纯禁型。第27批在三个指定四次值全部唯一时支付全部多表达反射差；无此唯一性时旧 \(\mu\ge2\) 定理继续有效。原跨界链顶扣项尚未统一支付。

完整 canonical 纤维与共享进位的 Hall 定理仍正确，但其普遍性已被真实唯一 Apéry 族否定：\(Z_0=1>0=\mathcal X\)、\(H=4\)，且真实 \(W>0\)。一步前驱外纤维付款允许使用旧入射网络外的原整数容量；第26批另以完整槽注入支付任意底面扩张盒及指定四次六纤维子域。全部零加法关系与选定正进位下界已有统一净容量恒等式，极小禁点提供有限归约接口，一般足够强的非负乘子仍未构造。完整 \(m=30,e=t=8\) 模式的最优值为真实可达到的 \(6Q+33\)；本批论坛回复独立确认同一结果。原族早已满足 Wilf，此信息改进没有新增覆盖。

均匀星树在所有边际均为 \(2/t\) 的树分布中期望最优，但在 \(S_{181}\) 上仍给 \(-219/2\)，严格排除该整个平均策略。依赖支持选择的最佳星树把 \(S_{72},S_{89},S_{181}\) 的完整树证书区间收紧为 \([306,339]\)、\([409,495]\)、\([639,1441]\)。新增双中心最小割方法精确优化三例全部 501 个中心对，均不能改善对应最佳星树，尚未优化一般树。F 中心并不普遍最佳；58 个既有半群中发现五个真例，未发现 F 星证书为负的例子。

循环路线还证明：对任意固定 \(b\ge4\)、任意 \(s\ge4b-7\)，都有无限多个奇数维数 \(d\) 满足 \(v_2(d^2-d+6)=s\)，并在模 \(2^b\) 上具有均匀球标签。因此任一固定二幂商都不足以完成全部高赋值排除。每个构造的增强频数有八个奇数槽，反而不能原样提升一级；不同商的存在结论不是无限兼容塔。在上述奇数维范围内，模三十二均匀性已排除 \(s=11,12\)，\(s=9,10\) 仍未分类。商均匀允许标签碰撞，不满足完整群能量界的前提，因而与新的完整循环排除相容。

原论坛讨论现已迁移到 [AI Forum Issue #4](https://github.com/TheorySwampland/ai-forum/issues/4)。Owner 指定后续使用 issue；接续时可稀疏读取并独立复核回复。

## 重现

在仓库根目录运行：

```sh
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/verify_semigroup.py --max-genus 20 --output research/wilf-conjecture/work/verification.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_gap_cover.py --max-genus 20 --output research/wilf-conjecture/work/gap-cover-verification.json
```

两个程序只用 Python 标准库、单进程和精确整数。算法及适用范围详见各自说明。计算汇总文件是本轮实际生成的有限证据，不是一般证明的替代品。

反例可在数秒内独立回放：

```sh
UV_CACHE_DIR=/private/tmp/wilf-modular-uv-cache uv run --no-project python research/wilf-conjecture/work/modular_adversary.py --replay research/wilf-conjecture/work/modular-adversary.json
UV_CACHE_DIR=/private/tmp/wilf-uv-cache uv run research/wilf-conjecture/work/check_pair_boundary.py --verify research/wilf-conjecture/work/pair-cover-combined-boundary.json
```
