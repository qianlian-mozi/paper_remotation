import { useEffect, useState } from 'react';
import {
  Check,
  Code2,
  Copy,
  ExternalLink,
  FileText,
  Globe,
  Star,
  Trophy,
  X,
} from 'lucide-react';
import type { Paper } from '../types';
import { generateBibtex } from './DailyPickCard';

interface PaperDetailModalProps {
  paper: Paper | null;
  onClose: () => void;
}

export function PaperDetailModal({ paper, onClose }: PaperDetailModalProps) {
  const [copied, setCopied] = useState(false);

  useEffect(() => {
    if (!paper) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [paper, onClose]);

  if (!paper) return null;

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(generateBibtex(paper));
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1800);
    } catch {
      // Ignore clipboard failures
    }
  };

  return (
    <div
      className="modal-backdrop"
      role="dialog"
      aria-modal="true"
      aria-label="论文精读详情"
      onClick={(e) => {
        if (e.target === e.currentTarget) onClose();
      }}
    >
      <div className="modal-panel">
        <div className="modal-header">
          <div style={{ flex: 1 }}>
            <div className="badge-row" style={{ marginBottom: 10 }}>
              {paper.venue && (
                <span className={`badge ${paper.venue_tier === 1 ? 'badge-tier1' : 'badge-tier2'}`}>
                  <Trophy size={12} /> {paper.venue}
                </span>
              )}
              {paper.code_url && (
                <span
                  className={`badge ${
                    paper.code_status === 'partial_repo' ? 'badge-partial' : 'badge-code'
                  }`}
                >
                  <Code2 size={12} />
                  {paper.code_status === 'partial_repo' ? '部分开源代码' : '已验证开源代码'}
                  {paper.github_stars !== null && paper.github_stars !== undefined && (
                    <>
                      {' · '}
                      <Star size={11} /> {paper.github_stars}
                    </>
                  )}
                </span>
              )}
              <span className="badge badge-subtle">ID: {paper.id}</span>
              <span className="badge badge-subtle">发布: {paper.published_date}</span>
            </div>

            <h2 style={{ margin: 0, fontSize: 21, lineHeight: 1.38 }}>
              {paper.title_zh || paper.title}
            </h2>
            {paper.title_zh && (
              <div style={{ marginTop: 6, fontSize: 14, color: 'var(--text-muted)' }}>
                {paper.title}
              </div>
            )}
          </div>

          <button
            type="button"
            className="btn btn-secondary"
            onClick={onClose}
            aria-label="关闭弹窗"
            style={{ padding: 8 }}
          >
            <X size={18} />
          </button>
        </div>

        <div style={{ fontSize: 13.5, color: 'var(--text-muted)', marginBottom: 14 }}>
          <strong>作者：</strong>
          {paper.authors.join(', ') || 'Unknown'}
        </div>

        {paper.comment && (
          <div style={{ fontSize: 13, color: 'var(--text-secondary)', marginBottom: 12 }}>
            <strong>arXiv 备注：</strong>
            {paper.comment}
          </div>
        )}

        <div className="score-breakdown">
          <div className="score-box">
            <div className="score-box-label">综合推荐分</div>
            <div className="score-box-val" style={{ color: 'var(--accent)' }}>
              {paper.total_score.toFixed(1)}
            </div>
          </div>
          <div className="score-box">
            <div className="score-box-label">3D 数字人相关</div>
            <div className="score-box-val">{paper.domain_score.toFixed(1)}</div>
          </div>
          <div className="score-box">
            <div className="score-box-label">顶会/顶刊加权</div>
            <div className="score-box-val">{paper.venue_score.toFixed(1)}</div>
          </div>
          <div className="score-box">
            <div className="score-box-label">开源代码校验</div>
            <div className="score-box-val">{paper.code_score.toFixed(1)}</div>
          </div>
          <div className="score-box">
            <div className="score-box-label">
              {paper.llm_score !== null && paper.llm_score !== undefined ? 'LLM 评分' : '热度/时效'}
            </div>
            <div className="score-box-val">
              {paper.llm_score !== null && paper.llm_score !== undefined
                ? `${paper.llm_score.toFixed(1)}/10`
                : (paper.popularity_score + paper.recency_score).toFixed(1)}
            </div>
          </div>
        </div>

        {paper.summary_zh && (
          <div style={{ marginBottom: 14 }}>
            <h4 style={{ margin: '0 0 6px', fontSize: 14.5 }}>中文核心摘要</h4>
            <div className="abstract-box">{paper.summary_zh}</div>
          </div>
        )}

        {paper.highlights_zh && paper.highlights_zh.length > 0 && (
          <div style={{ marginBottom: 14 }}>
            <h4 style={{ margin: '0 0 6px', fontSize: 14.5 }}>核心亮点</h4>
            <ul className="paper-highlights" style={{ fontSize: 13.8 }}>
              {paper.highlights_zh.map((h, i) => (
                <li key={i}>{h}</li>
              ))}
            </ul>
          </div>
        )}

        {paper.open_source_detail_zh && (
          <div className="llm-reason-box" style={{ marginBottom: 14 }}>
            <strong>开源情况：</strong>
            {paper.open_source_detail_zh}
          </div>
        )}

        <div style={{ marginBottom: 18 }}>
          <h4 style={{ margin: '0 0 6px', fontSize: 14.5 }}>英文原文摘要（Abstract）</h4>
          <div className="abstract-box">{paper.abstract}</div>
        </div>

        <div className="card-actions">
          {paper.code_url && (
            <a
              href={paper.code_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-code"
            >
              <Code2 size={14} /> 打开开源仓库 <ExternalLink size={12} />
            </a>
          )}
          <a
            href={paper.url}
            target="_blank"
            rel="noopener noreferrer"
            className="btn btn-primary"
          >
            <FileText size={14} /> 查看论文原文
          </a>
          {paper.pdf_url && (
            <a
              href={paper.pdf_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-secondary"
            >
              下载 PDF
            </a>
          )}
          {paper.project_url && (
            <a
              href={paper.project_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-secondary"
            >
              <Globe size={14} /> 项目主页
            </a>
          )}
          {paper.hf_url && (
            <a
              href={paper.hf_url}
              target="_blank"
              rel="noopener noreferrer"
              className="btn btn-secondary"
            >
              HF Papers
            </a>
          )}
          <button type="button" className="btn btn-secondary" onClick={handleCopy}>
            {copied ? <Check size={14} /> : <Copy size={14} />}
            {copied ? '已复制 BibTeX' : '复制 BibTeX'}
          </button>
        </div>
      </div>
    </div>
  );
}
