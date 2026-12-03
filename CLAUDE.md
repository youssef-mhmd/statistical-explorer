# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A Tkinter desktop app for exploring a student-grades dataset: a data table, five interactive seaborn charts, five descriptive-statistics views (each a results table plus a chart), and a 7-page PDF report.

## Tooling

**Always use uv for this project.** Never use `pip`, `python -m venv`, `requirements.txt`, or bare `python`/`pytest`: add packages with `uv add` (`uv add --dev` for dev tools), remove them with `uv remove`, and run everything through `uv run`.

The repo uses a uv src layout (`uv_build`, `requires-python >=3.15`): everything lives under `src/statistical_explorer/`. pytest and PyInstaller are dev-only dependencies.

```sh
uv run statistical-explorer                     # run the app (or: uv run python -m statistical_explorer)
uv run statistical-explorer-report [out.pdf]    # write the PDF report
uv run pytest                                   # all tests
uv run pytest tests/test_stats.py::test_variance_is_the_sample_variance   # single test
```

`tests/test_app.py` opens a real (withdrawn) Tk window and skips itself if no display is available. The exe build command is in the README; its entry script is `packaging/run_app.py` and it needs `--collect-data statistical_explorer` so the CSV is bundled.

## Architecture

- **`core/` and `utils/` have no Tkinter imports.** The GUI only calls into them.
- `core/dataset.py`: `load_dataset()` reads the CSV bundled in `data/` (found through `importlib.resources`, so the working directory does not matter). `numeric_columns` / `categorical_columns` decide which columns each control offers. Use these helpers, never `dtype == 'object'` or `dtype in ['int64', ...]`: pandas 3 stores text as `str`, not `object`. Identifier columns (all values unique, e.g. `student_id`) are not categories, so the charts default to `gender`.
- `core/stats.py`: one function per Analysis view, each returning the results table with a `Column` label column. `modes()` is indexed by the original column names so the Mode view can chart the top one. Variance and std dev are the sample versions (n − 1), matching pandas.
- `gui/app.py` (`StatsExplorerApp`, a `tk.Tk`) builds the header, sidebar and status bar, and `show_view` destroys the current view and builds the new one from `view_map`. A new view needs an entry in `_setup_sidebar` and `view_map`.
- Views take `(parent, df)`. Charts subclass `gui/graphs/base_chart.py` `BaseChartView` (controls bar, Save As PNG, Reset, matplotlib toolbar). Analysis views subclass `gui/analysis/base_analysis.py` `BaseAnalysisView` (formula bar, table on the left, chart on the right, `update_table`).
- seaborn: pass `hue` (with `legend=False`) whenever you pass `palette`. `palette` without `hue` is deprecated and will be removed in seaborn 0.14.
- `utils/report.py`: `generate_report(output, df=None)` uses the Agg backend and returns the path.
