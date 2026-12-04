# AvatarPulse · 3D Animatable Avatar 每日开源顶会论文雷达

面向 **3D Animatable Avatar（可驱动三维虚拟数字人）** 研究者的自动化每日论文工作流：每天自动从 **Hugging Face Daily Papers + arXiv** 抓取最新论文，优先筛选 **SIGGRAPH / SIGGRAPH Asia / ACM TOG / CVPR / ICCV / ECCV / NeurIPS / IEEE TPAMI / TVCG / 3DV** 等顶会顶刊，并**严格校验论文具备开源代码（含部分开源）**；每日 09:00 自动推送精选 **2 篇**至邮箱与飞书，同时提供一个兼顾**本地运行**与 **GitHub Pages 静态托管**的交互式展示页，并在页面内置**“闲暇探索 · 主动获取更多论文”**卡片式接口。

---

## 核心特性

- **精准聚焦 3D 数字人领域**：内置覆盖全身可驱动 Avatar（SMPL/SMPL-X）、头部与 Talking Head（FLAME）、3DGS 渲染与重光照、自动绑定/服装驱动、生成式数字人的多组 arXiv 检索式与词典权重（可在 [config/topics.yaml](config/topics.yaml) 自由定制）。
- **顶会/顶刊优先 + 强开源校验**：
  - 自动解析 arXiv `comment`、`journal_ref`、接收声明并结合 OpenAlex 补全会议/期刊信息，对 Tier-1/Tier-2 顶会顶刊大幅加权。
  - 自动提取并校验 GitHub / GitLab / Hugging Face 开源仓库链接，支持对项目主页 HTML 进行二次抓取挖掘代码仓库（自动过滤 Nerfies 等网页模板页脚链接），并识别“部分开源/推理代码”，严格过滤仅有“Code coming soon”占位声明的论文。
- **可选 LLM 智能精读（OpenAI 兼容接口）**：配置任意 OpenAI 兼容 API（OpenAI / DeepSeek / 硅基流动 / 通义千问等）后，自动为高分论文生成中文标题、150 字结构化精读摘要、3 条核心亮点、开源复现简评与相关度打分；**未配置 API Key 时无缝降级为规则打分与结构化摘要**。
- **每日 2 篇不打扰 + Web 端“闲暇探索”主动获取卡片**：
  - 每日定时推送严控 2 篇高价值开源论文，支持 **SMTP 邮件（HTML 排版）** 与 **飞书自定义机器人（交互卡片 + 可选签名校验）**，按渠道独立容错与去重幂等。
  - Web 页面提供专属 **「闲暇探索 · 主动获取更多 3D 数字人开源论文」** 交互卡片：
    - **一键展开今日候补精选池**：零延迟展开当日后台筛选出的其余高分开源论文。
    - **按需实时抓取更多论文（双模式自动适配）**：
      - **本地模式**（运行 `python -m backend.cli serve` 时自动连接 `/api/fetch-more`）：实时调用本地 Python 引擎检索 arXiv、校验开源代码，并可按需勾选 LLM 中文精读。
      - **GitHub Pages 纯静态模式**：自动切换浏览器在线直连 CORS 友好的 Hugging Face Daily Papers 与 GitHub 开源学术仓库接口，同样支持自定义关键词、仅看顶会、分页“再抓下一批”。

---

## 目录结构

