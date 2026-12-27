# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-27）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：280 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：122.97
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：【ACM TOG】聚焦「头部与 Talking Head / 3DGS / 渲染与重光照」方向。原文核心摘要：Recent advances in Gaussian splatting have enabled efficient and photorealistic head avatar reconstruction, yet monocular video-based or image-based methods still suffer from under-constrained geometry and texture, leading to artifacts such as blurring, stretching, and temporal i...
  - 发表信息：ACM TOG（顶会/顶刊（Tier-1））
  - 开源状态：已验证开源代码仓库（HF 关联 · Python）（★ 38）
  - 命中领域关键词：head avatar, gaussian avatar, gaussian avatars, avatar reconstruction, avatar, gaussian splatting

### 2. PIS：基于姿态插值平滑性的蒙皮权重精修
> 原标题：PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-12-07 | **综合分**：122.06
- **作者**：Shaofeng Yin, Ting Lei, Yang Liu
- **开源代码**：https://github.com/Fugtemypt123/PIS（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.10443
- **核心摘要**：自动绑骨预测器虽能在数秒内为3D网格生成骨架，但所得蒙皮权重常让LBS动画出现糖纸效应与体积坍缩。本文提出姿态插值平滑性（PIS）——一种自监督、免训练、测试时精修器：约束两个随机姿态的SO(3)测地中点处顶点形变与其线性平均之差，用旋转算术平均的极投影求得精确测地中点，仅对权重求梯度，且无需改动着色器即可嵌入任意LBS管线。在Objaverse-LVIS 98个模型上，边界拉伸、ARAP能量、雅可比各向异性与面积畸变平均降低35.5%、39.3%、19.8%、43.2%。
  - 提出PIS准则：以SO(3)测地中点形变与两端点线性平均的逐顶点差构造自监督损失，免训练、只优化权重
  - 利用旋转算术平均的极投影求得精确测地中点（有限角度区间成立），不改变骨架与运行时LBS算子
  - 在98个模型上四项畸变指标平均降35.5%~43.2%，93.9%模型全面改善，p<1e-10，可即插即用于AR/VR渲染管线
- **推荐理由**：NeurIPS 2026 论文，提出即插即用、免训练的自监督蒙皮权重精修器，直接消除自动绑骨在LBS下的糖纸效应与体积坍缩，代码开源，对3D可驱动数字人的动画质量提升具有普适价值。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[AAAI 2027]** PUG：先验引导的各向异性建模用于高表现力 3D 高斯人体 Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★2 | [原文](https://arxiv.org/abs/2612.14184)
2. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★81 | [原文](https://arxiv.org/abs/2611.26540)
3. **[arXiv]** TokenBrush：基于Token调制的可驱动3D高斯Avatar前馈风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★12 | [原文](https://arxiv.org/abs/2612.13194)
4. **[arXiv]** GauBlend：基于单步扩散的动态高斯混合基元单样本可动画头部Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** Ani4D: 从单目视频重建可动画驱动的 4D 网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
6. **[arXiv]** SyDH：音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** 近距离接触：面向富接触具身交互的去中心化多智能体策略学习 — [代码](https://github.com/robincourant/close-encounters) ★0 | [原文](https://arxiv.org/abs/2612.37736)
