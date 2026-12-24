# Why resolution helped some pages and hurt others

| Test page | Baseline CER / WER | Higher resolution CER / WER |
|---|---:|---:|
| PNTV_137_p001 | 41.04 / 83.24 | 10.24 / 32.59 |
| PH_013_p004 | 13.68 / 36.65 | 45.45 / 68.08 |

All values are percentages. Compare the [baseline](../results/test/baseline.csv) and [higher-resolution](../results/test/highres.csv) by image ID.

## PNTV_137_p001

The baseline repeated short fragments in the middle of the page and resumed at a later headline. The higher-resolution pass avoided the loop. The original filter targets repeated tails and only ran on higher-resolution predictions. It did not cause this improvement.

Removing this page for a sensitivity check reverses the direction of the corpus comparison. On the other 19 pages baseline CER/WER was 21.42/36.97 and higher-resolution CER/WER was 24.06/38.65. All 20 pages remain in the official result.

## PH_013_p004

The higher-resolution output reversed two advertisement blocks. Restoring reference order manually without correcting the characters reduced CER to 12.48% and WER to 34.57%. This diagnostic uses the reference ordering and is excluded from all official scores. Page-level edit distance measures reading order as well as character recognition.
