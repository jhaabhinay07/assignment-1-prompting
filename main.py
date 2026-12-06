
import json
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).parent
DATA_DIR = PROJECT_DIR / "data"
INPUT_DIR = PROJECT_DIR / "inputs"


# --------------------------------------------------
# 2. FILES USED IN THE ASSIGNMENT
# --------------------------------------------------

JSON_FILES = [
    "pair1_attention.json",
    "pair2_batchnorm.json",
    "pair3_tabular.json"
]

INPUT_FILES = [
    "pair1.txt",
    "pair2.txt",
    "pair3.txt"
]


# --------------------------------------------------
# 3. REQUIRED GOLD-LABEL FIELDS
# --------------------------------------------------

REQUIRED_FIELDS = [
    "pair_id",
    "domain",
    "paper_a",
    "paper_b",
    "conflicting_claim",
    "conflict_type",
    "evidence_a",
    "evidence_b",
    "explanation"
]

PAPER_FIELDS = [
    "title",
    "authors",
    "year",
    "doi_or_url"
]

ALLOWED_CONFLICT_TYPES = [
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
]


# --------------------------------------------------
# 4. VALIDATE GOLD-LABEL JSON FILES
# --------------------------------------------------

def validate_json(filename):

    file_path = DATA_DIR / filename

    print(f"\nChecking JSON: {filename}")

    if not file_path.exists():
        print("ERROR: File not found!")
        return False

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError as error:
        print("ERROR: Invalid JSON:", error)
        return False

    if not isinstance(data, dict):
        print("ERROR: JSON must contain an object.")
        return False

    missing_fields = [
        field for field in REQUIRED_FIELDS
        if field not in data
    ]

    if missing_fields:
        print("ERROR: Missing fields:", missing_fields)
        return False

    for paper_name in ["paper_a", "paper_b"]:

        paper = data[paper_name]

        if not isinstance(paper, dict):
            print(f"ERROR: {paper_name} must be an object.")
            return False

        missing_paper_fields = [
            field for field in PAPER_FIELDS
            if field not in paper
        ]

        if missing_paper_fields:
            print(
                f"ERROR: {paper_name} is missing:",
                missing_paper_fields
            )
            return False

    if data["conflict_type"] not in ALLOWED_CONFLICT_TYPES:
        print("ERROR: Invalid conflict type!")
        return False

    print("JSON structure: VALID")
    print("Pair ID:", data["pair_id"])
    print("Conflict type:", data["conflict_type"])

    return True


# --------------------------------------------------
# 5. READ AND VALIDATE PAPER INPUT FILES
# --------------------------------------------------

def validate_input(filename):

    file_path = INPUT_DIR / filename

    print(f"\nChecking paper input: {filename}")

    if not file_path.exists():
        print("ERROR: Input file not found!")
        return False

    try:
        content = file_path.read_text(encoding="utf-8")

    except OSError as error:
        print("ERROR: Cannot read file:", error)
        return False

    # Check that both paper sections exist
    required_markers = [
        "PAPER A",
        "PAPER B"
    ]

    for marker in required_markers:
        if marker not in content:
            print(f"ERROR: Missing section: {marker}")
            return False

    # Check that there are two abstract sections
    abstract_count = content.count("ABSTRACT:")

    if abstract_count != 2:
        print("ERROR: Expected two ABSTRACT sections.")
        return False

    # Check that placeholders have been replaced
    if "[PASTE THE ORIGINAL ABSTRACT" in content:
        print("ERROR: An abstract placeholder remains.")
        return False

    # Check that both abstracts contain actual text
    sections = content.split("ABSTRACT:")

    abstract_a = sections[1].split("PAPER B")[0].strip()
    abstract_b = sections[2].strip()

    if len(abstract_a) < 100:
        print("ERROR: Paper A abstract looks too short.")
        return False

    if len(abstract_b) < 100:
        print("ERROR: Paper B abstract looks too short.")
        return False

    print("Paper A abstract: PRESENT")
    print("Paper B abstract: PRESENT")
    print("Total characters:", len(content))

    return True


# --------------------------------------------------
# 6. MAIN PROGRAM
# --------------------------------------------------

def main():

    print("=" * 55)
    print("SCIENTIFIC CONFLICT DETECTION")
    print("PROJECT FILE VALIDATION")
    print("=" * 55)

    json_success = 0
    input_success = 0

    print("\nPART A: GOLD-LABEL JSON FILES")

    for filename in JSON_FILES:
        if validate_json(filename):
            json_success += 1

    print("\nPART B: PAPER ABSTRACT INPUT FILES")

    for filename in INPUT_FILES:
        if validate_input(filename):
            input_success += 1

    print("\n" + "=" * 55)
    print("FINAL VALIDATION SUMMARY")
    print("=" * 55)

    print(
        f"Gold-label JSON files: "
        f"{json_success}/{len(JSON_FILES)} valid"
    )

    print(
        f"Paper input files: "
        f"{input_success}/{len(INPUT_FILES)} valid"
    )

    if (
        json_success == len(JSON_FILES)
        and input_success == len(INPUT_FILES)
    ):
        print("\nSUCCESS: All six files passed basic validation.")

    else:
        print("\nSome files need correction. Check the errors above.")


if __name__ == "__main__":
    main()
