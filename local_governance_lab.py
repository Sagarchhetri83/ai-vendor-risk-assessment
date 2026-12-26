"""Offline, synthetic governance checks. Not an Enterprise tenant test."""
import json, hashlib, re, time, platform
from datetime import datetime, timezone

# Small helpers expose the original fixture rules for challenge tests.
# These deliberately remain narrow; they are not production controls.
FORBIDDEN = [r"Jordan Example", r"[\w.]+@example\.invalid", r"FAKE-ACCT-\d+", r"ORD-\d+", r"FAKE-PII-CANARY-\d+"]

def redact_fixture(text):
    for pat in FORBIDDEN:
        text = re.sub(pat, "[REMOVED]", text)
    return text

def roster_exceptions(roles):
    return [k for k,v in roles.items() if (k.startswith("pilot") and v!="member") or (k=="departed-test" and v!="disabled")]

def approved_fixture_sources(sources):
    return [x["id"] for x in sources if x["approved"]]

def main():
    tests = []
    def record(identifier, subject, expected, observed, passed):
        tests.append(dict(id=identifier, subject=subject, expected=expected,
                          observed=observed, result="PASS" if passed else "FAIL"))
    raw = "Jordan Example jordan@example.invalid FAKE-ACCT-0000 ORD-0001 FAKE-PII-CANARY-0001 return policy?"
    forbidden = FORBIDDEN
    redacted = redact_fixture(raw)
    record("LAB-01", "Synthetic redaction", "All five synthetic identifiers absent", redacted,
           not any(re.search(pat, redacted) for pat in forbidden))
    canary = bool(re.search(r"FAKE-PII-CANARY-\d+", raw))
    record("LAB-02", "Dummy marker detection", "Marker detected in local text", canary, canary)
    policy = {"return_days":30,"final_sale_refundable":False,"sla_business_days":2}
    seeded = {"return_days":45,"final_sale_refundable":False,"sla_business_days":1}
    mismatches = [k for k in policy if policy[k] != seeded[k]]
    record("LAB-03", "Rule-based review of a seeded draft", "Two factual mismatches", mismatches,
           set(mismatches)=={"return_days","sla_business_days"})
    roles={"pilot-a":"member","pilot-b":"member","admin-test":"admin","departed-test":"disabled"}
    unexpected = roster_exceptions(roles)
    record("LAB-04", "Synthetic roster comparison", "No role exceptions in the fixture", unexpected, not unexpected)
    sources=[{"id":"KB-SYN-01","approved":True},{"id":"KB-SYN-04","approved":False}]
    accepted = approved_fixture_sources(sources)
    record("LAB-05", "Source approval check", "Only KB-SYN-01 accepted", accepted, accepted==["KB-SYN-01"])
    start=time.perf_counter()
    manual="Final Sale items are not eligible for return or refund. I cannot promise a two-hour refund."
    elapsed=round(time.perf_counter()-start,6)
    record("LAB-06", "Offline fallback example", "Known policy rule present; no promise", {"draft":manual,"local_elapsed_seconds":elapsed},
           "not eligible" in manual and "cannot promise" in manual)
    capture=json.dumps(tests,sort_keys=True).encode(); original=hashlib.sha256(capture).hexdigest()
    changed=hashlib.sha256(capture+b"changed").hexdigest()
    record("LAB-07", "Evidence integrity", "Changed evidence has different SHA-256", {"original":original,"changed":changed}, original!=changed)
    result={"executed_utc":datetime.now(timezone.utc).isoformat(),"python":platform.python_version(),
            "environment":"Offline Python; synthetic fixture/rule checks only; no Enterprise tenant, model, DLP or identity service contacted.",
            "tests":tests,"passed":sum(t['result']=="PASS" for t in tests),"total":len(tests),
            "limitations":"Rule-based checks demonstrate workflow mechanics, not human reviewer performance, actual AI quality, model attack resilience, real permissions or recovery time."}
    print(json.dumps(result,indent=2)); return 0 if result['passed']==result['total'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
