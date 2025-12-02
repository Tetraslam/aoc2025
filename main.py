import argparse
import importlib
import sys
from pathlib import Path


def get_available_problems(day: int) -> list[int]:
    """Get all available problem numbers for a given day."""
    day_dir = Path(__file__).parent / f"day_{day}"
    if not day_dir.exists():
        return []
    
    problems = []
    for f in day_dir.glob("problem_*.py"):
        try:
            num = int(f.stem.split("_")[1])
            problems.append(num)
        except (IndexError, ValueError):
            continue
    return sorted(problems)


def run_problem(day: int, problem: int) -> None:
    """Run a specific problem's solve() function."""
    module_name = f"day_{day}.problem_{problem}"
    
    try:
        module = importlib.import_module(module_name)
    except ModuleNotFoundError:
        print(f"Day {day} Problem {problem} not found (day_{day}/problem_{problem}.py)")
        sys.exit(1)
    
    if not hasattr(module, "solve"):
        print(f"Day {day} Problem {problem} has no solve() function")
        sys.exit(1)
    
    print(f"--- Day {day} Problem {problem} ---")
    module.solve()
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Advent of Code 2025 runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  uv run aoc --day 1 --problem 1    Run day 1 problem 1
  uv run aoc --day 1                Run all problems for day 1
  uv run aoc -d 5 -p 2              Run day 5 problem 2 (short flags)
        """,
    )
    parser.add_argument("-d", "--day", type=int, required=True, help="Day number (1-25)")
    parser.add_argument("-p", "--problem", type=int, help="Problem number (1 or 2, omit to run all)")
    
    args = parser.parse_args()
    
    if not 1 <= args.day <= 25:
        print(f"Invalid day: {args.day}. Must be 1-25.")
        sys.exit(1)
    
    if args.problem is not None:
        run_problem(args.day, args.problem)
    else:
        problems = get_available_problems(args.day)
        if not problems:
            print(f"No problems found for day {args.day}")
            sys.exit(1)
        
        for p in problems:
            run_problem(args.day, p)


if __name__ == "__main__":
    main()
