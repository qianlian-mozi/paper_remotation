# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-04）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：430 篇 → 领域命中 96 篇 → 开源合规 21 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR：基于合成失败样本的高效扩散驱动3D高斯数字人细化
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：148.38
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 37)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：针对单目视频/图像重建的3D高斯头部Avatar几何纹理欠约束，易出现模糊、拉伸与时序不稳定伪影，提出EDGAR扩散细化框架。构建真实-合成配对三元组EDGAR-SET模拟退化，将Sapiens身份特征注入单步扩散主干，并用MoE处理多样退化；细化多视图渲染作为伪目标回优化单一高斯Avatar，免逐帧推理。在三种重建方法、三种设置下提升感知/重建指标，并增强跨视角一致性与极端表情鲁棒性。
  - 构建真实-合成配对三元组数据集EDGAR-SET，显式模拟高斯Avatar典型失败伪影
  - Sapiens身份特征注入单步扩散主干，结合MoE应对多样退化并保持高效推理
  - 多视图细化结果作伪目标回优化单一高斯Avatar，跨方法/设置提升一致性与鲁棒性
- **推荐理由**：ACM TOG顶刊成果，直击3D高斯头部Avatar伪影细化与身份保持难题，开源完整且复现价值高。

### 2. InstantHand：面向单图可驱动手部 Avatar 重建的前馈 3D 高斯泼溅方法
> 原标题：InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-11-05 | **综合分**：137.62
- **作者**：Chanho Kim, Muhammad Salman Ali, Kyeonghwan Gwak, Muhammad Shaheryar, Incheol Park, Jeongwan On et al.
- **开源代码**：https://github.com/coolho1129/InstantHand (★ 14)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.08330 | **项目主页**：https://coolho1129.github.io/InstantHand-page/
- **核心摘要**：手部 Avatar 重建通常依赖多视角采集或逐受试者优化，难以规模化。本文提出 InstantHand，仅用单张图像与现成的 MANO、相机和掩码估计，前馈式构建可动画的 3DGS 手部 Avatar，无需测试时优化。针对图像平均损失对 alpha 泄漏监督不足、细手指轮廓增粗的问题，提出 Soft Alpha Band 正则，将监督聚焦于轮廓边界；并提出可靠性门控外观迁移，按各高斯的渲染贡献迁移源颜色以保留观测外观，同时以全局身份先验补全未观测区域。方法 2.84 秒构建 Avatar、161 FPS 渲染，在 InterHand2.6M 上匹配逐受试者优化基线，HanCo 零样本评测亦具竞争力。
  - 以单图前馈方式直接回归 3D 高斯手部 Avatar，无需测试时优化与多视角采集，摆脱逐受试者拟合。
  - Soft Alpha Band 正则将监督集中于剪影边界，抑制 alpha 泄漏造成的细手指轮廓增粗与几何膨胀。
  - 可靠性门控外观迁移按渲染贡献保留观测颜色并先验补全遮挡区，2.84 秒构建、161 FPS 渲染。
- **推荐理由**：NeurIPS 2026 单图前馈可动画手部 3DGS Avatar 工作，兼具边界正则与外观迁移创新、实时渲染速度且已开源，是数字人手部重建方向高价值精读与复现对象。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[BMVC 2026]** AURA：音频驱动的实时流式说话人 Avatar 生成 — [代码](https://github.com/kyutai-labs/aura) ★72 | [原文](https://arxiv.org/abs/2611.26540)
2. **[ECCV 2026]** DSAR：面向真实感可驱动数字人的时序布料动力学双流自回归建模 — [代码](https://github.com/DSAR-0810/DSAR) ★1 | [原文](https://arxiv.org/abs/2608.10500)
3. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
4. **[ECCV 2026]** DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
5. **[arXiv]** GauBlend：基于单步扩散的动态高斯混合基元单样本可驱动头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
6. **[arXiv]** OrdiHand-GS：序数关系引导跟踪与手部精修高斯数字人手语化身 — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** FlashMotion：超高速长时程三维人体运动生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
