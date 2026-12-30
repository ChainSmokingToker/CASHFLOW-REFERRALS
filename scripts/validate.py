#!/usr/bin/env python3
"""Dependency-free structural validation for the CASHFLOW referral catalogue."""
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "data" / "referrals.json"
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CATEGORIES = {
    "banking", "cashback", "shopping", "technology", "software", "gaming",
    "surveys", "freelancing", "financial_services", "other"
}
REGIONS = {"GB", "GLOBAL", "US", "CA", "EU", "AU", "NZ", "OTHER"}
STATUSES = {"active", "paused", "expired", "withdrawn"}
VERIFICATION = {"verified", "needs_review", "expired", "withdrawn"}

def fail(message):
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)

def https_url(value, where):
    if not isinstance(value, str):
        fail(f"{where}: expected URL string")
    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        fail(f"{where}: URL must be absolute HTTPS")

def iso_date(value, where):
    try:
        date.fromisoformat(value)
    except (TypeError, ValueError):
        fail(f"{where}: expected YYYY-MM-DD date")

def main():
    try:
        data = json.loads(CATALOGUE.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot parse {CATALOGUE}: {exc}")

    if data.get("schema_version") != "1.0.0":
        fail("unsupported schema_version")
    if not isinstance(data.get("catalogue_version"), int) or data["catalogue_version"] < 1:
        fail("catalogue_version must be a positive integer")
    if not isinstance(data.get("referrals"), list):
        fail("referrals must be an array")

    seen = set()
    for i, offer in enumerate(data["referrals"]):
        where = f"referrals[{i}]"
        required = {
            "id", "provider_name", "category", "regions", "reward", "summary",
            "how_it_works", "eligibility", "requirements", "payout",
            "restrictions", "official_url", "sources", "verification", "status"
        }
        missing = required - offer.keys()
        if missing:
            fail(f"{where}: missing fields {sorted(missing)}")
        if not isinstance(offer["id"], str) or not SLUG.fullmatch(offer["id"]):
            fail(f"{where}.id: invalid slug")
        if offer["id"] in seen:
            fail(f"{where}.id: duplicate ID {offer['id']}")
        seen.add(offer["id"])
        if offer["category"] not in CATEGORIES:
            fail(f"{where}.category: invalid category")
        if not isinstance(offer["regions"], list) or not offer["regions"] or not set(offer["regions"]) <= REGIONS:
            fail(f"{where}.regions: invalid region list")
        if offer["status"] not in STATUSES:
            fail(f"{where}.status: invalid status")
        https_url(offer["official_url"], f"{where}.official_url")
        if offer.get("referral_url") is not None:
            https_url(offer["referral_url"], f"{where}.referral_url")
        reward = offer["reward"]
        if not isinstance(reward.get("currency"), str) or not re.fullmatch(r"[A-Z]{3}", reward["currency"]):
            fail(f"{where}.reward.currency: expected ISO 4217 code")
        amount = reward.get("amount_minor_units")
        if amount is not None and (not isinstance(amount, int) or amount < 0):
            fail(f"{where}.reward.amount_minor_units: expected non-negative integer or null")
        if not isinstance(reward.get("is_variable"), bool):
            fail(f"{where}.reward.is_variable: expected boolean")
        if not isinstance(offer["how_it_works"], list) or not offer["how_it_works"]:
            fail(f"{where}.how_it_works: expected non-empty array")
        if not isinstance(offer["sources"], list) or not offer["sources"]:
            fail(f"{where}.sources: at least one source is required")
        for j, source in enumerate(offer["sources"]):
            https_url(source.get("url"), f"{where}.sources[{j}].url")
            iso_date(source.get("checked_at"), f"{where}.sources[{j}].checked_at")
        verification = offer["verification"]
        if verification.get("status") not in VERIFICATION:
            fail(f"{where}.verification.status: invalid")
        iso_date(verification.get("verified_at"), f"{where}.verification.verified_at")
        if offer.get("last_updated") is not None:
            iso_date(offer["last_updated"], f"{where}.last_updated")

    print(f"OK: validated {len(data['referrals'])} referral offer(s)")

if __name__ == "__main__":
    main()
