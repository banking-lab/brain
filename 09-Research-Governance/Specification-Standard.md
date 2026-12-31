# Specification standard

Keep each behavior in one owning note. Maintain indexes as plain Markdown tables with one row per ID, no embedded vertical bars in cells and a dash for absent optional data. Keep explanatory prose outside the data tables. Run [[Research-Methodology]] after changes.

## Evidence

The [offline checker](../scripts/research.py) scans Markdown in the eight domain directories numbered 00 through 06 and 08. It inventories inline HTTP and HTTPS citations, preserving the query and ignoring only page fragments. A new URL needs a row in [[Source-Registry]]. Use S followed by at least three digits. Retain old IDs when editions change. Put the new edition under its own URL when possible. If a rolling URL changes in place, preserve the dated earlier claim and the affected review in its research note.

Record the source ID, linked title and edition, ISO check date, review interval in days, state and bounded claim or first citing note. Imported means inventoried from existing notes. Unknown dates are allowed only for imported or unavailable sources. Verified means a reviewer inspected the actual authority and recorded exact scope, section, exclusions and date in the owning note. If the source changes another registered one, add a row to [[Source-Changes]]. End the scope with Form: scan, Form: amending, Form: scan amending or Form: text, only after looking at the pages. Text that extracts normally does not rule out a scan, because a page image can carry a recognised text layer. Use text only when the viewed pages are neither scanned nor amending. A scoped review then asks for a page-image check of every scan and amending text its rules cite, and lists links containing pdf that have no recorded form. PDFs behind other addresses are not detected. Superseded and unavailable sources remain visible. A check becomes due on the checked date plus its interval. If the source is the same when you open it again, leave its row alone and record it in [[Source-Rechecks]]. This reminder does not establish continued validity. Recheck effective dates and amendments for the actual scenario.

## Rules and references

The first cell of a definition is a unique two-to-eight-letter uppercase prefix, hyphen and at least two digits. Existing route IDs use R followed by a positive integer. Reserve these shapes for rule references. Use different IDs for invoices and events. Write condition and outcome in separate cells. For legacy exceptions see the inventory in the checker.

For each rule identify actor, permission, product, jurisdiction, preconditions, units, clock, precedence, result, posting and message effects, forbidden effects, evidence and the inconclusive outcome. Link to shared conventions when identical. For a change affecting a threshold specify whether equality passes. Describe what happens when data is absent. Never treat a research finding as approval.

In [[Coverage-Matrix]] record ID, owning wikilink, kind, space-separated source IDs, space-separated prerequisite rule IDs and a public example wikilink. Use external for supported external obligations, policy for local choices, mixed for a draft combining both. External and mixed need evidence. Mixed blocks readiness until split. Policy citations are background. Explain the choice in its owner note. Check every linked source before release. An example must explicitly mention the ID in a scenario, and a reviewer must check that it exercises the rule. A mention alone cannot demonstrate coverage.

## Review evidence

Follow [[Draft-Review]] before indexing and after each change. A link alone cannot clear the public case checks. Use the exact case header in [[Business-Rule-Template]]. Keep rule IDs in the second column of case tables to distinguish them from definitions.

## Conflict review

Compare claims only after matching actor, product, jurisdiction, event, clock, unit, inclusion boundary and effective period. For instance a user limit and a message-field maximum constrain different decisions. For matching inputs, compare disposition, postings and notices. If two outcomes conflict or precedence is unclear, register a blocking gap against both IDs, retain both sources and identify the missing evidence and follow [[Decision-Research]] before inferring an owner choice. Never silently choose the newest text. The script catches duplicate definitions and blocks indexed gaps. Semantic contradictions and omissions require review.

Use [[Knowledge-Gaps]] for open items. Assign G followed by at least three digits. List affected rules or * for a general block, the issue and the evidence required for closure. Keep closure history in prose. [[Definition-Of-Ready]] governs review and release.
