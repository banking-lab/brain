# Shared control research history
2026-12-28 · Historical snapshot for [[Payment-Control-Evidence]]. Both assessments passed the evidence check for simulated design choices before retirement. Their revisions identify the reviewed inputs at that time. The gaps concerned missing definitions and public cases. Neither policy has independent review or owner approval.
## Knowledge Gaps

| Gap | Affected rules | Open issue and consequence | Evidence needed to close |
|---|---|---|---|
| G005 | MSG-01 MSG-02 | The R2 run boundary is specified in ENT-06. Other products sharing the same records still need retry and network lifetime review. | Define retry expiry, restart behavior and conflicting payload handling across channels. |
| G006 | CFG-05 ACC-01 | Direct instant permissions are specified. Shared account and operator rights outside R2 still need review. | Produce an actor and action matrix with refusal examples. |
## Decision Research

| Gap | Route | Evidence revision | Binding constraints | Conflict analysis | Remaining uncertainty | Disposition or residual choice |
|---|---|---|---|---|---|---|
| G005 | choice | 1b88fd25dfb6bd9473b6ec9b887178149fd78ac347bf92985d6ec0548453e6d1 | Trace the original and never replay its funding effect. | The UK 24-hour and TIPS five-day periods apply to different objects. | No common lifetime for the simulator customer key was established. | Compare a run-scoped key with a time-expiring key and durable tombstone for direct simulated orders. |
| G006 | choice | 178a4f621fa06e7c91212744d761ac43fd8764ff390fdf7ce3fec0410e97e164 | Require payer authority, receipt cutoff and scoped access. | Corporate mandates and operator privileges differ from customer consent. | No unique internal role design follows from these sources. | Compare assigned inquiry-only staff with separately delegated intervention roles for the lab. No real deployment. |
## Evidence Search

| Entry | Gap | Layer | State | Source | Checked | Issuer | Clause or search path | Applicable scope | Finding and limits |
|---|---|---|---|---|---|---|---|---|---|
| E004 | G005 | scheme | context | S063 | 2026-12-28 | EPC | §§2.1 and 2.8.1 | Single instant interbank instruction and investigation | The original instruction and status request have different purposes. This comparison does not establish customer retry expiry. |
| E005 | G005 | standard | context | S076 | 2026-12-28 | Open Banking UK | v4.0.1 Idempotency | UK third-party POST | 24 hours per third party and unchanged payload on covered endpoints only. |
| E006 | G006 | law | context | S079 | 2026-12-28 | EU | Article 21(a–b) | In-scope financial entities | Least privilege and segregation constrain the roles. |
| E012 | G005 | law | context | S078 | 2026-12-28 | EU | Article 29 | Electronic payment events | Separate traceable sessions and transaction records, no customer key lifetime inferred. |
| E013 | G005 | guidance | context | S069 | 2026-12-28 | European Commission | Question 61 | Technical rejection of instant order | No automatic reissue. Preserve distinction between retry lookup and new order. |
| E014 | G005 | operator | context | S053 | 2026-12-28 | ECB | Retention Period and footnote 28 | TIPS originator BIC and reference | Five calendar days with possible later detection. No permission to resend. |
| E015 | G005 | bank | context | S074 | 2026-12-28 | Revolut | Bank transfer request ID | Business API | Request ID prevents repeat processing. |
| E016 | G005 | bank | context | S075 | 2026-12-28 | Solaris | Transfer reference | Ordinary SCT API | Reference acts as key in this interface only. |
| E017 | G006 | guidance | context | S085 | 2026-12-28 | EBA | 2019_4693 final answer | Corporate initiation through third party | Account provider assesses exemption. No blanket exemption in direct simulation. |
| E018 | G006 | scheme | context | S050 | 2026-12-28 | EPC | pp. 14–15 steps 1–3 | SCT Inst | Customer authorization distinct from service authority. |
| E019 | G006 | operator | context | S053 | 2026-12-28 | ECB | §1.2.3 | TIPS access rights | Both operation and data scope must be authorized. |
| E020 | G006 | standard | context | S076 | 2026-12-28 | Open Banking UK | Intent and permissions | Third-party resources | Resource grants do not imply universal access. |
| E021 | G006 | bank | context | S080 | 2026-12-28 | BNP Paribas Fortis | Mandate example | Business accounts | Read, prepare and sign can be separate. |
| E022 | G006 | bank | context | S081 | 2026-12-28 | KBC | Powers of attorney | Business accounts | Account and countersign rights configurable. |
| E023 | G006 | law | context | S077 | 2026-12-28 | EU | Arts 64, 80, 97 | Immediate remote consumer orders | Consent, receipt and strong authentication differ. Exceptions excluded. |
| E024 | G006 | law | context | S078 | 2026-12-28 | EU | Article 5 | Remote payments subject to dynamic linking | Bind amount and payee to authentication. |
| E025 | G006 | law | context | S082 | 2026-12-28 | France | L133-6, L133-8 I and L133-44 | French direct orders | Receipt is the default revocation cutoff. |
| E026 | G006 | law | context | S083 | 2026-12-28 | Belgium | VII.32 and VII.50 | Belgian 2018 act, mirrored text | Default receipt cutoff subject to exceptions. No claim of consolidated coverage. |
| E027 | G006 | law | context | S084 | 2026-12-28 | Morocco | Article 77 | Internal controls of Moroccan bank | Risk controls required. Does not assign simulator roles. |
| E028 | G005 | law | context | S077 | 2026-12-28 | EU | Article 72 | Disputed execution | Evidence required, no inference of a specific retry lifetime. |
| E029 | G005 | law | context | S082 | 2026-12-28 | France | L133-23 | Disputed execution | Keep evidence of the original event. |
| E030 | G005 | law | context | S083 | 2026-12-28 | Belgium | VII.42 | Disputed execution in 2018 text | Execution evidence distinct from retry policy. |
| E031 | G005 | law | context | S084 | 2026-12-28 | Morocco | Article 77 | Internal controls | No customer key lifetime inferred from general controls. |
