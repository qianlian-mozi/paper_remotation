# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-07）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：300 篇 → 领域命中 98 篇 → 开源合规 22 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. HumanSkill-4D：免训练的可动画高斯Avatar时空语言查询与分割
> 原标题：HumanSkill-4D: Training-Free Language Querying of Animatable Gaussian Avatars in Space and Time
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-17 | **综合分**：107.59
- **作者**：Junsu Kim, Naeun Kim, Dongyoon Han, Seungryul Baek
- **开源代码**：https://github.com/aigc3d/LHM-plusplus (★ 733)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2610.24452 | **项目主页**：https://jjunsss.github.io/HumanSkill-4D/
- **核心摘要**：论文提出“Avatar指代分割”新任务：用自然语言从可动画高斯Avatar中选取局部区域，并可指定姿态或动作以检索匹配的时间区间，服务于局部编辑与动作检视。针对相邻部件/衣物难分离的指代歧义与RGB中细微动作难以区分的问题，HumanSkill-4D 以无需训练的方式，跨Avatar共享多模态大模型与几何算子；通过语义记忆将部件与服装类别绑定到持久高斯区域及外观描述，并由MLLM组合运动记忆中的关节轨迹算子实现时序检索。在三个人工标注基准上，该方法在部件分割与3D/4D指代分割上均优于基线，且记忆紧凑、每个Avatar仅需数分钟配置。
  - 构建语义记忆，将部件与服装类别绑定到持久高斯区域及外观描述，支持按外观、关系与功能选类
  - MLLM与几何算子跨Avatar共享、免训练；组合算子读取关节轨迹运动记忆，实现4D动作区间检索
  - 三个新标注基准上优于基线，选择过程可追溯，单Avatar配置仅需数分钟且记忆紧凑
- **推荐理由**：面向可动画高斯Avatar的免训练语言交互新任务，兼具3DGS数字人表征、时序动作检索与开源基准，对Avatar编辑与理解方向有实质贡献。

### 2. GLARE：生成具有恰当反应的自然聆听头部数字人
> 原标题：GLARE: Generating Listening Heads with Appropriate Reactions
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-09-30 | **综合分**：107.49
- **作者**：Zikai Liao, Yumin Suh, Yi Ouyang, Yi-Lun Lee, Yi-Hsuan Tsai, Zhaozheng Yin
- **开源代码**：https://github.com/lzk901372/glare（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2609.40317
- **核心摘要**：针对双人对话中聆听者头部生成缺乏细粒度反应标注与行为评价的问题，构建约147小时说话-聆听配对视频及6类64,557条事件级反应标注；提出基于flow-matching transformer的音频驱动基线GLARE，以Qwen2-Audio韵律条件与时间反应损失显式监督帧级反应；并设计反应导向评价协议，在视觉保真与反应指标上均优于先前方法。
  - 构建约147小时配对数据集与6类64,557条事件级反应标注，填补聆听行为数据空白
  - 提出flow-matching transformer基线GLARE，融合Qwen2-Audio韵律条件与帧级时间反应损失
  - 设计R-F1/R-tIoU/R-ATD/R-FID反应导向评测，视觉保真与反应合理性均优于现有方法
- **推荐理由**：NeurIPS 2026聆听头生成工作，数据、模型与评测三方面贡献完整且开源，对可驱动数字人行为生成极具精读与复现价值。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
2. **[arXiv]** GauBlend：基于一步扩散的动态高斯混合基单样本可动头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
3. **[arXiv]** OrdiHand-GS：面向数字手语人的序数引导跟踪与手部精化高斯Avatar — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
4. **[arXiv]** Ani4D：从单目视频重建可动画的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
5. **[arXiv]** AudioLift：基于多视角视频生成的音频驱动单图全头部高斯 Avatar — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
6. **[arXiv]** FlashMotion：超高速长时程三维人体运动生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
7. **[arXiv]** ChromaGS: Text-Driven Semantic Editing of 4D Gaussian Avatars — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
8. **[arXiv]** ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars — [代码](https://github.com/a-canela/manifoldsplat) | [原文](https://arxiv.org/abs/2610.03599)
