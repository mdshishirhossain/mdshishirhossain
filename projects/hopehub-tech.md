# HopeHub Tech

[Open the website](https://hopehubtech.com.bd/) · [All products](https://hopehubtech.com.bd/products)

## Local tools and shared workspaces

### [Arc CRM](https://hopehubtech.com.bd/pipeline)

Set a $12,000 target and a $1,000 deal size. At a 25% win rate, plan for 48 opportunities. Track the next action and owner in the agenda.

### [Relay](https://hopehubtech.com.bd/relay)

Mask contact details in a request, assign priority and route the ticket. An editor can draft an AI-assisted reply, but only an owner can approve it.

### [Wayline](https://hopehubtech.com.bd/freight)

Compare stock with demand during the lead time. Track purchase receipts, transfers and dispatches, then export a shipment manifest.

### [Canopy](https://hopehubtech.com.bd/signal)

Import a date, segment and value CSV. Compare monthly totals with a 3, 6 or 12-month linear projection. Missing months stay visible in the file check.

### [Margin](https://hopehubtech.com.bd/folio)

Write locally or open a shared library. Review versions, recover older text and resolve overlapping edits before publishing.

## Comparing two software quotes

Before comparing prices, give both suppliers the same acceptance test. The [software RFP template](https://hopehubtech.com.bd/software-rfp-template) offers three editable examples. For a tracking project, try the [UniBus pilot](https://hopehubtech.com.bd/transit) and ask how the proposed system handles a delayed location update.

A $1,200 saving on the build disappears after eight months if support costs $150 more each month. Try [the cost calculator](https://hopehubtech.com.bd/compare-quotes) at six and twelve months to see the cheaper option switch. Amounts stay in the browser. The [client portal case study](https://hopehubtech.com.bd/studio-case) shows how an editable brief moves into review.

## Design decisions

- A first visit starts in the browser. Tasks such as masking contact information or reading a CSV do not need a workspace.
- A member can link Google after joining. Recovery invalidates the old key and active sessions. An owner can revoke a membership independently.
- A revision check rejects stale updates. Margin combines edits to separate spans when it can and provides a review step if two writers change overlapping text.
- Large workspace records are split across D1 rows, with a conditional version update and part replacements in a single transaction.
- The bilingual assistant shows selected passages before sending them to Workers AI. Users can disable recent-message context or clear their chat.

## How I checked the work

I compared outputs at 390 and 1920 pixel browser widths. The sales calculator returned 48 opportunities for a $12,000 goal, a $1,000 average deal and a 25% win rate. A three-month series of 20, 25 and 30 projected 35 for the next month.

In Arc CRM I verified message delivery between two browser tabs and recovered a test workspace using a single-use code. A separate local SQLite test round-tripped 5.6 MB of Bengali text and emoji and rejected an outdated write. The local results do not predict production throughput.

## Scope

These are first-party products. Source repositories and customer data are private. Workspace storage and AI usage are bounded, and a reviewer remains responsible for AI-generated replies.
