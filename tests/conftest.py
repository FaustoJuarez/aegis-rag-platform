from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATHS = [
    ROOT / "apps/api-gateway/src",
    ROOT / "apps/evaluation-service/src",
    ROOT / "apps/ingestion-worker/src",
    ROOT / "apps/retrieval-service/src",
    ROOT / "packages/core/src",
    ROOT / "packages/embeddings/src",
    ROOT / "packages/evaluation/src",
    ROOT / "packages/infrastructure/src",
    ROOT / "packages/ingestion/src",
    ROOT / "packages/observability/src",
    ROOT / "packages/reranking/src",
    ROOT / "packages/retrieval/src",
    ROOT / "packages/schemas/src",
]

for source_path in SOURCE_PATHS:
    source_path_str = str(source_path)
    if source_path_str not in sys.path:
        sys.path.insert(0, source_path_str)