```text
paper_remotation/
├── .env.example                          # 完整环境变量与凭据配置模板
├── requirements.txt                      # Python 后端依赖（兼容 Python 3.9+）
├── config/
│   └── topics.yaml                       # 3D 数字人领域检索式、关键词、顶会分级规则
├── backend/
│   ├── config.py                         # .env 与 topics.yaml 加载器
│   ├── http_client.py                    # 统一 HTTP 会话（自动兼容 Windows 本地代理）
│   ├── models.py                         # Paper 数据结构
│   ├── sources/                          # arXiv & Hugging Face Daily Papers 抓取器
│   ├── enrichment/                       # 顶会识别、开源代码校验、LLM 精读分析
│   ├── scorer.py                         # 综合打分引擎
│   ├── storage.py                        # JSON 持久化、历史归档与前端数据同步
│   ├── notifier/                         # SMTP 邮件、飞书交互卡片、去重幂等调度器
│   ├── pipeline.py                       # 每日工作流编排 & 按需抓取引擎
│   ├── local_server.py                   # 本地静态预览 + /api/fetch-more 实时抓论文服务
│   └── cli.py                            # 统一 CLI（fetch / notify / run / serve / validate）
├── scripts/
│   ├── run_daily.py                      # 便捷命令行入口
│   └── validate_setup.py                 # 配置、工作流与数据完整性自检脚本
├── data/                                 # 每日产出数据、历史归档与推送去重记录
│   ├── latest.json
│   ├── archive_index.json
│   ├── push_history.json
│   └── archive/YYYY-MM-DD.json
├── web/                                  # Vite + React + TypeScript 静态展示前端
│   ├── vite.config.ts                    # base: './'，本地与 GitHub Pages 双兼容
│   ├── public/data/                      # 自动同步的静态 JSON 数据
│   └── src/                              # 页面组件与双模式实时拉取服务
└── .github/workflows/
    └── daily-paper-radar.yml             # 每日 09:00（北京时间）自动化抓取+部署+推送
```

---

## 一、本地安装与快速启动

### 环境要求

- Python `3.9+`
- Node.js `18+`（推荐 `20+` / `22+`）

### 1. 创建虚拟环境并安装依赖

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

cd web
npm install
cd ..
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cd web && npm install && cd ..
```

### 2. 配置环境变量 `.env`

复制模板文件并按需填写（**严禁将 `.env` 提交到 Git**）：

```powershell
Copy-Item .env.example .env
```

- **零配置先体验**：哪怕暂不填任何 API Key 或推送凭据，也可以直接运行抓取、构建与本地浏览（自动使用规则打分与结构化摘要）。
- **接入 LLM 中文精读**：在 `.env` 中填入 `LLM_API_KEY`、`LLM_BASE_URL` 和 `LLM_MODEL`（支持任意 OpenAI 兼容服务）：
  - DeepSeek：`LLM_BASE_URL=https://api.deepseek.com/v1`，`LLM_MODEL=deepseek-chat`
  - OpenAI：`LLM_BASE_URL=https://api.openai.com/v1`，`LLM_MODEL=gpt-4o-mini`
  - 硅基流动：`LLM_BASE_URL=https://api.siliconflow.cn/v1`，`LLM_MODEL=Qwen/Qwen2.5-72B-Instruct`
  - 阿里云百炼：`LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1`，`LLM_MODEL=qwen-plus`

### 3. 执行抓取、构建前端并本地启动查看

```powershell
# 1) 抓取最新 3D Avatar 开源论文并同步数据至 web/public/data/
python -m backend.cli fetch

# 2) 构建 Vite 静态页面（产物位于 web/dist/）
cd web
npm run build
cd ..

# 3) 启动本地一体化服务（同时托管展示页 + 开启 /api/fetch-more 实时抓论文引擎）
python -m backend.cli serve
```

启动后在浏览器访问 `http://127.0.0.1:8080/` 即可：
- 浏览当日 Top 2 精选与候补开源论文池；
- 点击右上角「刷新今日」或页面中部的「闲暇探索 · 主动获取更多论文」卡片实时拉取新论文（页面右上角会显示绿色 **「本地深度引擎已连接」**）。

> 如需前端热更新开发：保持一个终端运行 `python -m backend.cli serve`，另开终端在 `web/` 目录运行 `npm run dev`，访问 `http://localhost:5173/`（已配置 `/api` 代理至 `127.0.0.1:8080`）。

### 4. 手动测试消息推送

```powershell
# 演练模式：仅校验配置并渲染邮件/飞书卡片，不真实发送
python -m backend.cli notify --dry-run

# 真实触发推送（受每日幂等去重保护，同一天/同一批论文不会重复发送）
python -m backend.cli notify

# 仅测试单个渠道，或使用 --force 忽略去重记录强制重推
python -m backend.cli notify --channel feishu --force
python -m backend.cli notify --channel email --force

# 一键执行“抓取 + 推送”
python -m backend.cli run
```

---

