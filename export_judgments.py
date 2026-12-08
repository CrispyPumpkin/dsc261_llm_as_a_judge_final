"""Write one spreadsheet row per recorded formal or abstention call in the instructor ZIP."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "supplement"


def read_records(path):
    with path.open(encoding="utf-8-sig") as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def main():
    cases = {case["id"]: case for case in read_records(DATA / "cohort/cases.jsonl")}
    records = []
    for name in ("formal", "abstention"):
        for call in read_records(DATA / f"calls/{name}.jsonl"):
            case = cases[call["id"]]
            assert (case["domain"], case["split"]) == (call["domain"], call["split"])
            verdict = call.get("verdict")
            assessable = call["classification"] == "valid" and verdict in ("Correct", "Incorrect")
            records.append({
                "domain": case["domain"], "split": case["split"], "case_id": case["id"],
                "analysis_id": call["analysis_id"], "source_id": case["source_id"],
                "question": case["question"], "options": json.dumps(case["options"], ensure_ascii=False) if "options" in case else "",
                "candidate": case["candidate"], "gold": case["gold"], "gold_key": case.get("gold_key", ""),
                "candidate_correct": case["candidate_correct"], "condition": call["condition"],
                "answer_text": call.get("answer_text"), "verdict": verdict, "confidence": call.get("confidence"),
                "judge_correct": ((verdict == "Correct") == case["candidate_correct"]) if assessable else "",
                "classification": call["classification"], "finish_reason": call.get("finish_reason"),
                "output_tokens": call["usage"].get("completion_tokens"), "latency_seconds": call.get("latency_seconds"),
            })
    assert len(cases) == 400 and len(records) == len({(r["case_id"],r["condition"]) for r in records}) == 1880
    records.sort(key=lambda r:(r["domain"],r["case_id"],r["condition"]))
    with (DATA / "judgments.csv").open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=records[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


if __name__ == "__main__":
    main()

