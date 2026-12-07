# Sharebox26 制造前任务清单

> 日期：2026-12-07 · 对应 PRD v1.1 · 19 项任务

会议已确认：柜体基础功能＋校内用户自主交易，所有交易经柜体存取交付；小程序承担交易和付款，网站只查看柜内在售商品；两端共用一个数据库，数据及时更新。完整记录见 [PRD.md](PRD.md#14-2026-12-07-会议确认与补充需求)。

本清单先产出制造前可评审的需求、方案和验证证据，再决定实施。所有任务初始为待开始、负责人待认领、截止日期待定；角色建议不等于已指派。本文不是采购、加工、打样或部署指令。旧设计图不恢复。

## 任务总览

| 编号 / GitHub 任务 | 方向 | 任务 | 前置依赖 |
| --- | --- | --- | --- |
| [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1) | 业务 | 确认校园交易边界、角色与完整履约流程 | 无 |
| [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2) | Hardware | 确定目标物品、柜体大小、格口数量及分配 | [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1) |
| [H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3) | Hardware | 确定材质、结构、门体及安装方案 | [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2) |
| [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4) | Hardware | 确定锁控、状态感知与格口寻址方案 | [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2) |
| [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8) | Hardware | 完成 PCB 架构、驱动通道与接口定义 | [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7) |
| [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6) | Hardware | 核算供电、同时动作限制、保护及散热 | [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5) |
| [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5) | Hardware | 确定灯光、状态提示与开门交互 | [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2) |
| [H07 / #9](https://github.com/Tori-123/Sharebox26/issues/9) | Hardware | 汇总新设计、BOM、成本及装配维护方案 | [H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3), [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5) |
| [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7) | Software | 设计共用数据库、服务接口与两端数据访问架构 | [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4) |
| [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10) | Software | 确定校园身份、买卖角色和存取权限 | [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7) |
| [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11) | Software | 设计校内卖家上架、修改、下架和商品管理 | [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10) |
| [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12) | Software | 设计格口预留、卖家存入、买家取出与库存状态 | [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4) |
| [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13) | Software | 确定小程序交易与付款、卖家结算及争议处理 | [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12) |
| [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14) | Software | 确定两端及时更新与并发一致性方案 | [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13) |
| [S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15) | Software | 完成小程序信息架构、柜控及买卖流程原型 | [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14) |
| [S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16) | Software | 完成只读商品网站原型、在售展示与小程序引导设计 | [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14) |
| [S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17) | Software | 确定运营管理、故障处理和隐私边界 | [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13) |
| [V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18) | 联调与评审 | 制定并验证单格原型的软硬件关键接口 | [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14) |
| [V02 / #19](https://github.com/Tori-123/Sharebox26/issues/19) | 联调与评审 | 组织制造前评审并形成制造放行或阻塞结论 | [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2), [H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [H07 / #9](https://github.com/Tori-123/Sharebox26/issues/9), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14), [S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15), [S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16), [S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17), [V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18) |

## 执行顺序与制造门槛

1. 先完成 D01：在已确认的柜体交付前提下，确定存入与上架先后、谁可以存取，避免柜体布局与业务不匹配。
2. 完成 H01 后，结构、锁控、灯光可以并行细化；S01 在锁控边界明确后确定共用数据及接口。这里的并行指团队可并行认领，不代表已安排人员。
3. 电源与灯光需求进入 PCB 方案，库存、权限和订单规则进入两端原型及更新方案。
4. 汇总 BOM 与新结构方案，完成 V01 的关键验证，再开展 V02 制造前评审。
5. V02 明确放行范围后，另行安排制造、软件编码和部署；存在关键未决项时记录阻塞及责任人。

P0：业务、硬件、电气、接口与同步口径等制造前决策。P1：后续编码、正式服务与交易实施，本轮不自动启动。核心要求须确认后才能冻结制造接口；小程序和网站可先以交互原型评审，不要求制造前完成全部软件。

## 认领与完成规则

- 任务状态和负责人以 GitHub Issue 为准；清单中的初始状态不代表永久状态。
- 认领时填写负责人、协作人、评审人和目标日期；无法承诺的排期不填假日期。
- 方案须记录已确定、建议和未决事项，提供比较、依据和交付物链接。
- GitHub 中关闭任务前，应贴出交付物及评审/测试证据；仅写了方案不等于已通过硬件验证。
- 灯光、电源、PCB 和结构方案需指导人员评审；涉及市电或高功率的工作不由学生自行带电实施。

## 分项交付与验收

### D01 · 确认校园交易边界、角色与完整履约流程

方向：业务；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1)。前置依赖：无。

交付物：业务流程图、首期范围表、校内使用与卖家规则、待决事项记录。

验收条件：

- [ ] 明确项目方和校内其他卖家均可参与，说明买家、卖家、管理员的职责。
- [ ] 按已确认的柜体交付方式细化发布、存入、售出、取走、撤回与超时路径；存入前能否创建草稿及转为在售的时点仍需明确，不重新开放线下交付选项。
- [ ] 明确允许物品、校园身份验证、费用与售后处理原则；不把借还或平台资金托管默认为已确定范围。
- [ ] 确认小程序承担交易和付款、网站只查看柜内在售商品，并细化小程序买卖流程；列出影响制造的未决事项。

### H01 · 确定目标物品、柜体大小、格口数量及分配

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2)。前置依赖：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1)。

