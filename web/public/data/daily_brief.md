# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-04）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：431 篇 → 领域命中 96 篇 → 开源合规 21 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. AURA：面向虚拟数字人的音频驱动低延迟流式视频生成
> 原标题：AURA: AUdio-dRiven streaming Avatar
- **发表/状态**：BMVC 2026 | **发布日期**：2026-11-19 | **综合分**：136.26
- **作者**：Nathaniel Cohen, Nicolas Dufour, Amélie Royer, Alasdair Newson, Patrick Pérez
- **开源代码**：https://github.com/kyutai-labs/aura (★ 72)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.26540 | **项目主页**：https://kyutai.org/aura
- **核心摘要**：针对音频驱动视频扩散模型需多秒音频前瞻与数十步去噪、难以低延迟流式生成的问题，AURA 采用滚动 KV cache 与分块因果注意力逐块生成视频，仅需当前音频块即可起播；并通过轨迹对齐与反向模拟 DMD 两阶段蒸馏压缩扩散步数。AURA 1.3B 在单卡实现 576p 实时 20.7fps，较双向教师快 23 倍；5B 以 9.7fps 流式输出 720p，质量匹配 TalkVerse 教师且快 17 倍。
  - 滚动 KV cache 与分块因果注意力实现逐块流式生成，无需多秒音频前瞻
  - 轨迹对齐蒸馏加反向模拟 DMD，显著压缩扩散步数并缩小因果学生质量差距
  - 1.3B 单卡 576p 实时 20.7fps，5B 720p 达 9.7fps，较教师加速 17–23 倍
- **推荐理由**：BMVC 2026 开源流式音频驱动 Avatar 工作，单卡实时且权重与数据齐全，适合精读和复现。

### 2. DSAR：面向逼真可驱动数字人的时序布料动态双流自回归建模
> 原标题：DSAR: Dual-Stream Autoregressive Modeling of Temporal Cloth Dynamics for Photorealistic Animatable Avatars
- **发表/状态**：ECCV 2026 | **发布日期**：2026-08-11 | **综合分**：132.3
- **作者**：Haozhong Xiong, Yao Yu, Yu Zhou, Sidan Du
- **开源代码**：https://github.com/DSAR-0810/DSAR (★ 1)（通过 Hugging Face Papers 关联仓库验证）
- **论文链接**：https://arxiv.org/abs/2608.10500 | **项目主页**：https://dsar-0810.github.io/
- **核心摘要**：现有RGB视频驱动的可驱动数字人方法忽视布料物理中的时序因果性，仅从当前骨架姿态回归外观，导致表面过平滑且在分布外姿态出现严重伪影。作者提出双流自回归框架：几何流传递上一帧的表面位移，状态流借助记忆库融合当前特征与历史隐状态，并以运动自适应聚合建模空间变化的动力学、以自适应正则平衡平滑性与灵活性。在挑战性数据集上，渲染质量、时序一致性与跨分布动作泛化均显著提升。
  - 提出几何流+隐状态流的双流自回归表征，显式刻画布料演化的时序因果结构而非姿态—外观相关
  - 记忆库检索历史状态并配运动自适应聚合，可处理空间变化的布料动力学与分布外动作
  - 自适应正则平衡平滑与灵活，在渲染质量、时序一致性和跨分布泛化上均显著优于基线
- **推荐理由**：ECCV 2026 录用且开源，直击可驱动数字人中布料时序动力学这一核心痛点，双流自回归思路对 Avatar 驱动与泛化研究有直接借鉴价值。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[ECCV 2026]** DiGS-Avatar：基于UV空间扩散的单图可动画3D人体重建 — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
2. **[Pacific Graphics 2026]** MGAvatar：网格绑定高斯的人头Avatar几何与外观建模 — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
3. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
4. **[arXiv]** GauBlend：基于一步扩散的动态高斯混合基元的单样本可驱动头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** OrdiHand-GS：面向数字手语者的序数引导跟踪与手部精修高斯 Avatar — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
6. **[arXiv]** FlashMotion：超快速长时程3D人体运动生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
7. **[arXiv]** HumanSkill-4D: Training-Free Language Querying of Animatable Gaussian Avatars in Space and Time — [代码](https://github.com/aigc3d/LHM-plusplus) ★731 | [原文](https://arxiv.org/abs/2610.24452)
8. **[NeurIPS 2026]** GLARE: Generating Listening Heads with Appropriate Reactions — [代码](https://github.com/lzk901372/glare) | [原文](https://arxiv.org/abs/2609.40317)
