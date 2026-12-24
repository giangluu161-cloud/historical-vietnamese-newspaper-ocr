# Historical Vietnamese Newspaper OCR

How well can OCR systems read multi-column Vietnamese newspapers from 1929–1936? We compared four pretrained systems on 30 development pages and evaluated Qwen3-VL-4B NF4 on 20 held-out pages. Raising the image resolution limit reduced corpus CER by **2.25 percentage points** and WER by **5.83 points**. The gain was concentrated on one page.

[Dataset on Hugging Face](https://huggingface.co/datasets/GiangLuu/historical-vietnamese-newspaper-ocr) · [Final notebook](notebooks/test/Qwen_test20_Colab.ipynb) · [Test scores](results/test/comparison_test.csv) · [Error analysis](docs/error_analysis.md)

## Quick demo

Two executed notebooks with saved outputs are available
for inspecting the dataset and evaluation results without
running OCR inference or requiring a GPU.

| Notebook | Description |
|---|---|
| [Dataset demo](notebooks/dataset_demo.ipynb) | Load the dataset from Hugging Face, verify all 50 image–transcription pairs and preview a sample. |
| [Results demo](notebooks/results_demo.ipynb) | Recompute CER and WER from saved edit counts, visualize the results and examine the sensitivity to one influential page. |

Both notebooks include saved outputs and can be viewed
directly on GitHub.

## Reproduce the results

### Check the recorded scores on CPU

From the repository root, run the following command with Python 3.10 or later. It uses only the standard library.

```bash
python scripts/verify_results.py
```

The check validates page IDs and recomputes percentages from saved edit counts. It covers the four baselines, five image transformations, segmentation, the 13-page pilot and the final comparison. It prints `All checks passed.` on success. This check does not perform OCR.

### Run OCR in Google Colab

1. Download the [test notebook](notebooks/test/Qwen_test20_Colab.ipynb) using **Download raw file**. Open [Colab](https://colab.research.google.com/) and select **File → Upload notebook**.
2. Select a fresh GPU runtime, preferably a T4, and run the cells in order. The first code cell installs dependencies. Mount your own Google Drive when prompted to store predictions and resume interrupted runs.
3. The notebook downloads the pinned test split and model weights. No shared project folder or manually prepared ZIP is needed. It verifies the dataset file and page IDs before inference.
4. Open `MyDrive/Under-Resourced Languages/05_Results_TEST/Reruns/Qwen_HF/comparison_test.csv`. Use the same account and library versions to resume. Use an empty output directory for an independent run.

The [recorded configuration](config/qwen3_test.json) includes the prompt, model revision, decoding settings and observed library versions. GPU kernels and software versions can change predictions. [Environment notes](docs/environment.md) cover the other notebooks.

## Dataset and protocol

The [manifest](data/dataset_manifest.csv) identifies 25 pages each from *Phong Hóa* and *Phụ Nữ Tân Văn*. Each newspaper contributes 15 development and 10 test pages. The [split](data/dataset_split.csv) is fixed. The team used development data for selection and did not fine-tune the models.

The [annotation guidelines](docs/annotation_guidelines.md) preserve historical spelling, punctuation and diacritics. The [scoring protocol](docs/evaluation_protocol.md) uses Unicode NFC and collapsed whitespace. CER and WER here pool edits across reference characters and whitespace-delimited tokens respectively. Lower values are better. The CSV summaries also report page averages where available.

## Model selection on 30 development pages

| Baseline notebook | CER (%) | WER (%) |
|---|---:|---:|
| [Tesseract Vietnamese](notebooks/dev/run_tesseract.ipynb) | 30.26 | 47.30 |
| [PaddleOCR Latin](notebooks/dev/run_paddleocr.ipynb) | 68.98 | 96.14 |
| [Qwen2.5-VL-3B](notebooks/dev/run_qwen25.ipynb) | 74.84 | 73.71 |
| [Qwen3-VL-4B NF4](notebooks/dev/run_qwen3_vl_4b_nf4.ipynb) | **17.08** | **32.32** |

Qwen3 had the lowest error rates in these configurations. [Baseline scores](results/dev/dev_baselines_verified.csv) use the identifier `qwen` for Qwen2.5.

## Development experiments

| Experiment | Sample | Finding |
|---|---|---|
| [Preprocessing](notebooks/dev/run_formatting_experiments.ipynb) | 30 pages | None of the [five transformations](results/dev/preprocessing.csv) improved both corpus metrics. |
| [Column segmentation](notebooks/dev/Qwen_auto_dev30_v2_Drive.ipynb) | 30 pages, 21 split | CER rose from 17.06% to 21.61% and WER from 32.32% to 35.94%. The [paired full-page run](results/dev/column_summary.csv) differs slightly from the independent baseline above. |
| [Resolution and repetition filtering](notebooks/dev/Qwen_highres_DEV13.ipynb) | 13 large pages | [Baseline, raw and filtered results](results/dev/resolution_pilot.csv) were 19.00%, 39.10% and 15.47% CER, with 33.74%, 52.18% and 29.69% WER. |

The pilot completed 13 of 14 eligible pages before the GPU quota ran out. All three conditions use the same 13 pages. A long repetition on PH_078_p013 inflated the raw score. The pilot cannot be compared directly with the full development sample.

## Final comparison on 20 test pages

| Qwen3 NF4 configuration | CER (%) | WER (%) | Macro CER (%) | Macro WER (%) |
|---|---:|---:|---:|---:|
| Baseline, 4.19 MP cap | 24.29 | 43.61 | 18.53 | 34.85 |
| Higher resolution, 6.29 MP cap | **22.04** | **37.78** | **18.34** | **33.00** |

The filter changed no test predictions. Five pages improved, five worsened and ten retained the baseline because they fit the original limit. The result does not establish a consistent benefit across layouts.

## Sources and permissions

We thank Huỳnh Chiếu Đẳng of *Quán Ven Đường – Kho Sách Xưa* for preserving the newspapers and granting permission for non-commercial use, adaptation and redistribution within the rights he controls. See the [dataset rights statement](https://huggingface.co/datasets/GiangLuu/historical-vietnamese-newspaper-ocr/blob/main/RIGHTS.md). The dataset's CC BY-NC 4.0 notice covers eligible project contributions. Third-party rights may apply. This repository contains no page scans, full reference transcripts or model weights. No separate software license has been assigned.
