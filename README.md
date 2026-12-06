# Assignment 1 – Detecting Scientific Conflicts with Prompting

**Course:** Engineering with Generative AI  
**Assignment:** Assignment 1 – Detecting Scientific Conflicts with Prompting  
**Model:** `qwen2.5:1.5b` (locally executed using Ollama)

## 1. Project Overview

This project investigates whether a Large Language Model (LLM) can identify and classify disagreements between scientific papers using their abstracts.

Three pairs of scientific papers are analysed. Two prompting strategies are applied to each pair, resulting in six experiments.

The model returns a structured JSON response containing:
- `conflicting_claim`
- `conflict_type`
- `explanation`

The generated results are evaluated manually against predefined gold labels.

## 2. Paper Pairs

| Pair | Research topic | Gold conflict type |
|---|---|---|
| Pair 1 | Attention mechanisms as explanations | methodological_disagreement |
| Pair 2 | Batch Normalization and optimization | methodological_disagreement |
| Pair 3 | Deep learning vs. tree-based models for tabular data | definition_scope_mismatch |

### Pair 1 – Attention mechanisms

- Jain and Wallace (2019), *Attention is not Explanation*.
- Wiegreffe and Pinter (2019), *Attention is not not Explanation*.

Full-text PDFs:
- https://aclanthology.org/N19-1357.pdf
- https://aclanthology.org/D19-1002.pdf

### Pair 2 – Batch Normalization

- Ioffe and Szegedy (2015), *Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift*.
- Santurkar et al. (2018), *How Does Batch Normalization Help Optimization?*

Full-text PDFs:
- https://proceedings.mlr.press/v37/ioffe15.pdf
- https://papers.nips.cc/paper_files/paper/2018/file/905056c1ac1dad141560467e0a99e1cf-Paper.pdf

### Pair 3 – Tabular data

- Gorishniy et al. (2021), *Revisiting Deep Learning Models for Tabular Data*.
- Grinsztajn et al. (2022), *Why Do Tree-Based Models Still Outperform Deep Learning on Typical Tabular Data?*

Full-text PDFs:
- https://papers.neurips.cc/paper_files/paper/2021/file/9d86d83f925f2149e9edb0ac3b49229c-Paper.pdf
- https://papers.neurips.cc/paper_files/paper/2022/file/0378c7692da36807bdec87ab043cdadc-Paper-Datasets_and_Benchmarks.pdf

**Important:** Pair 3 represents a benchmark and scope-dependent disagreement, not a direct contradiction. The papers use different datasets and experimental settings.

## 3. Project Structure

```text
assignment-1-prompting/
│
├── data/
│   ├── pair1_attention.json
│   ├── pair2_batchnorm.json
│   └── pair3_tabular.json
│
├── inputs/
│   ├── pair1.txt
│   ├── pair2.txt
│   └── pair3.txt
│
├── prompts/
│   ├── strategy1_direct.txt
│   └── strategy2_structured.txt
│
├── results/
│
├── results_ollama/
│   ├── strategy1_direct_pair1.json
│   ├── strategy1_direct_pair2.json
│   ├── strategy1_direct_pair3.json
│   ├── strategy2_structured_pair1.json
│   ├── strategy2_structured_pair2.json
│   ├── strategy2_structured_pair3.json
│   └── run_metadata.json
│
├── main.py
├── run_experiment.py
├── validate_results.py
├── evaluate_results.py
├── evaluation.csv
├── evaluation_rubric.md
├── README.md
└── report.md
```

## 4. Requirements

- Python 3
- Ollama installed and running
- Qwen 2.5 1.5B model

The experiment runner uses Python standard-library modules only. No external Python packages or paid API keys are required.

## 5. Installation and Execution

### Step 1 – Install Ollama

Install Ollama from:

https://ollama.com/download

Open PowerShell and download the model:

```powershell
ollama pull qwen2.5:1.5b
```

Check that the model is available:

```powershell
ollama list
```

Keep Ollama running so that its local API is available at:

```text
http://localhost:11434
```

### Step 2 – Open the project

Open the project directory in VS Code:

```powershell
cd G:\assignment-1-prompting
```

### Step 3 – Validate inputs and gold labels

```powershell
python main.py
```

This checks the three paper-pair input files and their corresponding gold-label JSON files.

### Step 4 – Run all six experiments

```powershell
python run_experiment.py
```

The script automatically:
1. Reads the three paper-pair text files.
2. Loads both prompting strategies.
3. Combines each prompt with the corresponding paper abstracts.
4. Sends six requests to the local Ollama API.
5. Validates the JSON structure returned by the model.
6. Saves the outputs in `results_ollama/`.
7. Records execution times and experiment status in `run_metadata.json`.

The model is configured with temperature 0 for more consistent outputs.

### Step 5 – Validate generated results

```powershell
python validate_results.py
```

This checks that all six generated files:
- Exist.
- Contain valid JSON.
- Have exactly the three required fields.
- Contain non-empty text values.
- Use one of the permitted conflict categories.

### Step 6 – Review the evaluation

```powershell
python evaluate_results.py
```

This reads the manually completed `evaluation.csv` and summarizes the results for both prompting strategies.

The evaluation considers:
- Conflict-type correctness.
- Conflicting-claim correctness.
- Explanation quality (1–5).

## 6. Prompting Strategies

Two strategies are compared using the same paper abstracts.

**Strategy 1 – Direct prompting**

The model receives the two abstracts and is directly asked to identify and classify the disagreement.

**Strategy 2 – Structured prompting**

The model follows five explicit steps:
1. Identify each paper's main claim.
2. Identify the shared research question.
3. Compare the conclusions.
4. Classify the disagreement.
5. Explain the disagreement.

Both complete prompts are available in the `prompts/` directory.

## 7. Experimental Evaluation

Six experiments are conducted:

| Paper pair | Direct prompting | Structured prompting |
|---|---|---|
| Attention | Completed | Completed |
| Batch Normalization | Completed | Completed |
| Tabular data | Completed | Completed |

The model outputs are compared manually with the gold labels. The detailed assessments and comments are stored in `evaluation.csv`.

A model output passing JSON validation does not necessarily mean its scientific interpretation is correct. Structural validation and scientific evaluation are separate steps.

## 8. Limitations

The model receives abstracts rather than complete paper texts. Abstracts may not contain enough methodological detail, experimental conditions, definitions, or supporting evidence to determine whether two conclusions genuinely conflict.

A particularly important failure occurs when the model classifies a methodological disagreement or a scope-dependent difference as contradictory results.

A future extension could use Retrieval-Augmented Generation (RAG) to retrieve relevant sections, tables, figures, and experimental details from the full papers before asking the model to classify the disagreement.

## 9. Reproducibility

To reproduce the experiment:

1. Clone or download the repository.
2. Install Python and Ollama.
3. Pull `qwen2.5:1.5b`.
4. Ensure Ollama is running.
5. Execute `python main.py`.
6. Execute `python run_experiment.py`.
7. Execute `python validate_results.py`.
8. Execute `python evaluate_results.py`.

The generated JSON outputs and execution metadata are saved in `results_ollama/`.

## 10. AI Tool Disclosure

ChatGPT was used as an AI-assisted development and learning tool for project planning, code development, debugging, prompt refinement, and report preparation.

The six experimental model outputs were generated locally using Qwen 2.5 1.5B through Ollama. The outputs were manually evaluated against the project's gold labels.
