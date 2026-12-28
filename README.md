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

## Day 4: Exploratory data analysis

### Run

- Load the sample dataset: `python load_sample_data.py`
- Run the EDA: `python eda.py india_data.csv`

Install the extra packages first: `pip install matplotlib seaborn`

### What it does

- `eda.py` prints `describe()`, `info()` and `isnull().sum()`, saves a
  histogram for every numeric column, a correlation heatmap and top-10
  category counts, and prints facts to help write observations.
- `load_sample_data.py` loads `data/sample_dataset.csv` and prints the
  rows, columns, data types, a 5-row preview and missing values.

### Output

EDA run:

<img src="eda_output.png" alt="Output of eda.py" width="700">

Sample data loaded:

<img src="load_data_output.png" alt="Output of load_sample_data.py" width="700">

### Plots

![Distributions](eda_plots/distributions.png)
![Correlation heatmap](eda_plots/correlation_heatmap.png)
![Top 10 states](eda_plots/top_State.png)

### Key findings

- 517 districts, 9 columns, no missing values and no exact duplicates.
- Internet households (skew 6.19) and population (skew 1.50) are strongly
  right-skewed; literacy rate is roughly symmetric.
- Latitude vs district code correlate at -0.89, probably a coincidence
  of how codes were numbered.

Full write-up: [EDA_NARRATIVE.md](EDA_NARRATIVE.md)

## Day 5: Data visualisation

`visualise.py` builds a four-panel dashboard from the sample dataset:
top states by mean literacy, the literacy distribution, population vs
internet households (log scale), and literacy by state (box plot).

```powershell
python visualise.py data/sample_dataset.csv
```

<img src="visualise_output.png" alt="Terminal output of visualise.py" width="700">

<img src="docs/week1_output.png" alt="Week 1 dashboard" width="800">

### Observations

1.Ranking: Kerala has the highest mean literacy (83.8%) and Bihar the lowest (50.6%) among states with at least five districts, a gap of 33.2 points. Mizoram is second at 75.0%.

2.Relationship: Population and households with internet have a correlation of 0.57. The scatter plot on log axes rises steadily, so more populous districts tend to have more internet households, but at any population size the values vary widely, so population alone does not explain internet access.

3.Spread: Literacy across the 517 districts runs from 34% to 89%, and the mean (62.5%) is close to the median (62.0%), so the distribution is fairly balanced. In the box plot, Bihar's whole box sits lowest, and Karnataka and Madhya Pradesh each have a district near 34%, far below their state's typical value.

## Week 1 summary

**Overview:** five days of AI/ML foundations. Each day was built on its own
branch with at least two commits and merged into `main` by pull request.

| Day | Topic         | Deliverable                                                      |
| --- | ------------- | ---------------------------------------------------------------- |
| 1   | NumPy         | `numpy_fundamentals.py`: arrays, broadcasting, statistics        |
| 2   | pandas        | `pandas_manipulation.py`: filter, groupby, merge, pivot, Parquet |
| 3   | Data cleaning | `data_cleaning.py` with 5 passing pytest tests                   |
| 4   | EDA           | `eda.py`, plots and `EDA_NARRATIVE.md`                           |
| 5   | Visualisation | `visualise.py`: four-panel dashboard                             |

**Key findings (517 Indian districts)**

- Kerala has the highest mean literacy (83.8%) and Bihar the lowest (50.6%).
- Population and internet households correlate at 0.57.
- Internet households are strongly right-skewed (skew 6.19).
- Data-quality issue: some districts repeat across states with identical numbers.

**Skills:** NumPy, pandas, matplotlib, seaborn, pytest, Git branching and
pull requests, exploratory analysis, technical documentation.

**Challenges:** Windows and virtual-environment setup, finding a real dataset,
and Git branch and push issues.
