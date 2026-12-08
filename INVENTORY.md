# Reading the instructor archive

Open `report/final/final-report.pdf` for the paper and `supplement/judgments.csv` for the observations behind it. The CSV opens in a spreadsheet. Each row is one model call. To compare prompts on the same question, filter by `case_id`. To see only the evaluation sample, filter `split` to `test`.

| Material | Path in the ZIP | Contents |
|---|---|---|
| Original questions | `supplement/source/` | Exact GSM8K and US MedQA source splits used for sampling. Revisions, hashes and licenses are in `data-sources/`. |
| Formal cases | `supplement/cohort/cases.jsonl` | 400 questions with source identifiers, candidates, official answers, labels and splits. |
| Model inputs | `supplement/cohort/judge-inputs.jsonl` | Question, candidate and options as shown to the judge. Prompt wording for each condition is in `data-sources/prompt-templates.json`. |
| Recorded model outputs | `supplement/calls/formal.jsonl`, `supplement/calls/abstention.jsonl` | 1,600 formal calls and 280 optional-abstention calls, including incomplete responses. Each JSON line is one archived call. |
| Joined spreadsheet | `supplement/judgments.csv` | The same 1,880 calls alongside question text, candidate, key, saved reply, parsed grade, confidence and output tokens. |
| Calibration and test analysis | `report/data/`, `report/tables/`, `report/final/` | Frozen rules, scores, test verdicts, tie checks, matched random comparisons and second-pass results. |
| Development runs | `supplement/development/` | Pilot cases and outputs used before selecting the formal cohort. |
| File integrity | `SHA256SUMS.txt` | SHA-256 for every other archived file. |

### Reading a row

`candidate_correct` says whether the supplied answer matches the official key. `verdict` is the grade the model gave that answer. `judge_correct` says whether the grade agrees with the key. A correct rejection of a wrong candidate gives `candidate_correct=False` and `judge_correct=True`. A blank grade or correctness field is missing or unscorable. Keep the `classification` and `finish_reason` columns when filtering incomplete calls.

C1 and C2 have thinking off. C3 and C4 have thinking on. C2 and C4 include a rubric. C5 separately allows abstention. Only C1–C4 have calibration rows. `answer_text` is the saved final response text, including any empty final text. The JSONL files preserve the available response and usage fields in the archived export. They do not contain a network transcript or hidden reasoning. `output_tokens` counts output for the attempted call, including reasoning tokens where reported by the service. Join the spreadsheet to the public test predictions using `analysis_id` (named `case_id` in the prediction file) and `condition`.

### Check the files

Run `python verify_supplement.py` after extracting the full archive. It reconstructs the question selection, checks model-visible inputs and matches saved calls to the analysis records. Run `python replay.py` to rebuild the numerical results; run `python export_judgments.py` to rebuild the CSV from the archived calls. Python 3.12 is sufficient for these commands.

