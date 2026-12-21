# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-21）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：260 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 6 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. EDGAR：基于合成失败样本的高效扩散驱动高斯Avatar精细化
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：145.44
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：针对单目视频或图像驱动的高斯Avatar重建受几何与纹理约束不足、易产生模糊、拉伸与时序不稳定伪影的问题，提出条件扩散精细化框架EDGAR。构建EDGAR-SET混合三元组数据集，将真实采集与合成退化渲染配对；通过融合模块把Sapiens自监督身份特征注入单步扩散主干以高效去伪影，并用MoE架构适配多样退化类型与强度。精细化多视角渲染作为伪目标反优化单个高斯Avatar，推理时无需逐帧调用扩散模型。
  - 构建EDGAR-SET三元组数据，真实采集与合成退化渲染配对，模拟高斯Avatar典型失效模式
  - Sapiens身份特征注入单步扩散融合模块，结合MoE处理多样退化类型与强度并保持身份保真
  - 精细化渲染作伪目标反优化单个高斯Avatar，跨视角一致性提升，大偏航角与张口表情下鲁棒
- **推荐理由**：ACM TOG 论文且开源，属 3DGS 高斯Avatar后处理精细化的实质技术贡献，直接对应的可驱动数字人重建中欠约束伪影问题，算法轻量、可即插即用、可复现性高。

### 2. InstantHand：基于单张图像的前馈式可动画手部3D高斯Avatar重建
> 原标题：InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image
- **发表/状态**：NeurIPS 2026 | **发布日期**：2026-11-05 | **综合分**：134.15
- **作者**：Chanho Kim, Muhammad Salman Ali, Kyeonghwan Gwak, Muhammad Shaheryar, Incheol Park, Jeongwan On et al.
- **开源代码**：https://github.com/coolho1129/InstantHand (★ 14)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.08330 | **项目主页**：https://coolho1129.github.io/InstantHand-page/
- **核心摘要**：针对手部Avatar重建依赖多视角采集或逐个体优化的可扩展性瓶颈，本文提出InstantHand前馈框架，借助现成MANO参数、相机与掩码估计，从单张图像直接构建可驱动的3D高斯手部Avatar，无需测试时优化。为解决平均图像损失导致的alpha泄漏（细手指轮廓变粗）与观测区域颜色漂移问题，提出Soft Alpha Band轮廓边界正则与基于渲染贡献的可靠性门控外观迁移机制。重建仅需2.84秒，渲染达161 FPS，在InterHand2.6M上达到逐个体优化基线的水平，在HanCo零样本评测中保持竞争力。
  - 前馈式单图重建可动画手部3DGS Avatar，融合MANO先验、相机与掩码估计，免去逐个体优化
  - Soft Alpha Band正则将监督聚焦于轮廓边界，抑制alpha泄漏；可靠性门控外观迁移保留观测色并补全不可见区域
  - 2.84秒重建、161 FPS实时渲染，InterHand2.6M追平优化基线，HanCo零样本泛化具竞争力
- **推荐理由**：NeurIPS 2026收录且代码已开源，以3DGS+MANO实现单图前馈实时可动画手部数字人，兼具新颖性与高工程复现价值。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[NeurIPS 2026]** PIS：面向蒙皮权重细化的姿态插值平滑性方法 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
2. **[AAAI 2027]** PUG：先验引导的各向异性用于表情丰富的3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
3. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★80 | [原文](https://arxiv.org/abs/2611.26540)
4. **[arXiv]** TokenBrush：基于Token调制的全景前馈3D高斯虚拟人风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★11 | [原文](https://arxiv.org/abs/2612.13194)
5. **[arXiv]** SyDH：音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
6. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
7. **[arXiv]** GauBlend: Dynamic Gaussian Blending Bases via One-Step Diffusion for One-Shot Animatable Head Avatars — [代码](https://github.com/ShaelynZ/gaublend) ★6 | [原文](https://arxiv.org/abs/2611.38753)
8. **[arXiv]** 从扩散到实时：将音频驱动说话头视频蒸馏为小型自回归 Avatar 的通用角色无关配方 — [代码](https://github.com/andrijaster/avatar-distill) | [原文](https://arxiv.org/abs/2612.18661)
