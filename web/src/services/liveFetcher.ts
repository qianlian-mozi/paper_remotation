import type {
  DailyDataset,
  FetchMoreParams,
  FetchMoreResult,
  LocalEngineHealth,
  Paper,
} from '../types';

const VENUE_PATTERNS: Array<{ name: string; tier: number; regex: RegExp }> = [
  { name: 'SIGGRAPH Asia', tier: 1, regex: /\bsiggraph\s*asia\b/i },
  { name: 'SIGGRAPH', tier: 1, regex: /\bsiggraph\b(?!\s*asia)/i },
  { name: 'ACM TOG', tier: 1, regex: /\b(acm\s+tog|acm\s+transactions\s+on\s+graphics|trans\.?\s*graph\.?)\b/i },
  { name: 'CVPR', tier: 1, regex: /\bcvpr\b/i },
  { name: 'ICCV', tier: 1, regex: /\biccv\b/i },
  { name: 'ECCV', tier: 1, regex: /\beccv\b/i },
  { name: 'IEEE TPAMI', tier: 1, regex: /\b(tpami|pami|transactions\s+on\s+pattern\s+analysis)\b/i },
  { name: 'NeurIPS', tier: 1, regex: /\b(neurips|nips)\b/i },
  { name: 'ICLR', tier: 1, regex: /\biclr\b/i },
  { name: 'ICML', tier: 1, regex: /\bicml\b/i },
  { name: 'IEEE TVCG', tier: 2, regex: /\b(tvcg|transactions\s+on\s+visualization\s+and\s+computer\s+graphics)\b/i },
  { name: 'Eurographics', tier: 2, regex: /\b(eurographics|computer\s+graphics\s+forum)\b/i },
  { name: '3DV', tier: 2, regex: /\b3dv\b/i },
  { name: 'ACM MM', tier: 2, regex: /\b(acm\s*mm|acm\s+multimedia)\b/i },
  { name: 'AAAI', tier: 2, regex: /\baaai\b/i },
];

const SUBTOPIC_RULES: Array<{ label: string; terms: string[] }> = [
  { label: '全身可驱动 Avatar', terms: ['human avatar', 'animatable', 'clothed human', 'smpl', '3d human', '4d human', 'drivable'] },
  { label: '头部与 Talking Head', terms: ['head avatar', 'talking head', 'talking face', 'facial', 'portrait', 'flame', 'audio-driven', 'gaze'] },
  { label: '3DGS / 渲染与重光照', terms: ['gaussian', '3dgs', '2dgs', 'relight', 'nerf', 'radiance', 'volumetric'] },
  { label: '绑定 / 服装与动作驱动', terms: ['rigging', 'skinning', 'garment', 'cloth', 'retargeting', 'hand avatar', 'motion'] },
  { label: '生成式数字人', terms: ['generation', 'digital human', 'virtual human', 'diffusion', 'text-to-avatar'] },
];

function detectVenue(text: string): { venue: string; tier: number } {
  for (const item of VENUE_PATTERNS) {
    const m = text.match(item.regex);
    if (m && m.index !== undefined) {
      const slice = text.slice(Math.max(0, m.index - 8), m.index + m[0].length + 14);
      const year = slice.match(/\b(202\d)\b/);
      return { venue: year ? `${item.name} ${year[1]}` : item.name, tier: item.tier };
    }
  }
  return { venue: '', tier: 0 };
}

function inferSubtopics(text: string): string[] {
  const lower = text.toLowerCase();
  const matched = SUBTOPIC_RULES.filter((r) => r.terms.some((t) => lower.includes(t))).map((r) => r.label);
  return matched.length > 0 ? matched.slice(0, 3) : ['3D 数字人综合'];
}

function extractArxivId(text: string): string {
  const m = text.match(/(?:arxiv\.org\/(?:abs|pdf)\/|arXiv[:\s]+)(\d{4}\.\d{4,5})/i);
  return m ? m[1] : '';
}

