# CaseMagic · Follow a federal court docket

A new filing can change the record. A second copy of an old filing should not look like news. CaseMagic checks U.S. federal district court dockets on a schedule and keeps a saved case record called a **Case Passport**.

[Compare two fictional snapshots](REVIEW-EXAMPLE.md) · [Connect an assistant](#add-it-to-your-client) · [Explore the tools](#tools)

## Which docket entry is actually new?

`python3 review/example.py`

Reordering produces no alert. Entry 12 is new once. An outage preserves the last successful check, and a later text change is a correction.

[Reproduce the checks](review/RESULTS.md) · [GitHub runs](https://github.com/sustany/casemagic-docs/actions)

## Choose a starting point

| Goal | First step | What to check |
| --- | --- | --- |
| Look up a case once | Use `find_federal_case` with a public case number and court. | Match the court and number before relying on the result. |
| See what changed | Compare `get_recent_case_activity` with the earlier record. | Identify the entry, source and time of the last check. |
| Follow a case | Sign in, save the case and choose `watch_case`. | Confirm which case is being watched and how to stop. |

A quiet interval means the check found no new entries through the stated time. A failed refresh leaves the interval unknown. Check the original court record before relying on a deadline.

This repository documents a hosted service. It contains no court database or server implementation.

## Connection details

| | |
|---|---|
| Endpoint | `https://casemagic.ai/mcp` |
| Transport | Streamable HTTP (JSON-RPC over POST), stateless |
| Protocol versions | 2025-06-18, 2025-03-26 |
| Auth | OAuth 2.1, authorization code + PKCE (S256), dynamic client registration. Six read-only tools need no auth. |
| Server card | https://casemagic.ai/.well-known/mcp/server-card.json |
| Registry name | `io.github.sustany/casemagic` |
| Full tool reference | https://casemagic.ai/llms-full.txt |
| Website | https://casemagic.ai |

## Add it to your client

**ChatGPT, Claude, Gemini, Grok, Perplexity:** add a custom connector with the address `https://casemagic.ai/mcp`. There is a step-by-step page for each at https://casemagic.ai/integrations.

**Cursor:** [![Add to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=casemagic&config=eyJ1cmwiOiJodHRwczovL2Nhc2VtYWdpYy5haS9tY3AifQ%3D%3D)

**VS Code:** [Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=casemagic&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fcasemagic.ai%2Fmcp%22%7D)

**Cline:** see [llms-install.md](llms-install.md).

**Any other client:**

```json
{
  "mcpServers": {
    "casemagic": { "type": "http", "url": "https://casemagic.ai/mcp" }
  }
}
```

## Tools

Watching and the Case Passport (need a CaseMagic account; 7-day free trial):

| Tool | What it does |
|---|---|
| `watch_case` | Begin monitoring a saved case for new filings. |
| `create_case_passport` | Save a case to the account, creating its Case Passport. |
| `get_case_passport` | Load the persistent record of a saved case. |
| `get_case_updates` | What has changed since a given time, for one case or every case the account follows. |
| `get_case_mail` | Read the correspondence sent to the case address. |
| `send_case_mail` | Draft a message for the person to review and send. It never sends one itself. |
| `stop_watch` | Stop monitoring a saved case. |

Reading a federal docket (free, no account, no token):

| Tool | What it does |
|---|---|
| `find_federal_case` | Find a federal case by number or name; court, judge, status and latest activity. |
| `get_case_status` | Judge, filing date, open or closed, nature of suit. |
| `get_recent_case_activity` | The most recent docket entries, with the text the court published. |
| `explain_docket_entry` | One docket entry in full, with the entries around it. |
| `get_case_documents` | Entries that have a document available, with a link where one is free. |
| `get_case_deadlines` | Dates the docket states, plus post-judgment and appeal deadlines from the federal rules. |

For a no-account walkthrough, start with the [fictional record](REVIEW-EXAMPLE.md).

## Scope and limits

- US federal district courts only. No state, county or traffic courts.
- Every answer says where it came from and when the docket was read. It is not real time.
- CaseMagic reports what a court source says. It is not a law firm and does not give legal advice.

## Browse federal cases on the web

The same court data is published as public pages, free and without an account:

- [Every federal district court](https://casemagic.ai/courts), each with the cases that moved there recently
- [Companies sued in federal court lately](https://casemagic.ai/sued) and [plaintiffs filing many suits](https://casemagic.ai/plaintiffs)
- [Federal filings by day](https://casemagic.ai/filings)
- Guides by kind of case: [credit report lawsuits](https://casemagic.ai/lawsuits/credit-report-lawsuits), [immigration delay lawsuits](https://casemagic.ai/lawsuits/immigration-delay-lawsuits), [immigration detention habeas petitions](https://casemagic.ai/lawsuits/immigration-detention-habeas), [Social Security appeals](https://casemagic.ai/lawsuits/social-security-appeals), [Strike 3 Holdings lawsuits](https://casemagic.ai/lawsuits/strike-3-holdings-lawsuits)
- [Look up a federal case by number](https://casemagic.ai/federal-case-number-lookup)
- [Strike 3 Holdings IP address lookup](https://casemagic.ai/strike-3-ip-lookup): has your IP address been named in a new Strike 3 case?
- [Guía en español: habeas corpus para una persona detenida por ICE](https://casemagic.ai/es/habeas-corpus-detencion-migratoria)

## Links

[Pricing](https://casemagic.ai/pricing) · [Privacy](https://casemagic.ai/privacy) · [Terms](https://casemagic.ai/terms) · [Security](https://casemagic.ai/security) · Support: support@casemagic.ai
