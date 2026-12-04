# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-04）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：429 篇 → 领域命中 96 篇 → 开源合规 21 篇（顶会/顶刊 8 篇）

## 今日精选 Top 2

### 1. EDGAR：基于合成失败样本的高效扩散驱动高斯化身精修
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：147.13
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 37)（检测到开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：单目视频或图像重建的高斯头部化身常因几何与纹理约束不足，出现模糊、拉伸与时序抖动。EDGAR 构建 EDGAR-SET，包含真实与合成退化渲染、真值和参考图的三元组；它用自监督 Sapiens 提取身份特征，注入单步扩散主干，并通过 MoE 处理多种退化类型和程度，实现身份保真的高效去伪影。精修后的多视图渲染作为伪目标，反向优化单一底层高斯化身，因此推理时无需逐帧运行 EDGAR。
  - 构建 EDGAR-SET 混合三元组数据集，以合成退化渲染配对真值与参考图，模拟真实高斯化身失败案例
  - 将 Sapiens 自监督身份特征注入一步扩散主干，并用 MoE 分支适配多种退化类型与严重程度，兼顾效率与身份保真
  - 精修多视图渲染作伪目标反优化单个高斯化身，在三类重建方法与三种设置下感知和重建指标均提升，极端偏航与张口表情稳健
- **推荐理由**：ACM TOG 顶刊成果且代码开源，把扩散先验与 3DGS 化身重建形成闭环，直接提升数字人渲染鲁棒性与时序稳定性，值得精读复现。

### 2. AURA：基于滚动KV缓存的音频驱动流式说话头Avatar生成
> 原标题：AURA: AUdio-dRiven streaming Avatar
- **发表/状态**：BMVC 2026 | **发布日期**：2026-11-19 | **综合分**：136.51
- **作者**：Nathaniel Cohen, Nicolas Dufour, Amélie Royer, Alasdair Newson, Patrick Pérez
- **开源代码**：https://github.com/kyutai-labs/aura (★ 72)（检测到开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2611.26540 | **项目主页**：https://kyutai.org/aura
- **核心摘要**：现有音频驱动视频扩散模型需对多秒视频块做数十步去噪，难以满足语音助手与虚拟人所需的低延迟在线因果生成。AURA 采用分块生成与滚动 KV 缓存，仅需当前块的音频即可开播，无需双向模型的多秒前瞻；通过两阶段蒸馏（先用滑动窗口因果掩码对齐教师轨迹，再以带反向模拟的 DMD 收窄质量差距）。1.3B 版本单卡实时输出 576p（20.7fps），5B 版本 720p 达 9.7fps，分别比教师快 23 倍与 17 倍。
  - 以分块自回归+滚动KV缓存实现因果流式扩散，去除多秒音频前瞻依赖
  - 两阶段蒸馏：因果学生轨迹对齐 + 反向模拟DMD，压缩去噪步数并补齐画质
  - 1.3B 单卡 576p 实时 20.7fps，5B 720p 匹配 TalkVerse 教师且快 17 倍
- **推荐理由**：BMVC 2026 音频驱动流式数字人工作，因果分块扩散+蒸馏方案直击实时虚拟人痛点且全量开源，值得精读复现。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[ECCV 2026]** DSAR：面向照片级真实可驱动数字人的时序衣物动态双流自回归建模 — [代码](https://github.com/DSAR-0810/DSAR) ★1 | [原文](https://arxiv.org/abs/2608.10500)
2. **[NeurIPS 2026]** InstantHand：单图像可动画手部Avatar的前馈3D高斯泼溅重建 — [代码](https://github.com/coolho1129/InstantHand) | [原文](https://arxiv.org/abs/2611.08330)
3. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
4. **[ECCV 2026]** DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
5. **[arXiv]** GauBlend：单步扩散驱动的动态高斯混合基单样本可动画头部 Avatar — [代码](https://github.com/ShaelynZ/gaublend) | [原文](https://arxiv.org/abs/2611.38753)
6. **[arXiv]** OrdiHand-GS：面向数字手语者的序数引导跟踪与手部精细化高斯 Avatar — [代码](https://github.com/mmxMichelle/OrdiHand-GS) | [原文](https://arxiv.org/abs/2611.33465)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** FlashMotion：超快速长时3D人体运动生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
