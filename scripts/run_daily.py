"""Convenience entry script: python scripts/run_daily.py [fetch|notify|run|serve|validate] ..."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
