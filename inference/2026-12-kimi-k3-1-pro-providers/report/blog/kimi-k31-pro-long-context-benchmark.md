---
title: "Kimi K3.1 Pro benchmark: a complete answer at 89K"
slug: kimi-k31-pro-benchmark
meta_description: "Long prompts can delay useful answers. Our Kimi K3.1 Pro benchmark shows where Telnyx reached a complete answer sooner, and where it did not."
featured_image: images/kimi-k31-pro-89k-completed-response.png
---

# Kimi K3.1 Pro benchmark: a complete answer at 89K

The first sign of life from a reasoning model is not necessarily an answer. If you are building a research assistant, the difference matters: a stream can start promptly, spend its output budget thinking, and still leave your user waiting for text they can read.

We wanted to see what happens when [Kimi K3.1 Pro](https://developers.telnyx.com/docs/inference/models) has to work through a substantial document and produce a usable response. We used [*Moby-Dick* source text](https://www.gutenberg.org/ebooks/2701) and the same task templates across Telnyx, [Baseten](https://www.baseten.co/library/kimi-k31-pro/), Fireworks, and Together AI. We measured the start of model activity, the first visible answer, and the finished response separately.

The clearest result came from the largest-input, long-answer task. With roughly **89,000 reported input tokens**, Telnyx produced a visible answer in **10 of 10** measured requests and had a **22.32-second median completed-response time**. Fireworks' median was **90.45 seconds** across eight visible answers; Together AI's was **91.94 seconds** across six. That is roughly **4.1 times shorter** on Telnyx for answered requests in this profile. It is a measured result for this workload, not a claim that one endpoint is always four times faster.

![Kimi-K3.1-Pro-long-context-completed-response](images/kimi-k31-pro-89k-completed-response.png)

## Kimi K3.1 Pro benchmark results

| Provider | Visible answers | Median completed response |
|---|---:|---:|
| **Telnyx** | **10/10** | **22.32s** |
| Baseten | 2/10 | 31.51s |
| Fireworks | 8/10 | 90.45s |
| Together AI | 6/10 | 91.94s |

*About 89K reported input tokens, long-answer request, 10 attempts per provider. Median latency includes only requests that produced visible answer text. Baseten returned eight HTTP 429 responses in this cell, so its two-answer median is not a reliable head-to-head latency estimate.*

This pattern was not limited to one profile. Across the six combinations of input length and requested answer length, Telnyx had the lowest median completed-response time in **five** among requests that reached visible answer text. Baseten was slightly faster on the 10K-input short-answer task: **2.06s versus 2.17s**. Telnyx also had the highest median effective completion-token rate in all six profiles. That rate includes **reasoning tokens** and time from first model activity to the end of the stream; it is not a measure of visible-text typing speed.

## The part before the answer

The fastest finished response is not the same as the fastest first token. In the ~89K long-answer profile, median time to first model activity was **4.84s on Telnyx**, versus **3.89s on Fireworks**, **3.63s on Together AI**, and **4.49s on Baseten**. Baseten had the lowest median first-activity time in five of six profiles; Together AI led this one. For an interface that reacts to the first streamed event, that distinction is worth measuring.

For a person waiting on the answer itself, the next milestone is more useful. Median time to first **visible answer** in the ~89K long-answer profile was **17.77s on Telnyx**, **65.94s on Fireworks**, and **60.72s on Together AI**. Baseten recorded **21.22s**, but only two of its ten attempts reached visible text. First activity can include reasoning; first visible answer cannot. Neither metric alone tells you whether the full response arrived.

![Kimi-K3.1-Pro-first-visible-answer](images/kimi-k31-pro-89k-first-visible-answer-labeled.png)

## What the successful requests leave out

The request outcomes belong alongside the latency figures. Across all six profiles, Telnyx returned HTTP 2xx for **60/60** attempts, but only **56** yielded a usable stream and **49** reached visible answer text. Four HTTP-200 streams ended without a usable result; the saved error was `{}`, so we cannot assign a cause. Seven more usable streams contained no visible answer. Fireworks had **60/60 usable streams** and **49/60 visible answers**. Baseten had **45/60 usable streams** and **35/60 visible answers**, including 15 HTTP 429 rate-limit responses concentrated in the long-context profiles. Together AI had **51/60 usable streams** and **40/60 visible answers**; nine HTTP 402 credit-limit responses were confined to the 1K short-answer profile.

That is why we would not use a single pooled latency ranking to choose a provider. A fast median calculated only from the requests that answered can conceal a rate limit or a reasoning-only response. We have not scored the factual quality of the answers here, either. This is a serving-performance benchmark, not a claim about which provider produced the best interpretation of *Moby-Dick*.

## How we measured

We ran six conversation-free profiles: approximately 1K, 10K, and 89K reported input tokens, each with a short- or long-answer task. The same prompt templates and settings went to every endpoint: reasoning effort `max`, temperature `1`, top-p `0.95`, and output-token caps of `1,024` or `4,096`. Those caps include reasoning, so a request could finish its budget without a visible answer. Each provider had five warm-up requests and ten measured requests per profile. We used fresh per-request prompt markers, sent one measured request at a time from the same [Stateful Actor](https://telnyx.com/products/stateful-actors) origin, and kept failed attempts in the dataset. The actor was a common request origin, not evidence about which data center served inference.

**TTFT** marks the first model activity, which may be reasoning. **TTFA** marks the first visible answer text. **End-to-end latency** runs until the response stream finishes. These timings include the request path from the runner to each provider's API. Percentiles describe this small sample, not an uptime or latency guarantee. We matched the listed Kimi K3.1 Pro offerings and request settings, but did not independently verify identical weights, precision, or serving configuration behind the endpoints. Telnyx listed the model as **Preview** during testing.

## What to take into production

For this long-document task, Telnyx's useful advantage was not an earlier first streamed event. It was getting to visible text and a completed answer sooner, particularly when the model had a lot to read. The 10/10 answered result in the ~89K long-answer cell makes that result more interesting than a latency number standing alone. The four unusable Telnyx streams and seven reasoning-only responses elsewhere also deserve engineering attention before treating this as a production reliability promise.

If your application lives or dies by a complete answer from a long prompt, benchmark **TTFA, finished-response time, and answer rate together** on your own prompts. Explore [Telnyx Inference](https://telnyx.com/products/inference), check the [available models](https://developers.telnyx.com/docs/inference/models), and use the [getting-started guide](https://developers.telnyx.com/docs/inference/getting-started) to reproduce the workload that matters to your users. For teams managing model access across applications, [AI Gateway](https://telnyx.com/products/ai-gateway) provides separate policy controls; it was not part of this benchmark.

The [full benchmark package](https://github.com/team-telnyx/benchmark/tree/main/inference/2026-12-kimi-k3-1-pro-providers) includes sanitized request-level measurements, profile summaries, the run configuration, charts, and reporting scripts. It does not contain prompts or response text.

### Resources

- [TTFT versus end-to-end](https://telnyx.com/resources/inference-benchmark-ttft-vs-e2e)
- [Choose an open-weight model](https://telnyx.com/resources/choose-open-weight-model)
- [Multi-turn LLM benchmark](https://telnyx.com/resources/multi-turn-llm-benchmark)
- [GLM 5.3 latency benchmark](https://telnyx.com/resources/glm-5-3-latency-benchmarks-provider)
- [Inference cost optimization](https://telnyx.com/resources/inference-cost-optimization)
- [Inference benchmarks](https://telnyx.com/benchmarks)
- [AI solution examples](https://telnyx.com/solutions)
