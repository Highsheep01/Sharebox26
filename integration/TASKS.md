# 联调与评审任务与验收

> 日期：2026-12-07 · 对应 PRD v1.2 · 2 项任务

[工作区入口](README.md) · [统一 PRD](../PRD.md) · [全局任务与依赖](../TASKS.md)

任务状态以 GitHub Issue 为准。负责人、目标日期和评审人待认领时填写；没有交付物与验收证据不能认定完成。

## V01

**制定并验证单格原型的软硬件关键接口**

GitHub：[V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18)。

前置依赖：[H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14)。

交付物：单格验证计划、预期结果、测量及测试记录、问题与整改清单。

归档位置：本工作区 `deliverables/V01-<产物名称>`；待实际执行时创建，不预填结果。

验收条件：

- [ ] 验证设备与格口编号、授权下发、反馈、灯光及通信的接口一致性；区分计划与实际测试结果。
- [ ] 覆盖拒绝未授权操作、重复命令、丢失回执、断网重连、断电策略、门未关及状态同步。
- [ ] 样机测试范围和供电安全先由指导人员审查；本任务创建不代表已批准打样或完成测试。
- [ ] 关键失败有复测记录，不以虚拟设备成功替代实物锁动作和门状态验证。

## V02

**组织制造前评审并形成制造放行或阻塞结论**

GitHub：[V02 / #19](https://github.com/Tori-123/Sharebox26/issues/19)。

前置依赖：[R01 / #20](https://github.com/Tori-123/Sharebox26/issues/20), [R03 / #21](https://github.com/Tori-123/Sharebox26/issues/21), [R05 / #22](https://github.com/Tori-123/Sharebox26/issues/22), [R06 / #23](https://github.com/Tori-123/Sharebox26/issues/23), [R07 / #24](https://github.com/Tori-123/Sharebox26/issues/24), [R08 / #25](https://github.com/Tori-123/Sharebox26/issues/25), [D01 / #1](https://github.com/Tori-123/Sharebox26/issues/1), [H01 / #2](https://github.com/Tori-123/Sharebox26/issues/2), [H02 / #3](https://github.com/Tori-123/Sharebox26/issues/3), [H03 / #4](https://github.com/Tori-123/Sharebox26/issues/4), [H04 / #8](https://github.com/Tori-123/Sharebox26/issues/8), [H05 / #6](https://github.com/Tori-123/Sharebox26/issues/6), [H06 / #5](https://github.com/Tori-123/Sharebox26/issues/5), [H07 / #9](https://github.com/Tori-123/Sharebox26/issues/9), [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7), [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10), [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11), [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12), [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13), [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14), [S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15), [S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16), [S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17), [V01 / #18](https://github.com/Tori-123/Sharebox26/issues/18)。

交付物：制造前评审表、各项证据链接、未决问题及负责人、通过或不通过结论。

归档位置：本工作区 `deliverables/V02-<产物名称>`；待实际执行时创建，不预填结果。

验收条件：

- [ ] 核查 R08 调研汇总、R05 场地与校园条件、R06 物品画像、R07 预算，并说明其如何支撑当前制造方案。
- [ ] 核查业务、大小材料布局、格口分配、锁控、PCB、电源、灯光、BOM、软件接口及同步指标。
- [ ] 关键结构、电气与交易流程问题未解决时不批准完整柜体或 PCB 制造；有限验证样机须说明范围和指导安排。
- [ ] 明确确认人与制造范围，后续负责人和工期由团队填写；不能用任务勾选替代实际评审。
