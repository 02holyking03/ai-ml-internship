# ai-ml-internship

Practice work for the Cynaris AI/ML internship, Week 1.

## Day 1 contents

- `numpy_fundamentals.py`: array shapes, broadcasting, vectorised
  operations, matrix multiplication, and mean/std/correlation on a CSV
- `data.csv`: the Iris dataset exported from scikit-learn
- `numpy_output.png`, `rag_setup.png`: output evidence

## Setup

1. `py -3.11 -m venv venv`
2. `source venv/Scripts/activate` (Windows Git Bash)
3. `pip install -r requirements.txt`

## Run

`python numpy_fundamentals.py data.csv`

## Environment check

- Python: (paste the output of `python --version`)
- LangChain 1.7.0 and ChromaDB installed and verified

## Project structure (Day 2)

This repo has no subfolders yet; everything sits at the top level.

| File                                                     | Purpose                                                                        |
| -------------------------------------------------------- | ------------------------------------------------------------------------------ |
| `numpy_fundamentals.py`                                  | Day 1: array shapes, broadcasting, vectorised operations, mean/std/correlation |
| `pandas_manipulation.py`                                 | Day 2: load, filter, groupby, merge, pivot table, CSV/Parquet export           |
| `project_structure.py`                                   | Prints the project's file layout (Day 2 project task)                          |
| `data.csv`                                               | Iris dataset exported from scikit-learn (Day 1)                                |
| `india_data.csv`                                         | District-level Indian dataset (Day 2)                                          |
| `numpy_output.png`, `pandas_output.png`, `rag_setup.png` | Output evidence screenshots                                                    |
| `requirements.txt`                                       | Python packages used                                                           |
| `.gitignore`                                             | Excludes virtual environments, `output/` and `.history/`                       |

**Entry points:** there is no `main.py`. Each script runs on its own
(`python pandas_manipulation.py india_data.csv`).

**Configuration:** none yet. There is no `.env` or `config.py`; column names
are passed as command-line options.

**Dataset source:** `india_data.csv` was downloaded from a Hugging Face space
(ColinceTatsa/StreamlitAppSpace). It appears to be Census 2011 district data,
but the page does not state its origin. Some districts appear under more than
one state with identical numbers (for example Aurangabad), which is a data
quality issue.

## Day 3: Data flow

### Setup

1. Activate the environment: `.venv\Scripts\Activate.ps1`
2. Install the packages: `pip install -r requirements.txt`

### Run

- Clean a dataset: `python data_cleaning.py india_data.csv --outlier-col Population`
- Run the tests: `python -m pytest -v`
- Trace imports: `python trace_imports.py`

### Cleaning pipeline

```
india_data.csv   (INPUT)
      |
      v
load_data()          read the CSV
      |
      v
inspect_data()       shape, dtypes, missing values, duplicates
      |
      v
clean_data()         strip text, drop duplicates, fill missing
      |
      v
outlier_mask()       optional outlier check
      |
      v
output/cleaned_data.csv   (OUTPUT)
```

### Analysis pipeline

```
india_data.csv --> pandas_manipulation.py --> filter / groupby /
merge / pivot table --> output/cleaned.csv + cleaned.parquet
```

### Output

- Cleaning run: rows went from [N before] to [N after]; [N] outliers
  found in `Population`; saved to `output/cleaned_data.csv`.
- Tests: [5 passed].

![Cleaning output](cleaning_output.png)
![Test output](pytest_output.png)

### Core concept: retrieval-augmented generation (RAG)

RAG lets an LLM answer from your own documents.

1. **Embedding:** documents are split into chunks, and a model
   (sentence-transformers) turns each chunk into a vector of numbers.
2. **Vector search:** the vectors are stored in a database (ChromaDB). A
   question is embedded the same way, and the most similar chunks are found.
3. **LLM synthesis:** those chunks are put into the prompt, and the LLM
   writes an answer based on them, instead of relying on memory alone.

In this repo I installed LangChain and ChromaDB for this (Day 1) but have
not built a RAG pipeline yet.
