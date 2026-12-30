# Data format and app integration

## Endpoint

`https://raw.githubusercontent.com/ChainSmokingToker/CASHFLOW-REFERRALS/main/data/referrals.json`

## Top-level fields

- `schema_version`: compatibility version of this JSON contract.
- `catalogue_version`: monotonically increasing integer. Increment on every catalogue data release.
- `generated_at`: ISO 8601 UTC timestamp.
- `catalogue_notes`: optional human-readable context.
- `referrals`: list of referral offer records.

## Offer fields

- `id`: stable lowercase slug. Never reuse an ID for a different programme.
- `provider_name`, `category`, `regions`: identity and availability.
- `reward`: human-readable reward description, ISO 4217 currency, optional amount in minor units, variability flag and reward type.
- `summary`: plain-language overview.
- `how_it_works`: ordered steps needed to qualify.
- `eligibility`, `requirements`, `restrictions`: distinguish who can participate from what actions and exclusions apply.
- `payout`: payout method, timing, and any minimum withdrawal.
- `official_url`: provider's official programme or terms page.
- `referral_url`: optional referral landing page. Prefer the official non-personal referral landing page; never commit a user's personal code.
- `sources`: primary evidence URLs with source type and date checked.
- `verification`: review state, date, reviewer identifier and notes.
- `status`: current catalogue state.
- `last_updated`: optional date the record was edited.

## Money representation

`amount_minor_units` is an integer in the smallest unit of the named ISO currency. For GBP this is pence. Use `null` when the reward is variable, conditional, non-cash, or cannot be represented accurately by one fixed amount. Do not convert currencies inside the catalogue.

## App-side requirements

- Never infer a guaranteed reward from marketing language.
- Show the reward description, currency and variability.
- Show eligibility, actions, withdrawal conditions and verification date before the outgoing link.
- Treat all text as untrusted content; render as plain text, not HTML.
- Permit only HTTPS URLs and optionally allowlist provider domains.
- Preserve the last-known-good cache if a refresh fails or validation rejects the response.
- Keep catalogue data separate from private personal referral tracking records.
- Do not send personal financial data or referral activity to GitHub.

## Update compatibility

For additive optional fields, consider a schema version update only if old clients cannot safely ignore them. For breaking changes, increment `schema_version` and keep app compatibility explicit. The app should reject unsupported major schema versions and retain its previous cache.
