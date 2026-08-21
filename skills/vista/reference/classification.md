# Classification: content type → template

The single job here: **decide which template a response belongs to, before rendering.** Two-channel detection: structural signals + keyword signals. When multiple types match, use the fixed fallback order below so the choice is deterministic.

## Signal catalog

> `TEMPLATE` is what the winner maps to. Signals below each row are *suggestive*, not sufficient — weight the structural ones higher.

| Content type | TEMPLATE | Structural signals | Keyword signals |
|---|---|---|---|
| Data / stats report | `dashboard` | number-heavy; `|` tables ≥3 rows; many `%` / units; high/low/trend mentioned | 统计/汇总/对比数据/报表/GB 增长 |
| Summary / takeaways | `dashboard` → hero band | compressed list of key points; a one-line headline + bullets | 总结/摘要/关键点/一句话概括 |
| Presentation / briefing | `slides` | content segmented into titled parts; per-part bullet groups | 讲稿/PPT/汇报/大纲/演示/述职/培训 |
| Tutorial / article / code | `article` | H2/H3 hierarchy; long prose; code/command blocks; explanatory | 教程/原理/详解/如何工作/API/概念 |
| Procedure / steps | `steps` | numbered action list; "first… then… finally"; sequential verbs | 安装/配置/注册注销/流程/步骤/怎么操作 |
| Timeline / plan | `steps` (vertical timeline) | explicit phases + milestones + dates | 第x周/月/季度/排期/路线图/计划 |
| Comparison | `article`+table *(v2: dedicated)* | multi-column table; A vs B; pros/cons pairs | 对比/区别/优缺点/选哪个 |
| Decision / options | `article`+ranking *(v2: dedicated)* | multiple options each with trade-off; a recommended one | 建议/推荐/权衡/如果…那么 |
| List / resource roundup | `article`+card grid *(v2: dedicated)* | parallel items, no ordering, each self-contained | 推荐N个/书单/清单/资源 |
| Code example | `article`+code block | output is mostly code; function/statement/console | 源码/debug/实现 |
| Brainstorm / mind-map | `article`+bubble grid *(v2: dedicated)* | radiating keyword tree, non-linear | 头脑风暴/点子/有哪些思路 |
| Recipe / structured combo | `steps` (ingredients → procedure) | ingredient list + quantities + numbered method | 材料/食材/用量/做法/配方 |

## Deciding rules

1. **Prefer structural.** "步骤" can appear in an article; a genuine procedure shows a *sequence of ordered actions*. Rely on numbered lists + imperative verbs before keywords.
2. **Collision → fixed fallback order.** When more than one type matches, take the first of:

   ```
   dashboard  >  slides  >  article  >  steps
   ```

   Rationale: data and briefings have the strongest visual need; prose and procedure are closer to the default text. A mixed answer (table + code + list) stays in its highest-ranked match and carries the others as sub-components.

3. **Explicit user style wins** over any inference (`/preview slides` regardless of classification).
4. **Unknown / tiny** → default to `article` with a simple layout; never scaffold a heavy template for a tiny answer.

## Sub-components inside one page

A single answer often mixes shapes. Inside the winning template, represent the leftovers with these reusable blocks (all defined in the templates):

- data table card
- code block (with header bar)
- callout / tip box
- card grid (for lists)
- inline SVG chart (for numbers)

## Version notes

- v1 ships `dashboard`, `slides`, `article`, `steps`. `compare` and `canvas` (maps the comparison/decision/list and brainstorm rows to dedicated templates) are v2; until then they fall back to `article` per the table above.