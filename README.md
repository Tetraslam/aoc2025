# Advent of Code 2025 solutions by tetraslam (shresht bhowmick) :D

## Usage

```bash
# Run a specific problem
uv run aoc --day 1 --problem 1
uv run aoc -d 1 -p 1              # short flags

# Run all problems for a day
uv run aoc --day 1
uv run aoc -d 1
```

## Structure

Each day's solutions live in `day_X/` folders with `problem_1.py`, `problem_2.py`, etc. Each file exports a `solve()` function that gets called by the runner.
