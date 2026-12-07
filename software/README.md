# Software 工作区

> 仓库内工作区 · 对应 PRD v1.2 · 所有任务尚待认领

负责共用数据库、服务接口、权限、校内卖家商品、格口占用、交易与付款、小程序、只读网站和数据更新方案。

## 入口

- [统一产品需求](../PRD.md)
- [全局任务与依赖](../TASKS.md)
- [本工作区任务及验收](TASKS.md)
- [产物归档说明](deliverables/README.md)

## 如何开始

读取已确认产品边界和 D01；锁控边界明确后完成 S01，再按身份、商品、占用、订单、更新方案的依赖细化两端原型。

## 协作边界

小程序承担柜控、交易和付款；网站只查看柜内在售商品。两端共用一个数据库；服务实例数量及具体技术仍待设计评审。

## 本工作区任务

| 编号 / GitHub Issue | 任务详情 |
| --- | --- |
| [S01 / #7](https://github.com/Tori-123/Sharebox26/issues/7) | [设计共用数据库、服务接口与两端数据访问架构](TASKS.md#s01) |
| [S02 / #10](https://github.com/Tori-123/Sharebox26/issues/10) | [确定校园身份、买卖角色和存取权限](TASKS.md#s02) |
| [S03 / #11](https://github.com/Tori-123/Sharebox26/issues/11) | [设计校内卖家上架、修改、下架和商品管理](TASKS.md#s03) |
| [S04 / #12](https://github.com/Tori-123/Sharebox26/issues/12) | [设计格口预留、卖家存入、买家取出与库存状态](TASKS.md#s04) |
| [S05 / #13](https://github.com/Tori-123/Sharebox26/issues/13) | [确定小程序交易与付款、卖家结算及争议处理](TASKS.md#s05) |
| [S06 / #14](https://github.com/Tori-123/Sharebox26/issues/14) | [确定两端及时更新与并发一致性方案](TASKS.md#s06) |
| [S07 / #15](https://github.com/Tori-123/Sharebox26/issues/15) | [完成小程序信息架构、柜控及买卖流程原型](TASKS.md#s07) |
| [S08 / #16](https://github.com/Tori-123/Sharebox26/issues/16) | [完成只读商品网站原型、在售展示与小程序引导设计](TASKS.md#s08) |
| [S09 / #17](https://github.com/Tori-123/Sharebox26/issues/17) | [确定运营管理、故障处理和隐私边界](TASKS.md#s09) |

本文件夹保存此方向的任务和产物，不另建一份产品需求。调研或设计没有结论时应记录待确认，不能用文件夹创建代替任务完成。
