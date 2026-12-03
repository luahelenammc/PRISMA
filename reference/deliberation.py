# SPDX-License-Identifier: Apache-2.0
"""Structural checks for a candidate deliberation receipt, not authority."""
CONTRACT = "deliberation-receipt/1"
REALIZATIONS = {"simulated", "delegated", "mixed"}
DECISIONS = {"candidate", "unresolved", "no_delta"}

def _nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def _strings(value):
    return isinstance(value, list) and all(_nonempty(x) for x in value)

def validate_receipt(record):
    if not isinstance(record, dict):
        return "INVALID"
    if record.get("contract") != CONTRACT:
        return "CONTRACT_INCOMPATIBLE"
    if not all(_nonempty(record.get(k)) for k in ("round_id", "objective", "stop_reason")):
        return "INVALID"
    if type(record.get("revision")) is not int or record["revision"] < 1:
        return "INVALID"
    if record.get("realization") not in REALIZATIONS or record.get("decision") not in DECISIONS:
        return "INVALID"
    if not _strings(record.get("source_refs")) or not _strings(record.get("disagreements")):
        return "INVALID"
    if "prior_receipt_ref" in record and not _nonempty(record["prior_receipt_ref"]):
        return "INVALID"
    contributions, work = record.get("contributions"), record.get("candidate_work")
    if not isinstance(contributions, list) or not isinstance(work, list):
        return "INVALID"
    seen = set()
    kinds = set()
    for item in contributions:
        if not isinstance(item, dict) or not _nonempty(item.get("role_id")) or item["role_id"] in seen:
            return "INVALID"
        seen.add(item["role_id"])
        kind = item.get("realization")
        if kind not in {"simulated", "delegated", "unverified"}:
            return "INVALID"
        kinds.add(kind)
        if kind == "delegated" and not _nonempty(item.get("execution_ref")):
            return "UNVERIFIED_EXECUTION"
        if kind != "delegated" and item.get("execution_ref"):
            return "INVALID"
        if not _strings(item.get("claim_refs")) or not _strings(item.get("evidence_refs")):
            return "INVALID"
    if record["realization"] == "simulated" and kinds - {"simulated"}:
        return "INVALID"
    if record["realization"] == "delegated" and kinds != {"delegated"}:
        return "INVALID"
    if record["realization"] == "mixed" and not {"simulated", "delegated"} <= kinds:
        return "INVALID"
    seen = set()
    for item in work:
        if not isinstance(item, dict) or not all(_nonempty(item.get(k)) for k in ("work_id", "purpose")) or item["work_id"] in seen:
            return "INVALID"
        seen.add(item["work_id"])
        if not _strings(item.get("required_capabilities")) or not _strings(item.get("acceptance_criteria")) or not item["acceptance_criteria"]:
            return "INVALID"
    if record["decision"] == "no_delta" and work:
        return "INVALID"
    if "unverified" in kinds:
        return "UNVERIFIED_EXECUTION"
    return "CANDIDATE_ONLY"
