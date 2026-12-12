# Reproducing the comparisons

Read DODIG-2024-092 Table 4 on PDF pages 18–19 and Table 5 on page 20. Remove spaces inside report IDs. Left join monetary results to the status table. Multiply millions by 1,000,000 for the extract. Footnote 3 is already in dollars. Preserve withheld and absent amounts as text. Reconcile dashes against each recommendation total. Keep the March and May 2024 snapshots separate. Run python3 reproduce/extract.py with pypdf and openpyxl installed and the PDF at sources/oig.pdf to create evidence/defense.csv. Compare that file with evidence/reports.csv.

Read PDF pages 22 and 55 for the refund and request wording, and the later Fall 2025 report on page 72 for demand letters. These narrative facts and published totals require a direct document check. The table alone cannot establish a receipt. Dollar values are transcribed at source precision even where the output uses integer cents.

Each task includes the official URL, page or sheet and a SHA-256 where a complete binary was available. Source links can change. Check the date and version before using a replacement file. The evidence file and task are separately pinned in desk/checks.json. If the published evidence conflicts, open a repository issue and leave the case for review. Never infer a zero from an omitted value.
