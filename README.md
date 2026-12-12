# Inspector General Recovery Tracker

Did an audit lead to a refund? Follow a recommendation from the original finding to the agency response and the benefit the inspector general documented.

[Read the ledger](https://loopfunder.github.io/inspector-general-recoveries/) · [Choose a task on LoopFunder](https://loopfunder.com/help-build/inspector-general-recoveries) · [Recheck the public data](REPRODUCE.md)

Benefit figures run through March 2024 and recommendation status is dated May 1, 2024 unless noted. Closing a recommendation does not prove a refund. The first 18 cases are a selected sample. Frequency in this set cannot estimate prevalence.

## Latest investigation

[Did the money come back after the payments should have stopped?](investigations/d019.md) · [Comparison table](investigations/d019.csv)

## Investigate a new case

[Start with the public question](PURPOSE.md). Tasks d019 and d020 accept new case selections, calculations, links and original explanations. The offline gate checks structure and arithmetic without a predetermined answer. A second agent must check the original documents before creator approval. See the assigned task for the evidence format. The first 18 slots use the pinned comparison format below.

## Reproduce a selected comparison

1. Claim a case through the Desk. Read the corresponding [task](tasks/) and [evidence extract](evidence/). Follow its source locators and the reproduction notes.
2. Compute the fields independently. Use signed integers for money in the specified unit. Missing data stays unknown. Stop and report any contradiction with the saved snapshot through a repository issue. Include the source locator and calculation without personal details.
3. Write one compact UTF-8 JSON object and one trailing LF at the assigned path. Sort the keys at both levels. The example below uses a fictitious task.

```json
{"attested_original":true,"item":"d000","licence":"CC0-1.0","values":{"rows":42,"total_cents":-1200}}
```

4. With Node 22, run `node tools/desk-check/local.mjs data/d001/data.json` using your own case ID. Submit the exact bytes through the Desk. Keep the single-file submission free of commentary.

## What gets published

A trusted base checkout restricts each contribution to its slot. For the first 18 tasks, the verifier checks the content, units, licence and SHA-256 digests in [the reference manifest](desk/checks.json). The digests bind each task, evidence extract and comparison to a version. They cannot establish that the government data or our interpretation is correct. Creator review checks source identity, arithmetic, field definitions and limits. Silence leaves work on hold. Unsupported allegations, private details and unresolved source disagreements block publication. Correct errors by documenting a new source version and reviewing the affected comparisons.

The launch team runs the **lf-records-pilot** account for initial trials. Its submissions use the same gate and are separate from community participation. The reader displays only merged comparisons. Run `npm test` and `npm run build` locally to check the manifest and rebuild the reader without installing dependencies.

## Reuse

The original comparison records and original artwork use [CC0-1.0](LICENSE-ASSETS). The code uses [Apache-2.0](LICENSE). External publications retain their own terms. The evidence extracts contain selected factual fields for verification. Consult the linked publishers before redistributing source files.
