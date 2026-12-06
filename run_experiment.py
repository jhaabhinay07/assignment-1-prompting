
import json
import time
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
MODEL = "qwen2.5:1.5b"
API_URL = "http://localhost:11434/api/generate"

INPUT_DIR = ROOT / "inputs"
PROMPT_DIR = ROOT / "prompts"
OUTPUT_DIR = ROOT / "results_ollama"

ALLOWED_TYPES = {
    "contradictory_results",
    "methodological_disagreement",
    "replication_failure",
    "definition_scope_mismatch",
    "effect_size_disagreement",
    "outdated_information"
}

REQUIRED_KEYS = {
    "conflicting_claim",
    "conflict_type",
    "explanation"
}


def call_ollama(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 700,
            "num_ctx": 8192
        }
    }

    request = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    start = time.time()

    with urllib.request.urlopen(request, timeout=900) as response:
        data = json.loads(response.read().decode("utf-8"))

    elapsed = time.time() - start
    result = json.loads(data["response"])

    if not isinstance(result, dict):
        raise ValueError("Model did not return a JSON object.")

    if set(result.keys()) != REQUIRED_KEYS:
        raise ValueError(
            f"Incorrect JSON fields: {list(result.keys())}"
        )

    for key in REQUIRED_KEYS:
        if not isinstance(result[key], str) or not result[key].strip():
            raise ValueError(f"Invalid or empty field: {key}")

    if result["conflict_type"] not in ALLOWED_TYPES:
        raise ValueError(
            f"Invalid conflict type: {result['conflict_type']}"
        )

    return result, elapsed


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    run_metadata = {
        "model": MODEL,
        "temperature": 0,
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "runs": []
    }

    jobs = []

    for pair_number in range(1, 4):
        pair_name = f"pair{pair_number}"

        input_path = INPUT_DIR / f"{pair_name}.txt"
        if not input_path.exists():
            raise FileNotFoundError(f"Missing input: {input_path}")

        paper_text = input_path.read_text(encoding="utf-8-sig").strip()

        if not paper_text:
            raise ValueError(f"Empty input: {input_path}")

        for strategy in [
            "strategy1_direct",
            "strategy2_structured"
        ]:
            prompt_path = PROMPT_DIR / f"{strategy}.txt"

            if not prompt_path.exists():
                raise FileNotFoundError(
                    f"Missing prompt: {prompt_path}"
                )

            template = prompt_path.read_text(
                encoding="utf-8-sig"
            )

            if "[PASTE THE TWO PAPER ABSTRACTS HERE]" in template:
                prompt = template.replace(
                    "[PASTE THE TWO PAPER ABSTRACTS HERE]",
                    paper_text
                )
            elif "{{PAPER_TEXT}}" in template:
                prompt = template.replace(
                    "{{PAPER_TEXT}}",
                    paper_text
                )
            else:
                prompt = template + "\n\nPAPER ABSTRACTS:\n\n" + paper_text

            jobs.append((pair_name, strategy, prompt))

    print(f"Running {len(jobs)} experiments using {MODEL}.\n")

    for number, (pair, strategy, prompt) in enumerate(jobs, 1):
        output_name = f"{strategy}_{pair}.json"
        output_path = OUTPUT_DIR / output_name

        print(f"[{number}/6] {strategy} - {pair}")

        try:
            result, elapsed = call_ollama(prompt)

            output_path.write_text(
                json.dumps(result, indent=2, ensure_ascii=False),
                encoding="utf-8"
            )

            run_metadata["runs"].append({
                "pair": pair,
                "strategy": strategy,
                "status": "success",
                "time_seconds": round(elapsed, 2),
                "output": output_name
            })

            print(f"Saved: {output_name} ({elapsed:.1f} seconds)\n")

        except Exception as error:
            run_metadata["runs"].append({
                "pair": pair,
                "strategy": strategy,
                "status": "failed",
                "error": str(error)
            })

            print(f"ERROR: {error}\n")

    run_metadata["finished_utc"] = datetime.now(
        timezone.utc
    ).isoformat()

    (OUTPUT_DIR / "run_metadata.json").write_text(
        json.dumps(run_metadata, indent=2),
        encoding="utf-8"
    )

    successful = sum(
        item["status"] == "success"
        for item in run_metadata["runs"]
    )

    print("=" * 50)
    print(f"Successful experiments: {successful}/6")
    print(f"Results folder: {OUTPUT_DIR}")

    if successful == 6:
        print("All six experiments completed successfully.")
    else:
        print("Some experiments failed. Check the errors above.")


if __name__ == "__main__":
    main()
