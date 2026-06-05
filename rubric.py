"""
GateFrame AEB — AI-Decision Evidence Benchmark
The rubric. Five dimensions, derived from the questions an auditor, an enterprise
security reviewer, or a regulator's counsel actually asks of an AI decision.

Scoring per dimension: 0 = absent · 1 = present but operator-controlled / partial
· 2 = present and independently verifiable. Max 10.

Note on fairness: this rubric is format-neutral. ANY record that captures these
fields and ships a signature verifiable against a published key scores 10.
GateFrame is not privileged by the rubric — it is simply built to it.
"""

DIMENSIONS = [
    {
        "key": "attribution",
        "name": "Attribution",
        "question": "Which model/agent version made this decision — pinned, not inferred?",
        "criteria": "2 = model/agent id AND a version are pinned in the record · 1 = id only · 0 = neither",
    },
    {
        "key": "policy",
        "name": "Policy enforcement",
        "question": "What policy or scope applied, and was it captured with the decision?",
        "criteria": "2 = structured policy/regulatory context captured · 1 = bare policy reference · 0 = absent",
    },
    {
        "key": "approval",
        "name": "Approval",
        "question": "Who or what approved it, and is that approval in the record?",
        "criteria": "2 = explicit authorizing party recorded · 1 = acting principal only · 0 = absent",
    },
    {
        "key": "integrity",
        "name": "Integrity",
        "question": "Can you prove the record was not altered after the fact?",
        "criteria": "2 = content hash AND chain link · 1 = hash/digest only · 0 = none",
    },
    {
        "key": "independence",
        "name": "Independent verifiability",
        "question": "Can a third party verify ALL of the above WITHOUT trusting the operator?",
        "criteria": "2 = signature verifiable against a published, operator-independent key · 1 = integrity attested by the operator/cloud · 0 = none",
    },
]
MAX_SCORE = len(DIMENSIONS) * 2
