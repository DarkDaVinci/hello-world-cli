"""CLI entry point for hello_cli."""

import argparse
import sys


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="hello",
        description="Print a personalised Hello greeting.",
    )
    parser.add_argument(
        "--name",
        default="World",
        help="Name to greet (default: World)",
    )
    args = parser.parse_args(argv)

    print(f"Hello {args.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
