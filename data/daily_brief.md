# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-12）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：365 篇 → 领域命中 102 篇 → 开源合规 24 篇（顶会/顶刊 9 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 重访 Avatar-As-Image：高保真配准即一切
> 原标题：Revisiting Avatar-As-Image: High-Fidelity Registration is All You Need
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-09-10 | **综合分**：93.79
- **作者**：Margaret Kostyrko, Yuxuan Xue, Garvita Tiwari, Gerard Pons-Moll
- **开源代码**：https://github.com/pradyumnaym/graft（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2609.11722 | **项目主页**：https://yuxuan-xue.com
- **核心摘要**：针对穿衣人体扫描转标准 UV 纹理/位移图时缺乏高保真配准的痛点，提出多阶段优化管线 AvaImg：用有符号环绕数施加“人体在衣物内”约束，借助三级效率级联将运行时间约降 10 倍、存储省约 95%，并以由粗到细位移优化恢复精细表面。六个数据集上人体拟合、形状估计与配准全面优于基线，纹理配准 PSNR 达 34.48 dB；UV 图经冻结 FLUX VAE 自编码仅增 0.76 mm Chamfer 误差，验证其与图像基础模型兼容。
  - 以有符号环绕数约束人体位于衣物内，并用三级效率级联将优化运行时间降约10倍、存储省约95%。
  - 采用由粗到细位移优化恢复衣褶等精细表面，输出带UV纹理的SMPL(-X)+D高保真配准。
  - 六数据集上拟合/形状/配准均优于基线，PSNR 34.48dB；FLUX VAE验证UV图兼容2D生成先验。
- **推荐理由**：直击3D可驱动数字人配准瓶颈，方法扎实且承诺开源，对UV Avatar生成与复现极具价值。

### 2. ManifoldSplat：语言引导的3D高斯头部Avatar语义形状编辑
> 原标题：ManifoldSplat: Language-Guided Semantic Shape Editing of 3D Gaussian Head Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-02 | **综合分**：93.63
- **作者**：Antonio Canela, Jordi Sànchez-Riera
- **开源代码**：https://github.com/a-canela/manifoldsplat（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2610.03599 | **项目主页**：https://a-canela.github.io/manifoldsplat/
- **核心摘要**：现有文本驱动的高斯头部Avatar编辑难以实现细粒度局部控制，常出现属性纠缠与几何不一致，逐提示优化速度慢且易损害身份与绑定。ManifoldSplat 在结构化的 FLAME 流形内而非无结构高斯点云上执行编辑，提出逐区域解耦的 CVAE（DeltaRegion）前馈预测形状增量，并辅以精修阶段恢复视角一致细节。消费级 GPU 上约 90 秒完成重建与编辑，渲染约 800 FPS，在局部提示对齐、几何连贯性与身份保持上达到新 SOTA。
  - 编辑发生在 FLAME 结构化流形而非无结构高斯点云，从表征层面保证身份一致与骨骼绑定不被破坏
  - 提出 DeltaRegion 逐区域解耦 CVAE，前馈输出局部形状增量，并以精修阶段恢复多视角一致的高频几何细节
  - 单目视频重建加编辑约 90 秒、渲染约 800 FPS，在局部提示对齐与几何连贯性上取得 SOTA，适合交互式编辑
- **推荐理由**：面向可动画 3DGS 头部 Avatar 的语言驱动局部形状编辑，FLAME 流形约束加前馈 CVAE 的思路新颖且已开源，是数字人可控编辑方向值得精读与复现的工作。

## 今日开源候补精选池（共 22 篇，前 8 篇速览）

1. **[arXiv]** 一套基即动万物：高斯 Blendshape 蒸馏实现实时 3D 数字人 — [代码](https://github.com/ramazan793/gala) | [原文](https://arxiv.org/abs/2610.02207)
2. **[arXiv]** ChromaGS：面向4D高斯数字人的文本驱动语义颜色编辑 — [代码](https://github.com/a-canela/chromags) | [原文](https://arxiv.org/abs/2610.03441)
3. **[arXiv]** MegaAvatar：基于SMPL-X引导的可控说话数字人生成 — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
4. **[arXiv]** 视频扩散 Avatar：将视频扩散模型转化为可控 3D Avatar — [代码](https://github.com/SimonGiebenhain/video-diffusion-avatars) | [原文](https://arxiv.org/abs/2610.23772)
5. **[arXiv]** Ego-Exo4D-HM：面向第一/第三人称同步捕获的4D人体运动重建数据集 — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
6. **[arXiv]** 基于多模态大语言模型精炼噪声文本修饰符的文化遗产组合图像检索 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
7. **[arXiv]** Talk Like You: Imitating How You Speak in Real-Time Talking Head Generation — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
8. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