export async function checkLocalEngine(): Promise<LocalEngineHealth> {
  const controller = new AbortController();
  const timer = window.setTimeout(() => controller.abort(), 1600);
  try {
    const resp = await fetch('./api/health', { signal: controller.signal });
    if (!resp.ok) {
      return { available: false, llm_enabled: false, require_open_source: true };
    }
    const data = await resp.json();
    if (data && data.ok) {
      return {
        available: true,
        llm_enabled: Boolean(data.llm_enabled),
        require_open_source: Boolean(data.require_open_source ?? true),
      };
    }
  } catch {
    // Expected when hosted purely statically on GitHub Pages
  } finally {
    window.clearTimeout(timer);
  }
  return { available: false, llm_enabled: false, require_open_source: true };
}

export async function triggerLocalDailyRefresh(): Promise<DailyDataset> {
  const resp = await fetch('./api/refresh-daily', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({}),
  });
  if (!resp.ok) {
    throw new Error(`本地刷新失败 (HTTP ${resp.status})`);
  }
  const data = await resp.json();
  if (!data.ok || !data.dataset) {
    throw new Error(data.error || '本地刷新未返回有效数据');
  }
  return data.dataset as DailyDataset;
}

async function fetchFromLocalEngine(params: FetchMoreParams): Promise<FetchMoreResult> {
  const offset = (params.page - 1) * Math.max(12, params.limit * 2);
  const resp = await fetch('./api/fetch-more', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      keyword: params.keyword,
      venue_only: params.venueOnly,
      lookback_days: params.lookbackDays,
      limit: params.limit,
      offset,
      exclude_ids: params.excludeIds,
      use_llm: params.useLlm,
    }),
  });
  if (!resp.ok) {
    throw new Error(`本地引擎请求失败 (HTTP ${resp.status})`);
  }
  const data = await resp.json();
  if (!data.ok) {
    throw new Error(data.error || '本地引擎返回错误');
  }
  const papers: Paper[] = (data.papers || []).map((p: Paper) => ({
    ...p,
    origin_tag: 'live_fetch',
  }));
  return {
    papers,
    mode: 'local_python_engine',
    sourceSummary: `本地 Python 引擎实时检索（arXiv + HF + 开源校验${params.useLlm ? ' + LLM 精读' : ''}）`,
    hasMore: papers.length > 0,
  };
}

