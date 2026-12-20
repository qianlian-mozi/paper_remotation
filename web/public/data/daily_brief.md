# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-20）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：284 篇 → 领域命中 100 篇 → 开源合规 23 篇（顶会/顶刊 6 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR：基于合成失败样本的高效扩散驱动高斯数字人头像精修
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：145.53
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：针对单目视频/图像构建的高斯数字人头像欠约束导致的模糊、拉伸与抖动，EDGAR 构建真实与合成混合三元组数据集模拟退化，用一步扩散骨干融合 Sapiens 身份特征与 MoE 去除伪影；精修多视角渲染作为伪目标反优化单一高斯头像，使最终渲染无需逐帧扩散。实验在三种重建方法下感知与重建指标优于原始输出及 SDEdit 基线，并提升跨视角一致性与极端表情鲁棒性。
  - 构建真实采集与合成渲染混合的 EDGAR-SET 三元组数据集，系统模拟高斯头像多种退化失败样本。
  - 一步扩散骨干融合 Sapiens 自监督身份特征与 MoE，兼顾伪影去除、身份保持与推理效率。
  - 精修多视角渲染作为伪目标反优化单一高斯头像，最终渲染免逐帧扩散，验证跨视角与极端表情鲁棒性。
- **推荐理由**：ACM TOG 顶刊且已开源，直接面向 3DGS 数字人头像伪影精修与免逐帧扩散部署，技术贡献与复现价值高。

### 2. InstantHand：面向单图像可驱动手部 Avatar 重建的前馈 3D Gaussian Splatting 框架
> 原标题：InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-11-05 | **综合分**：135.74
- **作者**：Chanho Kim, Muhammad Salman Ali, Kyeonghwan Gwak, Muhammad Shaheryar, Incheol Park, Jeongwan On et al.
- **开源代码**：https://github.com/coolho1129/InstantHand (★ 14)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.08330 | **项目主页**：https://coolho1129.github.io/InstantHand-page/
- **核心摘要**：针对手部 Avatar 重建依赖多视角采集或逐主体优化、难以规模化的问题，InstantHand 提出前馈框架：仅凭单张图像与现成 MANO、相机及掩码估计，直接构建可驱动的 3D Gaussian Splatting 手部 Avatar，无需测试时优化。为解决 alpha 泄漏与颜色漂移，提出 Soft Alpha Band 边界正则与可靠性门控外观迁移，兼顾轮廓精度和观测外观保持。重建耗时 2.84 秒，渲染 161 FPS，在 InterHand2.6M 上媲美逐主体优化基线，HanCo 零样本评测具竞争力。
  - 单图前馈重建：基于现成 MANO、相机与掩码估计直接生成可驱动 3DGS 手部 Avatar，无需测试时优化。
  - 提出 Soft Alpha Band 轮廓正则抑制 alpha 泄漏，并用可靠性门控外观迁移保持观测颜色、补全未观测区域。
  - 重建仅 2.84 秒、渲染 161 FPS；InterHand2.6M 上媲美逐主体优化，HanCo 零样本具竞争力。
- **推荐理由**：NeurIPS 2026 手部可动画 Avatar 工作，兼具单图前馈、实时渲染与开源复现价值，对 3D 数字人研究高度相关。

## 今日开源候补精选池（共 21 篇，前 8 篇速览）

1. **[NeurIPS 2026]** PIS：基于姿态插值平滑性的蒙皮权重精细化方法 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
2. **[AAAI 2027]** PUG：先验引导各向异性建模的可驱动3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
3. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★80 | [原文](https://arxiv.org/abs/2611.26540)
4. **[arXiv]** TokenBrush：基于Token调制的单次前馈3D高斯数字人风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★10 | [原文](https://arxiv.org/abs/2612.13194)
5. **[arXiv]** SyDH：音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
6. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
7. **[arXiv]** GauBlend: Dynamic Gaussian Blending Bases via One-Step Diffusion for One-Shot Animatable Head Avatars — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
8. **[arXiv]** 从扩散到实时：面向小型自回归Avatar的音频驱动说话头视频角色无关蒸馏方案 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
