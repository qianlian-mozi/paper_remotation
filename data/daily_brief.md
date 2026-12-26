# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-26）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：333 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：123.04
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：【ACM TOG】聚焦「头部与 Talking Head / 3DGS / 渲染与重光照」方向。原文核心摘要：Recent advances in Gaussian splatting have enabled efficient and photorealistic head avatar reconstruction, yet monocular video-based or image-based methods still suffer from under-constrained geometry and texture, leading to artifacts such as blurring, stretching, and temporal i...
  - 发表信息：ACM TOG（顶会/顶刊（Tier-1））
  - 开源状态：已验证开源代码仓库（HF 关联 · Python）（★ 38）
  - 命中领域关键词：head avatar, gaussian avatar, gaussian avatars, avatar reconstruction, avatar, gaussian splatting

### 2. PIS：基于姿态插值平滑性的蒙皮权重精化
> 原标题：PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-12-07 | **综合分**：123.02
- **作者**：Shaofeng Yin, Ting Lei, Yang Liu
- **开源代码**：https://github.com/Fugtemypt123/PIS（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.10443
- **核心摘要**：针对自动绑定预测器输出的蒙皮权重在LBS下易产生糖果包装伪影与体积塌陷，提出免训练、自监督的测试时精化器PIS：取两随机姿态的SO(3)测地中点，最小化中点形变与两端点线性平均形变的逐顶点差异，仅对权重求梯度。在Objaverse-LVIS等上，脆弱性、ARAP能量、雅可比各向异性和面积畸变平均降低35.5%、39.3%、19.8%和43.2%，93.9%模型四项同时提升。
  - 免训练自监督的PIS以SO(3)测地中点与线性平均的形变差异构造损失，仅优化蒙皮权重。
  - 不改变骨架与运行时LBS，可嵌入自动绑定、生成式3D及游戏/AR-VR渲染管线。
  - 在Objaverse-LVIS上四项指标平均降35.5%/39.3%/19.8%/43.2%，93.9%模型全面提升。
- **推荐理由**：NeurIPS 2026论文且代码开源，直接改进LBS蒙皮权重质量，对3D Animatable Avatar自动绑定与动画管线具有高复现和落地价值。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[AAAI 2027]** PUG：先验引导的各向异性用于富有表现力的3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★2 | [原文](https://arxiv.org/abs/2612.14184)
2. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★81 | [原文](https://arxiv.org/abs/2611.26540)
3. **[arXiv]** TokenBrush：基于Token调制的3D高斯Avatar前馈风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★12 | [原文](https://arxiv.org/abs/2612.13194)
4. **[arXiv]** GauBlend：基于单步扩散与动态高斯混合基的单样本可动画头部Avatar重建 — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** Ani4D：从单目视频重建可动画的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
6. **[arXiv]** SyDH：面向音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** 从扩散到实时：将音频驱动说话头视频蒸馏为小型自回归 Avatar 的通用配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