async function fetchFromGitHubLive(params: FetchMoreParams): Promise<Paper[]> {
  const kw = params.keyword.trim() || '3D animatable avatar';
  const cutoffDate = new Date(Date.now() - params.lookbackDays * 86400_000)
    .toISOString()
    .slice(0, 10);

  // Focus on academic paper repositories in 3D Avatar domain
  const venuePart = params.venueOnly
    ? ' (SIGGRAPH OR CVPR OR ICCV OR ECCV OR NeurIPS OR TOG OR TVCG)'
    : '';
  const query = `${kw}${venuePart} (avatar OR human OR head OR SMPL OR FLAME OR gaussian) pushed:>=${cutoffDate}`;
  const url = `https://api.github.com/search/repositories?q=${encodeURIComponent(
    query
  )}&sort=stars&order=desc&per_page=${Math.min(20, params.limit * 2)}&page=${params.page}`;

  const resp = await fetch(url, {
    headers: { Accept: 'application/vnd.github+json' },
  });
  if (!resp.ok) {
    return [];
  }
  const json = await resp.json();
  const items = Array.isArray(json.items) ? json.items : [];
  const results: Paper[] = [];

  for (const repo of items) {
    const desc = String(repo.description || '').trim();
    const fullName = String(repo.full_name || '');
    const topics: string[] = Array.isArray(repo.topics) ? repo.topics : [];
    const combined = `${repo.name || ''} ${desc} ${topics.join(' ')}`;
    const lower = combined.toLowerCase();

    // Filter out unrelated generic avatar icon/UI libraries
    const looksAcademicOr3D =
      /(3d|avatar|smpl|flame|gaussian|nerf|talking|human|relight|rigging|siggraph|cvpr|iccv|eccv|neurips|iclr|arxiv|paper|official)/i.test(
        lower
      );
    if (!looksAcademicOr3D || !desc) continue;

    const { venue, tier } = detectVenue(combined);
    if (params.venueOnly && tier === 0) continue;

    const arxivId = extractArxivId(`${desc} ${repo.homepage || ''}`);
    const id = arxivId || `gh:${fullName}`;
    const publishedDate = String(repo.pushed_at || repo.created_at || '').slice(0, 10);
    const stars = typeof repo.stargazers_count === 'number' ? repo.stargazers_count : null;
    const subtopics = inferSubtopics(combined);

    const venueScore = tier === 1 ? 36 : tier === 2 ? 24 : 0;
    const popScore = stars ? Math.min(14, Math.log1p(stars) * 1.8) : 0;
    const totalScore = Number((28 + venueScore + 16 + popScore).toFixed(1));

    const homepage = String(repo.homepage || '').trim();
    const projectUrl =
      homepage && !homepage.includes('github.com') && homepage.startsWith('http') ? homepage : '';

    results.push({
      id,
      title: desc.length > 16 ? desc : `${repo.name}: 3D Avatar Open-Source Implementation`,
      authors: [repo.owner?.login || 'GitHub Community'],
      published_date: publishedDate,
      abstract: desc,
      url: arxivId ? `https://arxiv.org/abs/${arxivId}` : String(repo.html_url),
      pdf_url: arxivId ? `https://arxiv.org/pdf/${arxivId}.pdf` : '',
      sources: ['github'],
      venue,
      venue_tier: tier,
      code_url: String(repo.html_url),
      code_urls: [String(repo.html_url)],
      code_status: 'verified_repo',
      code_note: `GitHub 实时检索开源仓库${repo.language ? ` · ${repo.language}` : ''}`,
      github_stars: stars,
      project_url: projectUrl,
      subtopics,
      domain_score: 28,
      venue_score: venueScore,
      code_score: 16,
      popularity_score: Number(popScore.toFixed(1)),
      recency_score: 8,
      total_score: totalScore,
      summary_zh: `${venue ? `【${venue}】` : '【GitHub 开源项目】'}${desc}`,
      highlights_zh: [
        `开源仓库：${fullName}${stars !== null ? `（★ ${stars}）` : ''}`,
        venue ? `检测到顶会/顶刊标识：${venue}` : `技术标签：${topics.slice(0, 4).join(', ') || subtopics.join(' / ')}`,
      ],
      open_source_detail_zh: `实时来自 GitHub 开源仓库，最近更新于 ${publishedDate}。`,
      origin_tag: 'live_fetch',
    });
  }
  return results;
}

