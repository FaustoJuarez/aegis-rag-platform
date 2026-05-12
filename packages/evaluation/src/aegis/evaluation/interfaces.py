from __future__ import annotations

from typing import Protocol

from aegis.schemas import RetrievalResult


class MetricEvaluator(Protocol):
    def evaluate(
        self,
        retrieved: list[RetrievalResult],
        expected_ids: list[str],
    ) -> dict[str, float]: ...


class BenchmarkRunner(Protocol):
    async def run(self, dataset_name: str) -> dict[str, float]: ...
