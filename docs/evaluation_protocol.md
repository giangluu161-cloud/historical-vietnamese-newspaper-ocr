# Evaluation notes

Use dataset_split.csv. Select prompts, resolution, preprocessing and repetition filters on the 30 dev pages. Freeze all settings before evaluating the baseline and selected method on the same 20 test pages. Report any previous use of test pages for tuning. Report the exact subset, model revision, input resolution, preprocessing and decoding settings. Compare configurations on identical pages.

The project baseline uses NFC normalization and collapses whitespace with Python split and join. Bracketed annotations remain in the reference. The scores include discrepancies involving editorial markers. WER uses whitespace-delimited tokens. Empty predictions count as deletions. Save raw and post-processed predictions separately and report token-limit failures.

For a separate sensitivity analysis, 36 pages contain no literal [...] marker. Report the distribution within each split before comparing subsets. Do not select test pages based on model performance.
