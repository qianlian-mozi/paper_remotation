import { Filter, Search, SlidersHorizontal } from 'lucide-react';

export type SortKey = 'score' | 'date' | 'stars' | 'venue';

interface FilterBarProps {
  query: string;
  onQueryChange: (val: string) => void;
  selectedSubtopic: string;
  onSelectSubtopic: (val: string) => void;
  subtopicOptions: string[];
  venueOnly: boolean;
  onVenueOnlyChange: (val: boolean) => void;
  sortBy: SortKey;
  onSortByChange: (val: SortKey) => void;
  totalShowing: number;
}

export function FilterBar({
  query,
  onQueryChange,
  selectedSubtopic,
  onSelectSubtopic,
  subtopicOptions,
  venueOnly,
  onVenueOnlyChange,
  sortBy,
  onSortByChange,
  totalShowing,
}: FilterBarProps) {
  return (
    <div className="filter-bar">
      <div className="filter-top-row">
        <div style={{ position: 'relative', flex: '1 1 240px' }}>
          <Search
            size={15}
            style={{
              position: 'absolute',
              left: 11,
              top: '50%',
              transform: 'translateY(-50%)',
              color: 'var(--text-muted)',
              pointerEvents: 'none',
            }}
          />
          <input
            type="text"
            className="text-input"
            style={{ width: '100%', paddingLeft: 34 }}
            value={query}
            onChange={(e) => onQueryChange(e.target.value)}
            placeholder="在已加载论文中筛选标题、作者、会议或关键词..."
          />
        </div>

        <label className="toggle-label">
          <input
            type="checkbox"
            checked={venueOnly}
            onChange={(e) => onVenueOnlyChange(e.target.checked)}
          />
          <Filter size={13} />
          仅看顶会/顶刊
        </label>

        <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
          <SlidersHorizontal size={14} color="var(--text-muted)" />
          <select
            className="select-input"
            value={sortBy}
            onChange={(e) => onSortByChange(e.target.value as SortKey)}
            aria-label="排序方式"
          >
            <option value="score">按综合推荐分</option>
            <option value="venue">按顶会/顶刊优先</option>
            <option value="date">按最新发布日期</option>
            <option value="stars">按 GitHub Stars</option>
          </select>
        </label>

        <span style={{ fontSize: 12.5, color: 'var(--text-muted)', marginLeft: 'auto' }}>
          共 {totalShowing} 篇
        </span>
      </div>

      {subtopicOptions.length > 0 && (
        <div className="preset-chips" style={{ marginBottom: 0 }}>
          <button
            type="button"
            className={`chip ${selectedSubtopic === 'ALL' ? 'active' : ''}`}
            onClick={() => onSelectSubtopic('ALL')}
          >
            全部方向
          </button>
          {subtopicOptions.map((tag) => (
            <button
              key={tag}
              type="button"
              className={`chip ${selectedSubtopic === tag ? 'active' : ''}`}
              onClick={() => onSelectSubtopic(tag)}
            >
              {tag}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
