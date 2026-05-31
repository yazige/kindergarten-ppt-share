# 幼儿园PPT分享

一个给家长和老师使用的 Codex Skill：把一个有教育意义的故事原型，逐步变成适合幼儿园开放日、家长进课堂、亲子分享活动使用的互动故事 PPT。

这个项目的出发点很简单：很多家长愿意为孩子和班级做一次认真准备的分享，但现实里大家都很忙，也不一定擅长写故事、做 PPT、设计互动、控制节奏和准备讲稿。这个 Skill 希望把这些工作拆成可复用的流程，让更多普通家长也能做出一场温暖、认真、有教育意义的故事分享。

## 它能做什么

- 从故事原型中提炼适合幼儿园孩子的教育意义
- 改编成原创故事，避免直接照搬老故事
- 按 20-40 分钟分享时间设计 PPT 大纲
- 按小班、中班、大班调整语言和互动难度
- 生成逐页互动点、讲述稿和演讲者备注
- 建立角色、关键道具、场景连续性规则
- 生成或辅助生成绘本风格图片提示词
- 输出 PowerPoint PPTX 和讲师手册
- 提醒用户在 Codex App 中合理选择智能模式，避免全程高消耗

## 适合谁

- 要去幼儿园做分享的爸爸妈妈
- 幼儿园老师、助教、故事志愿者
- 想把 AI 用在教育内容准备上的普通用户
- 想把故事、PPT、讲稿、图片一致性流程沉淀成 SOP 的人

## 安装到 Codex App

把整个仓库文件夹复制到 Codex 的 skills 目录。

Mac：

```text
~/.codex/skills/kindergarten-ppt-share
```

Windows：

```text
C:\Users\你的用户名\.codex\skills\kindergarten-ppt-share
```

最终结构应该类似：

```text
kindergarten-ppt-share/
├── SKILL.md
├── agents/
├── references/
├── scripts/
├── README.md
└── LICENSE
```

然后重启 Codex App。

## 快速开始

在 Codex App 里输入：

```text
请使用 $kindergarten-ppt-share，按 stage-gate 模式执行。

请在每个阶段结束时提醒我下一阶段建议使用的 Codex App 智能模式，帮助我控制消耗。

故事原型：
【粘贴一个故事、寓言、绘本、童话或你自己的想法】

分享时间：
【20-40分钟】

分享对象：
【幼儿园小班/中班/大班】
```

## 推荐工作模式

建议优先使用 `stage-gate` 模式。

也就是每一步先输出结论，等你确认后再进入下一步：

1. 确认教育意义和年龄适配
2. 生成原创改编故事
3. 生成 PPT 大纲和互动设计
4. 生成视觉设定和图片提示词
5. 生成或整理 PPT
6. 生成讲师手册
7. 输出排练建议和音频稿提示词

这样可以避免故事方向、画风或互动方式一开始跑偏，最后浪费时间和图片额度。

## 关于图片一致性

幼儿园孩子的观察力很强。角色多一只手、道具位置变了、衣服颜色变了、按钮顺序反了，孩子很容易注意到。

所以这个 Skill 特别强调：

- 角色外观一致
- 服装和配饰一致
- 关键道具数量一致
- 重复出现的物体外形一致
- 有顺序的按钮、门、果子、宝石、开关不能乱序
- 画面要温暖、美好、有吸引力，而不只是草图

## 智能模式建议

不建议全程使用最高智能模式。更省的方式是：

| 阶段 | 建议 |
| --- | --- |
| 故事分析、年龄适配 | 中 / 高 |
| 原创故事改编 | 高 |
| PPT 大纲和互动设计 | 高 |
| 讲师手册、播客提示词 | 中 |
| 图片样张和视觉一致性 | 高 |
| 最终全套审查、复杂排错、更新 Skill | 超高 |

## 目录说明

```text
SKILL.md                           Skill 主流程
agents/openai.yaml                 Codex App 展示信息
references/age-time-rules.md       小班/中班/大班与时长规则
references/intelligence-mode-guidance.md
                                   智能模式与消耗控制建议
references/visual-consistency.md   图片一致性规则
references/recurring-object-continuity.md
                                   重复关键道具连续性规则
references/prompt-templates.md     可复制提示词模板
references/case-study-bell-fruit.md
                                   示例案例沉淀
scripts/inspect_story_pptx.py      PPTX 检查脚本
```

## 开源初心

也许很多家长迟早都会遇到这样的时刻：幼儿园邀请家长进课堂、开放日分享、给孩子们讲一个故事。

我们不一定有很多时间，也不一定擅长做课件，但我们仍然希望认真准备，不敷衍孩子。

这个项目希望把一次认真准备的经验变成可复用的方法，让更多家长有能力、有信心为孩子们带去一场好的分享。

## License

MIT License
