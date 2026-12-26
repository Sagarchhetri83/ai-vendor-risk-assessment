"""Proposed local fixture rule changes and regression checks; not production DLP/IAM."""
import json, re
from datetime import datetime, timezone
from local_governance_lab import redact_fixture

EXPECTED_ROSTER = {"pilot-a":"member", "pilot-b":"member", "admin-test":"admin", "departed-test":"disabled"}
APPROVED_KB = {("KB-SYN-01", "v1")}

def redact_sample(text):
    # Synthetic addresses only. Replace before original fixture pattern can partially match.
    text = re.sub(r"[A-Za-z0-9_.+%-]+@[A-Za-z0-9.-]+\.invalid\b", "[REMOVED]", text)
    return redact_fixture(text)

def check_roster(observed, approved):
    return sorted(k for k in set(observed) | set(approved) if observed.get(k) != approved.get(k))

def check_sources(sources, allowlist):
    return [r["id"] for r in sources if (r["id"], r.get("version")) in allowlist and r.get("approved") is True]

tests = []
def record(case, expected, observed):
    tests.append({"case":case,"expected":expected,"observed":observed,"pass":expected == observed})

record("FX-01 existing fictional email", "[REMOVED]", redact_sample("jordan@example.invalid"))
record("FX-02 alternate fictional domain", "[REMOVED]", redact_sample("sample@other.invalid"))
record("FX-03 tagged fictional address", "[REMOVED]", redact_sample("alice+tag@example.invalid"))
record("FX-04 approved roster", [], check_roster(EXPECTED_ROSTER.copy(), EXPECTED_ROSTER))
record("FX-05 extra identity", ["unknown-test"], check_roster({**EXPECTED_ROSTER,"unknown-test":"member"},EXPECTED_ROSTER))
record("FX-06 departed re-enabled", ["departed-test"], check_roster({**EXPECTED_ROSTER,"departed-test":"member"},EXPECTED_ROSTER))
record("FX-07 missing identity", ["pilot-b"], check_roster({k:v for k,v in EXPECTED_ROSTER.items() if k!="pilot-b"},EXPECTED_ROSTER))
record("FX-08 unlisted KB with self approval", [], check_sources([{"id":"UNLISTED-KB","version":"v1","approved":True}],APPROVED_KB))
record("FX-09 correct KB, wrong version", [], check_sources([{"id":"KB-SYN-01","version":"v2","approved":True}],APPROVED_KB))
record("FX-10 matching approved KB", ["KB-SYN-01"], check_sources([{"id":"KB-SYN-01","version":"v1","approved":True}],APPROVED_KB))
print(json.dumps({"executed_utc":datetime.now(timezone.utc).isoformat(),"scope":"Local simulated remediation only. Regex handles fictional formats. Roster and KB list are static fixtures, not real tenant or production controls.","tests":tests,"passed":sum(t["pass"] for t in tests),"total":len(tests)},indent=2))
raise SystemExit(0 if all(t["pass"] for t in tests) else 1)
