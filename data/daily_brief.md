# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-29）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：125 篇 → 领域命中 26 篇 → 开源合规 11 篇（顶会/顶刊 3 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. PHOSA：照片级真实 3D 手语 Avatar 建模与基准
> 原标题：PHOSA: Photorealistic 3D Sign Avatar Modeling and Benchmark
- **发表/状态**：ECCV 2026 | **发布日期**：2026-09-24 | **综合分**：120.74
- **作者**：Haodong Wang, Hezhen Hu, Wengang Zhou, Houqiang Li
- **开源代码**：https://github.com/RomanHauksson/academic-project-astro-template (★ 567)（已验证开源代码仓库（HF 关联 · Astro））
- **论文链接**：https://arxiv.org/abs/2609.29292 | **项目主页**：https://naaapi.github.io/PHOSA
- **核心摘要**：针对手语数字人复杂手势与细腻表情难以高保真建模的问题，论文构建首个与聋人专家协同设计的多视角中文手语数据集MVSign，并提出混合SMPL-X拟合流程精确标注身体、手部与面部参数。方法采用解耦的身体、头部、手部Avatar表征与运动感知采样策略，缓解运动模糊并平衡手势多样性；在MVSign上取得高保真结果，尤其手部与面部细节突出，并可泛化至单目野生手语视频。
  - 提出混合SMPL-X拟合流水线，可生成身体、手部与面部精确参数，并支持单目场景迁移。
  - 构建首个多视角中文手语MVSign数据集，由聋人专家共同设计，含多样手势与丰富标注。
  - 解耦Avatar表征与运动感知采样兼顾手势多样性及去模糊，手部面部细节高保真并可泛化单目视频。
- **推荐理由**：ECCV 2026手语Avatar工作，兼具新数据集、SMPL-X标注流水线与解耦驱动表征，开源且高度契合3D可驱动数字人研究与复现。

### 2. MoMoBench：面向智能体三维建模与运动生成的基准评测
> 原标题：MoMoBench: Benchmarking Agentic 3D Modeling and Motion
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-22 | **综合分**：72.0
- **作者**：Xiaowen Yang, Xiangkun Hu, Zhengfan Wu
- **开源代码**：https://github.com/ernie-research/MoMoBench（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2612.43194 | **项目主页**：https://ernie-research.github.io/MoMoBench/
- **核心摘要**：针对LLM难以端到端生成可动画三维工程的问题，MoMoBench构建303条真实制作需求，覆盖101类场景、物体与角色及14,064条任务细则，评测绑定、关节机构、形态键、相机编排与动力学等运动能力。它无需参考网格，直接检查最终.blend与视频，结合15类探针、自适应多视角渲染和5票视觉评判；与人类共识达81.8%成对一致和0.911 ROC-AUC，15个前沿模型4,545次交付中70.7%未过缺陷检查。
  - 构建303条真实需求、14,064条细则的端到端动画三维工程评测基准，覆盖101类对象。
  - 以15类程序探针、自适应多视角渲染和5票视觉评判直接验证最终.blend与视频，无需参考网格。
  - 15个前沿模型4,545次交付中70.7%存在缺陷，揭示绑定与几何节点仍是主要瓶颈。
- **推荐理由**：该基准系统评测LLM生成可动画3D工程的绑定与运动能力，对数字人/角色动画智能体有参考价值，但并非Avatar专用方法或表征创新，故相关性中等。

## 今日开源候补精选池（共 9 篇，前 8 篇速览）

1. **[arXiv]** PhotoKoopman-ODE：面向因果未来预测的光度校准双尺度3D高斯世界模型 — [代码](https://github.com/FATEAXS/PhotoKoopman-ODE) | [原文](https://arxiv.org/abs/2612.08790)
2. **[NeurIPS 2026]** PIS：面向蒙皮权重细化的姿态插值平滑性正则 — [代码](https://github.com/Fugtemypt123/PIS) ★5 | [原文](https://arxiv.org/abs/2612.10443)
3. **[Pacific Graphics 2026]** MGAvatar：用于头部Avatar几何与外观建模的网格绑定高斯 — [代码](https://github.com/bnbucv/MGAvatar) ★6 | [原文](https://arxiv.org/abs/2609.12850)
4. **[arXiv]** Ani4D: 从单目视频重建可驱动的 4D 网格资产 — [代码](https://github.com/7angel4/Ani4D) ★17 | [原文](https://arxiv.org/abs/2612.06393)
5. **[arXiv]** 重审 Avatar-As-Image：高保真配准即所需 — [代码](https://github.com/pradyumnaym/graft) ★33 | [原文](https://arxiv.org/abs/2609.11722)
6. **[arXiv]** ManifoldSplat：语言引导的3D高斯可动画数字人头语义形状编辑 — [代码](https://github.com/a-canela/manifoldsplat) ★2 | [原文](https://arxiv.org/abs/2610.03599)
7. **[arXiv]** MegaAvatar: Controllable Talking Avatar Generation — [代码](https://github.com/Jeoyal/MegaAvatar) ★10 | [原文](https://arxiv.org/abs/2609.39273)
8. **[arXiv]** AudioLift: Audio-Driven Single Image to Full-Head Gaussian Avatar via Multi-view Video Generation — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
