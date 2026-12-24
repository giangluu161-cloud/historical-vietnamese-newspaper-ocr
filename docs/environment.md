# Runtime environments

Each notebook is self-contained and downloads the required Parquet split from [dataset revision 4827699](https://huggingface.co/datasets/GiangLuu/historical-vietnamese-newspaper-ocr/tree/4827699d959555da14e7bce01da5ccf5cb237582). Only the output directory requires write access. Open one notebook at a time in a fresh Google Colab runtime.

| Notebook family | Runtime and dependencies |
|---|---|
| Test, Qwen3 development and experiments | Colab GPU, CUDA-enabled PyTorch, Transformers 4.57.6, bitsandbytes NF4 and Accelerate. The installation cell is authoritative. |
| Qwen2.5 | Colab GPU, Transformers 4.57.1 and PyTorch in FP16. |
| Tesseract | CPU, Tesseract with Vietnamese language data, OEM 1, PSM 3. |
| PaddleOCR | GPU, PaddlePaddle 3.2.0 CUDA 12.6 build, PaddleOCR and PaddleX 3.3.0. Availability depends on the runtime Python and CUDA versions. |

The root requirements file covers the main Qwen3 notebook on an existing CUDA-enabled Colab environment. Other notebooks specify their own dependencies. Avoid combining different Transformers versions in one environment. The score checker needs only Python.

Development results are written under `MyDrive/Under-Resourced Languages/04_Results_DEV/Reruns/`. Column segmentation uses the saved boxes by default to reproduce the original 21 split pages. Recomputing regions can change the layout. The pilot selects 13 fixed development IDs. The five preprocessing variants run independently and may take substantially longer than a single baseline.

For the final run, the model revision is pinned in the notebook and configuration. Deterministic decoding uses a 16,384-token limit, a repetition penalty of 1.05 and a no-repeat n-gram size of 15. Keep the final prompt and resolution limits fixed.
