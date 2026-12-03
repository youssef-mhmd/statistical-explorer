# Statistical Explorer

A desktop app for exploring a student-grades dataset. It shows the data in a table, draws interactive charts, and calculates core descriptive statistics, each with its formula and a chart.

Built with Python, Tkinter, pandas, matplotlib and seaborn.

## Screenshots

| | |
|---|---|
| ![Data table](docs/screenshots/data-table.png) | ![Scatter plot](docs/screenshots/scatter-plot.png) |
| Data table | Scatter plot: study hours vs final score, colored by pass/fail |
| ![Box plot](docs/screenshots/box-plot.png) | ![Histogram](docs/screenshots/histogram.png) |
| Box plot grouped by gender | Histogram with density curve |
| ![Mean](docs/screenshots/mean.png) | ![Variance and standard deviation](docs/screenshots/variance-std.png) |
| Mean: results table, formula and chart | Variance and standard deviation |

## Features

**Data**
- Data Table: browse the dataset (the first 200 rows are shown for speed).

**Graphs** (each has dropdown controls, a Reset button, and Save As PNG)
- Bar Plot: counts per category, or the average of a numeric column per group
- Scatter Plot: any two numeric columns, optionally colored by a category
- Histogram: any numeric column, adjustable bins, with a density curve
- Box Plot: any numeric column, optionally grouped by a category
- Pie Chart: share of each value in a chosen column

**Analysis** (each shows a results table and a chart)
- Range and Mid Range
- Mean
- Median
- Mode
- Variance and Standard Deviation (sample, divided by n − 1)

**Report**
- A 7-page PDF report with charts and short explanations ([sample](docs/College_Analytics_Report.pdf))

## Install and run

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs the right Python version and every dependency for you.

```sh
git clone https://github.com/youssef-mhmd/statistical-explorer.git
cd statistical-explorer
uv run statistical-explorer            # start the app (or: uv run python -m statistical_explorer)
```

Tkinter comes with Python on Windows and macOS. On Linux, install it with `sudo apt install python3-tk`.

Use the sidebar on the left to switch between the table, graphs and analysis views.

### Generate the PDF report

```sh
uv run statistical-explorer-report                 # writes College_Analytics_Report.pdf
uv run statistical-explorer-report my-report.pdf   # or choose the file name
```

### Run the tests

```sh
uv run pytest
```

### Build a standalone executable

```sh
uv run pyinstaller --noconfirm --clean --onefile --windowed --name StatisticalExplorer \
    --distpath dist --workpath build --specpath build \
    --collect-data statistical_explorer --exclude-module pytest packaging/run_app.py
```

This writes `dist/StatisticalExplorer.exe` on Windows, which runs without Python installed. PyInstaller does not cross-compile, so build on each operating system you want to support.

## Dataset

The app loads the bundled `src/statistical_explorer/data/mid_term_grades.csv` on startup. It has 500 student records with these columns:

| Column | Description |
|---|---|
| student_id | Student identifier |
| gender | Male / Female |
| age | Age in years |
| study_hours_per_week | Weekly study hours |
| attendance_rate | Attendance percentage |
| parent_education | Highest parent education level |
| internet_access | Yes / No |
| extracurricular | Yes / No |
| previous_score | Previous exam score |
| final_score | Final exam score |
| passed | Yes / No |

## Project structure

```
pyproject.toml                 Project metadata and dependencies (managed with uv)
uv.lock                        Exact dependency versions
packaging/run_app.py           Entry script for PyInstaller
docs/                          Sample PDF report and screenshots
src/statistical_explorer/
    __init__.py                main(): starts the app
    data/mid_term_grades.csv   Dataset
    core/                      No Tkinter: testable on its own
        dataset.py             Load the CSV, find numeric and categorical columns
        stats.py               Range, mean, median, mode, variance and std dev tables
    gui/
        app.py                 Main window, sidebar and view switching
        data_table.py          Data table view
        graphs/                Bar, scatter, histogram, box and pie charts
        analysis/              Range, mean, median, mode, variance and std dev views
    utils/
        report.py              Builds the PDF report
tests/                         pytest suite (the GUI tests drive a hidden window)
```
