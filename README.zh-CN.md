# ClawDayDayUp / 龙虾天天向上

OpenClaw / ServerClaw 的每日演化引擎。

已确认仓库地址：

- `https://github.com/davidliuzhibo/clawdaydayup`

这是一个可安装、可复用的 OpenClaw / ServerClaw 演化策略项目。  
它关注的不是“能不能发现 skill”，而是下面这些更实际的问题：

- 如何从多个来源持续发现能力
- 如何用可解释规则做评分和排序
- 如何避免每天重复安装近似能力
- 如何在高质量日自动放宽安装数量
- 如何把用户真正关心的领域写进长期偏好

## 当前支持的来源

- OpenClaw Usecases
- Awesome OpenClaw Skills
- ClawHub
- EvoMap
- Tencent SkillHub
- 本地种子能力
- 失败样本反推草稿

## 当前支持的评分维度

- 基础相关性
- 目标标签重合
- 关键词命中
- 来源形态加分
- EvoMap 质量信号
- 战略兴趣域加分
- 重复能力惩罚
- 安装后真实使用反馈

## 当前默认兴趣域

- 媒体内容
- 图文生成
- 视频处理
- 设计
- 发布分发
- 市场营销
- SEO
- 社交传播

## 使用方式

```bash
pip install -e .
clawdaydayup print-matrix
clawdaydayup preview-limit --high-score-count 12
clawdaydayup install-policy --project-root /path/to/openclaw
```

## 快速开始

见 [examples/quickstart.md](./examples/quickstart.md)。

## 发布说明

见 [docs/publishing.md](./docs/publishing.md)。

## 仓库补充文件

- `SECURITY.md`：安全范围与提交流程
- `.github/workflows/ci.yml`：基础 CI
- `.github/ISSUE_TEMPLATE/bug_report.md`：问题模板
- `docs/publishing.md`：发布前核对说明

## 适用场景

- 你想给 OpenClaw / ServerClaw 一套更稳的每日演化策略
- 你想让安装数量在强日自动放宽
- 你想把 SkillHub / EvoMap 这类新来源纳入来源池
- 你想把“内容生产 / 营销 / 发布”等偏好写进评分体系

兼容说明：

- 主 CLI 名称：`clawdaydayup`
- 保留兼容 CLI：`serverclaw-evolution-matrix`
