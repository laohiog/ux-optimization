# UX Optimization Skill

**语言：** [English](README.md) | 简体中文 | [繁體中文](README.zh-TW.md)

`ux-optimization` 是一个面向生产级产品体验改进的 Codex Skill，用于改进用户体验、视觉质量、可访问性、界面状态、表单、仪表盘以及移动端 / Web 界面，同时尽量不破坏现有产品行为。

它不是泛泛而谈的设计建议 prompt，而是为 Coding Agent 准备的可执行 UX 工作流：把 UX 判断转化为有证据、有风险评估、有恢复路径、有验证标签的实现决策。

## 为什么需要它

很多 UX prompt 会说“让它更好”，但不擅长保护已经可用的软件。本 Skill 关注真实产品工作里更难的部分：

- 除非用户明确要求，否则保留现有行为；
- 每个 UX 建议都对应可实现的代码或交互修改；
- 覆盖 loading、empty、error、disabled、validation、recovery、keyboard、responsive 等状态；
- 区分静态源码检查和真实运行证据；
- 防止通用“AI 味”视觉美化覆盖任务完成、信任、可访问性或证据。

## 覆盖范围

- **模式：** `quick`、`full`、`delta`、`verify-only`。
- **视觉深度：** `off`、`standard`、`deep`。
- **意图：** audit、critique、polish、redesign、clarify、layout、form、onboard、harden、adapt、taste、repair、verify、init。
- **场景：** Universal 加 12 个场景清单，覆盖落地页、电商产品页、仪表盘、后台系统、数据表、表单、引导流程、移动端、错误状态、空状态、设置页、结账流程。
- **证据标签：** `AUTOMATED_PASS`、`RUNTIME_PASS`、`STATIC_ONLY`、`UNVERIFIED`、`BLOCKED`。
- **风险等级：** L1/L2/L3 恢复点规则，用于低、中、高风险修改。

## 快速开始

想获得稳定行为时，建议明确写出 Skill、意图和模式：

```text
Use $ux-optimization audit full to review this dashboard. Do not modify files.
```

```text
Use $ux-optimization quick to fix this form validation state. Output: Problem -> Change -> Verification.
```

```text
Use $ux-optimization redesign full deep to improve this existing page. Preserve current behavior and verify rendered states.
```

只检查、不改文件时：

```text
Use $ux-optimization verify verify-only to inspect the changes without modifying files.
```

## 仓库结构

```text
SKILL.md                         # 自包含的核心 Skill 指令
agents/openai.yaml               # Agent 元数据
references/                      # 按需加载的深度参考
examples/                        # 审计示例和 before/after 代码示例
scripts/                         # 标准库验证脚本和上下文预算估算脚本
tests/                           # 结构、路由、预算和行为夹具
companion-skills/
  ux-visual-directions/          # 可选的深度视觉方向 Skill
  ux-visual-review/              # 可选的渲染后视觉审查 Skill
```

## 验证

主验证脚本只使用 Python 标准库。

```powershell
python scripts/validate_skill.py
python scripts/estimate_context.py audit full
python scripts/estimate_context.py redesign full deep
python scripts/estimate_context.py polish full standard
python scripts/estimate_context.py repair delta
python scripts/estimate_context.py verify verify-only
python scripts/estimate_context.py audit quick
```

预期结果：

- `validate_skill.py` 输出 `VALID`；
- 每条 `estimate_context.py` 路线都输出 `WITHIN_BUDGET`；
- `SKILL.md` 保持在配置的行数和词数范围内；
- `ux-core.md` 是深度参考，而不是内联核心的重复副本。

## 安装说明

本仓库是 Skill 源码套件，不是应用安装包。

在本地 Codex 风格运行时中，将主 Skill 文件放入名为 `ux-optimization` 的 Skill 目录。如果需要可选视觉工作流，请把两个伴生 Skill 作为同级 Skill 文件夹安装，名称分别为 `ux-visual-directions` 和 `ux-visual-review`。

替换已安装的运行时副本前，请创建带时间戳的备份并校验复制结果。除非运行时明确需要，不要安装 `AGENTS.md` 这类仅用于仓库维护的文件。

## 设计原则

`SKILL.md` 中的内联核心是最高优先级指令。深度参考文件只扩展它，不替代它。

最重要的规则是：

- 安全、可访问性、隐私、信任和任务完成优先于视觉新奇感；
- 证据优先于惯例和个人审美；
- 高风险操作必须有确认和恢复路径；
- 表单和网络失败必须保留用户输入和上下文；
- 静态源码检查永远不能当作运行时证明。

## 示例

`examples/` 目录包含审计型示例，以及可运行的 before/after 代码示例：

- 保留输入并提供字段级错误的表单验证；
- 围绕 fetch 流程的 loading、error、retry、empty 状态；
- 语义化控件、tabs、roving `tabindex` 和方向键导航。

## 项目状态

当前状态：**v2.4 candidate / public beta**。

本 Skill 已在本地源码套件中通过结构验证和上下文预算路线检查。建议先在真实项目中试用 `quick`、`audit full` 和 `redesign full deep` 工作流。

## 贡献与安全

- 贡献指南：[CONTRIBUTING.md](CONTRIBUTING.md)
- 安全政策：[SECURITY.md](SECURITY.md)
- GitHub Actions 验证：[.github/workflows/validate.yml](.github/workflows/validate.yml)

## GitHub 发布素材

- 仓库描述、Topics 和 Social Preview 上传说明：[.github/REPOSITORY_SETTINGS.md](.github/REPOSITORY_SETTINGS.md)
- 发布帖和目录文案：[.github/PROMOTION_COPY.md](.github/PROMOTION_COPY.md)
- Social Preview 图片：[assets/social-preview.png](assets/social-preview.png)
- 可编辑 Social Preview 源文件：[assets/social-preview.svg](assets/social-preview.svg)

## 许可证

本项目使用 [Apache License 2.0](LICENSE) 许可。
