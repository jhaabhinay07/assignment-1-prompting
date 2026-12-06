
import json
from pathlib import Path

# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results_ollama"

PAIRS = ["pair1", "pair2", "pair3"]

STRATEGIES = [
    "strategy1_direct",
    "strategy2_structured"
]

EXPECTED_KEYS = {
    "conflicting_claim",
    "conflict_type",
    "explanation"
}

ALLOWED_CONFLICT_TYPES = {
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
}

# --------------------------------------------------
# Validate experiment outputs
# --------------------------------------------------

print("\n========== OLLAMA RESULTS VALIDATION ==========\n")

if not RESULTS_DIR.exists():
    raise FileNotFoundError(
        f"Results folder not found: {RESULTS_DIR}"
    )

passed = 0
failed = 0

for strategy in STRATEGIES:
    for pair in PAIRS:

        filename = f"{strategy}_{pair}.json"
        filepath = RESULTS_DIR / filename

        print(f"Checking: {filename}")

        try:
            if not filepath.exists():
                raise FileNotFoundError("File does not exist.")

            with open(filepath, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("JSON root must be an object.")

            actual_keys = set(data.keys())

            if actual_keys != EXPECTED_KEYS:
                raise ValueError(
                    f"Incorrect JSON fields: {actual_keys}"
                )

            for key in EXPECTED_KEYS:
                if not isinstance(data[key], str) or not data[key].strip():
                    raise ValueError(
                        f"Field '{key}' must contain non-empty text."
                    )

            if data["conflict_type"] not in ALLOWED_CONFLICT_TYPES:
                raise ValueError(
                    f"Invalid conflict type: {data['conflict_type']}"
                )

            print("  PASS")
            passed += 1

        except Exception as error:
            print(f"  FAIL: {error}")
            failed += 1

# --------------------------------------------------
# Final summary
# --------------------------------------------------

print("\n================================================")
print("FINAL OLLAMA VALIDATION SUMMARY")
print("================================================")

print(f"Valid JSON outputs: {passed}/6")
print(f"Invalid JSON outputs: {failed}/6")

if passed == 6 and failed == 0:
    print("\nSUCCESS: All six Ollama outputs passed validation.")
else:
    print("\nWARNING: Some outputs need correction.")

print("================================================")
