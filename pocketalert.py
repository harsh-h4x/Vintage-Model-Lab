"""Local-only PocketAlert scorer, not a validated safety detector."""
import argparse
import json
import math
import re
from pathlib import Path

def load_model(path):
    path = Path(path)
    if path.stat().st_size > 65536:
        raise ValueError("Model exceeds 64 KiB")
    model = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(model, dict) or model.get("version") != 1 or model.get("algorithm") != "binary-word logistic regression":
        raise ValueError("Unsupported model")
    v, w, b = (model.get(k) for k in ("vocabulary", "weights", "bias"))
    if not isinstance(v, list) or not isinstance(w, list) or len(v) != len(w) or not 1 <= len(v) <= 1000:
        raise ValueError("Invalid coefficients")
    if any(not isinstance(x, str) or not re.fullmatch("[a-z]+", x) for x in v) or len(set(v)) != len(v):
        raise ValueError("Invalid vocabulary")
    if any(type(x) not in (int,float) or not math.isfinite(x) or abs(x) > 100 for x in [b,*w]):
        raise ValueError("Invalid numerical coefficient")
    return model

def predict(model, text):
    if len(text) > 4096:
        raise ValueError("Text exceeds 4096 characters")
    tokens = set(re.findall("[a-z]+", text.lower()))
    known = tokens.intersection(model["vocabulary"])
    z = model["bias"] + math.fsum(w for v,w in zip(model["vocabulary"],model["weights"]) if v in known)
    score = 1/(1+math.exp(-z)) if z >= 0 else math.exp(z)/(1+math.exp(z))
    return {"pattern_score":score, "known_words":len(known), "abstain":not known,
            "warning":"Educational pattern score only; not a safety verdict."}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--text", required=True, help="Fictional English message description only")
    args=ap.parse_args()
    print(json.dumps(predict(load_model(args.weights),args.text),indent=2))
if __name__=="__main__":
    main()
