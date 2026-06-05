# GateFrame AEB — The AI-Decision Evidence Benchmark

**An open, format-neutral benchmark for one question: if a regulator, an enterprise
security reviewer, or opposing counsel demanded proof of what your AI decided — could
your records answer?**

Most AI systems log *something*. Almost none produce evidence that survives outside
scrutiny. AEB scores any decision record against the five questions that actually get
asked, and shows — empirically — where each common logging approach stands.

## The five dimensions

| # | Dimension | The question |
|---|-----------|--------------|
| 1 | Attribution | Which model/agent version made this decision — pinned, not inferred? |
| 2 | Policy enforcement | What policy or scope applied, captured with the decision? |
| 3 | Approval | Who or what approved it, and is that in the record? |
| 4 | Integrity | Can you prove the record wasn't altered after the fact? |
| 5 | **Independent verifiability** | Can a third party verify all of the above **without trusting the operator**? |

Each scores 0 (absent) · 1 (present but operator-controlled / partial) · 2 (present and
independently verifiable). Max **10**.

## Results (reference formats)

| Format | Attr | Policy | Appr | Integ | **Indep** | Total |
|--------|:----:|:------:|:----:|:-----:|:---------:|:-----:|
| GateFrame Decision Provenance Record | 2 | 2 | 2 | 2 | **2** | **10/10** |
| AWS CloudTrail event | 2 | 0 | 1 | 1 | **1** | 5/10 |
| OpenTelemetry span (GenAI semconv) | 2 | 0 | 0 | 0 | **0** | 2/10 |
| Plain application log (JSON) | 1 | 0 | 0 | 0 | **0** | 1/10 |

**The finding:** every operator-controlled format fails dimension 5. CloudTrail scores
best among them — it has genuine cryptographic log-file validation — but its integrity
is attested by the cloud provider and the account being audited, so it cannot answer
"verify without trusting the operator." That is the dimension that decides an
adversarial examination, and it is the one no operator-held log can satisfy.

## Fairness

The rubric is format-neutral. **Any** record that pins attribution, captures policy and
approval, hash-chains itself, and ships a signature verifiable against a published key
scores 10 — GateFrame is not privileged by the rubric, it is simply built to it. The
scorer is deterministic and open; disagree with a score and you can read exactly why.

## Run it / score your own log

```bash
python benchmark.py                      # scores the reference fixtures
python benchmark.py --file your_log.json # scores YOUR decision log
```

Apache-2.0. Methodology, rubric, and scorer are open by design — an evidence benchmark
that you have to trust us about would fail its own dimension 5.
