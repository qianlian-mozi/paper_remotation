from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Paper:
    id: str
    title: str
    authors: List[str]
    published_date: str
    abstract: str
    url: str
    pdf_url: str = ""
    updated_date: str = ""
    title_zh: str = ""
    sources: List[str] = field(default_factory=list)
    categories: List[str] = field(default_factory=list)
    comment: str = ""
    journal_ref: str = ""

    # Venue & publication metadata
    venue: str = ""
    venue_tier: int = 0  # 1=Tier-1 Top, 2=Tier-2 Top, 0=Preprint/Other

    # Open-source code metadata
    code_url: str = ""
    code_urls: List[str] = field(default_factory=list)
    code_status: str = "none"  # verified_repo | partial_repo | hf_repo | coming_soon | none
    code_note: str = ""
    github_stars: Optional[int] = None
    project_url: str = ""

    # Community & media metadata
    hf_url: str = ""
    hf_upvotes: int = 0
    thumbnail_url: str = ""

    # Domain matching & scoring
    subtopics: List[str] = field(default_factory=list)
    matched_keywords: List[str] = field(default_factory=list)
    domain_score: float = 0.0
    venue_score: float = 0.0
    code_score: float = 0.0
    popularity_score: float = 0.0
    recency_score: float = 0.0
    llm_score: Optional[float] = None
    total_score: float = 0.0

    # Summaries (LLM or rule-based fallback)
    summary_zh: str = ""
    highlights_zh: List[str] = field(default_factory=list)
    open_source_detail_zh: str = ""
    llm_reason: str = ""
    llm_enriched: bool = False

    def has_open_source_code(self) -> bool:
        return bool(self.code_url) and self.code_status in {
            "verified_repo",
            "partial_repo",
            "hf_repo",
        }

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Paper":
        known_fields = {f.name for f in cls.__dataclass_fields__.values()}  # type: ignore[attr-defined]
        filtered = {k: v for k, v in data.items() if k in known_fields}
        return cls(**filtered)