交付物：物品尺寸样本表、格口规格与数量方案、容量估算、场地尺寸和布局草案。

验收条件：

- [ ] 从实际物品和投放位置推导净空间、占地、操作高度与容量，不沿用旧 CAD 数值。
- [ ] 比较格口规格组合，明确项目方与校内卖家使用固定配额还是动态分配。
- [ ] 考虑锁、灯、传感器、走线和维护占用，明确超大物品及满柜时的处理。

### H02 · 确定材质、结构、门体及安装方案

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3)。前置依赖：[H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2)。

交付物：材料及厚度对比、新结构草案、门铰和连接方式、安装维护要求。

验收条件：

- [ ] 比较成本、承载、耐久、清洁、加工和更换便利性，记录选型依据。
- [ ] 列出防夹、锐边、防倾倒、固定及维修入口的评审要求。
- [ ] 确认门体开合和用户操作空间，旧设计图不恢复；关键结构由指导人员评审。

### H03 · 确定锁控、状态感知与格口寻址方案

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4)。前置依赖：[H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2)。

交付物：锁与传感器选型对比、控制通道表、柜体—控制器—格口—锁映射、异常动作说明。

验收条件：

- [ ] 区分命令接收、继电器动作、锁舌到位和门开关状态，确定所需传感器。
- [ ] 明确每格独立控制、防串门、断电行为和授权维护开门方式。
- [ ] 记录安装空间、驱动接口和反馈信号需求，电气参数由具备经验的人员复核。

### H04 · 完成 PCB 架构、驱动通道与接口定义

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8)。前置依赖：[H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7)。

交付物：主控与驱动方案框图、通道和连接器定义、接口表、PCB 设计约束与评审记录。

验收条件：

- [ ] 确定自制 PCB 与现成模块的取舍、通道容量及扩展方式。
- [ ] 将锁、门磁、灯光、供电、通信、调试和升级接口统一编号，与软件寻址一致。
- [ ] 由有经验的指导人员审核驱动、保护、走线及热设计要求；评审未通过不进入打样。

### H05 · 核算供电、同时动作限制、保护及散热

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6)。前置依赖：[H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5)。

交付物：功耗预算、供电框图、动作并发限制、保护与热验证计划。

验收条件：

- [ ] 分别统计主控、锁、灯和传感器的工作及峰值需求，记录设计裕量的依据。
- [ ] 确定同时开锁数量、断电恢复策略和异常通电的限制。
- [ ] 供电、保护及发热由有经验的指导人员复核；只制定方案，不安排学生进行市电接线或带电试验。

### H06 · 确定灯光、状态提示与开门交互

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5)。前置依赖：[H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2)。

