# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-22）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：253 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 6 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR：基于合成失败样本的高效扩散驱动高斯Avatar精修
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：145.85
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：针对单目视频/图像重建高斯头部Avatar因几何纹理欠约束导致模糊、拉伸与时序不稳定，提出条件扩散框架EDGAR。构建真实与合成混合三元组数据集EDGAR-SET模拟退化，融合Sapiens自监督身份特征与单步扩散主干去伪影，并用MoE应对多样退化；精修多视角渲染作为伪目标优化单一高斯Avatar，最终无需逐帧扩散推理。实验在三种重建方法、三种设置下提升感知与重建指标，并增强跨视角一致性及大偏航/张口鲁棒性。
  - 构建EDGAR-SET混合三元组数据集，将退化渲染与真值/参考图像配对，模拟真实高斯Avatar失败样本
  - 在单步扩散主干中融合Sapiens自监督身份特征，并用MoE应对不同退化类型与严重程度
  - 精修渲染作伪目标反优化单一高斯Avatar，最终免逐帧扩散；跨视角一致性与极端姿态更稳健
- **推荐理由**：ACM TOG顶刊且代码开源，面向3D高斯头部Avatar的扩散精修与免逐帧部署，技术贡献明确，值得精读复现。

### 2. InstantHand：基于前馈3D高斯泼溅的单图可动画手部Avatar重建
> 原标题：InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-11-05 | **综合分**：135.56
- **作者**：Chanho Kim, Muhammad Salman Ali, Kyeonghwan Gwak, Muhammad Shaheryar, Incheol Park, Jeongwan On et al.
- **开源代码**：https://github.com/coolho1129/InstantHand (★ 14)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.08330 | **项目主页**：https://coolho1129.github.io/InstantHand-page/
- **核心摘要**：手部Avatar重建依赖多视角采集或逐主体优化，扩展性受限。本文提出前馈框架InstantHand，利用现成MANO、相机与掩码估计从单图构建可动画3D高斯手部Avatar，无需测试时优化。针对alpha泄漏导致细长手指轮廓变粗，提出Soft Alpha Band正则将监督集中于轮廓边界；并提出可靠性门控外观迁移，按高斯渲染贡献保留观测外观，同时以全局源身份条件补全未观测区域。构建仅2.84秒，渲染161 FPS，在InterHand2.6M上匹配逐主体优化基线，在HanCo零样本评测中具竞争力。
  - 提出前馈单图3D高斯手部Avatar重建框架，结合MANO、相机和掩码估计，无需测试时优化
  - Soft Alpha Band正则聚焦轮廓边界监督，抑制alpha泄漏与细手指轮廓增厚
  - 可靠性门控外观迁移保留观测颜色并补全未观测区域，2.84秒构建、161 FPS渲染
- **推荐理由**：NeurIPS 2026开源工作，面向单图可动画手部3D高斯Avatar，兼具前馈效率、渲染速度与零样本泛化，是数字人领域高价值精读复现论文。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[BMVC 2026]** AURA：音频驱动的流式数字人视频生成 — [代码](https://github.com/kyutai-labs/aura) ★80 | [原文](https://arxiv.org/abs/2611.26540)
2. **[NeurIPS 2026]** PIS：面向蒙皮权重精化的姿态插值平滑性 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
3. **[AAAI 2027]** PUG：面向富有表现力3D高斯人体Avatar的先验引导各向异性建模 — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★1 | [原文](https://arxiv.org/abs/2612.14184)
4. **[arXiv]** TokenBrush：基于Token调制的可驱动3D高斯Avatar前馈风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★11 | [原文](https://arxiv.org/abs/2612.13194)
5. **[arXiv]** SyDH：音频驱动的数字人视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
6. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
7. **[arXiv]** GauBlend: Dynamic Gaussian Blending Bases via One-Step Diffusion for One-Shot Animatable Head Avatars — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
8. **[arXiv]** 从扩散到实时：将音频驱动说话头视频蒸馏为小型自回归Avatar的通用角色无关配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
