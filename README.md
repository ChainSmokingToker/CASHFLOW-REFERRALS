# CASHFLOW-REFERRALS

A community-maintainable, source-backed catalogue of referral programmes for CASHFLOW, a privacy-first Rust/Slint Android finance app.

**Coverage:** United Kingdom and international offers  
**Format:** Versioned JSON  
**Consumption:** HTTPS download, local validation, offline cache  
**Catalogue policy:** No fabricated offers, no unverified reward claims.

## Repository layout

```text
data/
  referrals.json          # Canonical catalogue consumed by the app
schemas/
  referral.schema.json    # JSON Schema contract
docs/
  DATA_FORMAT.md          # Field-by-field integration guide
  VERIFICATION.md         # Evidence and review requirements
scripts/
  validate.py             # Standard-library catalogue validator
.github/
  workflows/
    validate.yml          # Validate changes on pushes and pull requests
CONTRIBUTING.md
LICENSE
```

## App integration

The Android app should fetch:

`https://raw.githubusercontent.com/ChainSmokingToker/CASHFLOW-REFERRALS/main/data/referrals.json`

Recommended client behaviour:

1. Fetch over HTTPS only.
2. Enforce a short timeout and reasonable response-size limit.
3. Parse JSON and validate the schema/version before accepting it.
4. Reject malformed data and preserve the last-known-good local catalogue.
5. Store the successful catalogue in app-private storage.
6. Refresh only when online and according to a user-configurable schedule.
7. Display each offer's verification date and source links.
8. Treat all catalogue text and URLs as untrusted input. Allow only HTTPS URLs and show the destination domain before opening.

The catalogue is public data. Never put personal finance records, referral identities, credentials, API keys, private referral codes, or user tracking data in this repository.

## Catalogue status

Release 6 contains 36 referral programme records across banking, cashback, shopping, surveys, software and other services. New entries were discovered through UK referral directories and independently checked against provider-owned referral pages, FAQs or terms before inclusion. Directory listings are discovery leads, not authoritative evidence. Variable and invitation-only rewards are labelled accordingly; non-cash benefits are not presented as withdrawable money. Rewards and eligibility can change, so the app must show verification dates and direct users to current provider terms. Additions should meet the evidence requirements in [docs/VERIFICATION.md](docs/VERIFICATION.md).

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/VERIFICATION.md](docs/VERIFICATION.md), and [docs/DATA_FORMAT.md](docs/DATA_FORMAT.md).

## Licence

The catalogue data and repository documentation are released under the MIT License. Third-party names, logos, trademarks and programme terms remain the property of their respective owners. Inclusion does not imply endorsement.

## Disclaimer

Referral offers are controlled by third parties and can change or end without notice. Rewards are not guaranteed. Users must check the provider's current terms and confirm their own eligibility before signing up.
