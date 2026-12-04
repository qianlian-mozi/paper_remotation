import { useCallback, useEffect, useMemo, useState } from 'react';
import { Flame, Layers, Sparkles } from 'lucide-react';
import { DailyPickCard } from './components/DailyPickCard';
import { ExploreMoreCard } from './components/ExploreMoreCard';
import { FilterBar, type SortKey } from './components/FilterBar';
import { Header } from './components/Header';
import { PaperDetailModal } from './components/PaperDetailModal';
import { fetchArchiveByDate, fetchArchiveIndex, fetchLatestDataset } from './services/dataLoader';
import { checkLocalEngine, fetchMorePapers, triggerLocalDailyRefresh } from './services/liveFetcher';
import type { ArchiveIndexEntry, DailyDataset, LocalEngineHealth, Paper } from './types';

function getInitialTheme(): 'light' | 'dark' {
  const saved = window.localStorage.getItem('avatarpulse-theme');
  if (saved === 'dark' || saved === 'light') return saved;
  return window.matchMedia?.('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
}

export function App() {
  const [theme, setTheme] = useState<'light' | 'dark'>(getInitialTheme);
  const [dataset, setDataset] = useState<DailyDataset | null>(null);
  const [archives, setArchives] = useState<ArchiveIndexEntry[]>([]);
  const [selectedDate, setSelectedDate] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(true);
  const [loadError, setLoadError] = useState<string>('');

  const [localEngine, setLocalEngine] = useState<LocalEngineHealth>({
    available: false,
    llm_enabled: false,
    require_open_source: true,
  });
  const [refreshing, setRefreshing] = useState<boolean>(false);

  // Pool expansion & on-demand live exploration state
  const [expandedPoolCount, setExpandedPoolCount] = useState<number>(6);
  const [livePapers, setLivePapers] = useState<Paper[]>([]);
  const [livePage, setLivePage] = useState<number>(1);
  const [liveLoading, setLiveLoading] = useState<boolean>(false);
  const [liveError, setLiveError] = useState<string>('');
  const [lastSourceSummary, setLastSourceSummary] = useState<string>('');

  // Filtering state for pool + live-fetched papers
  const [searchQuery, setSearchQuery] = useState<string>('');
  const [selectedSubtopic, setSelectedSubtopic] = useState<string>('ALL');
  const [filterVenueOnly, setFilterVenueOnly] = useState<boolean>(false);
  const [sortBy, setSortBy] = useState<SortKey>('score');

  const [activePaper, setActivePaper] = useState<Paper | null>(null);

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    window.localStorage.setItem('avatarpulse-theme', theme);
  }, [theme]);

  useEffect(() => {
    let active = true;
    (async () => {
      try {
        setLoading(true);
        const [latest, idxList, engineHealth] = await Promise.all([
          fetchLatestDataset(),
          fetchArchiveIndex(),
          checkLocalEngine(),
        ]);
        if (!active) return;
        setDataset(latest);
        setSelectedDate(latest.date);
        setArchives(idxList);
        setLocalEngine(engineHealth);
        setExpandedPoolCount(Math.min(6, latest.more_papers.length));
        setLoadError('');
      } catch (err) {
        if (!active) return;
        setLoadError(err instanceof Error ? err.message : '加载论文数据失败');
      } finally {
        if (active) setLoading(false);
      }
    })();
    return () => {
      active = false;
    };
  }, []);

  const handleSelectDate = useCallback(async (dateStr: string) => {
    setSelectedDate(dateStr);
    try {
      setLoading(true);
      const loaded = await fetchArchiveByDate(dateStr);
      setDataset(loaded);
      setExpandedPoolCount(Math.min(6, loaded.more_papers.length));
      setLoadError('');
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : '切换历史日期失败');
    } finally {
      setLoading(false);
    }
  }, []);

  const handleLocalRefresh = useCallback(async () => {
    setRefreshing(true);
    try {
      const updated = await triggerLocalDailyRefresh();
      setDataset(updated);
      setSelectedDate(updated.date);
      setExpandedPoolCount(Math.min(6, updated.more_papers.length));
      const idxList = await fetchArchiveIndex();
      setArchives(idxList);
    } catch (err) {
      setLoadError(err instanceof Error ? err.message : '本地刷新失败');
    } finally {
      setRefreshing(false);
    }
  }, []);

  const handleExpandPool = useCallback(
    (batchSize: number) => {
      if (!dataset) return;
      setExpandedPoolCount((prev) => Math.min(dataset.more_papers.length, prev + batchSize));
    },
    [dataset]
  );

  const handleLiveFetch = useCallback(
    async (options: {
      keyword: string;
      venueOnly: boolean;
      lookbackDays: number;
      useLlm: boolean;
      resetPage: boolean;
    }) => {
      setLiveLoading(true);
      setLiveError('');
      const targetPage = options.resetPage ? 1 : livePage + 1;
      const existingIds = [
        ...(dataset?.daily_picks || []).map((p) => p.id),
        ...(dataset?.more_papers || []).map((p) => p.id),
        ...(options.resetPage ? [] : livePapers.map((p) => p.id)),
      ];

      try {
        const res = await fetchMorePapers(
          {
            keyword: options.keyword,
            venueOnly: options.venueOnly,
            lookbackDays: options.lookbackDays,
            limit: 8,
            page: targetPage,
            excludeIds: existingIds,
            useLlm: options.useLlm,
          },
          localEngine.available
        );

        setLivePage(targetPage);
        setLastSourceSummary(`${res.sourceSummary}（新增 ${res.papers.length} 篇）`);
        if (options.resetPage) {
          setLivePapers(res.papers);
        } else {
          setLivePapers((prev) => {
            const seen = new Set(prev.map((p) => p.id));
            const appended = res.papers.filter((p) => !seen.has(p.id));
            return [...prev, ...appended];
          });
        }
        if (res.papers.length === 0) {
          setLiveError('当前筛选条件下暂未抓到更多未重复的开源论文，可尝试更换关键词或取消“仅看顶会/顶刊”。');
        }
      } catch (err) {
        setLiveError(err instanceof Error ? err.message : '实时获取论文失败，请稍后重试。');
      } finally {
        setLiveLoading(false);
      }
    },
    [dataset, livePage, livePapers, localEngine.available]
  );

  // Merge expanded pool + live explored papers for the browsing section below
  const explorePapers = useMemo(() => {
    const poolSlice = (dataset?.more_papers || [])
      .slice(0, expandedPoolCount)
      .map((p) => ({ ...p, origin_tag: 'pool' as const }));
    const seen = new Set<string>(poolSlice.map((p) => p.id));
    const uniqueLive = livePapers.filter((p) => !seen.has(p.id));
    return [...uniqueLive, ...poolSlice];
  }, [dataset, expandedPoolCount, livePapers]);

  const subtopicOptions = useMemo(() => {
    const set = new Set<string>();
    for (const p of explorePapers) {
      for (const t of p.subtopics || []) set.add(t);
    }
    return Array.from(set);
  }, [explorePapers]);

  const filteredExplorePapers = useMemo(() => {
    const q = searchQuery.trim().toLowerCase();
    const list = explorePapers.filter((p) => {
      if (filterVenueOnly && p.venue_tier === 0) return false;
      if (selectedSubtopic !== 'ALL' && !(p.subtopics || []).includes(selectedSubtopic)) {
        return false;
      }
      if (q) {
        const hay = `${p.title} ${p.title_zh || ''} ${p.abstract} ${p.summary_zh || ''} ${p.venue} ${p.authors.join(' ')} ${(p.matched_keywords || []).join(' ')}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const sorted = [...list];
    sorted.sort((a, b) => {
      if (sortBy === 'date') {
        return (b.published_date || '').localeCompare(a.published_date || '');
      }
      if (sortBy === 'stars') {
        return (b.github_stars ?? -1) - (a.github_stars ?? -1);
      }
      if (sortBy === 'venue') {
        const tierRank = (t: number) => (t === 1 ? 2 : t === 2 ? 1 : 0);
        const diff = tierRank(b.venue_tier) - tierRank(a.venue_tier);
        if (diff !== 0) return diff;
      }
      return b.total_score - a.total_score;
    });
    return sorted;
  }, [explorePapers, filterVenueOnly, searchQuery, selectedSubtopic, sortBy]);

  const totalPoolCount = dataset?.more_papers.length ?? 0;
  const remainingPoolCount = Math.max(0, totalPoolCount - expandedPoolCount);

  return (
    <div className="app-shell">
      <Header
        dataset={dataset}
        archives={archives}
        selectedDate={selectedDate}
        onSelectDate={(d) => void handleSelectDate(d)}
        theme={theme}
        onToggleTheme={() => setTheme((prev) => (prev === 'dark' ? 'light' : 'dark'))}
        localEngine={localEngine}
        refreshing={refreshing}
        onLocalRefresh={() => void handleLocalRefresh()}
      />

      <main className="main-content">
        <div className="container">
          {loading && !dataset && (
            <div className="empty-state">正在加载 3D Animatable Avatar 每日开源论文数据...</div>
          )}

          {loadError && (
            <div className="empty-state" style={{ borderColor: '#ef4444', color: '#ef4444' }}>
              {loadError}
            </div>
          )}

          {dataset && (
            <>
              {/* Section 1: Daily Top 2 Picks */}
              <section aria-label="今日推送精选">
                <div className="section-header">
                  <div>
                    <h2 className="section-title">
                      <Flame size={21} color="#f59e0b" />
                      今日精选 Top {dataset.daily_picks.length}（每日 09:00 同步推送）
                    </h2>
                    <p className="section-desc">
                      聚焦 3D Animatable Avatar · 优先 SIGGRAPH / TOG / CVPR / ICCV / ECCV / NeurIPS 等顶会顶刊 · 100% 校验具备开源代码
                    </p>
                  </div>
                </div>

                {dataset.daily_picks.length > 0 ? (
                  <div className="picks-grid">
                    {dataset.daily_picks.map((paper, idx) => (
                      <DailyPickCard
                        key={paper.id}
                        paper={{ ...paper, origin_tag: 'daily_pick' }}
                        rankIndex={idx}
                        featured
                        onOpenDetail={setActivePaper}
                      />
                    ))}
                  </div>
                ) : (
                  <div className="empty-state" style={{ marginBottom: 24 }}>
                    当日暂未匹配到新的开源论文，可点击下方探索卡片主动拉取更多历史论文。
                  </div>
                )}
              </section>

              {/* Section 2: Interactive "Explore More Papers" Card */}
              <ExploreMoreCard
                localEngine={localEngine}
                remainingPoolCount={remainingPoolCount}
                expandedPoolCount={expandedPoolCount}
                totalPoolCount={totalPoolCount}
                onExpandPool={handleExpandPool}
                onLiveFetch={handleLiveFetch}
                liveLoading={liveLoading}
                liveCount={livePapers.length}
                lastSourceSummary={lastSourceSummary}
                liveError={liveError}
              />

              {/* Section 3: Curated Pool + Live Fetched Papers */}
              <section aria-label="更多开源数字人论文">
                <div className="section-header">
                  <div>
                    <h2 className="section-title">
                      {livePapers.length > 0 ? (
                        <Sparkles size={20} color="#0ea5e9" />
                      ) : (
                        <Layers size={20} color="var(--accent)" />
                      )}
                      更多开源 3D 数字人论文（候补精选池 & 实时探索）
                    </h2>
                    <p className="section-desc">
                      支持按子方向、顶会/顶刊、关键词、Stars 与发布时间灵活筛选；点击任意论文标题可展开双语精读详情。
                    </p>
                  </div>
                </div>

                <FilterBar
                  query={searchQuery}
                  onQueryChange={setSearchQuery}
                  selectedSubtopic={selectedSubtopic}
                  onSelectSubtopic={setSelectedSubtopic}
                  subtopicOptions={subtopicOptions}
                  venueOnly={filterVenueOnly}
                  onVenueOnlyChange={setFilterVenueOnly}
                  sortBy={sortBy}
                  onSortByChange={setSortBy}
                  totalShowing={filteredExplorePapers.length}
                />

                {filteredExplorePapers.length > 0 ? (
                  <div className="pool-grid">
                    {filteredExplorePapers.map((paper) => (
                      <DailyPickCard
                        key={`${paper.origin_tag}-${paper.id}`}
                        paper={paper}
                        onOpenDetail={setActivePaper}
                      />
                    ))}
                  </div>
                ) : (
                  <div className="empty-state">
                    当前过滤条件下暂无匹配论文，可清空搜索词或点击上方探索卡片实时抓取更多论文。
                  </div>
                )}
              </section>
            </>
          )}
        </div>
      </main>

      <footer className="footer">
        <div className="container">
          AvatarPulse · 3D Animatable Avatar 每日开源顶会论文工作流 · 支持本地预览与 GitHub Pages 静态托管
        </div>
      </footer>

      <PaperDetailModal paper={activePaper} onClose={() => setActivePaper(null)} />
    </div>
  );
}
export default App;