## 二、邮件与飞书推送凭据配置

### 1. 邮件推送（SMTP）

在 `.env`（或 GitHub Secrets/Variables）中开启 `ENABLE_EMAIL_NOTIFY=true` 并填写：

| 变量名 | 说明 | 常见示例 |
| :--- | :--- | :--- |
| `ENABLE_EMAIL_NOTIFY` | 邮件推送开关 | `true` |
| `SMTP_HOST` | SMTP 服务器地址 | QQ邮箱：`smtp.qq.com` / 163：`smtp.163.com` / Gmail：`smtp.gmail.com` |
| `SMTP_PORT` | SMTP 端口 | SSL 用 `465`；STARTTLS 用 `587` |
| `SMTP_USE_SSL` | 是否 SSL 直连 | `465` 填 `true`；`587` 填 `false` |
| `SMTP_USER` | 发件人邮箱账号 | `your_name@qq.com` |
| `SMTP_PASS` | **邮箱授权码 / 应用专用密码**（非登录密码） | QQ 邮箱请在「设置 → 账户 → POP3/SMTP 服务」开启并获取 16 位授权码 |
| `EMAIL_FROM` | 发件人地址（可留空，默认同 `SMTP_USER`） | `your_name@qq.com` |
| `EMAIL_TO` | 收件人邮箱（多个用英文逗号 `,` 分隔） | `me@example.com,teammate@example.com` |

### 2. 飞书推送配置（支持两种模式，二选一即可）

- **方式 A：飞书群自定义机器人 Webhook（推荐新开机器人）**
  1. 在飞书群聊右上角点击 **设置 → 群机器人 → 添加机器人 → 自定义机器人**。
  2. 复制 **Webhook 地址** 填入 `FEISHU_WEBHOOK_URL`；若勾选了「签名校验」，将密钥填入 `FEISHU_WEBHOOK_SECRET`。
  3. 将 `ENABLE_FEISHU_NOTIFY` 设为 `true`。
