# Evidence and provenance

Public Hugging Face card and API metadata examined for the two pinned revisions in README.

## VintageLite
- Source: Qwen2.5-1.5B-Instruct-GGUF FP16 revision 91cad51, per the published model card.
- Derivative SHA-256: ab6a8463765fa5bf904a7aa5e45e9b9b7abde893d70336ca8210b23ed253c913.
- Card reports Q4_K_M calibrated using 7 x 512 token synthetic chunks, llama.cpp b13721, no fine-tuning.
- Card reports 6/8 manually reviewed held-out prompts versus 5/8 plain Q4_K_M; not a general improvement claim. Its cloud benchmark, memory smoke and evaluation artifacts are linked on the card, and are not rerun here.
- Owner-supplied Google Colab transcript, 2026-12-26: 36 prompt tokens, 102 completion tokens, reported prompt eval 30.15 tokens/s, decode 7.40 tokens/s, total 15.059 seconds. The answer defined quantization generally. Hardware and runtime settings are not independently established. This is a user-reported single smoke result, not an independently reproduced benchmark.

## PocketAlert
- Card reports 80 parameters, 1,496-byte JSON, 32 training and 16 held-out instances from distinct fictional template families, no authentic SMS.
- Reported synthetic confusion counts: TP=7, TN=8, FP=0, FN=1. Not real-world accuracy.
- Pinned public trainer specifies lowercased ASCII-word tokenization, binary presence and sigmoid scoring; the new scorer follows that input convention and adds an unknown-word abstention. No weights or dataset are copied into this repository.
- Fixture tests use invented coefficients only.

## New companion test scope
Tests exercise fixture-based score, input validation, abstention, SHA-256, and mocked timing/accounting. They do not establish model quality or independently replicate the card's training, quantization, actual inference, or mobile hardware performance.
