from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent

def run(cmd):
    print("\n$", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT, check=True)

# Corpus preparation is intentionally not automatic: the user must choose/document
# a real corpus source. Once corpus files exist, the rest is reproducible.
processed = ROOT / "partA" / "corpus" / "processed"
needed = [processed / f"{x}_eval.txt" for x in ("eng","hin","kan","tam")]
if not all(p.exists() for p in needed):
    raise SystemExit(
        "Real Part A corpus not prepared. Run prepare_corpus.py first; see README.md."
    )

run([sys.executable, "partA/scripts/run_original.py"])
run([sys.executable, "partA/scripts/run_audit_experiments.py"])
run([
    sys.executable, "partA/scripts/run_corrected_analysis.py",
    "--tokenizer-a", "tiktoken:gpt2",
    "--tokenizer-b", "hf:xlm-roberta-base",
])
run([sys.executable, "partA/scripts/build_reports.py"])
run([sys.executable, "partB/analyze_bench.py"])
print("\nWorkflow complete.")
