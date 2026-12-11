# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-12）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：417 篇 → 领域命中 102 篇 → 开源合规 24 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. TokenBrush：通过Token调制的前馈式3D高斯Avatar风格化
> 原标题：TokenBrush: Feed-Forward Gaussian Avatar Stylization via Token Modulation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-08 | **综合分**：113.95
- **作者**：Wangze Xu, Yifan Zhan, Yifei Liu, Junfeng Lyu, Xingye Hu, Imari Sato et al.
- **开源代码**：https://github.com/Visionary-Laboratory/TokenBrush (★ 8)（已验证开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2612.13194 | **项目主页**：https://visionary-laboratory.github.io/TokenBrush/
- **核心摘要**：TokenBrush针对现有3D高斯Avatar风格迁移依赖逐场景优化、仅重贴图且难保身份的问题，提出前馈式重绘框架。它将Avatar经预训练3D Gaussian tokenizer压缩为离散内容Token，并用学习到的风格Token逐层调制解码器，单次前向生成风格化高斯，并构建两千余配对样本。在动漫、油画等四种风格上，其风格保真与身份保持优于优化/前馈基线，单风格耗时不足1秒。
  - 提出离散内容Token与风格Token逐层调制解码器，实现单模型多风格前馈式3D高斯Avatar重绘
  - 支持风格强度控制、风格混合与区域风格化，并可泛化到未见人物而无需逐场景优化
  - 在四种艺术风格上风格保真和身份保持优于优化及前馈基线，单风格生成低于1秒
- **推荐理由**：该论文聚焦3D高斯可驱动Avatar的前馈风格化，方法新颖、开源且效率突出，对数字人风格化与泛化研究具有较高精读和复现价值。

### 2. AudioLift：基于多视角视频生成的音频驱动单图全头高斯 Avatar
> 原标题：AudioLift: Audio-Driven Single Image to Full-Head Gaussian Avatar via Multi-view Video Generation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-22 | **综合分**：95.19
- **作者**：Zhuoyuan Jiang, Weijie Lyu, Xiaoyuan Wang, Tiancheng Shen, Ming-Hsuan Yang
- **开源代码**：https://github.com/ZhuoyuanJiang/AudioLift (★ 6)（已验证开源代码（含部分/推理代码，HF 关联））
- **论文链接**：https://arxiv.org/abs/2610.31747 | **项目主页**：https://zhuoyuanjiang.github.io/audiolift-page/
- **核心摘要**：现有3D说话头像依赖3DMM/FLAME等参数化人脸模型，紧凑运动表征难以合成夸张表情并建模头饰等配件。AudioLift提出两阶段框架：先由音频驱动生成同步多视角视频作为中间表征，再以抗不一致的高斯重建从单张肖像恢复连贯全头几何，无需参数化模型或逐实例优化。实验表明其能捕捉更极端表情，提升几何完整性与360°多视角一致性。
  - 以同步多视角视频作为音频到Avatar的中间表征，摆脱3DMM/FLAME参数化运动空间限制。
  - 抗不一致高斯重建从单张肖像恢复全头几何，支持夸张表情与头饰等非人脸配件。
  - 无需逐实例优化，360°视角保持强多视角一致性与更完整头部几何，便于实际部署。
- **推荐理由**：该工作直面音频驱动3D数字人中参数化模型表达受限的核心问题，结合多视角视频生成与3DGS全头重建且已开源，具有较高精读与复现价值。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** 一套基座驱动万物：面向实时虚拟人的高斯混合形状蒸馏 — [代码](https://github.com/ramazan793/gala) | [原文](https://arxiv.org/abs/2610.02207)
2. **[arXiv]** 重新审视 Avatar-As-Image：高保真配准是关键 — [代码](https://github.com/pradyumnaym/graft) | [原文](https://arxiv.org/abs/2609.11722)
3. **[arXiv]** ManifoldSplat：语言引导的3D高斯头部Avatar语义形状编辑 — [代码](https://github.com/a-canela/manifoldsplat) | [原文](https://arxiv.org/abs/2610.03599)
4. **[arXiv]** ChromaGS：文本驱动的4D高斯数字人语义编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
5. **[arXiv]** MegaAvatar：SMPL-X 引导的可控说话 Avatar 生成框架 — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
6. **[arXiv]** Video Diffusion Avatars: Taming Video Diffusion Models into Controllable 3D Avatars — [代码](https://github.com/SimonGiebenhain/video-diffusion-avatars) | [原文](https://arxiv.org/abs/2610.23772)
7. **[arXiv]** Ego-Exo4D Human Meshes Dataset: 4D Human Motion Reconstruction for Ego-Exo Captures — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
8. **[arXiv]** Talk Like You: Imitating How You Speak in Real-Time Talking Head Generation — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
