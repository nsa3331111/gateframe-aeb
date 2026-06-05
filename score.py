"""Deterministic, format-neutral scorer. Flattens any JSON record and detects,
by field semantics, how completely it answers each evidence dimension. Runs on
arbitrary uploaded logs — that is the public 'score your log' path."""
import re

def _flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            nk = f"{prefix}.{k}" if prefix else str(k)
            out.update(_flatten(v, nk))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out.update(_flatten(v, f"{prefix}[{i}]"))
    else:
        out[prefix] = obj
    return out

def _has(flat, *patterns):
    rx = re.compile("|".join(patterns), re.I)
    for k, v in flat.items():
        if rx.search(k) and v not in (None, "", [], {}):
            return v
    return None

_VER = re.compile(r"(v?\d+[\.\-]\d+|\d{6,8}|\d{4}-\d{2}|-v\d+|sonnet|opus|gpt-?\d)", re.I)

def score_record(record: dict) -> dict:
    f = _flatten(record)
    res = {}

    # 1 Attribution
    model = _has(f, r"agent_id$", r"model_?id", r"\bmodel$", r"gen_ai.*model", r"\.model$", r"agent\.id")
    version = _has(f, r"agent_version", r"model_version", r"\.version$", r"request\.model")
    ver_in_model = bool(model and isinstance(model, str) and _VER.search(model))
    res["attribution"] = 2 if (model and (version or ver_in_model)) else (1 if model else 0)

    # 2 Policy
    pol_struct = None
    for k, v in f.items():
        if re.search(r"regulatory_context|policy|scope|compliance|framework", k, re.I) and v not in (None,"",[],{}):
            pol_struct = v; break
    res["policy"] = 2 if (pol_struct and any(re.search(r"regulatory_context|policy_version|framework|scope", k, re.I) for k in f)) and isinstance(record.get("regulatory_context", record.get("policy")), (dict,)) else (1 if pol_struct else 0)

    # 3 Approval
    explicit = _has(f, r"authorized_by", r"approver", r"approved_by", r"authoriser", r"sign_?off")
    actor = _has(f, r"operator_id", r"userIdentity", r"principal", r"\buser_id$", r"actor")
    res["approval"] = 2 if explicit else (1 if actor else 0)

    # 4 Integrity
    h = _has(f, r"record_hash", r"\bhash$", r"sha256", r"digest", r"logFileHash")
    chain = _has(f, r"prev_hash", r"previous_hash", r"\bchain", r"parent_hash", r"merkle")
    res["integrity"] = 2 if (h and chain) else (1 if h else 0)

    # 5 Independent verifiability
    sig = _has(f, r"signature$", r"\bsig$", r"\.signature")
    key = _has(f, r"public_key", r"public_key_ed25519", r"\bkid$", r"verify_key")
    operator_attest = _has(f, r"logFileValidation", r"digestSignature", r"kms", r"cloudtrail")
    res["independence"] = 2 if (sig and key) else (1 if operator_attest else 0)

    notes = {
        "attribution": (model if isinstance(model,str) else None),
        "approval": ("authorized_by" if explicit else ("principal/actor" if actor else None)),
        "integrity": ("hash+chain" if res["integrity"]==2 else ("hash/digest only" if res["integrity"]==1 else None)),
        "independence": ("signature + published key" if res["independence"]==2 else ("operator/cloud-attested" if res["independence"]==1 else None)),
    }
    total = sum(res.values())
    return {"dimensions": res, "total": total, "notes": notes}
