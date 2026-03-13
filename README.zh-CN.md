# ClawDayDayUp / 龙虾天天向上

OpenClaw / ServerClaw 的每日演化引擎。

[English README](./README.md)

已确认仓库：

- `https://github.com/davidliuzhibo/clawdaydayup`

`ClawDayDayUp` 是公开项目名，`龙虾天天向上` 是中文品牌名。

这个项目关注的不是“能不能发现新 skill”，而是下面这些更实际的问题：

- 如何从多个来源持续发现能力
- 如何用可解释规则做评分和排序
- 如何避免每天重复安装近似能力
- 如何在高质量日期自动放宽安装数量
- 如何把长期兴趣方向写进评判标准

## 它能带来什么

- 多来源候选接入：
  - OpenClaw Usecases
  - Awesome OpenClaw Skills
  - ClawHub
  - EvoMap
  - Tencent SkillHub
  - 本地种子能力
  - 失败样本反推草稿
- 可解释的规则评分
- 动态每日安装上限
- 可信域名白名单
- 面向媒体内容、图文、视频、发布、营销的战略兴趣加分
- 重复能力惩罚
- 安装后的真实使用反馈加权

## 为什么要做这个

很多“每日演化”系统只停留在“发现了什么新东西”。

真正困难的是后半段：

- 不同来源的候选如何放在同一标准下比较
- 如何避免装一堆名字不同但能力高度重叠的东西
- 如何在强日更积极、在普通日保持克制
- 如何保证策略长期贴合操作者真正关心的方向

## 当前评分模型

当前矩阵包含：

- 基础相关性评分
- 目标标签重合
- 关键词加分
- 来源形态加分
- EvoMap 的 `confidence / GDI / streak` 信号
- 战略兴趣加分
- 重复能力惩罚
- 安装后使用反馈加权

当前默认战略兴趣词包括：

- `media`
- `content`
- `video`
- `image`
- `design`
- `marketing`
- `campaign`
- `seo`
- `social`
- `publishing`
- `brand`
- `distribution`

## 动态安装上限

设 `N = 当天 score >= 0.85 的候选数量`。

- 如果 `N < 10`，安装 `10`
- 如果 `10 <= N <= 20`，安装 `N`
- 如果 `N > 20`，安装 `20`

等价公式：

`effective_limit = max(10, min(20, N))`

## 为什么默认阈值是 `0.85`

基于真实候选池观察：

- `0.75` 太宽松，很多天会直接把上限打满到 `20`
- `0.85` 更平衡，既能在强日自动扩容，也不会每天过度扩张

## 仓库结构

- `SKILL.md`：OpenClaw / Codex 风格的 skill 说明
- `skill.py`：skill 运行入口
- `pyproject.toml`：Python 包元数据
- `src/serverclaw_evolution_matrix/`：实际可安装包
- `templates/`：给宿主项目合并的策略模板
- `examples/`：示例配置与使用说明
- `examples/quickstart.md`：最短安装路径
- `examples/host_project_checklist.md`：宿主项目校验清单
- `docs/publishing.md`：发布说明
- `docs/github-publish-handoff.md`：首次公开发布前的核对清单
- `docs/github-release-copy-v0.1.0.md`：GitHub 首发文案建议
- `docs/release-plan-v0.1.0.md`：首版发布定位
- `tests/`：包级验证
- `scripts/`：辅助脚本
- `CONTRIBUTING.md`：贡献规则
- `CHANGELOG.md`：版本记录起点
- `SECURITY.md`：安全范围与提交流程
- `.github/workflows/ci.yml`：基础 CI

## 快速开始

### 作为 Python 包安装

```bash
pip install -e .
clawdaydayup print-matrix
clawdaydayup print-matrix-text
clawdaydayup preview-limit --high-score-count 12
clawdaydayup install-policy --project-root /path/to/openclaw
```

### 作为 skill 仓库使用

把这个仓库同步到 OpenClaw / ServerClaw 的 skills 或 marketplace 目录后，执行：

```bash
python scripts/install_policy.py --project-root /path/to/openclaw
```

这样会把每日演化策略合并进目标项目，而不是粗暴覆盖已有来源。

## 把策略注入已有项目

```bash
clawdaydayup install-policy --project-root /path/to/openclaw
```

它会写入或合并：

- `config/evolution_policy.json`

并确保这些关键配置存在：

- `evomap_ranked_assets`
- 动态安装上限设置
- 战略兴趣词
- 重复能力惩罚 / 使用反馈字段
- 允许域名 `evomap.ai`

## 常用命令

```bash
clawdaydayup print-matrix
clawdaydayup preview-limit --high-score-count 12
clawdaydayup install-policy --project-root /path/to/openclaw
```

## 更多文档

- 示例策略：[examples/evolution_policy.example.json](./examples/evolution_policy.example.json)
- 快速开始：[examples/quickstart.md](./examples/quickstart.md)
- 宿主校验：[examples/host_project_checklist.md](./examples/host_project_checklist.md)
- 发布说明：[docs/publishing.md](./docs/publishing.md)
- GitHub 交接：[docs/github-publish-handoff.md](./docs/github-publish-handoff.md)
- 首发文案：[docs/github-release-copy-v0.1.0.md](./docs/github-release-copy-v0.1.0.md)
- 版本计划：[docs/release-plan-v0.1.0.md](./docs/release-plan-v0.1.0.md)

## 当前状态

这个仓库已经具备可发布、可安装、可复用的骨架，可以作为：

1. 独立 Python 包
2. skill 风格项目
3. OpenClaw / ServerClaw 的策略引擎补丁包

兼容说明：

- 主 CLI：`clawdaydayup`
- 保留兼容 CLI：`serverclaw-evolution-matrix`
