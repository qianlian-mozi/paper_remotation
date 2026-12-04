import { useState } from 'react';
import { Compass, Layers, Loader2, Search, Sparkles } from 'lucide-react';
import type { LocalEngineHealth } from '../types';

const PRESET_TOPICS: Array<{ label: string; keyword: string; venueOnly?: boolean }> = [
  { label: '全身可驱动 Avatar', keyword: 'animatable human avatar' },
  { label: '3DGS 数字人', keyword: 'gaussian avatar' },
  { label: 'Talking Head / 头部驱动', keyword: 'head avatar talking' },
  { label: '重光照数字人', keyword: 'relightable avatar' },
  { label: 'SMPL-X / 绑定与服装', keyword: 'SMPL-X garment avatar' },
  { label: '顶会开源精选', keyword: '3D avatar', venueOnly: true },
];

interface ExploreMoreCardProps {
  localEngine: LocalEngineHealth;
  remainingPoolCount: number;
  expandedPoolCount: number;
  totalPoolCount: number;
  onExpandPool: (batchSize: number) => void;
  onLiveFetch: (options: {
    keyword: string;
    venueOnly: boolean;
    lookbackDays: number;
    useLlm: boolean;
    resetPage: boolean;
  }) => Promise<void>;
  liveLoading: boolean;
  liveCount: number;
  lastSourceSummary: string;
  liveError: string;
}

export function ExploreMoreCard({
  localEngine,
  remainingPoolCount,
  expandedPoolCount,
  totalPoolCount,
  onExpandPool,
  onLiveFetch,
  liveLoading,
  liveCount,
  lastSourceSummary,
  liveError,
}: ExploreMoreCardProps) {
  const [keyword, setKeyword] = useState('animatable avatar');
  const [venueOnly, setVenueOnly] = useState(false);
  const [lookbackDays, setLookbackDays] = useState(180);
  const [useLlm, setUseLlm] = useState(false);
  const [activePreset, setActivePreset] = useState<string>('全身可驱动 Avatar');
  const [hasFetchedOnce, setHasFetchedOnce] = useState(false);

  const handlePresetClick = (preset: (typeof PRESET_TOPICS)[number]) => {
    setActivePreset(preset.label);
    setKeyword(preset.keyword);
    if (preset.venueOnly !== undefined) {
      setVenueOnly(preset.venueOnly);
    }
  };

  const triggerFetch = async (resetPage: boolean) => {
    setHasFetchedOnce(true);
    await onLiveFetch({
      keyword,
      venueOnly,
      lookbackDays,
      useLlm: localEngine.available && localEngine.llm_enabled && useLlm,
      resetPage,
    });
  };

  return (
    <section className="explore-card" aria-label="闲暇探索与主动获取更多论文">
      <div className="explore-top">
        <div className="explore-title-wrap">
          <h2>
            <Compass size={20} color="var(--accent)" />
            闲暇探索 · 主动获取更多 3D 数字人开源论文
          </h2>
          <p>
            每日推送严控 2 篇不打扰；有空想多看时，可直接展开今日候补池，或输入细分方向实时拉取更多开源论文。
          </p>
        </div>

        <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap' }}>
          {remainingPoolCount > 0 && (
            <button
              type="button"
              className="btn btn-secondary"
              onClick={() => onExpandPool(6)}
            >
              <Layers size={15} />
              展开候补精选池（剩余 {remainingPoolCount} 篇）
            </button>
          )}
          {remainingPoolCount > 6 && (
            <button
              type="button"
              className="btn btn-secondary"
              onClick={() => onExpandPool(remainingPoolCount)}
            >
              全部展开（{totalPoolCount} 篇）
            </button>
          )}
        </div>
      </div>

      <div className="preset-chips">
        {PRESET_TOPICS.map((preset) => (
          <button
            key={preset.label}
            type="button"
            className={`chip ${activePreset === preset.label ? 'active' : ''}`}
            onClick={() => handlePresetClick(preset)}
          >
            {preset.label}
          </button>
        ))}
      </div>

      <div className="explore-form-row">
        <input
          type="text"
          className="text-input"
          value={keyword}
          onChange={(e) => {
            setKeyword(e.target.value);
            setActivePreset('');
          }}
          onKeyDown={(e) => {
            if (e.key === 'Enter' && !liveLoading) {
              void triggerFetch(true);
            }
          }}
          placeholder="输入自定义研究词，例如：4D gaussian avatar / audio-driven / garment..."
        />

        <select
          className="select-input"
          value={lookbackDays}
          onChange={(e) => setLookbackDays(Number(e.target.value))}
          aria-label="时间范围"
        >
          <option value={30}>近 30 天</option>
          <option value={90}>近 3 个月</option>
          <option value={180}>近 6 个月</option>
          <option value={365}>近 1 年</option>
        </select>

        <label className="toggle-label">
          <input
            type="checkbox"
            checked={venueOnly}
            onChange={(e) => setVenueOnly(e.target.checked)}
          />
          仅看顶会/顶刊
        </label>

        {localEngine.available && localEngine.llm_enabled && (
          <label className="toggle-label" title="调用已配置的 LLM 为新抓论文生成中文精读">
            <input
              type="checkbox"
              checked={useLlm}
              onChange={(e) => setUseLlm(e.target.checked)}
            />
            LLM 中文精读
          </label>
        )}

        <button
          type="button"
          className="btn btn-primary"
          disabled={liveLoading}
          onClick={() => void triggerFetch(true)}
        >
          {liveLoading ? <Loader2 size={15} className="spin" /> : <Search size={15} />}
          {liveLoading ? '正在抓取...' : '实时获取更多论文'}
        </button>

        {hasFetchedOnce && (
          <button
            type="button"
            className="btn btn-secondary"
            disabled={liveLoading}
            onClick={() => void triggerFetch(false)}
          >
            <Sparkles size={15} />
            再抓下一批
          </button>
        )}
      </div>

      <div className="explore-status">
        <span>
          当前通道：
          {localEngine.available
            ? '本地 Python 引擎（arXiv + HF + 项目主页开源校验）'
            : '静态页在线直连（Hugging Face 开源论文 + GitHub 学术开源仓库）'}
          {lastSourceSummary ? ` · 最近一次：${lastSourceSummary}` : ''}
        </span>
        <span>
          已展示候补 {expandedPoolCount}/{totalPoolCount} 篇 · 实时探索已加载 {liveCount} 篇
        </span>
      </div>

      {liveError && (
        <div
          style={{
            marginTop: 10,
            padding: '8px 12px',
            borderRadius: 8,
            background: 'rgba(239, 68, 68, 0.12)',
            color: '#ef4444',
            fontSize: 13,
          }}
        >
          {liveError}
        </div>
      )}
    </section>
  );
}