交付物：灯光位置及触发规则、状态提示表、功耗和主控接口需求。

验收条件：

- [ ] 区分外部运行指示、格口定位提示与格内照明，确定哪些属于首期。
- [ ] 定义开门、关门、超时、故障和维护时的灯光行为。
- [ ] 评估眩光、可辨识性、维护与功耗；与结构、电源和 PCB 方案一致。

### H07 · 汇总新设计、BOM、成本及装配维护方案

方向：Hardware；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[H07 / #9](https://github.com/Tori-123/Sharebox26/issues/9)。前置依赖：[H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3), [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5)。

交付物：新设计交付清单、BOM 草案、成本区间、供货周期、装配和维护方案。

验收条件：

- [ ] 每项部件注明规格、数量、选型理由、替代条件及待确认成本，不虚构报价。
- [ ] 确认线束标识、连接、更换锁和控制板的路径以及检修空间。
- [ ] 写清样机与后续制造范围、所需工具和人员；本任务不授权采购或制造。

### S01 · 设计共用数据库、服务接口与两端数据访问架构

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7)。前置依赖：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4)。

交付物：系统架构图、权威数据模型、API 草案、设备接入边界和部署选项。

验收条件：

- [ ] 小程序与网站共用一个权威数据库，不独立维护商品或库存；客户端通过受控服务接口访问。
- [ ] 建模用户、卖家、商品、刊登记录、柜体、格口、占用、订单与开锁命令。
- [ ] “一个服务器”已确认指一个数据库，服务部署实例数量待评估；明确接口、权限、设备通信、配置隔离和备份恢复。

### S02 · 确定校园身份、买卖角色和存取权限

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10)。前置依赖：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7)。

交付物：身份验证方案、角色权限矩阵、存入/取出/撤回/维护授权规则。

验收条件：

- [ ] 同一用户可为买家和卖家，分别限定自己商品、订单和格口操作权限。
- [ ] 定义授权有效期、核销、重试、回收及管理员例外操作记录；公开二维码不等于开锁权限。
- [ ] 确定网页公开资料和登录后可见资料，避免展示私人身份与设备凭证。

### S03 · 设计校内卖家上架、修改、下架和商品管理

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11)。前置依赖：[S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10)。

交付物：卖家发布流程、商品字段表、刊登状态机、问题商品处理规则。

验收条件：

- [ ] 定义标题、图片、分类、成色、描述、价格、数量和卖家归属，区分商品信息与实际可售状态。
- [ ] 明确商品草稿、实物未存入、在售、预留、售出及撤回的边界；只将柜内在售商品提供给网站浏览，具体发布时点待评审。
- [ ] 确定审核、禁售、举报及处理入口；卖家只能操作自己的刊登记录。

### S04 · 设计格口预留、卖家存入、买家取出与库存状态

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12)。前置依赖：[S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4)。

交付物：占用及库存状态机、存取流程、格口分配规则和异常处理表。

验收条件：

- [ ] 覆盖预约、待存入、待售、预留、待取、已取、撤回、超时与故障，写清释放条件。
- [ ] 确定何时将物品视为已存入或已取出，不用开锁指令成功替代物品或门状态事实。
- [ ] 禁止多个订单占用同一库存或同一格口，定义满柜、物品不符和取后未关门的处理。

### S05 · 确定小程序交易与付款、卖家结算及争议处理

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13)。前置依赖：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12)。

交付物：小程序订单与支付状态机、支付渠道和卖家结算选项对比、取消退款及纠纷规则。

验收条件：

- [ ] 交易和付款仅在小程序进行，网站不接受订单或付款；评审具体支付渠道、接入条件与失败处理，不将线下付款或网页付款纳入方案。
- [ ] 明确可信支付结果、卖家结算、失败补偿、退款及对账责任；是否收费、如何结算及资金处理机制待团队确认，不默认托管资金。
- [ ] 说明超时未付款、未存入、未取货、物品不符与重复回调处理，不因刷新页面重复开锁。

### S06 · 确定两端及时更新与并发一致性方案

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14)。前置依赖：[S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13)。

