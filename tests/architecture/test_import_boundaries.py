from __future__ import annotations

import ast
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]

PACKAGE_BOUNDARIES: dict[str, tuple[Path, set[str]]] = {
    "core": (ROOT / "packages/core/src/aegis/core", set()),
    "schemas": (ROOT / "packages/schemas/src/aegis/schemas", set()),
    "ingestion": (
        ROOT / "packages/ingestion/src/aegis/ingestion",
        {"aegis.core", "aegis.schemas"},
    ),
    "retrieval": (
        ROOT / "packages/retrieval/src/aegis/retrieval",
        {"aegis.core", "aegis.schemas"},
    ),
    "embeddings": (
        ROOT / "packages/embeddings/src/aegis/embeddings",
        {"aegis.core"},
    ),
    "reranking": (
        ROOT / "packages/reranking/src/aegis/reranking",
        {"aegis.core", "aegis.schemas"},
    ),
    "evaluation": (
        ROOT / "packages/evaluation/src/aegis/evaluation",
        {"aegis.core", "aegis.schemas"},
    ),
    "infrastructure": (
        ROOT / "packages/infrastructure/src/aegis/infrastructure",
        {"aegis.core", "aegis.schemas"},
    ),
    "observability": (
        ROOT / "packages/observability/src/aegis/observability",
        {"aegis.core"},
    ),
    "api-gateway": (
        ROOT / "apps/api-gateway/src/aegis/app/api_gateway",
        {"aegis.core", "aegis.observability", "aegis.schemas"},
    ),
    "retrieval-service": (
        ROOT / "apps/retrieval-service/src/aegis/app/retrieval_service",
        {"aegis.core", "aegis.observability", "aegis.schemas"},
    ),
    "evaluation-service": (
        ROOT / "apps/evaluation-service/src/aegis/app/evaluation_service",
        {"aegis.core", "aegis.observability", "aegis.schemas"},
    ),
    "ingestion-worker": (
        ROOT / "apps/ingestion-worker/src/aegis/app/ingestion_worker",
        {"aegis.core", "aegis.observability"},
    ),
}


def _internal_imports(python_file: Path) -> set[str]:
    module = ast.parse(python_file.read_text(encoding="utf-8"))
    imports: set[str] = set()
    for node in ast.walk(module):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("aegis."):
                    imports.add(alias.name)
        elif (
            isinstance(node, ast.ImportFrom)
            and node.module is not None
            and node.module.startswith("aegis.")
        ):
            imports.add(node.module)
    return imports


@pytest.mark.architecture
@pytest.mark.parametrize(
    ("boundary_name", "module_path", "allowed_prefixes"),
    [
        (name, path, allowed_prefixes)
        for name, (path, allowed_prefixes) in PACKAGE_BOUNDARIES.items()
    ],
)
def test_internal_import_boundaries(
    boundary_name: str,
    module_path: Path,
    allowed_prefixes: set[str],
) -> None:
    disallowed_imports: set[str] = set()
    for python_file in module_path.rglob("*.py"):
        for imported_module in _internal_imports(python_file):
            if imported_module == module_path.name:
                continue
            if any(imported_module.startswith(prefix) for prefix in allowed_prefixes):
                continue
            if module_path.name in imported_module:
                continue
            disallowed_imports.add(imported_module)

    assert not disallowed_imports, (
        f"{boundary_name} imports disallowed modules: {sorted(disallowed_imports)}"
    )
