# SOC First Deal — capability re-evaluation (2026-12-30)
Public, sanitized evaluation. No customer identities, RFQ routes, prices, email history or personal contact records are included. This is an assessment, not approval to resume or send messages.

## Decision
Pivot to narrow, standard non-safety-critical industrial mechanical/MRO parts, subject to eligibility and buyer/supplier confirmation. Keep the old container sales automation paused. Requalification only after owner approval; no automatic outreach or spending.

## Sources and historical baseline
Central skill registry/previous evaluations (127 indexed entries, 118 unique IDs), prior project documentation and mailbox/schedule records were reviewed privately. The previous phase established buyer interest and supplier interaction, but no documented completed transaction or commission, and had inventory mismatch, slow responses, weak portal automation and weak written brokerage protection. A later inbound demand existed but no matching supply was confirmed. Full commercial details are retained privately.

## Reproducible evaluation
Public search fixtures used unrelated public company/contact facts and a nonexistent domain; no private deal parameters were submitted. Each positive fixture earned one point for the official URL and one for the exact fact in the official result itself; negative earned one for no result. Single sample per fixture; not general accuracy or SLA.

| Tool | strict evidence | operational calls | elapsed median | cost/status |
|---|---:|---:|---:|---|
| Native web search | 4/5 | 3/3 | 255 ms | available in current plan; no extra charge observed |
| Firecrawl search | 2/5 | 3/3 | 2663 ms | included credits consumed; no new payment |
| TinyFish | not tested | wallet check only | n/a | blocked by insufficient wallet; no run |
| Agent Reach | not tested this run | unavailable executable | n/a | MIT; previous Exa quota failure; v1.6.3 source reviewed |
| Apollo | not tested | connector absent | n/a | no purchase/installation |
| Playwright + system Chromium | not graded | synthetic launch failed | n/a | bundled browser missing; system launch failed |
| Obscura | not tested | executable absent | n/a | prior benchmark not current proof |
| Gmail | read-only access successful | 2 mailboxes | not timed | no outgoing mail; sending limits not tested |

Offline synthetic extraction (3 fixtures x 3 repetitions per engine; 27/27 exact checks each):
Python stdlib 0.172 ms median, 14.75 MiB; lxml 17.353 ms median, 17.43 MiB; cold import included, tiny fixtures only, no extrapolation. SQLite 3.55.0 4/4 duplicate/approval checks. See bench.py and bench.csv. Different task categories must not be ranked as interchangeable. On offline fixture score stdlib 100 vs lxml 78.661; public web strict evidence Native 80% vs Firecrawl 40%.

## Open-source candidates (document review, not installed or live-tested)
- Agent Reach v1.6.3 (MIT): https://github.com/Panniantong/Agent-Reach/releases/tag/v1.6.3 — external quota dependencies; validate channel-specific calls, no confidential terms in third-party search.
- SearXNG (AGPL): https://github.com/searxng/searxng — self-host search; uptime, upstream quota, hosting burden.
- EspoCRM (AGPL): https://github.com/espocrm/espocrm — CRM if volume justifies hosting; current SQLite + existing mailbox sufficient.
- Activepieces (MIT core, EE separate): https://github.com/activepieces/activepieces — local workflows later; external connectors/hosting potentially cost.
- python-email-validator (Unlicense): https://github.com/JoshData/python-email-validator — syntax and DNS, not mailbox ownership or deliverability; do not SMTP-probe.
- SQLite (public domain): https://sqlite.org/ — verified offline. Python stdlib (verified offline).
- New candidate workflow: soc-lead-qualification.md (evaluation/operating procedure, not installed).

## Readiness
Weighted diagnostic assessment, not historical measured KPI or conversion probability. Scores compare reconstructed prior state to todays research-only pivot readiness.

| Capability | weight | prior | now |
|---|---:|---:|---:|
| Market research |12|7|10|
| Lead discovery |15|8|12|
| Company extraction |10|7|9|
| Buying-role identification |12|3|7|
| Contact validation |12|4|6|
| Opportunity analysis |16|5|7|
| CRM |12|6|8|
| Sales automation |11|4|5|
| Total |100|44|64|

Real prospect mission: five new private-company prospects researched from public sources; five official company contact paths; three published general business email addresses/categories, three identifiable supplier intake paths (overlap); zero direct verified buyer mailboxes and zero current RFQ confirmations. One official procurement executive and one name supported by public professional profiles. A corporate path is not a validated mailbox. No outreach, registration, or payment. No purchase or automatic sales activation.

## Gates
1. Confirm specific current demand, part number/specification, quantity, date, location and permitted trade.
2. Verify two supplier options, validity, lead time, quality and terms.
3. Obtain written brokerage/referral framework before sharing counterparty details; no false claims or funds handled.
4. User approves each external message/action and any spend; maintain existing mailbox threads/labels, never delete.
5. Check approved contact, response and human review; stop on unclear legal/trade eligibility.
Target >=80/100 plus all hard gates before any deal-execution automation. 
