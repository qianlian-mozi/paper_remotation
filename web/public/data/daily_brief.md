# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-16）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：287 篇 → 领域命中 103 篇 → 开源合规 22 篇（顶会/顶刊 7 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. MegaAvatar：基于SMPL-X三维引导的可控说话数字人生成
> 原标题：MegaAvatar: Controllable Talking Avatar Generation
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-09-30 | **综合分**：90.7
- **作者**：Junyao Gao, Sibo Liu, Weidong Zhang, Cairong Zhao, Jun Zhang
- **开源代码**：https://github.com/Jeoyal/MegaAvatar（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2609.39273
- **核心摘要**：针对说话数字人缺乏身体姿态与头部运动全局控制的问题，MegaAvatar在Wan2.2-TI2V-5B上引入SMPL-X三维引导：将驱动序列渲染为稠密网格帧，经轻量3D卷积编码器注入潜变量令牌；并加入音频与面部交叉注意力模块实现表情控制和身份保持，另构建音频到SMPL-X预测模型支持免三维输入推理。实验显示其生成结果身体/头部运动可控、口型同步、身份一致，并支持灵活分辨率与视频长度。
  - 引入SMPL-X稠密网格帧引导，经轻量3D卷积编码器注入Wan2.2潜变量令牌，实现身体姿态与头部运动全局控制。
  - 增加音频与面部交叉注意力模块，实现细粒度语音同步表情控制并保持参考图像身份一致性。
  - 构建音频到SMPL-X预测模型，使音频驱动推理无需用户三维序列，且支持灵活分辨率与视频长度。
- **推荐理由**：面向3D可控说话数字人，融合SMPL-X三维引导与视频扩散模型，兼具身体、头部与表情控制且开源，值得精读复现。

### 2. Video Diffusion Avatars：将视频扩散模型驯化为可控3D Avatar
> 原标题：Video Diffusion Avatars: Taming Video Diffusion Models into Controllable 3D Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-16 | **综合分**：89.07
- **作者**：Simon Giebenhain, Tobias Kirschstein, Liam Schoneveld, Davide Davoli, Zhe Chen, Matthias Nießner
- **开源代码**：https://github.com/SimonGiebenhain/video-diffusion-avatars（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2610.23772 | **项目主页**：https://simongiebenhain.github.io/video-diffusion-avatars/
- **核心摘要**：针对显式3D渲染难复现视频先验、3DMM表情受限的问题，本文微调视频扩散模型构建单图可驱动、多视角一致的3D Avatar。采用可学习表情空间并经解耦消除视角偏差，以代理网格渲染联合控制相机与上半身姿态，辅以相机三元组训练；单张A100训练34小时，Face LPIPS降低29%、JOD提升66%，并生成头发动态与反射折射。
  - 微调视频扩散模型作为隐式3D Avatar先验，采用可学习表情空间突破3DMM舌部与口腔表达上限
  - 通过解耦消除学习表情码的视角偏差，并用代理网格渲染实现表情、上半身姿态与相机视角独立控制
  - 单张A100训练34小时即用公开数据完成，新视角重演Face LPIPS降29%、JOD升66%，多视角一致性领先
- **推荐理由**：顶会级团队将视频扩散先验引入单图可驱动3D Avatar，兼具多视角一致性、表情/姿态/相机解耦控制与开源实现，是3D数字人方向高价值复现对象。

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[arXiv]** Ego-Exo4D 人体网格数据集：面向第一/第三人称同步采集的 4D 人体运动重建 — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
2. **[arXiv]** TalkLikeYou：面向实时说话人头生成的个人说话习惯模仿 — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
3. **[arXiv]** 基于多模态大语言模型的文化遗产组合图像检索噪声文本修饰词精炼 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
4. **[NeurIPS 2026]** PIS：面向蒙皮权重精化的姿态插值平滑性 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
5. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
6. **[AAAI 2027]** PUG：先验引导的各向异性建模用于高表现力 3D 高斯人体 Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
7. **[NeurIPS 2026]** InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
8. **[arXiv]** TokenBrush：基于Token调制的单步前馈3D高斯Avatar风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★9 | [原文](https://arxiv.org/abs/2612.13194)
