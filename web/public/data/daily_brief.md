# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-25）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：348 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 近距离接触：面向富接触具身交互的去中心化多智能体策略学习
> 原标题：Close encounters: decentralized multi-agent policy learning for contact-rich embodied interaction
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-22 | **综合分**：80.41
- **作者**：Robin Courant, Vicky Kalogeiton, Iasonas Kokkinos
- **开源代码**：https://github.com/robincourant/close-encounters (★ 0)（检测到开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2612.37736 | **项目主页**：https://www.lix.polytechnique.fr/vista/projects/2026_closeencounters_courant/
- **核心摘要**：该工作针对两个虚拟人富接触协作的难题——需主动建立接触、避免相互穿透，并仅凭第一人称局部观测持续自适应，且缺乏双人交互动捕数据。作者将其建模为去中心化多智能体控制任务，提出由单人运动数据学习共享潜在动作空间，在该空间内用集中式轨迹优化生成合成交互示范，再引导在线MARL训练，由单一策略服务双方。九个任务上，两接触成功率由40%提升至82%，四接触由20%提升至69%。
  - 共享潜在动作空间由单人运动数据学习，无需双人交互动捕数据即可支撑规划与控制
  - 在联合潜在空间做集中式轨迹优化合成示范，再用它初始化在线RL，解决稀疏接触奖励难题
  - 用单一策略服务两智能体并泛化到不同体型与初始姿态，四接触任务成功率近三倍提升
- **推荐理由**：面向双虚拟数字人的富接触交互合成与去中心化策略学习，方法新颖且开源，对可驱动Avatar的交互行为生成有直接借鉴价值。

### 2. PUG：先验引导各向异性的富有表现力3D高斯人体Avatar
> 原标题：PUG: Prior-Guided Anisotropy for Expressive 3D Gaussian Human Avatars
- **发表/状态**：AAAI 2027 | **发布日期**：2026-12-09 | **综合分**：123.69
- **作者**：Zhaoxin Shi, Shutong Zhou, Zhongyi Zhang, Yanpu Yu, Tianyi Wei, Weiming Zhang
- **开源代码**：https://github.com/ZhaoxinShi-beep/PUG (★ 2)（已验证开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2612.14184
- **核心摘要**：针对大关节运动下3D高斯人体Avatar易因光度量优化混淆中心偏移与各向异性渲染足迹、产生姿态相关几何的问题，PUG将变形场中的LBS几何转为detached先验，引导姿态相关各向异性并保留残差预测非运动学效应；进一步联合局部姿态与全局表情条件，在手脸关节密集区采用高分辨率变形场。三套多视角数据上保真度与感知质量优于代表性基线，驱动诊断减少非几何各向异性，并可泛化至单目视频驱动与未见姿态。
  - 将变形场中的LBS几何转为detached先验，引导高斯姿态相关旋转、收缩与各向异性，并保留残差分支。
  - 联合局部姿态与全局表情条件，在手脸关节密集区引入高分辨率变形场，提升表现力与细节。
  - 三套多视角数据上保真度与感知质量优于基线，驱动诊断降低非几何各向异性，并泛化至未见姿态。
- **推荐理由**：面向3DGS可驱动人体Avatar的核心痛点提出先验引导各向异性方案，实验充分且AAAI 2027开源，值得优先精读复现。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
2. **[NeurIPS 2026]** PIS：面向蒙皮权重精化的姿态插值平滑性约束 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
3. **[arXiv]** TokenBrush：基于Token调制的前馈3D高斯Avatar风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★12 | [原文](https://arxiv.org/abs/2612.13194)
4. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★81 | [原文](https://arxiv.org/abs/2611.26540)
5. **[arXiv]** GauBlend：基于单步扩散的动态高斯混合基实现单样本可驱动头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
6. **[arXiv]** SyDH：面向音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
7. **[arXiv]** Ani4D：从单目视频重建可动画的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
8. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
