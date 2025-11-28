import re
import csv
import json
from typing import List, Dict, Any, Tuple

# --- Validators ---
EMAIL_RE = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$')

def validate_email(email: str) -> Tuple[bool, str]:
    if not email:
        return False, "missing"
    email = email.strip()
    if not EMAIL_RE.match(email):
        return False, "invalid_format"
    lower = email.lower()
    # suspicious patterns
    if any(token in lower for token in ("test@", "example@", "no-reply@", "noreply@", "admin@")):
        return True, "suspicious_placeholder"
    return True, "ok"

def normalize_phone(phone: str) -> str:
    """Remove common separators but keep leading + if present."""
    if phone is None:
        return ""
    phone = phone.strip()
    # keep leading + sign (if any), then keep digits
    leading_plus = phone.startswith("+")
    digits = "".join(ch for ch in phone if ch.isdigit())
    return ("+" if leading_plus else "") + digits

def validate_phone(phone: str) -> Tuple[bool, str]:
    if not phone:
        return False, "missing"
    norm = normalize_phone(phone)
    digits_only = norm.lstrip("+")
    # reasonable phone length: 7 (local short) to 15 (international)
    if not digits_only.isdigit():
        return False, "invalid_chars"
    if not (7 <= len(digits_only) <= 15):
        return False, f"invalid_length:{len(digits_only)}"
    # suspicious: all zeros or repeated single digit
    if digits_only == "0"*len(digits_only) or len(set(digits_only)) == 1:
        return True, "suspicious_repeated"
    return True, "ok"

def validate_age(age_val: Any) -> Tuple[bool, str, int]:
    """Return (is_valid, reason, parsed_age_or_-1)"""
    if age_val is None or str(age_val).strip() == "":
        return False, "missing", -1
    try:
        age = int(float(str(age_val).strip()))
    except (ValueError, TypeError):
        return False, "not_number", -1
    if not (0 <= age <= 120):
        return False, "out_of_range", age
    return True, "ok", age

def suspicious_name(name: str) -> Tuple[bool, str]:
    if not name or str(name).strip() == "":
        return True, "missing"
    s = name.strip()
    if s.isdigit():
        return True, "all_numeric"
    if len(s) <= 1:
        return True, "too_short"
    return False, "ok"

# --- Record validation ---
def validate_record(record: Dict[str, Any], required_fields: List[str]=None) -> Dict[str, Any]:
    """
    record: dict with keys like 'name', 'email', 'phone', 'age', etc.
    returns: a dict describing per-field checks and overall status.
    """
    if required_fields is None:
        required_fields = ["name", "email", "phone", "age"]

    issues = []
    result = {
        "record": record,
        "valid": True,
        "field_results": {}
    }

    # Check required fields present
    for f in required_fields:
        if f not in record:
            issues.append((f, "missing_field"))
            result["field_results"][f] = {"ok": False, "reason": "missing_field"}
            result["valid"] = False

    # name
    name = record.get("name", "")
    name_suspicious, reason = suspicious_name(name)
    result["field_results"]["name"] = {"ok": not name_suspicious, "reason": reason}
    if name_suspicious:
        issues.append(("name", reason))
        result["valid"] = False

    # email
    email_ok, email_reason = validate_email(record.get("email"))
    result["field_results"]["email"] = {"ok": email_ok, "reason": email_reason}
    if not email_ok or email_reason != "ok":
        issues.append(("email", email_reason))
        if not email_ok:
            result["valid"] = False

    # phone
    phone_ok, phone_reason = validate_phone(record.get("phone"))
    result["field_results"]["phone"] = {"ok": phone_ok, "reason": phone_reason}
    if not phone_ok or phone_reason != "ok":
        issues.append(("phone", phone_reason))
        if not phone_ok:
            result["valid"] = False

    # age
    age_ok, age_reason, parsed_age = validate_age(record.get("age"))
    result["field_results"]["age"] = {"ok": age_ok, "reason": age_reason, "parsed_age": parsed_age}
    if not age_ok:
        issues.append(("age", age_reason))
        result["valid"] = False

    # flag missing/suspicious other common fields (example)
    email = record.get("email", "")
    if isinstance(email, str) and email.strip().lower().endswith(".ru"):
        # just an example of domain-based suspicious flag (non-blocking)
        result["field_results"].setdefault("email_extra", {})["suspicious_domain"] = True
        issues.append(("email", "suspicious_domain"))

    result["issues"] = issues
    return result

# --- Report generation ---
def generate_report(records: List[Dict[str, Any]]) -> Dict[str, Any]:
    report = {
        "total_records": len(records),
        "valid_count": 0,
        "invalid_count": 0,
        "per_record": []
    }
    for idx, rec in enumerate(records, start=1):
        r = validate_record(rec)
        r_summary = {
            "index": idx,
            "name": rec.get("name", ""),
            "valid": r["valid"],
            "issues": r["issues"],
            "field_results": r["field_results"]
        }
        report["per_record"].append(r_summary)
        if r["valid"]:
            report["valid_count"] += 1
        else:
            report["invalid_count"] += 1

    # Simple aggregated stats
    report["summary"] = {
        "valid_pct": round(100 * report["valid_count"] / report["total_records"], 2) if report["total_records"] else 0.0,
        "invalid_pct": round(100 * report["invalid_count"] / report["total_records"], 2) if report["total_records"] else 0.0
    }
    return report

# --- Utilities to save report ---
def save_report_json(report: Dict[str, Any], path: str = "validation_report.json"):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print(f"Saved JSON report to {path}")

def save_report_csv(report: Dict[str, Any], path: str = "validation_report.csv"):
    # Flatten per_record items to CSV rows
    rows = []
    for item in report["per_record"]:
        rows.append({
            "index": item["index"],
            "name": item["name"],
            "valid": item["valid"],
            "issues": ";".join([f"{k}:{v}" for k, v in item["issues"]]) if item["issues"] else "",
            "field_results": json.dumps(item["field_results"], ensure_ascii=False)
        })
    fieldnames = ["index", "name", "valid", "issues", "field_results"]
    with open(path, "w", newline='', encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Saved CSV report to {path}")

# --- Example usage ---
if __name__ == "__main__":
    # Example dataset (list of dicts). Replace with CSV read if needed.
    sample_data = [
        {"name": "Alice", "email": "alice@example.com", "phone": "+1 555-123-4567", "age": "29"},
        {"name": "Bob", "email": "bob@test", "phone": "5551234", "age": "200"},
        {"name": "12345", "email": "no-reply@service.com", "phone": "0000000", "age": "30"},
        {"name": "C", "email": "", "phone": "", "age": ""},
        {"name": "Dave", "email": "dave@school.edu", "phone": "+44 20 7946 0958", "age": "18"},
    ]

    report = generate_report(sample_data)

    # Print a concise human-readable summary
    print("\n=== DATA QUALITY REPORT ===")
    print(f"Total records: {report['total_records']}")
    print(f"Valid: {report['valid_count']}  Invalid: {report['invalid_count']}")
    print(f"Valid %: {report['summary']['valid_pct']}%\n")

    for r in report["per_record"]:
        print(f"#{r['index']} - {r['name'] or '<no name>'} - VALID: {r['valid']}")
        if not r['valid']:
            print("   Issues:", "; ".join([f"{k}:{v}" for k, v in r["issues"]]))
        else:
            print("   No blocking issues.")
    print("===========================\n")

    # Save machine-readable reports
    save_report_json(report, "validation_report.json")
    save_report_csv(report, "validation_report.csv")
