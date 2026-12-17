# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-17）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：302 篇 → 领域命中 102 篇 → 开源合规 24 篇（顶会/顶刊 7 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. SyDH：面向音频驱动数字人的视听语音语料库
> 原标题：SyDH: An Audiovisual Speech Corpus of Audio-Driven Digital Humans
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-16 | **综合分**：98.26
- **作者**：Dinh Nam Pham, Alexander Wißmann, Jasmin Riegel, Tobias Reichenbach, Dorothea Kolossa
- **开源代码**：https://github.com/mtec-TUB/SyDH (★ 2)（已验证开源代码仓库（HF 关联 · C#））
- **论文链接**：https://arxiv.org/abs/2612.26353
- **核心摘要**：针对音频驱动数字人如何影响视听语音感知这一缺乏系统数据的问题，本文构建了 SyDH 大规模语料库：采用 Character Creator 建模、NVIDIA Audio2Face 生成口型动画、Unity 实时渲染的工业级流水线，产出 12 个数字人的 27,200 段视频（22.6 小时以上），并设置光照、表现力、面部对称性与时间平滑等变化子集。质量指标验证了高保真度，噪声环境下的自动视听语音识别实验显示出视听增益，可用于研究数字人对人类感知与交流的影响。
  - 采用 Character Creator + Audio2Face + Unity 的工业级流水线，保证与真实部署场景兼容的资产与渲染格式
  - 构建 12 个数字人、27,200 段视频（22.6 小时）大规模语料，覆盖光照、表现力、对称性与时域平滑等多维变化
  - 提供完整 Unity 工程与语料，并用噪声下视听语音识别实验验证视听增益，支撑虚数字人感知与人机交流研究
- **推荐理由**：开源数字人视听语料与可复现的 Audio2Face+Unity 生成流水线对数字人感知评测有价值，但论文属数据集构建而非动画驱动算法创新，技术贡献以工程与标注规模为主。

### 2. Ego-Exo4D 人体网格数据集：面向第一人称—第三人称同步采集的 4D 人体运动重建
> 原标题：Ego-Exo4D Human Meshes Dataset: 4D Human Motion Reconstruction for Ego-Exo Captures
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-09-24 | **综合分**：84.73
- **作者**：Abhiram Maddukuri, Georgios Pavlakos
- **开源代码**：https://github.com/Abhiram824/egoexo4d_human_meshes（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2609.30187 | **项目主页**：https://abhiram824.github.io/egoexo4d_human_meshes
- **核心摘要**：针对 Ego-Exo4D 仅有稀疏 3D 人体关键点标注、难以获取稠密人体运动的痛点，论文构建了大规模 4D 人体网格重建数据集 Ego-Exo4D-HM，并发布配套重建流程：从同步第一人称与多视角第三人称视频中恢复时序一致的稠密 SMPL 人体运动。该数据可直接支撑技能学习与评估、程序性活动理解和具身智能等下游任务，同时开源代码与文档以利于复现。
  - 提出面向同步 Ego-Exo 多视角视频的稠密人体网格重建流水线，将稀疏关键点升级为时序一致的 4D SMPL 运动。
  - 覆盖大规模真实场景的 4D 人体运动标注，填补 Ego-Exo4D 缺少稠密人体动捕的空白，服务技能评估与具身智能。
  - 重建流程、数据集与文档完整开源，便于复现与迁移到其他第一人称、多视角人体采集数据。
- **推荐理由**：顶会背景的大规模 4D 人体网格重建数据集，直接产出时序一致的 SMPL 稠密动作，并附完整开源的数据与处理流程，对数字人体重建、动捕与虚拟数字人驱动研究价值高。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** 从扩散到实时：面向小型自回归 Avatar 的音频驱动说话头视频角色无关蒸馏配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
2. **[arXiv]** TalkLikeYou：实时说话头生成中模仿目标人物的说话习惯 — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
3. **[arXiv]** 利用多模态大语言模型精炼含噪文本修饰符用于文化遗产组合图像检索 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
4. **[NeurIPS 2026]** PIS：基于姿态插值平滑性的蒙皮权重精修 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
5. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
6. **[AAAI 2027]** PUG：基于先验引导的各向异性表达性3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
7. **[NeurIPS 2026]** InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
8. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★78 | [原文](https://arxiv.org/abs/2611.26540)
