"""CLI entrypoint for the Semantic File Manager application."""

from __future__ import annotations

import argparse

from src.core.config import load_config
from src.core.logger import configure_logging


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""
    parser = argparse.ArgumentParser(prog="semantic-file-manager")
    parser.add_argument("--config", default=None, help="Path to the YAML configuration file")
    parser.add_argument("--log-level", default=None, help="Logging level")
    return parser


def main() -> int:
    """Run the CLI entrypoint."""
    parser = build_parser()
    args = parser.parse_args()
    configure_logging(args.log_level)
    load_config(args.config)
    print("Semantic File Manager initialized.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
