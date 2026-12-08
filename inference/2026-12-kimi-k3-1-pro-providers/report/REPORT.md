# Weekly inference benchmark: Kimi K3.1 Pro

- Scheduled date: `2026-12-03`
- Request origin: Telnyx Stateful Actor
- Featured task: Moby-Dick serving and long-context performance
- Raw reasoning and answer text are retained only in the private workflow artifact. Public datasets contain timing, token, status, and error fields only.
- p95 values are observed sample percentiles, not service-level objectives.

## Results by provider and profile

| Suite | Provider | Profile | Usable streams | Visible answers | p50 TTFT | p50 TTFA | p50 E2E | p50 completion-token rate |
|---|---|---|---:|---:|---:|---:|---:|---:|
| kimi_k31_pro | baseten | 01_1k_in_100_out | 10/10 | 10/10 | 0.46s | 2.64s | 3.06s | 171.67 tok/s |
| kimi_k31_pro | baseten | 02_1k_in_1k_out | 10/10 | 10/10 | 0.48s | 15.81s | 26.55s | 126.69 tok/s |
| kimi_k31_pro | baseten | 03_10k_in_100_out | 10/10 | 10/10 | 0.67s | 1.72s | 2.06s | 168.48 tok/s |
| kimi_k31_pro | baseten | 04_10k_in_1k_out | 10/10 | 2/10 | 0.68s | 33.02s | 40.59s | 104.75 tok/s |
| kimi_k31_pro | baseten | 05_100k_in_100_out | 3/10 | 1/10 | 4.28s | 12.12s | 13.27s | 91.15 tok/s |
| kimi_k31_pro | baseten | 06_100k_in_1k_out | 2/10 | 2/10 | 4.49s | 21.22s | 31.51s | 131.83 tok/s |
| kimi_k31_pro | fireworks | 01_1k_in_100_out | 10/10 | 10/10 | 1.07s | 6.97s | 8.19s | 53.99 tok/s |
| kimi_k31_pro | fireworks | 02_1k_in_1k_out | 10/10 | 10/10 | 0.88s | 53.12s | 84.75s | 46.75 tok/s |
| kimi_k31_pro | fireworks | 03_10k_in_100_out | 10/10 | 10/10 | 1.69s | 5.01s | 6.02s | 58.72 tok/s |
| kimi_k31_pro | fireworks | 04_10k_in_1k_out | 10/10 | 3/10 | 1.35s | 78.50s | 88.31s | 47.09 tok/s |
| kimi_k31_pro | fireworks | 05_100k_in_100_out | 10/10 | 8/10 | 7.61s | 22.04s | 23.92s | 54.88 tok/s |
| kimi_k31_pro | fireworks | 06_100k_in_1k_out | 10/10 | 8/10 | 3.89s | 65.94s | 90.45s | 45.41 tok/s |
| kimi_k31_pro | telnyx | 01_1k_in_100_out | 10/10 | 9/10 | 1.06s | 2.52s | 2.87s | 264.15 tok/s |
| kimi_k31_pro | telnyx | 02_1k_in_1k_out | 9/10 | 8/10 | 0.79s | 10.62s | 20.55s | 174.97 tok/s |
| kimi_k31_pro | telnyx | 03_10k_in_100_out | 10/10 | 10/10 | 1.18s | 1.94s | 2.17s | 292.72 tok/s |
| kimi_k31_pro | telnyx | 04_10k_in_1k_out | 10/10 | 5/10 | 1.00s | 15.84s | 18.23s | 236.60 tok/s |
| kimi_k31_pro | telnyx | 05_100k_in_100_out | 7/10 | 7/10 | 6.18s | 10.81s | 12.80s | 104.54 tok/s |
| kimi_k31_pro | telnyx | 06_100k_in_1k_out | 10/10 | 10/10 | 4.84s | 17.77s | 22.32s | 234.74 tok/s |
| kimi_k31_pro | together | 01_1k_in_100_out | 1/10 | 1/10 | 0.94s | 5.70s | 6.87s | 53.73 tok/s |
| kimi_k31_pro | together | 02_1k_in_1k_out | 10/10 | 10/10 | 0.85s | 47.39s | 80.40s | 41.20 tok/s |
| kimi_k31_pro | together | 03_10k_in_100_out | 10/10 | 10/10 | 2.65s | 6.39s | 7.02s | 61.11 tok/s |
| kimi_k31_pro | together | 04_10k_in_1k_out | 10/10 | 5/10 | 1.24s | 86.91s | 91.68s | 45.61 tok/s |
| kimi_k31_pro | together | 05_100k_in_100_out | 10/10 | 8/10 | 4.89s | 26.17s | 28.49s | 41.22 tok/s |
| kimi_k31_pro | together | 06_100k_in_1k_out | 10/10 | 6/10 | 3.63s | 60.72s | 91.94s | 41.51 tok/s |

The usable-stream count requires `ok=true`, not merely HTTP 2xx. Four Telnyx HTTP-200 attempts were unusable in this run. TTFA, E2E, and completion-token rate use only usable requests that produced a visible answer. TTFT uses usable streams. The rate divides reported completion tokens, including reasoning, by elapsed time from first model activity to stream end; it is not visible-answer-only generation speed. Cells with few visible answers are not directly comparable to complete cells.

## Charts

### Median completed-response latency

![Median completed-response latency](charts/kimi_k31_pro-median-e2e.svg)

### Time to first visible answer

![Time to first visible answer](charts/kimi_k31_pro-first-visible-answer.svg)

### Effective completion-token rate

![Effective completion-token rate](charts/kimi_k31_pro-output-speed.svg)

### Usable stream rate

![Usable stream rate](charts/kimi_k31_pro-reliability.svg)

## Methodology

Each suite must pass an exact-model smoke request for every configured provider before warm-up or measured traffic begins. The workflow then sends five warm-ups and ten measured requests per 1K, 10K, and 100K input profile with short and long requested outputs. Failures remain in the dataset and are excluded only from latency percentiles. Kimi K3.1 Pro uses completion-token caps of 1,024 for short-answer profiles and 4,096 for long-answer profiles; these caps include reasoning. A manual recovery may export an already-started actor run without repeating requests.

No weighted overall winner is calculated, and no developer blog is published automatically.