交付物：更新事件清单、推送或轮询方案、断线恢复和并发验证计划。

验收条件：

- [ ] 上架下架、价格数量、预留售出、取消释放、占用及设备状态写入共用数据库；网站只同步其有权浏览的在售商品，不公开私有订单与开锁凭证。
- [ ] 用版本或事件顺序避免旧状态覆盖新状态；下单与存取必须重新校验权威状态。
- [ ] 评审正常网络下跨端可售状态更新不超过 5 秒这一候选目标，并记录最终口径；断线提示过期且恢复后校准。
- [ ] 给出双用户抢同一物品、重复提交、断网重连与服务重启的验收案例。

### S07 · 完成小程序信息架构、柜控及买卖流程原型

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15)。前置依赖：[S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14)。

交付物：小程序页面清单、关键交互原型、API 对照和异常页面说明。

验收条件：

- [ ] 覆盖识别设备、商品查看、卖家发布、存入、购买、取出、撤回和必要订单记录。
- [ ] 明确扫码后是否确认开锁，区分处理中、执行回执与真实门状态。
- [ ] 覆盖无权限、离线、库存变化、超时、失败重试和返回页面，不混淆模拟与实物状态。

### S08 · 完成只读商品网站原型、在售展示与小程序引导设计

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16)。前置依赖：[S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14)。

交付物：网站目录及详情页原型、展示字段和 API 清单、小程序跳转方案。

验收条件：

- [ ] 用户只浏览 Sharebox 柜内在售商品及可售状态；显示的卖家信息和字段范围待设计评审，下架或售出后及时更新。
- [ ] 共用小程序的权威数据库，缓存不形成第二套库存；断网标注状态可能过期，恢复后重新同步。
- [ ] 网站不提供卖家发布、交易下单、付款或开锁入口；有购买意愿时引导去小程序，具体跳转方式待确认。

### S09 · 确定运营管理、故障处理和隐私边界

方向：Software；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17)。前置依赖：[S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13)。

交付物：最小管理功能清单、补货维护与投诉流程、操作日志和资料展示规则。

验收条件：

- [ ] 覆盖商品问题、格口故障、异常占用、卖家撤回、用户联系渠道及责任人角色。
- [ ] 区分管理员维护与用户正常存取，敏感操作记录操作者、对象、原因和结果。
- [ ] 列出所需个人资料和用途、访问权限及保存规则，不能将公开商品页变成私人信息目录。

### V01 · 制定并验证单格原型的软硬件关键接口

方向：联调与评审；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18)。前置依赖：[H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14)。

交付物：单格验证计划、预期结果、测量及测试记录、问题与整改清单。

验收条件：

- [ ] 验证设备与格口编号、授权下发、反馈、灯光及通信的接口一致性；区分计划与实际测试结果。
- [ ] 覆盖拒绝未授权操作、重复命令、丢失回执、断网重连、断电策略、门未关及状态同步。
- [ ] 样机测试范围和供电安全先由指导人员审查；本任务创建不代表已批准打样或完成测试。
- [ ] 关键失败有复测记录，不以虚拟设备成功替代实物锁动作和门状态验证。

### V02 · 组织制造前评审并形成制造放行或阻塞结论

方向：联调与评审；初始状态：待开始；负责人：待认领；截止日期：待定。

GitHub：[V02 / #19](https://github.com/Tori-123/Sharebox26/issues/19)。前置依赖：[D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2), [H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [H07 / #9](https://github.com/Tori-123/Sharebox26/issues/9), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14), [S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15), [S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16), [S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17), [V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18)。

交付物：制造前评审表、各项证据链接、未决问题及负责人、通过或不通过结论。

验收条件：

- [ ] 核查业务、大小材料布局、格口分配、锁控、PCB、电源、灯光、BOM、软件接口及同步指标。
- [ ] 关键结构、电气与交易流程问题未解决时不批准完整柜体或 PCB 制造；有限验证样机须说明范围和指导安排。
- [ ] 明确确认人与制造范围，后续负责人和工期由团队填写；不能用任务勾选替代实际评审。
