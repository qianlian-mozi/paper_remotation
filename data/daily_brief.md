# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-28）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：236 篇 → 领域命中 98 篇 → 开源合规 21 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：122.94
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 39)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：【ACM TOG】聚焦「头部与 Talking Head / 3DGS / 渲染与重光照」方向。原文核心摘要：Recent advances in Gaussian splatting have enabled efficient and photorealistic head avatar reconstruction, yet monocular video-based or image-based methods still suffer from under-constrained geometry and texture, leading to artifacts such as blurring, stretching, and temporal i...
  - 发表信息：ACM TOG（顶会/顶刊（Tier-1））
  - 开源状态：已验证开源代码仓库（HF 关联 · Python）（★ 39）
  - 命中领域关键词：head avatar, gaussian avatar, gaussian avatars, avatar reconstruction, avatar, gaussian splatting

### 2. PIS：基于姿态插值平滑性的蒙皮权重细化方法
> 原标题：PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-12-07 | **综合分**：122.11
- **作者**：Shaofeng Yin, Ting Lei, Yang Liu
- **开源代码**：https://github.com/Fugtemypt123/PIS（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.10443
- **核心摘要**：自动绑定方法生成的蒙皮权重常导致 LBS 在关节弯曲处出现糖纸扭曲和体积塌陷。本文提出 PIS——一种自监督、免训练、测试期使用的细化器，其核心是约束顶点在两个随机姿态的 SO(3) 测地中点处的形变与其两个端点形变的线性平均之间的差距最小；该方法通过旋转算术平均的极投影得到精确测地中点，并且只需对蒙皮权重求梯度。在 Objaverse-LVIS Balanced-102 上，PIS 使边缘拉伸脆弱性、ARAP 能量、雅可比各向异性与面积畸变分别平均降低 35.5%、39.3%、19.8% 与 43.2%，93.9% 的模型在四类指标上同时改善（Wilcoxon p<1e-10）。
  - 以姿态空间测地中点与线性平均形变的差距构造自监督目标，并用极投影得到精确 SO(3) 中点
  - 免训练、测试期仅优化权重而不改动骨架与 LBS 算子，可直接嵌入现有管线、着色器与游戏引擎
  - 在 98 个 LVIS 模型上四类畸变指标分别下降 35.5%、39.3%、19.8%、43.2%，兼容 RigAnything、Make-It-Animatable 与 270 个手绘绑定
- **推荐理由**：这篇论文针对 3D 数字人自动绑定高度依赖的蒙皮权重质量问题，给出免训练、即插即用的通用细化方案，在 NeurIPS 发表并开源；对 Avatar 驱动与动画管线具有直接实用价值。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[AAAI 2027]** PUG：基于先验引导的各向异性建模用于高表现力 3D 高斯人体 Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★2 | [原文](https://arxiv.org/abs/2612.14184)
2. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★81 | [原文](https://arxiv.org/abs/2611.26540)
3. **[arXiv]** TokenBrush：基于Token调制的前馈式3D高斯数字人风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★12 | [原文](https://arxiv.org/abs/2612.13194)
4. **[arXiv]** GauBlend：基于一步扩散的动态高斯混合基单样本可驱动头部Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★7 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** Ani4D：基于单目视频的可动画4D网格重建 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
6. **[arXiv]** SyDH：面向音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** 从扩散到实时：将音频驱动说话头视频蒸馏为小型自回归 Avatar 的跨角色通用配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
