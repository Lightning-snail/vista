<p align="center">
  <img src="../../logo.png" alt="vista" width="140" />
</p>
<p align="center">
  <strong align="center">把 AI 的回答,变成一页好看的东西。</strong>
</p>
<p align="center">
  <strong>把任何回答渲染成友好、自包含的 HTML 预览 —— 并按照内容实际是什么来选择样式。</strong>
</p>

<p align="center">
  <a href="../../README.md" title="English" aria-label="English">🇬🇧</a>
  ·
  <strong title="简体中文" aria-label="简体中文">🇨🇳</strong>
</p>

## 安装

复制粘贴进你的 CLI 提示符:

```text
安装 https://github.com/Lightning-snail/vista 里的 vista skill/插件,按照仓库 AGENTS.md 的说明操作。
```

或查看各平台的安装路径 `INSTALL.md`。

## 它做什么

助手回答之后,`vista` 会把回答包装成一个**自包含的单文件 HTML 页面**,并自动在浏览器里打开——离线可开、无需构建、零依赖。它会根据回答的*内容类型*自动选择视觉样式:

| 内容类型 | 样式 | 模板 |
|---|---|---|
| 数据 / 统计 / 汇总 | **仪表盘** —— KPI 卡片、内联 SVG 图表、洞察网格 | `dashboard.html` |
| 演示 / 汇报 | **幻灯片** —— 分页、方向键翻页 | `slides.html` |
| 教程 / 长文 / 代码为主 | **文章** —— 排版正文 + 代码块 | `article.html` |
| 流程 / 步骤 / 时间线 | **步骤** —— 编号步骤卡片 + 进度 | `steps.html` |
| 对比 / 决策 / 清单 | 对比与决策视图 *(v2)* | — |
| 头脑风暴 / 思维导图 | 画布与气泡视图 *(v2)* | — |

## 如何触发

显式触发——说 "把那个做成预览/页面/好看的样子",或运行:

```text
/preview            # 渲染最近一次回答,自动选样式
/preview dashboard  # 强制指定样式
/preview dark       # 偏好暗黑模式渲染
```

对明显属于数据类的回答,`vista` 会给出**一行轻提示**邀请你渲染,而不会强制改变你原本的输出。

## 生成的页面遵守的约束

- **单文件、自包含。** 内联 `<style>` / `<script>`;查看时无需任何外部样式表。
- **离线可开。** 简单图表手写内联 SVG;复杂图才用 CDN 的 Chart.js,并带优雅降级(离线时回退成 SVG/表格)。
- **无障碍 & 颜色安全。** 分类用色来自通过验证的(CVD 色盲安全)色板;≥2 序列必有图例;暗黑模式单独取色,而非简单反色。

## 定制

Fork 后编辑 `skills/vista/SKILL.md` 的关键规则和 `skills/vista/reference/templates/` 里的模板,再替换成你的副本:

```bash
claude plugin uninstall vista
claude plugin marketplace remove vista
claude plugin marketplace add Lightning-snail/vista
claude plugin install vista@vista
```

保持相同的 skill 名称,这样规则引用不会失效。

## 结构

| 路径 | 用途 |
|---|---|
| `skills/vista/SKILL.md` | **关键行为** —— 唯一的规则事实源 |
| `skills/vista/reference/classification.md` | 内容类型 → 模板映射、判定信号、降级顺序 |
| `skills/vista/reference/chart-rules.md` | 图表设计规则(颜色/形式/CVD 色板安全/暗黑模式) |
| `skills/vista/reference/design-system.css` | 共享设计 token(亮/暗、网格、字号) |
| `skills/vista/reference/templates/*.html` | 可直接填充的自包含模板 |
| `hooks/`、`extensions/` | 各运行时常驻 + 原生扩展 |
| `evals/`、`tests/`、`scripts/`、`.github/workflows/` | 评测、检查、CI |

## 开源协议

MIT。

如果你厌恶刷屏般的纯文本长墙,给它点个 ⭐。