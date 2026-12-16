# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-16）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：270 篇 → 领域命中 103 篇 → 开源合规 22 篇（顶会/顶刊 7 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. Ego-Exo4D 人体网格数据集：面向第一人称-第三人称同步采集的 4D 人体运动重建
> 原标题：Ego-Exo4D Human Meshes Dataset: 4D Human Motion Reconstruction for Ego-Exo Captures
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-09-24 | **综合分**：85.5
- **作者**：Abhiram Maddukuri, Georgios Pavlakos
- **开源代码**：https://github.com/Abhiram824/egoexo4d_human_meshes（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2609.30187 | **项目主页**：https://abhiram824.github.io/egoexo4d_human_meshes
- **核心摘要**：针对 Ego-Exo4D 仅提供稀疏 3D 人体姿态标注、从多视角视频重建稠密人体运动困难的问题，本文构建了大规模 4D 人体网格数据集 Ego-Exo4D-HM，并开源配套的从 Ego-Exo 同步采集重建稠密 SMPL 序列的管线。该数据集覆盖第一人称与多视角第三人称同步视频，输出帧级、时序一致的人体网格，为技能学习、程序性活动理解与具身智能提供稠密运动基础与统一评测资源。
  - 面向 Ego-Exo 同步多视角采集设计的 4D 人体网格重建管线，可从稀疏姿态标注恢复稠密时序 SMPL 运动
  - 兼顾第一人称与第三人称视角的遮挡、剧烈视角差异等难点，输出帧级时序一致的人体网格序列，支撑活动理解与动作评估
  - 作为大规模 4D 人体运动标注数据集，覆盖丰富技能活动场景，提供统一基准，并开源代码与文档，便于复现与二次开发
- **推荐理由**：这是一篇顶会级资源型工作，提供大规模 Ego-Exo 同步 4D 人体网格数据与可复现重建管线，对虚拟数字人运动捕捉、第一人称-第三人称 Avatar 驱动与评测具有直接价值。

### 2. 像你一样说话：实时说话头生成中的个性化说话习惯模仿
> 原标题：Talk Like You: Imitating How You Speak in Real-Time Talking Head Generation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-05 | **综合分**：75.34
- **作者**：Baiqin Wang, Zhixing Ding, Jijie Li, Jiankuo Zhao, Zhen Lei, Xiangyu Zhu
- **开源代码**：https://github.com/BQ-Wang0511/TalkLikeYou（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2610.06658 | **项目主页**：https://bq-wang0511.github.io/TalkLikeYou/
- **核心摘要**：针对现有说话头生成虽具高保真与口型同步、却忽略个体说话习惯、导致面部动作趋同的问题，本文提出TalkLikeYou，在动作空间建模细粒度说话习惯，并采用仅需单步采样的Flow Matching实现实时生成；通过两阶段模仿学习捕捉习惯间细微差异，支持以数据集预设风格或参考视频指定目标习惯，同时提出PLAD指标评估模仿准确性与生成多样性。实验表明其可实时生成高质量说话头并显著提升习惯模仿效果。
  - 在动作空间建模个体说话习惯，结合单步Flow Matching实现实时生成。
  - 两阶段模仿学习捕捉细粒度习惯差异，支持预设风格或参考视频指定目标说话风格。
  - 提出PLAD发音轴投影指标，实验显示实时高质量生成并显著提升个性化习惯模仿。
- **推荐理由**：面向实时说话头生成的个性化说话习惯模仿，动作空间建模、单步Flow Matching与开源代码对数字人Avatar研究复现价值高。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[arXiv]** 基于多模态大模型的语言修饰语精炼：面向文化遗产组合图像检索的噪声文本增强 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
2. **[ACM TOG]** EDGAR：通过合成失败样本实现高效扩散驱动的高斯Avatar精细化 — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
3. **[NeurIPS 2026]** PIS：基于姿态插值平滑性的蒙皮权重细化 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
4. **[AAAI 2027]** PUG：先验引导的各向异性建模用于高表现力3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
5. **[NeurIPS 2026]** InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
6. **[arXiv]** TokenBrush: 基于Token调制的单次前向3D高斯Avatar风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★10 | [原文](https://arxiv.org/abs/2612.13194)
7. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★78 | [原文](https://arxiv.org/abs/2611.26540)
8. **[ECCV 2026]** DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
