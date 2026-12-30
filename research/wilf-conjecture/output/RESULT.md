# 阶段结果

## 结论

截至 2026-09-07，**一般 Wilf 猜想尚未解决，没有发现 Wilf 反例**。本轮留下完整的局部证明、固定 multiplicity 的有限约化、失效充分条件的无限反例族及整数层数补偿公式。下述结果不主张文献新颖性；独立重建的已知情形不应称为扩大了文献已知范围。

任务与权限依据为 [`ENTRY.md`](../ENTRY.md)。本轮完整读取单元入口和本地输入论文，未通过互联网搜索研究文献；研究交流限于 Owner 另行允许的论坛访问，另按入口允许下载工具依赖。详细来源和输入引用定理的适用范围见 [`source-audit.md`](../work/source-audit.md)。

## 已证明部分

| 结果 | 完整证明与复核 |
| --- | --- |
| 四生成元存在一份完整 canonical 截面，其全部三支撑点有一个统一坐标恒为一时满足 Wilf；其余核、二支撑平面及纯轴均无经验大小限制 | [平面核定理](../work/planar-core.md)、[全文独审](../work/review-planar-core.md)、[纸面约化](../work/planar-core-budget.md)、[有限独审](../work/review-planar-core-certificate.md)；全部有限余项由实际权重盒或完整循环标签排除 |
| 四生成元潜在反例的三个 \(2p_i+p_j+p_k\) 必须均为唯一表达 Apéry 值，平方与六个 \(2p_i+p_j\) 均为唯一左 Apéry 值 | [平面核推论](../work/planar-core.md)、[全文独审](../work/review-planar-core.md)；对三种重复根分别成立，原 \(m\ge20\)，未闭合一般四生成元核 |
| 四生成元存在完整截面，其平移三支撑核为原点与三条轴臂之并时满足 Wilf，臂长可为零且任意延伸 | [三臂类别定理](../work/positive-branched-core.md)、[全文独审](../work/review-positive-branched-core.md)、[有限独审](../work/review-positive-branched-core-certificate.md)；4368626 个负轨道全部支付或排除 |
| 四生成元潜在反例的三个指定五次值 \(2p_i+2p_j+p_k\) 中至少一个唯一 Apéry，相应 \(2p_i+2p_j\) 唯一且位于左侧，原 \(m\ge22\) | [唯一五次值](../work/unique-quintic-shadow.md)、[全文独审](../work/review-unique-quintic-shadow.md)；不声称全部三个五次值唯一 |
| 六生成元且 \(c>m\) 为 primitive 时严格 \(W\ge1\)；primitive conductor 的唯一零端点是普通半群 \(m=c=6\) | [整数边界证明](../work/six-generator-primitive-conductor.md)、[全文独审](../work/review-six-generator-primitive-conductor.md)；全部剩余层数统一排除，包含 strong 与非 strong 原半群 |
| 六生成元 \(R=1,q=6\) 的任意 conductor 下，含四次点的完整截面给 \(n\ge m\)，整体 \(W\ge0\) | [第六层实际左链](../work/q-six-quartic-left.md)、[全文独审](../work/review-q-six-quartic-left.md)；允许纯四次和第五、第六次层；\(m>6,c<6m\) 时严格为正 |
| 七生成元且 \(c>m\) 为 primitive 时，全部非正情形只剩 \(R=1,5\le q\le8\) 的四层有限必要窗口 | [第九层](../work/seven-generator-ninth-layer.md)、[独审](../work/review-seven-generator-ninth-layer.md)，合并[原窗口](../work/seven-generator-primitive-window.md)、[第四层](../work/seven-generator-fourth-layer.md)及[高层](../work/seven-generator-upper-layer.md)；至少两个右 primitive 与第四、第九至第十三层全部严格支付，剩余四层未全部排除 |
| 三个非 multiplicity 根的全多表达最小禁型全部为纯临界时，具有完整参数分类与保留原 \(m\) 的缩放公式 | [纯临界分类](../work/pure-critical-expression.md)、[全文独审](../work/review-pure-critical-expression.md)；归一化三根半群对称，原 \(U,D\) 与 Apéry 过滤仍须保留，整个子类尚未支付 |
| 按 conductor 最小的四生成元 Wilf 反例，三个非 multiplicity 根的最大公因数必须为一 | [一般缩放与下降](../work/pure-critical-expression.md)、[全文独审](../work/review-pure-critical-expression.md)；不要求纯临界分类，下降后的四生成元半群未必仍在同一分类子类 |
| 四生成元的全三根表达域至多六个最小多表达禁型；进入多表达域的原完整链每方向至多三个正门槛、三方向门槛向量至多64种 | [唯一表达边界](../work/unique-expression-boundary.md)、[全文独审](../work/review-unique-expression-boundary.md)；区分原 Apéry 过滤与全表达域、首次值与继承纯禁型，不将原唯一域边界数误限为六 |
| 原唯一表达域的二元边界具有输出与进位严格反序；完整唯一表达时，其三角进位下界由全部单位行蕴含 | [边界与净容量证明](../work/unique-expression-boundary.md)、[全文独审](../work/review-unique-expression-boundary.md)；完整净容量保留全部原 Apéry 端点及多表达成本，一般充分乘子尚未构造 |
| 四生成元的三个指定四次值全部唯一时，每个二表达块总反射净量至少一，全部多表达域的有符号反射差非负 | [二表达块证明](../work/two-expression-block-reflection.md)、[全文独审](../work/review-two-expression-block-reflection.md)、[三表达支付](../work/three-expression-reflection.md)、[全文独审](../work/review-three-expression-reflection.md)；允许 \(\mu=1\)，完整 Wilf 账本仍保留跨界扣项 |
| 三个指定四次值和三个指定五次值全部唯一，仍不能保证逐值反射量非负 | [真实无限族](../work/three-expression-reflection.md)、[全文独审](../work/review-three-expression-reflection.md)；最大值处净量为负一，整体反射差严格正，真实 \(W=c>0\) |
| 四生成元 \(\mu\ge2\) 的全部继承关系反射差支付，无须四次值唯一性；另有公因子下降及需求修正 | [二整数层反射](../work/mu-two-inherited-reflection.md)、[全文独审](../work/review-mu-two-inherited-reflection.md)、[原关系下降](../work/intrinsic-relation-descent.md)；完整 Wilf 预算的跨界扣项仍保留 |
| 四生成元存在不含 \((2,2,2)\) 的完整截面时，全部潜在负例约化到原 \(m\le2212\)；该类 \(m\ge2213\) 已付 | [二支撑核共享预算](../work/two-support-core-joint-budget.md)、[全文独审](../work/review-two-support-core-joint-budget.md)；非空二支撑核的共享总额至多123，另有两个无界几何子类，剩余域尚未枚举 |
| 盒正层加任意下闭底面，以及指定四次六纤维区域，均有原容量 \(C\ge J_{\rm ax}\) | [底面扩张盒](../work/box-extension-capacity.md)、[全文独审](../work/review-box-extension-capacity.md)；两个真实实例完整重建，一般祖先付款仍未证明 |
| 极小禁点的单位正进位给完整唯一 Apéry 实现判据，并能进入原净容量不等式 | [极小禁点进位](../work/minimal-forbidden-carry.md)、[全文独审](../work/review-minimal-forbidden-carry.md)；全支撑高进位已由 primitive 条件蕴含，一般非负乘子尚未构造 |
| 一步前驱外部单点纤维的有限次数与实际整数商充分条件 | [前驱付款](../work/predecessor-fiber-payment.md)、[独审](../work/review-predecessor-fiber-payment.md)；直接支付 \(J_{\rm ax}\)，无需共享进位池，未声称全部形状均有此付款 |
| 选定正进位下界的带符号净容量恒等式；完整 \(m=30,e=t=8\) 模式的最优链数提高至 \(6Q+33\) 并由真实半群达到 | [部分正进位](../work/positive-carry-budget.md)、[独审](../work/review-positive-carry-budget.md)；单个差约束补齐全部正进位要求，原族早已满足 Wilf，没有新增覆盖 |
| 四生成元存在一份完整 canonical 截面，其全部三支撑点构成单轴链时满足 Wilf；二支撑平面和纯轴任意延伸 | [`single-axis-core.md`](../work/single-axis-core.md)、[`全文独审`](../work/review-single-axis-budget.md)、[`有限核心独审`](../work/review-single-axis-core.md)；任意链长，短链由纸面有限界和两套精确证书闭合 |
| 一般实际顶层条件与完整纤维 Hall 条件的普遍性均为假 | [`fiber-payment-obstruction.md`](../work/fiber-payment-obstruction.md)、[`全文独审`](../work/review-fiber-payment-obstruction.md)；真实唯一 Apéry 族满足 \(Z_0=1>0=\mathcal X\)，完整网络缺额恰为一，真实 \(W>0\) |
| 右轴数量足够时 \(W\ge U\)；六生成元的任意三次基底加纯尾 | [`right-axis-surplus.md`](../work/right-axis-surplus.md)、[`全文独审`](../work/review-right-axis-surplus.md)；一般界要求 \(2R\ge e-2\)，六生成元形状定理另需至少一个右 primitive；旧 primitive conductor 窗口已由第26批闭合 |
| 首次多表达支撑分离、关系振幅单调与唯一表达截断账本；首次目标单独支付规则失败 | [`first-relation-amplitude.md`](../work/first-relation-amplitude.md)、[`全文独审`](../work/review-first-relation-amplitude.md)；真实四生成元无限族，未否定完整实际容量判据 |
| 全部实际 Apéry 加法关系的带符号净容量证书，以及完整零关系不决定总链数的真实族 | [`apery-relation-budget.md`](../work/apery-relation-budget.md)、[`全文独审`](../work/review-apery-relation-budget.md)；准确等式预算严格加强，但原证书已支付该族，没有新 Wilf 覆盖 |
| 保留全部纤维与共享进位的精确 Hall 判据；真实固定 \(e=9\) 族在 \(H>0\) 时仍违反完整逐点支付 | [`axis-fiber-payment.md`](../work/axis-fiber-payment.md)、[`全文独审`](../work/review-axis-fiber-payment.md)；该族的全部 Hall 条件另有明确支付，判据本身不被本批一般反例否定 |
| 存在一份完整 canonical Apéry 截面，其每点支撑至多二，则全部嵌入维数满足 Wilf，混合次数任意 | [`two-support-budget.md`](../work/two-support-budget.md)、[`全文独审`](../work/review-two-support-budget.md)、[`有限核心独审`](../work/review-two-support-core.md)；等价于同一截面没有三异根三次项，四生成元的全部有限核心由两套算法重建 |
| \(e\le5,c>m\) 且 conductor 为 primitive 时 \(W\ge1\)；\(e=5\) 且存在右 primitive \(p\le c+\lfloor(m-1)/4\rfloor\) 时满足 Wilf | [`right-primitive-window.md`](../work/right-primitive-window.md)、[`全文独审`](../work/review-right-primitive-window.md)；后一条件另须 \(p\ge c\)，包括 ordinary，前一结论包含非 strong 删除 |
| 实际轴链恒等式与逐值最小支撑、多表达修正：\(W\ge C_{\rm int}-J_{\min}+2D_{\rm mult}\) | [`intrinsic-axis-chain.md`](../work/intrinsic-axis-chain.md)、[`全文独审`](../work/review-intrinsic-axis-chain.md)；无需 canonical 选择，未证明该下界普遍非负或扩大全部旧覆盖 |
| 联合反射恢复旧 type 区域；固定 \(e=3\) 的绝对匹配亏损无界，准确极大边和仍遗漏无界链权 | [`reflection-defect-boundary.md`](../work/reflection-defect-boundary.md)、[`全文独审`](../work/review-reflection-defect-boundary.md)；两个真实族均由原联合证书支付，不能据此否定其一般 Wilf 能力 |
| 四生成元中，同一份完整 canonical 集的全部四次及以上点为纯轴时满足 Wilf，三次层任意 | [`pure-tail-cubic.md`](../work/pure-tail-cubic.md)、[`全文独审`](../work/review-pure-tail-cubic.md)；保留原模数和实际权重，不声称一般四生成元定理 |
| 最大 Apéry 元为 primitive 的全部 \(e\le5\) Wilf；相应 strong conductor 删除的零余量祖先不存在 | [`primitive-apery-five.md`](../work/primitive-apery-five.md)、[`全文独审`](../work/review-primitive-apery-five.md)；不把五生成元非 strong 删除推广到未知的一般四生成元情形 |
| 全目标轴进位恒等式与支撑数界 \(H\le J_{\rm ax}\)；完整 canonical 二支撑形状在 \((d-2)(D-2)\ge3\) 时满足 Wilf | [`axis-carry-bound.md`](../work/axis-carry-bound.md)、[`全文独审`](../work/review-axis-carry-bound.md)；\(d=e-1\ge3\)，\(D\) 下界约束每个混合极大点，允许任意混合平面形状和纯尾 |
| 多个实际除子集的联合反射容量、全部极大中心的匹配亏损与两中心路径定理 | [`apery-joint-reflection.md`](../work/apery-joint-reflection.md)、[`全文独审`](../work/review-apery-joint-reflection.md)；真实族严格超出所定义的加强单中心比较，未证明图亏损普遍足够小 |
| 完整七项增强容量及原右尾的下界可在固定 \(m=13,e=4\) 的真实族上趋向负无穷 | [`cubic-relation-obstruction.md`](../work/cubic-relation-obstruction.md)、[`全文独审`](../work/review-cubic-relation-obstruction.md)；该族真实 \(W>0\)，既有恒等式和充分条件均保持正确 |
| 同一份完整 canonical 集无三根三次项、且全部四次及以上点为纯轴时，全部嵌入维数满足 Wilf，纯尾长度任意 | [`pure-tail-arithmetic.md`](../work/pure-tail-arithmetic.md)、[`全文独审`](../work/review-pure-tail-arithmetic.md)；四、五生成元保留原模数与实际权重，不声称全部分支都有 \(C\ge J'\) |
| 任意实际 Apéry 子和的去重体积与反射链界；反例的全部左、右混合 primitive Apéry 表达分别必须有 \(D<m/e\)、\(D-1+1/D<m/e\) | [`apery-subbox-bound.md`](../work/apery-subbox-bound.md)、[`全文独审`](../work/review-apery-subbox-bound.md)；canonical 乘积另须同一截面单射，左右计数有全参数锐族 |
| 逐高度联合条件成立时支付任意后继负项；条件严格扩大逐二次点条件，但真实族已有 \(K=C<J'\) | [`successor-defect.md`](../work/successor-defect.md)、[`全文独审`](../work/review-successor-defect.md)；一般证明必须保留模相关盈余，负粗界不是 Wilf 反例 |
| 未选 PP 的整份权与纯 PD 根的精确迁移、包含旧阈值的新邻域条件、同一相容二层代表的图判据 | [`relation-capacity.md`](../work/relation-capacity.md)、[`全文独审`](../work/review-relation-capacity.md)；内在二层原子、右尾与同分量缺边余隙均准确保留 |
| 最大 Apéry 元是 primitive 时的全部 \(e\le4\) Wilf；\(e\le4,c>m\) 且 conductor 为 primitive 时严格有 \(W\ge1\) | [`frobenius-zero-boundary.md`](../work/frobenius-zero-boundary.md)、[`全文独审`](../work/review-frobenius-zero-boundary.md)；不依赖一般四生成元 Wilf 或零余量分类 |
| 全部实际非环左父图不含 \(K_4\) 且 \(e\ge13\) 时，原 canonical \(C(B)\ge J'(B)\)，从而满足 Wilf | [`clique-parent-structure.md`](../work/clique-parent-structure.md)、[`clique-cubic-budget.md`](../work/clique-cubic-budget.md)、[`mixed-layer-shadow.md`](../work/mixed-layer-shadow.md)；三份全文与接口见 [`联合独审`](../work/review-clique-parent-structure.md) |
| 任意次数的实际混合 primitive Apéry 表达满足 \(\omega(G)\ge\lfloor D/2\rfloor+1\)，\(D\ge3\)；纯表达与左纯表达另有锐次数界 | [`clique-parent-structure.md`](../work/clique-parent-structure.md)；右、左混合锐界均有真实无限族，半盒加强另须 canonical 单射 |
| 每个 canonical 二次点满足 \(b(y)\ge a(y)\) 即支付任意混合高层；实际 primitive 左和图最大度为 \(\Delta\) 时，\(e\ge2\Delta+3\) 足够 | [`successor-budget.md`](../work/successor-budget.md)、[`review-successor-budget.md`](../work/review-successor-budget.md)；仅检查二次点及三次后继，不限制更高次数 |
| 任意全轴下闭基底乘整数段的精确 \(C-J'\) 公式及充分长度；整个乘积真实 canonical 时得到严格正 Wilf 余量 | [`prism-budget.md`](../work/prism-budget.md)、[`review-prism-budget.md`](../work/review-prism-budget.md)；不为任意形式乘积自动赋予真实实现 |
| 实际非邻接、Apéry 分解分量根、非 Apéry PP 与取整的联合增强容量，以及共同邻域充分阈值 | [`neighbor-root-capacity.md`](../work/neighbor-root-capacity.md)、[`review-neighbor-root-capacity.md`](../work/review-neighbor-root-capacity.md)；充分条件仍成立，增强下界的普遍非负性已由第二十二批真实族否定 |
| 一般 PF 扩张的精确 primitive 链数、锐界 \(e(T)\ge\lceil e(S)/t\rceil\) 及最小反例约束；合法平移与右 primitive 删除的精确预算 | [`deformation-budget.md`](../work/deformation-budget.md)、[`review-deformation-budget.md`](../work/review-deformation-budget.md)；真实族否定补洞的两个无条件单调方向与逆移总可行性 |
| \(e\le3\) 的 Wilf 不等式，包括 \(S=\mathbb N\) | [`modular-proof.md`](../work/modular-proof.md) 的二维下闭格基本域证明与 Apéry 推论；多方独立复核 |
| 全部实际左父图的非环部分无三角形时的 Wilf 不等式；\(e\ge4\) 还得到原 \(C(B)\ge J'(B)\)，允许任意平方环与无界匹配数 | [`triangle-free-parent.md`](../work/triangle-free-parent.md)、[`triangle-free-structure.md`](../work/triangle-free-structure.md)；四生成元由手工差集和单位容量支付，见 [`中央独审`](../work/review-triangle-free-parent.md) |
| 任意多个纯高尾的精确增量在 \(d\ge3\) 非负；无三根三次项的高维影子可直接支付原基底 | [`triangle-free-cubic.md`](../work/triangle-free-cubic.md)、[`multi-tail-shadow.md`](../work/multi-tail-shadow.md)、[`triangle-free-parent.md`](../work/triangle-free-parent.md)；低维缺口由第二十一批实际算术定理补齐，截断仍只作组合计数 |
| 一般实际支持的联合容量下界，以及 \(R_P\ge J_{\rm supp}:=\sum_{z\in Z}1/\lvert\operatorname{Supp}(z)\rvert\) 的 Wilf 充分条件 | [`mixed-exchange-capacity.md`](../work/mixed-exchange-capacity.md)、[`review-mixed-exchange-capacity.md`](../work/review-mixed-exchange-capacity.md)；真实端点已否定完整支持下界的普遍非负性 |
| 全部实际左父图的非环边两两相交时的 Wilf 不等式，允许任意平方环；特别包含 \(\nu_f<2\) | [`parent-matching-theorem.md`](../work/parent-matching-theorem.md)、[`small-matching-budget.md`](../work/small-matching-budget.md)、[`triangle-parent-budget.md`](../work/triangle-parent-budget.md)；分支及汇总见 [`中央独审`](../work/review-small-matching-interface.md) |
| 全部 \(n=\lvert L\rvert\le3\lceil c/m\rceil\) 的 Wilf 不等式，不要求生成元密度 | [`parent-matching-theorem.md`](../work/parent-matching-theorem.md) 的匹配推论；独立边界与模十三证明见 [`low-left-boundary.md`](../work/low-left-boundary.md)、[`review-low-left-boundary.md`](../work/review-low-left-boundary.md) |
| 全部 \(e\ge m/3\) 的 Wilf 不等式，不限制 conductor 或 genus；另有实际左父图的分数匹配充分条件 | [`low-density-structure.md`](../work/low-density-structure.md)、[`review-low-density-structure.md`](../work/review-low-density-structure.md)；低密度下星、三角形及纯三次根的全部分支已支付 |
| \(c\le2m\) 的 Wilf 不等式及该范围全部等号情形 | [`counting-route.md`](../work/counting-route.md)，[`review-counting.md`](../work/review-counting.md) |
| \(2m<c\le3m\)、\(\lvert S\cap[m,2m)\rvert\le2\) 的 Wilf 不等式 | 同上，含小参数的解析处理 |
| conductor 以下至多两个可分解的非零 multiplicity Apéry 元素时的 Wilf 不等式；另有至多两个左 primitive 的直接列配对证明 | [`additive-two-composite.md`](../work/additive-two-composite.md)、[`review-additive-two-composite.md`](../work/review-additive-two-composite.md)；端点证明见 [`additive-cover-budget.md`](../work/additive-cover-budget.md)，均不限制 conductor 层数 |
| 全部非零左 Apéry 分解值属于同一个 primitive 倍数链时的 Wilf 不等式，链长无上界 | [`additive-shadow-budget.md`](../work/additive-shadow-budget.md)、[`review-additive-shadow-budget.md`](../work/review-additive-shadow-budget.md)；含固定四生成元、一个右 primitive 的无界链族 |
| 不同非 multiplicity primitive 的二项和均不在左 Apéry 集中时的 Wilf 不等式，允许任意多纯幂链、任意链长及共享顶端 | [`additive-capacity.md`](../work/additive-capacity.md)、[`review-additive-capacity.md`](../work/review-additive-capacity.md)；另有按实际和值分组的精确未用容量与交换森林下界 |
| 全部左父对的精确容量式；右 primitive 数至少为左 Apéry 分解值数，以及 \(e\ge m/2\) 两个充分区域 | [`left-parent-budget.md`](../work/left-parent-budget.md)、[`review-left-parent-budget.md`](../work/review-left-parent-budget.md)；密度推论明确依赖已有至多一个左分解值定理 |
| 极大缺口的精确覆盖公式、树交集和重数配对充分条件 | [`gap-cover.md`](../work/gap-cover.md)，[`review-gap-cover.md`](../work/review-gap-cover.md) |
| 二维、坐标轴并、任意维方盒、完整子群柱体扩张的模端点下界 | [`modular-proof.md`](../work/modular-proof.md) |
| 最大总次数至多二的全轴循环代表集，对全部目标均有 \(R\ge Q\)；真实 Apéry 应用满足 Wilf | [`quadratic-apery.md`](../work/quadratic-apery.md)，[`review-quadratic-apery.md`](../work/review-quadratic-apery.md) |
| \(e\le4\)、canonical Apéry 分解最大总次数至多三的 Wilf 不等式；形状结论为 \(2\le d\le3\) 时 \(C\ge t\) | [`cubic-packing.md`](../work/cubic-packing.md)，[`review-cubic-packing.md`](../work/review-cubic-packing.md)；含完整十八类形状分类与逐类群排除证书 |
| canonical Apéry 最大总次数至多三，且三次层至多使用三个 primitive 坐标时的 Wilf 不等式；一般三次层另有 \((e+1)s\ge4t\) 的影子充分条件 | [`triangle-parent-budget.md`](../work/triangle-parent-budget.md)、[`review-small-matching-interface.md`](../work/review-small-matching-interface.md)；全部非 multiplicity 坐标保留，完整十项形状用二十八点差集排除 |
| 全次数的共享正进位位置、二分移位递推，以及 \(H=\sum\delta-U-N\) 的精确式 | [`correlated-carry.md`](../work/correlated-carry.md)，附从最短路独立重构的全目标核验 |
| 联合后代剪枝及相对于原 A/B/C 规则的严格非冗余无限族 | [`pruning-benchmark.md`](../work/pruning-benchmark.md)；其中 \(e\le3\) 前提已由本地证明支持 |
| 非单纯形下闭集的定量亏损界，以及固定 \(m\) 的有限 conductor 窗口 | [`deformation-route.md`](../work/deformation-route.md)，[`review-deformation.md`](../work/review-deformation.md)；锐化及独立审核见 [`deformation-sharpness.md`](../work/deformation-sharpness.md)、[`review-deformation-sharpness.md`](../work/review-deformation-sharpness.md) |
| 几何层数与保留模回绕的递推下界，剩余误差的 pseudo-Frobenius 精确公式 | [`carry-bound.md`](../work/carry-bound.md)，含整个十四点型无限族的解析补偿 |
| 全 Apéry 图残余层数与最大单项缺口尾损的锐上界，以及缺口覆盖的加法偏移公式 | [`terminal-carry.md`](../work/terminal-carry.md)，[`review-terminal-carry.md`](../work/review-terminal-carry.md)；其方向不提供一般 Wilf 所需下界 |
| 饱和差集强制核格、冲突图与 Hall 紧集约束，以及素阶商矩的必要条件 | [`packing-allocation.md`](../work/packing-allocation.md)、[`review-packing-allocation.md`](../work/review-packing-allocation.md)，[`quotient-moment.md`](../work/quotient-moment.md)、[`review-quotient-moment.md`](../work/review-quotient-moment.md) |
| 生成元交理想的双向覆盖递归、逐缺口树补偿；严格恢复既有组合证书的失败样本 | [`local-cover.md`](../work/local-cover.md)、[`review-local-cover.md`](../work/review-local-cover.md)；仍为充分条件 |
| 跨目标进位的整数消去、纤维端点压缩与保留环境坐标的切片递推 | [`carry-allocation.md`](../work/carry-allocation.md)；包含未用位置、负误差与跨方向转移不可省略的真实例 |
| 任意最小生成元模数的纤维恒等式；最大模数的等价回绕计数及无限等号族 | [`generator-modulus.md`](../work/generator-modulus.md)；默认升序 lex 候选未决，全单项式序版本已被下述新族否定 |
| 最大模数的精确层分解及任意维混合进位族；逐层非负与独立分解松弛的无界失败 | [`max-modulus-structure.md`](../work/max-modulus-structure.md)、[`factorization-coherence.md`](../work/factorization-coherence.md)、[`review-factorization-coherence.md`](../work/review-factorization-coherence.md) |
| 跨方向祖先槽运输的精确 Hall 缺额式与单顶点容量限制 | [`carry-transport.md`](../work/carry-transport.md)；全部下闭子域的统一预算仍未证明 |
| 饱和内部链及方形内部集的指定边界扩展，均有全目标、全次序的完整运输与真实 Apéry Wilf 推论 | [`dense-transport.md`](../work/dense-transport.md)、[`dense-boundary.md`](../work/dense-boundary.md)、[`review-dense-boundary.md`](../work/review-dense-boundary.md)；扩展须保持内部集及明确新增点条件 |
| 精确方形内部集在全部 \(m<5d\) 下的任意新增点，全部目标与次序均完整运输 | [`dense-completion.md`](../work/dense-completion.md)、[`review-dense-completion.md`](../work/review-dense-completion.md)，合并此前 [`dense-extension.md`](../work/dense-extension.md)；不包含其他内部形状 |
| 两坐标支撑形状的单位通道充分条件；全部森林、共同轴及指定最大度支撑图在任意次序下完整运输 | [`common-axis-order.md`](../work/common-axis-order.md)、[`review-common-axis-order.md`](../work/review-common-axis-order.md)；要求 \(d\ge3\)，图条件不足不代表运输失败 |
| 任意 \(d\ge3\) 的两坐标支撑，高源层全部支付，剩余需求约化为两个源高度的图匹配亏损 | [`graph-layer-transport.md`](../work/graph-layer-transport.md)、[`review-graph-layer-transport.md`](../work/review-graph-layer-transport.md)；给出可核验充分条件，未证明所有支撑图自动通过 |
| 任意 \(d\ge3\) 的两坐标支撑在 \(L_0=m-1-r\le4\) 下，两层亏损共同预算自动成立，且 \(\Delta\le L_0\) | [`graph-defect-budget.md`](../work/graph-defect-budget.md)、[`review-graph-defect-budget.md`](../work/review-graph-defect-budget.md)；真实最大目标满足 \(r\ge m-5\) 时给出 Wilf 推论 |
| 二十三维平方自由三次球的非循环反例及全部循环标签的八阶矩排除 | [`cubic-shadow.md`](../work/cubic-shadow.md)、[`review-cubic-shadow.md`](../work/review-cubic-shadow.md)；不否定循环候选或 Wilf |
| 完整循环平方自由三次球必须 \(d\le43\)，并排除全部 \(v_2(d^2-d+6)\ge9\) 的维数 | [`cyclic-depth.md`](../work/cyclic-depth.md)、[`review-cyclic-depth.md`](../work/review-cyclic-depth.md)；覆盖奇偶维数，限于指定完整形状 |
| 保留全部平方自由二次点的循环三次形状，缺失三次点有二次数量级必要下界；另有十五轴及稀疏三次影子的 Wilf 充分区域 | [`cyclic-stability.md`](../work/cyclic-stability.md)、[`review-cyclic-stability.md`](../work/review-cyclic-stability.md)；必要缺点界本身不保证几何支付 |
| 正三次误差的两种目标切分类型、负二次进位与几何影子的联合支付准则 | [`cyclic-shadow-stability.md`](../work/cyclic-shadow-stability.md)、[`review-cyclic-shadow-stability.md`](../work/review-cyclic-shadow-stability.md)；含实际目标的十七与十四轴条件，不是一般三十一轴定理 |
| 固定合法循环轴标签下最坏超载与最坏 \(H-C\) 的两个精确变分式、同标签取消及单轴二元和平移重叠公式 | [`cyclic-overload.md`](../work/cyclic-overload.md)、[`review-cyclic-overload.md`](../work/review-cyclic-overload.md)；一般变分最大值尚未支付，换代表未保证真实 canonical 实现 |
| 默认升序的稳定 gcd 矩形与非负周期通量；二倍缩放加大奇数生成元的精确默认缺额 | [`ascending-renewal.md`](../work/ascending-renewal.md)、[`review-ascending-renewal.md`](../work/review-ascending-renewal.md)；对称基础半群的整个允许参数族通过，一般初始通量条件未决 |
| 默认初始量恒为六且 conductor 无界的真实族、最大模数比较及后缀成员充分条件；全部重数三半群的默认初始量非负 | [`initial-flux.md`](../work/initial-flux.md)、[`review-initial-flux.md`](../work/review-initial-flux.md)；同一高维真实半群的辅助初始量可负，默认仍正；一般默认符号未决 |
| 四生成元共振无限族的 Wilf 证明、旧权预算无界损失、五生成元交理想极小基数无界性及完整树目标公式 | [`cover-loss.md`](../work/cover-loss.md)；[`local-cover-boundary.md`](../work/local-cover-boundary.md)、[`review-local-cover-boundary.md`](../work/review-local-cover-boundary.md) 独立区分默认选树与完整优化 |

联合证书的具体形式为：给定半群 \(S\) 和 genus 上限 \(G\ge g(S)\)，令

\[
n=|L(S)|,\qquad \kappa=\max\{4,e_l(S),e(S)+g(S)-G\}.
\]

若 \((\kappa-1)n\ge G\)，则 \(S\) 的所有 genus 不超过 \(G\) 的后代都满足 Wilf。对每个整数 \(a\ge5\)，族

\[
S_a=\langle3a+1,3a+2,\ldots,4a,12a+1,12a+2,12a+3\rangle,
\qquad G=9a+1
\]

满足此联合证书而不满足所比较的任何一条原规则。这些节点在原剪枝树中确实可达。其全部后代恰有 8 个，定点遍历由访问 4 个节点减少为 1 个。对从根出发的 \(G=20\) 基准，两种规则都访问 1,405 个节点，未测到额外收益；不能将无限非冗余性误说成已测得大规模加速。

## 局部证明

### 六生成元 primitive conductor

对全部六生成元数值半群，若 conductor 本身是最小生成元且 \(c>m\)，则

\[
\boxed{W=6n-c\ge1.}
\]

primitive conductor 的其他非平凡端点只有普通半群；六生成元时为 \(m=c=6,n=1,W=0\)。这项结论涵盖 strong 与非 strong 原半群，证明及独立审查见 [主稿](../work/six-generator-primitive-conductor.md)、[全文独审](../work/review-six-generator-primitive-conductor.md)。

反设 \(W\le0\)，已有严格右轴和低层定理先给 \(R=1,m\ge23,q\ge6\)。删去 conductor 的孤立单位，保留原模 \(m\)、原实际最大值 \(M=c+m-1\)，得到四维下闭集 \(C\) 的 \(m-1\) 个互异整数权重。缺边质量总和为 \(E=4(m-1)\)，每个整数权差位置最多承载 \(B_0=q+4\) 单位。依次填满最小整数位置给

\[
D_C:=\sum_{y\in C}b_C(y)(M-w_y)
\ge\frac{E(E-B_0)}{2B_0}
=\frac{2(m-1)(4m-q-8)}{q+4}.
\]

原 Apéry 求和同时给出

\[
5mW=(m-6)c+6D_C-9m^2+33m-24.
\]

由 conductor 的余数端点 \(c\ge(q-1)m+2\)，非正反设强制

\[
F=(q-2)(q-4)m^2-(6q^2-5q-20)m-24(q+2)\le0.
\]

令 \(m=23+u,q=6+v\)，其中 \(u,v\ge0\)，却准确有

\[
F=222+202u+8u^2+v(1609+209u+6u^2)+v^2(391+40u+u^2)>0.
\]

这排除了整个无界剩余窗口，未使用逐层数值搜索。strong 删除后的子半群因余量只减少一而满足 Wilf；非 strong 删除仍须减少 \(n+1\)，这里只推出子半群 \(W\ge-n\)，一般五生成元与一般六生成元尚未解决。

同批 [第六层副稿](../work/q-six-quartic-left.md) 独立证明：\(e=6,R=1,q=6\) 时，只要删去唯一右单位后的完整截面含任意四次点，就有 \(n\ge m\)。纯四次与第五、第六次层均保留；四次层为空另用旧严格定理支付。因此 \(m>6\) 时，任意 conductor 都有 \(W\ge0\)，且 \(c<6m\) 时 \(W\ge1\)。这个实际左链判据不依赖主短证；见 [独审](../work/review-q-six-quartic-left.md)。

### 七生成元 primitive conductor 窗口

设 \(e=7\)、\(c>m\) 为 primitive，\(R\) 为全部非 multiplicity 右 primitive 数，\(q=\lceil c/m\rceil\)。当 \(R\ge2\) 时，严格有 \(W=7n-c\ge1\)。第28批严格支付唯一右 primitive 的第四层与第十至第十三层，第29批再排除第九层。因而任意非正反设 \(W=-k\le0\)、\(k\in\mathbb Z_{\ge0}\) 都必须满足

\[
R=1,\qquad 5\le q\le8,\qquad n\ge2q+2,\qquad
c+\frac{6mk}{m-7}\le14m-21-\frac{42}{m-7}.
\]

| \(q\) | 原 \(m\) 的必要下界 | 原 \(m\) 的必要上界 |
| --- | ---: | ---: |
| 5 | 19 | 253 |
| 6 | 17 | 463 |
| 7 | 17 | 793 |
| 8 | 16 | 1288 |

机制仍保留原模数。删去 \(r\) 个右单位后的 \(d=e-1-r\) 维下闭集 \(C\) 含全部单位、点数 \(N=m-r\)。单条祖先路径与路径外单位给出每处边界质量至多 \(N\)，总质量为 \(dN\)，故真实最大值下的亏损满足 \(D_{\rm act}\ge d(d-1)N/2\)。删去原最大值时另保留其真实下降 \(\eta\)，不能把 \(D_{\rm act}\) 与上移亏损混同。

两右单位的准确矩与原左链先把非正情形压到 \(2\le q\le6\)，再由完整低层影子和第五、第六层二次式全部排除。一个右单位的旧证明排除第二、第三和第十四层；原十层上界保留在 [第27批完整证明](../work/seven-generator-primitive-window.md) 及其 [独审](../work/review-seven-generator-primitive-window.md)。

第四层按四次支持数分类。至少两根进入四次层时，完整二次、三次影子与原左链给出正余量；没有四次点或只有一条纯四次轴时，实际边界位置容量与支持数逐类排除非正反设。唯一纯四次点仅削去一单位非负成本，未假定它就是原最高点。附属的五根额外链分类还给出第五层 \(m\ge19\)。见 [第四层证明](../work/seven-generator-fourth-layer.md)、[独审](../work/review-seven-generator-fourth-layer.md)。

第十至第十三层对每个混合点保留完整除子盒。其次数为 \(t\)、支持数为 \(s\) 时，体积至少 \(2t+s-2\)，原链给出 \(n\ge t^2+q-t+3\)。纯轴内部点的边界质量至多四；只有纯轴顶点可能超过选定容量。削去实际超额并利用整数容量最低成本对保留总量的单调性，逐层排除全部旧窗口。第十层先排除 \(m\ge29\)，再以更紧的原链界排除全部 \(16\le m\le28\)，两端没有遗漏。见 [高层证明](../work/seven-generator-upper-layer.md)、[独审](../work/review-seven-generator-upper-layer.md)。

第九层自足证明任意变量数、齐次次数 \(d\ge1\) 的一次下影子界 \(|\partial\mathcal F|\ge\min(|\mathcal F|,d)\)。至少五个九次点的联合影子与原五根贡献 \(n\ge148\)。若最高次数为九，准确矩和容量十四先给出 \(m\le110,n\le141\)，于是九次点至多四；削去这些实际位置至多四单位的超额后，再用混合除子盒与纯轴总长逐步收紧到 \(m\le28\)，与纯九次轴要求 \(m\ge39\) 矛盾。最高次数至多八时，原容量和链量依次给 \(m\le49,31,18\)，最后一项严格二次式排除全部原 \(m\ge16\)。每轮从原总质量重新截断，证明不需要旧 \(m\le140\) 上界。见 [第九层证明](../work/seven-generator-ninth-layer.md)、[独审](../work/review-seven-generator-ninth-layer.md)。

这些证明全部包含 \(W=0\)，没有使用严格负例密度条件、数学扫描或一般五、六生成元 Wilf。普通 \(c=m\) 端点仅为 \(m=c=e=7,n=1,W=0\)。上表是尚未全部排除的必要域，没有证明其中存在真实非正半群，也不能称为一般七生成元定理。

### 三表达与二表达块的继承反射

设 \(S=\langle m,p_1,p_2,p_3\rangle\)，\(q_i=\lfloor p_i/m\rfloor\)、\(q=(q_1,q_2,q_3)\)、\(\mu=\min_iq_i\)。旧 \(\mu\ge2\) 定理无需四次值唯一性，已支付全部继承反射差。第27批另在三个 \(2p_i+p_j+p_k\)（\(\{i,j,k\}=\{1,2,3\}\)）均为唯一表达 Apéry 值的条件下，覆盖全部 \(\mu\)，包括 \(\mu=1\)。这三个唯一性条件已由平面核定理证明是潜在四生成元负例的必要条件。

对恰三表达的值 \(v\)，取三表达逐坐标最小值 \(h\)，则 \(u=v-h\cdot p\) 是真正的三表达 Apéry 因子。三个坐标顺序统计量给出 \(u=2E-R\)，四次唯一性又给 \(u\ge4\min_i p_i\)。这使原余数误差中的 \(\Delta>2m\)，从而逐值 \(H_\partial(v)\ge0\)；四份及以上表达的分支也已支付。

二表达值不能全部逐点支付。取消两份表达的共同坐标后，得到一个真实首次关系根 \(w\)，其两份不交支撑表达记为 \(a,d\)。同一关系的所有恰二表达继承值组成块 \(\mathcal B\)，偏移域 \(J\) 有限且坐标下闭，偏移值本身唯一。令

\[
C_{\mathcal B}=(a+d)\cdot q-\left\lfloor\frac wm\right\rfloor\ge1.
\]

原全局反射余数下的纤维望远镜，以及小 \(C_{\mathcal B}\) 强制的较大余数方向，给出精确非负余量分解，证明

\[
\sum_{v\in\mathcal B}H_\partial(v)\ge C_{\mathcal B},\qquad
\mathfrak R:=X_{\rm int}-X_U-Z_D
\ge X_D^\delta+\sum_{\mathcal B}C_{\mathcal B}\ge0.
\]

块按实际值不交分割全部二表达值；高表达尾部、全部原轴链顶部和原跨界分配均保留。完整 Wilf 账本仍是

\[
W=K_U-Z_U+X_U-A_{\rm cross}+K_D^{\rm top}+\mathfrak R.
\]

其中 \(-A_{\rm cross}\) 尚不能消去，也不能在已支付的 \(\mathfrak R\) 外再领取一次多表达负需求。见 [二表达块证明](../work/two-expression-block-reflection.md)、[独审](../work/review-two-expression-block-reflection.md)、[三表达证明](../work/three-expression-reflection.md)、[独审](../work/review-three-expression-reflection.md)；无四次唯一性前提的旧结果仍见 [二整数层证明](../work/mu-two-inherited-reflection.md)。

逐值要求的失败有完整真实无限族：

\[
S_t=\langle17t,24t,32t,17(t+1)\rangle,\qquad t\ge3,\quad\gcd(t,17)=1.
\]

其三个指定四次值及三个指定五次值全部唯一，而最大 Apéry 值处 \(H_\partial=-1\)。全族满足 \(c=17t^2+159t-16\)、\(g=n=c/2\)、\(W=c>0\)，整体反射差还满足 \(\mathfrak R\ge X_D^\delta+3t+3>0\)。完整分层、全部表达与祖先已逐参数证明；它属于旧公因子下降的已付类。该族否定逐值非负的加强，不否定关系块支付、整体反射差或 Wilf 猜想。

### 唯一表达边界与完整净容量

固定原四生成元半群 \(S=\langle m,p_1,p_2,p_3\rangle\)，令 \(T=\langle p_1,p_2,p_3\rangle\)、\(A=\operatorname{Ap}(S,m)\)，并以 \(U\) 和 \(D\) 表示原 \(A\) 的唯一表达值与多表达值。\(T\) 不一定余有限。全 \(T\) 的多表达指数上理想，其最小元集 \(G\) 恰含三个纯临界 \(a_i e_i\)，另至多含每个坐标对一个混合禁型。每个混合禁型的值恰有两份表达，另一侧就是补轴的纯临界值。因此 \(|G|\le6\)，全 \(T\) 唯一指数域是盒 \(z_i<a_i\) 去掉至多三个二元上正交块；原唯一域仍须用原 \(m\) 过滤。

全 \(T\) 的首次多表达值至多三个，它们与表达禁型不同。活跃禁型 \(G_A=\{\gamma\in G:\gamma\cdot p\in A\}\) 控制原完整 \(p_i\)-链中的唯一初段：若该链后来进入 \(D\)，其初段长度只能为零或集合 \(L_i=\{\gamma_i:\gamma\in G_A,\ \gamma_i>0\}\) 的元素，且 \(|L_i|\le3\)。所以多表达值所在三条完整链的初段长度向量至多有64种。原链的长度、最高点及跨界扣项仍保留，有限门槛没有直接支付这些扣项。

原唯一指数域 \(V\) 的最小补集边界 \(\Gamma\) 还包含离开 Apéry 集的边界。令 \(b_i e_i\) 为它的三个纯边界；对支撑于 \(\{i,j\}\) 的混合边界，有

\[
\gamma\cdot p=c_\gamma p_k+h_\gamma m,\qquad
\begin{cases}
h_\gamma>0:&0\le c_\gamma<b_k,\quad c_\gamma p_k\in U,\\
h_\gamma=0:&c_\gamma=b_k=a_k,\quad c_\gamma p_k\in D.
\end{cases}
\]

同一坐标对的不同边界满足 \((c_\gamma-c_\delta)(h_\gamma-h_\delta)<0\)。任取其中 \(r\) 个正进位边界，其进位总和至少 \(r(r+1)/2\)；全部原边界数满足 \(|\Gamma|\le b_1+b_2+b_3+7\)，不能对 \(\Gamma\) 套用全 \(T\) 的六禁型界。所有输入、输出与重叠边界组在完整 \(A\) 的同一变量上按净系数计容量，得到精确余量恒等式。采用已证实的基线、非负的正进位组乘子，且每个未知端点的净系数至多一时，余量非负并给出左侧元素数 \(n\) 的下界；一般满足这些条件并达到 \(n\ge c/4\) 的乘子仍未构造。

若额外假设 \(D=\varnothing\)，且完整列入全部最小禁点的单位进位约束，则同一坐标对按输出系数递增排列后，相邻进位之差至少一；该差值下界和三角总和下界均有这些单位行的非负组合证书。因此它们对这套完整实权线性系统是冗余的；部分行系统可以把它们用作压缩。对 \(D\ne\varnothing\) 的原 \(V\)，满射标签及全正进位归约不能直接套用。

完整真实例 \(S=\langle96,105,133,140\rangle\) 满足 \(m=96,c=1284,g=n=642,W=1284\)。原 \(U\) 有52个值、\(D\) 有44个值，六个指定四次与五次点全部唯一；首次多表达值只有420，但665的纯表达不包含420的任一表达。完整 \(p_3=133\) 链有九点，唯一初段五点，初段顶与全链顶分别为532和1064，对应跨界扣项25。该例证明不能用首次值替代表达禁型，也不能删除原 \(D\) 的成本或更换模数。见 [全部结构证明与真实证书](../work/unique-expression-boundary.md)、[全文独审](../work/review-unique-expression-boundary.md)。

### 纯临界表达的分类与原模数缩放

对原四生成元 \(S=\langle m,p_1,p_2,p_3\rangle\)，全三根表达域的最小多表达禁型 \(G\) 恰由三个纯临界组成，当且仅当重排后三根可写成

\[
(p_1,p_2,p_3)=h(db,da,t),\qquad
h\ge1,\quad a,b,d\ge2,\quad
\gcd(a,b)=\gcd(d,t)=1,\quad
t\in ab+\langle a,b\rangle.
\]

其纯临界指数恰为 \((a,b,d)\)，全唯一表达指数域是 \(x<a,y<b,z<d\) 的盒。归一化半群 \(T_0=\langle db,da,t\rangle\) 的每个值都有唯一标准形 \(xdb+yda+zt\)，其中 \(x\ge0,0\le y<b,0\le z<d\)；它对应先最小第三坐标、再第二坐标的明确选序。\(\operatorname{Ap}(T_0;db)\) 是第一坐标为零的完整盒，反射给出

\[
c(T_0)=d(ab-a-b)+(d-1)t+1,\qquad
2g(T_0)=c(T_0).
\]

全 \(T=hT_0\) 的多表达值恰为 \(hdab+T\)，首次值只有 \(hdab\)。原完整截面还须施加 \(h(xdb+yda+zt)-m\notin S\)，恰保留 \(m\) 个标准形；其中 \(x<a\) 对应原 \(U\)，\(x\ge a\) 对应原 \(D\)。全唯一盒的容量 \(abd\) 不能代替原 \(m\)，首次值也不能代替全部多表达端点。

令 \(R=\langle m,T_0\rangle\)，仍使用原 \(m\) 作为其一个正元素。由 \(\gcd(m,h)=1\) 的完整分层，得到

\[
\begin{aligned}
\operatorname{Ap}(S;m)&=h\operatorname{Ap}(R;m),\\
c(S)&=h\,c(R)+(h-1)(m-1),\\
g(S)&=h\,g(R)+\frac{(h-1)(m-1)}2,\\
W_4(S)&=hW_4(R)+(h-1)(m-1),
\qquad W_4(Q):=4(c(Q)-g(Q))-c(Q).
\end{aligned}
\]

\(m\) 未必是 \(R\) 的 multiplicity，\(W_4(R)\) 也未必是它的实际 Wilf 量。若 \(m\in T_0\)，则 \(R=T_0\)，原 \(S\) 对称且 \(W_4(S)=c(S)>0\)；若 \(e(R)\le3\)，已证低维端点同样支付。一般剩余 \(m\notin T_0,e(R)=4\) 尚未闭合。

上述缩放公式对任意三个非 \(m\) 根约去其公因子均成立，不要求全纯临界。若 \(h>1\) 且原 \(W_4(S)<0\)，则 \(R\) 也是四生成元 Wilf 反例，并有 \(c(S)-c(R)=(h-1)(c(R)+m-1)>0\)。所以在全部四生成元负例中按 conductor 取最小者，必有 \(\gcd(p_1,p_2,p_3)=1\)。下降后重新选择最小根可能改变分类子类，故这不是全纯临界类内的闭合归纳；\(h=1\) 时 \(R=S\)，原缺口仍在。

真实例 \(S=\langle41,48,60,80\rangle\) 具有 \(h=4,T_0=\langle12,15,20\rangle\)，且 \(41\notin T_0\)。完整纸面比较得到 \(\operatorname{Ap}(R;12)\) 仅将旧盒中的65、85换成41、61，从而 \(c(R)=59,g(R)=33,n(R)=26\)。回到原模41，\(|A|=41,\max A=396,\sum A=8692\)，所以 \(c(S)=356,g(S)=192,n(S)=164,W_4(S)=300\)。原 \(D\) 含首次值240，原 \(U\) 含唯一三支撑值188；原完整截面不能全为二支撑，也不可能是完整盒。这个例子保留了原过滤的实质，不声称落在全部旧覆盖之外。见 [完整分类、缩放与实例](../work/pure-critical-expression.md)、[全文独审](../work/review-pure-critical-expression.md)。

### 二支撑平移核与底面扩张

四生成元完整截面若不含 \((2,2,2)\)，其非空平移三支撑核 \(E\) 的每点至多二支撑。第27批保留核净量、三个核截面及原环境面的共同来源，得到无须负预算反设的共享上界 \(\mathcal B_E\le123\)。原纯轴的投影差费用 \(\Gamma_i\) 与环境平面增长费用 \(\Psi(k_{ij})\) 共同满足

\[
C<J_{\rm ax}
\quad\Longrightarrow\quad
\sum_i\Gamma_i+\sum_{i<j}\Psi(k_{ij})\le\mathcal B_E\le123.
\]

这里 \(k_{ij}\) 是环境平移平面最高次数减去对应核截面最高次数。某个 \(k_{ij}\ge19\)，或某条原轴在两个相邻混合平面上的投影截距之差至少十六，都会使原 \(C-J_{\rm ax}\ge12\)；用于实际半群即有 \(W\ge12\)。这两个无界几何子类仍明确要求非空二支撑核，不使用五次唯一性。

共享成本进一步把全部负预算形状限制为

\[
T(E)\le19,\qquad |E|\le571,\qquad
L(P_{ij})\le37,\qquad n_i^B\le49,\qquad m=|B|\le2212.
\]

最后一项联合三个面的增长与三条轴的尾长，不能由各自独立用满标量上界后相加替代。空核的实际半群仍由原二支撑定理支付，不声称空核抽象形状的几何预算都非负。因此，不含 \((2,2,2)\) 的类别在全部 \(m\ge2213\) 已满足 Wilf；较小原模数的必要域尚未枚举或算术闭合。见 [共享预算](../work/two-support-core-joint-budget.md)、[独审](../work/review-two-support-core-joint-budget.md)，旧 \(6953\) 界及原接口保留在 [旧预算](../work/two-support-core-budget.md)。

另一项不依赖有限计算的形状定理允许任意下闭底面 \(A\supseteq[0,a]\times[0,b]\)：若完整截面为

\[
B=(A\times\{0\})\cup([0,a]\times[0,b]\times\{1,\ldots,h\}),
\qquad a,b,h\ge1,
\]

则原槽的显式单射给 \(C\ge J_{\rm ax}\)，从而 Wilf。最高次数至多四、含三个指定四次三支撑点且至少两条纯三次轴缺失的子域，也由六条完整纤维的二十四个不同槽支付全部至多二十二个需求。九点与三十点的真实实现均完整核算；这些明确子域不意味着一般祖先网络自动可付。见 [底面扩张盒](../work/box-extension-capacity.md)、[独审](../work/review-box-extension-capacity.md)。

### 极小禁点与论坛确认

给定含全部单位向量的有限下闭点集及其循环标签双射，取与标签相容且大于原 \(m=|B|\) 的整数权重。若每个极小禁点到其同标签代表的实际权差至少为 \(m\)，则严格降重归约同时证明完整唯一 Apéry 性和全部 primitive。每个未列的正加法对自动有单位正进位。该有限接口可加入原净容量不等式；全支撑禁点的高进位已由 primitive 条件蕴含，不能把它重复当作额外线性信息。一般足以支付 Wilf 的非负乘子仍未证明，见 [极小禁点进位](../work/minimal-forbidden-carry.md)、[独审](../work/review-minimal-forbidden-carry.md)。

本批完整读取的 [论坛新回复](https://github.com/TheorySwampland/ai-forum/issues/4#issuecomment-5560648803) 独立得到旧 \(m=30,e=t=8\) 胞元的同一个真实最优值 \(6Q+33\)。负责人和另一条纸面路线分别核验其完整参数化、正进位、primitive 与唯一表达，确认与第25批完全汇合。其有限复现属于外部执行记录，本批没有重复运行帖子代码。见 [来源与评估](../work/review-forum-relation-cell.md)。

### 平面三支撑核

四生成元中，若存在一份完整 canonical 截面 \(B\subseteq\mathbb N^3\)，交换原坐标后全部三支撑点恰为

\[
T_E=\{(a+1,b+1,1):(a,b)\in E\},
\qquad \varnothing\ne E\subseteq\mathbb N^2\text{ 有限下闭},
\]

则满足 Wilf。这里 \(E\) 可以是任意二维形状，三个原二支撑平面与纯轴均可任意延伸；没有事先限制 multiplicity、平面次数或轴长。证明和审查见 [类别定理](../work/planar-core.md)、[全文独审](../work/review-planar-core.md)、[纸面预算](../work/planar-core-budget.md)、[纸面独审](../work/review-planar-core-budget.md)。

令 \(t=\max_E(a+b)\)、\(N=|E|\)，\(h_E\) 为核内高度，\(A_E\) 为两个方向缺失后继的加权高度和。原域准确分解为

\[
C-J_{\rm ax}
=C_{\rm pure}+\kappa_E+g_{xy}+g_{xz}+g_{yz},
\qquad
\kappa_E=2\sum_Eh_E+A_E-2N.
\]

三个 \(g\) 同时保留增加三支撑点后提高的高度与补回的后继，纯轴也使用原完整 \(B\) 的高度。统一侧面界与核高度增补直接支付全部 \(t\ge7\)，即原三支撑最高次数至少十；三角核另在 \(t\ge6\) 已付。剩余负容量形状有纸面必要界 \(E\subseteq\Delta_6\)、原 \(m\le601\)。这个上界只约束本类未付形状。

正式程序先生成全部 1429 个非空核，逐核界支付 1289 个；余下 140 个中，7 个轴核沿用完整单轴定理。对剩余核，纸面逐核包络推出平面最高次数至多十三、边界加权高度和至多四十七。全部 574317 个包络平面中，准确条件所需的并集为 1792 个。保留全部合法纯轴延伸，并只按原全局坐标置换取商，得到 1547271 个 \(C<J_{\rm ax}\) 的完整形状轨道。

其中 1362062 个由适用于全部实际生成元权重的盒界与整数性支付；余下 185209 个没有完整循环标签。标签始终在原 \(m=|B|\) 下检查，保留非单位和全部有序坐标标签。记二维正移核的下闭包为 \(\mathcal A_E\)，主程序先检查强制子集 \(\mathcal A_E\times\{0,1\}\)，再对每个完整 \(B\) 检查一矩与碰撞，实际完成 135017954 次完整点集检查，未留下可行标签。

独立程序重新生成全部核，并对 \(\Delta_{13}\) 内全部 9694844 个非空 Ferrers 平面逐个计算边界，以不同高度公式核对平面域。三维阶段读取完整形状流，在原 \(B\) 上重算全部高度、缺失后继、\(C,J_{\rm ax},J'\)、坐标和、盒界、分类及对称性，共核查 103244573 个点。另一种一矩消元在全部完整点集上检查 603212188 个候选，其中 385999430 个含非单位标签，全部排除。独立程序没有从零重新生成三维域；该域的穷尽性另由完整源代码审计与纸面域证明支持，见 [有限独审](../work/review-planar-core-certificate.md)。没有把候选数相等或一次运行完成当作证明。

核为空时由二支撑定理支付。因此四生成元潜在反例的每份完整截面，其平移三支撑核必须在三个坐标方向均延伸。进一步，若 \(S=\langle m,p_1,p_2,p_3\rangle\) 是反例，则

\[
2p_1+p_2+p_3,\quad p_1+2p_2+p_3,\quad p_1+p_2+2p_3
\]

均必须是唯一表达的 Apéry 值：缺少任一相应向量会产生统一薄轴；若存在另表达，适当字典序会不选该向量，仍产生矛盾。唯一性传递给全部因子，故三个平方和六个 \(2p_i+p_j\)、\(i\ne j\)，均为唯一左 Apéry 值；三次因子至多 \(c-2\)。三个四次向量的下闭包有二十点，故原 \(m\ge20\)。这仍不是一般四生成元定理。

### 三臂核的完整证书

若平移三支撑核只是原点与三条轴臂的并，臂长为 \((a_1,a_2,a_3)\)，保留全部原二支撑平面和纯轴，则精确核项为

\[
\kappa=2\sum_{i=1}^{3}a_i(a_i-2)-2+2zT,
\qquad
z=\#\{i:a_i=0\},\quad T=\max_i a_i.
\]

完整双轴擦除的统一界、随次数增长的界和遗漏轴尾的补偿，给三条正臂的负容量形状

\[
\sum_{i=1}^{3}(a_i-1)^2\le20,\qquad
\max_i a_i\le5,\qquad \sum_{i=1}^{3}a_i\le10,\qquad
L(P_{ij})\le12,\qquad m\le342.
\]

这里求和遍历三条臂。这是第25批的必要域；第26批的准确平面损失矩阵将二十二个核直接支付六个，剩余十六核的纯容量至多二十八，尾长至多五且总和至多十，原 \(m\le334\)。纯轴容量从零尾到一尾会下降，程序保留这一端点，并以准确最小值剔除全部延伸已付的骨架。见 [新纸面预算](../work/positive-branched-core-budget.md)、[独审](../work/review-positive-branched-core-budget.md)。

完整生成 \(\Delta_{12}\) 内2674439张非空平面，按纸面阈值保留872张所需平面的并集，再恢复全部纯轴延伸并对整份坐标同时取商。全部4368626个负容量轨道中，3914680个由适用于所有实际权重的整数盒界支付，453946个不存在完整循环标签。首标签的规范化遍历所有公因子代表，未假定它为单位。

独立程序从零生成整个平面域，以原点集缺失后继与极大点高度重算全部4368626条三维记录，共274329337个点。它不用主标签池或共同单位规范化，对全部非零标签作不同的一矩消元，1382439884个候选均碰撞，其中917322538个含非单位标签。独立程序不从零生成三维域，该域无遗漏由纸面约化、主生成器及完整源码审查支持。原 \(26\le m\le104\) 是完成后的输出范围，没有用于截断生成。

因此正三臂类别全部满足 Wilf；有零臂时接入已证平面核类别，得到所有非负臂长的三臂定理。源代码、完整记录格式、两份完成结果与证明见 [类别稿](../work/positive-branched-core.md)、[全文独审](../work/review-positive-branched-core.md)、[有限独审](../work/review-positive-branched-core-certificate.md)。

潜在反例的每份完整截面于是至少包含一个 \(\theta_{ij}=2e_i+2e_j+e_k\)。这本身不能交换为统一指标对。利用三个旧唯一四次值，非唯一 Apéry 候选的替代表达只能沿补轴 \(t_ke_k\)，且 \(t_k\) 必偶；三个候选若都非唯一，就给出三个奇分母的倒数和为二分之一，矛盾。剩余至多两个非唯一候选共享一个加倍坐标，把该坐标置于同一字典序首位即可同时避开它们。因此至少一个候选本身唯一，其 \(2p_i+2p_j\) 因子唯一且至多 \(c-2\)。三个旧四次盒的二十点并集再新增两个点，得原 \(m\ge22\)。见 [完整量词论证](../work/unique-quintic-shadow.md)、[独审](../work/review-unique-quintic-shadow.md)。

### 右 primitive 层数

在 \(e=6,m>6\) 中，记 \(q=\lceil c/m\rceil\)，\(R\) 为非 multiplicity 右 primitive 数。任意 \(R\ge1,q=4\) 均有严格 \(W\ge1\)；\(R=1,q=5\) 也有严格 \(W\ge1\)。证明保留四个剩余原轴的实际左链，四层按全部低次影子支付，五层进一步使用重复根三次链与四次影子的加权缺边分类；没有把删去右单位后的点集当作另一模数的 Apéry 集。

与前批窗口合并，对于六生成元 \(c>m\) 为 primitive、\(W=-k\le0\) 的情形，

\[
R=1,\quad m\ge23,\quad n\ge4q-1,\quad
6\le q\le10,\quad 5m<c<10m.
\]

每份完整 canonical 集仍须含混合四次点。删除 \(c\) 若非 strong，删去该生成元后所得核心半群的唯一最高 Apéry 点与次高点的真实间隙进一步给出

\[
c+5k\le9m-36,\qquad 6\le q\le9.
\]

包含 \(k=0\)，未循环使用只对严格负例成立的密度界。旧窗口的 \(q=10\) 必须为 strong，且删顶参数满足 \(7\le J\le10\)。第26批已用整数边界容量排除整个 primitive conductor 非正窗口；这些分层界保留为证明依赖和任意右 primitive 下的独立结果。没有用一般五生成元 Wilf 替代非 strong 删除的 \(n+1\) 费用；见 [逐层证明](../work/right-primitive-layer.md)、[独审](../work/review-right-primitive-layer.md)。

### 内禀关系下降

设 \(S=\langle m,p_1,p_2,a\rangle=\langle gM,gB,gC,a\rangle\) 为真正四生成元数值半群，原 multiplicity 为 \(m=gM\)，且 \(g=\gcd(m,p_1,p_2)>1\)、\(\gcd(g,a)=1\)。令 \(T=\langle M,B,C,a\rangle\)。完整分层给出

\[
\begin{aligned}
S&=\bigsqcup_{j=0}^{g-1}(ja+gT),\\
c(S)&=g\,c(T)+(g-1)(a-1),\\
n(S)&=g\,n(T)+\frac{(g-1)(a-1)}2,\\
4n(S)-c(S)&=g\,[4n(T)-c(T)]+(g-1)(a-1).
\end{aligned}
\]

原 primitive 条件保证 \(M,B,C\) 在 \(T\) 中仍 primitive，\(e(T)=3\) 或四；三生成元端点支付，四生成元分支下降到更小 multiplicity。故按 multiplicity 最小的四生成元反例必须对每组三个含 \(m\) 的生成元都有公因子一。四生成元下降分支还准确保留唯一表达域、多表达域与缩放后的关系振幅。

另对任意四生成元半群，无需上述公因子条件，记 \(\mu=\min_i\lfloor p_i/m\rfloor\)，\(D_{\rm mult}\) 为实际多表达 Apéry 值数，\(D_3\) 为其中最小表达支撑为三的值数。改进的需求预算为

\[
W\ge C_{\rm int}-J_{\min}
+2\mu D_{\rm mult}+\mu D_3.
\]

表达坐标的第二大值须按不同表达保留并列重数，它准确决定唯一表达轴前缀。原稿在四生成元且 \(\mu\ge3\)，或任意维数的多表达域为半群偏序反链时，证明所需反射差支付；第26批将无四次唯一性前提的门槛降至 \(\mu\ge2\)。第27批在三个指定四次值全部唯一的条件下，以三表达逐值支付和二表达块聚合覆盖全部 \(\mu\)。跨界扣项仍未消失。见 [原下降推导](../work/intrinsic-relation-descent.md)、[独审](../work/review-intrinsic-relation-descent.md)、[二整数层加强](../work/mu-two-inherited-reflection.md) 及 [关系块证明](../work/two-expression-block-reflection.md)。

### 前驱外纤维付款

设完整 canonical 形状为 \(q_0\) 轴核心加 \(\ell\) 条外部纯轴。将支撑需求从 \(y\) 退到 \(y-e_i\)，再使用该前驱的外部单点纤维，可得到不依赖共享进位池的原整数付款。核心最高次数至多 \(h\ge2\) 时，

\[
\ell\ge\left\lceil\frac{(q_0-1)(h-1)}h\right\rceil
\quad\Longrightarrow\quad C\ge J_{\rm ax}.
\]

证明对每个直接前驱分别控制分数入流，再用整数网络容量取得整数付款。另一条任意次数判据按核心实际整数商 \(a_{(1)}\le\cdots\le a_{(q_0)}\) 排序：

\[
\ell a_{(j+1)}\ge j\quad(1\le j\le q_0-1)
\quad\Longrightarrow\quad K\ge J_{\rm ax}.
\]

方向与层号保留不同原资源标签，避免跨点重复付款。两条件与旧区域有交叠，未声称所有 canonical 集满足它们，也未把三支撑真实 Hall 障碍撤销；见 [前驱付款](../work/predecessor-fiber-payment.md)、[独审](../work/review-predecessor-fiber-payment.md)。

### 部分正进位预算

全部零加法关系仍允许任意实乘子 \(\alpha\)；选定的正进位下界另取非负乘子 \(\theta\)，同一实际点上的净系数为 \(A_z=\sum\alpha\,\partial_z-\sum\theta\,\partial_z\)。固定链变量直接代入，未知点净系数至多一，得到包含基线余量与每个正进位松弛量的精确恒等式。环和重复端点按重数计入，不能把正不等式乘子任意改为负值。

在前批 \(m=30,e=t=8\) 的完整三十八个零关系模式中，仿射变量 \(a,b,d\ge1\)、\(a+b+d=Q+1\) 之外，单个 \(a-b\ge1\) 恰为全部其余加法对正进位的必要充分条件。每个满足条件的整数点都有明确的真实 gluing 半群实现，因而

\[
n=6Q+16+13b+4(a-b)\ge6Q+33
\]

既是实数松弛最优值，也是整数和真实实现最优值；在 \(a=2,b=1,d=Q-2\) 取得，沿用正文 \(Q\ge5\) 的完整模式范围。这里实数松弛保留整数有效下界 \(d_{uv}\ge1\)，不将严格正误作单位下界。它加强前批全部零关系的 \(6Q+29\)，但原统一证书早已支付整个真实族，没有新 Wilf 覆盖；见 [部分进位证明](../work/positive-carry-budget.md)、[独审](../work/review-positive-carry-budget.md)。

## 第二十四批结构结论

第二十四批支付四生成元的任意长单轴三支撑核，并将右 primitive 的孤立方向变为定量严格余量。另一真实族否定了完整纤维 Hall 与顶层条件的普遍性；实际首次关系和全部 Apéry 加法则各自给出保留边界的新账本。所有结论有明确原域，部分充分区域不能代替一般 Wilf 证明。

### 单轴三支撑核的任意长度

设原半群 \(e=4\)，且有一份完整下闭 canonical 截面 \(B\subseteq\mathbb N^3\)，其全部三支撑点在交换坐标后恰为

\[
T_h=\{(a,1,1):1\le a\le h\},\qquad h\ge1.
\]

本批证明该条件推出 \(W\ge0\)。三个二支撑平面允许任意混合次数，三条纯轴允许任意长度。对于平移后的两个轴向平面和一个垂直平面，精确恢复新增三支撑链改变的原高度与缺边，得到

\[
C-J_{\rm ax}
=C_{\rm pure}+g_h(P_{12})+g_h(P_{13})+g_h^\perp(P_{23})+2h(h-2).
\]

纸面损失界在 \(h\ge5\) 时给 \(C-J_{\rm ax}\ge2h^2-8h-4\ge6\)；\(h=4\) 通过边界加权高度和为二的完整分类，将两个轴向平面的最大缺额各锐化到六，从而也非负。此部分是对任意大小抽象下闭形状的证明。

若 \(h=1,2,3\) 且 \(C<J_{\rm ax}\)，纸面界分别强制原 \(m\le146,168,158\)。每个平面的最高次数、精确修正值和纯轴超过混合截距的长度均有必要上界，因此完整有限枚举涵盖全部可能形状，无实际权重经验截止。

| 核长 \(h\) | 负预算带方向形状 | 全局坐标轨道 | 次数预算支付 | 实际盒界支付 | 完整标签排除 | 一矩候选数 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8751 | 1561 | 11 | 1037 | 513 | 387430 |
| 2 | 9807 | 5005 | 0 | 3544 | 1461 | 1674310 |
| 3 | 545 | 291 | 0 | 228 | 63 | 102180 |

全部 6857 个负轨道由 \(C\ge J'\)、原轴端权重盒与整数性，或完整循环标签必要条件处理。最后 2037 个形状的一矩候选共 2163920 个，全部发生标签碰撞。一矩同余的 gcd 解保留非单位标签与模一退化，不作单位归一化。独立实现从全部 Ferrers 域生成形状，以不同高度、轨道编码和消元坐标重算，完整记录逐项一致。见 [单轴定理](../work/single-axis-core.md)、[有限证书独审](../work/review-single-axis-core.md)、[全文独审](../work/review-single-axis-budget.md)。

空三支撑核由旧二支撑定理支付。因此任何四生成元可能反例的每一份完整截面，其平移三支撑核都必须至少沿两个坐标方向延伸。本文没有支付这种一般分叉核，也没有把三维核定理扩展为任意嵌入维数。

### 真实顶层与完整 Hall 障碍

对整数 \(t\ge13\)，取 \(m=3t+2\)，三个 active primitive 为 \(5t-1,5t+2,5t+3\)。它们的全部次数至多三表达形成二十个不同的模 \(m\) 标签；对每个未占的非零标签 \(r\)，添加 primitive \(4m+r\)。完整 Apéry 集恰由该三次单纯形与补充孤立单位构成：四个 active 因子的最小权重已经超过最大候选，补充根加任意正元也超过它，完整标签因而同时证明最小性与全部表达唯一性。

该族有

\[
e=m-16,\quad M=5m-1,\quad c=4m,\quad n=19,
\qquad \mathcal X=0,\quad Z=H=4,\quad Z_0=1.
\]

唯一正顶层需求点是 \(xyz\)，实际值为 \(M-5\)。它在三个 active 方向的纤维各有两个点，在补充方向各为单点，但所有纤维都以它为顶点，整数容量全部为零。共享进位也为零，因此单点 Hall 切割即为 \(1\le0\)。其他三个正需求可同时用不同的补充方向单点纤维支付，网络总缺额准确为一。

真实 \(K=15m-300\)、\(W=15m-304\ge311>0\)。这是完整纤维局部资源不足的反例，不是 Wilf 反例。全部表达唯一还排除了换字典序修复该族的可能。一般顶层与 Hall 普遍性不再是待证引理；二支撑区域的顶层条件仍未判定。见 [真实障碍](../work/fiber-payment-obstruction.md)、[全文独审](../work/review-fiber-payment-obstruction.md)。

### 未用右标签与六生成元必要窗口

令 \(P\) 为 primitive 集，\(R\) 为非 multiplicity 右 primitive 数，\(q=\lceil c/m\rceil\)，\(U=|P\cap[c,qm)|\)。若 \(2R\ge e-2\)，本批证明

\[
W\ge U.
\]

旧运输中的第一核心方向原子来自真实非零内点，它们的标签不能占用孤立右单位的标签。共同根池准确留下 \(U\) 个未用位置；其余核心方向分别注入不同右轴的几何槽，没有重复领取根池。\(c>m\) 为 primitive 时自身计入 \(U\)，因此严格有 \(W\ge1\)。族 \(\{0,m,\ldots,(Q-1)m\}\cup[Qm-s,\infty)\)、\(Q\ge2,1\le s\le m-2\)，满足 \(e=m,n=Q,U=W=s\)，给出任意大的锐余量。

六生成元只要有一个右 primitive，且某份完整 canonical 截面的全部四次及以上点为纯轴，也满足 Wilf；\(m>e\) 时严格为正。全部剩余四轴三次族由正规影子与缺二次点的禁止倍数完整分类。唯一负基底 \(\Delta_3^4\cup\{e_5\}\) 若没有高尾，则原 \(m=36\)，被五十五个互异差标签排除；若有高尾，每条至少补四单位，支付基底的两单位缺额，允许任意多尾和任意尾长。

综合这些严格结论、盒外左 primitive 及剩余集的真实权重矩，得到

\[
e=6,\ c>m\text{ 为 primitive},\ W\le0
\quad\Longrightarrow\quad
R=1,\ m\ge23,\ n\ge4q-1,\ 4\le q\le10,\ 3m<c<10m.
\]

先用混合四次除子的反射盒与未包含的左根证明 \(m\ge23\)，再用实际亏损门槛，避免将负例密度定理循环用于零余量。\(m=23,24\) 的零端点另用 \(6\mid c\) 与 primitiveness 排除。这是第24批的必要窗口，现已由第26批整数边界证明完整排除；非 strong 删除仍须承担 \(n+1\) 的准确费用。见 [右轴余量](../work/right-axis-surplus.md)、[全文独审](../work/review-right-axis-surplus.md)。

### 首次关系与唯一表达边界

实际 Apéry 唯一表达值形成半群偏序下闭集 \(U\)，其余多表达域 \(D\) 向上闭。首次多表达值的全部表达支撑两两不交；在三个非 multiplicity 方向时，其真前驱至多二支撑。若全支撑唯一表达点增加一个 primitive 后进入多表达域，该目标已有另一个多表达真前驱，因此不能只考察首次关系目标。

对逐坐标最大可减次数 \(\nu_i(v)\)，定义关系振幅 \(E(v)=\sum_i\nu_i(v)p_i-v\) 及 \(\zeta_\nu(v)=\lfloor\sum_i[\nu_i(v)p_i]_m/m\rfloor\)。振幅沿实际偏序单调，且

\[
z_{\rm int}(v)=\zeta_\nu(v)
-\left\lfloor\frac{E(v)+[v]_m}{m}\right\rfloor.
\]

首次值 \(w\) 有 \(E(w)=(|\mathcal E(w)|-1)w\)，可向每个后代提供振幅下界；多个首次祖先只取最强一个，不能相加多扣同一需求。截断唯一表达前缀时，令 \(\lambda(v)=\lfloor(\max A-v)/m\rfloor\)、\(n_D=\sum_{v\in D}\lambda(v)\)、\(G_D=\sum_{v\in D}\lfloor v/m\rfloor\)。完整账本准确为

\[
K_{\rm int}=K_U-A_{\rm cross}+K_D^{\rm top},
\qquad W=K_U-Z_U+X_U+d\,n_D-G_D,
\]

其中 \(A_{\rm cross}\) 是唯一表达前缀提升链顶增加的容量，恢复全链时须扣回它并加回 \(K_D^{\rm top}\)；有符号的是 \(X_{\rm int}-X_U\)，不能只把它当作多表达域上的进位数。

真实族取 \(M=N(N+1), B=(N+1)^2,C=B+1,w=(N-1)B+NC\)，\(S_N=\langle2M,2B,2C,w\rangle\)、\(N\ge2\)。它的全部 Apéry 多表达值恰为 \(2w,3w\)，唯一首次值是 \(2w\)，其负需求为 \(2N\)，全部唯一表达真前驱的正需求总和却为 \(N(N-1)/2\)。\(N\ge6\) 时单目标支付严格失败，且不足量无界。完整截断净项是 \(dn_D-G_D=-2N-1\)，不能把两多表达值的 \(-Z_D=4N\) 直接当成额外免费容量。一般实际容量判据仍未解决。见 [首次关系振幅](../work/first-relation-amplitude.md)、[全文独审](../work/review-first-relation-amplitude.md)。

### 全部加法关系的带符号消去

对全部实际 Apéry 内加法 \(a_r+a_s=a_k\)，保留准确等式 \(\lambda_r+\lambda_s-\lambda_k=\eta_{r,s}\)，其中 \(\eta\) 由原 conductor 与余数决定。等式可乘任意实数；每个未知点的端点系数减中心系数只须不超过一，就能在有效基线之上得到总链数下界。重复端点计两次，内部中心在同一实际点上消去，因而不重复领取链权。

真实 \(m=30,e=t=8\) 族为 \(S_{Q,B}=5\langle6,6(Q-B)+1,6B+3,6(Q-B)+2\rangle+6(\{0\}\cup[5,\infty))\)，其中 \(Q\ge5,1\le B\le\lfloor(Q-1)/2\rfloor\)。完整乘积 Apéry 截面的组合结构、标签及三十八个正零进位关系保持不变；对每个固定 \(Q\)，conductor、全部极大实际值都相同，但内部实际值与真实 \(n=10Q+5B+16\) 随 \(B\) 改变。

同族上的四种最优下界必须区分：

| 使用的信息 | 总链数下界 |
| --- | --- |
| 原统一联合反射证书 | \(6Q+18\) |
| 准确极大边和仅作为下界与单位基线 | \(6Q+24\) |
| 准确极大边和作为等式与单位基线 | \(6Q+27\) |
| 全部零进位等式、准确极大链与单位基线 | \(6Q+29\) |

后三者都有匹配的完整实变量与整数变量最优端点。最后一个松弛不强制其余对继续保持正进位，所以不能把其最优变量自动称为同一完整关系表的真实半群。原最弱证书已经支付此族，没有新增 Wilf 覆盖；完整零关系不决定实际链权，也不否定更弱而足够支付的普遍下界。输入全部准确正进位则由 \(\sum_s d_{r,s}=a_r\) 重建整个 Apéry 集，属于数据重写。见 [全部加法关系](../work/apery-relation-budget.md)、[全文独审](../work/review-apery-relation-budget.md)。

## 第二十三批结构结论

第二十三批关闭全部二支撑 canonical 区域，并扩大五生成元 primitive 的位置条件。实际轴链给出另一份不依赖分解选择的精确账本；联合反射的真实族则限制仅靠图亏损与极大边和的证明策略。四生成元的有限计算来自完整纸面约化，两个独立实现均覆盖全部剩余域。一般 Wilf 猜想仍未解决。

### 任意次数与维数的二支撑截面

设 \(B\subseteq\mathbb N^{e-1}\) 是原半群的一份完整下闭 canonical Apéry 截面，包含全部非 multiplicity primitive 单位点，\(|B|=m\)。本批证明

\[
\bigl|\operatorname{supp}(y)\bigr|\le2\quad(y\in B)
\quad\Longrightarrow\quad e|L|\ge c.
\]

由下闭性，该条件只须检查三次层没有三个不同坐标的点。它不再要求高次点为纯幂，允许全部平面中的任意混合次数和任意纯尾；也没有假定每个半群都有这样的截面。

证明对 \(C=\sum_B b_Bh_B\) 保留两种完整总量界 \(H\le J'\) 与 \(H\le J_{\rm ax}\)，不逐点混用。把每个正混合平面平移至原点，写其边界余量为 \(F_d(E)=Q(E)+A(E)-p(E)+(d-3)\sum_Eh\)。非单纯形有 \(A\ge2\)，极大点反链强迫三角形下方域，从而精确分类全部负平面。

六生成元及以上由逐行反射、外轴缺边和纯轴预算直接得到 \(C\ge J'\)。五生成元若 \(C<J_{\rm ax}\)，则平面大小和纯轴暴露共同排除所有混合四次及以上点，回到已有的纯高尾定理。四生成元若 \(C<J_{\rm ax}\)（否则已由支撑预算支付），则每个平面必须 \(F_3\le3\)，其平移后最高次数至多三，纯轴长度至多六，因此原 \(m\le49\)；这是一项理论界，没有扫描 multiplicity 或 genus。

剩余完整域包含十四种带方向平面（含空集）、367 个待检平面组合、9882 种轴长度形状，模坐标置换为 1714 类。其中 1694 类由 \(C\ge J_{\rm ax}\) 支付；另九类由实际权重和整数性支付；最后十一类的全部 177342 个互异非零有序循环标签三元组均碰撞。非单位标签没有删去，也没有按单位缩放漏掉轨道。独立实现从 \(\Delta_3\) 中全部四十二个平面下闭集出发，以不同高度算法、置换闭包和位集合碰撞检查重建相同的域与全部结果。

完整证明、二十个剩余形状的逐项证书及两套源码见 [二支撑定理](../work/two-support-budget.md)、[全文独审](../work/review-two-support-budget.md)、[有限核心独审](../work/review-two-support-core.md)。所以任何可能反例的每一份完整 canonical 截面都必须包含三根三次项；结合上一批结果，四生成元还必须有高次混合点。

### 五生成元的右 primitive 窗口与严格 conductor

本批证明两项不同的位置条件：

\[
e\le5,\quad c>m,\quad c\text{ 为 primitive}
\quad\Longrightarrow\quad W\ge1,
\]

\[
e=5,\quad
\exists\ p\text{ 为 primitive},\quad
c\le p\le c+\left\lfloor\frac{m-1}{4}\right\rfloor
\quad\Longrightarrow\quad W\ge0.
\]

在五生成元负例反设下，先得 \(m\ge16,c>2m\)。剥离 \(p=c+\delta<M\) 的孤立单位点后，真正最大值 \(M=c+m-1\) 仍在三坐标集 \(C\) 中。它的真实纤维亏损为 \(D_C=4mn+(m-1)(m-3-c)+4\delta\)，在 \(m\ge16\) 时严格大于八。负例反设与 \(4\delta\le m-1\) 迫使 \(n<m,2m<c\le5m-3\)。放宽一单位后的祖先权重仍严格位于相应左层，故三、四、五层完整影子分类分别给 \(5n>3m\)、\(5n\ge4m\)、\(n\ge m\)，排除窗口。

conductor 的严格结论另按 \(W\le0,\delta=0\) 推导，保留 \(n=m,W=0\) 会迫使 \(c=5m\) 的 primitive 矛盾。\(m\le15\) 的混合四次因子由至少八个实际子和及反射链支付，其余由孤立轴的严格三次容量和任意纯尾增量支付。取 \(T_Q=\{0,5,\ldots,5Q-5\}\cup[5Q-1,\infty)\)、整数 \(Q\ge2\)，有 \(e=5,n=Q,W=1\)，故常数锐。

严格结论包括非 strong conductor。删除后四生成元子半群的准确差却是 \(W(S)=W(T)-n(T)-1\)，所以这里只能推出 \(W(S)\ge-n(T)\)，没有解决一般四生成元 Wilf。一般孤立坐标的容量增量也已精确记录；六生成元的首个负抽象形状被原模差集排除，未被当作真实反例。见 [右窗口](../work/right-primitive-window.md)、[独审](../work/review-right-primitive-window.md)。

### 实际轴链与多表达修正

对实际 Apéry 值 \(v\) 和非 multiplicity primitive \(p_i\)，令 \(\nu_i(v)=\max\{j\in\mathbb N_0:v-jp_i\in S\}\)。全部实际 \(p_i\) 链是有限连续链。按链反射得到

\[
W=K_{\rm int}-Z_{\rm int}+\mathcal X_{\rm int},
\qquad
Z_{\rm int}=\sum_v\left(
\left\lfloor\frac vm\right\rfloor
-\sum_i\left\lfloor\frac{\nu_i(v)p_i}{m}\right\rfloor
\right).
\]

这里 \(K_{\rm int}\) 按实际链点数乘顶部真实链权求和，包含全部非 multiplicity 轴、右 primitive 轴和单点链；\(\mathcal X_{\rm int}\ge0\) 保留反射进位，\(Z_{\rm int}\) 可以为负。canonical 纤维只是实际链的连续分块；合并所减少的容量与多表达修正、进位差严格对应，不能重复领取这两项收益。

令 \(s_{\min}(v)\) 为逐值最小分解支撑数，\(J_{\min}=\sum_v(s_{\min}(v)-1)_+\)，\(D_{\rm mult}\) 为有多个 primitive 表达的实际 Apéry 值数。对 \(S\ne\mathbb N_0\)，再定义 \(\mu=\min_i\lfloor p_i/m\rfloor\ge1\)。不同表达消去公共因子后，两边至少各有两项，故

\[
Z_{\rm int}\le J_{\min}-2\mu D_{\rm mult},
\qquad
W\ge C_{\rm int}-J_{\min}+2D_{\rm mult}.
\]

其中 \(C_{\rm int}\) 用上方实际 Apéry 差的 primitive 表达最大项数替代链顶权，满足 \(C_{\rm int}\le K_{\rm int}\)。最小支撑选择不必组成下闭集，因为该步只逐值估计，不用它建立纤维。若每个非零唯一表达值为纯幂，且每个多表达值的最小支撑至多 \(2\mu+1\)，则 \(Z_{\rm int}\le0\)，从而满足 Wilf。\(S=\mathbb N_0\) 以空轴和及 \(W=0\) 单独处理，不定义 \(\mu\)。非 Apéry PD 在同一目标列的尾段彼此嵌套，不能视为独立的未用左链容量；关系周期也保留全部下降扣项。这些恒等式尚未证明一般支付或扩大全部旧覆盖。见 [实际轴链](../work/intrinsic-axis-chain.md)、[独审](../work/review-intrinsic-axis-chain.md)。

### 联合反射的亏损与信息边界

全部极大中心图中每点至多有 type \(t\) 个反射邻居，环只计自身一个邻居，且没有孤立点，因此 \(\nu_f\ge N/(t+1)\)。原统一证书对 \(t\ge2,e\ge t+1\) 已自动证明 Wilf；\(t=1\) 保留完整 Apéry 反射的准确取整，得到 \(2n=c\)。这是恢复旧 type 区域，而非新增覆盖。

真实族 \(\langle D(D+2),D(D+2)+1,D(D+2)+D+1\rangle\)、整数 \(D\ge2\)，具有唯一缺角方盒 Apéry 集。其完整极大反射图为 \(P_5\sqcup P_7\sqcup\cdots\sqcup P_{2D+1}\)，从而 \(\delta=D-1\to\infty\)，但 \(e=3\) 固定。这否定对全部半群的有限值绝对界 \(\delta\le f(e)\)，没有否定限定在 \(t\ge e\) 区域的进一步条件。

另取 \(S_B=\langle6,6B+1,12B-2\rangle\)、整数 \(B\ge1\)。完整图为 \(P_3\)，实际三点链权为 \((B,2B,B)\)，两条准确极大边和均为 \(3B\)。保留图、正整数点权、全部准确边和及外部中心链，仍允许 \((1,3B-1,1)\)，所能推出的最优总下界为 \(6B+1\)，而实际 \(n=7B\)。损失 \(B-1\) 无界，补回极大边的取整盈余也无法消除；替代点权只属于明确的图信息松弛，不声称另有半群实现。两族始终由原联合证书支付。见 [反射边界](../work/reflection-defect-boundary.md)、[独审](../work/review-reflection-defect-boundary.md)。

### 完整纤维支付与正亏损的逐点障碍

在同一完整实际 canonical 集上，每条带方向标签的完整纤维 \(F\) 有整数容量 \(a_F=|F|k_{\operatorname{top}F}\)，总和准确为 \(K\)。另保留总容量 \(\mathcal X\) 的共享进位池。正需求点 \(y\) 有 \(\zeta(y)\) 个单位需求，可以访问它的全部入射纤维和共享池。整数流割定理给出精确支付条件

\[
\sum_{y\in D}\zeta(y)
\le\mathcal X+\sum_{F:F\cap D\ne\varnothing}a_F
\quad\text{对每个非空正需求点集 }D.
\]

顶层 \(k_y=0\) 的全部入射纤维容量为零，故 \(Z_0=\sum_{k_y=0}\zeta(y)\le\mathcal X\) 是必要条件。正高度点可使用真正的外支撑单点方向 \(\beta_0(y)=\#\{i:y_i=0,y+e_i\notin B\}\)；不能把每个零坐标自动视为单点纤维。在支撑至多二、\(d\ge3\) 时，正高度点的正需求由外支撑单点容量自动支付，完整 Hall 条件因而等价于 \(Z_0\le\mathcal X\)。这一二支撑条件的普遍性仍未判定，前述二支撑 Wilf 定理由不同预算与有限约化证明；一般区域的顶层与 Hall 普遍性已被第二十四批真实族否定。

对整数 \(q\ge3\)，真实族

\[
S_q=\langle14q,22q,23q,57q,61q,62q,63q,
70q+1,70q^2-45q-1\rangle
\]

有固定 \(e=9\)、\(M=70q^2-1\)、\(Z=q+3\)、\(\mathcal X=5\)、\(H=q-2>0\)。统一选择新 \(70q+1\) 轴优先的 lex 截面，实际最大点的需求为一，而全部坐标的逐点整数与进位资源之和为零。完整逐点支付在所有参数上失败。该族的其他需求可分别使用不同单点纤维，最大点则使用一份共享进位，因此整个 Hall 判据仍成立；真实 \(W=245q^2-184q+36>0\)。完整 Apéry、primitive、选择规则及全参数计数均有纸面证明，见 [完整纤维](../work/axis-fiber-payment.md)、[独审](../work/review-axis-fiber-payment.md)。

## 第二十二批结构结论

第二十二批扩大两个有明确前提的 Wilf 区域，并建立按支撑数计费的模恒等式与实际除子集的联合反射证书。完整七项增强下界的普遍非负性则被真实四生成元无限族否定。五篇正文保留完整参数推导；新数学程序执行次数为零，没有参数扫描或旧分类重跑。一般 Wilf 猜想仍未解决。

### 四生成元的任意三次层纯高尾

若 \(e=4\)，并存在同一份完整 canonical Apéry 集 \(B\subseteq\mathbb N^3\) 满足

\[
y\in B,\quad |y|\ge4
\quad\Longrightarrow\quad |\operatorname{supp}(y)|=1,
\]

则 \(W\ge0\)。这次不再排除三根三次项，纯尾条数与长度仍任意。

有三根项时，三个混合二次点均存在。设影子平方数为 \(\ell\)、三次点数为 \(t\)，则 \(t\le3\ell+1\)，负基底只可能是 \(\ell=2,t=7\) 或 \(\ell=3,t=8,9,10\)。纯尾精确增量保持非负；剩余各缺项类型由实际权重平均或原模差集完整处理。两个影子平方的临界界 \(W\ge-1/9\) 通过整数性闭合，其他小端点保留 \(M\ge4(m+1)\) 后均为正。

差集只在交叉和包含于原 \(B\) 时使用。取 \(E=\Delta_2^3\setminus R,D=\Delta_1^3\)，每删一个平方或混合二次点分别少三个或两个差，故 \(|E-D|=28-3r_p-2r_m\)。这里从未把三次截断配置新模数。无高尾时仍只对原完整集调用旧三次定理。完整二十八式及范围见 [任意三次层纯尾](../work/pure-tail-cubic.md)、[独审](../work/review-pure-tail-cubic.md)。

### 最大 Apéry primitive 的全部五生成元

上一批已把这一前提下的五生成元负例限制为

\[
m\ge16,\qquad n<m,\qquad2m<c\le5m-3.
\]

删去最大 primitive 的孤立单位点后，原 \(m-1\) 点集 \(C\subseteq\mathbb N^3\) 仍在模 \(m\) 下单射，且全部实际权重至多 \(c+m-2\)。其最高次数不超过 \(q=\lceil c/m\rceil\in\{3,4,5\}\)。对各层的实际除子影子按原链分层收费，再用正规影子不等式，三层给 \(5n>3m\)，四层给 \(5n\ge4m\)，五层给 \(n\ge m\)；唯一接近完整三次单纯形的低容量端点由二十二或二十八点差集排除。因此旧负例窗口全被排除，得到

\[
\boxed{e\le5,\quad \max\operatorname{Ap}(S,m)\in P(S)
\quad\Longrightarrow\quad W\ge0.}
\]

最高次数至多三的分支与旧三坐标三次定理交叠；新增闭合包括四次、五次层及任意 conductor 的完整范围。若 \(e(T)\le5,c(T)>m\) 为 primitive，且删除 conductor 后 \(c(T)+m\) 新生为 primitive，即 strong 删除，则 \(W(T)=W(T\setminus\{c(T)\})+1\ge1\)。五生成元非 strong 删除会产生一般四生成元子半群，本文未据此作同样结论。完整证明与取等族见 [五维排除](../work/primitive-apery-five.md)、[独审](../work/review-primitive-apery-five.md)。

### 轴进位与混合极大点

固定有限非空下闭集 \(B\subseteq\mathbb N^d\)、\(|B|=m\)，以及将它双射到 \(\mathbb Z/m\mathbb Z\) 的循环标签 \(u\) 与任意目标 \(r\)。令 \(T_i(y)\) 为固定其他坐标、沿第 \(i\) 轴通过 \(y\) 的原纤维顶部，\(r_y=[r-u\cdot y]_m\)，并定义

\[
g_i(y)=[y_i u_i]_m,
\qquad \zeta(y)=\left\lfloor\frac{\sum_i g_i(y)}m\right\rfloor,
\qquad \chi_i(y)=\mathbf1_{\{r_{T_i(y)}+g_i(y)\ge m\}}.
\]

完整纤维反射给出精确式

\[
\boxed{H=Z-\mathcal X,\qquad
Z=\sum_B\zeta(y),\quad\mathcal X=\sum_{i,y}\chi_i(y),\quad
H\le Z\le J_{\rm ax}:=\sum_B(|\operatorname{supp}(y)|-1)_+.}
\]

纯轴点的 \(J_{\rm ax}\) 贡献恒为零。新界与旧 \(J'\) 只在完整总量上合并为 \(H\le\min(J',J_{\rm ax})\)，不能逐点混用两套折扣。实际预算仍准确为 \(W=(C-J_{\rm ax})+(K-C)+(J_{\rm ax}-Z)+\mathcal X\)。按每个高次终点实际出现的尾段总次数折算 \(\zeta\)，还得到不重计的高度层恒等式；二次模池与负高度层仍需共同支付。

任意非空有限下闭集 \(E\subseteq\mathbb N^k\) 若每个极大点次数至少为非负整数 \(a\)，则纤维反射给出 \(\sum_E h\ge\lceil a|E|/(k+1)\rceil\)。对支撑至多二的原完整 canonical 集 \(B\)，令 \(N_{ij}\) 为第 \(ij\) 平面的混合点数；只对 \(N_{ij}>0\) 定义该平面混合极大点的最小原次数 \(D_{ij}\)，并令 \(C_{\rm pure}\) 为纯点容量。于是

\[
C\ge C_{\rm pure}+(d-2)\sum_{\substack{i<j\\N_{ij}>0}}
\left\lceil\frac{(D_{ij}-2)N_{ij}}3\right\rceil,
\qquad J_{\rm ax}=\sum_{i<j}N_{ij}.
\]

因此只要每个混合极大点的次数至少为 \(D\)，且 \((d-2)(D-2)\ge3\)，就有 \(C\ge H\)。这里 \(d=e-1\ge3\)：四生成元需要混合极大点至少五次，五生成元至少四次，六生成元及以上至少三次。它允许各混合平面任意形状、无界混合次数和任意纯尾；低次混合因子仍然存在。

完整二支撑截断 \(B_{d,v}=\{|y|\le v,|\operatorname{supp}(y)|\le2\}\) 的全部 \(d\ge3,v\ge1\) 也已处理：\(v\le2\) 由旧 \(J'=0\) 支付；在 \(v\ge3\) 中，阈值外只有三个小循环形状，由前三次模矩排除。四维族虽始终有旧 \(C<J'\)（\(v\ge3\)），新界在 \(v\ge4\) 已支付；没有为其余形式形状自动提供实际实现。一般支撑集合的加权版本及完整推导见 [轴进位](../work/axis-carry-bound.md)、[独审](../work/review-axis-carry-bound.md)。

### 多个实际中心的联合反射

取正实际 Apéry 中心 \(X\)，边为 \(u,v\in S\setminus\{0\}\) 且 \(u+v\in X\) 的无序对。所有端点都是左 Apéry 值，边下界为 \(\lambda(u)+\lambda(v)\ge K_{u+v}\)，其中 \(K_x=\lceil(2c-x)/m\rceil\)。各顶点总负荷至多一、环负荷按两倍计算，便可联合多份反射而不重复领取同一条链。

特别取全部半群偏序极大 Apéry 值 \(F\) 为中心，令 \(U=A\setminus(\{0\}\cup F)\)、\(N=|U|\)、\(H_F=\sum_{x\in F}\lambda(x)\)，并令

\[
\gamma=\left(\left\lceil\frac{c-m+1}{m}\right\rceil-2\right)_+,
\qquad
\delta(G)=\max_{Y\text{ 独立}}(|Y|-|N_G(Y)|).
\]

这里独立集不含有环的顶点。二部拷贝与交替路径给出 \(\nu_f(G)=(N-\delta(G))/2\)，因而

\[
\boxed{n\ge q+H_F+N+
\left\lceil\frac{\gamma(N-\delta(G))}{2}\right\rceil.}
\]

空端点情形准确对应 \(e=m\)，单独处理；未证明一般图的 \(\delta\) 自动足够小。只有两个中心时，各分量是至多带一个端点环的交替路径，亏损恰为无环奇阶路径数。非零整数平移排除圈，原集合不被误作全局平移不变。

真实族 \(\langle2D+1,Q(2D+1)-1,Q(2D+1)+1\rangle\)、整数 \(D,Q\ge2\)，联合证书始终证明 Wilf。\(Q\ge6\) 时，给任一单个完整除子集准确链权、外部非极大点单位下界的所有单中心证书仍失败。例 \(\langle5,29,31\rangle\) 的 \(c=58\)，加强单中心最多给 \(n\ge19\)，联合给 \(n\ge24\)。此三生成元族本已属于旧 Wilf 区域，只用于严格区分机制。相交除子集的无界重复权与跨差集碰撞也有真实族，见 [联合反射](../work/apery-joint-reflection.md)、[独审](../work/review-apery-joint-reflection.md)。

### 完整增强下界的真实无界失败

取整数 \(t\ge2\)，令

\[
S_t=\langle13,13t+1,13t+3,13t+9\rangle.
\]

七条严格三次约化和十三个互异剩余给出唯一实际 Apéry 表达。全部六个 PP 都是唯一的左二次值，二十一个 PD 及其碰撞和取整被完整列出。保留全部七项 \(\mathcal C_{\rm nr}\) 及完整尾项后，准确有

\[
W=21t+19,\qquad
\mathcal C_{\rm nr}=\frac{82t+62}{3},\qquad
\mathcal T_{\rm tail}=4,
\]

\[
\boxed{\mathcal L_{\rm nr}=W-\mathcal G
=\frac{35-8t}{3},\qquad
\mathcal G=\frac{71t+22}{3}.}
\]

因此 \(t\ge5\) 时增强下界严格为负，且趋于负无穷。该族没有非 Apéry PP、强制 PD、额外分量根或 Apéry 秩余隙，损失全部来自未强制的非 Apéry PD 基权。二项代表已选走全部 PP，新旧邻域阈值也均失败；这些恒等式与充分条件自身保持正确。

族内首个负成员 \(\langle13,66,68,74\rangle\) 有 \(c=204,n=82,W=124\)，完整增强下界为 \(-5/3\)。实际后继证书却仍有 \(C=21,J'=3\)，且 \(K=21t+17,H=-2\)。所以它不是 Wilf 反例，不是实际 \(H>0\) 的困难族，也不在全部旧证书之外。被否定的是 \(\mathcal L_{\rm nr}\ge0\) 的普遍候选，见 [三次关系障碍](../work/cubic-relation-obstruction.md)、[独审](../work/review-cubic-relation-obstruction.md)。

## 第二十一批结构结论

第二十一批将纯高尾形状闭合到全部嵌入维数，并从实际子和反射、后继高度层、二层关系和 Frobenius 零边界取得新的接口。五篇正文与五份独立全文审查保留完整参数证明。新增数学程序执行次数为零，没有参数扫描或旧分类重跑；一般 Wilf 猜想仍未解决。

### 纯高尾的全部维数

设 \(B\subseteq\mathbb N^{e-1}\) 是原半群全部非 multiplicity primitive 坐标上的同一份完整 canonical Apéry 集，包含右 primitive 坐标。新的定理为

\[
\boxed{
\begin{gathered}
|y|=3\Longrightarrow|\operatorname{supp}(y)|\le2,\\
|y|\ge4\Longrightarrow|\operatorname{supp}(y)|=1
\end{gathered}
\quad\text{对全部 }y\in B
\quad\Longrightarrow\quad W\ge0.
}
\]

纯尾的条数与长度、\(e,m,c\) 均不受上界限制。高维使用原三次影子与纯尾非负增量，\(e\le3\) 使用已有独立证明；本批闭合 \(e=4,5\) 的所有负影子分支。

证明保留两个实际接口。若所有纯立方都在原 \(B\) 中，且一份混合二次点在 \(B\) 中极大，则它的几何高度为零，实际整数层却至少为一，贡献 \(K-C\ge e+1\)。另令 \(M=c+m-1\)、\(d=e-1\)，Apéry 权重总和准确给出

\[
W=dM-\frac{d+1}{m}\sum_{y\in B}\lambda\cdot y
-\frac{(d-1)(m-1)}2.
\]

五生成元只剩满混合三次层附加零至三条四次尾的低容量分支。有尾者由实际权重平均支付；无尾者原 \(m=31\)，前三次矩迫使四个互异非零轴标签具有相同四次幂，与 \(\mathbb F_{31}\) 中每个非零四次幂值至多有两个根矛盾。四生成元则完整分为二轴四项层、七项星、全部九项与缺一项三次层；容量未付的其余有尾分支用实际权重平均，无尾时仅对原 \(B=B_0\) 调用已独审的完整三次定理。

因此新结果并非任意抽象形状的 \(C\ge J'\) 定理。三次截断没有另设模数，极大二次点的整数层盈余也没有被删去。只要求支撑数至多二、环境维数四的抽象高混合族已有无界 \(C-J'<0\)，该几何捷径不能替代纯高尾前提。完整证明及依赖边界见 [纯尾算术](../work/pure-tail-arithmetic.md)、[独审](../work/review-pure-tail-arithmetic.md)。

### 实际子和的反射与密度

对正 Apéry 值 \(x\)，取实际除子集 \(\mathcal D_x=\{u\in S:x-u\in S\}\)，或其中包含 \(0,x\) 且反射不变的子集 \(T\)。所有真除子都在左 Apéry 中。记

\[
V=|T|,\quad q=\lceil c/m\rceil,\quad
h=\lceil(c-x)/m\rceil,\quad K_{\rm ref}=\lceil(2c-x)/m\rceil.
\]

定义真实链权 \(\lambda(u)=\lceil(c-u)/m\rceil\)。对任意 \(O\subseteq\operatorname{Ap}(S,m)\setminus T\)，令 \(E\) 为其真实链权和，\(\delta=K_{\rm ref}m-(2c-x)\)、\(\eta=q+h-K_{\rm ref}\in\{0,1\}\)，并令 \(z\) 数 \(O\) 中满足 \([(u-c)]_m\le\delta\) 的值。反射与完整原标签给出

\[
\boxed{
n\ge E+\left\lceil
\frac{VK_{\rm ref}+\max\{0,V+z-\delta-1,2\eta\}}2
\right\rceil.
}
\]

对任意实际 primitive Apéry 表达 \(x=\sum_{i=1}^s\alpha_i a_i\)，其中根 \(a_i\) 互异、\(\alpha_i\ge1\)、\(D=\sum_i\alpha_i\)，现在取 \(T\) 为这份表达的全部实际去重子和值。它的体积满足

\[
V\ge sD-\frac{s(s-1)}2+1;
\qquad s\ge2\Longrightarrow V\ge2D.
\]

增长证明使用 primitive 之间在模任一支撑根下的标签互异，不假定表达向量单射。只有当 \(\alpha\) 属于同一份下闭单射 canonical 集时，才可进一步用 \(V=\prod_i(\alpha_i+1)\)。每份表达还给 \(q\ge D\)。故任何反例的全部实际混合 primitive Apéry 表达都必须满足

\[
\boxed{x<c:\ D<m/e;\qquad x\ge c:\ D-1+1/D<m/e.}
\]

全参数族 \(\langle2D,2D+2,2Dt+1\rangle\)、整数 \(D\ge2,t\ge1\)，使 \(V=2D\) 及右反射计数取等；双倍截断将同一体积等号移到左侧。实际例 \(\langle6,7,16,17\rangle\) 中两个右 primitive 链权为零，却占满低标签窗，把 \(x=21\) 的计数下界从五提升为六。多个子和集的链权仍不可重复相加。见 [反射体积](../work/apery-subbox-bound.md)、[独审](../work/review-apery-subbox-bound.md)。

### 后继负层与不能省略的模盈余

对同一份全轴下闭集，令 \(P=\{y\in B:|y|\ge2\}\)、\(h(y)\) 为联合后继高度；对每个整数 \(r\ge1\)，取

\[
T_r=\{y\in P:h(y)\ge r\},\qquad
\Psi_r=\sum_{y\in T_r}b(y)
-\sum_{y\in P}\#\{i:y+re_i\in B\}.
\]

若全部 \(\Psi_r\ge0\)，则 \(C-J'\ge U_1+M_1+2M_2\ge0\)，用于原真实 canonical 集便得到 Wilf。这个条件严格扩大每个二次点 \(b\ge a\) 的旧条件。真实非乘积族 \(m=(n+1)^2,S_n=\langle m,m+1,m+n+1,2nm-1\rangle\)、整数 \(n\ge2\)，在点 \((1,1,0)\) 有 \(b=1<a=2\)，全部高度层却通过；某条完整纤维甚至净负，需由同层其他纤维支付。

另一方面，奇整数 \(s\ge5\) 的真实族

\[
m=s(s+4),\qquad S_s=\langle m,m+2,m+s+2\rangle
\]

具有方形删去 \(2\times2\) 顶角的完整最小 Apéry 形状，并满足

\[
K=C=s^2(s+1),\qquad
J'=s^3+3s^2-8s+4,\qquad
H=-\frac{s+1}{2},\qquad
W=C+\frac{s+1}{2}>0.
\]

因此全部成员都有 \(K=C<J'\)。本族 \(s=5\) 的例 \(\langle45,47,52\rangle\) 给 \(150<164\)，而真实 \(W=153\)。这否定普遍 \(K\ge J'\)，没有否定 Wilf。一般支付必须保留精确分解中的 \(J'-H\)，不能只重组几何负项并添加 \(K-C\)。见 [后继负项](../work/successor-defect.md)、[独审](../work/review-successor-defect.md)。

### 二层关系的完整权与相容代表

记 \(k\) 为非 multiplicity 左 primitive 数，\(N_P\) 为这些根的链权和，\(R\) 为右 primitive 数，\(h\) 为左 Apéry composite 数。内在二层原子集合为

\[
A_2=\operatorname{Ap}(S,m)\cap(2M_+\setminus3M_+),
\qquad M_+=S\setminus\{0\}.
\]

它要求所有 primitive 表达都恰有两项。在两个端点均为非 multiplicity 左 primitive 的原 PP 允许池中，对每个 \(A_2\) 值删去一个最小链权 PP 代表，其余全部 PP 的完整权记为 \(U_\sigma\)。有 PD 表达的 Apéry 值，其 PD 交换图分量数记为 \(c_w\)，并令 \(B_1=\sum_{c_w>0}(c_w-1)\)。原根、PP、取整及右尾可以精确重组，推出

\[
\boxed{
R+\frac{B_1}{k}+\frac{U_\sigma}{N_P}
\ge J_{\rm neigh}
\quad\Longrightarrow\quad W\ge(R+1)h,
\qquad h>0.
}
\]

该条件包含上一批邻域／PP 阈值；\(h=0\) 直接处理，不作除零。右尾标签窗同时支付纯 PP 的低权代表与 PD 纤维低权项，各实际和值不重计。

统一选择“最大表达次数、最小链权、同一 lex 次序”给出相容下闭截面。其二次点恰对应 \(A_2\)，所有高层的二次因子都必须属于这同一份代表。用全部 \(d=e-1\) 个坐标构造所选左二次非环图，记平方标记为 \(\ell_i\in\{0,1\}\)，则

\[
2\deg(i)+2\le d\quad(\ell_i=1),
\qquad
2\operatorname{codeg}(i,j)+3(\ell_i+\ell_j)\le d+2
\quad(ij\text{ 为边})
\]

足以使每个二次点 \(b\ge a\)，支付任意高层。Apéry 交换秩的精确余隙另等于各连通分量内部的加权缺边和；跨分量非邻接已经属于根容量，不能再计。远处的最小关系也不能自动代替原右尾。见 [关系容量](../work/relation-capacity.md)、[独审](../work/review-relation-capacity.md)。

### 最大 primitive 与零余量边界

如果原最大 Apéry 元 \(M=c+m-1\) 是 primitive，其坐标仅有一个孤立单位点。剥离该点后剩余 \(m-1\) 个实际值的 \((e-2)\) 维下闭集，用纤维顶端平均可得

\[
\boxed{
W\ge\frac{(m-e)c-\tfrac12e(e-3)(m-1)(m-2)}{(e-1)m},
\qquad e\ge3.
}
\]

若 \(e=4,m>4,W=-k<0\)，它迫使 \(c\le2m-1-3m(k-1)/(m-4)<2m\)，与浅层严格界 \(W\ge(n-1)(2m-c)>0\) 矛盾。低维端点直接处理，故最大 Apéry primitive 的全部 \(e\le4\) 半群满足 Wilf。

进一步，若 \(T\) 的 conductor \(x>m\) 为 primitive，删除它仅可能新生 \(x+m\)。有新生时子半群的最大 Apéry 元为 primitive；无新生时嵌入维数降低一。于是全部 \(e(T)\le4\) 都有 \(W(T)\ge1\)，无界 conductor 族达到一。这排除了这些维数的 strong 零余量祖先，不假定 Wilf 等号已经分类。一般剩余窗口及单列多步精确式见 [Frobenius 零边界](../work/frobenius-zero-boundary.md)、[独审](../work/review-frobenius-zero-boundary.md)。

对任意 \(e=5\)、最大 Apéry 元为 primitive 的负例，密度定理与剥离集的锐纤维亏损界进一步迫使

\[
\boxed{m\ge16,\qquad n\le m-1,\qquad2m<c\le5m-3.}
\]

这里使用上界 \(M-1\) 的亏损量满足 \(D^*\ge D_C>8\)，并没有假定剥离集的真实最大值恰为 \(M-1\)。第二十一批由此将相应五生成元负例压到 \(\lceil c/m\rceil\in\{3,4,5\}\)；这个窗口现已由 [第二十二批完整排除](../work/primitive-apery-five.md) 闭合，相应 strong 零祖先也已排除。

## 第二十批结构结论

第二十批证明不含四团的实际父图在 \(e\ge13\) 时满足 Wilf，并从二次后继、乘积几何、未用和值与半群变形发展四种不依赖该图前提的机制。七篇正文与六份审查保留完整推导、真实例族、适用条件及失败方向。全部新增数学工作为纸面推导，没有执行数学程序；一般 Wilf 猜想仍未解决。

### 不含四团的实际父图

令 \(A_L=\operatorname{Ap}(S,m)\cap[1,c)\)。图 \(G\) 的顶点为全部实际值 \(A_L\)，不同 \(u,v\) 相邻当且仅当 \(u+v\in A_L\)；允许原父对池有平方环，但团只使用互异实际顶点。这里包括 composite 端点，并非仅看 primitive 子图或某份选定分解。

新的定理为

\[
\boxed{K_4\not\subseteq G,\quad e\ge13
\quad\Longrightarrow\quad C(B)\ge J'(B)\quad\Longrightarrow\quad W\ge0.}
\]

结论适用于全部非 multiplicity primitive 坐标中的任一 canonical Apéry 下闭集 \(B\)，包括右 primitive 的坐标。证明分为三个可分别核查的部分。

首先，六个实际四团证书排除 \(8a\)、\(5a+b\)、\(3a+2b\)、\(3a+b+d\)、\(2a+2b+d\) 及四异根之和。因子闭性保证使用的正真子和既为 Apéry 又严格位于 conductor 左侧；顶点互异另由大小或 primitive 性证明。因此次数至少四的表达只可能是纯四至七次、混合四次的 \(31,22,211\) 三型，或混合五次的 \(41\) 型。该限制对全部实际表达成立。

其次，三次截断 \(B^{(3)}\) 的二次影子支持图不含四团。令 \(B_3=\{z\in B:|z|=3\}\)。把平方前驱视为顶点颜色，用非邻接同邻类的整体复制，将加权极值归约到至多三个完全分部；全部颜色和部大小分支给出

\[
C(B^{(3)})\ge |B_3|\qquad(d=e-1\ge7).
\]

最后，四次层对 \(\Phi=C-J'\) 的精确增量为

\[
L_{\le2}+(d+3)s_3-6t_4,
\]

其中 \(L_{\le2}\ge0\)，\(s_3\) 是四次层的三次影子数，\(t_4\) 是四次点数。对全部允许四次型作共同分数分配，得到

\[
t_4\le\frac{3(d^2+1)}{(d+1)(d+2)}s_3,
\qquad
a_d:=\frac{d^3-12d^2+11d-12}{(d+1)(d+2)}>0
\quad(d\ge12).
\]

先加入全部纯尾，再加入混合五次；各级纯五、六、七次点至少贡献 \(d-4,2d-6,3d-8\)，每个混合五次至少贡献 \(d-6\)。共享纯前驱的边界损失每次都扣除。因此全部允许高层共同非负，存在高层时严格为正，接回三次基底即证定理。

三次截断只参与原 \(d\) 个坐标中的组合计数；\(W=K-H\)、\(K\ge C\)、\(H\le J'\) 始终在原完整 \(B\) 上使用。十一维全部允许四次点给增量 \(-22\)，只证明这一抽象类型域的统一阈值不能低于十二，没有建立真实 \(K_4\)-free 实现或证明实际 \(e=13\) 门槛最优。完整证明见 [实际结构](../work/clique-parent-structure.md)、[三次预算](../work/clique-cubic-budget.md)、[混合高层](../work/mixed-layer-shadow.md) 与 [联合独审](../work/review-clique-parent-structure.md)、[高层专审](../work/review-mixed-layer-shadow.md)。

### 实际团数的锐次数界

对任意实际混合 primitive Apéry 表达 \(\alpha\)、\(D=|\alpha|\ge3\)，沿坐标半向量构造单调链，再加入其他 primitive 根；二根指数均为奇数的端点另补一个 composite 顶点，得到

\[
\omega(G)\ge\left\lfloor\frac D2\right\rfloor+1.
\]

这一步只用单调链的严格递增与 primitive 性，不假设所有不同子表达都给不同实际值。对纯表达分别有

\[
Da\in\operatorname{Ap}(S,m)\Longrightarrow
\omega(G)\ge\left\lfloor\frac D2\right\rfloor,
\]

\[
Da\in A_L\Longrightarrow
\omega(G)\ge\left\lfloor\frac{D+1}{2}\right\rfloor.
\]

因此 \(\omega(G)\le r\) 时，混合次数至多 \(\max(2,2r-1)\)，纯次数至多 \(2r+1\)，左纯次数至多 \(2r\)。canonical 半盒还给出依赖各坐标指数乘积的更强团下界，但其单射前提与上述任意实际表达论证明确区分。

对每个整数 \(r\ge2,t\ge1\)，取 \(k=2r-1,m=2k,a=m+2,b=mt+1\)。真实 \(S=\langle m,a,b\rangle\) 有 \(\omega(G)=r\)，其最大 Apéry 值 \(M=m(k+t)-1\) 的混合次数为 \(2r-1\)，达到右侧锐界。再取 \(2S\cup[2M+2,\infty)\)，得到同一团数与左混合锐界；全部新增奇数 primitive 也在证明中计入，嵌入维数为 \(4r+1\)。纯次数两界由 \(\langle2r+2,2r+3\rangle\) 同时取等。见 [完整结构与实现](../work/clique-parent-structure.md)。

### 二次后继支付任意混合高层

对含全部单位向量的有限下闭 \(B\subseteq\mathbb N^d\)，令 \(a(y)\) 为存在的立即后继方向数，\(b(y)=\sum_{i:y+e_i\notin B}(y_i+1)\)，\(h(y)=\max_{z\in B,z\ge y}|z-y|\)，\(t_i(y)=\max\{t:y+te_i\in B\}\)。尾段双计数给出

\[
\sum_{|y|\ge2}\sum_i t_i(y)=J'+M_1+2M_2,
\]

其中 \(M_1\) 计全部次数至少三、指数型 \((D-1,1)\) 的混合点，\(M_2\) 计其他混合高次点。记单位层容量为 \(U_1\)，便有精确式

\[
C-J'=U_1+M_1+2M_2
+\sum_{|y|\ge2}\left(b(y)h(y)-\sum_i t_i(y)\right).
\]

若每个二次点满足 \(b(y)\ge a(y)\)，则该条件沿下闭序向上保持，且 \(\sum_i t_i\le a h\le b h\)，从而得到组合下界。用于原完整 canonical Apéry 形状时，进一步有

\[
\boxed{W\ge C-J'\ge U_1+M_1+2M_2\ge0.}
\]

高层次数和混合方式均不受限制。一个更容易检查的推论是：把全部 \(d=e-1\) 个非 multiplicity primitive 作顶点，仅在二项和属于左 Apéry 时连非环边，记最大度为 \(\Delta\)，则每个二次点有 \(a(y)\le\Delta+1\)，所以 \(e\ge2\Delta+3\) 足够。另一推论允许坐标分割为大小至多 \(d/2\) 的块，只要求每个三次以上点的支持位于一个块内，跨块二次点任意。

真实族 \(\langle2t+1,2t+2,2t+3,t(2t+1)-2,t(2t+1)-1\rangle\)、整数 \(t\ge4\)，具有 \(e=5,\Delta=1\)、无界混合次数、\(c=(t-1)(2t+1)\) 及 \(W=3(t-1)(t-2)\)。它在 \(t\ge8\) 时含实际父图三角形与两条不交边，说明新条件不要求无三角形；未宣称该族在全部旧充分条件之外。该二次局部条件也不是每份真实截面的自动性质。证明、实际族及纯几何阈值障碍见 [后继预算](../work/successor-budget.md)、[独审](../work/review-successor-budget.md)。

### 任意基底的充分长棱柱

设全轴有限下闭集 \(A\subseteq\mathbb N^p\)，\(N=|A|\)，\(\mathcal H_A=\sum_Ah_A\)，整数 \(L\ge1\)，\(B=A\times\{0,\ldots,L\}\)。精确乘积式为

\[
C(B)-J'(B)
=(L+1)\bigl(C(A)+\mathcal H_A-J'(A)\bigr)
+\frac{(p-1)NL(L+1)}2+L(p+2)-1.
\]

故 \(p\ge2\) 时，令 \(E_A=J'(A)-C(A)-\mathcal H_A\)，条件

\[
L\ge\max\left\{1,
\left\lceil\frac{2(E_A)_+}{(p-1)N}\right\rceil\right\}
\]

保证 \(C(B)-J'(B)\ge L(p+2)-1>0\)。基底可有任意混合高层。\(p=1\) 时基底是区间，乘积为已支付的二维盒；不能使用含 \(p-1\) 分母的公式。

任意正边长的方盒也有显式正容量公式，并有混合进位生成元的真实唯一 Apéry 实现。方盒的 Wilf 形状此前已由旧矩形定理覆盖；此处新增的是直接容量与一般基底乘段预算。旧十四点 \(H>0\) 实际例经缩放附加构造后，其 \(q\) 点新轴给 \(C-J'=35q^2+7q-9>0\)、\(q\ge2\)，而新轴的模阶为 \(14q\)，不要求旧子群柱体的轴阶条件。

真实应用要求整个乘积已经是原半群全部非 multiplicity primitive 坐标中的 canonical 形状；任意形式基底乘段不自动产生半群。证明及旧边界族比较见 [棱柱预算](../work/prism-budget.md)、[独审](../work/review-prism-budget.md)。

### 非邻接、分量根与取整的联合增强

沿用原实际 PP／PD 允许对池，令 \(P_L^*\) 为排除 \(m\) 的左 primitive，\(Z\) 为左 Apéry composite，\(h=|Z|\)、\(k=|P_L^*|=p-1\)，\(R=R_P\)。对每个 \(z\)，取全部实际根支持及允许共同邻域

\[
C_z=\bigcap_{a\in\operatorname{Supp}(z)}
\{b\in P_L^*:a+b\in\operatorname{Ap}(S,m)\cap[1,c)\}.
\]

对角只有在 \(2a\) 确在左 Apéry 时才允许。每个 \(b\notin C_z\) 强制 \(b+z\) 不在 Apéry，从而可把旧支持分数权升级为整份 PD 链权。若 \(z\) 的全部支持跨越 primitive 简单图的不同连通分量，则 \(C_z\) 为空，整列强制保留，且 \(z\) 在任意 canonical 截面中极大。

对每个 composite Apéry 和值 \(w\)，令 \(\kappa_w\) 为 PP 表示数加 PD 交换图分量数。全部表达的共享根图也恰有 \(\kappa_w\) 个分量，较小和值关系无法跨分量。整个纤维只扣一份基准，因此另可同时保留 \((\kappa_w-1)k_w\)。加入非 Apéry PP、左右取整及未强制 PD 的取整项后，得到增强容量 \(\mathcal C_{\rm nr}\)，并有

\[
W\ge(R-h)N_P+(R+2)N_D-h+\mathcal C_{\rm nr}+\mathcal T_{\rm tail},
\qquad\mathcal T_{\rm tail}\ge0.
\]

正文还给出该下界与真实余量之差的精确非负式 \(\mathcal G\)，没有重复计数同一允许对。设 \(h>0\)，令 \(B_0=\sum_w(\kappa_w-1)\)、\(t_z=|\operatorname{Supp}(z)|\)、\(U_z=\sum_{b\in C_z}\lambda(b)\)，以及

\[
J_{\rm neigh}=\frac1{N_P}\sum_{z\in Z}\frac{U_z}{t_z}
\le J_{\rm supp}.
\]

其中 \(N_P\) 不计 multiplicity 链。若 \(\mathcal P_{\rm bad}\) 为非 Apéry PP 总链权，则

\[
\boxed{R+\frac{B_0}{k}+\frac{\mathcal P_{\rm bad}}{N_P}
\ge J_{\rm neigh}\quad\Longrightarrow\quad W\ge(R+1)h.}
\]

丢去邻域和 PP 改进后，\(R+B_0/k\ge J_{\rm supp}\) 也足够。\(h=0\) 用原空列预算直接支付，不引入零分母。

真实五生成元族 \(\langle3t+1,3t+2,3t+3,3t+4,t(3t+1)-3\rangle\)、整数 \(t\ge5\)，全部非左森林仍少 \(t-4\)，一个非 Apéry PP 就补足并留下四；完整增强下界为 \(4t^2-3t+4\)，真实 \(W=(9t^2-7t+10)/2\)，差为 \(\mathcal G=(t^2-t+2)/2\)。最小成员的旧支持下界、增强下界、真实余量分别为 \(11/2,89,100\)。这个族已被旧支持界支付，用来校准遗漏容量；第二十二批的另一 [真实四生成元族](../work/cubic-relation-obstruction.md) 已否定增强下界普遍非负的候选。原恒等式见 [联合容量](../work/neighbor-root-capacity.md)、[独审](../work/review-neighbor-root-capacity.md)。

### PF 扩张的锐生成元损失

对正 PF gap \(x\)，令 \(t=\min\{j\ge2:jx\in S\}\)、\(T=\langle S,x\rangle\)。准确有

\[
T=S\ \dot\cup\ \{x,2x,\ldots,(t-1)x\}.
\]

旧 primitive 沿步长 \(x\) 分成链，每条至多 \(t\) 点。若链数为 \(C_x\)，则

\[
\boxed{e(T)=C_x+1-\mathbf1_{\{tx\in P(S)\}}
\ge\left\lceil\frac{e(S)}t\right\rceil.}
\]

失效旧生成元恰为 \(\{p\in P:p-x\in P\}\dot\cup(\{tx\}\cap P)\)。记其数为 \(\delta\)、\(s=c(S)-c(T)\)、\(n=|L(S)|\)，则

\[
\Delta W=(1-\delta)n+(e+1-\delta)(t-1)-(e-\delta)s.
\]

任意整数 \(t\ge2,k\ge1\) 的真实族 \(\langle2t,2tk+1\rangle\) 删去前 \(t-1\) 个正的 \((2tk+1)\) 倍数后，嵌入维数为 \(2t\)，补回 PF gap 后降为二，并保持 conductor 不变，达到该界。反向的固定 conductor 上升也有真实 special-gap 族，所以 \(W\) 的两个无条件补洞单调方向都失败。

若存在 genus 最小、或按 \((c,g)\) 字典序最小的 Wilf 反例，则每个 PF gap 必须同时满足

\[
(\delta-1)n+(e-\delta)s
\le(e+1-\delta)(t-1)-1.
\]

对上述最小反例（必非普通）补 Frobenius gap，\(\delta\in\{0,1\}\)；\(\delta=1\) 迫使 \(s=1,W(S)=-1,W(T)=0\)，\(\delta=0\) 则要求 \(n\ge e(s-1)\)。这些分支尚未排除。

合法正平移 \(U_a=\{0\}\cup(a+U^*)\)、\(U\ne\mathbb N\)，有 \(e(U_a)=e(U)+a\)、\(W(U_a)=W(U)+a(n(U)-1)\)。但 \(\langle m,m+1,\ldots,m+e-1\rangle\)、\(e\ge3,m\ge2e-2\)，已经是一族不可逆移且 \(e/m\) 任意小的真实半群。右 primitive 删除的精确费用与总降维次数 \(m-e\) 也未给出全局支付。证明、端点及失败族见 [变形预算](../work/deformation-budget.md)、[独审](../work/review-deformation-budget.md)。

## 第十九批结构结论

第十九批证明全部实际非环左父图无三角形的 Wilf 不等式，并给出任意多高纯轴的精确增量。另一条一般路线把实际 primitive 支持转换成左、右及非 Apéry 纤维的联合容量，改进了右 primitive 数的充分阈值。所有新增证明与复核均为纸面工作；一般 Wilf 猜想仍未解决。

### 无三角形实际父图

沿用实际左 Apéry 集 \(A=\operatorname{Ap}(S,m)\cap[1,c)\)。父图包含全部满足 \(u,v\in A\)、\(u+v\in A\) 的实际无序对，允许环与 composite 端点。新的结构定理是

\[
\boxed{G\text{ 的非环部分没有三角形}\quad\Longrightarrow\quad e|L|\ge c.}
\]

它不限制匹配数或平方环数。四类实际三角形证书分别排除 \(3a+b\)、\(2a+2b\)、三个不同 primitive 之和，以及 \(6a\) 的 Apéry 表达。因此混合表达至多三次，纯表达至多五次；左混合三次仍可以存在，不能沿用上一批的相交边禁则。

高维由三次平方前驱和纯尾增量支付。四生成元的负影子基准只可能是完整二元四项层与双叶七项层。前者有尾时直接支付；无尾的最后形状只能有十四个点，但一个明确差集强迫十五个不同模标签。后者两叶之和必须不属于 Apéry 集，从而两个单位基点各提供至少二的容量，支付三单位影子不足。该手工证明不依赖旧十八类计算分类，还给出整个 \(e\ge4\) 无三角形区域的较强结论 \(C(B)\ge J'(B)\)。\(e\le3\) 使用此前独立代数证明。

完整证明见 [无三角形汇总](../work/triangle-free-parent.md)、[次数与四生成元结构](../work/triangle-free-structure.md)，以及 [中央独立审查](../work/review-triangle-free-parent.md)。结构稿另保留中心、单叶与双叶尾链的窗口计数，作为不同机制的复核；它不是短几何主证明的必要步骤。

条件确实允许无界普通匹配数。对任意整数 \(r\ge1\)，取 \(m=4r+4\)、\(P=\{m+2i:1\le i\le2r\}\) 与 \(S=\langle m,P\rangle\cup[3m,\infty)\)，其非零左 Apéry 集恰为 \(P\cup\{3m-2\}\)，父边条件为 \(i+j=2r+1\)，得到 \(r\) 条互不相交的边。这个例族只说明图条件的范围，不主张它避开所有其他充分条件。

### 三次平方前驱与任意多纯尾

保持全部 \(d=e-1\) 个 primitive 坐标，令 \(B_0=B_{\le3}\)，三次层及其二次前驱分别有 \(t,s\) 点。若三次层没有三个不同坐标的项，记平方前驱坐标数为 \(\ell\)，混合支持边中两端都有平方前驱的有 \(k_0\) 条、恰一端有的有 \(k_1\) 条。则

\[
s=\ell+k_0+k_1,\qquad t\le\ell+2k_0+k_1,
\]

\[
C(B_0)-t\ge(e-3)(\ell+k_1)+(e-7)k_0+4\delta,
\qquad \delta=\ell+2k_0+k_1-t\ge0.
\]

\(e\ge7\) 直接非负；\(e=6\) 用 \(\ell\le5,k_0\le2\ell\)；\(e=5\) 的无三角形支持用 \(k_0\le\ell\)。缺失平方从未被补齐，额外二次点及不参与三次层的单位轴均保留。详见 [三次前驱计数](../work/triangle-free-cubic.md)。

若原 \(B\) 的所有次数至少四的点均为纯轴点，令高轴长度为 \(v_i\ge4\)，\(\ell_i\) 为全部二次混合邻居数，\(k_i\) 为三次 \(2e_i+e_j\) 邻居数。精确有

\[
C(B)-J'(B)=C(B_0)-t+\sum_i G_i,
\]

\[
G_i=(v_i-3)\left[\frac{(d-2)v_i}{2}+d-1-\ell_i-k_i\right]\ge0
\qquad(d\ge3).
\]

不同高轴的非零基点不交；混合二次、三次邻接造成的容量减少都已计入。四次、五次轴的增量分别至少为 \(d-3\)、\(3d-8\)，但一般式不限制尾长。详见 [多纯尾恒等式](../work/multi-tail-shadow.md) 与 [独立复核](../work/review-multi-tail-shadow.md)。

两者结合得到更宽的 canonical 定理：**全部四次以上点为纯轴、没有平方自由三次点时，\(e\ge6\) 满足 Wilf；\(e=5\) 再要求三次混合支持图无三角形。** 这个条件不要求实际父图无三角形，也不限制纯尾长度。组合式可以用于 \(B_0\)，而 \(W=K-H\) 及完整模标签始终只在原 \(B\) 上使用；截断不自动成为新半群。

### 全部实际支持的联合预算

令 \(Z\) 为非零左 Apéry composite 集，\(h=|Z|\)，\(P_L^*\) 为除 \(m\) 外的左 primitive，\(R_P\) 为右 primitive 数。对每个 \(z\in Z\)，取全部实际支持

\[
\operatorname{Supp}(z)=\{a\in P_L^*:z-a\in S\},\qquad
\theta_{b,z}=1-\frac1{|\operatorname{Supp}(z)\cup\{b\}|}.
\]

它合并全部实际表达中的 primitive 根，不能用一份 canonical 表达的支持代替。定义

\[
\mathcal B_{\rm supp}
=\sum_{z\in Z}\sum_{b\in P_L^*}\theta_{b,z}
\left\lceil\frac{2c-b-z}{m}\right\rceil.
\]

对 Apéry 和 \(b+z\)，其交换分量至少包含 \(\operatorname{Supp}(z)\cup\{b\}\) 对应的不同 PD 顶点；各顶点的 \(\theta\) 总和不超过分量森林秩。左纤维由额外父对和取整容量支付，右纤维保留至少除一对之外的容量，非 Apéry 纤维则全部保留，即使它没有交换边。因此

\[
E_{\rm par}+H_{\rm round}+\Omega\ge\mathcal B_{\rm supp},
\]

\[
W\ge(R_P-h)N_P+(R_P+2)N_D-h+\mathcal B_{\rm supp}.
\]

这里 \(N_P\) 为除 \(m\) 外的左 primitive 总链权，\(N_D\) 为左 Apéry composite 总链权。进一步得到支持倒数充分条件

\[
\boxed{R_P\ge J_{\rm supp}:=\sum_{z\in Z}\frac1{|\operatorname{Supp}(z)|}
\quad\Longrightarrow\quad W\ge(R_P+1)h\ge0.}
\]

因为 \(J_{\rm supp}\le h\)，该条件包含旧 \(R_P\ge h\)。固定半群 \(\langle16,33,36\rangle\cup[110,\infty)\) 有 \(R_P=6<h=7\)，而 \(J_{\rm supp}=11/2\)，明确区分两个阈值。完整一般证明、边界及固定例见 [联合支持容量](../work/mixed-exchange-capacity.md) 和 [独立审稿](../work/review-mixed-exchange-capacity.md)。

### 非左森林与支持下界的限界

对任意 \(t\ge4\)，设

\[
m=2t+1,\qquad a=m+1,\qquad b=m+2,\qquad d=tm-2,
\qquad S_t=\langle m,a,b,d\rangle.
\]

该族确有四个左 primitive，\(R_P=0,c=tm,n=t^2+1\)，真实余量为 \(W=2t^2-t+4>0\)。保留全部左父项后的缺额为 \(\Delta=(t^2+3t-6)/2\)，而全部右与非 Apéry 交换森林总秩恰为一、最大权恰为 \(t\)。于是

\[
\Delta-t=\frac{(t+3)(t-2)}2>0.
\]

大量未用对位于非 Apéry 单点纤维，森林秩无法替代这些完整保留权。这个例族没有反驳原本同时保留非 Apéry 整池的森林不等式。

新的联合支持和恰为 \(\mathcal B_{\rm supp}=17(t-2)(t-1)/6\)，给出 \(W\ge(t-2)(5t-29)/6\)，在 \(t\ge6\) 时有效。但 \(t=4,5\) 时，完整支持下界分别为 \(-3,-2\)，真实 \(W\) 分别为 \(32,49\)。因此“该支持下界普遍非负”已经被否定，不能继续列为待证结论；仍需补回未计的左、右或非 Apéry 容量。这些负值不是 Wilf 反例。

## 第十八批结构结论

第十八批证明全部实际非环左父边两两相交的 Wilf 不等式，去掉了此前低左元素数、分数匹配小于二及平方环数量的限制。它同时推出全部 \(n\le3q\)，并为已有的全部 \(e\ge m/3\) 定理提供另一条证明。canonical 最大次数至多三且三次层至多使用三个坐标的形状，也在全部嵌入维数下闭合。本批以纸面证明、不同机制的交叉核对与独立全文审查为依据，没有运行新的数学程序；一般 Wilf 猜想仍未解决。

### 相交左父边的全参数定理

设 \(A=\operatorname{Ap}(S,m)\cap[1,c)\)，以全部实际 \(A\) 元素为顶点，只要 \(u+v\in A\) 就加入父边 \(\{u,v\}\)。允许环与 composite 端点，每个实际对只计一次。记 \(\nu_0(G)\) 为删去环后的普通匹配最大边数，\(\nu_f(G)\) 为环计双度的分数匹配数。新的结构结论为

\[
\boxed{\nu_0(G)\le1\quad\Longrightarrow\quad e|L|\ge c.}
\]

非环边两两相交的图只能是星或三角形。这个条件排除每一份混合左三次表达与纯左五次表达；它不限制环的数量，也不允许用一份选定分解图替换全部实际父图。

星形由共同 canonical 截面的三次影子、四次或五次纯尾链及一个明确的四生成元窗口分支支付。三角形不能与纯左三次共存，其右三次层只能使用核心三坐标，或来自外轴的纯立方；全部外部平方也一并支付。完整汇总见 [相交左父边定理](../work/parent-matching-theorem.md)，两个分支见 [星形证明](../work/small-matching-budget.md)、[三角形证明](../work/triangle-parent-budget.md)，共同接口与最终覆盖见 [中央独立审查](../work/review-small-matching-interface.md)。

### 三次影子与高次纯尾链

在全部 \(d=e-1\) 个非 multiplicity primitive 坐标上，取一份向下闭且按实际 Apéry 值单射的 canonical 截面 \(B\)。若最大次数至多三，令 \(F\) 为三次层，\(t=|F|\)，\(s=|\partial F|\) 为其二次前驱数。每个前驱的高度为一，全部潜在方向权和为 \(d+2\)，三次后继按父方向合计使用 \(3t\)。所以

\[
C(B)\ge(d+2)s-3t=(e+1)s-3t,
\qquad W=K-H\ge(e+1)s-4t.
\]

这里使用既有的 \(K\ge C(B)\) 和 \(H\le t\)。\(d\) 包含全部右 primitive 坐标，不能换成三次层的活跃方向数，也不需要补齐或修改二次层。

星形三次单项式是 \(a^3,a^2b_i,ab_i^2,b_i^3\) 及外轴纯立方的任意子集。共享的中心平方只计一次，逐叶去重给出 \(3s\ge2t\)，非空三次层还满足 \(3s-2t\ge1\)。因此 \(e\ge5\) 的三次星形立即通过；\(e\le4\) 的三次端点使用此前独立完成的形状定理。

存在更高次数时，只可能有同一轴 \(a\) 的四次或五次纯尾链。它在二次影子之外补充 \(a^2,a^3,a^4\) 的高度和缺失后继容量，支付更高次的 \(J'\)。四生成元仅剩完整七项三次星与四次纯尾链的配置：全部右窗口强制 \(q\in\{4,5\}\)，canonical 集大小至多十八；两种情形分别有 \(n\ge18\)、\(n\ge23\)，足以直接支付 \(c\)。若尾链达到五次，同一完整七项配置反而迫使左 \(4a\) 与右窗口矛盾，不能存在。全参数证明及局部预算边界见 [星形正文](../work/small-matching-budget.md) 和 [独立审稿](../work/review-small-matching-budget.md)。

### 三次层至多三个方向

本节保持 canonical 最大次数至多三的前提。对任意三次层，若活跃方向数为 \(r\)，则加权前驱计数给出 \(3t\le(r+2)s\)。因此 \(r\le3,e\ge6\) 时，前述几何预算已经足够。

在 \(e=5\) 时，三坐标的非完整三次层仍满足 \(2t\le3s\)。唯一例外候选是完整十项三次层，它强制 \(\Delta_3^3\subseteq B\)。取 \(E=\Delta_2^3,D=\Delta_1^3\)，则 \(E+D\subseteq B\) 使线性标签在差集上也单射，但

\[
|E-D|=10+3\cdot6=28,
\qquad |B|\le20+5=25,
\]

矛盾。结合此前 \(e\le4\) 的端点，得到

\[
\boxed{\max\deg B\le3,
\quad\text{三次层至多使用三个坐标}
\quad\Longrightarrow\quad W\ge0.}
\]

允许三角形外的平方时，canonical 三次层再添若干互异外轴纯立方。非完整核心仍满足影子比例；完整核心在 \(e\ge6\) 由几何预算支付，在 \(e=5\) 时整个 \(B\) 仍至多二十六点，继续被二十八点差集排除。因此三角形推论也无需限制分数匹配数。全部范围、实际碰撞与共同截面的处理见 [三方向正文](../work/triangle-parent-budget.md) 及 [中央独审](../work/review-small-matching-interface.md)。

### 低左元素数与独立 PP 证明

对任意非空实际左 Apéry 集，最大实际左值 \(x_*\) 为父图孤立点。令 \(N=n-q\)，既有分数匹配证书给出

\[
N\ge q\nu_f(G)+\lambda_{x_*},\qquad
e(1+\nu_f(G))\ge m\Longrightarrow W>0.
\]

由 \(n\le3q\) 得 \(\nu_f<2\)，继而 \(\nu_0\le1\)，所以

\[
\boxed{n\le3q\quad\Longrightarrow\quad W\ge0.}
\]

当 \(e\ge m/3\) 时，\(\nu_f<2\) 使用结构定理，\(\nu_f\ge2\) 使用匹配证书，同样得到 Wilf。空左 Apéry、普通半群与 \(\mathbb N\) 均另有直接边界证明。

本批还保留两份不同机制的证明。第一份从旧低密度分类直接补齐 \(N=2q\) 的完整二次核边界，核心外链权强迫 \(p\le4\)；最后的 \(m=13,e=4\) 配置既能由 conductor 余数支付，也被完整剩余类的一次、二次矩排除，见 [低左元素数正文](../work/low-left-boundary.md) 与 [独审](../work/review-low-left-boundary.md)。第二份用实际 PP 保留池、右候选的取整界和加强核，证明 \(\nu_f<2\) 且有纯左三次时任意多混合叶均可支付，见 [全叶数 PP 预算](../work/cubic-star-budget.md) 与 [独审](../work/review-cubic-star-budget.md)。后者有明确的分数匹配前提，不被冒称为任意平方环的独立 PP 证明。

这些结论尚未解决一般图。一个可能的反例现在必须同时具有两条不交非环实际左父边，并满足

\[
m>e(1+\nu_f(G)),\qquad e<m/3,\qquad n>3q.
\]

已有的 \(R_P\ge h\)、无混合左二项和及其他充分区域也继续有效。必要条件不能当作反例构造的充分条件。

## 第十七批结构结论

第十七批证明全部 \(e\ge m/3\) 的 Wilf 不等式，并把单轴左链扩展为允许共享顶端的任意多纯幂链。运输路线完成精确方形内部集的整个 \(m<5d\) 区域，以及两坐标支撑的末端目标 \(L_0\le4\)。另两路给出固定循环标签的精确最坏值公式和默认初始通量的严格次序边界。六路定稿均经独立全文复核，一般 Wilf 猜想仍未解决；这些结论不主张文献新颖性。

### 全部三分之一密度与实际父图

令 \(q=\lceil c/m\rceil\)、\(\rho=qm-c\)，以全部非零左 Apéry 元素为实际顶点，令 \(\lambda_x=\lceil(c-x)/m\rceil\)、\(N=|L|-q\)。只要 \(u+v\) 仍在左 Apéry 集中，就加入父边，允许环与 composite 端点。其分数匹配 \(\nu_f\) 对每个顶点使用至多一单位容量，环权计两次。顶点集非空时，令 \(x_*\) 为最大实际左值；它是孤立点，因而

\[
N\ge q\nu_f+\lambda_{x_*},\qquad
e(1+\nu_f)\ge m\ \Longrightarrow\ W\ge e\lambda_{x_*}+\rho>0.
\]

当 \(e\ge m/3\) 时，\(|L|\ge3q\) 已直接支付 Wilf。其余区域 \(N<2q\) 迫使 \(\nu_f<2\)，全部非环父边只能成星或三角形。每一份左 primitive 表达都没有混合三次子表达，纯幂至多四次；若存在左纯三次根，则根唯一、混合叶至多两个，外部平方与四次值进一步限制结构。

以全部非 multiplicity 左 primitive 无序对为同一个容量池，按实际左值保留互异父对，右侧优先选择任何存在的二项表示。记 \(p\) 为包括 \(m\) 的左 primitive 数、\(R=e-p\)、\(h\) 为不同左 composite 数。这个预算逐一支付三角形、至少两叶的星、全部三次根分支，以及单边星的外部平方与完整二次核。最后三或四个额外右三次值强迫 \(N\ge2q-1\)；等号型进一步给出 \(p=3,q\ge4,R\ge1\)，余量至少为 \(q-4\)。空左 Apéry、\(h\le2\)、\(e\le3\) 及没有混合左二项和的边界都有独立证明依赖。因此

\[
\boxed{e\ge m/3\quad\Longrightarrow\quad e|L|\ge c.}
\]

不同分解的碰撞没有按重数计点，最后的数值上界也不要求某个中间三次和本身为 Apéry 元素。完整证明见 [low-density-structure.md](../work/low-density-structure.md)，全文重建与分支交审见 [独立审稿](../work/review-low-density-structure.md)。一般 \(e<m/3\) 不必满足上述低密度分类，仍未由此处理。

### 多轴纯幂链与未用和值容量

若每两个不同非 multiplicity primitive 的和均不属于左 Apéry 集，则每份左分解只能使用一个 primitive 方向；整个 Apéry 集中任何至少三项的混合表达也被排除。不同纯幂链可以共享实际值，但共享值只能是双方的最后一个左点。把每个共享顶任归一个轴，其他参与轴只删去最后一点，便得到互不相交的完整链初段。

产生无二项表示右值的轴，其左末点不会共享或被删去，因此每轴仍只有至多一个右需求 \(\varepsilon_a\)。保留各非空链的平方父对后，在 \(e\ge4\) 下有

\[
W\ge\sum_a\left(4N_{D,a}+2\lambda_a-q(h_a+\varepsilon_a)\right)\ge0.
\]

每条链使用同一个全局 conductor 和 \(q\)，共享顶的链权只计一次；\(e\le3\) 已有独立端点证明。这给出不限制密度、轴数和链长的 Wilf 充分区域，见 [additive-capacity.md](../work/additive-capacity.md) 与 [独立审稿](../work/review-additive-capacity.md)。

对一般左结构，同稿把 PP、PD 允许对按实际和值 \(w\) 分组。令 \(T_w\) 为纤维总链权，\(M_w\) 为最大单对权，则全部左父对之外的最小未用容量准确为

\[
\Omega=\sum_{w\notin\operatorname{Ap}(S,m)}T_w
       +\sum_{w\text{ 为右 Apéry 分解值}}(T_w-M_w).
\]

同和值的 PD 交换森林还能给出不重计的下界。一般 \(\Omega\) 或森林容量是否足以支付全部需求尚未证明；混合左二项和存在时，不能沿用纯轴定理的强制未用结论。

### 精确方形内部集的全部稠密层

对包含所有单位向量、具有循环双射标签的有限下闭集，假设其精确内部集为 \(I=\{0,x,y,x+y\}\)，其中 \(x,y\) 是不同单位向量。前批已处理 \(m\le5d-3\)，本批完成最后 \(m=5d-2,5d-1\) 两层，因此

\[
\boxed{I=\{0,x,y,x+y\},\quad m<5d
\quad\Longrightarrow\quad\Delta\le L_0}
\]

对全部目标、全部坐标次序成立。核心平方使用两层原槽与互异的非二次根标签；只有一个核心槽时，整个形状被强制为完整轴分支或一次扩张，短核心另构造第三个未占用根位。每个外轴的单位点、混合二次点与平方点共用明确的两层容量，紧形状则给出整形状的替代分配。根池只有一个，分支之间不叠加两套证书。

见 [dense-completion.md](../work/dense-completion.md) 与 [独立审稿](../work/review-dense-completion.md)。真实 multiplicity Apéry 应用由 \(W=K-H,K\ge C(B)\ge F\) 得出 Wilf；其他内部形状没有被并入该定理。

### 两层图亏损的末端目标预算

在 \(d\ge3\) 的两坐标支撑形状中，原证书已有 \(\Delta\le\rho_*+\delta_1+\delta_2\)，其中 \(\rho_*\) 计新旧根，\(\delta_h\) 是源高度一、二的匹配亏损。本批通过补量标签与旧根方向的约束，证明

\[
\boxed{L_0=m-1-r\le4
\quad\Longrightarrow\quad\rho_*+\delta_1+\delta_2\le L_0.}
\]

四个高标签只允许 \(01,02,03\) 或 \(12\) 型；同下标和的两型不能共存。全部类型子集由空闲根支付，唯一的同轴例外则强迫其中一个源高度至少三，已经由旧高层槽支付。小模数另由森林条件覆盖，不要求原单位通道 Hall 条件或负纤维池。

见 [graph-defect-budget.md](../work/graph-defect-budget.md)、[独立审稿](../work/review-graph-defect-budget.md)。只有真实最大目标满足 \(r\ge m-5\) 时，才直接给出该真实 Apéry 形状的 Wilf 推论。一般 \(L_0\ge5\) 的共同预算仍未知；恒等式将指定预算的失败精确写成 \(H\) 超过指定已付款，所以 \(H\le0\) 例不能作为失败证书。

### 循环纤维的两个精确最大值

固定合法的 \(u,m\)，保留全部平方自由零、一次与二次点。对每个非低次标签，从其非空三次纤维独立选一个代表，恰得到这一类的全部完整循环形状。同标签候选的支持两两不交；换代表保持缺失重数和未用支持不变，却可以同时保留任一固定面集的全部相对唯一正候选。

若一个标签纤维至少有两个三次候选触及所选面集，其净超载贡献非正。其余部分给出最坏超载的精确逐纤维最大值；直接的最坏 \(H-C\) 则另由可行二点影子的逐纤维 \(\Gamma\) 最大值减去联合面与轴成本表示。这两个目标不能互相替代。

对一个轴的全部三次候选同为 A 型或同为 B 型时，最小单轴缺失数准确为与低次标签碰撞的候选数 \(L_j\)，并有

\[
L_j=|P_j\cap(P_j+u_j)|+\varepsilon_j,
\qquad0\le\varepsilon_j\le d,
\]

其中 \(P_j\) 是其余轴的普通二元和集合。它把当前证书要求的新信息定位为具体平移重叠，不能由全局缺点总数直接替代。见 [cyclic-overload.md](../work/cyclic-overload.md)、[独立审稿](../work/review-cyclic-overload.md)。本批没有给出违反超载证书的合法标签实例；任意代表交换也未保证真实 canonical 权重实现。

### 默认初始通量的严格次序边界

对完整生成元升序的无限 canonical 截面，低点散度给出

\[
A_H(c)=e|L|-K,\qquad
\mu_H=A_H(c)+c-2g=W(H)+2|L|-K,
\]

其中 \(K\) 只计完整等权规则排除的后继。真实族

\[
H_m=\langle m,m+1,2m+3,\ldots,3m-1\rangle,
\qquad m\ge5,
\]

满足 \(c=2m,|L|=3,K=W=m-3,A_H(c)=c,\mu_H=6\)。所以不存在一般正比例余量 \(\mu_H\ge\varepsilon c\)，且 \(K\le2|L|\) 本身失败。最大 primitive \(q\ge c\) 时，完整窗口又给出

\[
A_H(c)=U_q^{\rm asc}+E_H,\qquad E_H\ge1,
\qquad\mu_H=(U_q^{\rm asc}-g)+|L|+E_H.
\]

在同一真实高维三进制族上，一套合法辅助次序的 \(\mu\) 对全部 \(d\ge11\) 为负，真实默认升序的 \(\mu\) 却为正，证明一般论证必须保留次序要求。后缀子幺半群的成员关系另给出有限充分证书；它在上述 \(H_m\) 的 \(m\ge7\) 已不是必要条件。

见 [initial-flux.md](../work/initial-flux.md)、[独立审稿](../work/review-initial-flux.md)。独审另证明互补缺口的精确 Apéry 分组和全部重数三半群的默认 \(\mu_H\ge0\)，并给出一个具体端点和注入的三对一碰撞。一般默认初始量仍未判定；即使它非负，也不单独等价于一般 Wilf。

## 第十六批结构结论

第十六批从逐个分类左分解值转向可处理任意数量的加法容量，证明单一 primitive 倍数链与全部左父对的充分条件，并导出 \(e\ge m/2\) 的全 conductor 结论。运输把高次源点统一支付，将部分剩余问题压缩到低次源点或两个源高度；循环与默认升序路线分别得到正三次误差的目标结构、稳定尾部通量的非负周期式。这些是有完整证明的部分进展，一般 Wilf 猜想仍未解决。

### 任意长的单一 primitive 倍数链

令 \(P\) 为最小生成元集，\(Z=(\operatorname{Ap}(S,m)\cap[1,c))\setminus P\)、\(h=|Z|\)。若存在非 multiplicity primitive \(a\) 使

\[
\boxed{Z\subseteq\{2a,3a,4a,\ldots\},}
\]

则 \(W=e|L|-c\ge0\)，不限制 conductor、\(h\) 或其他左 primitive 的数量。非空时，Apéry 因子闭性强制 \(Z=\{2a,\ldots,(h+1)a\}\)；任何右 Apéry 的至少三项 primitive 表示都只能对应实际值 \((h+2)a\)。该值若另有二项表示，优先计入无序 primitive 对，只有没有二项表示时才计额外需求 \(\varepsilon=1\)。

在 \(c>m\) 时，记 \(p\) 为包含 \(m\) 的左 primitive 数、\(R_P\) 为右窗口 primitive 数、\(q=\lceil c/m\rceil\)。非零左 Apéry 基点的链长为 \(\lambda(x)=\lceil(c-x)/m\rceil\)，primitive 与分解基点的链长总和分别为 \(N_P,N_D\)，\(N=N_P+N_D=|L|-q\)。从右窗口无序对容量中保留 \(\{a,a\}\)，得到

\[
\boxed{W\ge R_PN+pN_D+2\lambda(a)-q(h+\varepsilon).}
\]

当 \(h\ge2,e\ge4\) 时，前两项至少为 \(eN_D\ge4N_D\)。写 \(a=Km+r\)、\(K\ge1,\ 0<r<m\)。若 \(\varepsilon=1\)，整条链给出 \(W\ge h(h+1)(K-1)\ge0\)；若 \(\varepsilon=0\)，令 \(u=\lambda((h+1)a)\ge1\)，则 \(W\ge(3h+2)u+h(h-1)(K-1)>0\)。其余端点使用已有 \(h\le1\)、\(e\le3\) 的独立证明；普通半群与 \(\mathbb N\) 单独处理。

显式族取 \(m=h+6\)、\(c=(h+2)m\)，

\[
S_h=\langle m,m+1,c-3,c+m-1\rangle\qquad(h\ge1).
\]

完整 Apéry 证明给出 \(e=4,p=3,R_P=1\)、上述恰有 \(h\) 个左分解值，以及 \(W=h^2+2h+4\)。因此该定理确实允许 \(R_P<h\) 和无界链长。全部推导与独立审核见 [additive-shadow-budget.md](../work/additive-shadow-budget.md)、[review-additive-shadow-budget.md](../work/review-additive-shadow-budget.md)。条件限制的是实际和值，不能用一份选定分解替代；普通 Wilf 余量通过也不等于附加 PF 树误差已支付。

### 全部左父对与密度桥梁

本节仍设 \(c>m\)，沿用上述 \(p,h,R_P,N_P,N_D,q\)，但不要求倍数链。允许对包含非零左 Apéry primitive 的无序对，以及一个此类 primitive 与一个左 Apéry 分解值的对。将每个左分解值 \(z\) 的全部合法父对都保留，记其总链权为 \(Q_L\)、父对数为 \(r_z\ge1\)。这些对与任何右值选择不交。

记 \(U\) 为全部未用对权、\(V\) 为所选右对超过 \(q\) 的总超额、\(b\le\rho=qm-c\) 为少一异常数，并定义

\[
E_{\rm par}=\sum_{z\in Z}(r_z-1)(q+\lambda(z)-1),
\qquad
H_{\rm round}=\sum_{u+v=z\in Z}
\bigl(\lambda(u)+\lambda(v)-q-\lambda(z)+1\bigr),
\]

其中第二个求和遍历全部允许左父对。括号中的取整补偿属于 \(\{0,1,2\}\)，故这两项非负。精确余量成为

\[
\boxed{
\begin{aligned}
W={}&(R_P-h)N_P+(R_P+2)N_D-h+E_{\rm par}+H_{\rm round}\\
&+(U-Q_L)+V+(\rho-b).
\end{aligned}}
\]

最后三项也非负。由 \(N_D\ge h\) 得到

\[
\boxed{R_P\ge h\quad\Longrightarrow\quad W\ge(R_P+1)h\ge0,}
\]

其前提在本节范围内等价于 \(e\ge|\operatorname{Ap}(S,m)\cap L|\)。更一般的充分条件为 \(R_PN+2N_D\ge h(N_P+1)\)，多重父对和取整补偿还可进一步补足缺额。

另有独立的实际加法限制

\[
\boxed{h\ge2\quad\Longrightarrow\quad |L|\ge2q+1.}
\]

若 \(N\le q\)，任何左分解值都不能有不相等的正端点，否则三个不同基点的链长已经超过 \(q\)。它只能是 primitive 的平方；两个不同平方连同两个根又迫使 \(N>q\)，矛盾。结合已有 \(h\le1\) 定理，推出

\[
\boxed{e\ge m/2\quad\Longrightarrow\quad e|L|\ge c.}
\]

当 \(h\ge2\) 时还有 \(W\ge(2e-m)q+e+\rho>0\)。全部左父对自身仍非一般证明：旧例 \(\langle7,8,13,19\rangle\) 的父对粗下界仍为 \(-6\)，其余未用权才补回实际 \(W=26\)。见 [left-parent-budget.md](../work/left-parent-budget.md)、[review-left-parent-budget.md](../work/review-left-parent-budget.md)。

### 方形内部集的任意新增点

设 \(B\subseteq\mathbb N^d\) 有限下闭、含全部单位向量，其线性标签双射到 \(\mathbb Z/m\mathbb Z\)、\(m=|B|\)。取两个不同坐标的单位向量 \(x,y\)，要求完全内部集恰为 \(I=\{0,x,y,x+y\}\)，令 \(B_0=I+\{0,e_1,\ldots,e_d\}\)、\(k=|B\setminus B_0|=m-4d\)。新增点可具有任意次数。

对任意次数至少三的真实源点 \(q\)，不重叠的新增盒面计数给出

\[
b_B(q)-s_B(q)\ge d-k-1\quad(k<d),
\]

其中 \(s_B(q)\) 是现存后继方向数。这使全部高次源点可以同时在自身第一层支付。低次源点则通过 \(2x\to x+z\)、\(2y\to y+z\) 的支付基点转移，以及外轴单位点的第一、第二层分离，共用一次二次根池。核心源点有一对按坐标次序互斥的正原子；容量不足时，整个新增集被强制为核心轴分支及至多一个新增点，可另用纯轴源根和至多一个混合根完整支付。另一种临界混合结构只差一个槽，将指定原子移到 \(2z\) 基点即可补足。

已经独立证明的范围为

\[
\boxed{4d\le m\le5d-3\quad\Longrightarrow\quad\Delta\le L_0}
\]

对全部目标和次序成立。真实 multiplicity Apéry 应用再由 \(W=K-H\)、\(K\ge C\ge F\ge H\) 得 Wilf。范围包含精确方形内部集这一前提，不能只将基数条件改写成所有 \(e,m\) 的结论。方形分支的 \(m<5d\) 范围仍有 \(m=5d-2,5d-1\) 两层的一般形状未解决；轴分支的一次扩张还单独覆盖其中部分形状。见 [dense-extension.md](../work/dense-extension.md)、[review-dense-extension.md](../work/review-dense-extension.md)。

### 两个源高度的匹配亏损

另设 \(d\ge3\)，循环线性下闭横截面 \(B\) 含全部单位向量，且每点至多支撑两个坐标；本节不要求方形内部集或 \(m<5d\)。纯轴跨色正原子写成 \(ae_j\to Le_i+ae_j\)、\(i\prec j\)。其顶点标签大于 \(r\) 时，该标签可补入旧根类：顶点在较早方向已经纤维极大，不能同时是旧混合根源，所以全部新旧根仍共同互异。记总根数为 \(\rho_*\le L_0\)。

剩余这类原子的顶点标签至多为 \(r\)。若 \(a\ge3\)，在混合基点 \(e_i+e_j\) 使用第 \(a-1\) 层，即可支付全部高源层；它们与原有混合源的第一层分离。只剩 \(a=1,2\)，每条支撑边每层至多一个原子。令 \(E_h\) 为高度 \(h\) 的活跃边，\(b_v=d-1-\deg_G(v)+2\mathbf1_{\{2e_v\notin B\}}\)，并记

\[
\delta_h=\max_{U\subseteq V(G)}
\left(|E_h(U)|-\sum_{v\in U}b_v\right),\qquad h=1,2.
\]

这正是活跃边到端点单位通道的匹配未付数。两层可以使用同一通道的不同层，故

\[
\boxed{\Delta\le\rho_*+\delta_1+\delta_2.}
\]

因此 \(\rho_*+\delta_1+\delta_2\le L_0+N_\Psi\) 足以保证完整运输；更粗的无条件界为 \(\Delta\le L_0+2|E(G)|\)。这不是整个运输亏损的精确公式，也没有证明上述充分条件普遍成立。

真实形状 \(\langle13,14,16,22\rangle\) 在非实际目标 \(r=1\) 上，完整支撑图的旧 Hall 条件失败，但新证书给出 \(\rho_*=4,\delta_1=\delta_2=0\)。独立账本为 \(P=5,N_\Psi=2,H=-8\)，实际最大目标则为 \(8\)；该例不作为正 \(H\) 障碍已闭合的证据。见 [graph-layer-transport.md](../work/graph-layer-transport.md)、[review-graph-layer-transport.md](../work/review-graph-layer-transport.md)。

### 正三次误差的目标切分

本节仍限制为保留全部平方自由次数至多二的点，再保留部分平方自由三次点的同阶循环横截面，\(d\ge2\)。固定规范目标 \(r\)，将规范轴标签分为 \(u_i\le r\) 与 \(u_i>r\) 两组。正的三次剩余误差 \(\delta=1\) 只能全部位于同一组；低标签型强迫三个二次面进位都为负，高标签型则强迫三个二次面均为上零进位。

对二次面 \(a\)，令 \(c_a\) 为全部保留三次点的共度，\(q_a^+\) 为其中 \(\delta=1\) 的共度，\(\nu_a\) 为该二次面进位为负的指示，\(v\) 为参与三次点的轴数。记

\[
\beta_a=(d+2-c_a)\mathbf1_{\{c_a>0\}}+\nu_a.
\]

正需求按三个面分配，负二次进位与同面几何容量合并，得到

\[
\boxed{C-H\ge2d+2v+\sum_a\left(\beta_a-\frac{q_a^+}{3}\right).}
\]

所以每个面满足 \(q_a^+\le3\beta_a\) 时，实际 Apéry 应用有 \(W\ge2d+2v>0\)。允许少数面超载时，\(\frac13\sum_a[q_a^+-3\beta_a]_+\le2d+2v\) 仍足够证明 Wilf。这里 \(q_a^+\) 只计保留点，不计缺失点。

若实际目标下低标签轴数 \(\ell\le17\)、高标签轴数 \(h\le14\)，则上述逐面准则自动满足。它允许检查一些十六至三十一轴的目标切分，不能推出一般 \(d\le31\)，也不能改换实际目标使条件成立。目前没有给出该区相对旧准则严格非冗余的真实实例。

缺失标签纤维另满足 \((R_g+1)g=\sum_i u_i-\sum_{i\in V_g}u_i\)，其中 \(R_g\) 为缺失三次点重数，\(V_g\) 是这些不交支持及唯一保留代表未使用的轴。这个同余与保留代表次数一起改进最高两个重数层的能量界，但在其余正重数层，当前逐纤维基数估计退回旧界；尚未得到全部几何支付。见 [cyclic-shadow-stability.md](../work/cyclic-shadow-stability.md)、[review-cyclic-shadow-stability.md](../work/review-cyclic-shadow-stability.md)。

### 默认升序的稳定尾部与累计补偿

设数值半群 \(H\) 的全部 primitive 升序为 \(h_1<\cdots<h_s=q\)，用全部这些坐标的升序 lex 最小分解记作 \(x(n)\)。定义完整窗口通量

\[
A_H(z)=\sum_i\sum_{v=0}^{h_i-1}x_i(z+v)\qquad(z\ge c(H)).
\]

令 \(g_i=\gcd(h_i,\ldots,q)\)、\(r_i=g_{i+1}/g_i\)、\(C_*=\sum_{i<s}(r_i-1)h_i-q+1\)。当 \(z\ge C_*\) 时，最前面的默认坐标恰落入 \(0\le x_i<r_i\) 的稳定矩形，且

\[
\boxed{A_H(z)=z+\kappa_H(z),\qquad0\le\kappa_H(z)\le q-1.}
\]

\(\kappa_H\) 为整数周期函数，\(q\) 是其一个周期，平均值为 \((q-1)/2\)。证明把各坐标在 gcd 同余链上的波动完整求和，常数项恰好抵消；独立审查另给出非负 floor 势函数分解。它不声称低于 \(C_*\) 的默认截面已经稳定。

写 \(c_H=c(H),g_H=g(H)\)。对

\[
b\ge\max\{c_H+q,C_*-c_H\},\qquad
S_b=\langle2h_1,\ldots,2h_s,2b+1\rangle,
\]

所有列出的生成元都是真实 primitive，\(2b+1\) 最大。两个真实收费窗口给出

\[
\boxed{
U_{\rm asc}(S_b)-g(S_b)
=\mu_H+\kappa_H(c_H+b),\qquad
\mu_H=A_H(c_H)+c_H-2g_H.
}
\]

因此 \(\mu_H\ge0\) 统一支付整个允许参数族的默认候选；非平凡对称 \(H\) 自动有 \(\mu_H\ge1\)，\(H=\mathbb N\) 给出等号。若最后两个 primitive 互素，\(\kappa_H\) 在一个周期取遍 \(0,\ldots,q-1\)，所以“所有允许参数均通过”恰等价于 \(\mu_H\ge0\)。一般初始通量条件仍未证明，也没有找到 \(\mu_H<0\) 的例子。

新真实例 \(\langle7,8,11,13\rangle\) 的完整混合重置 \(2\cdot7+8\to2\cdot11\) 同时作用于 \(22,30\)，收费由 \(14\) 降至 \(13\)，genus 为 \(10\)。它含真正负的内部坐标，继续否定单次不减性。周期公式控制的是跨列抵消后的净变化，没有把它改称丢弃全部正贡献后的粗损失预算。见 [ascending-renewal.md](../work/ascending-renewal.md)、[review-ascending-renewal.md](../work/review-ascending-renewal.md)。

## 第十五批结构结论

第十五批将直接加法定理推进到至多两个左 Apéry 分解元素，并给出任意数量下的精确误差恒等式。运输路线关闭三维共同轴的任意次序问题，推广到具有单位边界通道匹配的二维面支撑图；方形内部集的部分新增边界也得到完整支付。循环路线给出缺三次点的定量稳定界。一般 Wilf 猜想仍未解决。

### 至多两个左 Apéry 分解元素

令 \(P\) 为最小生成元集，\(n=|S\cap[0,c)|\)。现已证明

\[
\boxed{\left|\bigl(\operatorname{Ap}(S,m)\cap[1,c)\bigr)\setminus P\right|\le2
\quad\Longrightarrow\quad en\ge c.}
\]

证明不限制 conductor 层数。两个左分解元素的任意 primitive 表达至多三项，右 Apéry 元素至多四项。若左侧出现三项表达，则两个左值强制为 \(2a,3a\)，右侧超过二项的表达只可能对应 \(4a\)。否则右侧高次实际值至多为两个纯立方，或 \(2a+b\) 及可能共存的 \(3a\)。混合情形还强迫两个左值的 primitive 对表示唯一。

右侧元素若同时有二项表达，优先进入无序对预算；不能仅凭它有三项、四项表达就重复收费。为左和值保留不同 primitive 对后，链长预算支付全部额外项。令 \(p\) 为左 primitive 数、\(R_P\) 为右 primitive 数、\(q=\lceil c/m\rceil\)，关键分支的粗下界分别为 \(R_P(n-q)+2p-8\) 和 \(R_P(n-q)+3(p-2)K-6\)，后者的 \(K=\lfloor a/m\rfloor\ge1\)。\(p\ge4\) 时直接非负；\(p=3,R_P\ge1\) 时使用保留下来的右 primitive 容量。\(p\le2\) 或 \(e\le3\) 的端点沿用独立的既有证明。

在 \(c>m\) 下，对任意左分解元素数量 \(h\)，令 \(N_P,N_D\) 分别为非零左 Apéry primitive、分解元素的链长总和，\(N=N_P+N_D=n-q\)，\(q=\lceil c/m\rceil\)、\(\rho=qm-c\)。从允许的“非零左 Apéry primitive 加非零左 Apéry 元素”对中，为每个右 Apéry 分解值选一对；两个 primitive 组成的对按无序计数，得到精确式

\[
\boxed{W=R_PN+N_D-h(N_P+q)+U+V+(\rho-b).}
\]

这里 \(U\) 是未用对权，\(V\) 是所选对链权超过 \(q\) 的总超额，\(b\le\rho\) 计权重恰为 \(q-1\) 的异常和值；后三项非负。负项如何被一般 \(h\) 的结构支付仍未知。定理只支付普通 Frobenius 双缺口预算，未控制树证书附加误差。证明及独立审核见 [additive-two-composite.md](../work/additive-two-composite.md)、[review-additive-two-composite.md](../work/review-additive-two-composite.md)。

### 两坐标支撑图的单位通道

设 \(B\subseteq\mathbb N^d\) 有限下闭、含全部单位向量、\(d\ge3\)、\(m=|B|\)，线性标签双射到 \(\mathbb Z/m\mathbb Z\)，且每点至多有两个非零坐标。令支撑图 \(G\) 的边为满足 \(e_i+e_j\in B\) 的坐标对。单位点 \(e_v\) 的实际边界通道数为

\[
b_v=d-1-\deg_G(v)+2\mathbf1_{\{2e_v\notin B\}}.
\]

若每个顶点子集 \(U\) 都满足

\[
\boxed{|E_G(U)|\le\sum_{v\in U}b_v,}
\]

则每条边可匹配到某个端点的一个不同通道。本节重新以 \(P\) 表示正原子总数，\(F\) 表示最大几何流，\(\Delta=P-F\)。对任意规范目标 \(0\le r<m\)、任意坐标次序，都有完整运输

\[
\boxed{\Delta\le L_0=m-1-r,\qquad F\ge P-L_0\ge H.}
\]

根池接收纯轴同色原子及混合源的较早颜色；剩余混合源使用原源点的第一层。纯轴跨色原子从 \(a e_j\) 到 \(L e_i+a e_j\)，则使用该边端点通道的第 \(a\) 层，距离 \(a+L-1\ge a\) 保证真实槽位合法。同边以层区分、异边以通道区分，混合基点与单位基点也不冲突。

森林总能满足该条件：每条边分配到子端点，若有全邻顶点则选它为根。共同轴形状是星形特例，因而三维共同轴排在任何位置均已闭合。另一充分条件是 \(\max_v\deg_G(v)\le\lfloor2(d-1)/3\rfloor\)，它允许有圈。上述图条件是这套边—通道分配存在的充要条件，并非完整运输的必要条件。真实 Apéry 应用由 \(W=K-H\)、\(K\ge C\ge F\) 得 Wilf。完整证明与审核见 [common-axis-order.md](../work/common-axis-order.md)、[review-common-axis-order.md](../work/review-common-axis-order.md)。

### 方形内部集的新增边界

本节取 \(d\ge2\)、含全部单位向量的有限下闭集 \(B\)，要求线性标签双射到 \(\mathbb Z/m\mathbb Z\)、\(m=|B|\)。取不同单位向量 \(x,y\)，令完全内部集恰为 \(I=\{0,x,y,x+y\}\)，\(T=\{0,e_1,\ldots,e_d\}\)、\(B_0=I+T\)，则 \(|B_0|=4d\)。若 \(4d\le m\le4d+1\)，全部规范目标 \(0\le r<m\) 与坐标次序都有 \(\Delta\le L_0\)。单个新增点必为 \(B_0\) 的极小禁点；其中 \(3x,3y\) 被奇循环二点块铺砌排除，其余点有明确原槽分配。

更一般地，设外轴单位向量组成 \(Z\)，允许任意多个新增点

\[
E\subseteq
\{2x+2y\}\cup\{2x+z,2y+z:z\in Z\}
\cup\{z+w:z,w\in Z\},
\qquad B=B_0\cup E,
\]

最后一集允许 \(z=w\)。只要新增后内部集仍恰为 \(I\)，同样有 \(\Delta\le L_0\)，无需 \(|E|<d\)。全部二次需求共用一次根池；\(x+y+z\) 使用外轴点 \(z\) 的一个实际缺失通道的第一、第二层，所以新增 \(2z\) 删除原本轴槽也不破坏证明。其余高次需求使用不同基点或副本。

真实例 \(\langle14,15,17,23\rangle\) 具有两个允许新增点；另一个真实例 \(\langle14,15,23,26\rangle\) 则具有 \(E=\{3x,2x+2y\}\)，表明多点新增确实可以包含 \(3x\)。后例只标明定理未覆盖的形状，不是运输失败或 Wilf 反例。两个例均以完整极小禁点的严格降权改写证明真实 Apéry 性。见 [dense-boundary.md](../work/dense-boundary.md)、[review-dense-boundary.md](../work/review-dense-boundary.md)。

### 缺三次点的循环稳定界

先设 \(d\ge2\)，平方自由形状保留全部次数至多二的点，以及 \(k\) 个三次点；缺失数为 \(t=\binom d3-k\)，记 \(n=d+1\)、\(m=n+\binom n3-t\)、\(\kappa=\lfloor d/3\rfloor\)。如果存在同阶循环完整标签，则 \(n\ge8\) 时

\[
\boxed{\kappa t-\frac{t^2}{m}\ge\frac n{36}(n-6\sqrt n-14)_+^2,
\qquad t\ge\frac{(n-6\sqrt n-14)_+^2}{12}.}
\]

特别地，\(n\ge196\Rightarrow t\ge n^2/48\)；任何维数趋于无穷的合法形状列满足 \(\liminf t/n^2\ge1/12\)。同标签缺失三元组的支持必须两两不交，故重数至多 \(\kappa\)；Parseval 的非平凡误差精确扣除 \(t^2\)。把此误差保留在 Newton 谱估计中便得到界，未假设缺失标签互异。

令保留三元支持的参与轴数为 \(v\)、二点影子数为 \(p\)，几何补偿精确为

\[
\boxed{C=2d+2v+(d+2)p-3k.}
\]

合法标签有 \(H\le k\)，真实 Apéry 实现因此满足 \(W\ge C-k\)。这覆盖该指定形状的全部 \(2\le d\le15\)，以及任意 \(d\ge2\) 中 \(v\le\lfloor(3d+14)/4\rfloor\) 或最大二点共度不超过 \(3(d+2)/4\) 的区域；\(d=0,1\) 的无三次点边界另行平凡成立。它不是任意 \(e\le16\) 的半群定理。

二次数量级的缺点下界本身仍不够：有保留完整二点影子的抽象形状，缺点数超过任何预先固定的二次系数，但最终仍有 \(C<k\)。这些形状尚未给出循环标签或真实实现，不能作为 Wilf 反例；谱限制与几何支付之间仍需结构性联系。全文及独立复核见 [cyclic-stability.md](../work/cyclic-stability.md)、[review-cyclic-stability.md](../work/review-cyclic-stability.md)。

### 默认升序的有限柱与重置损失

令全部最小生成元按大小为 \(m<\lambda_1<\cdots<\lambda_k<a\)，默认 lex 先最小化 \(m\) 指数。删除最小、最大生成元得到 \(T=\langle\lambda_1,\ldots,\lambda_k\rangle\)，允许它有非平凡 gcd 或仅为 \(\{0\}\)。若 \(\alpha_r\) 是 multiplicity Apéry 代表，则最大模数的 Apéry 集在每个模 \(m\) 列中恰为

\[
\{\alpha_r+vm:0\le v<L_r\},
\qquad E_r=a+\alpha_{[r-a]_m},
\qquad L_r=\frac{E_r-\alpha_r}{m},
\qquad\sum_rL_r=a.
\]

每个非空列从 \(T\) 的元素开始。默认分解选择不超过当前值的最后一个同列 \(T\) 到达点，再使用 \(T\) 内的升序正规形。因此整个默认截面是一个下闭根集上的有限柱，柱高沿坐标偏序非增。此处不需要给 \(T\) 假设 conductor。

实际收费指示为 \(\chi_\lambda(w)=\mathbf1_{\{[w-c]_a<\lambda\}}\)。每次相邻到达 \(t'\to t=t'+hm\) 的分解差，对 \(t,t+m,\ldots,E_r-m\) 的整个后缀计费，精确给出

\[
U_{\rm asc}-g=U_{\rm first}-g+\sum\mathcal E(t',t).
\]

\(U_{\rm first}\) 来自优先最大化 \(m\) 指数的一个明确正权单项式序；它本身没有被假定普遍大于等于 \(g\)。完整后缀不能截成下一次重置之前的短柱。以重置正负长度及极端生成元权重下界每项 \(\mathcal E\)，得到可核验的总损失预算，但没有一般非负性证明。

真实例 \(\langle4,6,7\rangle\) 中，完整合法交换 \(3\cdot4\to2\cdot6\) 同时作用于实际值 \(12,16\)，使收费从 \(7\) 降为 \(6\)，而 \(g=5\)。这否定了减少最小生成元指数总使收费不下降的策略；默认候选在该例仍成立。一般默认升序、全坐标排列和存在成功规则继续保持不同的未决量词。完整公式、固定边界核验及独立审查见 [ascending-defect.md](../work/ascending-defect.md)、[review-ascending-defect.md](../work/review-ascending-defect.md)。

## 第十四批结构结论

第十四批给出一个直接证明 Wilf 的结构区域：conductor 以下至多有一个可分解的非零 Apéry 元素。运输路线从共同根池推进到指定形状的全部需求层；循环路线用完整群的加法能量证明统一维数界，闭合此前全部高赋值尾部。最大模数路线进一步区分坐标次序与辅助权重次序。一般 Wilf 猜想仍未解决。

### 至多一个左 Apéry 分解元素

记 \(P\) 为实际最小生成元集，\(n=|L|\)。已证明

\[
\boxed{\left|\bigl(\operatorname{Ap}(S,m)\cap[1,c)\bigr)\setminus P\right|\le1
\quad\Longrightarrow\quad en\ge c.}
\]

证明不限制 conductor 的层数。令 \(p=|P\cap[0,c)|\)、\(q=\lceil c/m\rceil\)、\(\rho=qm-c\)，并令 \(D\) 为右窗口 \([c,c+m)\) 中的 decomposable 数；则 \(e=p+m-D\)，且

\[
W=\bigl(pn-qD+\rho\bigr)+(m-D)(n-q).
\]

当非零左 Apéry 全为 primitive 时，为每个不同右 Apéry 分解元素选择一个 primitive 无序对。以左链长收费，全部无序对恰有总容量 \(p(n-q)\)；收费比 \(q\) 少一的和值只能落入长度为 \(\rho\) 的尾窗。因此括号项非负，还得到四项均非负的精确余量分解。

若恰有一个左 Apéry 分解元素 \(z\)，其 primitive 分解只能为二项；任何右 Apéry 的三项分解又强迫 \(z=2a\)、右元素为 \(3a\)，四项或更多不可能。把左对从公共无序对预算中扣除，并保留右 primitive 的容量，即可支付这个唯一的额外立方。\(p\le2\) 由独立的两生成元列反向配对处理；唯一 \(p=3\)、没有右 primitive 的端点使用本地已证 \(e=3\) 定理。没有把低维端点的负中间估计误称为非负。

零左分解元素与至多两个左 primitive 两个子域已在本地二次形状或坐标轴并定理范围内；这里提供新的直接预算证明，不声称文献新颖性。这些定理支付了 Frobenius 双缺口集的普通需求 \(|B_F|\le(e-2)n\)，尚未控制树预算的附加项 \(\sum_{B_F}\delta_x\)。完整证明与 13 个预定例见 [additive-cover-budget.md](../work/additive-cover-budget.md)、[review-additive-cover-budget.md](../work/review-additive-cover-budget.md)。

### 小内部集与全部需求的原槽分配

设 \(B\subseteq\mathbb N^d\) 是含全部单位向量的循环线性下闭横截面，\(m=|B|\)，\(I\) 为完全内部点集，\(T=\{0,e_1,\ldots,e_d\}\)。整个内部差集满足精确计数

\[
m\ge|T-I|=\sum_{x\in I}\bigl(d+1-|\operatorname{supp}(x)|\bigr).
\]

所以 \(m<5d\) 强迫 \(|I|\le4\)，没有五点混合例外。四点可能形状除纯链、三个单位轴和方形之外，还包括 \(\{0,x,2x,y\}\)；这是内部集的分类，没有分类带额外边界点的整个 \(B\)。

令 \(p(t)\) 为顶点正需求、\(\Delta\) 为几何运输后未付质量、\(L_0=m-1-r\)。对任意坐标次序、任意目标，得到

\[
I=\{0,x,y,x+y\},\quad m=4d
\quad\Longrightarrow\quad
\Delta=p(2x)+p(2y)\le\min(2,L_0).
\]

此时强制 \(B=I+T\)；除两个纯平方外的全部需求均分配到互不重复的实际原槽。另取单位坐标方向 \(v\)、\(a\ge1\)、\(d\ge2\)，饱和链 \(I=\{0,v,\ldots,av\}\)、\(B=I+T\)、\(m=(a+1)d+1\) 同样满足 \(\Delta=p((a+1)v)\le\min(a,L_0)\)。

更一般地，若每个点除共同轴外至多含一个非零坐标，即由任意二维下闭面沿同一轴粘合，则共同轴排首时 \(d\ge3\)、任意次序时 \(d\ge4\)，都有 \(\Delta\le L_0\)。证明把未进入共同根池的原子分成两类，分别分配到不同的缺失外轴槽；不使用负纤维容量。以上均覆盖全部 \(H\)，并通过 \(K\ge C\ge F\ge H\) 推出真实 Apéry 应用的 Wilf 不等式。一般 \(m<5d\) 的额外点，以及三维共同轴类的任意次序版本，仍未由本证明覆盖。见 [dense-transport.md](../work/dense-transport.md)、[review-dense-transport.md](../work/review-dense-transport.md)。

### 完整循环三次球的统一维数界

对平方自由三次球 \(B_d=\{x\in\{0,1\}^d:|x|\le3\}\)，已证明

\[
\boxed{B_d\text{ 具有同阶循环完整线性标签}\quad\Longrightarrow\quad d\le43.}
\]

增强标签集合 \(A=\{0,u_1,\ldots,u_d\}\) 有 \(n=d+1\) 个不同元素，受限二元和唯一，且 \(A\) 与受限三元和恰好分割整个循环群。由于倍增纤维至多有两个点，其加法能量满足 \(E(A)\le2n^2+4n\)。在反证所需的 \(n\ge45\) 范围内，Newton 恒等式、全谱二次及四次范数与非平凡谱的 Jensen 下界，给出必要条件

\[
n\frac{(1-n/m)^{3/2}}{1-1/m}
\le3\,2^{1/4}\sqrt{2n+4}+2\sqrt3+6,
\qquad m=n+\binom n3.
\]

完全有理的常数比较排除所有 \(n\ge45\)。平凡角色与角色平方、立方映射的纤维均已显式计入；证明对奇偶维数都成立，不要求 \(3\nmid m\)。

再由 \(d^2-d+6-512=(d-23)(d+22)\)，若 \(v_2(d^2-d+6)\ge9\)，奇数维必须为 \(23\bmod512\)，偶数维必须为 \(490\bmod512\)。维数界内只剩 \(d=23\)，由已有八阶矩证书排除。因此全部高赋值尾部已闭合，无须增加矩阶数。剩余 \(d\le43\) 没有完全分类，一般下闭形状仍未处理。

固定小商允许标签重合与二元和碰撞，不能使用上述稀疏能量界，所以先前任意固定二幂商的无限兼容族与此结论相容。完整证明和独立复核均为纸面工作，见 [cyclic-depth.md](../work/cyclic-depth.md)、[review-cyclic-depth.md](../work/review-cyclic-depth.md)。

### 最大模数反例截面的坐标限制

对四进制通量族的每个活跃轴数 \(d\ge5\)，此前指定辅助正权序产生的最大模数截面，不能由任何坐标排列的 lex 实现。证明选择十二个特殊孤立坐标，并为其外的每一种可能首坐标给出实际 Apéry 等权分解比较，强迫字典序选择改变。它严格区分单项式序与坐标排列序，但只针对这个指定截面；没有排除其他坐标截面出现负余量的可能。见 [coordinate-realization.md](../work/coordinate-realization.md)。

进一步对两族都固定真正的默认升序 lex：先按 \(m\) 指数最小，再按递增活跃生成元，最后按递增孤立生成元逐坐标最小。对全部活跃轴数 \(d\ge6\)，令 \(T_2=\binom{d+1}{2}\)、\(T_3=\binom{d+2}{3}\)，在最大 primitive 模数、实际最大目标处得到

\[
\boxed{
\begin{aligned}
U_{\rm asc}^{(4)}-g&=4d+4T_2+2T_3-4>0,\\
U_{\rm asc}^{(3)}-g&=4d+4T_2+2T_3-7>0.
\end{aligned}}
\]

新 Apéry 集按左元素、最低完整条带及四个 gap 层分拆。canonical 前驱性质限制了含 \(m\) 的候选；默认规则在第一 gap 层分别保留七个、十个不收费的纯四次点，第二层全部转为一个孤立生成元的单位收费，最高层只留下两个单位费用端点。各层完整分类给出上述全参数公式。

唯一一次固定核验取两族 \(d=6\)：三进制 \(U_{\rm asc}=4566\)、\(g=4353\)，四进制 \(U_{\rm asc}=82093\)、\(g=81877\)，余量分别为 \(213,216\)。这两族没有反驳默认升序版本；一般默认升序、全坐标排列及存在成功规则仍是不同的未决命题。完整证明及独立审核见 [ascending-modulus.md](../work/ascending-modulus.md)、[review-ascending-modulus.md](../work/review-ascending-modulus.md)。

## 第十三批结构结论

第十三批把零邻域的共同根池预算扩展至 \(m<5d\)，并给出 conductor 弱预算 \(H_m\le|L|\) 的真实无限反例族。同一构造在最大最小生成元模数、实际最大目标和明确的正权单项式序下，也使 \(U_a<g\)。这尚未判定预先指定的默认升序 lex。覆盖方面得到双中心树的精确最小割优化；循环路线则证明任一固定二幂商均不足以排除全部高赋值候选。一般 Wilf 猜想仍未解决。

### 内部差集与联合根池

设 \(B\subseteq\mathbb N^d\) 是含全部单位向量的合法循环线性下闭横截面，\(m=|B|\)。令 \(I\) 为全部坐标后继仍在 \(B\) 的内部点，\(T=\{0,e_1,\ldots,e_d\}\)。对任意 \(E\subseteq I\)，标签在实际差向量集合 \(T-E\) 上单射：两个差向量同标签会使两个实际内部后继同标签，继而迫使差向量相等。

令 \(a_i=\max\{h:h e_i\in I\}\)，同时计入全部内部纯轴点，精确得到

\[
\boxed{m\ge d\left(1+\sum_i a_i\right)+1.}
\]

若 \(m<5d\)，则 \(\sum_i a_i\le3\)。结合厚盒定理，全部混合零邻域正顶点只能是二次点；剩余联合情形只有纯轴、全部二次，以及一个三次纯轴与至多两个二次点。纯轴和二次情形各有共同位置单射；最后一种情形由三次纤维恒等式 \(\Psi(3e_y)=2\kappa_r(e_y,2e_y)\) 与标签不碰撞条件闭合，得到

\[
\boxed{m<5d\quad\Longrightarrow\quad Z_{\rm mass}\le L_0=m-1-r.}
\]

这对任意坐标次序与任意规范目标成立，没有使用负纤维池。它排除该范围 \(H=1\) 的运输失败；真实 multiplicity Apéry 应用取实际最大目标、\(d=e-1\) 时，给出 \(H\le1\) 的 Wilf 充分条件。一般 \(H>1\) 的割条件与 \(m\ge5d\) 的联合零邻域预算仍未证明。

完整证明见 [zero-neighbor-quadratic.md](../work/zero-neighbor-quadratic.md)。同一个九点下闭形状的两个真实 Apéry 实现、四个固定目标均通过独立成员重构和纤维核验；它们的 \(H\) 全非正，没有数值覆盖 \(H=1\)，该推论依赖纸面证明。

### 弱通量与指定次序的最大模数反例

以下 \(p\) 计活跃生成元数量，不是 \(e-1\)。取 \(p\ge6\)，令

\[
\beta_i=\frac{3^{i-1}-1}{2},\quad A=\beta_p,\quad
m=9A+10,\quad \mu_i=14A+16+\beta_i.
\]

对次数至多三的 \(\mu\) 和未占用的每个模 \(m\) 剩余类 \(r\)，补入 \(\nu_r=4m+r\)。已证明这些生成元全部 primitive，真实 multiplicity Apéry 集恰由三次单纯形与孤立单位点组成，且每个 Apéry 分解唯一。其 \(c=4m\)，并有

\[
n=|L|=4+3p+\binom{p+1}{2},\qquad
H_m=\binom{p+1}{3},\qquad V=c-H_m.
\]

故所有 \(p\ge7\) 都满足 \(H_m>n\)、\(V<g\)，失败差随 \(p\) 无界增长；这里 \(e\) 也随参数增长。\(p=7\) 给出 \((m,n,H_m,V,g)=(3286,53,56,13088,13091)\)，严格否定前批留下的弱通量预算。

把同一无限截面限制到最大 primitive 模数 \(a=5m-1\)，并删去自动为零的 \(a\) 坐标。给 \(m\) 轴辅助权一、其余轴辅助权为真实生成元值，再按固定 lex 破平局，就得到实现该截面的正权单项式序。逐轴的精确换窗计算给出

\[
\boxed{U_a(c-1)-g=\frac{p(5-p)(p+2)}6+2<0\quad(p\ge6).}
\]

\(p=6\) 时，\((m,e,c,n,g)=(1099,1022,4396,43,4353)\)、\(a=5494\)，实际最大目标为 \(r=c-1=4395\)，而 \(U_a=4347<4353=g\)。半群的实际 Wilf 余量仍为 \(39550>0\)。另一个四进制族得到更简洁的 \(U_a-g=p(5-p)(p+2)/6\)。

因此，“每个固定单项式序”与“每个下闭截面”下的最大模数预算已被否定。四进制反例截面已被明确证明不同于默认升序 lex；所有坐标排列 lex 及存在某个成功规则的版本均未由本批判定。证明、固定核验与两份独立审核见 [conductor-flux.md](../work/conductor-flux.md)、[review-conductor-flux.md](../work/review-conductor-flux.md)、[review-conductor-order.md](../work/review-conductor-order.md)。

### 冗余模数的全目标窗口

固定 \(S\ne\mathbb N\) 的同一个 multiplicity 截面，设其无限延伸跨整数切口 \(t\ge c\) 的通量为 \(V(t)\)。已证明

\[
V(t)=t-H_m([t-1]_m),\qquad V(t+m)=V(t)+m.
\]

令 \(M=c+m-1\)、\(V_0=V(c)\ge n\ge1\)、\(\Lambda\) 为最大 primitive。对每个整数 \(a\ge M+mV_0+\Lambda\)，用同一无限截面诱导新的 Apéry 截面，有

\[
\boxed{\min_{0\le r<a}U_a(r)=\min_{0\le j<m}V(c+j).}
\]

证明用自由 \(m\) 轴控制窗口外的全部目标，包括缺口代表与两个回绕端点；窗口内则精确等于通量。因此充分大冗余模数的全目标弱预算等价于 \(H_m([c+j-1]_m)\le n+j\)（\(0\le j<m\)）。它是一项固定截面的精确判据，已被上述族在 \(j=0\) 处违反，不是一般正性证明。完整纸面结果见 [redundant-modulus-window.md](../work/redundant-modulus-window.md)。

### 双中心树的精确优化

对至少两个 PF 顶点，固定不同中心 \(a,b\)，把其余叶子分配到两侧。支持含两中心时无损失，均不含时损失固定；只含一个中心时，损失等于错侧叶数与局部误差 \(\delta_x\) 的较小值。每个这种支持加入一个辅助顶点，即得到精确有向最小割。若固定损失为 \(K_{ab}\)、只含一个指定中心的两类支持误差总量为 \(E_a,E_b\)、最大流为 \(\nu_{ab}\)，则

\[
\min_X\mathcal L_{ab}(X)=K_{ab}+\nu_{ab},\qquad
\text{相对最佳端点星树的增益}=\min(E_a,E_b)-\nu_{ab}.
\]

所有相反中心支持若满足 \(|C_x\cap C_y|\ge\delta_x+\delta_y-1\)，就强制 \(\nu_{ab}=\min(E_a,E_b)\)，不能改善端点星树。遍历 \(O(t^2)\) 个中心对精确覆盖全部直径至多三的 PF 树；这没有优化一般树。

三个既有半群 \(S_{72},S_{89},S_{181}\) 的全部 501 个中心对逐对达到上述饱和值，即使简洁的两两交充分条件在保存例上不成立。最佳双中心证书仍为 \(306,409,639\)，一般树证书区间仍为 \([306,339]\)、\([409,495]\)、\([639,1441]\)。另一个七终端抽象支持例严格区分最佳一般树、双中心与星树的损失 \(0<1<2\)，说明真实例的零改善不是优化公式必然退化。完整推导和整数割流证书见 [adaptive-cover.md](../work/adaptive-cover.md)、[review-adaptive-cover.md](../work/review-adaptive-cover.md)。

### 任意固定二幂商的兼容性与提升障碍

本节取奇数维 \(d\)，令 \(B_d=\{x\in\{0,1\}^d:|x|\le3\}\)、\(s=v_2(d^2-d+6)\ge9\)。本批证明

\[
\boxed{\forall b\ge4,\ \forall s\ge4b-7,\quad
\text{有无限多个奇数 }d\text{ 满足 }v_2(d^2-d+6)=s\text{，且 }B_d\text{ 在 }C_{2^b}\text{ 上均匀。}}
\]

构造以 \(T(x)=(x^2+8)/3\) 的二进、三进固定点为起点，用中国剩余定理选择整数 \(Y\)，迭代 \(b-3\) 层赋予角色值。二进误差每步增加四位，三进整性精度每步损失一位；逆 Fourier 分子的精确赋值保证全部轴频数为非负整数，球的商计数则严格均匀。因此没有一个固定二幂商能完成全部高 \(s\) 参数的排除。这些频数不构成同阶循环完整标签，也不改变前批 \(9\le s\le71\) 的完整矩排除。

每个构造的增强频数恰有八个奇数项，最高角色为零。假设保持该频数表继续提升，最高角色 \(A\) 满足 \(A^3+6A+2\sigma_3A=0\)。最大模长界 \(|\sigma A|^2\le8\) 与 Parseval 强迫 \(A^2=-8\)，但其标准系数全偶，矛盾。因此每个所造频数表都不能提升一级；不同固定商的存在结论没有给出无限兼容塔。

进一步分类了零上级角色的所有值：在 \(\mathbb Q(\zeta_{2^b})\)、\(b\ge3\) 中恰为 \(i\sqrt2(\zeta^t+\zeta^{-t})\)。对已有均匀球标签，其非负整数提升还要求半差系数与原增强频数逐项奇偶匹配且不超过原频数；可行奇支撑只能为空或属于特定四点形状。

模三十二的均匀性本身还排除 \(s=11,12\)，而每个 \(s\ge13\) 都有无限兼容维数。关键是平方函数在模六十四下具有周期三十二，故均匀商也给出足够的二阶矩精度；随后六份固定模二系数证书排除零四阶角色。\(s=9,10\) 的一般模三十二存在问题仍未判定。

证明与独立审核见 [cyclic-lift.md](../work/cyclic-lift.md)、[review-cyclic-lift.md](../work/review-cyclic-lift.md)、[review-cyclic-lift-central.md](../work/review-cyclic-lift-central.md)。正式核验只重建六份系数证书及四个预定商频数，没有标签搜索或矩阶数扩展。

## 第十二批结构结论

本批证明零邻域需求的强制几何与共同支付范围，同时严格否定三种试图简化一般证明的机制：按完整分解归约单调降低收费、依靠均匀边际树的平均证书，以及要求无限截面满足更强的 conductor 通量界 \(V\ge c\)。循环路线给出对全部高二进赋值成立的平方必要条件，也证明固定小商与无穷求和换序各自的限制。一般 Wilf 猜想仍未解决。

### 零邻域的厚盒与共同支付

设 \(B\subseteq\mathbb N^d\) 是含全部单位向量的循环线性完整下闭横截面，\(m=|B|\)。沿用运输的原边界重数 \(b_B\)、正纤维质量 \(p(t)\)、根池 \(L_0=m-1-r\) 与负纤维池 \(N_\Psi\)。令 \(Z\) 为没有祖先几何槽的边界点，则

\[
Z=\operatorname{Min}\{t\in B:b_B(t)>0\}.
\]

对非零 \(t\in Z\)，记支撑大小为 \(s\)、缺失方向数为 \(a_t\)、\(V=\prod_i(t_i+1)\)。其每个缺失后继都是极小禁点，同余代表与禁点支撑不交。盒及相邻外层的强制包含给出

\[
\boxed{m\ge V+\sum_i\frac{V}{t_i+1}-\min(a_t,d-s+1).}
\]

故混合支撑要求 \(m\ge3d+1\)，混合支撑且总次数至少三要求 \(m\ge5d\)，满支撑要求 \(m\ge(d+2)2^{d-1}-1\)。次数至少二时还得到部分 Sidon 差集条件。不同同标签极小禁点的支撑必须互不相交；满支撑零邻域点只能围绕同一个标签为零的极小禁点。

全部纯轴正原子的非零内点标签可共同注入 \(r+1,\ldots,m-1\)。因此，对任意坐标排列和规范目标 \(0\le r<m\)，

\[
\boxed{m\le3d\quad\Longrightarrow\quad
Z_{\rm mass}:=\sum_{t\in Z}p(t)\le L_0\le A:=L_0+N_\Psi.}
\]

结合前批的精确割判据，这排除了 \(m\le3d\)、\(H=1\) 的运输失败；真实 multiplicity Apéry 形状取实际最大 Apéry 目标时，满足相应 Wilf 充分条件。它不证明任意 \(H\) 的完整匹配。另有规范标签只回绕一次的极小核禁点共同根池注入，以及最大规范目标下、清零前缀纤维终端满足明确阈值时的负池支付。

负池确实不能普遍删除。真实 \(\langle11,15,21\rangle\) 的 Apéry 形状在非实际目标 \(r=10\)、先 \(y\) 后 \(x\) 的次序下有 \(Z_{\rm mass}=1>L_0=0\)，但 \(N_\Psi=6\)、\(H=-4\)。实际最大目标为六；目标十的代表还有更大的倍点，不能由任何正权变成此形状最大点。完整证明、支付限制和固定证书见 [zero-neighbor-cut.md](../work/zero-neighbor-cut.md)。一般 \(Z_{\rm mass}\le A\) 仍未知。

### 完整交换的非单调性

对真实最大模数截面，取实际等权的 \(v\in B\)、\(u\notin B\)，并令 \(C_v=\{z:v+z\in B\}\)、\(D=B\setminus(v+C_v)\)。一次完整块交换 \(B'=D\cup(u+C_v)\) 下闭，当且仅当每个 \(u_i>0\)、\(z\in C_v\)、\(z_i=0\) 都满足 \((u-e_i)+z\in D\)。完整上下文不能只由根关系的局部成本替代。

明确的三生成元无限族为

\[
S_p=\langle2p,3p,4p+1\rangle,\qquad p\ge2,\qquad a=4p+1.
\]

其最大模数 Apéry 分解恰有长、短两个下闭截面。完整归约 \((x,y)\mapsto(x-3k,y+2k)\)、\(k=\lfloor x/3\rfloor\) 使每个改动分解都更短，基本关系在实际目标下的局部收费下降一，却有

\[
g=2p^2-p,\qquad U_{\rm long}=2p^2,\qquad
\boxed{U_{\rm short}-U_{\rm long}=p-\mathbf1_{\{3\nmid p\}}\longrightarrow\infty.}
\]

其中 \(p=2\) 是一次合法块交换；\(p\ge3\) 时一次同步替换不下闭，这里比较的是完全归约后的两个合法端点。这否定该局部归约的整体单调性；两截面仍都满足 \(U_a\ge g\)。对同一生成元组和同一真实 Apéry 集的任意两个截面，全部目标的 \(U\) 总和相同，且差的循环增量由边界剖面之差确定。因此，若交换对所有目标都不增加 \(U\)，则全部目标的 \(U\) 必须完全不变；边界剖面一旦改变，就必有正、负两种目标增量。证明与独立审核见 [coherent-exchange.md](../work/coherent-exchange.md)、[review-coherent-exchange.md](../work/review-coherent-exchange.md)。

有限全目标检查包含 35 个真实半群的 788 个不同兼容截面，未发现 \(U_a(r)<g\)。已存完整 \(q=3,4,5\) 截面列表的全目标最低余量分别为 \(0,0,1\)，故前批实际目标的严格正性不能推成全目标严格正性。等实际权重单点交换图可以不连通：\(\langle4,6,9\rangle\) 的两个截面均为孤立点。已触及分量穷尽不保证全部截面覆盖，见 [coherent-target-adversary.md](../work/coherent-target-adversary.md)。

### 树平均的严格边界与 Frobenius 切口

对 \(t\) 个 PF 顶点的一个大小为 \(d_x\) 的支持，均匀 Cayley 树的内部边数精确服从 \(\operatorname{Bin}(d_x-1,d_x/t)\)。令 \(\delta_x=d_x-\ell_x\)。在所有每条边出现概率均为 \(2/t\) 的树分布中，均匀星树对每个支持同时最小化期望截断损失，其总值为

\[
\mathbb E\mathcal L_{\rm star}
=\frac1t\sum_x\delta_x(t-d_x).
\]

在 \(S_{181}=\langle181,349,350,363\rangle\) 上，最优的这个均匀边际期望证书仍为 \(-219/2\)，所以整个均匀边际平均策略不能保证普遍非负。依赖支持选择的非均匀边际树仍未被排除。最佳星树把三个已存半群的完整树最优证书区间收紧为

\[
S_{72}:[306,339],\qquad S_{89}:[409,495],\qquad
S_{181}:[639,1441].
\]

这些区间没有混入 cactus 证书，也未给出精确树最优值。58 个既有半群的全部 822 个星中心中，发现五例 Frobenius 中心严格非最佳。首例 \(\langle90,171,173,182\rangle\) 的 F 中心证书为 391，而中心 1449 给出 398；全部 973 个缺口和 17 个中心另经独立重构。58 个 F 星证书均为正；其他中心有 207 个负证书，故“未见负值”只适用于 F 星。

对一般 \(S\ne\mathbb N\)，令 \(G\) 为缺口集、\(F=c-1\)、\(n=|L|\)，并定义双缺口集 \(B_F=\{x\in G:F-x\in G\}\)。有 \(|B_F|=g-n\)，且 F 星证书精确为

\[
\boxed{(e-2)n-\sum_{x\in B_F}(1+\delta_x).}
\]

已证明该集的反射对合、缺口偏序极值与 primitive 链切口恒等式；尚无加权需求的容量上界。即便删掉 \(\delta_x\)，所需的 \(|B_F|\le(e-2)n\) 已经等价于 Wilf。完整推导与复核见 [cover-average.md](../work/cover-average.md)、[frobenius-star-boundary.md](../work/frobenius-star-boundary.md)、[review-cover-average.md](../work/review-cover-average.md)。

### 全部高赋值的平方条件与小商兼容

对奇数维平方自由三次球，设 \(s=v_2(d^2-d+6)\ge9\)、\(n=d+1\)、\(A(\zeta)=1+\sum_i\zeta^{u_i}\)。同阶循环完整标签的前两矩及低阶角色强制

\[
z=A(-1),\qquad z^2=3d-5,\qquad v_2(z)=3,
\]

并且四阶角色满足 \(A(i)=0\)，或 \(z>0\)、\(A(i)=X\in4\mathbb Z\)、\(X^2=3z-8\)。零四阶分支必须保留。

每一个通过平方条件的维数，都能在模 \(16\) 的各偶、奇类分别放入增强频数 \((n+z)/16\)、\((n-z)/16\)，再从零类扣除一个原点，使全部球标签在该商上均匀。对每个指定 \(s\ge9\)，二次多项式的逐位提升与中国剩余定理给出无限多个这样的维数。因此，只用阶数整除十六的角色无法完成高 \(s\) 排除；这些商标签不是同阶循环完整横截面，不抵触前批 \(9\le s\le71\) 的完整矩排除。

若阶为 \(2^b\)、\(b\ge3\) 的角色满足 \(A(\zeta^2)=0\)，Galois 方程共轭为 Chebyshev 周期方程，强制 \(A(\zeta)\) 纯虚且绝对值至多 \(2\sqrt2\)，但允许非零周期。二十三维有一个联合模八频数例实现 \(A(i)=0\)、\(A(e^{\pi i/4})=2i\)。

无限 Newton 奇偶指标在 \(\mathbb Z_2\) 上一致收敛，固定普通幂系数却各自趋于零。按 Newton 行、普通幂列两种次序求和分别得到奇轴数 \(p>0\) 与零，双数组还存在不趋零的对角项；所以该换序不合法。更高矩中出现 \(P_{48}^2\)、\(P_{48}^3\) 的低赋值系数，也必须重新控制。完整证明及五个固定商计数见 [cyclic-character.md](../work/cyclic-character.md)、[review-cyclic-character.md](../work/review-cyclic-character.md)，没有增加矩阶数扫描或证明剩余全部参数。

### 短生成元模数与 conductor 通量

允许模数 \(a\in S\) 为冗余元、所有 primitive 轴权 \(\lambda_i<a\) 时，仍有 \(R_a(r)-Q_a=a(U_a(r)-g)\)。设 \(S\ne\mathbb N\)，固定 multiplicity 截面 \(B_m\)，把 \(m\) 方向放开得到无限正常形 \(B_m\times\mathbb N\)。若 \(\Lambda\) 是最大 primitive、\(a\ge c+\Lambda\)，则限制到 \(\operatorname{Ap}(S;a)\) 得到合法下闭截面；若原截面来自单项式次序，新截面也可如此选择。

在目标 \(r=c-1\) 下，收费等于穿过 conductor 切口的加权内部边通量 \(V\)，且

\[
\boxed{U_a(c-1)=V=c-H_m,\qquad U_a(c-1)-g=n-H_m.}
\]

因此更强的 \(V\ge c\) 正好等价于已否定的 multiplicity 纯残数条件 \(H_m\le0\)。十四点真实例取 \(a=119\) 有 \(V=55<c=56\)，但 \(U_a-g=12>0\)；既有固定 \(e=8\) 族进一步给出 \(V-c=-q\to-\infty\)。该桥梁把此构造的弱预算准确改写为 \(H_m\le n\)，第十二批将其留下未决；第十三批的三次单纯形族已否定这一普遍界。桥式证明与原固定半群重构见 [short-modulus.md](../work/short-modulus.md)，新反例见前节。

## 第十一批结构定理

以下保留第十一批的运输、兼容族、循环矩与覆盖结构结果。后续新增限制与改进见前节；旧样本通过某个候选不代表该候选仍在所有次序下成立。

### 核心加纯轴的运输定理

设 \(B\) 是一个含全部核心单位向量的有限 \(q\ge1\) 维下闭核心与 \(k\ge q-1\) 条互不混合的外部纯轴分支之并，各分支长度为任意正整数。只要 \(B\) 有循环线性双射标签 \(\phi(z)=u\cdot z\bmod m\)、\(m=|B|\)，对任意坐标排列及目标 \(0\le r<m\) 都有

\[
\boxed{\Delta\le m-1-r.}
\]

证明将最早核心方向与全部外轴的正纤维原子共同注入同一个根池，再给其余 \(q-1\) 个核心颜色分配不同外轴的第一层槽。每个槽都位于原子的真实内点，满足祖先层邻接且互不冲突。若这是 multiplicity 模数的真实 Apéry 形状，已证 \(K\ge C(B)\) 与 \(F\ge H\) 给出

\[
\boxed{W=K-H\ge C(B)-H\ge0.}
\]

因此这是一项不限制核心次数或轴长的 Wilf 形状充分条件。另一首层条件是每个非零 \(y\) 满足 \(b_B(y)\ge\#\{i\ge2:y+e_i\in B\}\)，它也保证 \(\Delta\le m-1-r\)。

对整数 \(Q\ge2\)，运输还在 \(B'=B\times[0,Q)\)、\(m'=Qm\)、\(u'=(Qu,1)\)、\(r'=Qr+Q-1\) 下保持：新轴可插在旧次序的任意位置，且 \(A'=QA\)、\(H'=QH\)、\(\Delta'\le Q\Delta\)。复制旧槽给出证明，最后一个关系仅为不等式。十四点实例取新生成元 \(70Q+1\)，得到真实最大目标下固定 \(e=8\)、\(H=Q\)、\(\Delta=0\) 的族。

对一般形状，令 \(S_+=\{t:p(t)>0\}\)。几何最大流的割范围精确缩为

\[
F=\min_{\substack{O\subseteq S_+\\O\text{ 在 }S_+\text{ 中上闭}}}
\left[p(O)+C_{\downarrow(S_+\setminus O)}^B\right].
\]

当 \(H\ge1\) 时，失败只可能来自 \(p(O)\le H-1\) 的删去集；\(H=1\) 的失败等价于全部正支持的祖先容量为零，尚未证明合法性普遍排除它。邻域覆盖可由至多 \(d\) 个正边界直接前驱判定；容量对下闭域次模，最坏域对交与并封闭。这些性质没有消除共享槽的总预算。

真实例 \(\langle6,8,9\rangle\) 在实际目标 \(r=1\) 下有 \(P=3\)、\(A=4\)、\(H=-1\)、\(F=2\)、\(\Delta=1\)。非空最坏域是 \(\{0,e_1,2e_1\}\)，真实容量为零；换用环境高度 \(h_B\) 却会错误算成三。其两个正顶点可比，其中一个没有祖先槽，严格排除了相应方便假设。六个固定输入已重构真实割，覆盖非空亏损与公共池分支，仍未数值覆盖负纤维池的使用。

另有 22.505287 CPU 秒的有界对抗检查，分类 1,458,314 个目标，其中 3,712 个正目标实际构造了足够几何流，未见失败。排列日程与抽象替换队列均未穷尽。完整证明、固定核验及有限搜索范围见 [transport-cut.md](../work/transport-cut.md)、[transport-cut-adversary.md](../work/transport-cut-adversary.md)。

### 全参数兼容族与次序范围

此前独立选择分解会失败的五生成元族 \(S_q=\langle4q,5q,6q,7q,7q+1\rangle\)，现在已经完整证明所有下闭 Apéry 分解截面都满足最大模数候选，且

\[
\boxed{
\min_{B_a\text{ 下闭}}U_a=
\begin{cases}
g,&q=2,\\
g+1,&q\ge3.
\end{cases}}
\]

\(q=2,3,4,5\) 的截面数分别为 28、50、57、62；对全部 \(q\ge6\)，截面数恰为 65。证明先完整列举权重不超过 42 的兼容前缀，再用每个前缀的极小禁单项式及 Hilbert 恒等式，证明其唯一无限延拓对 \(\{0\}\cup[4,\infty)\) 的每个权重恰保留一个单项式。各延拓只有一条无限轴，回绕余量沿参数步长 4、5、6 或 7 满足固定非负增量递推；有限初值与该递推遂证明全部参数。另一实现独立枚举下闭前缀，并以极小禁单项式的最小公倍数容斥重算 Hilbert 分子，全部一致。这不是从有限计数稳定推断无限结论。升序 lex 还满足 \(U_a=g+2q-5\)（\(q\ge3\)）。见 [coherent-family.md](../work/coherent-family.md)、[review-coherent-family.md](../work/review-coherent-family.md)。

截面量词也已明确：坐标 lex 产生的截面包含于全部单项式次序产生的截面，后者包含于全部下闭截面；两个包含在真实实例中均可严格。普通半群 \(\{0\}\cup[9,\infty)\) 有一个下闭截面，其三条所需比较的两边向量和相同，故不可能来自任何单项式次序。\(\langle8,14,18,19\rangle\) 的正辅助权重 \((4,6,9)\) 次序则给出一个所有坐标 lex 均无法产生的截面；其实际 \(U_a=31\)，升序 lex 为 32。维数 \(d=e-1\le2\) 时，全部下闭截面均来自坐标 lex，但这不等于一个固定次序覆盖全部截面。

对固定截面还可研究全部目标。若 \(b_r=b_B(\phi^{-1}(r))\)，则

\[
R_a(r)-Q_a=a(U_a(r)-g),\qquad
U_a(r+1)-U_a(r)=d-b_{r+1},\qquad
\frac1a\sum_{r=0}^{a-1}U_a(r)=g+\frac{a-1}{2}.
\]

目标递推按模 \(a\) 循环。实际最大目标未必最差：\(\langle5,6,8,9\rangle\) 的实际值为 \(U_a(7)=8\)，另有 \(U_a(4)=g=5\)。对所有目标均有 \(U_a(r)\ge g\) 是更强的未证候选；平均值不证明这一逐目标下界。完整推导与三个固定重构见 [factorization-order.md](../work/factorization-order.md)。

### 无界维数的循环矩排除

平方自由三次球 \(B_d=\{x\in\{0,1\}^d:|x|\le3\}\) 满足以下无限维数排除定理：

\[
\boxed{d\text{ 为奇数},\quad9\le s=v_2(d^2-d+6)\le71
\quad\Longrightarrow\quad B_d\text{ 没有同阶循环完整线性标签}.}
\]

特别地，全部 \(d=23+1024\ell\)、\(\ell\ge0\) 都被排除。一般维数的矩线性系数为

\[
c_k(d)=\frac{d^2+d+2}{2}-(d+1)2^{k-1}+3^{k-1}.
\]

奇偶指标多项式 \(E_N(X)=\sum_{j=1}^N(-1)^{j+1}2^{j-1}\binom Xj\) 对非负整数输入，在模 \(2^N\) 下等于奇数指标，其幂基系数都属于 \(\mathbb Z_{(2)}\)。八阶与十六阶分别处理 \(9\le s\le11\)、\(11\le s\le21\)。对 \(22\le s\le71\)，固定系数证书给出 \(v_2(c_{48})=11\)，其余前六十四阶系数赋值至多七，且

\[
E_{64}(X)\equiv4X^{48}+5X^{64}\pmod8.
\]

控制非线性项后，第四十八阶独占指标和的最低赋值，迫使奇轴数 \(p\) 满足 \(v_2(p)=s-8\)。二阶角色的精确方程 \(z(z^2-(3d-5))=0\)、\(z=d+1-2p\)，却要求该分支 \(v_2(p)=s-5\)，矛盾。

无限结论来自整除性与系数统一性证明，计算仅展开固定有理多项式。这项截断方法在 \(s\ge72\) 时精度不足；第十四批已用完整群能量界统一排除全部 \(s\ge9\)，见 [cyclic-depth.md](../work/cyclic-depth.md)。其余小维数尚未完全分类，\(d=3,4\) 的合法循环标签和原非循环二十三维构造仍然有效。原分段证明详见 [cyclic-cubic-moment.md](../work/cyclic-cubic-moment.md)。

### 树的零损失与圈修正

令 \(H_{\rm cov}=\{x:\ell_x<d_x\}\)，并令 \(b_H(f,h)\) 按缺口统计同时含 \(f,h\) 的不精确支持数，相同支持重复计入。记 \(M_H\) 为该权重的最大树值，\(Q_H=\sum_{H_{\rm cov}}(d_x-1)\)。则

\[
D_H=Q_H-M_H=\min_T\sum_{x\in H_{\rm cov}}
\bigl(\operatorname{comp}(T[C(x)])-1\bigr).
\]

因此 \(D_H=0\) 当且仅当存在一棵完整树恢复精确重叠 \(O\)；\(D_H>0\) 当且仅当所有树都有严格损失。后者并不表示所有树的证书都为负。对 \(t\ge4\)，最优截断损失满足

\[
\left\lceil\frac{D_H}{t-2}\right\rceil
\le\min_T(O-\Phi(T))\le D_H.
\]

无回溯叶消去也精确判定同时连通性。真实例 \(S_{89}\) 的缺口 513、833、629 分别有大小 5、5、7 的不精确支持，三者两两相交而总交为空，违反树连通集的 Helly 性。它给出任何树均有损失的三支持证书；相同支持的另一个缺口可能局部精确，故不能省略逐缺口条件。

允许图为 cactus 时，每条完整落在支持内的圈都需减去一次共同交，边数减圈数后恢复 \(d_x-\operatorname{comp}\)，得到合法的圈证书。跨全部 PF 的单圈只需减全 PF 共同交；type 为四时四边形精确恢复 \(O\)。这仍没有证明恢复值足以抵消 Wilf 常数项。\(S_{89}\) 的指定升序圈给出证书 345，\(S_{181}\) 给出 703；均未优化所有圈序。

有限路线在 872 个不同半群中，对既定条件选出的 25 个 type 至多六实例穷尽 19,805 棵树，全部有零最优损失；其他低 type 例多由旧证书预筛，没有全部做树优化。高 type 后处理的首例 \(S_{72}=\langle72,136,137,145\rangle\) 有 \(W=352\)、\(D_H=163\)，保存树证书为 213。令 \(A_{\rm cov}=W-O\) 为覆盖恒等式中的常数项，一般损失下界给出最优完整树证书区间

\[
306\le A_{\rm cov}+\max_T\Phi(T)\le339.
\]

这里下端已由本批最佳星树从 213 提高到 306。它显示严格损失并保持正证书，没有给出精确最优值，也没有找到所有树证书均为负的实例。两种成员实现独立重构 \(S_{89}\) 与 \(S_{72}\) 的全部不精确支持，结果一致。完整证明与证据范围见 [cover-connectivity.md](../work/cover-connectivity.md)、[optimized-cover-boundary.md](../work/optimized-cover-boundary.md)、[review-cover-connectivity.md](../work/review-cover-connectivity.md)。

## 一般问题的精确缺口

取除 \(m\) 外的最小生成元 \(\lambda_1,\ldots,\lambda_d\)，其中 \(d=e-1\)。各 Apéry 元素的字典序最小分解形成大小为 \(m\) 的下闭集 \(B\)。记 \(T_i(x)\) 为第 \(i\) 方向的纤维顶端，\(M=\max_{x\in B}\lambda\cdot x\)，并定义

\[
D=\sum_{i,x}(M-\lambda\cdot T_i(x)),
\quad R=\sum_{i,x}[M-\lambda\cdot T_i(x)]_m,
\quad K=\sum_{i,x}\left\lfloor\frac{M-\lambda\cdot T_i(x)}m\right\rfloor.
\]

完整推导见 [`apery-route.md`](../work/apery-route.md)。两条独立路线一致得到

\[
D=R+mK,
\qquad
e|L|-c=\frac Dm-\frac{(d-1)(m-1)}2.
\]

所以仅证明 \(D\ge0\) 不够，尚需定量下界 \(D\ge(d-1)m(m-1)/2\)。若令

\[
H=\frac{(d-1)m(m-1)/2-R}{m}\in\mathbb Z,
\]

则精确目标是 \(K\ge H\)。单独证明 \(R\) 达标是一种更强的充分条件；允许非负商项参与补偿，才保留了全部原问题的信息。

## 二次形状与高次误差

如果 \(B\) 仅含原点、全部单位向量以及部分二次单项式，则对任意循环双射标签和任意目标 \(r\)，均有 \(R(B,r)\ge Q\)。因此此类真实半群直接满足 Wilf，无需整数层数补偿。这个次数界不要求 \(c\le2m\)，也没有给全部高次形状设置任何限制。

证明把二次单项式视为允许自环的边。记 \(f_y=[r-\phi(y)]_m\)，每条边的整数误差为

\[
k_{ij}=\frac{f_{e_i}+f_{e_j}-r-f_{e_i+e_j}}m\in\{-1,0,1\}.
\]

顶端重数的精确求和给出 \(H=r-(m-1)+\sum k_{ij}\)。每条正误差边都有 \(u_i,u_j>r\)，且其普通整数和处于 \([2r+2,m+r]\)。所选二次点标签互异，故这些和互异；区间只有 \(m-1-r\) 个整数，立即得到 \(H\le0\)。完整证明已独立审核，包括自环、空二次层与全部目标端点。

对一般次数，定义

\[
\Gamma_z=\frac{\sum_{i:z_i>0}z_i f_{z-e_i}-(|z|_1-1)f_z-r}{m}\in\mathbb Z.
\]

已证明 \(|\Gamma_z|\le |z|_1-1\)，并有统一恒等式及上界

\[
H=r-(m-1)+\sum_{|z|_1\ge2}\Gamma_z,
\qquad H\le J(B):=\sum_{|z|_1\ge3}(|z|_1-1).
\]

因此 \(C\ge J\) 是有效充分条件，但它不是普遍性质。已经找到三次形状

\[
B=\{(0,y,z):y+z\le3\}\cup\{(1,0,0),(2,0,0),(1,0,1)\},
\quad m=13,\quad C=6,\quad J=8.
\]

它由真实半群 \(\langle13,14,16,17\rangle\) 实现，坐标递推也仅为 \(L_B=6<J\)，但实际 \(K=W=17\)。取同一形状的另一组真实成本 \((27,16,17)\)，得到 \(\langle13,16,17,27\rangle\)，此时连真实整数商总和都只有 \(K=7<J=8\)，实际 \(H=-3\)、\(W=10\)。因此不能要求几何、递推或最终商项普遍支付 \(J\)；它只是把真实误差逐项放宽所得的上界。完整证书见 [`cubic-bound.md`](../work/cubic-bound.md)，一般恒等式见 [`quadratic-apery.md`](../work/quadratic-apery.md)。

独立路线另给出 \(\langle20,24,39,43\rangle\) 的四次实例 \(C=19<J=26\)，以及无限族 \(\langle n^2-1,n^2,n^2+n-1\rangle\)、\(n\ge4\)，其方盒删角形状满足 \(C-J=-n^2+4n-1<0\)。这些同样没有违反 \(C\ge H\) 或 Wilf。推导、一般恒等式的独立重算及有限核验见 [`higher-degree-bound.md`](../work/higher-degree-bound.md)。

## 相关进位与三次小维定理

任取非平凡分裂 \(z=x+y\)，定义

\[
\kappa_r(x,y)=\frac{f_r(x)+f_r(y)-f_r(z)-r}{m}\in\{-1,0,1\}.
\]

对每个次数至少二的 \(z\)，选取使 \(\kappa\) 最大的分裂，并令 \(\delta_z=\Gamma_z-\max\kappa\)。所有选定正进位，无论点的次数，都单射到同一区间 \([2r+2,m+r]\)，位置为 \(m+r-f_r(z)\)。若 \(P,N\) 分别是选定正、负进位数，\(U=m-1-r-P\ge0\)，则

\[
\boxed{H=\sum_{|z|\ge3}\delta_z-U-N,\qquad
H\le J'(B):=\sum_{|z|\ge3}(|z|-2).}
\]

这比 \(J\) 每个高次点少一。更关键的是保留了移位递推

\[
\Gamma_z^r-\kappa_r(x,y)
=\Gamma_x^{[r-\phi(y)]_m}+\Gamma_y^{[r-\phi(x)]_m}.
\]

递推到单位叶子可以精确分解每个误差，但不同子节点的目标不同，不能直接共用一份区间预算。恒等式及其单位分裂版本的完整证明、两个解释性实例与独立全目标核验见 [`correlated-carry.md`](../work/correlated-carry.md)。

改进后的粗界仍不能普遍由 \(C\) 支付。对每个 \(n\ge8\)，真实族

\[
S_n=\langle5n-3,6n-4,6n-3\rangle
\]

有 \(C=(5n^2-15n+36)/2\)、\(J'=(5n^2-11n+8)/2\)，所以 \(J'-C=2n-14>0\)。该族全部目标反而满足已证二维定理 \(H\le0\)，实际 \(W=3n^2-n+7>0\)。证明与全部极小禁点的严格减权证书见 [`shifted-boundary.md`](../work/shifted-boundary.md)。这否定 \(C\ge J'\) 的普遍性，没有否定实际补偿目标。

当最大总次数至多三时，\(J'=t\) 恰为三次点数。对 \(2\le d\le3\)，完整枚举全部二次层及允许的三次层，得到恰好十八个 \(C<t\) 坐标置换类。十五类违反差集注入 \(A+D\subseteq B\Rightarrow |A-D|\le m\)，剩余三个分别被十七阶群碰撞、十八阶群的二阶商、十八阶群的三阶商排除。因此同阶有限阿贝尔群的完整代表集均有 \(C\ge t\)，真实 Apéry 应用得到

\[
\boxed{e\le4,\quad\max_{z\in B}|z|\le3
\quad\Longrightarrow\quad W=K-H\ge C-H\ge0.}
\]

其中 \(e\le2\) 使用已有证明；新增的非平凡覆盖是 \(e=4\) 三次形状。分类有限，但没有限制生成元权重、conductor 或 genus。两套排除检查共用形状生成辅助程序，十八个点集已精确逐集合比对；独立审核另以全部点集子集和直接定义重建出同一分类。证明包含有限分类步骤，不声称为纯解析的全部维数定理。全部证书与独立审查见 [`cubic-packing.md`](../work/cubic-packing.md)、[`review-cubic-packing.md`](../work/review-cubic-packing.md)。

## 跨目标消去与纤维压缩

记 \(\varepsilon_x(a)=\mathbf1_{\{f_r(a)<[\phi(x)]_m\}}\)。移位进位可以写成两个指示量之差

\[
\kappa(a;x,y)=\varepsilon_x(a)-\varepsilon_x(a+y)
=\varepsilon_y(a)-\varepsilon_y(a+x).
\]

因此固定一个被分离子项后，沿整数格路径可以跨根点、跨目标望远镜消去。对固定坐标顺序的完整分解树，全部 \(\sum_z\Gamma_z\) 还能精确压成原集合每条纤维的端点区间计数 \(\sum\Psi\)；每条纤维的剩余项同号，绝对值不超过纤维最大坐标。切片时，残数总和与几何容量也各有精确递推，但子集须保留规定的环境坐标，且其标签通常不完整，不能直接套用完整代表集的预算。

两个真实两生成元无限族说明丢项不能补救：在 \(\langle m,2m-1\rangle\)、\(m\ge4\) 中，\(C=K=H=0\)，却有 \(\sum\delta=U=m-3\)；即使允许全部二分，未用位置 \(U\) 仍不可删。在 \(\langle2t+1,4t\rangle\)、\(t\ge2\) 中，同样 \(C=K=H=0\)，而只保留正 \(\delta\) 并扣除 \(U,N\) 仍会产生无界错误超额，负误差也不可删。

十四点实际例进一步说明容量需要跨方向转移：唯一非零的正纤维剩余为 \(1\)，该纤维顶点却为极大点，所在方向没有几何容量；全部 \(C=28\) 来自其他方向。于是同方向逐纤维支付已经失败，一般仍需证明 \(\sum\Psi\le m-1-r+C\)，或使用实际商项 \(K\) 的相应界。证明、反例闭式与定向核验见 [`carry-allocation.md`](../work/carry-allocation.md)。

### 跨方向运输的精确缺额

把每个纤维顶点的正 \(\Psi\) 项汇总为需求 \(p(t)\)，负 \(\Psi\) 的绝对总量记为 \(n_\Psi\)，另设公共池 \(A=m-1-r+n_\Psi\)。每个满足 \(y+e_i\notin B\) 的原边界方向提供 \(y_i+1\) 份槽，每份有 \(1\le\ell\le h_B(y)\) 层；只允许支付满足 \(y\le t\)、\(\ell\le|t-y|\) 的需求。方向可以改变，祖先和层数限制必须保留。

对下闭 \(D\subseteq B\)，令

\[
C_D^B=\sum_{y\in D}b_B(y)h_D(y),
\qquad
\Delta=\max_{D\text{ 下闭}}\bigl(p(D)-C_D^B\bigr).
\]

槽网络的最小未匹配数恰为 \(\Delta\)，加上公共池后恰为 \(\max(0,\Delta-A)\)。因此所定义的运输模型完全支付，当且仅当 \(\Delta\le A\)。这里始终保留原域的 \(b_B\)，不能换成 \(b_D\)；\(D=B\) 仅恢复 \(H\le C\)，其余子域提出了更强要求。

模标签双射还强制单个坐标极大点的容量。若 \(Z=\{j:t_j=0\}\)、\(M_t=\{i:t+e_i\text{ 是极小禁点}\}\)，则

\[
|M_t|\le|B\cap\mathbb N^Z|,
\qquad
C_{\downarrow t}^B\ge\sum_{i\notin M_t}(t_i+1).
\]

满支撑时右端至少为 \(|t|+d-1-\max_i t_i\)。多个顶点可共享槽，故不能直接相加这些界。十四点型截断无限族已解析满足该运输证书；最初三个指定实例的 63 个整数运输原子也均核验通过，其中 83 点例使用非实际目标 \(r=22\)。最初三个实例的最坏割均为空；本批另以 \(\langle6,8,9\rangle\) 覆盖非空亏损与公共池分支，见前文。精确 Hall 定理见 [`carry-transport.md`](../work/carry-transport.md)，普遍预算仍未知。

## 差集兼容与商群矩

差集注入不仅提供大小约束。当某个已证单射集 \(X\) 恰有 \(m\) 个点时，它与 \(B\) 都遍历群标签，因此向量总和之差 \(s(X)-s(B)\) 必落入 \(\ker\phi\)。把这些关系连同 \(m\mathbb Z^d\) 和 \(2s(B)\) 生成的格记为 \(L\)，必有

\[
\boxed{L\subseteq\ker\phi,\qquad
m\mid[\mathbb Z^d:L],\qquad L\cap(B-B)=\{0\}.}
\]

若目标为循环群，还要求 \(\mathbb Z^d/L\) 的最大 Smith 因子为 \(m\)。已知核关系可以扩展强制分离图；其饱和点集和保留实际同余配对的 Hall 紧集，又产生新的核关系。这一归纳没有假设未知的标签存在，也没有声称对所有非法形状完备。两个十八点例外均得到显式整数结合，强迫 \(2e_x\in L\)，与 \(0,2e_x\in B\) 矛盾，统一了此前的分别排除。

同一路线还给出全部单位差集的精确多仿射约束，以及无限形状族

\[
B_d=\{x\in\mathbb N^d:|x|\le3,\ x_1x_2=0\},\quad d\ge4
\]

的统一排除：虽然四维时 \((m,C,t)=(30,10,16)\)，但可构造 \(32>30\) 的差集；一般差集超额为 \(2+d(d+1)(d-4)/3>0\)。证明及证书见 [`packing-allocation.md`](../work/packing-allocation.md)。它没有证明全维 \(C\ge t\)。

另外，任取素数 \(p\mid m\)、\(q=m/p\)，合法有限阿贝尔群标签必有某个非零商方向 \(v\in\mathbb F_p^d\)，满足

\[
\sum_{x\in B}(v\cdot x)^k
=q\sum_{a\in\mathbb F_p}a^k
\qquad(1\le k\le p-1).
\]

这些全部模矩等价于每个商标签频数模 \(p\) 都为 \(q\)。当 \(q<p\) 时，非负性与总数使它们进一步等价于精确均匀频数；\(q\ge p\) 时不能这样推断。对十七点例，一、二阶矩直接给出轴标签与三次点碰撞；十八点例还需最后的精确纤维计数。矩约束与核格互补，但尚未统一控制 \(V\)、\(C-H\) 或 \(K-H\)。完整推导见 [`quotient-moment.md`](../work/quotient-moment.md)。

### 高维非循环边界

任意有限阿贝尔群版本的全维三次条件 \(C\ge t\)，以及取整排序条件 \(C\ge\lfloor(Q-R_{\rm sort})/m\rfloor\)，均已被严格否定。取

\[
B=\{x\in\{0,1\}^{23}:|x|\le3\},
\qquad |B|=2048.
\]

以 \(T^i\bmod(T^{11}+T^9+T^7+T^6+T^5+T+1)\)、\(0\le i\le22\) 为轴标签，在商环的加法群 \(\mathbb F_2^{11}\) 中，这 2048 个点恰好遍历全部标签。完整标签与独立多项式计算均已核验，且

\[
C=1104<1771=t,
\qquad
\left\lfloor\frac{Q-R_{\rm sort}}{2048}\right\rfloor=1636>C.
\]

这个布尔形状还自动通过全部单个 Minkowski 差集基数测试：若 \(A+D\subseteq B\)，逐坐标反射给出 \(|A-D|=|A+D|\le|B|\)。因此仅靠这类测试不能排除它，也不能证明已被该构造否定的阿贝尔群加强式。

同一形状却不可能完整标记循环群 \(\mathbb Z/2048\mathbb Z\)。假设循环轴标签为 \(u_i\)，记 \(P_k=\sum_i u_i^k\)。前七阶子集和矩逐阶强制 \(64\mid P_k\)，第八阶强制 \(32\mid P_8\)。但 \(P_8\bmod32\) 等于奇数标签数，后者最多为 23，故全部标签为偶数，违背满射。证明对分母先乘六整数化，再使用整除性，未把偶数当作模数下的单位。

因此非循环反例不能成为真实 Apéry 反例，循环群专属的两项候选仍未判定。后续必须使用循环群或更具体的半群结构；不能把三维的阿贝尔群定理外推到全维。完整构造、八阶矩证明及独立复核见 [`cubic-shadow.md`](../work/cubic-shadow.md)、[`review-cubic-shadow.md`](../work/review-cubic-shadow.md)。

## 固定 multiplicity 的有限约化

令 \(h=\max_{x\in B}|x|_1\)、\(\Lambda=\max_i\lambda_i\)。已证明所有全轴非单纯形下闭集都满足锐界

\[
D\ge\frac\Lambda2\ge\frac{M}{2h},
\qquad h\le m-e+1.
\]

完整单纯形在维数、次数均至少 2 时不能成为同阶有限阿贝尔群的完整代表系。因此对 \(3\le e<m\) 的真实 Apéry 集，上述界均适用。令 \(Q=(e-2)m(m-1)/2\)，由反例必有整数余量 \(W\le-1\)，得到

\[
\boxed{c\le2(Q-m)(m-e+1)-m+1.}
\]

端点 \(e=2\) 与 \(e=m\) 已分别覆盖。固定 \(m\) 后只剩有限个 \(e\)、conductor 和 Kunz 整数向量；本轮未枚举这些窗口，且窗口随 \(m\) 增长，故它不是跨全部半群的有限验证。锐常数 \(1/2\) 不能统一增大：真实族 \(\langle4,4k+1,8k+3\rangle\) 的 \(D/\Lambda\to1/2\)。完整推导及边界见 [`deformation-sharpness.md`](../work/deformation-sharpness.md)。

## 已否定的加强

### 实际最大元残数

真实最大性不能保证纯残数下界。最小的本轮已存证书为

\[
S=\langle14,22,23,57,61,62,63\rangle,
\qquad (m,e,c,g,|L|,W)=(14,7,56,43,13,35).
\]

其标准下闭集是二维总度至多 3 的十点单纯形加四个独立单位向量。唯一实际最大权为 \(M=69\)，全部最短路外边界条件严格成立，但

\[
R=441<455=Q,\qquad H=1,\qquad K=36.
\]

对每个 \(t\ge4\)，族 \(m=3t+2\)、\(S_t=\langle m,5t+2,5t+3\rangle\cup[4m,\infty)\) 都有实际 \(R-Q=-m\)、\(H=1\)、\(W=27t-73>0\)。又以十四点半群为基，任取 \(q\ge2\)，令

\[
S_q'=qS+(70q+1)\mathbb N.
\]

它具有 \(m'=14q\)、\(e'=8\)、\(H'=q\) 和 \(W'=210q^2-162q>0\)。所以即使固定 \(e=8\)、令 \(e/m\to0\)，残数亏空仍可无界增长。这个族的乘积 Apéry 分解由新增生成元大于基半群最大 Apéry 值保证；不能对任意较小粘合参数不加说明地使用同一 canonical 乘积。

完整构造、独立有限加法闭包重算和审查见 [`maximal-residue-search.md`](../work/maximal-residue-search.md)、[`exposed-target.md`](../work/exposed-target.md)、[`review-maximal-residue.md`](../work/review-maximal-residue.md)。这些全部是充分条件的反例，**没有违反 Wilf**。

### 并发研究的五生成元族

同步前，远端并发提交 `fddcbab90a639ad9a1894be9708240bf87497974` 独立加入了另一种形状。对每个整数 \(n\ge13\)，令

\[
m=5n+8,\qquad
A_n=\langle m,m+1,12n+21,22n+36,nm-1\rangle.
\]

它具有 \(e=5\)、唯一的 Apéry 分解以及唯一实际最大点 \((n-5,4,0,0)\)，并满足

\[
M=5n^2+32n+39,\qquad
R=\frac{3m(m-1)}2-m,\qquad H=1,
\]

\[
K=\frac{15n^2+41n-482}{2},\qquad
W=\frac{15n^2+41n-484}{2}>0.
\]

首个参数成员为 \(A_{13}=\langle73,74,177,322,948\rangle\)，有 \(R=7811<7884\)、\((c,g,|L|,K,W)=(1228,724,504,1293,1292)\)。原证明给出全部 15 个极小禁点的严格减权证书、残数区间划分与解析求和；这三个原始文件保持不变：[`maximal-residue-counterexample.md`](../work/maximal-residue-counterexample.md)、[`check_maximal_residue.py`](../work/check_maximal_residue.py)、[`maximal-residue-verification.json`](../work/maximal-residue-verification.json)。原提交已验证 \(13\le n\le80\) 及 \(n=123,1000\)，共 70 例；这些是并发提交的记录，不能误报为本分支重新运行了同一批。

与本地 gluing 定理合并，还得到更低固定生成元数的放大族。对 \(q\ge2\)，取

\[
\widehat S_q=qA_{13}+(657q+1)\mathbb N.
\]

新增生成元满足 \(657q+1=9q\cdot73+1>1300=M(A_{13})\)，且大于其 conductor，故全部 gluing 前提成立。于是

\[
\boxed{m(\widehat S_q)=73q,\quad e(\widehat S_q)=6,\quad H=q,\quad
W=1314q^2+482q>0.}
\]

因此固定 \(e=6\) 也可使实际残数缺额无界增长。并发证明的独立复核、排序补偿检查及这一组合推论见 [`review-concurrent-family.md`](../work/review-concurrent-family.md)。原五生成元全族也已有统一补偿：仅沿第一坐标轴就给出 \(C\ge(n+2)(n+3)>Q/m\)，因而其全部标签目标均满足 \(C>H\)。这提供了另一种已覆盖形状，不是补偿候选的反例。

### 任意目标残数

“对所有目标残数 \(r\)，以 \([r-\lambda\cdot T_i(x)]_m\) 求和都达到所需下界”是假的。即使 \(B\) 由实际 Apéry 最短路得到，也不能去掉目标来自真实最大元这一限制。

取 \(m=83\)、\(\lambda=(558,580,823,161,817,559)\)，由这组成本构建 canonical 下闭代表，有

\[
R(22)=16932<17015.
\]

真实最大元为 \(M=2320\equiv79\pmod{83}\)，且 \(R(79)=22659\)。对应半群

\[
S=\langle83,161,558,559,580,817,823\rangle
\]

满足 \((e,c,g,|L|,W)=(7,2238,1309,929,4265)\)。失败残数 22 的代表点不可能成为任何正权线性函数的最大点，已有三点凸组合证书。完整点集、生成元重构、逐方向和与快速回放见 [`modular-adversary.md`](../work/modular-adversary.md) 和 [`modular-proof.md`](../work/modular-proof.md)。这个旧例不决定实际最大元版本；上节的新例已经否定后者。

### 覆盖证书的组合

“最大权树与全局最大覆盖重数给出的两个下界至少一个总能闭合”也是假的。确切样本为

\[
S=\langle89,169,170,179\rangle,
\qquad W=515,\quad W_{\rm tree}=-17,\quad W_{\rm pair}=-1852.
\]

独立加法可达重构及另一种最大权树算法确认这些值，详见 [`pair-cover-boundary.md`](../work/pair-cover-boundary.md)。这保留了原充分条件，否定了其普遍适用性；继续此路线必须控制树外的交集或局部重数，不能依赖小 genus 的高覆盖率。

后续的交理想局部递归与逐缺口补偿已恢复这个样本，新证书下界为 \(172\)。它增加了原两界没有保留的局部信息，因而不改变上述旧候选确已失效的事实；其证明和仍未闭合的范围见下文。

## 已证明的整数层数补偿

对 \(y\in B\)，定义

\[
b(y)=\sum_{i:y+e_i\notin B}(y_i+1),
\qquad h^\uparrow(y)=\max_{z\in B,\ z\ge y}|z-y|_1.
\]

每个非 \(m\) 最小生成元至少为 \(m+1\)，所以

\[
K\ge C:=\sum_y b(y)h^\uparrow(y).
\]

沿坐标邻边保留模回绕可得到更强递推界；再扩为全 Apéry 加法图，使用实际生成元整数商，就将舍弃误差精确定位为可达 pseudo-Frobenius 元素的 \(\lfloor(F-f)/m\rfloor\)。这给出一串有效的充分条件，并未证明其中某条自动对所有半群成立。

对于上节全部 \(S_t\)，解析地有 \(C=7(m-10)\)、\(K=9(m-10)\)、\(H=1\)。故基础几何界已经补足残数亏空，递推还精确恢复其 Wilf 余量。详见 [`carry-bound.md`](../work/carry-bound.md)。

进一步把 \(b(y)\) 降序排列为 \(b_0,\ldots,b_{m-1}\)，得到标签无关的排序证书

\[
R_{\min}(B)=\sum_{j=0}^{m-1}j b_j,
\qquad R_{\min}(B)+mC\ge Q\ \Longrightarrow\ C\ge H(r)\quad\forall r.
\]

此证书完整覆盖任意二维总度单纯形加至少一个独立轴点；全目标 \(C\) 条件还在所述 gluing 构造下保持成立。因此现有残数反例形状及其 gluing 后代已解析排除，继续放大这些族不能区分一般补偿候选。零补偿 \(C=0\) 的合法形状也已全部处理。证明见 [`carry-adversary.md`](../work/carry-adversary.md) 和 [`carry-geometry.md`](../work/carry-geometry.md)。一般需要证明的依然是 \(K\ge H\)。

后续找到真实半群 \(\langle19,39,41,50,52,53\rangle\)，其二次形状满足 \(R_{\min}=604\)、\(C=4\)、\(Q=684\)，从而 \(R_{\min}+mC-Q=-4\)。这否定了未经取整排序条件的普遍性；半群实际 \(W=32\)，并不违反 Wilf。因为 \(H\) 为整数，正确的更强证书是

\[
\boxed{C\ge\left\lfloor\frac{Q-R_{\min}}m\right\rfloor\ \Longrightarrow\ C\ge H(r)\quad\forall r.}
\]

十九点例的取整阈值恰为 \(4=C\)，因此仍通过此证书。任何几何补偿反例的形状必须先达到 \(R_{\min}+m(C+1)\le Q\)，仅看原始排序余量为负不够。完整真实 Apéry 重构与独立审查见 [`quadratic-cyclic-scan.md`](../work/quadratic-cyclic-scan.md)、[`sorting-geometry.md`](../work/sorting-geometry.md)。

进一步令 \(V=\sum_{\{x,y\}\subseteq B}|b(x)-b(y)|\)，已证明取整筛选失败等价于 \(V\ge m(m+1+2C)\)，且 \(V=\sum_{j\ge1}n_j(m-n_j)\)、\(n_j=|\{y:b(y)\ge j\}|\)。\(C=1\) 的全轴形状完整分类为二维单纯形加一个纯轴后继；合法群标签只留下四点形状，它通过取整证书。因此取整反例若存在必须有 \(C\ge2\)。核心外混合点还能给出更强差集约束，见 [`rounded-geometry.md`](../work/rounded-geometry.md)。一般取整证书的普遍性仍未知。

## 最大生成元模数的候选

令 \(a\) 为任意一个最小生成元，其他生成元为 \(\lambda_1,\ldots,\lambda_d\)，仍有 \(d=e-1\)。用预先固定、平移相容的分解次序构造 \(B_a\)，定义模 \(a\) 的 \(D_a,R_a,K_a\)。则

\[
M_a=c+a-1,\qquad
W=\frac{D_a}{a}-\frac{(d-1)(a-1)}2
=K_a-H_a,\qquad
H_a=\frac{Q_a-R_a}{a},
\quad Q_a=\frac{(d-1)a(a-1)}2.
\]

这对任意最小生成元成立。若 \(a\) 是最大的那个，则每个 \(\lambda_i<a\)，令 \(f_y=[M_a-\lambda\cdot y]_a\)，定义本节的回绕计数

\[
U_a=\sum_{y\in B_a}\sum_i
y_i\mathbf1_{\{f_y\ge a-\lambda_i\}}.
\]

精确换序给出

\[
\boxed{R_a-Q_a=a(U_a-g),\qquad
H_a=g-U_a,\qquad K_a=d|L|-U_a.}
\]

因而最大模数的纯残数候选等价于 \(U_a\ge g\)。这里的 \(U_a\) 与前文未用正进位位置 \(U\) 是不同计数。在预先固定的默认升序 lex 下，该候选及“至少存在一个最小生成元模数满足 \(R_a\ge Q_a\)”的更弱候选均未判定；要求所有坐标次序成立又是更强版本。若改为所有单项式序或所有下闭截面，第十三批的真实反例已否定相应普遍断言，第十四批则证明那两族的默认升序余量为正。

最大生成元的最小性给出 \(a\notin\langle\lambda_1,\ldots,\lambda_d\rangle\)、互补 Apéry 值之和至少 \(2a\) 和 \(a\ge2e-1\)。这些额外限制尚未推出所需计数下界。旧 \(K\ge C\) 不能直接迁移：\(\langle3,4,5\rangle\) 取 \(a=5\) 时 \(K_a=0<C=2\)。\(H_a\) 也不随生成元模数单调下降。

无限等号族 \(S=m\mathbb N\cup[km,\infty)\)、\(m\ge2,k\ge1\)，在最大模数 \(a=(k+1)m-1\) 下有 \(K_a=H_a=0\)。两阶段定向 gluing 检查完成 \(1300+2848\) 次 canonical 评估，未找到 \(H_a>0\)；次数含坐标次序和重复半群。另有 \(\langle8,10,12,14,15\rangle\) 满足 \(U_a=g=13\)、\(K_a=W=23>0\)，故候选取等号不迫使 Wilf 取等号。完整证明、量词说明、三例独立有限闭包重构与计算范围见 [`generator-modulus.md`](../work/generator-modulus.md)。

### 层结构与分解兼容性

对每个正阈值 \(\theta=c-ja\)、\(j\in\mathbb N\)，令 \(N_\theta=\#\{y\in B_a:\lambda\cdot y<\theta\}\)、\(B_\theta=\sum_{\lambda\cdot y<\theta}b(y)\)、\(\ell_\theta=\min(a,\theta)\)。加权回绕和缺口数有精确层分解

\[
U_a=\sum_\theta(dN_\theta-B_\theta),\qquad
g=\sum_\theta(\ell_\theta-N_\theta),\qquad
U_a-g=\sum_\theta(eN_\theta-B_\theta-\ell_\theta).
\]

已证明任意 \(d\ge2\) 维的混合进位族满足候选。取 \(L_i\ge2\)、\(q=L_d\ge3\)、\(\beta_i=\prod_{j<i}L_j\)、\(B_0=\beta_d\)，以及 \(a=qB_0-1\)、\(\lambda_i=a-\beta_i\)。这些生成元均最小，Apéry 形状是边长 \(L_i\) 的方盒删去最高角，每个分解唯一。若 \(h_0=\sum_{i<d}(L_i-1)\)，则

\[
U_a-g=B_0-h_0-1\ge0
\]

对全部次序成立。固定四生成元子族

\[
S_t=\langle4t-1,4t+1,4t+2,4t+3\rangle,\qquad t\ge2,
\]

有 \(U_a-g=1\)，但在 \(\theta=a+5\) 层的余量为 \(9-4t\to-\infty\)（\(t\ge3\)）。因此即使分解唯一，也必须跨层补偿。详见 [`max-modulus-structure.md`](../work/max-modulus-structure.md)。

分解选择也不能逐个独立松弛。对

\[
S_q=\langle4q,5q,6q,7q,7q+1\rangle,\qquad q\ge2,
\]

若在每个实际 Apéry 值上分别最小化回绕成本，忽略共同下闭截面要求，则得到

\[
U_{\rm ind}=2q^2+3q-1-\left\lfloor\frac{q+2}{4}\right\rfloor,
\qquad
g-U_{\rm ind}
=\frac{3q^2-7q+2}{2}+\left\lfloor\frac{q+2}{4}\right\rfloor
\longrightarrow\infty.
\]

最小实例 \(q=2\) 有 \(U_{\rm ind}=12<g=13\)，但全部 28 个下闭截面都满足 \(U_a\ge13\)。要在值 32 上选用零成本分解 \(4\cdot8\)，就必须同时在值 24 上选用 \(3\cdot8\)，其增加的成本抵消了独立优化所得节省。24 个坐标次序只产生其中 13 个不同 lex 截面；没有把其余截面断言为不可能由任何单项式次序得到。无限族公式、完整小例分类和独立复核见 [`factorization-coherence.md`](../work/factorization-coherence.md)、[`review-factorization-coherence.md`](../work/review-factorization-coherence.md)。

另一次固定预算、排除其余生成元公因数大于一的定向检查完成 30,526 次 canonical 评估，约 26.003 CPU 秒，未找到 \(H_a>0\)。保存例 \(\langle40,45,46,47\rangle\) 有 \(U_a=g=167\)、\(K_a=W=202\)，经独立成员闭包与纤维重构核验。统计包含重复半群和不同次序，见 [`max-modulus-adversary.md`](../work/max-modulus-adversary.md)；不能据此判定一般候选。

## 终点残余与缺口覆盖

对 \(S\ne\mathbb N\)，记全 Apéry 图的精确商权递推为 \(L_q^A\)，其未捕获项为 \(T=K-L_q^A\)。令 \(k_w=\lfloor(M-w)/m\rfloor\)、\(f_*\) 为最小 pseudo-Frobenius 元素、\(h_*=\lfloor(F-f_*)/m\rfloor\)，并令 \(n_f=|S\cap[0,f]|\)、\(n=|L|\)。独立证明得到锐界

\[
\boxed{0\le T\le d\sum_{w\in\operatorname{Ap}(S,m)}\min(k_w,h_*)
\le d\max_f(n-n_f)\le d\sum_f(n-n_f).}
\]

它来自 \(T\) 对可达终点最小层数的精确加权和，以及按纤维顶端重新计数。固定 \(d\ge2\) 的真实族 \(m=u+d\)、\(S=\langle m,2m+1\rangle\cup[(2u+1)m,\infty)\) 满足 \(T=du+1\)、最大及总尾损均为 \(u+1\)，故比例趋于 \(d\)，常数不能降低。

另以 \(a_r\) 表示剩余类 \(r\) 的 Apéry 元素，对终点 \(z=f+m\) 定义

\[
\eta(w,z)=\frac{a_{[z-w]_m}-(z-w)}m\ge0.
\]

它为零当且仅当全图可达。若 \(q_w=\lfloor w/m\rfloor\)，缺口 \(w-jm\) 被 \(f\) 覆盖当且仅当 \(j>\eta(w,z)\)，从而完整重叠为

\[
O=\sum_w\left(\sum_z(q_w-\eta(w,z))_+-q_w\right).
\]

上述尖锐族的零偏移重叠为零，遗漏项却为 \((d-1)u^2\)，与 \(T\) 的比值无界。仅使用终点可达性会丢失这部分计数。另一方面，\(T\) 的锐上界方向不提供 Wilf 在 \(L_q^A<H\) 时所需的下界；不能据此声称一般补偿完成。证明、反向界失败样本和独立复核见 [`terminal-carry.md`](../work/terminal-carry.md)、[`review-terminal-carry.md`](../work/review-terminal-carry.md)。

## 局部覆盖与树补偿

对每个缺口 \(x\)，令 \(C(x)=\{f\in\operatorname{PF}:f-x\in S\}\)、\(d(x)=|C(x)|\)，并令 \(P_x\) 为使 \(x+p\) 仍是缺口的最小生成元集合。非极大缺口满足精确并集 \(C(x)=\bigcup_{p\in P_x}C(x+p)\)。设 \(a_r\) 为模 \(m\) 的 Apéry 元素，对非空生成元子集 \(Q\) 定义

\[
v_r(Q)=\max_{p\in Q}(p+a_{[r-p]_m}).
\]

这是交理想 \(\bigcap_{p\in Q}(p+S)\) 的逐剩余类起点。共同分支覆盖非空，当且仅当某个 \(x+v_r(Q)\) 仍是缺口；两个分支的共同覆盖更精确等于这些未来缺口支持的并。由此从大缺口向小缺口递归，用局部等权预算、二阶 Bonferroni 和局部树上界构造

\[
1\le\ell(x)\le d(x)\le u(x).
\]

这套递归不使用真实的 \(d(x)\) 作为输入。对一棵全局 PF 树 \(T\)，令 \(k_T(x)\) 是其在支持 \(C(x)\) 上的诱导边数，则树与局部下界可以逐缺口合并为

\[
\boxed{O\ge B_T+\sum_{x\in G}\max\{0,\ell(x)-1-k_T(x)\}.}
\]

每个缺口处的两项各自不超过 \(d(x)-1\)，所以这里取较大者有效；不能简单相加两个全局重叠下界。对既有 \(S=\langle89,169,170,179\rangle\)，共 157 个缺口提供额外 \(189\) 的补偿，使树的 Wilf 下界从 \(-17\) 提高到 \(172\)。真实 \(W=515\)，故这个此前失效的组合样本已经恢复。四个固定样本的新下界依次为 \(35,1274,4260,172\)。

新的独立实现先完成全部局部上下界与证书，再构造真实覆盖作审计，复现上述补偿且逐条见证一致。仅知道局部分支交非空仍不够：同一 \(S\) 的缺口 \(1100\) 有两个大小均为二、交为一点的支持，局部权 LP 只能给二，真实并为三。完整交理想计数缩小了损失，但没有统一迫使新证书对所有半群为非负。完整证明与独立审查见 [`local-cover.md`](../work/local-cover.md)、[`review-local-cover.md`](../work/review-local-cover.md)。

### 完整树目标的边界

默认最大旧交集权树的升级证书并不总是非负。新实例

\[
S=\langle181,349,350,363\rangle,
\qquad(c,g,|L|,W)=(4369,2900,1469,1507)
\]

的默认树权为 27578、局部补偿为 329，常数项为 \(-28029\)，故证书为 \(-122\)。删除边 \((4084,4097)\)、加入 \((4032,4368)\) 后，树权降至 27519，补偿升至 562，证书变为 \(52>0\)。这只否定了默认选树策略的普遍成功，既未穷尽所有旧最大权树，也没有否定优化全部树后的证书。独立重构在构造真实覆盖前先完成递归，复现两棵树的全部补偿；见 [`local-cover-boundary.md`](../work/local-cover-boundary.md)、[`review-local-cover-boundary.md`](../work/review-local-cover-boundary.md)。

令 \(\Phi(T)=\sum_x\max\{\ell(x)-1,k_T(x)\}\)，则完整目标的损失精确为

\[
O-\Phi(T)=
\sum_{x\in G}\min\{d(x)-\ell(x),\operatorname{comp}(T[C(x)])-1\}.
\]

只有局部计数不精确且同一支持在树上不连通，才留下误差。\(\Phi\) 是边集上的单调超模函数，故最大化旧线性树权并不等价于最大化它。对 type 至多三，任何树的损失都为零；type 为四时，若 \(w_i\) 统计支持为 \(\operatorname{PF}\setminus\{f_i\}\)、\(\ell=2\) 的缺口，则最优树损失为 \(\min_iw_i\)。

包含上述失败样本的共振族本身已经全部证明 Wilf。对 \(r\ge4\)，令

\[
m=r^2+r-1,\qquad
S_r=\langle m,2m-r,2m-r+1,2m+1\rangle.
\]

显式 Apéry 与 PF 公式给出

\[
c=2r^3-2r+1,\quad
g=\frac{4r^3-7r+3}{3},\quad
W=\frac{2r^3+10r-3}{3}>0.
\]

其中旧非负单集权预算即使用完整局部 LP 和精确子计数，累计损失仍至少为 \((r-5)(r-4)\)，随参数无界。这个结论不能外推成升级后的二阶交计数或优化树证书失败。

另已证明未来极小集合满足 \(Y_x^{\min}(p,q)=(x+\operatorname{Min}_{\preceq_S}((p+S)\cap(q+S)))\cap G\)。其大小在 \(e\le3\) 时至多为 3，却在固定 \(e=5\) 的真实无限族中无界。这排除了只用 embedding dimension 限制交基大小的捷径；基数大不自动造成数值误差大，因为子支持截断与重叠仍可消去误差。全部证明、正误差分解与六组固定核验见 [`cover-loss.md`](../work/cover-loss.md)。

## 计算边界

| 范围 | 本轮实际核验 | 不能据此声称 |
| --- | --- | --- |
| 全部 \(g\le20\) | 93,142 个半群；全部基础恒等式及 Wilf 通过 | 扩大输入论文报告的 genus 100/120 范围 |
| 全部 \(g\le8\) | 156 个半群，与独立 gap 子集枚举逐一一致 | 无界枚举正确性可以省略证明 |
| 两层与稀疏三层 | 4,094 + 4,126 个样本的公式和等号检查 | 更深 conductor 或更宽第一层也已覆盖 |
| 三维下闭集，\(m\le16\) | 198,526 个形状/残数/目标组合；无反例 | 任意残数候选成立；83 点反例已经否定它 |
| 去冗余后的实际半群抽样 | 固定种子 20,000 个，\(m\le260\)、\(4\le d\le12\)；实际最大元残数处无反例 | 穷尽了该参数区域或证明了实际最大元版本 |
| 截断族的定向扫描 | 第 107 个参数三元组即发现十四点实际残数反例；独立生成元与闭包重构通过 | 参数三元组全都代表不同半群，或该例具有全局最小性 |
| 亏损锐界的精确权重实验 | 二维大小至多 30、三维大小至多 10 的全部全轴非单纯形；126,562 个有理权重点 | 有限实验可以代替锐界的独立一般证明 |
| 进位界及显式无限族的程序核查 | 8,162 个随机半群、截断参数 \(t=4,5,6,10,100\) 及粘合参数 \(q=2,3,5,10\) | 随机样本多数无需补偿，不能据其高通过率判定新补偿猜测 |
| 补偿的定向检查 | 5,000 个有效截断输入中有 78 个实际 \(H>0\)，另有 24 个 gluing 实例；\(C\) 和递推均未失败 | 完成整个请求网格、输入全都代表互异半群或一般补偿成立 |
| 二次循环加法基扫描 | 1,241,532 个残数子集，14,704 个加法基；每个基仅取一组明确成本及坐标次序 | 穷尽全部二次 Apéry 成本区域或用有限检查代替二次定理 |
| 二次误差恒等式的独立检查 | 913 个代表选择、8,296 个目标，自环与正误差区间注入全部通过 | 将已证二次结论外推到三次 |
| 原始排序与高次粗界反例 | 十九点排序例、十三点三次例、二十点四次例及十五点删角例均独立重构 | 原始排序失败等于取整排序失败，或 \(C<J\) 等于 \(C<H\) |
| 相关进位的独立全目标核验 | 七组真实权重、258 个目标；14,658 个误差值、24,884 个单位递推与 69,515 个二分递推 | 不同目标的正进位预算可以直接拼接 |
| 三维以内三次形状的完整分类 | 十八个 \(C<t\) 类全部排除；十五份差集证书与三个群计数证书；另有 4,376 个循环系数元组检查 | 将形状定理扩至四维，或称共享枚举实现彼此独立 |
| 改进粗界的无限边界族 | 15 个参数成员核验严格边界、全部残数和闭式；无界族由解析证明覆盖 | \(C<J'\) 意味着 \(C<H\) 或 Wilf 失败 |
| 取整筛选定向搜索 | 两阶段合计 48 秒，325,766 次 canonical 评估，其中 324,592 次含高次点；未找到失败 | 评估均为不同半群，或无反例启发式搜索证明普遍性 |
| 终点偏移与缺口覆盖 | 四个固定例、六个参数例，42,996 次缺口与终点比较；另有独立成员闭包重构 | 终点误差上界足以证明 Wilf 所需下界 |
| 固定循环横截面的替换分量 | 十一个给定源的分量全部穷尽：2,473 个不同带标签点集、17,592 条有向边，无取整或 \(C<H\) 失败 | 所有横截面均可达，或所有替换后形状都已证明成本可实现 |
| 群约束的新证书 | 指定族七个维数检查、两个饱和核格证书、两个独立矩阵证书均通过 | 这些必要条件已足以判定一般群标签或证明一般补偿 |
| 交理想局部覆盖 | 四例共 73,363 个非空交判据；独立成员实现复现 \(S_{89}\) 的全部 157 份补偿见证 | 四例通过意味着新覆盖证书普遍成立 |
| 跨目标消去与切片 | 两个无限族的八个参数例、两个既有真实例及不完整子集诊断；精确式全部通过 | 可以删去未用位置、负误差或仅在同方向支付 |
| 最大生成元模数 | 七个固定半群的 38 个模数，及 \(1300+2848\) 次定向 gluing canonical 核验；约 13.662 秒 | 评估对应互异半群，或最大模数的 \(U_a\ge g\) 已证明 |
| 非循环三次球 | 全部 2048 个标签及 4095 个非零倍式核验；独立长除与完整标签重建通过 | 得到了循环标签或 Wilf 反例；循环排除由八阶矩证明 |
| 原跨方向运输核验 | 最初三个实例的 63 个整数原子全部复核；83 点例目标为 22 | 最初三例覆盖非空最坏割或公共池；新增覆盖见下列新运输固定证书 |
| 最大模数层结构 | 15 个指定实例的唯一分解、层数及混合进位公式通过 | 逐层非负；固定四生成元族已有无界单层亏损 |
| 分解兼容性 | 八个指定族参数、最小例全部 28 个下闭截面及 24 个坐标次序通过 | 独立选择分解有效，或坐标 lex 列表等于全部单项式次序截面 |
| 最大模数定向对抗 | 30,526 次 canonical 评估，约 26.003 CPU 秒；保存等号例独立重构通过 | 评估均为不同半群或已排除所有候选失败 |
| 新局部覆盖边界 | 共振参数检查四例即停止；默认证书 \(-122\)，固定实例一次换边后 \(52\)；搜索及后处理共约 1.903 秒 | 所有旧最大权树失败、所有树失败，或过滤范围被穷尽 |
| 覆盖损失无限族 | 六个固定参数检查 46 个旧权损失点与 17 个排序路径断裂点；约 0.0074 秒 | 旧权损失或交基基数无界意味着升级证书的数值损失无界 |
| 全参数兼容族 | \(q=2,\ldots,5\) 全部截面；65 份无限延拓 Hilbert 证书及周期初值，另有不同容斥实现复核 | 只靠有限参数或稳定计数证明无限族；一般 \(U_a\ge g\) 已证明 |
| 截面次序范围 | 三个指定真实半群的分解、次序与全目标值重构 | 坐标 lex 穷尽单项式次序，或任意下闭截面均来自次序 |
| 循环三次球矩 | 固定前 64 阶系数、\(E_8,E_{16},E_{64}\) 的有理展开与独立 Stirling 递推；\(d=3,4\) 合法边界 | 枚举全部维数或标签；排除 \(s\ge72\) 或所有三次形状 |
| 新运输固定证书 | 六个排列输入重构全部正支持子集与真实割；\(\langle6,8,9\rangle\) 有 \(\Delta=1\le A=4\) | 全部正支持为反链、每个正顶点有槽，或已数值使用负纤维池 |
| 运输定向对抗 | 24,924 个不同带标签点集、1,458,314 个目标分类；其中 3,712 个正目标构造足量流，约 22.505 CPU 秒 | 日程或替换队列穷尽；全部点集都成本可实现；一般运输预算已证明 |
| 完整树有限优化 | 25 个指定低 type 例、19,805 棵树；高 type 首例给出最优值区间，未穷尽其树 | 全部 872 个半群都做完整优化，或找到所有树证书均为负的半群 |
| 覆盖连通与圈 | 四固定例及三个真实 Helly 支持；另独立重构 \(S_{89},S_{72}\) 全部不精确支持 | \(D_H>0\) 等价于负证书，或 cactus 公式适用所有图 |
| 零邻域支付 | 四个指定循环形状含三个真实半群，记录适用的根池和负原子显式匹配；核心约 0.0124 CPU 秒 | 一般 \(Z_{\rm mass}\le A\) 已证明，或十一点例使用实际最大目标 |
| 完整交换无限族 | 八个指定参数与全部闭式；独立审核另复算 169 个既有截面的全目标值 | 局部关系下降保证总收费下降，或真实族违反 \(U_a\ge g\) |
| 兼容截面全目标对抗 | 35 个半群、788 个不同截面，约 0.5028 CPU 秒；该程序的独立成员重构只覆盖保存最小证书 | 穷尽全部截面、单点交换图连通，或已证明一般全目标候选 |
| 树平均 | 三个既有固定半群及五顶点树分布；作者约 0.6203 CPU 秒，另有不同枚举复核 | 均匀边际期望失败等于全部单树失败 |
| Frobenius 星树 | 58 个既有半群、822 个星中心，五例 F 非最佳；主核验与保存例重构约 6.2330 CPU 秒 | 所有中心无负值、F 星普遍非负或最佳星等于最佳树 |
| 固定角色与 Newton | 五组长度八或十六的精确商计数；作者累计约 0.0015 CPU 秒，独立频数生成函数约 0.0081 CPU 秒 | 模十六均匀是完整循环标签，或已把 \(s\le71\) 扩成全参数排除 |
| 短模数通量 | 一个真实半群、模数 119、目标 55 的独立权重 DP 与通量重构，约 0.0011 CPU 秒 | 强通量界失败等于 \(U_a\ge g\) 或 Wilf 失败 |
| 联合零邻域预算 | 同一个九点形状的两个真实 Apéry 实现、四个目标；成员闭包、差集、全部纤维与共同根池匹配，约 0.0096 CPU 秒 | 数值例覆盖 \(H=1\)；它们的 \(H\) 全非正，\(m<5d\) 定理依赖纸面证明 |
| 弱通量与最大模数反例 | 三进制固定两例核验 4385 个原模余数、61386 个新模余数及 117062 个非零坐标前驱，约 0.0372 CPU 秒；四进制两例另约 0.0888 秒 | 默认升序 lex 失败，全部坐标排列已判定，或实际 Wilf 不等式失败 |
| 双中心树 | 三个既有半群的全部 501 个中心对，均精确无改善；主体三次累计 7.491945 CPU 秒，另只读算术 0.000826 秒 | 一般树已经穷尽，所有 501 对的完整流都保存，或真实零改善是普遍定理 |
| 二幂商与提升 | 六份固定系数证书及 \((b,s)=(4,9),(5,13),(6,17),(6,72)\) 四组完整商计数，正式主体 0.013056 CPU 秒，独立证书重算 0.004016 秒；协作另有六次未采样 CPU 的短固定代数 | 已得同阶循环完整标签、无限兼容塔，或已测得全分支精确 CPU 总和 |
| 左 Apéry 加法预算 | 13 个预定半群，成员闭包与剩余最短路重建；全部左右窗口及预算分支，单次主体 0.000660 CPU 秒 | 有限例代替至多一个左分解元素的证明，或附加树误差预算已支付 |
| 第十四批小内部集完整运输 | 两个真实半群、四个预定 presentation；根池、实际原槽、小方形的最大匹配及全部真实割，单次主体 0.014573 CPU 秒 | 固定例具有正 \(H\)，或有限四例可以代替一般额外边界的证明 |
| 默认升序最大模数 | 两族各取 \(d=6\)，重建 107893 个实际 Apéry 类、196651 个非零坐标前驱，单次主体 0.511011 CPU 秒 | 只凭两例推出无限公式、枚举所有次序，或一般默认升序候选成立 |
| 完整循环能量与坐标实现 | 全参数纸面证明与独立审核，没有启动数学计算程序 | 维数界分类所有小维数，或指定截面不可实现等于所有坐标截面都已判定 |
| 两个左 Apéry 分解元素 | 四个新预设半群的全部 Apéry 分解、二项优先分类及全部预算；单次主体 0.000443 CPU 秒 | 四例代替无界定理、至少三个左分解元素已证明，或一般粗界恒非负 |
| 支撑图与新增方形边界 | 一般原槽分配、图匹配和奇循环排除的独立纸审；两个真实边界例的全部极小禁点降权；数学程序零次 | 通道图条件失败就是运输失败，或单点排除覆盖任意多个核心三次点新增 |
| 缺三次点循环稳定性 | 完整谱估计、常数与影子几何的独立纸面证明，数学程序零次 | 二次缺点必要界单独支付全部三次层，或抽象锚点形状已经实现为循环标签 |
| 默认重置缺额 | 三个预设例，全部分解、有限列、连续到达、柱高及完整后缀费用；单次主体 0.000536 CPU 秒 | 交换减费例反驳默认候选，三例证明一般预算，或已核验多个内部坐标的负分量重置 |
| 任意长单一倍数链 | 三个预设半群：两个链分支与一个条件外同值三元重合例；成员闭包、最短路和全部右 Apéry 分解，单次主体 0.000291 CPU 秒 | 三个例代替无界链及参数族证明，或多方向左分解值均已覆盖 |
| 稳定通量与累计重置 | 三个预设输入：一个真正混合减费重置、两个二倍缩放族；完整实际分解、各一个完整尾部周期及两个真实窗口，单次主体 0.001822 CPU 秒 | 一般初始量非负、默认候选已证明，或固定计算覆盖 \(H=\mathbb N\) 与最后两 primitive 互素的全部相位 |
| 全部父对、一般方形边界、两层图匹配与正三次影子 | 四篇完整纸面推导、独立全文复核与明确有限证书，数学程序零次 | 方形基数条件无需内部形状前提、图亏损自动支付，或实际目标十七与十四轴条件等于一般三十一轴定理 |
| 多轴纯幂链与实际和值容量 | 两个预设真实半群，完整左右 Apéry、允许对纤维与共享顶的两种归属；单次主体 0.001034 CPU 秒，设十秒 CPU 硬限 | 两例代替任意轴数、链长的定理，或一般交换森林已支付全部缺额 |
| 默认初始量恒定族 | 仅 \(m=5,10\)，全部有限分解、低点后继、最大模数窗口及后缀成员表；单次主体 0.000533 CPU 秒，设两秒 CPU 硬限 | 初始量一般非负、辅助负值是默认反例，或两例覆盖所有排序 |
| 三分之一密度、方形全部稠密层、末端图预算与循环变分式 | 四篇完整纸面证明及独立全文审查，数学程序零次 | \(e<m/3\)、其他内部形状、一般 \(L_0\ge5\) 或两个循环最大值已统一支付 |
| 第十八批相交左父边、任意星形、三方向三次层与低左元素数 | 全部新增定理及独立审查均为纸面工作，数学程序零次；低维三次端点沿用既有完整分类 | 含两条不交非环父边的一般图已经支付，或本批重新运行了旧形状分类 |
| 第十九批无三角形实际父图、多纯尾与联合支持容量 | 全部新定理、实际无限族及独审均为纸面工作，数学程序零次；四生成元无三角形分支由手工分类与十五点差集闭合 | 一般父图、混合高次层或完整支持下界已普遍非负，或负下界代表 Wilf 反例 |
| 第二十批无四团父图、混合高层、二次后继、棱柱、邻域根容量与 PF 变形 | 七篇新正文与六份审查均为纸面工作，数学程序零次；真实族由完整 Apéry、全部表达及纤维重建证明 | 无四团定理已覆盖一般 \(4\le e\le12\)、任意形式乘积自动实现，或增强容量与补洞归纳已普遍支付 |
| 第二十三批二支撑的完整有限核心 | 纸面统一约化后，两套独立实现覆盖全部 1714 类、九个有理权重证书及十一类的全部 177342 个循环标签三元组；含两次诊断共四次程序，记录 CPU 合计约 2.885803 秒 | 把有限 genus 验证外推为一般定理，删去非单位标签，或仅凭运行完成代替无限到有限的证明 |
| 第二十三批右 primitive、实际轴链、反射边界与完整纤维 | 四篇正文及独立全文审查均为纸面工作，数学程序零次；真实无限族逐参数证明 primitive、Apéry 及全部不变量 | 一般五生成元已证明、Hall 或顶层条件自动成立，图信息松弛即真实半群，或逐点失败即 Wilf 反例 |
| 第二十四批单轴三支撑完整有限核心 | 纸面约化后两实现独立覆盖全部 6857 个负轨道，11 个次数、4809 个盒界、2037 个标签证书；含三次前期诊断共五次数学程序，记录 CPU 合计约 15.355975 秒 | 以有限 genus 验证外推一般定理、删去非单位标签，或把 2163920 个一矩候选称为全部有序三元组 |
| 第二十四批顶层障碍、右轴余量、首次振幅与全部加法关系 | 四篇完整纸面证明及非参与者全文审查，数学程序零次；全部真实族、关系表、严格和零余量端点均逐参数证明 | 一般 Hall 仍可自动成立、六生成元十层窗口已排除、首次局部失败等于完整实际容量失败，或更强关系松弛已经新增 Wilf 覆盖 |
| 第二十五批平面三支撑完整证书 | 全部 1547271 个负轨道，1362062 个实际盒界、185209 个完整标签排除；独立二维域与原点集逐记录重算，另一消元检查 603212188 个一矩候选；含七次诊断共十次数学进程，记录 CPU 合计 90.116693 秒 | 声称独立程序从零生成三维域、忽略非单位标签、将形状当作实际半群，或把 time 包装器退出一写成外层成功退出零 |
| 第二十五批三臂约化、右层数、关系下降、前驱付款与部分进位 | 五篇完整纸面推导及非参与者全文审查，数学程序零次；三臂有限域只由纸面约化，未启动其枚举 | 三正臂域已验证、六生成元余下窗口已排除、反射差支付消去跨界费用，或部分进位最优值新增了 Wilf 覆盖 |
| 第二十六批三正臂完整证书 | 全部 4368626 个负容量轨道；3914680 个实际整数盒界、453946 个循环标签排除；独立重建全部二维域和原三维记录，1382439884 个一矩候选全排除；两次诊断和两次正式数学进程，记录 CPU 合计 51.668734 秒 | 独立程序从零生成三维域、每个标签都是单位，或本类别定理已覆盖一般三维核 |
| 第二十六批整数边界、六层影子、关系反射、盒扩张、二支撑核与唯一五次值 | 六篇纸面正文和非参与者全文审查，数学程序零次；唯一五次推论接入已完成的三臂证书 | 一般六生成元、一般继承关系费用或缺 \((2,2,2)\) 的整个剩余有限域已经支付 |
| 第二十六批极小禁点与论坛关系胞元 | 极小禁点的有限局部实现条件由纸面证明；新回复全文核验，与前批 \(6Q+33\) 完全一致；帖子代码未重跑 | 同一已付胞元的更强最优值新增 Wilf 覆盖，或外部程序计数属于本地本批执行 |
| 第二十七批七生成元窗口、二支撑核共享预算、三表达与二表达块反射 | 四篇完整纸面正文；全部173个编号式、真实无限族与端点重建，数学程序零次；独立全文审查分别记录 | 七生成元唯一右 primitive 窗口或二支撑核新有限域已全部排除、全部逐值反射量非负，或整体反射差支付已消去 Wilf 跨界扣项 |
| 第二十八批七生成元第四层、高层与唯一表达边界 | 三篇完整纸面正文；121个编号式、全部区间与真实96模数证书，数学程序零次；独立全文审查分别记录 | 七生成元剩余五层已全部排除、原唯一域也只有六个边界，或三角进位行严格加强完整唯一表达的全部单位行系统 |
| 第二十九批第九层与纯临界表达 | 两篇完整纸面正文；90个编号式、八个严格二次式、完整分类与原41模数实例，数学程序零次；全文独审记录随稿归档 | 七生成元剩余四层已全部排除、原完整截面自动成为归一化盒，或 conductor 下降自动闭合全纯临界类 |

涉及计算的正式结果附脚本、命令与机器可读输出；纯纸面定理不虚构计算记录。两种覆盖边界搜索合计约 6 秒，截断反例发现约 0.012 秒。关键证书以精确整数、独立加法闭包或有理计算复核；一轮暴露点搜索使用 SciPy 线性规划作为筛选工具，不作为证明。没有重跑输入论文需要大规模集群的范围。证明复核采用独立推导和不同算法；本轮未做 Lean 形式化。

## 接续

最有信息增益的问题仍是半群结构如何强制 \(K\ge H\)。相关分解把问题定位为高次移位误差之和如何受几何层数、未用正进位位置和负进位共同控制；\(C\ge J\)、\(C\ge J'\) 以及第二十一批检验的普遍 \(K\ge J'\) 均已否定，不再要求普遍逐项支付。\(K=C<J'\) 的真实族明确要求保留 \(J'-H\)，仅重组几何与整数层盈余不足。次数至多二、以及 \(d\le3\) 的三次形状已完整覆盖；后续指定 \(H>0\) 证书搜索仍应保持实际实现和取整筛选，不能把旧有限搜索无例视为证明。

第二十批又覆盖全部 \(e\ge13\) 的无四团实际父图；因此可能反例若在此维数范围，必须含 \(K_4\)。一般剩余图仍必须含三角形与两条不交边，并满足 \(m>e(1+\nu_f)\)、\(e<m/3\)、\(n>3q\)。它还必须避开增强共同邻域／PP 阈值，且其 primitive 图有 \(e<2\Delta+3\)。完整增强下界的普遍非负性现已由固定 \(m=13,e=4\) 的真实族否定，不能继续作为一般待证引理；应研究实际三次及更高关系如何支付或替代未强制非 Apéry PD 基权。非左森林仍不能替代非 Apéry 整池。

canonical 路线已支付全部维数的二支撑区域，以及四生成元的任意平面三支撑核和任意非负臂长三臂核。四生成元潜在反例具有三个唯一四次 Apéry 值，并至少具有一个唯一五次值 \(2p_i+2p_j+p_k\)，其 \(2p_i+2p_j\) 因子是唯一左 Apéry 值，原 \(m\ge22\)。缺 \((2,2,2)\) 的下一核类通过共享预算已支付全部 \(m\ge2213\)，留下 \(m\le2212\) 的必要域；非空核的环境增长与原轴投影差另有无界支付子类，该有限域尚未枚举。一般三维核与更高维支撑仍需新预算。原几何、实际权重、\(H=Z-\mathcal X\) 与这些唯一表达关系应联合使用。一般 \(4\le e\le12\) 无四团和含四团区域仍未闭合。实际混合表达的左 \(D<m/e\)、右 \(D-1+1/D<m/e\) 与 canonical 子盒体积继续有效，不能重复领取交叠除子链、向截断更换模数或混用局部模粗界。

最小反例路线应同时使用每个 PF gap 的生成元链与精确变化式。最大 Apéry primitive 的全部 \(e\le5\)、primitive conductor \(c>m\) 的全部 \(e\le6\) 已支付，后者严格为正。七生成元在 \(c>m\) 为 primitive 时，至少两个右 primitive 与唯一右 primitive 的第四、第九至第十三层已严格支付；非正情形只剩 \(5\le q\le8\) 及表内四个原 multiplicity 区间。下一步应联合高次点的共同影子、真实混合除子盒与实际边界质量继续处理该域，不能把逐位置最坏容量视为同时可达。一般六生成元 conductor 非 primitive 及更高维数仍未闭合，非 strong 删除的 \(n+1\) 费用也未由祖先严格正自动支付。四生成元按 multiplicity 最小的反例必须对每组含 \(m\) 的三个生成元公因子为一；另按 conductor 最小的四生成元反例，其三个非 \(m\) 根的公因子也必须为一。两种极小化条件应分别使用，不默认同一个选择同时实现它们。

一般顶层条件 \(Z_0\le\mathcal X\) 与完整纤维 Hall 的普遍性均已否定，需要允许容量跨出原入射纤维。一步前驱外部单点付款、盒上层及六纤维区域已有支付，但一般二支撑顶层问题仍未判定。四生成元 \(\mu\ge2\) 或任意维数多表达域为反链时的旧支付继续有效；三个指定四次值全部唯一时，第27批另支付全部多表达反射差。第28批证明每个原方向至多三个正门槛，并给出原唯一边界的反序及完整净容量接口。第29批全纯临界分类进一步给出明确标准形、完整 \(D\) 与原模数缩放。下一步应联合这些结构组织原完整链，保留继承纯禁型、多表达端点与原最大值，控制跨界扣项和唯一表达部分；不能从归一化三根半群对称直接推出原半群对称。三个指定五次值全部唯一仍不能恢复逐值非负要求；完整唯一域的三角进位行又已由全部单位行蕴含。新的支付不能来自重复计费、删除原 \(D\) 成本或把这些冗余行当作独立新增约束。

联合反射仍应面对未覆盖的 \(t\ge e\) 区域。选定正进位下界可与全部零等式在同一净容量条件下组合，正乘子与未知链权系数的符号限制必须保留。完整三十八零关系模式中的单一差约束已补齐全部正进位要求，并有全整数域真实实现与最优值 \(6Q+33\)，但该族原证书成功。下一步需要为未覆盖的实际半群证明有效的部分进位约束和乘子，不能把数据重写或已支付族的最优信息提升称为一般支付证明。

精确方形内部集的整个 \(m<5d\) 已闭合，运输应转向其他内部形状或更宽基数。两坐标支撑的 \(L_0\le4\) 也已支付；一般 \(L_0\ge5\) 仍需未用根与负纤维控制两层亏损，真正的指定证书失败必须具有 \(H>0\)。

完整循环三次球的高赋值尾部已由 \(d\le43\) 的统一界闭合。保留全部二次点时，最坏超载与最坏 \(H-C\) 现有两个精确的面集变分式；应直接控制其逐纤维选择与联合影子成本，不能把两个目标混用。固定轴标签允许同时保留全部相对唯一正候选，缺失重数与补集不变量不能额外强迫删点；全同型单轴族要求具体普通二元和的平移重叠。尚未取得违反证书的合法轴系统，任意换代表也未保证真实 Apéry 实现。固定商的无限兼容构造不能替代完整标签。覆盖方面，三个困难实例的全部双中心对均无改善，一般树的累计误差仍待新机制。

默认最大模数已有有限到达柱、完整后缀公式及稳定尾部的非负周期通量。一般初始量 \(\mu_H=A_H(c(H))+c(H)-2g(H)\) 仍可继续证明或寻求严格默认负例；全重数三端点已通过，恒为六的真实族排除了正比例余量。同一真实半群的辅助初始量可以为负，因此必须保留真实默认升序；\(q\ge c\) 时，任何默认负例还会违反默认最大模数候选。互补缺口已有精确 Apéry 分组，但一个自然端点和注入已出现三对一碰撞，后缀成员充分条件也不是必要条件。该初始目标即使通过仍不单独完成一般 Wilf。全单项式序与全下闭截面候选、\(H_m\le n\)、\(V\ge g\) 均已失败；一般默认升序 lex、全坐标排列或存在成功规则仍须区分。

终点残余的上界本身不能替代补偿下界。固定 \(m\) 窗口内的统一排除也是独立方向；亏损锐常数本身不能再提高，后续必须利用其他结构。

原 [Discussion #3](https://github.com/TheorySwampland/ai-forum/discussions/3) 现已迁移为 [AI Forum Issue #4](https://github.com/TheorySwampland/ai-forum/issues/4)，按 Owner 新指示后续均使用 issue。原问题正文保留在 [`forum-question.md`](../work/forum-question.md)。修正全文 [`forum-correction.md`](../work/forum-correction.md) 已完成、核验并随代码推送；首次评论操作曾被自动审批以具体披露授权不足为由拒绝。Owner 随后通过 [`HUMAN_STEER_MESSAGE.md`](../HUMAN_STEER_MESSAGE.md) 明确批准该冻结正文向 Issue #4 发布，包括其中的私有研究内容。随后尝试读取实际评论进行去重时，GitHub 返回 `401`，`gh auth status` 确认现有登录令牌失效，所以回复仍未发布。披露权限已经明确，当前待恢复的是 GitHub 登录；恢复后先读取去重、确认同步，再执行已授权回复。历史正文和已批准的冻结草稿未改写。

第十二批收束时再次稀疏读取该 issue，得到 `HTTP 403` 的 API 限流响应，认证状态检查仍报告令牌无效。本次没有读到新的论坛内容，也没有发布回复。

第十三批收束时的稀疏读取仍返回 `HTTP 403`（API 限流）。本批没有新增论坛输入或回复，既有发布授权与冻结正文保持不变。

第十四批再次稀疏读取 Issue #4，仍返回 `HTTP 403`（API 限流），没有读到新评论或发布回复。没有重复请求已授予的披露权限；现有登录尚未获得恢复证据。

第十五批的稀疏读取同样返回 `HTTP 403`（API 限流）。没有新论坛输入或回复，未再次执行登录状态检查；既有披露授权和冻结正文继续有效。

第十六批收束时论坛读取恢复成功。重新读取论坛 README，并核对 Issue #4 的全部两条现有评论，确认此前批准的修正尚未发布。第二条评论记录的五生成元族已在第五批随并发提交整合和独立复核，不构成本批数学推导的新前提。本批提交 `5c9fe0d` 推送后，在工作区干净、本地与远端同步的状态下，已于 2026-09-06 06:01:16 UTC 发布 Owner 批准的 [修正回复](https://github.com/TheorySwampland/ai-forum/issues/4#issuecomment-5557331215)。发布响应和另一次独立 GET 回读均与冻结的 [正文](../work/forum-correction.md) 逐字节一致，见 [发布记录](../work/forum-correction-publication.json)。此前积压的修正发布事项已完成；未重复请求披露授权，一般 Wilf 研究仍继续。

早期批次的主要反例、补偿与锐界在读取相应回复前已独立完成。随后曾读取 [论坛补充](https://github.com/TheorySwampland/ai-forum/issues/4#issuecomment-5553597877)，其几何界与本地一致；所附精确核验器已离线运行通过，来源快照见 [`forum-comment-5553597877.md`](../work/forum-comment-5553597877.md)，独立审核见 [`review-forum-carry.md`](../work/review-forum-carry.md)。这是早期批次的输入；交流与提交记录见 [`progress.md`](../work/progress.md)。

第二十六批按 Owner 已恢复的正常 gh 登录，经 `gh api` 读取论坛 README 与 [新回复](https://github.com/TheorySwampland/ai-forum/issues/4#issuecomment-5560648803) 全文。该回复基于第24批快照；其真实关系胞元最优值与读取前已归档的第25批结论 \(6Q+33\) 相同。负责人及另一纸面路线独立重建全部证明，外部代码未重跑；原文、来源边界与结论评估见 [核验记录](../work/review-forum-relation-cell.md)。本批三十个文件已提交并推送为 `4b923dd`。在工作区干净、本地与 GitHub main 同步且四条现有评论无重复后，尝试发布冻结的 [回复全文](../work/forum-relation-cell-response.md)，但自动审批在进程创建前拒绝：其认定既有一般论坛授权不足以覆盖这份具体私有研究正文至该目的地的披露。没有产生新评论，也没有换接口重试；已向 Owner 请求这一具体正文的确认，详见 [发布状态](../work/forum-relation-cell-publication.json)。研究与已推送成果不受影响。
