from __future__ import annotations

from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from competition_packs.qwen3_06b_shared.shared import (
    QWEN3_17B_MODEL_ID,
    REFERENCE_17B_PARAMETER_COUNT,
    BenchmarkConfig,
    run_benchmark,
)


CONFIG = BenchmarkConfig(
    pack_name="qwen3_06b_binary_frontier",
    quant_mode="binary",
    secondary_metric_name="compression_ratio",
    quality_floor=0.76,
    allow_runtime_patch=False,
    reference_model_id=QWEN3_17B_MODEL_ID,
    reference_parameter_count=REFERENCE_17B_PARAMETER_COUNT,
    native_bits_per_parameter=1.0,
)


def main() -> int:
    return run_benchmark(
        CONFIG,
        train_module_name="competition_packs.qwen3_06b_binary_frontier.train",
        result_path=Path(__file__).resolve().parent / "last_run.json",
    )


if __name__ == "__main__":
    raise SystemExit(main())
