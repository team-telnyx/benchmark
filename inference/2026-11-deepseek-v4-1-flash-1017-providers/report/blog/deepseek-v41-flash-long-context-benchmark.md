---
title: "DeepSeek V4.1 Flash benchmark: 100K token rate"
slug: "deepseek-v41-flash-benchmark"
meta_description: "Long-context requests can finish without an answer. See our DeepSeek V4.1 Flash benchmark: Telnyx's completion-token rate, reliability, and tradeoffs."
featured_image: images/Claude-deepseek-v41-flash-http-reliability.png
---

# DeepSeek V4.1 Flash benchmark: 100K token rate

Long-context inference has two separate performance questions: **does the request complete reliably, and how quickly does the model process completion tokens after its first activity?** Those questions matter for document analysis, research agents, codebase assistants, and other applications that repeatedly send tens of thousands of tokens to a model. A fast stream that never reaches an answer is still a frustrating user experience.

We tested the DeepSeek V4.1 Flash 1017 offering through Telnyx, Fireworks, Together AI, and Baseten using the same runner and fresh variants of the same Moby-Dick-derived workloads. Across the complete 240-request matrix, Telnyx returned successful HTTP responses for all 60 planned requests, tying Fireworks for the highest request reliability. On the largest generation workload, approximately 100K input tokens with 1K requested output tokens, Telnyx had the highest median **effective completion-token rate: 215.2 tokens per second** among requests that reached a visible answer. This rate includes reasoning tokens, not just visible answer text.

That is the useful result, but not the whole result. Fireworks and Together generally began responding sooner. Provider-default reasoning behavior also meant that some successful requests used their completion allowance before producing visible answer text. We therefore report request reliability, visible-answer completion, responsiveness, and token rate separately rather than collapsing them into one winner.

## DeepSeek V4.1 Flash benchmark results

### Telnyx returned a successful HTTP response for every request

![DeepSeek-V4.1-Flash-request-reliability](images/Claude-deepseek-v41-flash-http-reliability.png)

Telnyx and Fireworks each returned 60 successful HTTP responses from 60 measured requests. Together returned 59 of 60; its one failure was a provider-reported credit-limit response. Baseten returned 42 of 60 because 18 requests in the 100K profiles received rate-limit responses.

This is an endpoint reliability result, not a claim that every successful response contained a visible answer. Reasoning-capable endpoints can return a successful stream while spending the full output allowance on reasoning. We track that separately below.

| Provider | HTTP successes | Visible answers |
|---|---:|---:|
| **Telnyx** | **60/60*** | 26/60 |
| Fireworks | 60/60* | 32/60 |
| Together AI | 59/60 | 20/60 |
| Baseten | 42/60 | 42/60 |

\* Best result, tied.

### Telnyx led the completion-token rate in the largest workload

![DeepSeek-V4.1-Flash-completion-token-rate](images/deepseek-v41-flash-100k-completion-token-rate-labeled.png)

For the 100K-input/1K-output profile, Telnyx processed reported completion tokens at a median **215.2 tok/s** from first model activity to stream end. That was:

- 28.2% faster than Fireworks at 167.8 tok/s
- 32.7% faster than Together AI at 162.2 tok/s
- 60.5% faster than Baseten at 134.0 tok/s

These figures only include successful requests that reached visible answer content, so the sample counts matter: Telnyx had eight such responses, Fireworks ten, Together two, and Baseten one. Baseten's 100K rate limit and Together's low visible-answer count make their rate estimates less representative than the Telnyx and Fireworks medians. **This is not visible-answer typing speed**: reported completion tokens can include reasoning, and the denominator starts at first model activity.

## Faster generation did not mean the fastest first answer

Effective completion-token rate is different from the time a user waits before seeing the answer and from the time required to finish the entire response.

For the same 100K-input/1K-output workload, Fireworks and Together started visible answers sooner and completed them sooner in this sample:

| Provider | Median first activity | Median visible answer |
|---|---:|---:|
| Telnyx | 5.00s | 8.02s |
| Fireworks | 1.97s | **4.35s*** |
| Together AI | **1.49s*** | 5.00s |
| Baseten | 1.74s | 7.95s |

\* Best observed median in that column. First-answer medians use only requests with visible answers: Telnyx 8, Fireworks 10, Together 2, Baseten 1. Completed-response medians were 12.33s, 9.02s, 8.82s, and 10.69s, respectively, in the same provider order. The two smallest samples are too thin for a stable latency ranking.

