# AGENTS.md

This file provides guidance to Codex (claude.ai/code) when working with code in this repository.

## instructions
- Please insert a brief explanation in Japanese before making code changes.
- Minimize comments within the code.
- Before every commit, recount the files in each solution directory and update the "解答数" table in README.md (including the "YYYY年MM月時点" date), then stage README.md in the same commit. Count with:
  `for d in myans_py/* myans_cpp; do echo "$d $(find "$d" -type f \( -name '*.py' -o -name '*.cpp' \) | wc -l)"; done`

## Repository Overview

This is a competitive programming repository, primarily for AtCoder ABC (AtCoder Beginner Contest) solutions, plus EducationalDP and tenkei90（典型90問）problem sets. It contains both Python and C++ solutions organized by problem difficulty and contest number.

## Repository Structure

```
abc_liecrew/
├── myans_py/            # Python solutions directory
│   ├── a/               # A difficulty problems (easiest)
│   ├── b/               # B difficulty problems (easier)
│   ├── c/               # C difficulty problems (intermediate)
│   ├── d/               # D difficulty problems (harder)
│   ├── e/               # E difficulty problems (advanced)
│   ├── EducationalDP/   # Educational DP Contest solutions
│   └── tenkei90/        # 競プロ典型90問 solutions
├── myans_cpp/            # C++ solutions directory
│   ├── a/                # A difficulty problems
│   ├── b/                # B difficulty problems
│   └── c/                # C difficulty problems
├── memo.py              # Scratch snippets (empty by default, not committed content)
├── memo2.py
├── memo3.py
├── requirements.txt     # ac-library-python, sortedcontainers
└── README.md            # Repository description in Japanese
```

### File Naming Convention

Solution files follow the pattern:
- `abc{contest_number}{difficulty}.py` / `.cpp` - Basic solutions (e.g., `abc310b.py`, `abc451a.cpp`)
- `abc{contest_number}{difficulty}_{technique}.py` - Solutions with specific techniques noted (e.g., `abc240c_DP.py`, `abc226c_bfs.py`)

Some existing files use a `.` separator instead of `_` (e.g., `abc373d.DBFS.py`, `abc362d.dijkstra.py`). Prefer the `_` convention for new files.

## Code Architecture

### Solution Structure
- Solutions are standalone Python files that read from stdin and output to stdout
- Each file typically contains:
  1. Input parsing using `input()` and `map(int, input().split())`
  2. Algorithm implementation
  3. Direct output using `print()`
- Mostly Python standard library (`collections`, `itertools`, `bisect`, `heapq`); some C/D/E solutions use `ac-library-python` (Union-Find, Fenwick tree) or `sortedcontainers`, per `requirements.txt`

### Common Programming Patterns
- **Input handling**: `n,m = map(int,input().split())` for multiple integers
- **List initialization**: `dp = [[False]*(x+1) for _ in range(n+1)]` for 2D arrays
- **Graph representation**: Using adjacency lists with sets for efficiency
- **Algorithm techniques**: Dynamic Programming (DP), BFS/DFS, bisect, heapq, Union-Find, bit manipulation, combinatorics

### Coding Style
- Variables use short, context-specific names (e.g., `n`, `m`, `dp`, `g`)
- Minimal comments, focusing on algorithm description
- Compact, competitive programming style optimized for contest submission
- Japanese comments when present (e.g., `# j行がi行の上位互換`)

## Development Notes

This repository contains no build system, testing framework, or linting configuration. Solutions are meant to be run individually as standalone Python scripts for competitive programming contests.

To run a solution:
```
python myans_py/b/abc310b.py < input.txt
```

If a solution imports `atcoder` (ac-library-python) or `sortedcontainers`, install dependencies first: `pip install -r requirements.txt`