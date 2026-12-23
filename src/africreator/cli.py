"""Small CLI for inspecting engines and managing model downloads."""

import argparse
import json

from africreator.catalog import load_catalog
from africreator.model_manager import download_model
from africreator.registry import available_engines


def main() -> None:
    parser = argparse.ArgumentParser(prog="africreator")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list-engines")
    sub.add_parser("list-models")
    download = sub.add_parser("download")
    download.add_argument("model_id")
    download.add_argument("--cache-dir", default=None)
    args = parser.parse_args()

    if args.command == "list-engines":
        print(json.dumps(available_engines(), indent=2, ensure_ascii=False))
    elif args.command == "list-models":
        print(json.dumps(load_catalog().get("models", []), indent=2, ensure_ascii=False))
    elif args.command == "download":
        print(download_model(args.model_id, cache_dir=args.cache_dir))


if __name__ == "__main__":
    main()
