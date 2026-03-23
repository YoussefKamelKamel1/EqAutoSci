import argparse
from pathlib import Path

from eqautosci.pipeline import run_end_to_end
from eqautosci.utils import load_yaml


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run EqAutoSci end-to-end pipeline")
    parser.add_argument("--config", type=Path, required=True, help="Path to pipeline config")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    config = load_yaml(args.config)
    result = run_end_to_end(config)
    print(result)


if __name__ == "__main__":
    main()
