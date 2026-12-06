# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-06）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：331 篇 → 领域命中 96 篇 → 开源合规 21 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. DiGS-Avatar：基于UV空间扩散的单图可动画3D人体重建
> 原标题：DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion
- **发表/状态**：ECCV 2026 | **发布日期**：2026-08-21 | **综合分**：126.84
- **作者**：Jiakun Li, Li Fang, Hao Zhu, Fei Hu, Long Ye, Yuan Zhang et al.
- **开源代码**：https://github.com/KLMAV-CUC/DiGS-Avatar（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2608.20759
- **核心摘要**：针对单图3D人体重建纹理过平滑、几何不一致，且扩散方法依赖多视角合成、计算昂贵的问题，DiGS-Avatar将任务重构为UV隐空间扩散补全，从设计上保证3D一致性。方法采用教师-学生框架：多视角教师提供几何对齐的伪真值隐变量监督单视角扩散学生；再以该隐变量为结构骨架注入高层语义特征以恢复纹理细节，最终解码为3D Gaussian原语。仅0.71秒即可重建完整可动画avatar，保真度与零样本泛化达SOTA。
  - 将单图人体重建重构为UV隐空间扩散补全任务，借UV表征天然保证多视角3D一致性，免去昂贵多视角合成
  - 教师-学生蒸馏：多视角教师输出几何对齐伪真值隐变量监督单视角学生，并解耦结构骨架与语义纹理注入
  - 0.71秒重建完整可动画3DGS avatar，支持姿态驱动，视觉保真度与零样本泛化达到或接近SOTA
- **推荐理由**：ECCV 2026单图可动画3D数字人工作，UV扩散+教师学生蒸馏思路新颖且已开源，0.71秒推理极具落地价值，值得精读复现。

### 2. MGAvatar：网格绑定高斯用于头部虚拟人的几何与外观建模
> 原标题：MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling
- **发表/状态**：Pacific Graphics 2026 | **发布日期**：2026-09-11 | **综合分**：116.5
- **作者**：Lei Shi, Sen Peng, Zhiyang Deng, Zhonggui Chen, Xiaohu Guo, Baorong Yang et al.
- **开源代码**：https://github.com/bnbucv/MGAvatar（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2609.12850 | **项目主页**：https://bnbucv.github.io/MGAvatar/
- **核心摘要**：现有高斯头部虚拟人多依赖FLAME等参数化模板初始化与驱动，缺乏个性化先验，难以表达头发、服饰等结构。MGAvatar提出高斯-网格混合表征与两种绑定模式：受约束的顶点绑定高斯配合渐进式网格变形与姿态相关偏移重建几何；几何稳定后切换为面绑定高斯建模外观，并用视角条件神经颜色场与观测空间偏移网络保证跨姿态视角一致。多视角与单目视频实验表明渲染质量优于现有方法。
  - 提出高斯-网格混合表征，顶点绑定高斯受约束驱动渐进式网格变形，并配姿态相关偏移建模非刚性形变
  - 几何稳定后转为面绑定高斯，结合视角条件神经颜色场消除独立优化色偏，提升跨姿态视角外观一致性
  - 观测空间高斯偏移网络增强动态面部纹理细节，多视角与单目视频实验渲染质量全面优于现有方法
- **推荐理由**：Pacific Graphics 2026 头部可驱动虚拟人工作，网格绑定高斯双阶段表征思路新颖且代码开源，值得精读复现。

## 今日开源候补精选池（共 19 篇，前 8 篇速览）

1. **[SIGGRAPH Asia 2026]** TailorRig：面向服装感知绑定的可控结构化辅助骨架生成 — [代码](https://github.com/Tencent/TailorRig) | [原文](https://arxiv.org/abs/2611.02902)
2. **[arXiv]** HumanSkill-4D：可动画高斯Avatar的免训练时空语言查询与指代分割 — [代码](https://github.com/aigc3d/LHM-plusplus) ★733 | [原文](https://arxiv.org/abs/2610.24452)
3. **[NeurIPS 2026]** GLARE：生成具有恰当反应的聆听头部 — [代码](https://github.com/lzk901372/glare) | [原文](https://arxiv.org/abs/2609.40317)
4. **[arXiv]** GauBlend：基于单步扩散的动态高斯混合基单图可驱动头部Avatar — [代码](https://github.com/ShaelynZ/gaublend) ★2 | [原文](https://arxiv.org/abs/2611.38753)
5. **[arXiv]** OrdiHand-GS：面向数字手语者的序数引导跟踪与手部精修高斯化身 — [代码](https://github.com/mmxMichelle/OrdiHand-GS) ★4 | [原文](https://arxiv.org/abs/2611.33465)
6. **[arXiv]** FlashMotion：超高速长时程3D人体动作生成 — [代码](https://github.com/Sun-Happy-YKX/FlashMotion-release) | [原文](https://arxiv.org/abs/2611.13626)
7. **[arXiv]** AudioLift: Audio-Driven Single Image to Full-Head Gaussian Avatar via Multi-view Video Generation — [代码](https://github.com/ZhuoyuanJiang/AudioLift) ★6 | [原文](https://arxiv.org/abs/2610.31747)
8. **[arXiv]** ChromaGS: Text-Driven Semantic Editing of 4D Gaussian Avatars — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
