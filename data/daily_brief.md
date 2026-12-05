# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-05）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：392 篇 → 领域命中 96 篇 → 开源合规 21 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. AURA：面向实时虚拟数字人的音频驱动流式说话头 Avatar 生成
> 原标题：AURA: AUdio-dRiven streaming Avatar
- **发表/状态**：BMVC 2026 | **发布日期**：2026-11-19 | **综合分**：137.29
- **作者**：Nathaniel Cohen, Nicolas Dufour, Amélie Royer, Alasdair Newson, Patrick Pérez
- **开源代码**：https://github.com/kyutai-labs/aura (★ 73)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.26540 | **项目主页**：https://kyutai.org/aura
- **核心摘要**：针对音频驱动视频扩散模型需数十步去噪、依赖多秒音频前瞻而难以流式低延迟生成的问题，AURA 采用逐块生成与滚动 KV 缓存，仅用当前音频块即可因果生成说话头视频，并通过两阶段蒸馏（因果对齐+带反向模拟的 DMD）压缩扩散步数。1.3B 模型单卡实时输出 576p@20.7fps，较双向教师快 23 倍，5B 模型 720p 达 9.7fps、快 17 倍。
  - 逐块自回归生成搭配滚动 KV 缓存，仅依赖当前音频块，实现严格因果低延迟流式推理。
  - 两阶段蒸馏：先用分块滑动窗口因果掩码对齐教师轨迹，再用 DMD 与反向模拟补齐画质。
  - 1.3B 单卡 576p 实时 20.7fps，5B 720p 9.7fps，较教师加速 23×/17×，适配交互 Avatar。
- **推荐理由**：BMVC 2026 音频驱动流式说话头视频生成工作，实时性显著且权重与数据全开源，对可驱动数字人和虚拟助手落地价值高。

### 2. DSAR：面向照片级可动画 Avatar 的衣物时序动力学双流自回归建模
> 原标题：DSAR: Dual-Stream Autoregressive Modeling of Temporal Cloth Dynamics for Photorealistic Animatable Avatars
- **发表/状态**：ECCV 2026 | **发布日期**：2026-08-11 | **综合分**：132.04
- **作者**：Haozhong Xiong, Yao Yu, Yu Zhou, Sidan Du
- **开源代码**：https://github.com/DSAR-0810/DSAR (★ 1)（通过 Hugging Face Papers 关联仓库验证）
- **论文链接**：https://arxiv.org/abs/2608.10500 | **项目主页**：https://dsar-0810.github.io/
- **核心摘要**：针对 RGB 视频构建可动画数字人时衣物动态易过平滑、在分布外姿态产生伪影的问题，本文指出关键在于忽视衣物物理的时序因果性。提出双流自回归框架：几何流传播上一帧表面位移，状态流结合记忆库历史状态与当前特征，并以运动自适应聚合处理空间变化动态、自适应正则平衡平滑与灵活。实验在挑战数据集上显著提升渲染质量、时序一致性与跨分布运动泛化能力。
  - 双流自回归：几何流传播上帧表面位移，状态流经记忆库融合历史隐状态，显式建模衣物时序因果。
  - 引入运动自适应聚合与自适应正则，按空间变化动态融合双流特征，兼顾衣物平滑性与形变灵活性。
  - 在挑战数据集上提升渲染真实感、时序一致性与分布外姿态泛化，验证时序因果建模对衣物动态的有效性。
- **推荐理由**：ECCV 2026 可动画 Avatar 工作，直击衣物时序因果建模痛点并开源，适合精读复现其双流自回归与记忆库设计。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[ECCV 2026]** DiGS-Avatar：基于UV空间扩散的单图可动画3D人体重建 — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
2. **[Pacific Graphics 2026]** MGAvatar：基于网格绑定高斯的人头 Avatar 几何与外观建模 — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
3. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
4. **[arXiv]** GauBlend：基于单步扩散动态高斯混合基的一次性可动画头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** OrdiHand-GS：序数引导跟踪与手部精细化高斯Avatar用于数字手语者 — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
6. **[arXiv]** FlashMotion：超高速长时程3D人体动作生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
7. **[arXiv]** HumanSkill-4D: Training-Free Language Querying of Animatable Gaussian Avatars in Space and Time — [代码](https://github.com/aigc3d/LHM-plusplus) ★732 | [原文](https://arxiv.org/abs/2610.24452)
8. **[NeurIPS 2026]** GLARE: Generating Listening Heads with Appropriate Reactions — [代码](https://github.com/lzk901372/glare) | [原文](https://arxiv.org/abs/2609.40317)