The practical interpretation is specific: **Telnyx's strongest showing was HTTP request handling and effective long-context completion-token rate, not minimum time to first answer.** An interactive chat application may prioritize first-answer latency. A long-form generation or document-processing system may place more weight on answer completion and token processing, but should not ignore the 26/60 Telnyx visible-answer count across the full test.

## Why visible-answer completion varied

We did not set an explicit `reasoning_effort` value because the four endpoints did not expose a verified, identical setting for this run. Each endpoint therefore used its provider default. The requested completion cap included both reasoning and answer tokens.

That distinction affected the results. Some HTTP-successful responses consumed the 120-token or 1,200-token allowance in reasoning before producing visible content. Those rows remain successful for request reliability and TTFT, but they are excluded from TTFA, completed-response latency, and output-speed calculations because no visible answer was available to measure.

This is why the article does not present a universal provider ranking. It also points to an important deployment lesson: when benchmarking reasoning models, control the reasoning configuration where providers allow it, reserve enough output budget for both reasoning and answer content, and report answer completion separately from HTTP success.

## Benchmark methodology

We ran all traffic from the same [Stateful Actor](https://telnyx.com/products/stateful-actors) so every provider shared a common request origin. The actor maintained no hidden model memory; each request carried its own input. This common origin does not establish where any provider's inference request was served.

The endpoints exposed matching DeepSeek V4.1 Flash 1017 model identifiers; we did not independently verify identical weights, precision, or serving configuration behind them. The six profiles crossed approximately 1K, 10K, and 100K input tokens with short- and long-answer targets. Completion-token caps were 120 and 1,200 respectively, and included reasoning. Prompt text came from the public-domain novel *Moby-Dick*, with fresh request variants to reduce repeated-prompt reuse.

For each provider and profile, we sent five warm-up requests followed by ten measured requests. Sampling temperature was zero. Original failures were preserved in the dataset and excluded only from latency percentiles.

The metrics mean:

- **TTFT:** time until the first model activity, which may be reasoning.
- **TTFA:** time until the first visible answer content.
- **End-to-end latency:** time until the response stream finished.
- **Effective completion-token rate:** reported completion tokens, including reasoning, divided by time from first model activity to stream end. Calculated only for successful requests with visible answers.
- **HTTP reliability:** successful HTTP responses divided by planned measured requests.
- **Visible-answer completion:** requests that produced visible answer content divided by planned measured requests.

The benchmark measures these provider endpoints and account conditions during the test. It is not a model-quality evaluation or a service-level guarantee. Observed p95 values in the full report are sample percentiles, not SLOs.

## What developers should take from this

The same model checkpoint can produce materially different serving behavior across endpoints. In this test, Telnyx combined complete HTTP request reliability with the highest effective completion-token rate on the largest workload. Fireworks and Together showed lower first-answer latency in that workload, while provider defaults changed how often a successful reasoning stream reached visible answer content within the requested token cap. For long-context production systems, benchmark the behavior your application actually needs. Track failures independently from latency, distinguish reasoning activity from visible answers, and keep the output budget large enough for both reasoning and final content.

You can [run DeepSeek on Telnyx](https://telnyx.com/products/inference) through an OpenAI-compatible API. For teams managing access across applications, [AI Gateway](https://telnyx.com/products/ai-gateway) offers separate policy controls; it was not part of this test. The [full benchmark package](https://github.com/team-telnyx/benchmark/tree/main/inference/2026-11-deepseek-v4-1-flash-1017-providers) includes the sanitized request-level dataset, profile summaries, run manifest, methodology, and reporting code.

## Resources

- [DeepSeek model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017)
- [DeepSeek announcement](https://deepseek.com/en/news/deepseek-v4-1-flash/)
- [Telnyx Inference pricing](https://telnyx.com/pricing/inference-api)
- [TTFT versus E2E](https://telnyx.com/resources/inference-benchmark-ttft-vs-e2e)
- [Earlier DeepSeek benchmark](https://telnyx.com/resources/deepseek-v4-flash-benchmarks)
- [Choose open-weight models](https://telnyx.com/resources/choose-open-weight-model)
- [Multi-turn LLM benchmark](https://telnyx.com/resources/multi-turn-llm-benchmark)
- [Inference cost optimization](https://telnyx.com/resources/inference-cost-optimization)
- [AI solution examples](https://telnyx.com/solutions)
