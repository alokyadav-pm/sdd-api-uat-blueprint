from datetime import datetime, timezone
from pathlib import Path
import sys

CORRIDORS = {"IN": 5.0, "US": 12.0, "DE": 10.0}
TIERS = {"standard": (1.0, 4), "express": (1.8, 2)}

def evaluate_quote(p):
    w, d, t = p.get("weight_kg", 0), p.get("destination", ""), p.get("tier", "standard")
    if w <= 0 or w > 70:
        return 400, {"error_code": "INVALID_WEIGHT"}
    if d not in CORRIDORS:
        return 422, {"error_code": "UNSUPPORTED_CORRIDOR"}
    m, days = TIERS[t]
    return 200, {"total_usd": round((CORRIDORS[d] + w * 1.5) * m, 2), "estimated_days": days}

def main():
    spec = Path("openapi/openfreight-v1.yaml").read_text(encoding="utf-8")
    assert "/v1/shipments/quote:" in spec and "/v1/shipments/{shipment_id}/track:" in spec
    cases = [
        ("TC-01 Domestic Standard", {"weight_kg": 2.5, "destination": "IN", "tier": "standard"}, 200, 8.75),
        ("TC-02 US Express Heavyweight", {"weight_kg": 15.0, "destination": "US", "tier": "express"}, 200, 62.1),
        ("TC-03 Zero Weight Refusal", {"weight_kg": 0, "destination": "IN", "tier": "standard"}, 400, "INVALID_WEIGHT"),
        ("TC-04 Overweight Refusal", {"weight_kg": 75, "destination": "DE", "tier": "standard"}, 400, "INVALID_WEIGHT"),
        ("TC-05 Unsupported Corridor", {"weight_kg": 3.0, "destination": "AQ", "tier": "express"}, 422, "UNSUPPORTED_CORRIDOR"),
    ]
    rows, passed = [], 0
    for name, payload, es, ev in cases:
        s, body = evaluate_quote(payload)
        actual = body.get("total_usd") if s == 200 else body.get("error_code")
        ok = (s == es and actual == ev)
        passed += int(ok)
        c = "#0f766e" if ok else "#b91c1c"
        rows.append(f"<tr><td>{name}</td><td>{es}</td><td>{s}</td><td><code>{actual}</code></td><td style='color:{c};font-weight:700'>{'PASS' if ok else 'FAIL'}</td></tr>")
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    html = f"<!doctype html><html><head><meta charset='utf-8'><title>OpenFreight UAT</title><style>body{{font-family:system-ui,sans-serif;max-width:840px;margin:40px auto}}table{{width:100%;border-collapse:collapse}}th,td{{border-bottom:1px solid #e5e7eb;padding:10px;text-align:left}}</style></head><body><h1>OpenFreight Synthetic API — Automated UAT Report</h1><p><strong>Result:</strong> {passed}/{len(cases)} Passed | <strong>Run:</strong> {ts}</p><table><thead><tr><th>Test Case</th><th>Expected</th><th>Actual</th><th>Output</th><th>Status</th></tr></thead><tbody>{''.join(rows)}</tbody></table></body></html>"
    Path("reports").mkdir(exist_ok=True)
    Path("reports/uat-summary.html").write_text(html, encoding="utf-8")
    print(f"UAT COMPLETE: {passed}/{len(cases)} passed -> reports/uat-summary.html")
    return 0 if passed == len(cases) else 1

if __name__ == "__main__":
    sys.exit(main())
