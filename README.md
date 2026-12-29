# Vintage Model Lab

**[Try the live Vintage Model Evaluation app →](https://harsh-h4x.github.io/demos/research/models/)** — Load the pinned published PocketAlert coefficients or the toy fixture and calculate a local pattern score in the browser. Includes reproducibility links for VintageLite, not browser GGUF inference.

Inference and evaluation scripts for two experimental models published on Hugging Face by Vintageitself. Model weights are distributed in their original model repositories; fixture tests run locally without accounts, APIs, agent execution or live security decisions.

[![Models on Hugging Face](https://img.shields.io/badge/Hugging%20Face-Vintageitself-yellow)](https://huggingface.co/Vintageitself)

| Model | Provenance | Model card |
| --- | --- | --- |
| VintageLite 1.5B IT GGUF | Calibrated Q4_K_M derivative of Qwen2.5-1.5B-Instruct; not trained or fine-tuned by this project | [Pinned revision](https://huggingface.co/Vintageitself/VintageLite-1.5B-IT-GGUF/tree/d1b627d985f61ad85012707e778dac59a91059a2) |
| PocketAlert | Original small binary-word logistic regression model trained from scratch on synthetic English descriptions only | [Pinned revision](https://huggingface.co/Vintageitself/PocketAlert/tree/a0a488c4137017e9fda7b15aa4ac49a61eb82353) |

## Quick start: zero dependencies

Python 3.10+:

```sh
python -m unittest discover -s tests -v
python pocketalert.py --weights fixtures/toy-weights.json --text "fictional calendar reminder"
```

The fixture contains two invented coefficients, not PocketAlert weights. Its results test plumbing, not model accuracy. To run the actual classifier, manually download the published [weights.json](https://huggingface.co/Vintageitself/PocketAlert/blob/a0a488c4137017e9fda7b15aa4ac49a61eb82353/weights.json) and substitute its local path. The scorer uses binary English word presence, stable logistic sigmoid, and abstains on completely unfamiliar wording. Not a scam detector or safety verdict. Do not supply real messages or personal information.

GitHub Actions runs the fixture unit tests and the actual scorer command on Windows and Linux with Python 3.10 and 3.12. It deliberately does not download large model weights.

## Local VintageLite inference benchmark (optional)

Download the published [GGUF](https://huggingface.co/Vintageitself/VintageLite-1.5B-IT-GGUF/blob/d1b627d985f61ad85012707e778dac59a91059a2/VintageLite-1.5B-Q4_K_M.gguf) (1,117,327,488 bytes). The benchmark verifies its published SHA-256 before importing the runtime. A fresh venv is recommended.

```sh
python -m pip install llama-cpp-python
python vintage_benchmark.py --model VintageLite-1.5B-Q4_K_M.gguf --threads 4 --context 512
```

This measures wall-clock end-to-end generation (including prompt evaluation and response handling) on three fixed synthetic tasks; it is not directly comparable to decode-only speed. CPU only; greedy decoding, 64 generated tokens per task. It prints runtime, hardware platform, settings and outputs for human inspection. Actual memory and speed vary. This repository's tests mock the runtime and verify hashing and accounting; they do not run the 1.12 GB model. See [evidence record](EVIDENCE.md).

## Limitations and licensing

VintageLite's card reports Apache-2.0 and credits Qwen/Alibaba Cloud; upstream [model card](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) and [llama.cpp](https://github.com/ggml-org/llama.cpp) retain their own licenses. PocketAlert's card does not declare an artifact license; don't assume permission to redistribute its weights. Only original companion source and toy fixtures are included. No claim of production readiness, phone performance, real-world security accuracy, independent training of the Qwen derivative or affiliation with upstream providers.

## Verified local terminal demo

Toy weights produce a pattern score for known fixture wording and abstain on unfamiliar wording. Seven fixture tests pass. These are not results from the published model weights or a GPU/CPU benchmark.

![Actual captured terminal output rendered for readability](assets/terminal-demo.png)

[Silent animated transcript replay](assets/terminal-demo.gif) · [Exact command transcript](assets/terminal-demo.txt)

The PNG and GIF are rendered from a real Linux/Python execution on synthetic examples, not a native screen recording. No network or external credentials were used.
