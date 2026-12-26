# Which docket entry is actually new?

**Local review · December 26, 2026** · [Source before this change](https://github.com/sustany/casemagic-docs/tree/bcbe6cb44ce4cdf87820c6d6d5ecf903f7ff50f1)

The docket example passed. The checked connector uses the expected HTTPS host.

## Run it yourself

From a clean Git checkout use Python 3.12. The short example needs no account or installation of packages.

```sh
python3 review/example.py
python3 review/check.py
```

Reordering produces no alert. Entry 12 is new once. An outage preserves the last successful check, and a later text change is a correction.

These [invented snapshots](../REVIEW-EXAMPLE.md) illustrate how a reviewer can distinguish records. They do not test a live court connection or the production scheduler.

## What the checks cover

[The checker](check.py) inspects tracked text for selected credential markers, checks the required review files and tests three synthetic rejection cases. It also reads the connector configuration locally and checks the HTTPS host and path. These checks cannot rule out every security issue. Package results apply only to the dependency lists audited on the review date.

The [workflow](../.github/workflows/evidence.yml) includes checking the tracked text and running the example. This repository has no application build in this check. Look up the exact revision in [GitHub Actions](https://github.com/sustany/casemagic-docs/actions) to distinguish a hosted result from this local review.
