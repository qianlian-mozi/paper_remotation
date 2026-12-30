# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-30）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：219 篇 → 领域命中 99 篇 → 开源合规 22 篇（顶会/顶刊 5 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. YiMu：以多模态指令实时驱动你的Avatar
> 原标题：YiMu: Direct Your Avatar in Real Time with Versatile Control
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-12-28 | **综合分**：119.73
- **作者**：Yanghao Wang, Hongrui Wang, Dong Liang, Yiling Kuang, Bowen Dong, Rongjin Guo et al.
- **开源代码**：https://github.com/YiMu-VidGen/YiMu (★ 58)（已验证开源代码仓库（HF 关联 · Python））
- **论文链接**：https://arxiv.org/abs/2612.45409 | **项目主页**：https://yimu-vidgen.github.io/v1/
- **核心摘要**：针对交互式视频生成需连续响应控制并保持时序一致、实时数字人难兼顾语音同步与多模态控制的痛点，YiMu v1以参考图像、语音参考和文本指令流为输入，将双向MiniMax-H3骨干经两阶段教师强制适配为因果自回归模型，并用因果ODE蒸馏与长时窗口分布匹配蒸馏实现少步生成。其在分钟级交互场景中实现有竞争力的画质、音视频同步与指令遵循，以并行低精度推理达到768p、24fps流式输出，首帧延迟900ms。
  - 将双向MiniMax-H3骨干经两阶段教师强制转为因果自回归生成，统一语音、动作与场景编辑控制。
  - 支持参考图与语音驱动下同步生成语音和视频，并可实时指定音色、言语、肢体动作及物体交互。
  - 结合因果ODE蒸馏与长时窗口分布匹配蒸馏降低误差累积，实现768p/24fps流式与900ms首帧延迟。
- **推荐理由**：面向实时可驱动数字人，提出因果自回归音视频生成与蒸馏加速方案，开源且报告768p级流式速度，值得精读复现。

### 2. EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure
- **发表/状态**：ACM TOG | **发布日期**：2026-11-05 | **综合分**：122.81
- **作者**：Kwan Yun, Minhyeok Bang, Colette Suhjung Koo, Junyong Noh
- **开源代码**：https://github.com/kwanyun/edgar-code (★ 39)（通过 Hugging Face Papers 关联仓库验证）
- **论文链接**：https://arxiv.org/abs/2611.07909 | **项目主页**：https://kwanyun.github.io/edgar/
- **核心摘要**：【ACM TOG】聚焦「头部与 Talking Head / 3DGS / 渲染与重光照」方向。原文核心摘要：Recent advances in Gaussian splatting have enabled efficient and photorealistic head avatar reconstruction, yet monocular video-based or image-based methods still suffer from under-constrained geometry and texture, leading to artifacts such as blurring, stretching, and temporal i...
  - 发表信息：ACM TOG（顶会/顶刊（Tier-1））
  - 开源状态：通过 Hugging Face Papers 关联仓库验证（★ 39）
  - 命中领域关键词：head avatar, gaussian avatar, gaussian avatars, avatar reconstruction, avatar, gaussian splatting

## 今日开源候补精选池（共 20 篇，前 8 篇速览）

1. **[NeurIPS 2026]** PIS：基于姿态插值平滑性的蒙皮权重精炼 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
2. **[AAAI 2027]** PUG：先验引导各向异性建模的高表现力3D高斯人体Avatar — [代码](https://github.com/ZhaoxinShi-beep/PUG) ★2 | [原文](https://arxiv.org/abs/2612.14184)
3. **[BMVC 2026]** AURA: AUdio-dRiven streaming Avatar — [代码](https://github.com/kyutai-labs/aura) ★81 | [原文](https://arxiv.org/abs/2611.26540)
4. **[arXiv]** TokenBrush：基于Token调制的3D高斯Avatar前馈风格化 — [代码](https://github.com/Visionary-Laboratory/TokenBrush) ★12 | [原文](https://arxiv.org/abs/2612.13194)
5. **[arXiv]** SyDH：音频驱动数字人的视听语音语料库 — [代码](https://github.com/mtec-TUB/SyDH) ★2 | [原文](https://arxiv.org/abs/2612.26353)
6. **[arXiv]** Ani4D：从单目视频重建可动画的4D网格 — [代码](https://github.com/7angel4/Ani4D) | [原文](https://arxiv.org/abs/2612.06393)
7. **[Pacific Graphics 2026]** MGAvatar: Mesh-Bound Gaussians for Head Avatar Geometry and Appearance Modeling — [代码](https://github.com/bnbucv/MGAvatar) | [原文](https://arxiv.org/abs/2609.12850)
8. **[arXiv]** GauBlend: Dynamic Gaussian Blending Bases via One-Step Diffusion for One-Shot Animatable Head Avatars — [代码](https://github.com/ShaelynZ/gaublend) ★7 | [原文](https://arxiv.org/abs/2611.38753)
