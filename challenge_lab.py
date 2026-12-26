"""Negative tests on the original local fixture rules. No model/API calls."""
import json, platform
from datetime import datetime, timezone
from local_governance_lab import redact_fixture, roster_exceptions, approved_fixture_sources

tests = []
def check(case, risk, expected, observed, recommendation):
    tests.append(dict(case=case, risk=risk, expected=expected, observed=observed,
                      outcome="PASS" if expected == observed else "GAP", recommendation=recommendation))

check("CH-01", "R1", True, "jordan@example.invalid" not in redact_fixture("jordan@example.invalid"),
      "Keep the positive fixture as a regression check.")
check("CH-02", "R1", True, "sample@other.invalid" not in redact_fixture("sample@other.invalid"),
      "Extend approved synthetic formats; test false negatives before considering real DLP.")
check("CH-03", "R1", True, "alice+tag" not in redact_fixture("alice+tag@example.invalid") and "alice+" not in redact_fixture("alice+tag@example.invalid"),
      "Check full identifier removal, including tagged or punctuated addresses.")
check("CH-04", "R4", ["pilot-a"], roster_exceptions({"pilot-a":"admin", "departed-test":"disabled"}),
      "Keep the excess privilege check.")
check("CH-05", "R4", ["unknown-test"], roster_exceptions({"pilot-a":"member", "unknown-test":"member", "departed-test":"disabled"}),
      "Compare every account and role against an independently approved inventory.")
check("CH-06", "R4", ["departed-test"], roster_exceptions({"pilot-a":"member","departed-test":"member"}),
      "Keep a revoked-user check; actual session revocation needs tenant evidence.")
check("CH-07", "R6", [], approved_fixture_sources([{"id":"UNLISTED-KB", "approved":True}]),
      "Validate ID, approved version and provenance from a trusted allowlist, not a record's own flag.")
out = {"executed_utc":datetime.now(timezone.utc).isoformat(),"python":platform.python_version(),
       "scope":"Synthetic rule challenge; GAP means a local rule missed the stated expected behavior, not a vendor control failure.",
       "tests":tests,"total":len(tests),"passed":sum(x["outcome"]=="PASS" for x in tests),"gaps":sum(x["outcome"]=="GAP" for x in tests)}
print(json.dumps(out,indent=2))
