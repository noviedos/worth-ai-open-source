"""Command line interface for the fitment research starter."""
import argparse
import json
from .fitment import compare_vehicle, load_records


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare a motorcycle to documented fitment research candidates.")
    parser.add_argument("dataset", help="Path to a JSON dataset")
    parser.add_argument("year", type=int)
    parser.add_argument("make")
    parser.add_argument("model")
    args = parser.parse_args()
    results = compare_vehicle(load_records(args.dataset), {"year": args.year, "make": args.make, "model": args.model})
    print(json.dumps({"notice": "Research candidates only; verify with the manufacturer before use.", "results": results}, indent=2))


if __name__ == "__main__":
    main()
