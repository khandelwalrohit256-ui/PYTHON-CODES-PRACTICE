# Python Code Practice

A structured learning repository for building Python fundamentals, problem-solving skills, and a foundation for data analysis and AI/ML. It combines early learning notes with runnable practice modules, small command-line projects, revised NumPy/Pandas notebooks and automated tests.

**7 topic modules · 4 runnable mini-projects · 2 revised notebooks**

The modernized examples and tests are AI-assisted revisions of the original practice material, with additional exercises. They are learning references, not a claim that the maintainer independently authored or mastered every solution.

## Start here

Python 3.12 is the tested version. Core exercises and projects require only the Python standard library.

```bash
git clone https://github.com/khandelwalrohit256-ui/PYTHON-CODES-PRACTICE.git
cd PYTHON-CODES-PRACTICE
python -m practice.basics
python -m unittest discover -s tests -v
```

## Practice topics

| Topic | Concepts | Code |
|---|---|---|
| Basics | Operators, conditions, loops, functions, validation | [basics.py](practice/basics.py) |
| Number problems | Prime, palindrome, Armstrong, perfect, Harshad, strong numbers, Fibonacci | [number_tools.py](practice/number_tools.py) |
| Strings | Character counts, palindromes, word frequency | [strings.py](practice/strings.py) |
| Collections | Lists, sets, dictionaries, comprehensions, frequency, distinct second largest | [collection_tools.py](practice/collection_tools.py) |
| Search and sort | Linear search, binary search, bubble sort, recursion, patterns | [algorithms.py](practice/algorithms.py) |
| OOP | Classes, properties, validation, inheritance, operator overloading | [oop.py](practice/oop.py) |
| File I/O | UTF-8 text, context managers, file search, exceptions | [files.py](practice/files.py) |

Run each module with `python -m practice.MODULE_NAME` from the repository root. In particular, the search algorithms document their input requirements, and the modules avoid interactive input or side effects when imported.

## Mini-projects

| Project | Skills | Run from the repository root |
|---|---|---|
| [Number guessing game](projects/guessing_game.py) | Loops, validation, random numbers, replay | `python -m projects.guessing_game` |
| [Number explorer](projects/number_explorer.py) | Functions, reusable number-property checks, CLI | `python -m projects.number_explorer 153` |
| [Text analyzer](projects/text_analyzer.py) | Strings, dictionaries, argument parsing, optional file input | `python -m projects.text_analyzer --text "Hello Python"` |
| [Student data analysis](projects/student_analysis.py) | CSV validation, error handling, aggregation | `python -m projects.student_analysis data/sample_students.csv` |

The student project uses a [small synthetic CSV](data/sample_students.csv); it does not need real personal data. The CLI reports group-level summaries rather than individual records.

Example input/output:

```text
$ python -m projects.student_analysis data/sample_students.csv
Records: 6
Average marks: 83.67
Range: 68.00–96.00
Group A: 83.33
Group B: 84.00
```

## Data analysis notebooks

- [NumPy fundamentals](notebooks/01-numpy-fundamentals.ipynb): arrays, indexing, shapes, vectorized operations, memory and axes.
- [Pandas fundamentals](notebooks/02-pandas-fundamentals.ipynb): DataFrames, selection, cleaning, dates, grouping, CSV I/O and joins.

Install the notebook dependencies in an isolated environment:

```bash
python -m venv .venv
```

Activate it: Windows PowerShell `.venv\Scripts\Activate.ps1`; macOS/Linux `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python scripts/check_notebooks.py
```

For an interactive notebook interface, install JupyterLab separately (`python -m pip install jupyterlab`) and run `jupyter lab`. Open a notebook and run cells top to bottom. The notebook dependencies are pinned to the tested NumPy/Pandas versions; JupyterLab itself was not tested in this environment. The notebook outputs were cleared to prevent stale results from being presented as current.

## Suggested learning workflow

1. Choose a topic and read the relevant practice module.
2. Attempt a problem independently before looking at the reference solution.
3. Run the module and write at least one edge-case test.
4. Build an extension from [the practice exercises](docs/PRACTICE.md).
5. Explain the approach and time complexity in your own words.

## Quality checks

```bash
python -m unittest discover -s tests -v
python scripts/check_notebooks.py
python -m compileall -q practice projects scripts tests
```

- **51 unit and CLI tests passed locally** with Python 3.12.
- **149 notebook code cells** passed sequential execution with NumPy 2.3.5 and Pandas 2.2.3.
- GitHub Actions runs the same checks on pushes and pull requests.
- Notebook checking executes Python cells, not an actual Jupyter kernel or UI-rendering workflow.

## Repository layout

```text
PYTHON-CODES-PRACTICE/
├── practice/     # Topic-based runnable exercises
├── projects/     # Small command-line applications
├── notebooks/    # Revised NumPy and Pandas notebooks
├── data/         # Synthetic practice data
├── tests/        # Unit and CLI tests
├── scripts/      # Notebook validation
├── docs/        # Exercises and migration notes
├── legacy/      # Original learning references
└── .github/     # Continuous integration
```

Original lecture scripts, the large coding-problem file, miscellaneous practice files and coursework are retained in the [legacy archive](legacy/README.md). They are historical notes, not part of the tested runnable collection. See [migration notes](docs/MIGRATION.md) for changes, limitations and cleanup decisions.

Maintainer: [GitHub profile](https://github.com/khandelwalrohit256-ui) — learning Python and building foundations for AI/ML.
