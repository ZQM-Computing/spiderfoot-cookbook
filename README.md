# SpiderFoot Cookbook — normalize offline passive OSINT event fixtures

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

## Purpose and scope

A **SpiderFoot cookbook** for passive OSINT automation as a service. The examples use a bundled offline event fixture; they do not run SpiderFoot or perform a scan. Keep service bindings, firewall policy, and module API keys in deployment-specific configuration rather than public cookbook documentation. It is intended for OSINT practitioners who automate passive collection behind a private service. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** SpiderFoot patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository has no GitHub Actions workflow. The documented local standard-library tests cover the offline event normalization and JSON serialization only; they do not execute SpiderFoot, contact data sources, or validate live scan results.

## Who this is for

OSINT practitioners who automate passive collection behind a private service.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- SpiderFoot 4.0.0
- A service host (Windows service pattern as on the fleet)
- Module API keys, kept out of repos, for the modules that need them

## Quickstart

The only runnable pattern normalizes a bundled offline SpiderFoot event fixture. From the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

Expected result: the fixture event is normalized into type, value, and module fields and serialized as JSON. No credentials, network calls, or SpiderFoot binary are required. The pattern does not launch SpiderFoot, perform a scan, contact data sources, or validate live results. Live-tool passes remain planned.

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Normalize a SpiderFoot event into type/value/module. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
spiderfoot-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [theharvester-cookbook](https://github.com/ZQM-Computing/theharvester-cookbook) — Passive reconnaissance: domains, emails, and hosts from public sources
- [amass-cookbook](https://github.com/ZQM-Computing/amass-cookbook) — Passive subdomain enumeration and graph output
- [shodan-cookbook](https://github.com/ZQM-Computing/shodan-cookbook) — Internet-device search from the command line

## Validation

The repository has no GitHub Actions workflow. The documented local standard-library tests cover offline event normalization and JSON serialization only. They do not execute SpiderFoot 4.0.0, launch a service, perform a scan, contact modules/data sources, or validate live event coverage. Fleet service deployment observations are not tests of this cookbook.

## Coordinate reference systems and spatial semantics

The offline event fixture normalizes OSINT event fields and does not implement spatial analysis. No CRS/SRID, axis order, or measurement units apply. Do not treat an IP address, hostname, or domain as a verified physical location; any geolocation enrichment requires a separate source, provenance, uncertainty, and privacy review.

## Data provenance and licensing

The bundled event is an offline fixture, not a real scan result. The repository does not run SpiderFoot or perform scans. For any separately authorized live collection, retain module/source identity, retrieval timestamp, target scope, and source terms; distinguish observed events from inferred relationships. Repository code and fixture are MIT-licensed; SpiderFoot, modules, and collected third-party data retain their own licenses and terms.

## Performance and operational limits

The tests cover one offline event normalization path and JSON serialization. They do not measure scan throughput, module concurrency, service availability, queue growth, result completeness, or long-running operation. The live-tool patterns remain planned. No production performance or coverage claims are established.

## Security

Keep service bindings, firewall policy, and module API keys in deployment-specific configuration, not public cookbook documentation or source control. Restrict SpiderFoot service access to trusted networks, apply authentication and least privilege, and avoid exposing an unauthenticated management interface. Limit research to authorized scope and passive sources where that is the intended workflow. Review event values for personal data and sensitive infrastructure before retention or publication.

## Relationships

- **Passive reconnaissance:** [theHarvester cookbook](https://github.com/ZQM-Computing/theharvester-cookbook) and [Amass cookbook](https://github.com/ZQM-Computing/amass-cookbook) document separate offline result-normalization fixtures; they are not dependencies.
- **Web collection:** [Scrapy cookbook](https://github.com/ZQM-Computing/scrapy-cookbook) covers permitted site scraping, which is a distinct workflow.
- **Documentation relationship:** [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks) indexes the series.

## Maintenance

Maintained independently by ZQM Computing. The documented upstream target is SpiderFoot 4.0.0 for future live-tool patterns; the current offline fixture and tests use Python's standard library. There is no Actions workflow. Keep live scan/service behavior explicitly unverified until tested in an isolated authorized environment.

## License

MIT — see [LICENSE](LICENSE). SpiderFoot, modules, and external data retain their own terms.

## Validation

The repository has no GitHub Actions workflow. The documented local standard-library tests cover offline event normalization and JSON serialization only. They do not execute SpiderFoot 4.0.0, launch a service, perform a scan, contact modules/data sources, or validate live event coverage. Fleet service deployment observations are not tests of this cookbook.

## Coordinate reference systems and spatial semantics

The offline event fixture normalizes OSINT event fields and does not implement spatial analysis. No CRS/SRID, axis order, or measurement units apply. Do not treat an IP address, hostname, or domain as a verified physical location; any geolocation enrichment requires a separate source, provenance, uncertainty, and privacy review.

## Data provenance and licensing

The bundled event is an offline fixture, not a real scan result. The repository does not run SpiderFoot or perform scans. For any separately authorized live collection, retain module/source identity, retrieval timestamp, target scope, and source terms; distinguish observed events from inferred relationships. Repository code and fixture are MIT-licensed; SpiderFoot, modules, and collected third-party data retain their own licenses and terms.

## Performance and operational limits

The tests cover one offline event normalization path and JSON serialization. They do not measure scan throughput, module concurrency, service availability, queue growth, result completeness, or long-running operation. The live-tool patterns remain planned. No production performance or coverage claims are established.

## Security

Keep service bindings, firewall policy, and module API keys in deployment-specific configuration, not public cookbook documentation or source control. Restrict SpiderFoot service access to trusted networks, apply authentication and least privilege, and avoid exposing an unauthenticated management interface. Limit research to authorized scope and passive sources where that is the intended workflow. Review event values for personal data and sensitive infrastructure before retention or publication.

## Relationships

- **Passive reconnaissance:** [theHarvester cookbook](https://github.com/ZQM-Computing/theharvester-cookbook) and [Amass cookbook](https://github.com/ZQM-Computing/amass-cookbook) document separate offline result-normalization fixtures; they are not dependencies.
- **Web collection:** [Scrapy cookbook](https://github.com/ZQM-Computing/scrapy-cookbook) covers permitted site scraping, which is a distinct workflow.
- **Documentation relationship:** [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks) indexes the series.

## Maintenance

Maintained independently by ZQM Computing. The documented upstream target is SpiderFoot 4.0.0 for future live-tool patterns; the current offline fixture and tests use Python's standard library. There is no Actions workflow. Keep live scan/service behavior explicitly unverified until tested in an isolated authorized environment.

## License

MIT — see [LICENSE](LICENSE). SpiderFoot, modules, and external data retain their own terms.
