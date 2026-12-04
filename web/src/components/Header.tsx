import { Calendar, Moon, RefreshCw, Sparkles, Sun } from 'lucide-react';
import type { ArchiveIndexEntry, DailyDataset, LocalEngineHealth } from '../types';

interface HeaderProps {
  dataset: DailyDataset | null;
  archives: ArchiveIndexEntry[];
  selectedDate: string;
  onSelectDate: (date: string) => void;
  theme: 'light' | 'dark';
  onToggleTheme: () => void;
  localEngine: LocalEngineHealth;
  refreshing: boolean;
  onLocalRefresh: () => void;
}

export function Header({
  dataset,
  archives,
  selectedDate,
  onSelectDate,
  theme,
  onToggleTheme,
  localEngine,
  refreshing,
  onLocalRefresh,
}: HeaderProps) {
  const stats = dataset?.stats;

  return (
    <header className="hero-header">
      <div className="container">
        <div className="hero-topbar">
          <div className="brand-wrap">
            <div className="brand-icon" aria-hidden="true">
              <Sparkles size={22} color="#fff" />
            </div>
            <div>
              <h1 className="brand-title">
                {dataset?.site.title || 'AvatarPulse · 3D 数字人每日开源顶会论文'}
              </h1>
              <div className="brand-sub">
                {dataset?.site.subtitle ||
                  '专注 3D Animatable Avatar / 虚拟数字人 · 顶会顶刊优先 · 严选可复现开源代码'}
              </div>
            </div>
          </div>

          <div className="header-controls">
            <span
              className="engine-pill"
              title={
                localEngine.available
                  ? '已连接本地 Python 深度引擎：支持实时 arXiv/HF 抓取与完整开源代码校验'
                  : '当前为纯静态页面模式（GitHub Pages）：仍支持展开候补池及浏览器直连 GitHub / HF 获取更多论文'
              }
            >
              <span className={`engine-dot ${localEngine.available ? 'local' : ''}`} />
              {localEngine.available ? '本地深度引擎已连接' : '纯静态云端模式'}
            </span>

            {archives.length > 0 && (
              <label style={{ display: 'inline-flex', alignItems: 'center', gap: 6 }}>
                <Calendar size={15} color="#cbd5e1" />
                <select
                  className="date-select"
                  value={selectedDate}
                  onChange={(e) => onSelectDate(e.target.value)}
                  aria-label="选择历史日期"
                >
                  {archives.map((a) => (
                    <option key={a.date} value={a.date}>
                      {a.date} ({a.pool_count} 篇)
                    </option>
                  ))}
                </select>
              </label>
            )}

            {localEngine.available && (
              <button
                type="button"
                className="icon-btn"
                onClick={onLocalRefresh}
                disabled={refreshing}
                title="调用本地 Python 引擎重新抓取今日最新论文"
              >
                <RefreshCw size={15} className={refreshing ? 'spin' : ''} />
                {refreshing ? '抓取中...' : '刷新今日'}
              </button>
            )}

            <button
              type="button"
              className="icon-btn"
              onClick={onToggleTheme}
              aria-label="切换深色/浅色主题"
              title="切换深色/浅色主题"
            >
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              {theme === 'dark' ? '浅色' : '深色'}
            </button>
          </div>
        </div>

        <div className="hero-stats-grid">
          <div className="stat-tile">
            <div className="stat-label">今日推送精选</div>
            <div className="stat-value">{dataset?.daily_picks.length ?? 0} 篇</div>
            <div className="stat-hint">每日 09:00 定时推送 Top {dataset?.config.daily_push_limit ?? 2}</div>
          </div>
          <div className="stat-tile">
            <div className="stat-label">今日开源候补池</div>
            <div className="stat-value">{dataset?.more_papers.length ?? 0} 篇</div>
            <div className="stat-hint">100% 校验含可用开源代码</div>
          </div>
          <div className="stat-tile">
            <div className="stat-label">顶会 / 顶刊命中</div>
            <div className="stat-value">{stats?.top_venue_count ?? 0} 篇</div>
            <div className="stat-hint">SIGGRAPH / TOG / CVPR / ICCV / ECCV</div>
          </div>
          <div className="stat-tile">
            <div className="stat-label">数据更新时间</div>
            <div className="stat-value" style={{ fontSize: 16 }}>
              {dataset?.date || '--'}
            </div>
            <div className="stat-hint">
              {stats ? `扫描 ${stats.merged_raw_count} 篇 · 回溯 ${stats.lookback_days_used} 天` : '加载中...'}
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}
