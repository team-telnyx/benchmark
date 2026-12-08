# Weekly inference benchmark, 2026-12-03

Part of the [inference benchmarks](../README.md). This run measured streaming inference through the same Telnyx Stateful Actor request origin, using exact model configurations that first passed a provider smoke check.

- Featured model: **Kimi K3.1 Pro**
- Task: Moby-Dick serving and long-context performance
- Platforms represented: Baseten, Fireworks, Telnyx, Together
- Scope: six Moby-Dick profiles spanning approximately 1K, 10K, and 100K inputs with short and long outputs; ten measured attempts per provider/profile cell.

Read [`report/REPORT.md`](report/REPORT.md) for sample counts, metric definitions, results, charts, and limitations.

The [developer article](report/blog/kimi-k31-pro-long-context-benchmark.md) is a narrative companion to the report. Its [HTML preview](report/blog/kimi-k31-pro-long-context-benchmark.html) uses the same data.

## Read before comparing

- Telnyx returned HTTP 2xx for 60/60 attempts, but only 56 streams were usable and 49 produced visible answer text. Four HTTP-200 streams ended without a usable result; the recorded error was `{}`.
- Fireworks had 60/60 usable streams and 49/60 visible answers. Baseten had 15 HTTP 429 rate-limit responses and Together AI had nine HTTP 402 credit-limit responses. Account limits affect comparisons.
- The ~89K long-answer profile had 10 Telnyx answers, eight Fireworks, six Together AI, and only two Baseten answers. Do not generalize the Baseten median from that cell.
- The benchmark requested `reasoning_effort=max`; 1,024- and 4,096-token output caps include reasoning. Telnyx listed Kimi K3.1 Pro as Preview during measurement. This is a serving benchmark, not a model-quality evaluation or SLA.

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
