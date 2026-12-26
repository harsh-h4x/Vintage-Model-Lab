"""Measure local GGUF inference using benign, synthetic prompts; no network or agent actions."""
import argparse
import hashlib
import json
import platform
import time
from pathlib import Path

PUBLISHED_SHA256 = "ab6a8463765fa5bf904a7aa5e45e9b9b7abde893d70336ca8210b23ed253c913"
PROMPTS = [
    "Explain why software version numbers matter in two sentences.",
    "What is data quantization? Use simple language.",
    "List two advantages of checking a document's checksum.",
]

def sha256(path):
    with Path(path).open("rb") as f:
        digest=hashlib.sha256()
        for chunk in iter(lambda:f.read(1024*1024),b""):
            digest.update(chunk)
    return digest.hexdigest()

def benchmark(engine,prompts=PROMPTS, repeats=1, max_tokens=64, clock=time.perf_counter):
    results=[]
    for _ in range(repeats):
        for prompt in prompts:
            before=clock()
            response=engine.create_chat_completion(messages=[{"role":"user","content":prompt}],temperature=0,max_tokens=max_tokens)
            seconds=clock()-before
            usage=response["usage"]
            tokens=usage["completion_tokens"]
            results.append({"prompt":prompt,"output":response["choices"][0]["message"]["content"],
                "prompt_tokens":usage["prompt_tokens"],"completion_tokens":tokens,
                "wall_seconds":seconds,"end_to_end_tokens_per_second":tokens/seconds if seconds>0 else None})
    return results

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",required=True)
    p.add_argument("--threads",type=int,default=4,choices=range(1,17),metavar="1..16")
    p.add_argument("--context",type=int,default=512,choices=[512,1024,2048])
    p.add_argument("--repeats",type=int,default=1,choices=range(1,4))
    args=p.parse_args()
    digest=sha256(args.model)
    if digest!=PUBLISHED_SHA256:
        p.error("SHA-256 does not match the pinned public GGUF artifact")
    import llama_cpp
    start=time.perf_counter()
    engine=llama_cpp.Llama(model_path=args.model,n_ctx=args.context,n_threads=args.threads,n_gpu_layers=0,verbose=False)
    load_seconds=time.perf_counter()-start
    try:
        print(json.dumps({"measured":True,"platform":platform.platform(),"runtime":llama_cpp.__version__,
            "model_sha256":digest,"threads":args.threads,"context":args.context,
            "load_seconds":load_seconds,"results":benchmark(engine,repeats=args.repeats)},indent=2))
    finally:
        engine.close()
if __name__=="__main__":
    main()
