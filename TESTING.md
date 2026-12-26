# Fixture validation

Executed on Linux, Python 3.12.16, without network calls or model runtime:
- `python -m unittest discover -s tests -v`: 7 tests passed.
- `python pocketalert.py --weights fixtures/toy-weights.json --text "fictional calendar reminder"`: exit 0; pattern_score 0.18242552380635632; known_words 1; abstain false.
- `python vintage_benchmark.py --help`: exit 0.
- No claim of live model inference from this test.
