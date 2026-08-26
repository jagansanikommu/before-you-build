"""CLI: python -m before_you_build "reddit mcp server" """
import argparse
import os
import sys

from before_you_build.check import CheckError, check_idea


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="before-you-build",
        description="Check how crowded a project idea already is on GitHub before you build it.",
    )
    parser.add_argument("idea", help="Free-text description of the idea, e.g. 'reddit mcp server'")
    parser.add_argument("--top", type=int, default=5, help="How many top matches to show (default: 5)")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    try:
        result = check_idea(args.idea, top_n=args.top, token=token)
    except CheckError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    print(f'"{result["query"]}" -- {result["total_count"]:,} matching repos on GitHub\n')
    print(result["verdict"])

    if result["top_matches"]:
        print("\nTop matches:")
        for m in result["top_matches"]:
            print(f"  {m['stars']:>7,}  {m['full_name']}")
            if m["description"]:
                print(f"           {m['description']}")
            print(f"           {m['url']}")


if __name__ == "__main__":
    main()
