# Passive scan governance with SpiderFoot

This page describes a defensive operating pattern for SpiderFoot: passive open-source intelligence automation that correlates public data about a seed the operator owns. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Seed scans only with identifiers the organization owns or is authorized to review, such as its own domain, and prefer passive modules that query public sources over anything that touches the target directly. Record the seed, module set, API-key-backed sources enabled, start and finish times, and the approver. The output is an exposure inventory: names, addresses, certificates, and public mentions that should each map to an owner or be explained as historical or third-party.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate with a seed whose public footprint is already documented and confirm the scan rediscovers the known names without inventing current ones, then check that the offline event-normalization pattern in this cookbook parses exported events. Re-run the same seed after module or key changes and diff the results; unexplained shrinkage usually means a source silently stopped answering.

## False-positive triage

Correlation modules chain weak associations into confident-looking graphs, stale records persist, and similarly named entities merge. Triage by event type and source, verify ownership against the asset register and DNS, and label each finding confirmed, historical, vendor, or not-ours. Keep the module that produced each event attached to the finding so its reliability can be judged.

## Failure modes

Scans run long, sources rate-limit or require keys, and a self-hosted service with broad module keys is itself a sensitive asset. Bind the service conservatively, protect its stored scan history as incident-grade data, set retention limits, and record partial scans as partial. A scan that was interrupted is evidence about the sources that answered, not about the seed.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
