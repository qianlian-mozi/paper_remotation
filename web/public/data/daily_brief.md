# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-24）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：289 篇 → 领域命中 79 篇 → 开源合规 18 篇（顶会/顶刊 4 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. FlashMotion：超高速长时序3D人体运动生成
> 原标题：FlashMotion: Ultra-Fast Long-Term 3D Motion Generation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-11-10 | **综合分**：86.36
- **作者**：Kaixing Yang, Xulong Tang, Ronghui Li, Xiangyue Zhang, Ziqiao Peng, Mingshuang Luo et al.
- **开源代码**：https://github.com/Sun-Happy-YKX/FlashMotion-release（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2611.13626 | **项目主页**：https://sun-happy-ykx.github.io/FlashMotion-Project/
- **核心摘要**：针对紧推理预算下长时序3D人体运动生成受采样步数多和长序列开销大的瓶颈，提出FlashMotion协同框架：用融合运动学/动力学约束的3D运动空间MeanFlow实现少步生成，结合Adaptive Soft掩码保持时序连贯，并设计轻量非自回归BiMamba、条件引导状态选择与AdaIN融合增强跨模态对齐；在文本、音乐和语音驱动任务上兼顾质量与效率达SOTA。
  - 提出3D运动空间MeanFlow建模，并引入运动学与动力学一致性约束，实现高质量少步长时序生成
  - 设计Adaptive Soft掩码与轻量非自回归BiMamba架构，配合条件引导状态选择和AdaIN跨模态融合
  - 统一覆盖文本到运动、音乐到舞蹈、语音到手势任务，长时序生成质量与推理效率均达SOTA
- **推荐理由**：面向3D可驱动人体运动生成，兼顾长时序、少步高效与多模态驱动且已开源，适合数字人动画与实时交互研究精读复现。

### 2. AvatarAnyone：基于 YouTube 视频的智能体驱动分层网格 Avatar 重建
> 原标题：AvatarAnyone: Agentic Reconstruction of Mesh-Based Layered Avatars from YouTube Video
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-11-23 | **综合分**：80.77
- **作者**：Aymen Mir, Peter Wonka, Stefanos Zafeiriou, Rıza Alp Güler
- **开源代码**：https://github.com/miraymen/avataranyone_code（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2611.30777 | **项目主页**：https://miraymen.github.io/avataranyone
- **核心摘要**：针对日常 YouTube 视频中服装类别、款式与层次差异大、固定流水线难以适配的问题，提出用 AI 智能体预测服装类别、款式与层序并分阶段定制优化，重建叠在身体网格上的分层衣物与鞋履网格 Avatar。方法支持换装渲染、布料仿真及导入 Blender/Unreal/MuJoCo，在约150个视频与四个数据集上优于现有单目可动网格重建方法。
  - 核心技术：AI 智能体为每个人预测服装类别、款式与层次，自动选择初始化并分阶段定制网格优化流程。
  - 表征与动画：衣物和鞋履为独立分层网格，支持换装、姿态驱动、布料仿真及与物体接触建模。
  - 实验与效率：基于约150个 YouTube 视频和四个数据集超越现有单目可动网格方法，可直接导入 Blender、Unreal Engine 与 MuJoCo。
- **推荐理由**：面向单目 YouTube 视频的分层网格可动 Avatar 重建，智能体定制优化与布料仿真、引擎兼容性突出且已开源，值得优先精读与复现。

## 今日开源候补精选池（共 16 篇，前 8 篇速览）

1. **[arXiv]** 近距离接触：面向接触密集型具身交互的去中心化多智能体策略学习 — [代码](https://github.com/robincourant/close-encounters) ★0 | [原文](https://arxiv.org/abs/2612.37736)
2. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
3. **[NeurIPS 2026]** PIS：面向蒙皮权重精修的姿态插值平滑性约束 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
4. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★80 | [原文](https://arxiv.org/abs/2611.26540)
5. **[arXiv]** GauBlend：基于一步扩散与动态高斯混合基的单样本可动画头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
6. **[arXiv]** OrdiHand-GS：序数引导跟踪与手部精修高斯Avatar用于数字手语者 — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
7. **[arXiv]** Ani4D：从单目视频重建可动画4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
8. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
