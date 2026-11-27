"""
Benchmark Manager for DevTrace AI.
Provides deterministic baseline state management, resetting capabilities,
and bug-location metadata for visual code highlighting.
"""

from pathlib import Path
from typing import Dict, Any, Optional

PROJECT_ROOT = Path(__file__).resolve().parent.parent

BENCHMARK_REGISTRY: Dict[str, Dict[str, Any]] = {
    "benchmarks/calculator": {
        "file": "calculator.py",
        "function": "calculate_discount",
        "buggy_code": "return price * (discount_percent / 100)",
        "fixed_code": "return price - (price * (discount_percent / 100))",
        "description": "Arithmetic logic error: Returns only the discount amount rather than the net discounted price.",
    },
    "benchmarks/shopping_cart": {
        "file": "cart.py",
        "function": "calculate_total",
        "buggy_code": "tax = subtotal * tax_rate",
        "fixed_code": "tax = discounted_subtotal * tax_rate",
        "description": "E-commerce tax logic error: Calculates sales tax on pre-discount subtotal instead of discounted subtotal.",
    },
    "benchmarks/user_validator": {
        "file": "validator.py",
        "function": "validate_email",
        "buggy_code": r'pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z]{2,3}$"',
        "fixed_code": r'pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)+$"',
        "description": "Validation regex error: Rejects modern TLDs and valid subdomains.",
    },
    "benchmarks/tic_tac_toe": {
        "file": "game.py",
        "function": "check_winner",
        "buggy_code": "self.board[0][2] == self.board[1][1] == self.board[2][2]",
        "fixed_code": "self.board[0][2] == self.board[1][1] == self.board[2][0]",
        "description": "Grid index typo: Anti-diagonal check erroneously inspects [2][2] instead of [2][0].",
    },
    "benchmarks/task_manager": {
        "file": "manager.py",
        "function": "filter_tasks",
        "buggy_code": "if match_status or match_priority:",
        "fixed_code": "if match_status and match_priority:",
        "description": "Filter logic error: Uses boolean OR instead of AND, returning mismatched tasks.",
    },
}


class BenchmarkManager:
    """Manages baseline states and metadata for benchmarks."""

    @staticmethod
    def get_info(repo_path: str) -> Optional[Dict[str, Any]]:
        normalized = repo_path.replace("\\", "/").strip("/")
        for key in BENCHMARK_REGISTRY:
            if key in normalized:
                return BENCHMARK_REGISTRY[key]
        return None

    @staticmethod
    def reset_to_buggy(repo_path: str) -> bool:
        """Resets the benchmark file to its deliberate buggy baseline state."""
        info = BenchmarkManager.get_info(repo_path)
        if not info:
            return False

        file_path = PROJECT_ROOT / repo_path / info["file"]
        if not file_path.exists():
            return False

        try:
            content = file_path.read_text(encoding="utf-8")
            # If it currently has fixed code, replace it with buggy code
            if info["fixed_code"] in content:
                content = content.replace(info["fixed_code"], info["buggy_code"], 1)
                file_path.write_text(content, encoding="utf-8")
                return True
            return True
        except Exception:
            return False


if __name__ == "__main__":
    for b in BENCHMARK_REGISTRY:
        BenchmarkManager.reset_to_buggy(b)
        print(f"Reset {b} to baseline.")
