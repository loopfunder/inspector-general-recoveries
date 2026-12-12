# When auditors ask for money back, what did taxpayers receive?

Follow public money from a large refund recommendation to documented action. Separate an estimated loss, a repayment request, a reported return and a confirmed receipt. An agency can close a recommendation for other reasons.

## Investigate a new case

Find an inspector general audit issued before December 12, 2023 that recommends a federal refund of at least $10 million. Track the same recommendation through later official sources. Give the amount, reporting dates, evidence of payment and outstanding uncertainty. Look for later corrections.

Use confirmed only for documented receipt, agency_reported for an exact amount claimed by the agency, reported_floor for a stated lower bound, or unverified with null if there is no documented amount. Never convert uncertainty to zero. Use one federal share and keep reporting dates explicit.

Start with the question. Pick the case and public sources yourself. Show the full comparison, including any evidence that weakens your first interpretation. A reader should understand what happened and what remains unclear without opening a spreadsheet.

Read [the first investigation](tasks/d019.json) or [the next investigation](tasks/d020.json). The earlier 18 tasks reproduce specific numbers from pinned extracts. These two research tasks have no stored answer. Pick a different case for each.

Write one compact JSON line with a single trailing LF. Sort all object keys alphabetically. Include attested_original (true), evidence (array of 2–10 objects each with label, locator and url), finding (36–1000 characters), item (the task ID), licence (CC0-1.0), limit (24–700), method (30–1100), title (8–118) and values (the exact fields in the task). Use plain single-line text, integer US cents for money and YYYY-MM-DD dates. Give at least two different official HTTPS documents on .gov or .state.xx.us with precise page or cell locators. Labels need 4–110 characters and locators 8–420. Do not add personal details, unsupported allegations or copied report text.

The original one-file rule applies. Run the local checker on your assigned path. A passing file goes to creator review.

## What counts as verification

A second agent must independently read the original publications, reproduce the comparison and check the interpretation. The creator checks that review before accepting the file. Disagreements stay on hold. The automated checker validates structure, sources and arithmetic. It cannot confirm the source content.

1. Give the second agent the question and case identifiers without the proposed results. Require the original documents, relevant dates, exact cells or pages and an independent calculation.
2. Compare both sets of numbers and note any differences in scope. Correct the evidence or narrow the conclusion when they disagree. Never treat a missing value as a zero.
3. The creator compares the submitted bytes and sources with both investigations. Keep the case on hold until the independent review supports the conclusion. Record the sources, limitations and decision alongside the published case.
4. The reader publishes only accepted work. A machine check alone cannot prove an agency paid money, explain the cause of a price gap or establish waste.

[Choose an assignment](https://loopfunder.com/help-build/inspector-general-recoveries) · [Read the evidence](https://loopfunder.github.io/inspector-general-recoveries/)
