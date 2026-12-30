# Candidate skill: SOC lead qualification and evidence gate
Status: evaluated draft, not installed. Updated 2026-12-30.

## Scope
Read-only public B2B research, authorized mailbox history, evidence grading and CRM preparation. No external messages, forms, registration, scraping restricted/private portals, guessed personal emails, payments or commitments without owner approval. Respect access rules and trade eligibility; stop if unclear.

## Sequence
1. Define a generic sector and geography avoiding confidential RFQ details in external queries.
2. Discover with native search; corroborate official URLs and official page facts; Firecrawl only within included quota if helpful. If unavailable, use native search and manually assess sources; do not use unpaid deficit/paid services.
3. Classify company by legal/private status, industrial activity, potential component fit, evidence date and official procurement intake. Distinguish suspected demand from actual RFQ.
4. Identify buying role using current official leadership or public professional profiles; mark provenance and confidence; do not infer direct email addresses or claim delivery from a displayed address. Syntax/DNS checks only if allowed.
5. Deduplicate via normalized domain and authorized CRM/mail search. Log minimal facts and links privately; redact any commercial targets in a public repo.
6. Collect explicit evidence for live demand, matching supplier, written terms, compliance and approvals before further action.
7. Record audit events and approval state. Use SQLite upsert, immutable events, and an approved flag; no send integration unless specifically authorized.
8. Report quality and uncertainty. Stop if paid quota, provider authorization, commercial confidentiality or approval is missing.

## Acceptance tests
- Positive official site / fact, ambiguous third-party fact, adverse/no-result fixture.
- Duplicate lead rejected; missing source cannot become verified; default no-send state; explicit approval required.
- No outbound requests with private commercial data. No SMTP mailbox probing. No autonomous spend.
- Output fields: company, domain, activity, inferred need, source URL/date, public business channel, role/source/confidence, RFQ status, duplicate state, approval status, next step. 
