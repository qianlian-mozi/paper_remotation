export interface Paper {
  id: string;
  title: string;
  title_zh?: string;
  authors: string[];
  published_date: string;
  updated_date?: string;
  abstract: string;
  url: string;
  pdf_url?: string;
  sources: string[];
  categories?: string[];
  comment?: string;
  journal_ref?: string;

  venue: string;
  venue_tier: number; // 1=Tier-1 Top, 2=Tier-2 Top, 0=Preprint

  code_url: string;
  code_urls?: string[];
  code_status: 'verified_repo' | 'partial_repo' | 'hf_repo' | 'coming_soon' | 'none' | string;
  code_note?: string;
  github_stars?: number | null;
  project_url?: string;

  hf_url?: string;
  hf_upvotes?: number;
  thumbnail_url?: string;

  subtopics: string[];
  matched_keywords?: string[];
  domain_score: number;
  venue_score: number;
  code_score: number;
  popularity_score: number;
  recency_score: number;
  llm_score?: number | null;
  total_score: number;

  summary_zh?: string;
  highlights_zh?: string[];
  open_source_detail_zh?: string;
  llm_reason?: string;
  llm_enriched?: boolean;

  // Frontend UI metadata
  origin_tag?: 'daily_pick' | 'pool' | 'live_fetch';
}

export interface DatasetStats {
  raw_arxiv_count: number;
  raw_hf_count: number;
  merged_raw_count: number;
  domain_matched_count: number;
  open_source_eligible_count: number;
  selected_pool_count: number;
  daily_picks_count: number;
  more_papers_count: number;
  top_venue_count: number;
  lookback_days_used: number;
  llm_enriched_count: number;
}

export interface DailyDataset {
  date: string;
  generated_at: string;
  timezone: string;
  site: {
    title: string;
    subtitle: string;
    domain_label: string;
    site_url?: string;
  };
  config: {
    daily_push_limit: number;
    require_open_source: boolean;
    llm_enabled: boolean;
  };
  stats: DatasetStats;
  daily_picks: Paper[];
  more_papers: Paper[];
}

export interface ArchiveIndexEntry {
  date: string;
  generated_at: string;
  picks_count: number;
  pool_count: number;
  top_venues: string[];
  top_titles: string[];
  file: string;
}

export interface LocalEngineHealth {
  available: boolean;
  llm_enabled: boolean;
  require_open_source: boolean;
}

export interface FetchMoreParams {
  keyword: string;
  venueOnly: boolean;
  lookbackDays: number;
  limit: number;
  page: number;
  excludeIds: string[];
  useLlm: boolean;
}

export interface FetchMoreResult {
  papers: Paper[];
  mode: 'local_python_engine' | 'static_live_apis';
  sourceSummary: string;
  hasMore: boolean;
}
