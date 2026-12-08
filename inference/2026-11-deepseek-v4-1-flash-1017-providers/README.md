# Weekly inference benchmark, 2026-11-23

Part of the [inference benchmarks](../README.md). This run measured streaming inference through the same Telnyx Stateful Actor request origin, using exact model configurations that first passed a provider smoke check.

- Featured model: **DeepSeek V4.1 Flash 1017**
- Task: Moby-Dick serving and long-context performance
- Platforms represented: Baseten, Fireworks, Telnyx, Together
- Scope: six Moby-Dick profiles spanning approximately 1K, 10K, and 100K inputs with short and long outputs; ten measured attempts per provider/profile cell.

Read [`report/REPORT.md`](report/REPORT.md) for sample counts, metric definitions, results, charts, and limitations.

The [developer article](report/blog/deepseek-v41-flash-long-context-benchmark.md) is a narrative companion to the report. Its [HTML preview](report/blog/deepseek-v41-flash-long-context-benchmark.html) uses the same data.

## Read before comparing

- The `effective_tok_s` field includes reported reasoning tokens and starts at first model activity. It is not visible-answer-only generation speed.
- Telnyx and Fireworks each returned 60/60 HTTP-successful requests, but only 26/60 and 32/60, respectively, produced visible answer text. Request reliability and answer completion are different measures.
- Baseten returned 18 HTTP 429 responses concentrated in the largest-input profiles; Together AI returned one HTTP 402 credit-limit response. Their account conditions limit comparisons.
- Reasoning effort was not explicitly matched; endpoints used provider defaults. This is a serving benchmark, not a model-quality evaluation or SLA.

## Layout

| Path | Contents |
|---|---|
| `report/` | Full report and generated charts |
| `data/` | Sanitized request-level metrics and profile summary |
| `config/` | Public run manifest and disclosure |
| `scripts/` | Orchestration, model configuration, and report generation code |

## Read before quoting

- TTFT is first model activity and may be reasoning; TTFA is first visible answer content.
- p95 values are observed sample percentiles, not provider SLAs.
- Failures are retained and are not silently replaced with retries.
- No weighted overall winner is calculated.

## Disclosure

Run by Telnyx staff. Telnyx Inference was one of the compared endpoints. The Telnyx Stateful Actor was the common request origin for all providers.
