# Evidence searches by question

Record one investigation per row under the conventions in [[Decision-Research]]. See [[Payment-Control-Evidence]], [[European-Credit-Transfers]] and [[Payment-Messages]] for the check scope and exclusions.

| Entry | Gap | Layer | State | Source | Checked | Issuer | Clause or search path | Applicable scope | Finding and limits |
|---|---|---|---|---|---|---|---|---|---|
| E001 | G002 | law | context | S051 | 2026-12-28 | EU | Article 5a(5)–(6) | BE and FR instant EUR, single immediate order | Restoration and user limits are separate duties. The inspected clauses do not specify unresolved counter usage. |
| E002 | G002 | guidance | context | S069 | 2026-12-28 | European Commission | Questions 58, 60, 63–64 | Same payer across initiation channels | No inquiry grace period. Shared limits across channels do not settle rollover or late usage. |
| E003 | G002 | scheme | context | S050 | 2026-12-28 | EPC | §4.2.3 D and p. 38 | SCT Inst without confirmation | Restore and notify while keeping settlement certainty. No conclusion on the daily counter. |
| E007 | G002 | guidance | context | S072 | 2026-12-28 | Banque de France | FAQ on limits | French accounts | Distinguish account terms from user choice. No rule for silence identified. |
| E008 | G002 | operator | context | S053 | 2026-12-28 | ECB | §1.5.2.1 | TIPS model with reservation | Settlement capacity is not retail customer usage. |
| E009 | G002 | standard | excluded | S073 | 2026-12-28 | Open Banking UK | PeriodicLimits | UK domestic VRP | Calendar and consent periods are VRP-specific. |
| E010 | G002 | bank | context | S070 | 2026-12-28 | BNP Paribas Fortis | Instant limit FAQ | Belgian accounts | Per-account daily figure, no disclosed timeout transition. |
| E011 | G002 | bank | context | S071 | 2026-12-28 | Solaris | Daily Limit and daily_used | SEPA instant API | Successful executions on UTC day, same-day returns excluded. No disclosure of unresolved holds. |
| E032 | G002 | standard | context | S068 | 2026-12-29 | EPC | ISO 20022 pacs.008 usage p. 18 | SCT Inst interbank field | One amount range does not prescribe daily aggregation. |
| E033 | G002 | guidance | context | S069 | 2026-12-28 | European Commission | Question 70 | PSP spending limits | Do not infer a user counter transition from channel controls. |
| E034 | G002 | operator | context | S086 | 2026-12-28 | ClearBank | Introduction and delayed outbound simulation | Client-managed limits | Delay available without retail counter control. |
| E035 | G002 | bank | context | S087 | 2026-12-29 | Solaris | Sandbox testing | Outgoing transfers | An unlisted IBAN leaves a transfer in READY_FOR_CLEARING pending scheme confirmation. No restoration or second-order outcome documented |
| E036 | G002 | implementation | excluded | S088 | 2026-12-28 | Mambu | Timeout in seconds | Incoming payments | Wrong direction for payer admission. |
| E037 | G002 | implementation | context | S089 | 2026-12-28 | Mandas | Recursive tree edfac6a | SEPA simulator | No inspectable implementation in this tree. |
| E038 | G002 | implementation | context | S090 | 2026-12-28 | ScalaScript | Section v1.55.2 and recursive tree fb05dec | SCT Inst integration test search | Test proposals without a matching observed trace. |
| E039 | G002 | guidance | context | S091 | 2026-12-28 | EBA | Final answer paragraphs on Article 5a(6) and Article 68(1) | User limits versus instrument limits | Distinguish the shared user limit from any additional channel controls. No treatment of pending usage after restoration. |
| E040 | G002 | law | context | S051 | 2026-12-28 | EU | Article 5a(4)(b), (5) and (6) | Outbound instant EUR | Reserve or debit at initiation. Restoration and maximum are separate provisions. |
| E041 | G002 | scheme | context | S092 | 2026-12-28 | EPC | Steps 1, 2 and 8 pp. 14–16 | No confirmation within ten seconds | Lift payer reservation and maintain bank cover. No retail usage transition specified here. |
| E042 | G002 | implementation | context | S093 | 2026-12-28 | Oracle | PDF pp. 11, 29, 67 | Outgoing SCT Inst | Deposit amount block and missing-response investigation. No combined daily admission trace. |
| E043 | G002 | implementation | excluded | S094 | 2026-12-28 | Marqeta | Velocity controls and pending status | Card transfer | Pending counts in rolling limit. Different rail, window and control. |
| E044 | G002 | law | context | S077 | 2026-12-29 | EU | PSD2 Article 79(1)–(2) | Refusal of authorised order | Verify contractual conditions, legal prohibition and notification. Does not define daily aggregation. |
| E045 | G002 | scheme | context | S092 | 2026-12-28 | EPC | §4.2.3 p. 32 and §4.4 pp. 47–48 | Missing SCT Inst confirmation | Optional inquiry just after nine seconds can recover a result or prove non-delivery. No guaranteed investigation completion or daily counter rule. |
| E046 | G002 | guidance | context | S069 | 2026-12-28 | European Commission | Questions 63–65 | Customer or account scope | Either aggregation scope is possible. This separate design choice does not establish discretion over unresolved usage. |
| E047 | G002 | bank | context | S095 | 2026-12-28 | KBC | Status after ten seconds and transaction limit | Belgian retail instant transfer FAQ | Unknown status followed by final notification. Customer transaction limit at account level applies across channels. No daily counter transition during silence. |
| E048 | G002 | bank | context | S096 | 2026-12-28 | Banque Populaire Occitane | Page 2, outgoing instant transfers and paragraph c | French deposit account amendment effective 9 October 2025 | Releases reserved funds without confirmation at ten seconds. Remote banking ceilings are addressed separately. Historical amendment, no post-restoration admission formula. |
| E049 | G002 | bank | context | S097 | 2026-12-28 | Belfius | Limite pour vos paiements instantanés | Belgian retail payment limits | Global limit across accounts includes instant transfers. Additional instant-specific daily or transaction setting available. Scope of the additional counter cannot be inferred from the global control. |
| E050 | G002 | operator | context | S098 | 2026-12-28 | Ballina Credit Union | Section 1, Giving an order for payment | Irish member terms for SCT Inst from October 2025 | Describes restoration after ten seconds and reserves a right to debit on later confirmed success and payment. Irish contractual example only. No BE or FR collection authority or pending cap rule. |
| E051 | G002 | guidance | option:K002 | S069 | 2026-12-28 | European Commission | Questions 63–65 | Scope of a user limit | Payment service providers may apply the limit by account or customer. No permission about pending usage. |
| E052 | G002 | scheme | option:K003 | S092 | 2026-12-28 | EPC | §4.2.3 p. 32 and §4.4 | Inquiry timing | The originator bank may start investigation just after the ninth second or wait. Restoration remains mandatory. |
| E053 | G002 | scheme | context | S099 | 2026-12-28 | EPC | 11 December 2026 SCT Inst register | Geographical screening | See [[Sepa-Instant-Country-Review]] for date filters and results. Participation cannot establish retail sending or a counter rule. |
| E054 | G002 | bank | searched | - | 2026-12-28 | Multiple publishers | [[Sepa-Instant-Country-Review]] search terms and dated source links | 41 countries and 16 territories in S037 | Some leads cover only generic or parent-country material. No exact decision found in the passages reviewed. |
| E055 | G002 | bank | context | S126 | 2026-12-28 | OTP banka | SI October 2026 consumer terms p. 21 | Consumer instant transfers | Return then reserve again under authorization for up to 24 hours. No daily usage transition or observation of effective access. |
| E056 | G002 | bank | context | S100 | 2026-12-28 | BKS Bank Slovenia | SI October 2025 consumer terms pp. 25–26 | Consumer instant transfers | New reservation for up to 24 hours. Historical edition only. No second admission rule. |
| E057 | G002 | bank | context | S101 | 2026-12-28 | BKS Bank Slovenia | SI June 2026 definition and §3.6.3.1 | Consumer instant transfers | Daily sum refers to executed payments across account channels. No pending gate identified. Earlier reservation language unconfirmed in this section. |
| E058 | G002 | bank | context | S102 | 2026-12-28 | Primorska hranilnica Vipava | SI October 2025 consumer terms before §9.3 | Consumer instant transfers | Conditional return language and authorization to reserve again pending result. No comparable duration or daily admission outcome established. |
| E059 | G002 | bank | context | S112 | 2026-12-28 | DKB | DE business account FAQ on instant limits | Business transfers | General transfer or file limit first and additional account limit across channels. Business setting only. No pending daily comparison. |
| E060 | G002 | bank | excluded | S156 | 2026-12-28 | BKS Bank Slovenia | 30 March 2026 notice | Consumer terms effective 1 June | Links to S101. Establishes edition only. |
| E061 | G002 | guidance | excluded | S157 | 2026-12-28 | German banking association | General conditions overview | General and product terms | No paired payment outcome in overview. |
| E062 | G002 | guidance | excluded | S158 | 2026-12-28 | Ombudsfin | Annual report 2025 §4.1.5 | Belgian fraud recovery | Different trigger from ordinary missing confirmation. |
| E063 | G002 | implementation | excluded | S159 | 2026-12-28 | Oracle | Table 5-3 | Digital Experience retail limits | Shows utilized and available totals without an admission trace. |
| E064 | G002 | scheme | excluded | S037 | 2026-12-28 | EPC | Geographic list v8.0 | Search perimeter | Lists countries and territories. Does not establish applicable conduct rules. |
| E065 | G014 | law | context | S077 | 2026-12-29 | EU | Arts 78–89 | Direct consumer EUR | Burden and remedy distinguish failure and lateness. No specific message timer. |
| E066 | G014 | law | context | S083 | 2026-12-29 | Belgium | VII.55/3 | Direct order | Prompt restoration where liable. Historical reproduction. |
| E067 | G014 | law | searched | - | 2026-12-29 | France | S171 L133-22 I online access | Direct order | Article and code PDF blocked. E121 recovers the same article ID independently via DILA. |
| E068 | G014 | guidance | context | S164 | 2026-12-29 | Banque de France | Délai | Electronic classic | D+1 without automatic proof rule |
| E069 | G014 | scheme | context | S160 | 2026-12-29 | EPC | CT‑01.03R | Reject | CSM send can follow D+1 |
| E070 | G014 | operator | context | S161 | 2026-12-29 | EBA CLEARING | CGS features | STEP2 | Funding queue, no retail liability decision |
| E071 | G014 | standard | context | S067 | 2026-12-29 | EPC | §2 | Interbank | Reject or return purpose distinct from liability |
| E072 | G014 | bank | context | S168 | 2026-12-29 | Belfius | §50 | BE payer | Proof and immediate remedy if responsible |
| E073 | G014 | bank | context | S169 | 2026-12-29 | Crédit Agricole | §3-2-1-3 | FR retail historical | Prompt restoration after bad execution |
| E074 | G014 | bank | context | S167 | 2026-12-29 | ING | Transfer FAQ | DE retail | Closed account return is different |
| E075 | G014 | bank | context | S166 | 2026-12-29 | BoursoBank | Friday scenario | FR retail | Visibility and proof requests only |
| E076 | G014 | implementation | context | S163 | 2026-12-29 | Oracle | Accounting Queue, §2.6.12.2 | 14.7.5 | Posting separately observable. A network reject reverses entries automatically. Nothing on missing proof |
| E077 | G014 | implementation | searched | - | 2026-12-29 | GitHub | SEPA pacs.002 SCT rejection test reversal pacs.008 refund delayed sandbox | Public source and integration tests | Results included Pix and instant examples. No combined ordinary liability trace in results inspected |
| E078 | G014 | implementation | context | S075 | 2026-12-28 | Solaris | Transfer reference | SCT | Identity only. Rechecked public guide for sandbox and reject controls on 29 December |
| E079 | G014 | operator | context | S162 | 2026-12-29 | Bundesbank | p. 21 | German service | Different settlement stage |
| E102 | G014 | law | context | S185 | 2026-12-29 | Belgian Chamber | pp. 39–44, VII.55/3 §1–2 | Direct payer | Parliamentary adoption. Explicit demonstration of compliant receipt and prompt remedy if liable. Current effect unverified |
| E103 | G002 | law | context | S185 | 2026-12-29 | Belgian Chamber | p. 39 VII.49 | Refusal | Historical authorised order protection subject to conditions and law. Predates instant amendment |
| E104 | G002 | law | searched | - | 2026-12-29 | France | Légifrance LEGISCTA000035430490 L133-10 refus ordre de paiement | Refusal and notice | Indexed notice language only. Full chapter and compilation unavailable. No authority for pending usage or fresh hold established |
| E105 | G014 | law | context | S186 | 2026-12-29 | Belgium | VII.41–42, 48–50, 53, 55/2–3, 55/5, 55/7, 55/9 pp. 229–236 | Retail payer | Timely receipt defence, conditional correction, value and trace verified in supplied consolidation through 4 August |
| E106 | G014 | guidance | context | S187 | 2026-12-29 | Belgian Chamber | pp. 42, 57–59 | Direct payment | Legislative explanation explicitly places risk of uncertain receipt evidence on payer bank. No interim timer |
| E107 | G014 | guidance | context | S188 | 2026-12-29 | Belgian Chamber | pp. 64–66 | Predecessor notice rule | Awareness and outer limit matter. Distinct from correction upon established failure |
| E108 | G014 | guidance | context | S189 | 2026-12-29 | EU | Recitals 85–86 | Unclear receipt | Burden, correction and refund rationale. Read with operative Article 89 |
| E109 | G014 | guidance | excluded | S190 | 2026-12-29 | CJEU | paras 28, 52 | Unauthorised payment | Gross negligence ruling under Articles 73–74 cannot decide authorised execution |
| E110 | G014 | guidance | excluded | S191 | 2026-12-29 | CJEU | Operative part | PSD1 unauthorised transaction | No transposition of late notification holding to this authorised order |
| E111 | G014 | law | excluded | S192 | 2026-12-29 | German Ministry of Justice | §675y(1) | German comparator only | Demand and proof wording shows why trigger distinctions matter. No BE or FR authority |
| E112 | G014 | bank | context | S193 | 2026-12-29 | Crelan | pp. 28–29 | BE payer | May edition separates request for trace from restoration |
| E113 | G014 | bank | context | S194 | 2026-12-29 | Crelan | pp. 27, 31–32 | BE payer | October terms distinguish timely receipt proof, future date withdrawal and trace |
| E114 | G014 | bank | context | S195 | 2026-12-29 | Crédit Mutuel | §§3.4.2.3 and 5.2 pp. 13, 16 | FR retail | Agreed deferred transfer and written dispute described. Remedy tied to liability |
| E115 | G014 | bank | context | S196 | 2026-12-29 | Société Générale | c.1.4.2 p. 9 | FR retail | August 2018 separates unauthorised clock and defective execution |
| E116 | G014 | bank | context | S197 | 2026-12-29 | Société Générale | C.1.4.2 p. 24 | FR retail | June 2026 adds delay language and keeps separate remedy paths |
| E117 | G002 | law | context | S186 | 2026-12-29 | Belgium | VII.49 p. 232 | Authorised second order | Conditional non-refusal rule. No pending usage or fresh hold entitlement established |
| E118 | G014 | guidance | context | S198 | 2026-12-29 | European Parliament | Procedure 2023/0210 | Transition | Signed, file showed publication pending |
| E119 | G014 | law | excluded | S199 | 2026-12-29 | EU | Recitals 131–132 and Arts 79, 124 | Future PSR | Immediate refund once liable for failure or defect. Article 79 subject to delayed application |
| E120 | G014 | law | excluded | S200 | 2026-12-29 | EU | Art 48 | Future directive | Repeal of PSD2 delayed 21 months from entry into force |
| E121 | G014 | law | context | S204 | 2026-12-29 | France | Monetary Code L133-1–2, 5, 8–10, 13–14, 21–24 and D133-2 | Consumer EUR direct | Receipt boundary, notice, proof, trace and remedy. L133-22 I has no explicit status-message timer |
| E122 | G002 | law | context | S204 | 2026-12-29 | France | L133-10 I, L133-13 | Authorised order | Notice and deemed non-receipt on refusal. No affirmative pending usage or hold authority |
| E123 | G014 | bank | context | S194 | 2026-12-29 | Crelan | pp. 26–27, 37–38 | BE consumer | Conditional cutoff, future withdrawal and correction of bank error |
| E124 | G014 | bank | context | S197 | 2026-12-29 | Société Générale | pp. 21, 24–25 | FR consumer | Separate branch instructions, undue credit and unauthorised payment paths |
| E125 | G014 | bank | context | S225 | 2026-12-29 | Société Générale | p. 5 | FR web and app | Revocation depends on communicated window in these terms |
| E126 | G014 | bank | context | S226 | 2026-12-29 | Société Générale | Annulation | Web help | Order deadline displayed. No evidence of actual delivery or acceptance |
| E127 | G014 | law | context | S227 | 2026-12-29 | Belgium | Arts 5.133–134, 5.254–256, 5.261, 5.263–264 | Restitution and set-off | Distinct conditions and exclusions. Check current law and account classification |
| E128 | G014 | law | context | S228 | 2026-12-29 | France | Arts 1302-1 and 1347–1347-2 | Restitution and set-off | Translation distinguishes invocation from existence of debt. No finding on this credit |
| E129 | G014 | bank | context | S224 | 2026-12-29 | Crelan | General rules listing | BE edition check | Lists October terms separately from previous edition. No individual acceptance evidence |
| E130 | G014 | guidance | context | S229 | 2026-12-29 | Cour de cassation | Holding, visa and disposition. Lyon remand not found | FR beneficiary credit after unauthorised payment | Holding and partial cassation with remand to Lyon read through a hosted reader. Different side and remedy |
| E131 | G014 | bank | context | S230 | 2026-12-29 | CCF | pp. 16–18 | FR retail transfer | Correct execution established later may support recovery of an undue refund. No specific B trigger or mandatory debit method |
| E132 | G014 | bank | excluded | S231 | 2026-12-29 | ICBC Paris | VI.2.4.3 p. 35 and client definition pp. 5–6 | Professional account | Explicit reversal clause outside consumer scope |
| E133 | G014 | law | context | S204 | 2026-12-29 | France | Civil Code 1302–1302-3 and 1347–1348-2 | Restitution and set-off | Check amount due, invocation, protections, agreement or judicial route independently of transfer proof |
| E134 | G003 | law | context | S066 | 2026-12-29 | Office des Changes | 1–14,19–22,69–85,95–99,227–229 | MA business wire via FR | Specific basis, immediate access, asymmetric cancellation |
| E135 | G003 | law | context | S250 | 2026-12-29 | Justice | 519–523 | MA business wire via FR | Payer debit distinct from underlying debt discharge |
| E136 | G003 | law | context | S253 | 2026-12-29 | Justice | 8–10,16–17 | MA business wire via FR | Suspicion and opposition have different effects |
| E137 | G003 | law | context | S077 | 2026-12-29 | EU | 2(4),61,78–80,87,89 | MA business wire via FR | One-leg exclusion limits execution remedy |
| E138 | G003 | law | context | S186 | 2026-12-29 | Belgium | VII.2,Book-VII | MA business wire via FR | One-leg scope, August publication limit |
| E139 | G003 | law | context | S204 | 2026-12-29 | France | L133-1-IV,L133-22 | MA business wire via FR | Exclude ordinary execution package on this route |
| E140 | G003 | law | context | S270 | 2026-12-29 | EU | 4–13,23 | MA business wire via FR | Individual and intermediary checks |
| E141 | G003 | law | context | S238 | 2026-12-29 | Office des Changes | 1,2,4,8 | MA business wire via FR | CFC exception defeats uniform group fee test |
| E142 | G003 | guidance | context | S252 | 2026-12-29 | CNASNU | pp22–28 | MA business wire via FR | Freeze after unresolved identification assessment |
| E143 | G003 | guidance | context | S035 | 2026-12-29 | Office des Changes | art85 | MA business wire via FR | Invoice and/or contract plus additional proofs |
| E144 | G003 | scheme | excluded | S037 | 2026-12-28 | EPC | geographic-list-v8 | MA business wire via FR | Morocco outside listed SEPA geography |
| E145 | G003 | operator | context | S030 | 2026-12-28 | Swift | UETR | MA business wire via FR | Correlation without posting proof |
| E146 | G003 | standard | context | S179 | 2026-12-29 | PMPG | scenario-2 | MA business wire via FR | Serial return after book transfer |
| E147 | G003 | bank | context | S242 | 2026-12-29 | BOA | enterprise-SWIFT | MA business wire via FR | Inward and outward service, no restriction chronology |
| E148 | G003 | bank | context | S243 | 2026-12-29 | Attijariwafa | international | MA business wire via FR | Finance and hedging distinct from execution |
| E149 | G003 | bank | context | S244 | 2026-12-29 | BMCI | international-tariff | MA business wire via FR | Different transfer minima, no allocation on return |
| E150 | G003 | bank | context | S194 | 2026-12-29 | Crelan | pp68–69 | Adjacent foreign terms | Possession and correspondent evidence differ |
| E151 | G003 | bank | context | S197 | 2026-12-29 | SG | p25 | Adjacent foreign terms | Channel timing in consumer terms |
| E152 | G003 | implementation | context | S239 | 2026-12-29 | Office des Changes | DDB-2020-pp8–12,41 | MA business wire via FR | Correction and individual files, verify current version |
| E153 | G003 | implementation | context | S247 | 2026-12-29 | Office des Changes | SMART-launch | MA business wire via FR | Electronic applications without matching filing receipt |
| E154 | G003 | guidance | context | S271 | 2026-12-29 | EBA | paras17–20 | MA business wire via FR | Linked payments across accounts |
| E155 | G003 | guidance | context | S273 | 2026-12-29 | NBB | arts47–51 | MA business wire via FR | Separate Belgian reporting |
| E156 | G003 | guidance | context | S274 | 2026-12-29 | ACPR | paras156–158 | MA business wire via FR | French reporting process |
| E157 | G003 | law | context | S254 | 2026-12-29 | CNDP | 23,43–44 | MA business wire via FR | Data security and transfer conditions |
| E158 | G003 | law | context | S241 | 2026-12-29 | BAM | LC2018/2-arts2–7 | MA business wire via FR | Market pricing and commission separate from customer loss |
| E159 | G003 | law | context | S251 | 2026-12-29 | BAM | 16/W/2026-arts1–3 | MA business wire via FR | Reproduced wire amendment. Article 27 shows *effectif* struck out beside the payee, but the base wording differs from E160. Article 46 bis adds timed information to authorities. Authenticate. See [[Moroccan-Vigilance]] |
| E160 | G003 | law | context | S258 | 2026-12-29 | BAM | 5/W/2017-arts27–29,43,45–47 | MA business wire via FR | Missing fields and correspondent controls, reconstructed |
| E161 | G003 | law | context | S245 | 2026-12-29 | DGI | CGI-art15 | MA business wire via FR | Nonresident gross income classification |
| E162 | G003 | law | context | S246 | 2026-12-29 | France | treaty-art16 | MA business wire via FR | Technical studies require separate classification |
| E163 | G003 | law | context | S272 | 2026-12-29 | EU | 13,19,24,33,35,39 | MA business wire via FR | Correspondent diligence and confidentiality |
| E170 | G004 | law | context | S066 | 2026-12-29 | Office des Changes | 1–14,19–22,69–85,95–99,227–229 | MA business wire via FR | Specific basis, immediate access, asymmetric cancellation |
| E171 | G004 | law | context | S250 | 2026-12-29 | Justice | 519–523 | MA business wire via FR | Payer debit distinct from underlying debt discharge |
| E173 | G004 | law | context | S077 | 2026-12-29 | EU | 2(4),61,78–80,87,89 | MA business wire via FR | One-leg exclusion limits execution remedy |
| E174 | G004 | law | context | S186 | 2026-12-29 | Belgium | VII.2,Book-VII | MA business wire via FR | One-leg scope, August publication limit |
| E175 | G004 | law | context | S204 | 2026-12-29 | France | L133-1-IV,L133-22 | MA business wire via FR | Exclude ordinary execution package on this route |
| E178 | G004 | guidance | context | S252 | 2026-12-29 | CNASNU | pp22–28 | MA business wire via FR | Freeze after unresolved identification assessment |
| E180 | G004 | scheme | excluded | S037 | 2026-12-28 | EPC | geographic-list-v8 | MA business wire via FR | Morocco outside listed SEPA geography |
| E181 | G004 | operator | context | S030 | 2026-12-28 | Swift | UETR | MA business wire via FR | Correlation without posting proof |
| E182 | G004 | standard | context | S179 | 2026-12-29 | PMPG | scenario-2 | MA business wire via FR | Serial return after book transfer |
| E183 | G004 | bank | context | S242 | 2026-12-29 | BOA | enterprise-SWIFT | MA business wire via FR | Inward and outward service, no restriction chronology |
| E185 | G004 | bank | context | S244 | 2026-12-29 | BMCI | international-tariff | MA business wire via FR | Different transfer minima, no allocation on return |
| E186 | G004 | bank | context | S194 | 2026-12-29 | Crelan | pp68–69 | Adjacent foreign terms | Possession and correspondent evidence differ |
| E187 | G004 | bank | context | S197 | 2026-12-29 | SG | p25 | Adjacent foreign terms | Channel timing in consumer terms |
| E194 | G004 | law | context | S241 | 2026-12-29 | BAM | LC2018/2-arts2–7 | MA business wire via FR | Market pricing and commission separate from customer loss |
| E200 | G004 | bank | context | S248 | 2026-12-29 | HSBC UK | returns | Adjacent foreign terms | Then-current price can change principal received |
| E201 | G004 | bank | context | S249 | 2026-12-29 | Lloyds | Mayfair-p14 | Adjacent foreign terms | Standard rate can produce loss |
| E164 | G003 | law | context | S276 | 2026-12-29 | Justice | Arabic arts 521–523 | MA debtor | Debit, effective credit and substitute fault separate |
| E202 | G004 | law | context | S276 | 2026-12-29 | Justice | Arabic arts 521–523 | MA debtor | Debit, effective credit and substitute fault separate |
| E165 | G003 | law | context | S277 | 2026-12-29 | EU | GDPR arts 44–49 | EU personal data exports | Separate safeguards for onward transfers |
| E166 | G003 | law | context | S278 | 2026-12-29 | Belgium and Morocco | Art 12(3) | Belgian service provider | Check place of service and establishment, no inferred exemption |
| E167 | G003 | guidance | context | S279 | 2026-12-29 | OECD | rows 12 and 71 | Treaty status | Signature alone insufficient |
| E203 | G007 | law | context | S250 | 2026-12-29 | Justice | 519–523 | MA debtor | Separate payer debit and discharge from dispatch |
| E204 | G007 | law | context | S276 | 2026-12-29 | Justice | p144 | MA debtor | Current Arabic compilation compared with French debit boundary |
| E205 | G007 | law | context | S077 | 2026-12-29 | EU | 2, 78, 80 | Adjacent European receipt | Check territorial scope and agreed date before any analogy |
| E206 | G007 | guidance | context | S179 | 2026-12-29 | PMPG | Serial scenarios 1–2 | R4 | Settlement changes recovery mechanism |
| E207 | G007 | scheme | excluded | S160 | 2026-12-29 | EPC | 4.3 | Ordinary SCT | Reject and Return illustrate distinct stages outside this corridor |
| E208 | G007 | operator | context | S180 | 2026-12-29 | Swift | Case Management | Stop and recall | A request cannot prove suppression |
| E209 | G007 | standard | context | S202 | 2026-12-29 | W3C | traceparent | Correlation | A trace identifier proves no effect |
| E210 | G007 | bank | context | S194 | 2026-12-29 | Crelan | 26–27, 68–69 | BE retail | Agreed date and foreign channel distinctions without crash evidence |
| E211 | G007 | bank | context | S197 | 2026-12-29 | SG | 25 | FR retail | Channel timing leaves worker exclusion unproved |
| E212 | G007 | implementation | context | S309 | 2026-12-29 | TigerBeetle | 1819–22 | Pending transfer tests | Post and void states without external sender |
| E213 | G007 | implementation | context | S310 | 2026-12-29 | Mojaloop | 437 onward | Integration tests | Recipient abort notification at switch |
| E214 | G007 | implementation | context | S311 | 2026-12-29 | Apache | 140–147 | Core schedule | Deletion status cannot prove no send |
| E215 | G007 | implementation | context | S312 | 2026-12-29 | Oracle | PDF p108 | ACH | Post-dispatch request depends on preferences |
| E216 | G007 | implementation | context | S313 | 2026-12-29 | Mambu | Payments API overview | Sandbox screen | Configured API does not document the crash control here |
| E217 | G007 | implementation | context | S308 | 2026-12-29 | AWS | Outbox issues | Local transaction | Relay may duplicate delivery |
| E218 | G007 | implementation | context | S314 | 2026-12-29 | TigerBeetle | Two-phase transfers | Local reserve | Timeout is not egress proof |
| E219 | G014 | law | context | S328 | 2026-12-29 | Belgium | VII.41–42, 48–50, 53, 55/2–3, 55/5, 55/7, 55/9 | Retail payer | Unofficial Dutch text updated to 3 December agrees with E105 except the notice start and information exception in VII.41 §1. See [[Belgian-Update-Check]] |
| E220 | G002 | law | context | S328 | 2026-12-29 | Belgium | VII.49 | Authorised second order | Unofficial text updated to 3 December agrees with E117, including the exception for payments another law prohibits. Silent on pending usage |
| E221 | G014 | law | context | S327 | 2026-12-29 | Belgium | Daily issues 4 August–29 December, 94 entries opened | Retail payer | No amendment to VII.41–55/9 found. 27 opened entries had no text and nine of those follow the S328 cutoff |
| E222 | G002 | law | context | S330 | 2026-12-29 | Belgium | Law of 17 December 2026 Articles 8–15 and 42 | Authorised second order | Amends Book VII on basic banking and credit only. VII.49 untouched |
| E223 | G015 | law | context | S332 | 2026-12-29 | EU | Articles 1(f), 2 and 7 | One EU freeze regime, consolidated November 2026 | Movement barred, crediting permitted if frozen. Orders already sent not addressed |
| E224 | G015 | law | context | S334 | 2026-12-29 | France | L162-1, L162-2, L211-2 | Attachment of a deposit account at a French bank | Listed earlier items may adjust the balance. Credit transfers and corrections not listed |
| E225 | G015 | law | context | S335 | 2026-12-29 | France | L562-7, L562-10 | French national freeze | Crediting permitted with notice. Binds older third-party rights |
| E226 | G015 | law | context | S253 | 2026-12-29 | Morocco | Definitions and Article 32 | UN list freeze | Immediate bar on transfer and disposal, with power to prohibit supplying funds. Good-faith third-party rights to be considered. No text found on payments in progress |
| E227 | G015 | law | context | S250 | 2026-12-29 | Morocco | Articles 500 and 503 to 505 | Sight accounts, 2019 consolidation | Balance can be attached. Closure liquidates operations in progress without listing them |
| E228 | G015 | guidance | context | S333 | 2026-12-29 | European Commission | Question 42 | EU freeze regime | Payment into a frozen account discharges the payer. Nothing on a payer listed after sending |
| E229 | G015 | law | context | S356 | 2026-12-29 | EU | Article 5d, with recital 26 of S051 | Instant euro transfers | Customer screening outside execution. Recital expects funds sent to a listed account to be frozen. Confirmation to the payer bank not addressed |
| E230 | G015 | law | context | S336 | 2026-12-29 | Belgian Court of Cassation | Decision points 1 to 5 | Attachment of a payee account at a Belgian bank | Bank owes an incoming transfer from offset between banks, even before entry on the account. Conditional claims resting on an existing relationship are also covered. Quashed and remitted. Outgoing orders not decided |
| E231 | G015 | law | context | S337 | 2026-12-29 | Belgium | Articles 1411bis, 1411ter, 1451, 1455, 1539, 1540 | Attachment at a Belgian bank | Bank may not part with covered sums. Silent on outgoing transfers already sent |
| E232 | G015 | law | context | S338 | 2026-12-29 | French Court of Cassation | Paragraphs 3 to 5 | Attachment of a payer account at a French bank | Transfers ordered earlier but not yet deducted cannot reduce the attached balance. Booked debits not decided |
| E233 | G015 | law | context | S339 | 2026-12-29 | French Court of Cassation | Reasons | Attachment of a payee account at a French bank | An earlier transfer is covered before entry on the account. The deciding event is not defined |
| E234 | G015 | guidance | context | S340 | 2026-12-29 | ACPR and French Treasury | Paragraphs 188, 192, 194, 195 | Asset freeze at a French bank | No order executed after the freeze even if issued earlier. Orders already sent not addressed |
| E235 | G015 | guidance | context | S341 | 2026-12-29 | European e-Justice Portal | Points 4.1 C and 4.2 B | Attachment at a Belgian bank | Whole claim blocked whatever the debt. Page last updated 15 December 2020. No rule for transfers in progress |
| E236 | G015 | bank | context | S342 | 2026-12-29 | Belfius | Article 5.14 | Belgian accounts under attachment | All assets blocked the same or next business day. Silent on pending transfers |
| E237 | G015 | guidance | context | S343 | 2026-12-29 | Larcier | Pages 563–573 | Belgian payer account under attachment | Commentary splits between debit and initiation. Mons, 18 March 1992 is cited on the debit but was not read |
| E238 | G015 | guidance | context | S344 | 2026-12-29 | Village de la Justice | Sections on the third party's duties and future claims | Moroccan attachment | Block limited to the claim, with any excess available. New orders cannot reduce the balance. Earlier orders not discussed |
| E239 | G015 | guidance | context | S333 | 2026-12-29 | European Commission | Question 5 | EU asset freeze | On assets passed to a third person before listing. Not retroactive, but covers what still belongs to the listed person. No rule for a transfer in progress |
| E240 | G015 | bank | context | S345 | 2026-12-29 | Crédit Mutuel | Joint account terms | French joint accounts under attachment | Whole balance will be blocked. Silent on pending transfers |
| E241 | G015 | law | context | S346 | 2026-12-29 | EU | Articles 24, 25, 27, 30 and 31 | European Account Preservation Order at a BE or FR bank | Only the specified amount is preserved. A pending transaction counts if it settles before the declaration. Later credits and the meaning of settled are not addressed |
| E242 | G015 | law | context | S332 | 2026-12-29 | EU | Articles 6 and 6b(5h) and (5i) | EU asset freeze, consolidated November 2026 | A competent authority may authorise release for a payment due by the listed person under an earlier obligation. The bank's own exposure is not mentioned |
| E243 | G015 | law | context | S334 | 2026-12-29 | France | L523-1 and L523-2 | Protective attachment at a French bank | Claim unavailable up to the authorised or claimed amount. Assignment only on conversion |
| E244 | G015 | guidance | context | S347 | 2026-12-29 | French tax administration | Paragraphs 270 to 300 | Attachment of a payee or payer account at a French bank | An incoming transfer counts as earlier once the order reached the attached bank. Only listed reversals change the balance. Public-creditor commentary, older than S338 |
| E245 | G015 | guidance | context | S348 | 2026-12-29 | French tax administration | Paragraphs 70 and 80 | Protective attachment at a French bank | L162-1 applies to the protective form. Transfers are not discussed |
| E246 | G015 | guidance | context | S349 | 2026-12-29 | Council of the European Union | Paragraphs 45, 47 and 51 | EU asset freeze | Set-off and movements need authorisation. A bank may correct its own accidental transfer to a frozen account without one. Postings before the freeze are not mentioned |
| E247 | G015 | law | context | S350 | 2026-12-29 | Morocco | Articles 572 to 583, 641, 643 and 644 | Attachment in the hands of a third party, code in force since August 2026 | Payment to the debtor is void. The declaration is limited to the attached amount, and a judge may narrow the attachment. Unclear whether the rest stays free. No rule on orders in progress, later credits or corrections |
| E248 | G015 | guidance | context | S351 | 2026-12-29 | M. El Ferrouji | Parts on operations in progress | Attached sight account, old Moroccan code | A debit with an earlier origin is still paid from the balance. That includes a cheque and an order to transfer money to a creditor that reached the bank first. Ordinary one-off transfers and mistaken postings are not discussed |
| E258 | G015 | guidance | context | S357 | 2026-12-29 | Bibliotdroit | Parts on later money and the current account | Moroccan attachment, rulings of 1992 and 2019 under the old code | Reports that the duty to declare is judged at notification and not for future rights. The commentary limits the attachment to its stated amount, unlike the cautious draft. Secondary report, rulings not read |
| E249 | G015 | law | context | S352 | 2026-12-29 | Liège Court of Appeal | Reasons | Attachment of a payee account at a Belgian bank | Transfers reaching the bank's general account after the attachment were not caught. Incoming transfers only |
| E250 | G015 | bank | context | S353 | 2026-12-29 | Rabobank | Article 5.4 and refusal grounds | Dutch business accounts under attachment | No disposal of the attached balance, and a blocked account can refuse orders. Silent on orders already sent |
| E251 | G015 | bank | context | S354 | 2026-12-29 | Rothschild & Co Wealth Management Luxembourg | Article 16 | Luxembourg accounts under attachment | Blocks all sums or the claimed amount depending on the measure. Silent on pending transfers |
| E252 | G015 | law | context | S355 | 2026-12-29 | French Court of Cassation | Paragraphs 9 to 14 | Enforcement attachment after a protective one | A later attachment may reach the unavailable claim, subject to preference. No pending transfer |
| E253 | G015 | operator | context | S053 | 2026-12-28 | ECB | Instant payment settlement, reservation | A bank's own TIPS account | A block after the reservation does not stop settlement of the reserved amount. The customer account is outside the scope |
| E254 | G015 | scheme | context | S050 | 2026-12-28 | EPC | CT‑01.10 and definition of Funds Available | Instant credit at the payee bank | Immediate use is subject to the account terms. A freeze imposed by law is not mentioned |
| E255 | G015 | standard | context | S176 | 2026-12-29 | EPC | Code AC06 | Reason codes for transfers at a restricted payee account | A blocked account leads to a Return. No code reports a credit that is booked but restricted |
| E256 | G015 | guidance | context | S069 | 2026-12-28 | European Commission | Questions 164 and 187 | EU freeze and instant payments | The payer bank is expected to freeze its listed customer's outgoing payments. A listing between sending and result is not discussed |
| E257 | G015 | guidance | context | S343 | 2026-12-29 | Larcier | Note 1543 | Belgian card payments under attachment | One view lets a bank that failed to block claim in the distribution. The author disputes it. Cards only |
| E280 | G016 | law | context | S370 | 2026-12-29 | French Court of Cassation | Reasons, paragraphs 6 to 8 | Transfers in progress at a French bank before liquidation, debited from the judgment day | Consent dates the disposal of funds. L622-7, L641-3 and reorganisation not covered |
| E281 | G016 | law | context | S371 | 2026-12-29 | Belgium | VII.25, VII.50, XX.53, XX.56, XX.110 | Belgian payer in bankruptcy or reorganisation, and closure by the bank | Payments from the judgment day do not bind the estate. A sent transfer is not mentioned |
| E282 | G016 | law | context | S374 | 2026-12-29 | Antwerp Court of Appeal | Pages 359–360 | Transfer debited and credited after a Belgian bankruptcy | Execution date decides. Debit before and credit after bankruptcy not decided |
| E283 | G016 | guidance | context | S375 | 2026-12-29 | TBH | Page 361, points 8 to 14 | Belgian transfers and bankruptcy | Timing of payment is disputed. Ghent, 24 June 1994, reported but not read |
| E284 | G016 | law | context | S377 | 2026-12-29 | France | L622-3, L622-7, L631-14, L641-3, L641-9 | French business payer in insolvency | Loss of control from the liquidation date, debtor in control in reorganisation, and ban on earlier debts, also in liquidation. Transfers in progress not mentioned |
| E285 | G016 | law | context | S378 | 2026-12-29 | France | Articles 464, 465, 724, 2003, 2008 | Death or guardianship of a French payer | Mandate ends, acts in ignorance stay valid. No rule on transfer orders |
| E286 | G016 | law | context | S372 | 2026-12-29 | Belgium | Articles 493, 493/2, 1991, 2003, 2008 | Death or protection of a Belgian payer | Mandate ends on death, acts in ignorance stay valid. No rule on transfer orders |
| E287 | G016 | law | context | S373 | 2026-12-29 | Belgium | Articles 96, 97 | Money due to heirs in Belgium | List to the tax authority before payment. Orders given earlier not mentioned |
| E288 | G016 | law | context | S250 | 2026-12-29 | Morocco | Articles 503 to 505, 525, 584, 588, 592, 593, 651, 690 | Moroccan sight account, 2019 consolidation | Events close the account and operations in progress are entered. Conflict with the ban on earlier debts unresolved |
| E289 | G016 | law | context | S380 | 2026-12-29 | Morocco | Articles 799, 800, 929, 939, 940 | Moroccan deposits and mandates, 2021 consolidation | Pay heirs or representative. Ignorance must be shared by the third party |
| E290 | G016 | bank | context | S376 | 2026-12-29 | KBC | Consequences for blocked accounts | Belgian accounts after a death | Incoming transfers and payments entered earlier with a later date continue. A sent transfer is not mentioned |
| E291 | G016 | guidance | context | S379 | 2026-12-29 | French Ministry of Justice | Sole account section | French accounts after a death | Earlier spending may be debited within funds on the day of death |
| E292 | G016 | guidance | context | S381 | 2026-12-29 | Bank Al-Maghrib | Sections on closure and death | Moroccan accounts, December 2022 | 60 days for closure by the bank. Succession account on notice of death |
| E293 | G016 | law | context | S077 | 2026-12-29 | EU | Articles 55 and 80 | Payment services in BE and FR | Two months for termination by the bank, and no withdrawal after receipt. Death and insolvency not addressed |
| E294 | G016 | guidance | context | S382 | 2026-12-29 | Gdroit | Section on insolvency of the payer | French transfers and insolvency | Judgment said to count from the start of its day. Private commentary |
| E295 | G016 | bank | context | S384 | 2026-12-29 | ING Belgium | Articles 38 and 39 | Belgian accounts after a death | No liability for orders carried out before notice. Orders pending at notice not addressed |
| E296 | G016 | bank | context | S385 | 2026-12-29 | Beobank | Articles 18.1 and 18.2 | Belgian accounts after a death | Standing orders and direct debits deleted on notice. A sent transfer is not addressed |
| E297 | G016 | bank | context | S345 | 2026-12-29 | Crédit Mutuel | Articles 14 and 15.2 | French business accounts after a death or closure | Nothing initiated after death is posted. Cover kept for operations in progress at closure. Earlier orders not addressed |
| E298 | G016 | scheme | context | S176 | 2026-12-29 | EPC | Code MD07 | Ordinary credit transfer to a payee who has died | Return allowed, barred in some countries. Payer death not addressed |
| E299 | G016 | law | context | S337 | 2026-12-29 | Belgium | Article 1675/7 | Belgian consumer debt settlement | Assets become unavailable the day after the notice is drawn up. A sent transfer is not mentioned |
| E300 | G016 | law | context | S386 | 2026-12-29 | French Court of Cassation | Second ground | Payments into a dead holder's French account | The bank must prove it did not know of the death. A transfer ordered by the holder is not addressed |
| E301 | G016 | law | context | S387 | 2026-12-29 | French Court of Cassation | Summary and reasons | French mandate meant to operate after death | A term may extend a mandate past death if its object is lawful. A pending transfer is not addressed |
| E302 | G016 | law | context | S388 | 2026-12-29 | French Court of Cassation | Second ground, second branch | Transfer five days after a French reorganisation judgment | The ban on earlier debts needs proof of which debt was paid. An order sent before the judgment is not addressed |
| E303 | G016 | guidance | context | S389 | 2026-12-29 | Poitiers court, reported by a law firm | Part B | French transfer ordered before death and executed two days after | Valid because the bank did not know. Ruling not read. A bank that knew is not covered |
| E304 | G016 | bank | context | S390 | 2026-12-29 | Crelan | Sections 1.4, 1.9.1, 2.1.7 | Belgian accounts at death or closure | Pending orders are completed after the relationship ends. An order pending at notice of death is not addressed |
| E305 | G016 | bank | context | S391 | 2026-12-29 | bankB | Section 2.20 | Belgian accounts after a death | No blame for orders given before death and carried out before notice. An order pending at notice is not addressed |
| E306 | G016 | guidance | context | S392 | 2026-12-29 | Moroccan Ministry of Justice | Page on Law 71-24 | Changes to the Moroccan commercial code in 2026 | Cheque articles changed. The full list of articles is not given |
| E307 | G016 | guidance | context | S393 | 2026-12-29 | Association Henri Capitant | Sections on reform, the debtor's role and earlier debts | Moroccan companies in insolvency, June 2026 | Insolvency book of 2018 described as current. Articles 503 to 505 are not mentioned |
| E308 | G016 | guidance | context | S394 | 2026-12-29 | Tijdschrift voor Insolventierecht | Sections 1 and 3 | Dutch payers in bankruptcy | The payee's credit decides, from the start of the day. No rule for BE, FR or MA |
| E309 | G016 | bank | context | S395 | 2026-12-29 | Rabobank | Article 13(1) | Dutch customers who die after giving an order | Orders bind the estate for a short time after notice if they could not reasonably be stopped. Dutch terms only |
| E310 | G016 | operator | context | S045 | 2026-12-29 | EBA CLEARING | Key features | Settlement of ordinary credit transfers between banks | Describes interbank settlement only. A customer's death or insolvency is not addressed |
| E311 | G016 | standard | context | S176 | 2026-12-29 | EPC | Code AC04 | Reason codes for a closed payee account | A closed account leads to a Return. Closure of the payer's account is not covered |
