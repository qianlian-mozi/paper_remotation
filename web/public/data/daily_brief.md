# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-10）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：361 篇 → 领域命中 101 篇 → 开源合规 23 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. PUG：先验引导各向异性的高表现力3D高斯人体Avatar
> 原标题：PUG: Prior-Guided Anisotropy for Expressive 3D Gaussian Human Avatars
- **发表/状态**：AAAI 2027 | **发布日期**：2026-12-09 | **综合分**：126.11
- **作者**：Zhaoxin Shi, Shutong Zhou, Zhongyi Zhang, Yanpu Yu, Tianyi Wei, Weiming Zhang
- **开源代码**：https://github.com/ZhaoxinShi-beep/PUG (★ 0)（已验证开源代码仓库（HF 关联））
- **论文链接**：https://arxiv.org/abs/2612.14184
- **核心摘要**：针对大关节运动下3DGS人体Avatar因光度优化将高斯中心偏移与各向异性足迹相互折中、产生姿态相关几何的问题，PUG将LBS变形场编码的局部几何先验转为脱离梯度的姿态依赖各向异性引导，并保留残差预测非运动学效应；结合局部姿态与全局表情条件及手脸高分辨率变形场，在三组多视角数据上提升保真度与感知质量，并泛化到单目视频驱动与跨姿态动画。
  - 将LBS变形场中的局部几何转化为脱离梯度的各向异性先验，并保留残差分支建模非运动学形变
  - 联合局部姿态与全局表情条件，在手部与面部等高关节密度区域采用更高分辨率变形场
  - 三组多视角数据集上保真度与感知质量优于基线，驱动诊断显示非几何各向异性降低并泛化到未见姿态
- **推荐理由**：AAAI 2027的3DGS人体Avatar工作，提出可解释的LBS先验引导各向异性并已开源，适合精读复现与驱动泛化研究。

### 2. Ani4D：从单目视频重建可动画 4D 网格
> 原标题：Ani4D: Animatable 4D Mesh Reconstruction from Monocular Video
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-03 | **综合分**：100.25
- **作者**：Angel Y. He, Andrea Vedaldi, Zeren Jiang
- **开源代码**：https://github.com/7angel4/Ani4D（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2612.06393 | **项目主页**：https://7angel4.github.io/ani-4d/
- **核心摘要**：现有前馈视频到 4D 方法依赖顶点级形变，易扭曲刚性部件、拉伸几何并粘连相邻部件。Ani4D 借助大规模静态数据预训练的绑定式图像到 3D 模型提供的几何与关节先验，逐帧预测姿态几何与骨架，在运动学树上求解关节变换并施加线性混合蒙皮，输出结构一致的动画；无输入资产时由现成生成器与绑定器从首帧构建。作者还构建 agentic 流水线整理并生成 15100 段动画片段，在自建 AniBench（50 段未见骨架、四视角）与视频单目 MeshBench 上多项指标优于先前方法。
  - 以预训练绑定式 image-to-3D 模型的几何与关节先验为基座，逐帧预测骨架并估计运动学树上的关节变换
  - 用线性混合蒙皮替代逐顶点形变驱动，明显缓解刚性部件扭曲、几何拉伸与相邻部件粘连
  - agentic 流水线产出 1.51 万段动画数据，在未见骨架的 AniBench 与视频单目 MeshBench 上多指标领先
- **推荐理由**：将骨骼绑定先验引入单目视频到可动画 4D 重建，方案新颖、开源完整且直接服务 3D 数字人骨骼驱动方向，值得精读复现。

## 今日开源候补精选池（共 21 篇，前 8 篇速览）

1. **[arXiv]** AudioLift：基于多视角视频生成的音频驱动单图全头部高斯数字人 — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
2. **[arXiv]** ManifoldSplat：语言引导的FLAME流形上3DGS可动画头部Avatar语义形状编辑 — [代码](https://github.com/a-canela/manifoldsplat) | [原文](https://arxiv.org/abs/2610.03599)
3. **[arXiv]** 重访 Avatar-as-Image：高保真 SMPL(-X)+D 配准是关键 — [代码](https://github.com/pradyumnaym/graft) | [原文](https://arxiv.org/abs/2609.11722)
4. **[arXiv]** ChromaGS：文本驱动的4D高斯数字人语义编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
5. **[arXiv]** One Basis to Animate Them All: Gaussian Blendshape Distillation for Real-Time Avatars — [代码](https://github.com/ramazan793/gala) | [原文](https://arxiv.org/abs/2610.02207)
6. **[arXiv]** MegaAvatar: Controllable Talking Avatar Generation — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
7. **[arXiv]** Video Diffusion Avatars: Taming Video Diffusion Models into Controllable 3D Avatars — [代码](https://github.com/SimonGiebenhain/video-diffusion-avatars) | [原文](https://arxiv.org/abs/2610.23772)
8. **[arXiv]** Ego-Exo4D Human Meshes Dataset: 4D Human Motion Reconstruction for Ego-Exo Captures — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
