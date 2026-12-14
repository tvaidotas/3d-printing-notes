# 02_log-result: record what actually happened

## Inputs
Working:
- `01_check-print/output/<run>/check.md` for the same run (if one exists)
- The owner's description / photos of the result

Reference:
- [`_templates/print-log.md`](../_templates/print-log.md)
- For a failure: [`_shared/troubleshooting/README.md`](../_shared/troubleshooting/README.md) to name the problem

## Process
1. Copy the template to `output/<run>/log.md` (same run id as stage 01; for prints with no check, make a new id).
2. Fill result, what changed vs. the check, what happened, and one-line lesson. Two minutes is enough.
3. Leave `fed_back: false`.

## Output
`02_log-result/output/<run>/log.md`

## Check
`result:` is one of `success | partial | failed` and `## Lesson` is filled (or "none"). The owner confirms the facts.
