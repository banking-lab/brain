# Observability research for distributed and agent systems

Technical evidence checked 29 December 2026. These are source findings and design trade-offs. No SDK, cloud service or hosted evaluation is selected. No measured reliability claim. Use [technical research](../.agents/skills/research-technology/SKILL.md) independently of the legal evidence workflow.

## Evidence and limits

### Distributed applications

- S205 [OTel messaging spans v1.46.0, development](https://opentelemetry.io/docs/specs/semconv/messaging/messaging-spans/). Consumer trace structure links creation contexts across batches. One batch parent alone loses causality.
- S206 [OTel collector resiliency, January 2026](https://opentelemetry.io/docs/collector/resiliency/). Data loss scenarios cover queue exhaustion, expiry and disk failure. Persistence cannot guarantee delivery.
- S207 [OTel sampling, October 2025](https://opentelemetry.io/docs/concepts/sampling/). Head selection can lose later errors. Tail selection needs sufficient spans and memory. Neither supplies an audit population.
- S208 [Prometheus instrumentation, rolling](https://prometheus.io/docs/practices/instrumentation/). Offline processing and label guidance support end-to-end heartbeats and bounded cardinality. A healthy scrape cannot prove completion.
- S209 [Google SRE Workbook ch. 5 §6](https://sre.google/workbook/alerting-on-slos/). Multiple windows can separate sustained error-budget consumption from spikes. Low-volume flows need separate handling. Example targets are workload dependent.
- S210 [OTel sensitive data, December 2026](https://opentelemetry.io/docs/security/handling-sensitive-data/). Data minimization comes first. Collector processors can remove or transform fields, and hashing small predictable inputs is reversible in practice. Lab inference: filtering later leaves earlier queues exposed.
- S211 [OTel performance benchmark guidance, rolling](https://opentelemetry.io/docs/specs/otel/performance-benchmark/). Compare instrumentation costs under controlled load. SDK benchmarks omit application logic and cannot prove end-to-end budgets.

### Agent actions

- S212 [OTel GenAI agent spans v0.1.0, development](https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/v0.1.0/docs/gen-ai/gen-ai-agent-spans.md). Invoke-agent spans distinguish provider, agent and actual model. Content is optional. Pin versions before comparing runs.
- S213 [OTel GenAI metrics v0.1.0, development](https://raw.githubusercontent.com/open-telemetry/semantic-conventions-genai/v0.1.0/docs/gen-ai/gen-ai-metrics.md). Invocation duration and model and tool counts distinguish work from elapsed time. Nested totals can double count.
- S214 [OpenAI Agents SDK tracing, rolling](https://openai.github.io/openai-agents-python/tracing/). Sensitive-data controls and processors illustrate model, tool, handoff and guardrail spans. Default capture can expose content. Export loss remains possible.
- S215 [OpenAI Agents SDK human approval, rolling](https://openai.github.io/openai-agents-python/human_in_the_loop/). Serialized approvals support resumption. A crash after success still demands independent effect reconciliation.
- S216 [MCP tools, 25 November 2025](https://modelcontextprotocol.io/specification/2025-11-25/server/tools). Error handling separates protocol failures from tool-reported errors. Neither layer establishes the business effect.

### Evaluation harnesses

- S217 [Anthropic agent evaluations, January 2026](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Definitions and implementation steps distinguish transcript, trial and outcome. Calibrate graders against expert judgments. No universal accuracy threshold follows.
- S218 [τ-bench v1, 17 June 2024](https://arxiv.org/abs/2406.12045). Final-state comparisons and repeated success address reliability. Correct closing balances can conceal forbidden intermediate actions.
- S219 [OpenAI agent evaluation guide, rolling](https://developers.openai.com/api/docs/guides/agent-evals). Repeatable comparisons use matched records and inspect intermediate actions. A trace grade cannot certify independent state.
- S220 [Inspect evaluation logs, rolling](https://inspect.aisi.org.uk/eval-logs.html). EvalLog and retrying and scoring sections distinguish archived inputs from new execution. Redaction can limit reproduction.
- S221 [Inspect tamper-evident logs, experimental](https://inspect.aisi.org.uk/tamper-evident-logs.html). What Is Protected distinguishes sample events from scores and summaries. Protect the roster and recompute metrics independently.
- S222 [Inspect sandboxing, rolling](https://inspect.aisi.org.uk/sandboxing.html). Security section identifies host, network and evaluator-process risks. A container name alone proves no isolation.
- S223 [SLSA build provenance v1.2](https://slsa.dev/spec/v1.2/build-provenance). Build definition, run details and subject inspire resolved input and output provenance. An authentic build can still produce a wrong score.

## Design comparison

| Approach | Strength | Failure to test |
|---|---|---|
| Record every diagnostic payload | Detailed local debugging | Sensitive data escapes or an overloaded collector delays service |
| Sample diagnostics and preserve separate decision evidence | Bounded diagnostic cost and independent reconstruction | An unobserved trace can hide the failing hop. Measure discarded and missing signals |
| Grade final state alone | Easy automated comparison | Reversed duplicate leaves the right balance |
| Grade transcript alone | Finds suspect actions | Persuasive output can claim a payment without receipt |
| Compare roster, action history, trusted state and report separately | Exposes these disagreements | More storage, observer isolation and calibration needed |

The proposals in [[Operational-Evidence]] and [[Agent-Evaluation]] combine bounded diagnostics with independently checkable outcomes. Start with a fixed local workload. Measure loss, overhead and false acceptance before changing sample rates or objectives. Reopen when the model, tool contract, collector, workload, evaluator or source maturity changes. No percentage target or retention duration is established by these sources.
