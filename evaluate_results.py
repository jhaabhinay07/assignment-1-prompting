
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Load evaluation results
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
EVALUATION_FILE = BASE_DIR / "evaluation.csv"

if not EVALUATION_FILE.exists():
    raise FileNotFoundError(
        "evaluation.csv was not found. "
        "Make sure it is in the project root folder."
    )

df = pd.read_csv(EVALUATION_FILE)

required_columns = [
    "pair_id",
    "strategy",
    "conflict_type_correct",
    "claim_correct",
    "explanation_quality",
    "comments",
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns in evaluation.csv: {missing}")

# --------------------------------------------------
# 2. Clean and validate evaluation values
# --------------------------------------------------

for col in ["conflict_type_correct", "claim_correct"]:
    df[col] = df[col].astype(str).str.strip().str.lower()

allowed_answers = {"yes", "partial", "no"}

for col in ["conflict_type_correct", "claim_correct"]:
    invalid = set(df[col].unique()) - allowed_answers
    if invalid:
        raise ValueError(f"Invalid values in {col}: {invalid}")

df["explanation_quality"] = pd.to_numeric(
    df["explanation_quality"], errors="raise"
)

if not df["explanation_quality"].between(1, 5).all():
    raise ValueError("Explanation quality must be between 1 and 5.")

if len(df) != 6:
    raise ValueError(
        f"Expected 6 evaluations (3 pairs x 2 strategies), "
        f"but found {len(df)}."
    )

if df.duplicated(subset=["pair_id", "strategy"]).any():
    raise ValueError("Duplicate pair/strategy evaluation found.")

# --------------------------------------------------
# 3. Overall evaluation
# --------------------------------------------------

total = len(df)

type_correct = (df["conflict_type_correct"] == "yes").sum()
claim_exact = (df["claim_correct"] == "yes").sum()
claim_partial = (df["claim_correct"] == "partial").sum()
claim_incorrect = (df["claim_correct"] == "no").sum()

average_explanation = df["explanation_quality"].mean()

print("\n========== OVERALL EVALUATION ==========")

print(f"Total experiments: {total}")

print(
    f"Conflict type accuracy: "
    f"{type_correct}/{total} "
    f"({type_correct / total * 100:.1f}%)"
)

print(
    f"Exact claim accuracy: "
    f"{claim_exact}/{total} "
    f"({claim_exact / total * 100:.1f}%)"
)

print(f"Partially correct claims: {claim_partial}/{total}")
print(f"Incorrect claims: {claim_incorrect}/{total}")

print(
    f"Average explanation quality: "
    f"{average_explanation:.2f}/5"
)

# --------------------------------------------------
# 4. Compare prompting strategies
# --------------------------------------------------

print("\n========== STRATEGY COMPARISON ==========")

strategy_summary = df.groupby("strategy").agg(
    experiments=("pair_id", "count"),
    correct_types=(
        "conflict_type_correct",
        lambda x: (x == "yes").sum()
    ),
    exact_claims=(
        "claim_correct",
        lambda x: (x == "yes").sum()
    ),
    partial_claims=(
        "claim_correct",
        lambda x: (x == "partial").sum()
    ),
    average_explanation=("explanation_quality", "mean"),
)

print(strategy_summary.round(2).to_string())

# --------------------------------------------------
# 5. Pair-by-pair results
# --------------------------------------------------

print("\n========== PAIR-BY-PAIR RESULTS ==========")

print(
    df[
        [
            "pair_id",
            "strategy",
            "conflict_type_correct",
            "claim_correct",
            "explanation_quality",
        ]
    ].to_string(index=False)
)

print("\nEvaluation completed successfully.")
