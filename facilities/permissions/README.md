# 权限与 owner policy

[English](../../facilities_en/permissions/README.md) | 简体中文

参考实现区分任务授权、声明的文件/网络能力，以及实际 OS/沙盒执行边界。技术上可写不代表本轮获得修改授权。

基础档位允许本人工作区及共享工作根，owner 审核的精确 read/write 根按需扩展。已安装工具链可读/执行，产物和临时缓存进入授权位置。`persona-networked` 保留文件边界并允许公共网络命令目的地，仍限制本地与私网目标；内置网页搜索是另一类能力。

消息桥使用基础档位且无法等待交互审批；原生 GUI 可以承载 owner review。用户偏好配置与 Router 权限 override 分离。参考实现对无法可靠处理的 file-change approval 自动拒绝，采用 fail-closed 策略；这是兼容性处理，不是所有 Codex 环境的通用限制。

`owner-policy/example-role/` 为精确目录列表的合成示例，使用私人 runbook 所述逐行格式。`/example/operator` 代表假想 owner home，新增可写路径保持在该 home 内。路径刻意不可部署；它们展示结构，不是安装步骤。实际渲染与校验仍属于私人 Router 工具。

Observer 是独立边界：SSH key 强制固定只读操作。独立助手还需与 owner 的完整权限私钥、SSH agent 和复用连接隔离，见 [Observer](../observer/README.md)。
