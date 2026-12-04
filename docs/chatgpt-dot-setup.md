# ChatGPT Dot 每日主动推送配置指南

由于 OpenAI **ChatGPT Dot** 目前尚未开放外部直接写入的 Inbound Webhook/Push API，最稳定且体验最好的联动方式是让 **ChatGPT Dot 连接本 GitHub 私有仓库（或公开后的 GitHub Pages）**，由 GitHub Actions 在每日 `09:00` 产出最新精读简报 [`data/daily_brief.md`](../data/daily_brief.md)，再由 ChatGPT Dot 在每日 `09:10` 自动读取并通过 **ChatGPT App / 邮件 / 短信** 主动推送给您，且可直接继续追问论文细节与代码实现。

## 配置步骤（约 2 分钟）

1. **在 ChatGPT 中授权连接 GitHub 仓库**
   - 打开 [chatgpt.com](https://chatgpt.com) → 左下角头像 → **Settings → Connected Apps / Connectors → GitHub → Connect**。
   - 授权时仅勾选本私有仓库（如 `qianlian-mozi/paper_remotation`），安全最小权限。
2. **创建或打开您的科研专属 Dot，发送以下配置指令**：

```text
请帮我设置一个每日定时任务（Scheduled Task）：
- 触发时间：每天北京时间 09:10
- 任务内容：读取我已连接的 GitHub 私有仓库 `qianlian-mozi/paper_remotation` 中的 `data/daily_brief.md`（如需更多信息可查看 `data/latest.json`）。
- 推送方式：主动向我发送每日推送通知，整理出今日精选的 2 篇 3D Animatable Avatar 开源论文（包含中文标题、顶会/顶刊、开源代码链接、核心方法与亮点、以及你基于 3D 数字人研究视角的 1 句点评）。
- 互动要求：如果今天的内容与昨天相同，只简短提醒并从 `今日开源候补精选池` 中额外挑 1 篇我还没看过的论文补充给我；我回复论文编号时，你可以继续帮我深入拆解公式、代码结构或复现步骤。
```

3. **开启通知渠道**
   - 在 Dot 设置中开启 **Mobile/Web Push 通知**（或绑定邮件/短信提醒），即可每天 09:10 收到推送。
   - 待 OpenAI 正式开放 **Dot 专属接收邮箱（Dedicated Email Address）** 后，也可直接将该邮箱填入本项目的 `EMAIL_TO` 环境变量，实现 SMTP 自动投递至 Dot。
