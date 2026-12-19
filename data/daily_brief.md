# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-19）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：333 篇 → 领域命中 101 篇 → 开源合规 24 篇（顶会/顶刊 7 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 利用多模态大语言模型精炼含噪文本修饰词的文化遗产组合图像检索
> 原标题：Refining Noisy Textual Modifiers for Cultural Heritage Composed Image Retrieval with Multimodal Large Language Models
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-07 | **综合分**：50.54
- **作者**：Fan Xu, Luis A. Leiva
- **开源代码**：https://github.com/StevenXuf/RefinedGLAM4CIR（检测到开源代码仓库（论文原文/备注））
- **论文链接**：https://arxiv.org/abs/2612.11049
- **核心摘要**：本文针对文化遗产领域的组合图像检索数据集 EUFCC-CIR，该数据集的修正文本由固定模板生成，存在噪声且缺少视觉上下文。作者提出基于 MLLM 的精炼流程：让模型直接对比参考图与至多三张真值目标图，生成描述关键变化的短指令，并复查语言离群项，从而得到目标条件化的文本修正。随后注入模拟文本损坏，评测检索模型的鲁棒性。结果显示生成的修正词在分布内与分布外划分上均取得最佳检索性能，打字类损坏影响较小，并开源了精炼数据集与代码。
  - 提出目标条件化的 MLLM 文本修正流程：对比参考图与真值目标、生成短指令、筛查语言离群项。
  - 构建模拟文本损坏评测协议，系统检验检索模型在打字、拼写等噪声下的鲁棒性。
  - 精炼修正词在分布内与分布外划分均优于原始模板文本，三次运行一致，并开源数据集与代码。
- **推荐理由**：该论文聚焦文化遗产组合图像检索与 MLLM 文本精炼，不涉及 3D 可驱动数字人、人体表征或动画渲染，与 Avatar 方向关联很弱。

### 2. EDGAR：基于合成失败样本的高效扩散驱动高斯Avatar精细化
> 原标题：EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：146.12
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 38)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：针对单目视频或图像重建高斯头部Avatar因几何与纹理欠约束而产生模糊、拉伸及时序不稳定伪影的问题，EDGAR构建融合真实与合成退化渲染的EDGAR-SET三元组数据集，并以一步扩散骨干结合融合模块注入Sapiens自监督身份特征，配合MoE应对多样退化类型；精修后的多视角渲染作为伪目标优化单一底层高斯Avatar，最终渲染无需逐帧运行EDGAR。实验在三种重建方法、三种设置下感知与重建指标均优于原始输出和SDEdit基线，并改善跨视角一致性及大偏航角、张嘴表情鲁棒性。
  - 提出EDGAR-SET混合三元组数据集，以真实与合成退化渲染模拟高斯Avatar失败样本。
  - 一步扩散骨干融合Sapiens身份特征并用MoE适配多样退化类型与严重程度。
  - 以精修多视角渲染为伪目标优化单一高斯Avatar，免逐帧推理并提升跨视角一致性。
- **推荐理由**：ACM TOG论文，面向3D可驱动高斯头部Avatar提出数据集、扩散精修与伪目标优化方案，且代码开源，对数字人重建与渲染质量提升具有很高精读与复现价值。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[NeurIPS 2026]** InstantHand：从单张图像前馈式重建可驱动 3D Gaussian Splatting 手部 Avatar — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
2. **[AAAI 2027]** PUG：先验引导的各向异性建模用于高表现力3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★0 | [原文](https://arxiv.org/abs/2612.14184)
3. **[arXiv]** TokenBrush：通过Token调制实现前馈式3D高斯Avatar风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★10 | [原文](https://arxiv.org/abs/2612.13194)
4. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★79 | [原文](https://arxiv.org/abs/2611.26540)
5. **[ECCV 2026]** DiGS-Avatar: Single-Image Animatable 3D Human Reconstruction via UV-Space Diffusion — [代码](https://github.com/KLMAV-CUC/DiGS-Avatar) | [原文](https://arxiv.org/abs/2608.20759)
6. **[NeurIPS 2026]** PIS: Pose-Interpolation Smoothness for Skinning Weight Refinement — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
7. **[arXiv]** SyDH：音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
8. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
