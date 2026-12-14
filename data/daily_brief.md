# AvatarPulse · 3D 数字人每日开源顶会论文简报（2026-12-14）

- 领域：3D Animatable Avatar / 虚拟数字人
- 筛选规则：顶会/顶刊优先 · 100% 校验具备开源代码（含部分开源）
- 当日扫描：288 篇 → 领域命中 103 篇 → 开源合规 23 篇（顶会/顶刊 8 篇）
- 交互式展示页（支持闲暇探索更多论文）：https://qianlian-mozi.github.io/paper_remotation/

## 今日精选 Top 2

### 1. 重访 Avatar-As-Image：高保真配准是唯一关键
> 原标题：Revisiting Avatar-As-Image: High-Fidelity Registration is All You Need
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-09-10 | **综合分**：93.51
- **作者**：Margaret Kostyrko, Yuxuan Xue, Garvita Tiwari, Gerard Pons-Moll
- **开源代码**：https://github.com/pradyumnaym/graft（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2609.11722 | **项目主页**：https://yuxuan-xue.com
- **核心摘要**：针对穿衣人体UV表征因配准不准而质量受限的痛点，提出AvaImg多阶段优化管线，用带符号绕数约束身体位于衣物内，并以三级效率级联和由粗到细位移优化恢复细节。其在六个数据集上优于基线，纹理配准PSNR达34.48dB；UV图经冻结FLUX VAE自编码仅增0.76mm Chamfer误差，验证与图像基础模型兼容。
  - 多阶段优化配准管线，用带符号绕数约束身体位于衣物内，三级级联提速约10倍并省约95%存储。
  - 由粗到细位移优化恢复表面细节，实现SMPL(-X)+D与UV纹理高保真配准，PSNR达34.48dB。
  - UV图经冻结FLUX VAE自编码仅增0.76mm Chamfer误差，验证落于自然图像分布，可借2D生成先验。
- **推荐理由**：该论文直面3D穿衣Avatar的SMPL-X+D高保真配准核心瓶颈，方法完整、六数据集验证且开源，是数字人UV表征与生成管线的高价值精读复现对象。

### 2. ChromaGS：文本驱动的4D高斯数字人语义编辑
> 原标题：ChromaGS: Text-Driven Semantic Editing of 4D Gaussian Avatars
- **发表/状态**：arXiv 预印本 | **发布日期**：2026-10-02 | **综合分**：91.55
- **作者**：Antonio Canela, Jordi Sànchez-Riera
- **开源代码**：https://github.com/a-canela/chromags（检测到开源代码仓库（项目主页提取））
- **论文链接**：https://arxiv.org/abs/2610.03441 | **项目主页**：https://a-canela.github.io/chromags/
- **核心摘要**：针对可驱动3D高斯头部Avatar难以实时按语义改色的问题，ChromaGS为每个高斯基元学习到语义区域的软分配，并将颜色解耦为区域级基色与高斯级残差；改色在渲染时即时完成，无需重训练。两阶段语言管线可把自然语言指令解析为绝对或相对目标色，并支持确定性、精确局部的语义控制。实验在多种受试者上保持外观细节一致，对区域基色的调整能自然传播到所有相关高斯基元，交互直观，同时避免生成式编辑可能带来的非预期改动。
  - 每个高斯基元学习软语义区域分配，并将颜色解耦为区域级基色与高斯级残差，从而实现连贯的色彩传播。
  - 渲染时直接改色，无需重训练，也无需重新优化几何；因此支持实时、语言引导的绝对或相对调整。
  - 相比生成式编辑，本方法能够确定性、精确局部地控制，并在多受试者上忠实保持外观细节与身份特征。
- **推荐理由**：该工作面向可驱动4D高斯数字人Avatar，在渲染时进行语义级改色，无需重训练且方法确定性，并开源代码，对虚拟数字人编辑与交互应用具有明确技术贡献和复现价值。

## 今日开源候补精选池（共 21 篇，前 8 篇速览）

1. **[arXiv]** MegaAvatar：可控说话数字人生成 — [代码](https://github.com/Jeoyal/MegaAvatar) | [原文](https://arxiv.org/abs/2609.39273)
2. **[arXiv]** Video Diffusion Avatars：将视频扩散模型驯化为可控3D数字人 — [代码](https://github.com/SimonGiebenhain/video-diffusion-avatars) | [原文](https://arxiv.org/abs/2610.23772)
3. **[arXiv]** Ego-Exo4D 人体网格数据集：面向第一视角与第三人称捕获的4D人体运动重建 — [代码](https://github.com/Abhiram824/egoexo4d_human_meshes) | [原文](https://arxiv.org/abs/2609.30187)
4. **[arXiv]** Talk Like You：实时说话人头生成中模仿个人说话习惯 — [代码](https://github.com/BQ-Wang0511/TalkLikeYou) | [原文](https://arxiv.org/abs/2610.06658)
5. **[arXiv]** 利用多模态大语言模型精炼噪声文本修饰符的文化遗产组合图像检索 — [代码](https://github.com/StevenXuf/RefinedGLAM4CIR) | [原文](https://arxiv.org/abs/2612.11049)
6. **[NeurIPS 2026]** PIS：面向蒙皮权重细化的姿态插值平滑性 — [代码](https://github.com/Fugtemypt123/PIS) | [原文](https://arxiv.org/abs/2612.10443)
7. **[ACM TOG]** EDGAR: Efficient Diffusion-Driven Gaussian Avatar Refinement via Synthetic Failure — [代码](https://github.com/kwanyun/edgar-code) ★38 | [原文](https://arxiv.org/abs/2611.07909)
8. **[NeurIPS 2026]** InstantHand: Feed-Forward 3D Gaussian Splatting for Animatable Hand Avatar Reconstruction from a Single Image — [代码](https://github.com/coolho1129/InstantHand) ★14 | [原文](https://arxiv.org/abs/2611.08330)
