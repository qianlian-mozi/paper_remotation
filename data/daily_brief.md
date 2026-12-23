# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-23）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：257 篇 → 领域命中 99 篇 → 开源合规 20 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. PIS：面向蒙皮权重精化的姿态插值平滑性
> 原标题：PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-12-07 | **综合分**：123.94
- **作者**：Shaofeng Yin, Ting Lei, Yang Liu
- **开源代码**：https://github.com/Fugtemypt123/PIS（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.10443
- **核心摘要**：针对自动绑定权重在LBS动画中噪声放大、产生candy-wrapper与体积塌缩的问题，提出自监督免训练测试时精化方法PIS：约束SO(3)测地中点姿态变形与两端点变形线性平均的逐顶点差异，仅对权重求梯度，可嵌入任意LBS管线。在Objaverse-LVIS Balanced-102上，脆弱性、ARAP能量、雅可比各向异性和面积畸变平均降低35.5%、39.3%、19.8%、43.2%，93.9%模型四项同时改善。
  - 提出SO(3)测地中点与端点变形线性平均的逐顶点光滑损失，免训练且仅优化蒙皮权重
  - 兼容UniRig/RigAnything/Make-It-Animatable等自动绑定结果与游戏引擎LBS管线，无需改着色器
  - Objaverse-LVIS上脆弱性、ARAP能量、各向异性、面积畸变平均降低35.5%、39.3%、19.8%、43.2%
- **推荐理由**：NeurIPS 2026论文，聚焦自动绑定与LBS蒙皮权重精化，直接服务3D可动画数字人，且开源、免训练、可即插即用，复现价值高。

### 2. EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：123.27
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：【ACM TOG】聚焦「头部与 Talking Head / 3DGS / 渲染与重光照」方向。原文核心摘要：Recent advances in Gaussian splatting have enabled efficient and photorealistic head avatar reconstruction, yet monocular video-based or image-based methods still suffer from under-constrained geometry and texture, leading to artifacts such as blurring, stretching, and temporal i...
  - 发表信息：ACM TOG（顶会/顶刊（Tier-1））
  - 开源状态：已验证开源代码仓库（HF 关联 · Python）（★ 38）
  - 命中领域关键词：head avatar, gaussian avatar, gaussian avatars, avatar reconstruction, avatar, gaussian splatting

## 今日开源候补精选池（共 18 篇，前 8 篇速览）

1. **[AAAI 2027]** PUG：先验引导的各向异性用于高表现力3D高斯人体化身 — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★2 | [原文](https://arxiv.org/abs/2612.14184)
2. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★80 | [原文](https://arxiv.org/abs/2611.26540)
3. **[arXiv]** TokenBrush：通过Token调制实现前馈式3D高斯虚拟人风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★11 | [原文](https://arxiv.org/abs/2612.13194)
4. **[arXiv]** GauBlend：基于单步扩散与动态高斯混合基的单样本可驱动头部数字人 — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** SyDH：面向音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
6. **[arXiv]** Ani4D：从单目视频重建可动画驱动的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** 从扩散到实时：面向小型自回归Avatar的跨角色通用音频驱动Talking-Head蒸馏配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
