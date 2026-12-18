# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-18）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：345 篇 → 领域命中 102 篇 → 开源合规 24 篇（顶会/顶刊 7 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 从扩散到实时：一种角色无关的音频驱动说话头视频蒸馏配方，用于小型自回归Avatar
> 原标题：From Diffusion to Real Time: A Character-Agnostic Recipe for Distilling Audio-Driven Talking-Head Video into Small Autoregressive Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-11 | **综合分**：81.11
- **作者**：Andrija Petrović, Miloš Milićević, Emilija Stevanović, Vasilije Todorović, Andreja Andrejić
- **开源代码**：https://github.com/andrijaster/avatar-distill（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.18661
- **核心摘要**：音频驱动视频扩散模型如InfiniteTalk可生成逼真说话头，但每输出一秒需数GPU秒，无法交互。本文提出角色无关蒸馏配方，将单角色教师渲染蒸馏为6.6M参数自回归模型，仅凭语音生成416x720全帧。方案含每秒5 latent自编码器、五帧窗口编码器、头部稳定、L1步模型自由运行训练、唇同步嘴部专家与对抗参考解码器。单GPU约13倍实时，TensorRT后每GPU支持数十并发流；六角色评测唇同步置信度超教师，面部细节达教师0.60至0.87且FID减半。
  - 提出6.6M参数自回归蒸馏配方，无需landmark、3D模型或逐角色调优即可由语音生成全帧说话头。
  - 采用五帧窗口自编码器、头部稳定、自由运行L1步模型、嘴部专家与对抗参考解码器提升唇同步和细节。
  - 单GPU约13倍实时，TensorRT后支持数十并发实时流；六角色上唇同步超教师且FID减半。
- **推荐理由**：该论文面向音频驱动实时虚拟数字人，提出角色无关的小型自回归Avatar蒸馏方案，开源代码与训练管线且实验充分，值得精读和复现。

### 2. Talk Like You：实时说话头生成中的个性化说话习惯模仿
> 原标题：Talk Like You: Imitating How You Speak in Real-Time Talking Head Generation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-05 | **综合分**：74.77
- **作者**：Baiqin Wang, Zhixing Ding, Jijie Li, Jiankuo Zhao, Zhen Lei, Xiangyu Zhu
- **开源代码**：https://github.com/BQ-Wang0511/TalkLikeYou（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2610.06658 | **项目主页**：https://bq-wang0511.github.io/TalkLikeYou/
- **核心摘要**：现有说话头生成方法虽唇形同步与画质出色，却忽视个体化说话习惯，导致面部运动均一、难捕捉细微口型差异。本文提出 TalkLikeYou，在运动空间建模说话习惯，借助 Flow Matching 单步采样实现实时推理，并以两阶段模仿学习区分细微习惯差异，支持预设风格或参考视频驱动；同时提出 PLAD 指标评估模仿准确性与多样性。实验显示其可实时生成高质量说话头，习惯模仿效果显著优于已有方法。
  - 在运动空间建模个体说话习惯，采用 Flow Matching 单步采样，兼顾细粒度习惯与实时推理
  - 两阶段模仿学习区分相似习惯，支持数据集预设风格或参考视频指定目标说话习惯，泛化性强
  - 提出 PLAD 指标将口型运动投影到代表性发音轴，量化模仿精度与多样性，实验显著优于基线
- **推荐理由**：面向数字人个性化说话习惯的实时说话头生成，属 3D 数字人动画驱动前沿方向，单步 Flow Matching 设计轻量且已开源，值得精读复现。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** 基于多模态大语言模型的文化遗产组合图像检索噪声文本修饰词精炼 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
2. **[ACM TOG]** EDGAR：通过合成失败样本实现高效扩散驱动的高斯Avatar精修 — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
3. **[NeurIPS 2026]** PIS：面向蒙皮权重优化的姿态插值平滑性方法 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
4. **[AAAI 2027]** PUG：用于富有表现力3D高斯人体Avatar的先验引导各向异性 — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
5. **[NeurIPS 2026]** InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
6. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★78 | [原文](https://arxiv.org/abs/2611.26540)
7. **[arXiv]** TokenBrush：基于Token调制的前馈式3D高斯虚拟人风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★10 | [原文](https://arxiv.org/abs/2612.13194)
8. **[ECCV 2026]** DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
