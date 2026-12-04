import { useState } from 'react';
import {
  BookOpen,
  Check,
  Code2,
  Copy,
  ExternalLink,
  FileText,
  Globe,
  Sparkles,
  Star,
  ThumbsUp,
  Trophy,
} from 'lucide-react';
import type { Paper } from '../types';

interface DailyPickCardProps {
  paper: Paper;
  rankIndex?: number;
  featured?: boolean;
  onOpenDetail: (paper: Paper) => void;
}

export function generateBibtex(paper: Paper): string {
  const firstAuthor = (paper.authors[0] || 'author').split(/\s+/).pop()?.toLowerCase() || 'paper';
  const year = (paper.published_date || '2026').slice(0, 4);
  const safeId = paper.id.replace(/[^a-zA-Z0-9]/g, '');
  const key = `${firstAuthor}${year}_${safeId}`;
  const venueLine = paper.venue
    ? `  booktitle = {${paper.venue}},`
    : `  journal   = {arXiv preprint arXiv:${paper.id}},`;
  return `@article{${key},
  title     = {${paper.title}},
  author    = {${paper.authors.join(' and ')}},
${venueLine}
  year      = {${year}},
  url       = {${paper.url}}
}`;
}

export function DailyPickCard({
  paper,
  rankIndex,
  featured = false,
  onOpenDetail,
}: DailyPickCardProps) {
  const [copied, setCopied] = useState(false);

  const handleCopyBibtex = async () => {
    try {
      await navigator.clipboard.writeText(generateBibtex(paper));
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1800);
    } catch {
      // Clipboard blocked in non-HTTPS contexts
    }
  };

  const authorPreview =
    paper.authors.length > 4
      ? `${paper.authors.slice(0, 4).join(', ')} et al.`
      : paper.authors.join(', ') || 'Unknown Authors';

  const isPartialCode = paper.code_status === 'partial_repo';

  return (
    <article className={`paper-card ${featured ? 'featured' : ''}`}>
      <div className="badge-row">
        {featured && rankIndex !== undefined && (
          <span className="badge badge-rank">今日精选 #{rankIndex + 1}</span>
        )}
        {paper.origin_tag === 'live_fetch' && (
          <span className="badge badge-live">
            <Sparkles size={12} /> 实时探索
          </span>
        )}
        {paper.venue && (
          <span className={`badge ${paper.venue_tier === 1 ? 'badge-tier1' : 'badge-tier2'}`}>
            <Trophy size={12} />
            {paper.venue}
          </span>
        )}
        {paper.code_url && (
          <span className={`badge ${isPartialCode ? 'badge-partial' : 'badge-code'}`}>
            <Code2 size={12} />
            {isPartialCode ? '部分开源' : '开源代码'}
            {paper.github_stars !== null && paper.github_stars !== undefined && (
              <>
                {' · '}
                <Star size={11} /> {paper.github_stars}
              </>
            )}
          </span>
        )}
        {paper.llm_enriched && (
          <span className="badge badge-subtle">
            <Sparkles size={11} /> LLM 精读
          </span>
        )}
        <span className="score-pill" title="综合评分（顶会 + 开源 + 3D数字人相关度 + 热度 + 时效）">
          {paper.total_score.toFixed(1)} 分
        </span>
      </div>

      <div className="paper-head-row">
        <div style={{ flex: 1, minWidth: 0 }}>
          <h3 className="paper-title-zh" onClick={() => onOpenDetail(paper)}>
            {paper.title_zh || paper.title}
          </h3>
          {paper.title_zh && <p className="paper-title-en">{paper.title}</p>}
        </div>
        {paper.thumbnail_url && (
          <img
            src={paper.thumbnail_url}
            alt=""
            className="paper-thumb"
            loading="lazy"
            onError={(e) => {
              (e.currentTarget as HTMLImageElement).style.display = 'none';
            }}
          />
        )}
      </div>

      <div className="paper-meta">
        <span>{authorPreview}</span>
        <span>·</span>
        <span>{paper.published_date || '近期'}</span>
        {paper.hf_upvotes && paper.hf_upvotes > 0 ? (
          <>
            <span>·</span>
            <span style={{ display: 'inline-flex', alignItems: 'center', gap: 4 }}>
              <ThumbsUp size={12} /> HF {paper.hf_upvotes}
            </span>
          </>
        ) : null}
      </div>

      {paper.subtopics && paper.subtopics.length > 0 && (
        <div className="badge-row">
          {paper.subtopics.slice(0, 3).map((tag) => (
            <span key={tag} className="badge badge-subtle">
              {tag}
            </span>
          ))}
        </div>
      )}

      <p className="paper-summary">{paper.summary_zh || paper.abstract}</p>

      {featured && paper.highlights_zh && paper.highlights_zh.length > 0 && (
        <ul className="paper-highlights">
          {paper.highlights_zh.slice(0, 3).map((item, idx) => (
            <li key={idx}>{item}</li>
          ))}
        </ul>
      )}

      {featured && paper.llm_reason && (
        <div className="llm-reason-box">
          <strong>推荐理由：</strong>
          {paper.llm_reason}
        </div>
      )}

      <div className="card-actions">
        {paper.code_url && (
          <a
            href={paper.code_url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-code"
          >
            <Code2 size={14} />
            开源代码
            <ExternalLink size={12} />
          </a>
        )}
        <a
          href={paper.url}
          target="_blank"
          rel="noopener noreferrer"
          className="btn btn-secondary"
        >
          <FileText size={14} />
          原文
        </a>
        {paper.project_url && (
          <a
            href={paper.project_url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-secondary"
          >
            <Globe size={14} />
            主页
          </a>
        )}
        <button type="button" className="btn btn-secondary" onClick={() => onOpenDetail(paper)}>
          <BookOpen size={14} />
          精读详情
        </button>
        <button
          type="button"
          className="btn btn-secondary"
          onClick={handleCopyBibtex}
          title="复制 BibTeX 引用"
        >
          {copied ? <Check size={14} /> : <Copy size={14} />}
          {copied ? '已复制' : 'BibTeX'}
        </button>
      </div>
    </article>
  );
}
