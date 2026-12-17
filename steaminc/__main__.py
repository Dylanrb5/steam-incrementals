"""Command-line entry point.

    python -m steaminc applist    # step 1: candidate appids (SteamSpy + Steam store search)
    python -m steaminc details    # step 2: appdetails, appreviews, SteamSpy appdetails (slow, resumable)
    python -m steaminc build      # step 3: parse raw cache -> SQLite, compute outcomes
    python -m steaminc summary    # print the Phase 1 data summary
    python -m steaminc collect    # steps 1-3 in order
    python -m steaminc features   # Phase 2 layer A: tag-based tone / art-style features
    python -m steaminc label-batch [--size 25]   # Phase 2 layer B: next batch to hand-label
    python -m steaminc label-check               # validate labels/labels.csv
    python -m steaminc analyze                   # Phase 3: tables, charts, results.json in output/
    python -m steaminc deepdive-3d               # 3D incrementals released in 2026 -> output/deepdive_3d/
    python -m steaminc mechanics                 # store-page mechanics + achievement completion for 2026 3D games
    python -m steaminc matrix                    # feature / upgrade matrices for 14 popular 3D games (hand codes)
"""
import argparse
import logging
import sys

from .config import DATA


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles default to cp1252
    parser = argparse.ArgumentParser(prog="steaminc")
    parser.add_argument("command", choices=["applist", "details", "build", "summary", "collect",
                                            "features", "label-batch", "label-check", "analyze", "deepdive-3d", "mechanics", "matrix"])
    parser.add_argument("--endpoints", nargs="+", help="details: only fetch these endpoints")
    parser.add_argument("--size", type=int, default=25, help="label-batch: games per batch")
    args = parser.parse_args()

    DATA.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)-7s %(threadName)-12s %(message)s",
        handlers=[logging.StreamHandler(sys.stdout),
                  logging.FileHandler(DATA / "collect.log", encoding="utf-8")],
    )

    # Imports are local so `summary` works without touching the network modules.
    if args.command in ("applist", "collect"):
        from .applist import build_applist
        build_applist()
    if args.command in ("details", "collect"):
        from .details import fetch_details
        fetch_details(args.endpoints)
    if args.command in ("build", "collect"):
        from .build_db import build_database
        build_database()
    if args.command in ("features", "collect"):
        from .features import build_tag_features
        build_tag_features()
    if args.command == "label-batch":
        from .labeling import show_next_batch
        show_next_batch(args.size)
    if args.command == "label-check":
        from .labeling import check_labels
        check_labels()
    if args.command == "mechanics":
        from .mechanics import run_mechanics
        run_mechanics()
    if args.command == "matrix":
        from .mechanics_matrix import run_matrix
        run_matrix()
    if args.command == "deepdive-3d":
        from .deepdive_3d import run_deepdive_3d
        run_deepdive_3d()
    if args.command == "analyze":
        from .analysis import run_analysis
        run_analysis()
    if args.command == "summary":
        from .summary import print_summary
        print_summary()


if __name__ == "__main__":
    main()