- **方式 B：复用已有的飞书自建应用机器人（例如此前给 OpenClaw 配置的机器人）**
  1. 将该机器人拉入目标飞书群聊。
  2. 在 [飞书开放平台](https://open.feishu.cn/app) 打开对应应用 → **凭证与基础信息**，复制 `App ID` 与 `App Secret` 分别填入 `.env` 的 `FEISHU_APP_ID` 与 `FEISHU_APP_SECRET`。
  3. 确保该应用已开启群发消息权限（`im:message`、`im:message:send_as_bot`、`im:chat:readonly`——原 OpenClaw 机器人通常已具备）。
  4. 可运行 `python -m backend.cli feishu-chats` 自动查看该机器人所在群列表及 `chat_id`；留空 `FEISHU_CHAT_ID` 时会自动发送到机器人所在的第一个群，也可填 `FEISHU_CHAT_ID` 或 `FEISHU_CHAT_NAME` 精确指定目标群。
  5. 将 `ENABLE_FEISHU_NOTIFY` 设为 `true`。

### 3. ChatGPT Dot 每日主动推送联动

项目每次抓取后都会同步产出 AI 友好的每日简报 [`data/daily_brief.md`](data/daily_brief.md)，支持 **ChatGPT Dot** 通过 GitHub 连接器直接读取私有仓库并在每日 `09:10` 主动向您推送、支持连续追问论文与代码。完整配置与一键提示词见 [docs/chatgpt-dot-setup.md](docs/chatgpt-dot-setup.md)。

---

## 三、部署到 GitHub Pages 与开启每日自动推送

项目前端已使用相对路径（`vite.config.ts` 默认 `base: './'`，静态数据使用 `./data/*.json`），无需修改代码即可直接托管在 `https://<username>.github.io/<repo>/`。

### 1. 推送代码到 GitHub 仓库

```bash
git init
git add .
git commit -m "feat: initialize AvatarPulse 3D Avatar paper workflow"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

### 2. 开启 GitHub Pages

进入 GitHub 仓库 → **Settings → Pages → Build and deployment**：
- 将 **Source** 设置为 **`GitHub Actions`**。

### 3. 配置 GitHub Secrets 与 Variables

进入仓库 **Settings → Secrets and variables → Actions**：

#### Secrets（敏感凭据，加密存储）

| Secret 名称 | 必填性 | 说明 |
| :--- | :---: | :--- |
| `LLM_API_KEY` | 推荐 | OpenAI 兼容模型 API Key（留空则自动降级为规则摘要） |
| `SMTP_USER` | 邮件必填 | SMTP 发件邮箱账号 |
| `SMTP_PASS` | 邮件必填 | SMTP 授权码 / 应用专用密码 |
| `EMAIL_TO` | 邮件必填 | 收件人邮箱（逗号分隔） |
| `EMAIL_FROM` | 可选 | 发件人邮箱（不填默认使用 `SMTP_USER`） |
| `FEISHU_WEBHOOK_URL` | 飞书必填 | 飞书自定义机器人 Webhook URL |
| `FEISHU_WEBHOOK_SECRET` | 可选 | 飞书签名校验密钥（若开启签名则必填） |

#### Variables（非敏感业务参数）

| Variable 名称 | 默认值 | 说明 |
| :--- | :--- | :--- |
| `ENABLE_EMAIL_NOTIFY` | `false` | 设为 `true` 启用每日邮件推送 |
| `SMTP_HOST` | 空 | 如 `smtp.qq.com` / `smtp.gmail.com` |
| `SMTP_PORT` | `465` | `465`（SSL）或 `587`（STARTTLS） |
| `SMTP_USE_SSL` | `true` | 与端口对应 |
| `ENABLE_FEISHU_NOTIFY` | `false` | 设为 `true` 启用每日飞书卡片推送 |
| `LLM_BASE_URL` | `https://api.openai.com/v1` | OpenAI 兼容接口 Base URL（如 DeepSeek / 硅基流动） |
| `LLM_MODEL` | `gpt-4o-mini` | 模型名称（如 `deepseek-chat`） |
| `DAILY_PUSH_LIMIT` | `2` | 每日单次推送论文篇数上限 |
| `SITE_URL` | 自动获取 Pages 地址 | 可选覆盖推送消息中的 Web 页面链接 |

### 4. 手动触发首次运行与调试

进入仓库 **Actions → Daily 3D Avatar Paper Radar → Run workflow**：
- 首次部署建议先勾选 `dry_run_notify: true` 测试页面构建与 GitHub Pages 部署；
- 确认页面可正常访问后，取消勾选并再次运行即可验收邮件与飞书真实推送。

---

## 四、修改定时任务与研究领域配置

### 1. 修改每日定时推送时间

编辑 [.github/workflows/daily-paper-radar.yml](.github/workflows/daily-paper-radar.yml) 中的 `cron` 表达式（GitHub Actions 使用 **UTC 时间**，北京时间 = UTC + 8 小时）：

```yaml
on:
  schedule:
    - cron: '0 1 * * *'   # 北京时间 09:00（当前默认）
    # - cron: '30 0 * * *' # 北京时间 08:30
    # - cron: '0 2 * * *'  # 北京时间 10:00
```

### 2. 自定义研究关键词、子方向与顶会权重

编辑 [config/topics.yaml](config/topics.yaml)：
- `sources.arxiv.queries`：增删 arXiv 检索式（例如新增 `neural garment`、`4D gaussian`、`relightable head`）；
- `domain_keywords`：调整核心短语与技术词权重；
- `venues.tier1` / `venues.tier2`：增删顶会/顶刊正则及对应加分权重；
- `filtering.require_open_source`：默认为 `true`（强制要求开源代码，含部分开源）。

---

## 五、自检与排错

```powershell
# 校验 YAML、GitHub Actions 语法、数据完整性与前端相对路径
python scripts/validate_setup.py

# 查看当前配置与数据状态
python -m backend.cli validate
```

- **避免重复推送**：系统将每日各渠道已推送的论文 ID 记录在 `data/push_history.json` 中（工作流运行后会自动提交回仓库）；如果当天需要重测推送，请添加 `--force` 参数。
- **单渠道故障隔离**：若同时开启邮件与飞书，任一渠道凭据缺失或网络异常都会输出明确错误日志，不会阻塞另一渠道推送。
