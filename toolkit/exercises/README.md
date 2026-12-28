# Toolkit exercises

*[Course home](../../course/README.md) · Used in weeks 2, 3 and 4*

Four small pieces you write yourself, from tests, before you lean on the toolkit's versions. Each folder has a stub with the function signatures, a test file, and `solution.py`. The tests fail on the stubs until you've written the code.

| Folder | Week | You write |
|---|---|---|
| [`settings/`](settings/settings.py) | 2 | `load_settings`: layered config from defaults, TOML files, environment variables and code |
| [`logs/`](logs/logs.py) | 2 | `get_logger` and `correlation`: one JSON object per log line, with an ID that follows a request |
| [`load_cases/`](load_cases/load_cases.py) | 3 | `load_cases`: a JSONL dataset loader with dev and test splits |
| [`checks/`](checks/checks.py) | 4 | `label_allowed`, a binary check, and `judge_alignment`, a judge's true positive and true negative rates |

Run one folder's tests from `toolkit/`:

```bash
cd ~/code/FDE/toolkit
uv run pytest exercises/settings
```

Write the code until they pass, then open `solution.py` and note one difference in your field notes. `load_cases` and `judge_alignment` are the toolkit's own code, so their solutions point at [`src/fdekit/evals/`](../src/fdekit/evals/).

To check every reference answer, which is what CI does:

```bash
uv run pytest exercises --solutions
```