async function fetchFromHFLive(params: FetchMoreParams): Promise<Paper[]> {
  const kwLower = params.keyword.trim().toLowerCase();
  // Walk back a few days based on page number to fetch fresh HF papers
  const targetDate = new Date(Date.now() - (params.page - 1) * 3 * 86400_000)
    .toISOString()
    .slice(0, 10);
  const url =
    params.page === 1
      ? 'https://huggingface.co/api/daily_papers?limit=60'
      : `https://huggingface.co/api/daily_papers?date=${targetDate}&limit=60`;

  const resp = await fetch(url);
  if (!resp.ok) return [];
  const data = await resp.json();
  if (!Array.isArray(data)) return [];

  const avatarRegex =
    /(avatar|digital human|virtual human|talking head|talking face|3d human|4d human|smpl|flame|clothed human|portrait animation|head reconstruction|facial animation|garment|rigging|skinning|gaussian.*human|human.*gaussian)/i;

  const results: Paper[] = [];
  for (const item of data) {
    const p = item.paper || item;
    if (!p || !p.id) continue;
    const codeUrl = String(p.githubRepo || '').trim();
    if (!codeUrl) continue; // Strict open-source requirement

    const title = String(p.title || item.title || '').trim();
    const abstract = String(p.summary || item.summary || '').trim();
    const combined = `${title} ${abstract}`;

    if (!avatarRegex.test(combined)) continue;
    if (kwLower && !combined.toLowerCase().includes(kwLower)) continue;

    const { venue, tier } = detectVenue(combined);
    if (params.venueOnly && tier === 0) continue;

    const arxivId = String(p.id).replace(/v\d+$/, '');
    const upvotes = Number(p.upvotes || 0);
    const stars = typeof p.githubStars === 'number' ? p.githubStars : null;
    const subtopics = inferSubtopics(combined);
    const venueScore = tier === 1 ? 36 : tier === 2 ? 24 : 0;

    results.push({
      id: arxivId,
      title,
      authors: Array.isArray(p.authors)
        ? p.authors
            .map((a: { name?: string; user?: { fullname?: string } }) => a.name || a.user?.fullname || '')
            .filter(Boolean)
        : [],
      published_date: String(p.publishedAt || item.publishedAt || '').slice(0, 10),
      abstract,
      url: `https://arxiv.org/abs/${arxivId}`,
      pdf_url: `https://arxiv.org/pdf/${arxivId}.pdf`,
      sources: ['huggingface'],
      venue,
      venue_tier: tier,
      code_url: codeUrl,
      code_urls: [codeUrl],
      code_status: 'verified_repo',
      code_note: '来自 Hugging Face Daily Papers 开源关联仓库',
      github_stars: stars,
      project_url: String(p.projectPage || '').trim(),
      hf_url: `https://huggingface.co/papers/${arxivId}`,
      hf_upvotes: upvotes,
      thumbnail_url: String(item.thumbnail || '').trim(),
      subtopics,
      domain_score: 34,
      venue_score: venueScore,
      code_score: 16,
      popularity_score: Number(Math.min(14, Math.log1p(upvotes) * 2.5).toFixed(1)),
      recency_score: 10,
      total_score: Number((34 + venueScore + 16 + Math.min(14, Math.log1p(upvotes) * 2.5) + 10).toFixed(1)),
      summary_zh: `${venue ? `【${venue}】` : '【HF 开源热门】'}${abstract.slice(0, 260)}${abstract.length > 260 ? '...' : ''}`,
      highlights_zh: [
        `Hugging Face 社区热度：${upvotes} 赞`,
        `已关联开源代码仓库${stars !== null ? `（★ ${stars}）` : ''}`,
      ],
      open_source_detail_zh: 'Hugging Face Daily Papers 社区验证开源代码。',
      origin_tag: 'live_fetch',
    });
  }
  return results;
}

export async function fetchMorePapers(
  params: FetchMoreParams,
  localAvailable: boolean
): Promise<FetchMoreResult> {
  if (localAvailable) {
    try {
      return await fetchFromLocalEngine(params);
    } catch {
      // Fall back smoothly to static live APIs if local server dropped
    }
  }

  const excluded = new Set(params.excludeIds);
  const [ghSettled, hfSettled] = await Promise.allSettled([
    fetchFromGitHubLive(params),
    fetchFromHFLive(params),
  ]);

  const combined: Paper[] = [];
  const seen = new Set<string>(excluded);

  const addBatch = (list: Paper[]) => {
    for (const p of list) {
      const key = p.code_url ? p.code_url.toLowerCase() : p.id;
      if (seen.has(p.id) || seen.has(key)) continue;
      seen.add(p.id);
      seen.add(key);
      combined.push(p);
    }
  };

  if (hfSettled.status === 'fulfilled') addBatch(hfSettled.value);
  if (ghSettled.status === 'fulfilled') addBatch(ghSettled.value);

  combined.sort((a, b) => b.total_score - a.total_score);

  return {
    papers: combined.slice(0, params.limit),
    mode: 'static_live_apis',
    sourceSummary: '浏览器在线直连（Hugging Face 开源论文 + GitHub 开源学术仓库）',
    hasMore: combined.length > 0,
  };
}
