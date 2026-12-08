# Can a language-model judge identify its own grading errors?

**[Final report](report/final/final-report.pdf)** · [Midterm report](report/midpoint-update.pdf) · [Presentation slides](presentation/DSC261_Final_Presentation.pdf)

We asked a local language model to grade a candidate answer and say how sure it was of its verdict. If a grader assigns high confidence to a wrong grade, a review policy based on that score may let the error pass.

**What we tested.** We constructed one candidate for each of 200 GSM8K math questions and 200 US MedQA exam questions. Half the candidates in each split were correct. The judge saw the question, candidate and answer options where applicable. We kept the official key for evaluation. Each domain contributed 60 cases to set the selection rules and 140 to test them. The same model, served as `qwen3.8-27b`, graded every candidate with thinking on or off and with or without a rubric.

**What we found.** When allowed to abstain, the judge graded all 280 test cases and made 63 errors. We then asked whether its confidence could tell us which grades to review. At the 75% retention target, 54 medical grades went to review. They contained 13 of the 21 errors, compared with 8.1 expected from choosing 54 at random. On math, 136 of 140 plain-prompt grades received maximum confidence. Which tied grades we kept explained most of the apparent benefit.

The final report follows those same cases through a second pass. For the 54 medical referrals, using saved thinking-enabled judgments raised the number correct from 119 to 129. Same-size random review averaged 125.2 correct, with a central 95% range of 121–129. Confidence-guided review also used 37% more output tokens than random review on average.

| To inspect | Open |
|---|---|
| Source datasets, sampling rules, model and prompts | [Study design](data-sources/) |
| Recorded decisions, calibration scores and selection rules | [Analysis inputs](report/data/) |
| Code for calibration, confidence selection, paired review and token counts | [Analysis scripts](analysis/) |
| Confidence selection and matched random results | [Retained error rates](report/coverage-results.csv) |
| Second-pass gains, losses and random ranges | [Paired results](report/final/paired-results.csv) |
| Output tokens for each review policy | [Token totals](report/final/output-token-summary.csv) |
| Original question text, candidate answers and saved model replies | [Instructor ZIP guide](INVENTORY.md) |

### Recalculate the results

From the repository root, run `python replay.py` with Python 3.12. It rebuilds the numerical tables from the saved observations using the standard library. No model connection is needed. To recreate the PDFs, install the packages in [requirements-report.txt](report/requirements-report.txt) and a TeX distribution with `pdflatex`, the ACM fonts and their dependencies, then run `python replay.py --pdf`.

The instructor ZIP contains the reports, analysis files and a supplement with the original data and outputs. Open `supplement/judgments.csv` to read the question, candidate and model response together. From the extracted ZIP root, run `python verify_supplement.py` to check the cohort and calls and `python export_judgments.py` to regenerate that spreadsheet. New inference would require access to the locally served model.

