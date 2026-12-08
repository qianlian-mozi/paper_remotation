# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-08）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：302 篇 → 领域命中 101 篇 → 开源合规 24 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. PIS：面向蒙皮权重细化的姿态插值平滑性约束
> 原标题：PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-12-07 | **综合分**：127.76
- **作者**：Shaofeng Yin, Ting Lei, Yang Liu
- **开源代码**：https://github.com/Fugtemypt123/PIS（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.10443
- **核心摘要**：自动绑定方法能在秒级为三维网格生成骨架，但所得蒙皮权重经线性混合蒙皮（LBS）驱动后常出现糖纸扭曲与体积塌陷。本文提出姿态插值平滑性（PIS）：在 SO(3) 上用极投影得到两个随机姿态的测地中点，约束该中点处的形变等于两端点形变的线性平均，并只对权重求梯度。该方法无需训练、即在测试时细化权重，可直接嵌入任意 LBS 流程。在 Objaverse-LVIS 上，脆弱性、ARAP 能量、雅可比各向异性与面积畸变分别平均降低 35.5%、39.3%、19.8% 与 43.2%，93.9% 模型四项指标同时改善。
  - 以 SO(3) 测地中点形变与端点线性平均之差为自监督目标，极投影给出有界角下的精确中点，仅对权重反传
  - 训练无关的测试时权重细化器，不改骨架与运行时 LBS 算子，可插入生成式建模、自动绑定与游戏/AR-VR 渲染管线
  - 在 98 个 Objaverse-LVIS 模型上四项指标平均降 35.5%~43.2%，93.9% 模型全面改善，Wilcoxon p<10^-10
- **推荐理由**：NeurIPS 2026 论文且已开源，直击可驱动数字人从自动绑定到高质量 LBS 动画的关键瓶颈，方案通用、即插即用，值得精读与复现。

### 2. TailorRig：面向服装感知绑定的可控结构化辅助骨架生成
> 原标题：TailorRig: Controllable and Structured Auxiliary Skeleton Generation for Garment-Aware Rigging
- **发表/状态**：SIGGRAPH Asia 2026 | **发布日期**：2026-11-02 | **综合分**：107.49
- **作者**：Yajing Chen, Xin Chen, Saidan Lu, Yeqi Yuan, Weikai Chen, Changyu Hu et al.
- **开源代码**：https://github.com/Tencent/TailorRig（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2611.02902 | **项目主页**：https://xxxx0601.github.io/trig/
- **核心摘要**：复杂服装角色的绑定需要密集辅助骨架与精准蒙皮控制，而现有自动方法仅从几何恢复骨架，缺乏艺术家可控性与显式语义/运动链结构，易出现不稳定与权重串染。TailorRig 将服装感知的人形绑定重构为结构化、可控的全骨架生成问题：以用户指定的身体骨架模板保证身体绑定兼容性，用艺术家提供的语义标签驱动自回归生成器合成类别专属辅助骨链，并提出分层 chain-to-bone 蒙皮策略（先归属运动链、再链内细化骨骼权重）抑制语义无关结构间的权重串染。实验表明骨架精度、变形稳定性与可控性均优于现有方法，并发布 Human-Mix（超 38,000 个人形模型）大规模数据集。
  - 将绑定重构为结构化全骨架生成，用户骨架模板与语义标签构成两条显式艺术可控轴，自回归合成类别专属辅助骨链。
  - 提出分层 chain-to-bone 蒙皮：先做顶点到运动链的归属，再在链内细化骨骼权重，显著缓解密集骨架下的权重串染。
  - 在多样角色上验证骨架精度、变形稳定性与可用性提升，并开源 Human-Mix（38,000+ 模型）数据集支撑后续研究。
- **推荐理由**：SIGGRAPH Asia 2026 出品，直击服装感知数字人绑定的可控性与权重串染痛点，且代码与大规模数据集全开源，是 3D 可驱动 Avatar 领域值得精读复现的工作。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** GauBlend：基于一步扩散的动态高斯混合基单样本可驱动头部Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
2. **[arXiv]** Ani4D：从单目视频重建可动画的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
3. **[arXiv]** OrdiHand-GS：序数引导跟踪与手部精化的高斯数字手语者 Avatar — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
4. **[arXiv]** AudioLift：基于多视角视频生成的音频驱动单图全头高斯Avatar — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
5. **[arXiv]** ChromaGS：文本驱动的4D高斯Avatar语义编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
6. **[arXiv]** ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars — [代码](https://github.com/a-canela/manifoldsplat) | [原文](https://arxiv.org/abs/2610.03599)
7. **[arXiv]** One Basis to Animate Them All: Gaussian Blendshape Distillation for Real-Time Avatars — [代码](https://github.com/ramazan793/gala) | [原文](https://arxiv.org/abs/2610.02207)
8. **[arXiv]** Revisiting Avatar-As-Image: High-Fidelity Registration is All You Need — [代码](https://github.com/pradyumnaym/graft) | [原文](https://arxiv.org/abs/2609.11722)
