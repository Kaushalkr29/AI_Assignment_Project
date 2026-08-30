from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "starter_kit" / "bench" / "bench_log.csv"
OUT = ROOT / "partB" / "results"
PLOTS = OUT / "plots"
OUT.mkdir(parents=True, exist_ok=True)
PLOTS.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(CSV)

df["generated_tokens_total"] = df["num_requests"] * df["gen_len"]
df["input_tokens_total"] = df["num_requests"] * df["prompt_len"]
df["total_tokens_total"] = df["generated_tokens_total"] + df["input_tokens_total"]
df["generation_goodput_tok_s"] = df["generated_tokens_total"] / df["wall_clock_s"]
df["total_token_rate_tok_s"] = df["total_tokens_total"] / df["wall_clock_s"]
df["reported_generated_fraction"] = df["gen_len"] / (df["prompt_len"] + df["gen_len"])
df["goodput_from_reported"] = df["reported_tok_s"] * df["reported_generated_fraction"]
df["goodput_method_delta"] = df["generation_goodput_tok_s"] - df["goodput_from_reported"]

df.to_csv(OUT/"derived_metrics.csv", index=False)

long_df = df[df["prompt_len"] == 3584]
plt.figure(figsize=(8,5))
plt.plot(long_df["batch_size"], long_df["reported_tok_s"], marker="o", label="reported throughput")
plt.plot(long_df["batch_size"], long_df["generation_goodput_tok_s"], marker="o", label="generation goodput")
plt.xlabel("Batch size")
plt.ylabel("Tokens / second")
plt.title("Long-context throughput and goodput")
plt.legend()
plt.tight_layout()
plt.savefig(PLOTS/"throughput_vs_batch.png", dpi=150)
plt.close()

plt.figure(figsize=(8,5))
plt.plot(long_df["batch_size"], long_df["ttft_ms_p50"], marker="o", label="TTFT p50")
plt.plot(long_df["batch_size"], long_df["itl_ms_p50"], marker="o", label="ITL p50")
plt.xlabel("Batch size")
plt.ylabel("Milliseconds")
plt.title("Long-context latency pressure")
plt.legend()
plt.tight_layout()
plt.savefig(PLOTS/"long_context_latency.png", dpi=150)
plt.close()

print("Wrote", OUT/"derived_metrics.csv")
