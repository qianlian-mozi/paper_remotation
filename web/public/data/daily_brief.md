# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-09）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：309 篇 → 领域命中 101 篇 → 开源合规 24 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. GauBlend：基于一步扩散的动态高斯混合基单样本可动画头部Avatar
> 原标题：GauBlend: Dynamic Gaussian Blending Bases via One-Step Diffusion for One-Shot Animatable Head Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-11-28 | **综合分**：110.27
- **作者**：Shuling Zhao, Andrew Hung, Boyao Zhou, Dan Xu
- **开源代码**：https://github.com/ShaelynZ/gaublend (★ 4)（已验证开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2611.38753 | **项目主页**：https://shaelynz.github.io/gaublend_project/
- **核心摘要**：针对单图可动画头部Avatar难以高效建模表情相关细节、现有前馈方法表情僵硬且动画慢的问题，本文提出GauBlend，用一步扩散生成带动态外观混合基的规范3DGS Avatar。方法将3D规范Avatar表示嵌入2D扩散管线，在每个时间步直接生成、驱动并渲染以保持3D一致性，并以驱动表情码高效混合基建模表情细节，辅以像素对齐高斯正则和两阶段训练。实验取得单样本前馈重建SOTA，动画速度达114 FPS。
  - 提出一步扩散生成规范高斯Avatar，并设计动态高斯混合基显式编码输入主体的表情相关外观变化。
  - 将3D规范Avatar表示融入2D扩散训练管线，逐步生成、驱动与渲染，兼顾2D监督和3D一致性。
  - 推理单步生成，像素对齐高斯正则与两阶段训练提升保真度，实现114 FPS实时动画。
- **推荐理由**：面向单样本可动画3DGS头部Avatar的实质创新工作，一步扩散与动态混合基兼顾质量与114FPS速度，且代码开源，值得精读复现。

### 2. OrdiHand-GS：序数引导跟踪与手部精化高斯 Avatar 用于数字手语人
> 原标题：OrdiHand-GS: Ordinal-Guided Tracking and Hand-Refined Gaussian Avatars for Digital Signers
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-11-24 | **综合分**：101.44
- **作者**：Mingxuan Ma, Ronglai Zuo
- **开源代码**：https://github.com/mmxMichelle/OrdiHand-GS (★ 4)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.33465 | **项目主页**：https://mmxmichelle.github.io/OrdiHand-GS/
- **核心摘要**：针对数字手语虚拟人双手交叠时的顺序深度歧义与手部渲染模糊，提出 OrdiHand-GS：用视频深度与手部表观尺寸置信投票估计前后关系，并以中位手表面深度铰链约束人体跟踪；冻结主干与渲染器，用源条件残差头精化手部 UV 高斯。基于 GUAVA 实现，手腕顺序准确率从 32.9% 升至 77.3%，仅增 0.39 像素重投影误差，交叠手部渲染明显改善。
  - 提出序数深度投票与中位手表面深度铰链约束，显式消解双手交叠的前后歧义
  - 冻结 Avatar 主干与渲染器，设计源条件残差头精化手部 UV 高斯局部位置
  - 在 How2Sign 等评测中腕序准确率 32.9%→77.3%，仅增 0.39 像素误差
- **推荐理由**：面向手语数字人这一 3D Animatable Avatar 细分场景，直击双手交叠跟踪与手部高斯渲染痛点，方法明确且已开源，值得精读复现。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** Ani4D：基于骨骼先验的单目视频可动画4D网格重建 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
2. **[arXiv]** AudioLift：音频驱动单图生成全头部高斯Avatar的多视角视频生成框架 — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
3. **[arXiv]** 一个基座驱动所有：面向实时Avatar的高斯Blendshape蒸馏 — [代码](https://github.com/ramazan793/gala) | [原文](https://arxiv.org/abs/2610.02207)
4. **[arXiv]** ManifoldSplat：语言引导的3D高斯头部Avatar语义形状编辑 — [代码](https://github.com/a-canela/manifoldsplat) | [原文](https://arxiv.org/abs/2610.03599)
5. **[arXiv]** ChromaGS：文本驱动的4D Gaussian Avatar语义颜色编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
6. **[arXiv]** Revisiting Avatar-As-Image: High-Fidelity Registration is All You Need — [代码](https://github.com/pradyumnaym/graft) | [原文](https://arxiv.org/abs/2609.11722)
7. **[arXiv]** MegaAvatar: Controllable Talking Avatar Generation — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
8. **[arXiv]** FlashMotion: Ultra-Fast Long-Term 3D Motion Generation — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
