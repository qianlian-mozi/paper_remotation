# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-13）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：305 篇 → 领域命中 102 篇 → 开源合规 24 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 一套基函数驱动所有：用于实时 Avatar 的高斯 Blendshape 蒸馏
> 原标题：One Basis to Animate Them All: Gaussian Blendshape Distillation for Real-Time Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-01 | **综合分**：94.05
- **作者**：Ramazan Fazylov, Stamatis Lefkimmiatis, Ivan Laptev
- **开源代码**：https://github.com/ramazan793/gala（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2610.02207 | **项目主页**：https://ramazan793.github.io/gala/
- **核心摘要**：针对预训练3D高斯数字人实时动画受逐帧神经推理制约的问题，提出GALA蒸馏框架：将动画近似为身份无关Blendshape的线性组合，以浅层MLP预测系数并用线性混合替代重解码，同时在渲染感知度量与内存预算下用块局部PCA构建基。无需重训原模型且可泛化到未见身份；在面部与带服装全身三类模型上保持大部分渲染质量，CPU开销最多降三个数量级，移动端达60fps。
  - 将逐帧重神经解码蒸馏为浅层MLP系数预测与身份无关Blendshape线性混合，无需重训原模型
  - 在渲染感知度量与内存预算约束下，用块局部PCA构建紧凑基，兼顾保真度与内存开销
  - 在面部与带服装全身三类Avatar上泛化至未见身份，CPU开销最多降三个数量级，移动端60fps
- **推荐理由**：面向3D高斯数字人实时动画的通用蒸馏方案，开源完整且兼容多类Avatar，对实时虚拟数字人研究与复现价值突出。

### 2. ManifoldSplat：语言引导的3D高斯头部Avatar语义形状编辑
> 原标题：ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-02 | **综合分**：93.09
- **作者**：Antonio Canela, Jordi Sànchez-Riera
- **开源代码**：https://github.com/a-canela/manifoldsplat（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2610.03599 | **项目主页**：https://a-canela.github.io/manifoldsplat/
- **核心摘要**：针对语言驱动3D头部Avatar编辑中局部控制粒度粗、特征纠缠、身份与绑定易被破坏且需逐提示慢速优化的问题，提出首个端到端框架：在结构化FLAME流形内而非无结构高斯点云上执行编辑，从而严格保持身份与动画能力；引入DeltaRegion分区域解耦CVAE前馈预测形状偏移，并用精修阶段恢复视角一致细节。消费级GPU约90秒完成重建与编辑，渲染约800 FPS，在局部提示对齐、几何一致性与身份保持上达到SOTA。
  - 将编辑约束在结构化FLAME流形内，避免直接优化无结构高斯云造成的身份漂移与绑定破坏
  - DeltaRegion按区域解耦的CVAE前馈输出形状delta，配合精修阶段保证多视角几何一致
  - 单目视频重建加编辑约90秒（消费级GPU），渲染约800 FPS，局部对齐与身份保持均达SOTA
- **推荐理由**：面向可驱动3D高斯头部Avatar的语言语义形状编辑，FLAME流形内编辑+前馈CVAE思路新颖且开源、速度快，对数字人可控编辑方向具备较高精读与复现价值。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** 重新审视 Avatar-As-Image：高保真配准即一切 — [代码](https://github.com/pradyumnaym/graft) | [原文](https://arxiv.org/abs/2609.11722)
2. **[arXiv]** ChromaGS：文本驱动的4D高斯Avatar语义编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
3. **[arXiv]** MegaAvatar：基于SMPL-X三维引导的可控说话数字人生成框架 — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
4. **[arXiv]** Video Diffusion Avatars：将视频扩散模型驯化为可控 3D 虚拟数字人 — [代码](https://github.com/SimonGiebenhain/video-diffusion-avatars) | [原文](https://arxiv.org/abs/2610.23772)
5. **[arXiv]** Ego-Exo4D-HM：面向第一/第三人称同步采集的大规模4D人体网格重建数据集与流水线 — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
6. **[arXiv]** Talk Like You: Imitating How You Speak in Real-Time Talking Head Generation — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
7. **[arXiv]** 利用多模态大语言模型精炼噪声文本修饰符的文化遗产组合图像检索 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
8. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
