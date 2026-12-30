# Account mandates, directors and joint holders

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a bank records, changes and ends the power of a person to act on an account that is already open, and what happens when somebody wants to join or leave a joint account. Many other rules rely on the recorded mandate. Sources and limits are in [[Account-Mandate-Evidence]]. Public cases are in [[Account-Mandate-Cases]].

**Words.** An *agent* acts for a holder because the holder gave a mandate. A *director* acts for a company because the law, its statutes or an appointment says so. Businesses may hold accounts, as the owner decided on 30 December 2026, see [[Decision-Log]]. How an ordinary company opens one is in [[Business-Account-Opening]]. A *power* is what one agent or director may do on one account. A *notice of end* is any statement that a power has ended, was withdrawn or was given up. Periods are counted as in [[Counting-Periods]] unless a rule here says otherwise.

**Two terms that other rules use.**

- *A recorded power in force.* All of these are true at the moment that counts. The bank has recorded the power under MND-01 or MND-05, or has verified the person as a representative, office holder or heir who may act under [[Account-Holder-Events]] or [[Joint-Account-Events]]. Its first day has come and its last day has not passed. No rule in this note or in those two has stopped it for this act. The act lies within what the record names. A holder needs no such record for their own acts, as long as no event has taken their control away. For an order the moment that counts is when the bank has received it with the last needed signature. A date on a paper decides nothing.
- *Every signature that the agreement asks for.* The agreement on record says whose signature is needed for this kind of act. Each needed signature comes from the holder named there, or from somebody with a recorded power in force to sign for that holder, which includes a verified representative. One person who signs for two holders counts for both only if the record says so for each. On a joint account the recorded state decides. “Each alone” asks for one holder's signature. “All together” asks for that of every holder. “Unproved” counts as “all together” for anything new. For a company the recorded signing rule decides. All needed signatures must still count at the same moment, when the bank receives the last one.

**Which rule comes first.** The rules in [[Account-Holder-Events]] and [[Joint-Account-Events]] decide when a holder has died, lost control or become insolvent, and also about a mandate that then starts or ends. EXC-07 to EXC-12 decide about a payment that somebody denies. [[Lost-Logins]] decides about a login that somebody else may have used. CFG-06 decides about an order that was given before a power ended.

A change of power never blocks the account. Money still arrives, and everyone else whose power is recorded can go on.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| MND-01 | A holder asks the bank to record a new power or a wider one | Follow **Recording a power**. Until the bank has recorded it, the person sees nothing and can order nothing. |
| MND-02 | A person with a recorded power acts | Allow only what the record names, under CFG-05. Follow **What a power covers**. |
| MND-03 | The bank receives a notice of end or a request for a narrower power, or a last day is over | Stop what is to end at once, then check. Follow **Ending a power**. A request for a narrower power stops only the part that is to end. A notice that names a later day sets the last day, and the power goes on until then. For a director the part **Directors** decides instead. |
| MND-04 | An order was given near the time of a change | Follow **Orders around a change**. |
| MND-05 | A company reports a new director, a director who left or new signing rules | Follow **Directors**. |
| MND-06 | A person wants to join or leave a joint account, or the holders want to change who may sign | Follow **Joint holders**. |
| MND-07 | Two people make opposite claims about a power, or the record leaves a doubt | Follow **Doubt and dispute**. |
| MND-08 | A power or the position of a joint holder has begun or ended at BE or FR | Report it to the national register as **Reports to the registers** says. A late or failed report opens a case. It never delays the change. |

## Recording a power

1. *Who can give it.* A sole holder. For a company, those who may bind it. On a joint account the table below applies. An agent cannot give a power to somebody else, widen their own, or add or remove a holder. That is a local choice, because the law can allow an agent to pass a mandate on.
2. *Form.* In writing with the holder's signature, in the spoken form of point 5 of **Who is at the counter** in [[Branch-Orders]], or online with the holder's own login and strong authentication. A document from a notary or a court is also accepted. The laws of all three countries accept a spoken mandate, but the bank must be able to prove it. So the bank asks for one of these forms.
3. *Content.* The request names the person, the holder, each account, the first day and any last day. It says separately whether the person may see the account, give orders, dispute payments for the holder and close the account. It gives any limit and says whether that is per payment or per day. It says whether the person signs alone or with whom, and whether earlier powers stay. What the request does not name is not given. Without an answer on earlier powers the request is not complete.
4. *Checks.* Before the first act the bank identifies the person, verifies the identity as OPN-02 requires for a holder, checks the proof of the power and searches for a freeze. It also makes sure that the holder gave the power. If the paper came by post or through somebody else, the bank asks the holder before it records the power, by a safe way that this person does not control. The answer counts as the last document that is needed. Without a clear yes nothing is recorded. For a decision of a court the bank asks the court and not the holder whether it is genuine. If there is no such way, **A person who cannot come** in [[Branch-Orders]] applies. This question is a local choice. The law asks for the first three at BE and FR. At MA the bank must make sure of the identity of agents, collect the same data as for a customer and, for a company, the documents that name them or fix the powers. It must also compare customers and those who give orders with the sanctions lists. That all of this is done for a later agent before the first act is a local choice at MA, as is the moment of the search for a freeze at BE and FR. A freeze binds the bank there and it must have procedures to apply it (S520, Article 8, and S335, L. 562‑4, L. 562‑4‑1 and R. 562‑1), but no text read names a search when an agent is recorded. A possible match that is not settled stops the recording like a failed check, but the bank gives only a true and general reason.
5. *Decision.* The bank records the power or refuses it by the end of the next business day after the last document needed. It refuses if a check fails, if the request is unclear or if the person giving it could not. It tells the holder why, unless the reason must stay secret as described in [[Account-Opening]]. A refused power changes nothing else. The period is a proposed value.
6. *Start.* The power starts when it is recorded, or on a later first day that the holder chose. It is never backdated. An order given earlier by that person had no authority, and MND-04 applies.
7. *Notice.* Tell every current holder at once, by a safe way as defined in [[Lost-Logins]], who got which power. A thief could otherwise add an agent without being noticed. If the holder who is named as giving it says that they did not, stop the power at once and treat it as misuse of the login or signature that was used. Another holder who disagrees can object as **Joint holders** says.
8. *Login reported lost or misused.* Every power that was recorded with that login in the risky time stops with the block of the login. It returns only when the holder confirms it. An order given under such a power before the block is treated like an order given with that login in the risky time, see **Orders already given** in [[Lost-Logins]]. One given after the block is refused as FORBIDDEN until the holder has confirmed the power. After that the power counts as usual. This adds to LGN-03 and LGN-07.

| Joint account | Who must give a mandate |
|---|---|
| BE and FR, recorded as “each alone” | All holders for an agent of all. One holder is enough for an agent who acts for that holder only. The others are told at once |
| BE and FR, recorded as “all together” | All holders for an agent who signs for all. One holder can appoint an agent who gives only that holder's signature |
| MA | All holders, because the model agreement speaks of a mandate given by the co-holders (S442, model Article 17) |
| “Unproved” | All holders |

That one holder is enough on an account “each alone” is a local choice. French banks differ on it.

**A power for later incapacity.** At BE a mandate can be made for the time when the holder can no longer decide. The bank acts on it only after proof that it is in the central register of mandates, and it goes to REVIEW as ACC-20 says. A similar document at FR or MA also goes to REVIEW.

## What a power covers

- *Orders.* An order within the recorded power counts as the holder's order. The power to give orders covers every kind of payment that the holder may use, up to the limit, unless the record says less. An order above the agent's own limit is outside the power. Refuse it as FORBIDDEN before a hold. An order within it is then tested against the holder's limits as usual.
- *Own orders.* The power to give orders includes asking about them and withdrawing them, as far as the product allows. A request to get the money back comes from a holder, as **Payer bank** in [[Payment-Exceptions]] says, or from an agent with the power to dispute where that part allows an agent.
- *Several signatures online.* If the agreement asks for more than one signature, the bank receives the order only with the last one, as at a branch. The limit for all signatures is the end of business day 5 after the first one, as **Who is at the counter** in [[Branch-Orders]] says. Then the order ends, and the bank tells everybody who signed. Nothing is held while it waits. The last person sees the final text and, at BE and FR, a new payee check. If something has changed, everybody signs again. The rules there on a quote and on earlier signatures that no longer count apply too. For an order with a rate the bank says before the first signature that all must sign while the same quote is valid. If they cannot, it offers a visit to a branch together.
- *Payment to the agent.* A payment from the holder's account to the agent's own account is within the power unless the record forbids it. It is no sign of misuse on its own. The request form asks the holder about it.
- *Not covered unless named.* An agent may not dispute a payment that somebody else gave, see complaints, change the holder's address, telephone number or limit, or close the account. An agent can still deny an order that was given with the agent's own login, as **Who can deny** in [[Payment-Exceptions]] says.
- *Directors.* A director who may bind the company alone can do all of this for it, unless the record says less. Directors who bind it only together do it together.
- *Limits in the statutes.* A limit on what a director may do that stands only in the statutes does not bind the bank under the laws read. A published rule on who signs, alone or together, does at BE. If the bank finds that its record does not fit the statutes, it corrects the record at once. REVIEW decides about earlier orders and about a claim of the company, because at FR the bank had to check (S545). The lab follows this at BE and MA too, as a local choice. A new limit or a second signature that the company asks for follows **Directors**, point 8.
- *One person, several positions.* Each power is recorded and ended separately. A person who is both a holder and an agent for somebody else keeps their own account when the mandate ends.

## Ending a power

1. *Stop first.* From the moment the bank receives the notice, that person's power to see and to order stops. The bank does not wait for a form, a letter or the agent. A notice by telephone or in a branch counts. This is a local choice. Belgian terms often allow the bank one to three business days, and the Moroccan model agreement asks for a written notice.
2. *Then check.* By the end of the next business day the bank checks that the notice came from somebody in the table below. If so, the end stands. If somebody else gave it, the bank tells the holder and gives the power back in the same step that records the result. If the bank cannot find out, the power stays stopped and REVIEW decides with the holder. When a power is given back, a signature given before the stop counts again. An order that was refused does not come back. After a notice that was not proved, another one about the same person stops the power only if the verified holder or the agent gives it, or with proof.
3. *Who learns it.* The bank confirms the end and its time to every current holder. It reminds the person who ended the mandate that they must tell the agent themselves. The agent learns only that the access has ended. If the agent gave up the mandate, the bank tells the holder at once, because nobody may be left to act.
4. *No reason needed.* The holder can end a mandate at any time without a reason, and a clause that says otherwise does not stop the bank. At MA the code says so, with one exception that matters here. A mandate that was also given in the interest of the agent or of somebody else ends only with that person's consent (S472, Article 931). The bank still stops it at once, as a cautious local choice, and REVIEW decides.
5. *What ends with it.* The logins and the view that this person had for this holder. Their own accounts and their powers for others stay. A later request from the former agent for information goes to the holder.
6. *A new power does not end an old one.* The holder says in the request whether the earlier ones stay. This is a local choice. At BE and FR a new agent for the same matter ends the first one's mandate once the first is told, so the bank asks instead of guessing.

| Whose power | Who can end it | From when it counts for the bank |
|---|---|---|
| Agent of a sole holder | The holder, or the agent | The notice arrives |
| Agent of all joint holders | Any one of them, or the agent | The notice arrives. The mandate then ends for all. The others may give a new one as the table above allows. This is a local choice. At BE and FR it follows bank terms. At MA the code asks for the agreement of all who gave a mandate for a matter that cannot be divided |
| Agent of one joint holder | That holder, or the agent. Another holder can object as **Joint holders** says | The notice arrives |
| Director | The company, or the director | See **Directors** |
| Any of them, last day in the record | Nobody has to act | The end of that day in the bank's own time zone. The bank reminds the holder 30 days before, a proposed value |
| Agent or director who died, or who can no longer act for themselves | Anybody can report it | For an agent, when the report arrives. If it is disproved, the power returns. For a director, see **Directors** |
| Agent of a sole holder who died or lost control, also by an insolvency | Anybody can report it | When the report arrives, as ACC-20 says for a joint account. The agent gives no new order. If the report is disproved, the power returns. A mandate made for a later incapacity goes to REVIEW, see **A power for later incapacity**. The power stays if a reorganisation or a French safeguard leaves payments with the holder, or if the record proves that the account lies outside the procedure. In a Moroccan safeguard the agent's orders need the same confirmation as the holder's, see **Moroccan safeguard** in [[Account-Holder-Events]]. This is a local choice |
| Agent who became insolvent | Anybody can report it | The report arrives. REVIEW decides whether this mandate ends, because the laws do not say the same |
| Any of them, account closed | Follows the closing | The closing takes effect. A power to dispute earlier payments stays only if the holder says so |

**End by the bank.** The bank ends a power itself only if it can no longer identify the person as the law requires, if a freeze that the check under SUS-11 has confirmed or another legal ban covers the person, or on a decision of a court. Before the first of these it asks the person and tells the holder, and it allows 30 days, a proposed value. During that time the person can see the account but give no order. An alert about the person's name that is not settled only stops the power. So does a freeze, until the check under SUS-11 has confirmed that this person is meant. If nobody starts that check, the power stays stopped, and the holder can end it at any time. If the freeze ends for another reason than a mistake, the power returns only when the holder confirms it. A power that the bank has already ended needs a new record under MND-01. If the freeze was a mistake, the power returns in the same step and the holder is told. A suspicion about the person's orders follows SUS-04 and does not end the power by itself.

## Orders around a change

Use the first row that fits.

| Order | Treatment |
|---|---|
| Given under a power that the holder named in the record did not give | The person had no authority, although the record showed it. The holder's statement is a denial of every order that this person gave, and EXC-07 to EXC-12 decide. An order not sent is stopped at once and ends when the holder is verified |
| Needs several signatures, and one signer loses the power before the last one signs | That signature no longer counts. The order was not yet given. It waits for another valid signature until its time limit. This is a local choice. If the power is given back after an unproved notice, the signature counts again |
| Given before the block, under a power that was recorded in the risky time with a login reported lost or misused | Point 8 of **Recording a power** decides |
| Given while the power was in force, not sent yet | It goes on (CFG-06). The holder is shown it with the confirmation of the end and can withdraw it as far as the product allows, or deny it. After an objection or a notice of leaving on a joint account, **Objection** in [[Joint-Account-Events]] decides instead |
| Given while the power was in force, sent | It keeps its normal result. After an objection or a notice of leaving on a joint account, **Objection** in [[Joint-Account-Events]] decides instead, which at MA contests an order that is not finally debited |
| Given after the bank received the notice | Refuse it as FORBIDDEN before any hold |
| Given after the power had ended, but before the bank was told | *Lack of authority on record* in [[Payment-Exceptions]] decides for an unsent and for a sent order. That part gives the money back as a cautious local choice, once the time of the end is proved. The law may protect a bank that did not know. A statement or letter of the holder or the agent alone does not prove an earlier end, because they could write it together afterwards. Without other proof the end counts from the notice, unless REVIEW decides otherwise. Counting from the notice is a local choice. For a director point 3 of **Directors** comes first. If the holder also says that they did not authorise the order, that is a denial. EXC-07 to EXC-12 then decide with their own deadlines, and the bank does not wait for the proof of the end |
| Given before the power was recorded | The person had no authority. If it is not sent, end it. If it was sent, **Orders without valid consent** in [[Account-Holder-Events]] applies |

The notice and the receipt of a complete order get one durable order in the bank's records, also if they arrive together. The later of the two meets the state that the earlier one left. A retry never changes it.

The end of a power is no denial of older orders. Whoever says that an older order was not given must say so, and then EXC-07 to EXC-12 apply.

## Directors

1. *Proof of a new director.* The decision that appointed the person, the statutes or signing rules that apply, and an extract of the public register. The bank checks at every change that the power fits the law and the statutes. The French Court of Cassation asks this of a bank. The same check at BE and MA is a local choice.
2. *Not published yet.* The bank may act on a proven decision before the register shows it, because the company cannot use the missing entry against the bank. A decision can be forged. So the bank first asks every director recorded until then, by a safe way as defined in [[Lost-Logins]]. The power is recorded if the register already shows it. It is also recorded if, by the end of the next business day, every director whom the decision removes or limits has confirmed it and no other one disputes it. If the decision removes or limits nobody, one confirmation is enough. Otherwise nobody whose power rests on it can act until the register shows the entry or REVIEW has checked the decision with its issuer. Asking them is a local choice. It looks at the register again after one month. If the entry is still missing, it asks the company and goes to REVIEW. The recorded power stays meanwhile.
3. *A director who left.* A notice with the decision or the register entry stops the power at once, whoever brings it. The bank does not wait for the publication. The company cannot use an unpublished change against somebody who did not know it, but the bank now does. The date that the company writes on its decision proves no earlier end. As a local choice the end counts for older orders from the publication or from the moment the bank was told, whichever is first. So a company cannot undo an order with a decision that it dates back. It can still deny the order, and EXC-09 then decides. If it is proved that the bank knew of the end earlier, that moment counts. If the director says that the decision is false, **Doubt and dispute** applies. A decision brought by somebody who is not recorded for the company stops only as far as that part says. A notice without proof from a recorded director or agent of the company also stops the power, but only until the end of the next business day unless the proof arrives. For 30 days after such a notice that was not proved, another one without proof that gives the same reason does not stop the power, whoever brings it, unless the director does. The 30 days are a proposed value. Any other notice without proof changes nothing yet, also one that says that the director died or can no longer act. The bank asks the company and the director the same day.
4. *Resignation.* A director who says that they have resigned loses the access at once. The bank checks by a safe way that it was the director. If not, the power returns in the same step. If so, it tells the company.
5. *Agents of the company.* A mandate that a director signed for the company while in office stays, because the company gave it. One that was signed after the proven end, or on a day that is not proved, stops at once, and its orders follow the row for orders after an end that the bank did not know. The bank sends the new director the list of all recorded powers and asks which ones end.
6. *Nobody left.* If no director or agent is left, or those left can only sign together with somebody missing, the account takes no new order. Money still arrives and older orders follow the table above. The bank tells the company at its last known address. It accepts a new director under point 1, or a person whom a court has named. It never chooses one itself.
7. *Not an event of the company.* The death, incapacity or insolvency of a director is no event of the holder under ACC-15. It ends only that person's power. If the company itself becomes insolvent, [[Account-Holder-Events]] decides. If it is dissolved for another reason, BUS-10 in [[Business-Account-Opening]] does.
8. *A director who cannot sign or come* keeps the power. **A person who cannot come** in [[Branch-Orders]] and, at BE and FR, the spoken form there count for an order and for a power that the director gives. If the only director cannot be reached, the bank also writes to every other person whom the public register or its own record names for the company, as far as secrecy allows. It says what it needs to record somebody new.
9. *New signing rules.* They need the proof of point 1 and the question of point 2, because they could tie one director to another. Without proof a director can only narrow their own power.

## Joint holders

1. *Joining.* As a local choice nobody is added to an open account. The people who want an account together ask for a joint one under [[Account-Opening]], and the holder of the old one moves the money with an ordinary order. So each new holder is checked, the shares and earlier events of the old account stay clear, and a restriction on the old account cannot reach the newcomer.
2. *Leaving.* No holder can be taken off an open account, and none can turn it into the sole account of another. A holder who wants to leave tells the bank. The notice works as an objection under **Objection** in [[Joint-Account-Events]] from the moment it arrives, so nothing new is sent without all holders. The bank tells the others the same day.
3. *The money.* The bank divides nothing by itself. The holders tell it together in writing who gets what. Then the account closes under ACC-13 and each may ask for an own one. If they do not agree, the account stays “all together” until they do or a court decides. At MA a registered letter from one holder can also lead to closing, see **Moroccan joint accounts** there.
4. *Debts.* Leaving frees nobody from what was owed before or from operations in progress. The lab has no overdraft, so this concerns only an amount that the bank may still claim.
5. *From “each alone” to “all together”.* Any one holder can bring this about, as an objection. The way back needs all of them, see **End of an objection** there.
6. *Agents.* An objection or a notice of leaving also stops the power of an agent of all holders, until every holder confirms it in writing. Otherwise one holder could still empty the account through that agent. This is a local choice. An agent of one holder keeps the power, but on an account “all together” gives only that holder's signature.

## Doubt and dispute

- *Doubt whether an order is covered.* The bank stops the order before sending, asks the holder for whom the agent acts the same day by a safe way and says exactly what it asks. For a common agent it asks all holders, and one no is enough. Silence never gives a power. Without an answer the order is refused at its time limit. An instant order is refused at once. French law lets a bank read silence as a yes if its letter said so. This lab does not use that.
- *Two proven and opposite claims.* This applies only between people whose power was recorded before the first claim arrived. Nobody else gets a power through a claim, and the next points on a false document apply to what they bring. For example two directors each bring a decision that removed the other. The bank does not judge which is right. It stops the power of both to act alone and accepts only what both sign, until one of them brings a later decision that the other accepts, a court decides, or the register settles it and REVIEW agrees. It tells both the same thing.
- *One proven claim.* It prevails over one without proof.
- *A document said to be false.* This applies if only one side has brought a document and the person whom it would end says that it is false. It applies in the same way while the bank waits for that person's answer. If the person confirms the document, the end stands. A paper by which that person defends their own power is not a second claim against a stranger. The document goes to REVIEW at once, which checks it with its issuer. Until then nobody whose power rests on it can act. What the person whom it would end can do depends on who brought it. If somebody recorded for the company did, or the register shows the change, that person's power stays stopped. If anybody else did, the person can still give orders, but each one waits and is sent only when REVIEW has found the document false. An instant order is refused. Once REVIEW has found it false, the same document stops nothing again. All of this is a local choice.
- *Older orders.* A dispute changes nothing about an order that was given with a recorded power before a claim against that person reached the bank. The company can still withdraw or deny it as the rules allow.
- *Record missing.* If the bank cannot show who gave a power or when, the person can order nothing new, and REVIEW looks for the document or asks the holder. Orders already sent follow the rules on consent.

REVIEW decides by the end of the next business day or records why it could not. It then escalates each business day.

## Reports to the registers

| Bank | What is reported | By when |
|---|---|---|
| BE | The start and the end of the position of holder, joint holder or agent, for each person, to the central contact point (S524) | Business day 5 after the day of the change, counted as in [[Account-Opening]] |
| FR | A changed holder or agent, with the full current record of the account, to the national file of accounts (S526). Whoever holds a procuration is reported, also on a company's account, and so are a company's legal representatives and holders of a delegation of power. S546 leaves out a mere delegation of signature at a company. If it is not clear whether that is a procuration, REVIEW decides before the last day | One month after the change |
| MA | No such register was found | Not applicable |

A power that was stopped and given back within the check of MND-03 did not end, and nothing is reported. The law counts from the day of the event. The lab reads that as the day from which the end counts for the bank, also if an earlier end is proved later. No live register is contacted.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| When a notice of end counts | At once, in any form | After one to three business days, or only in writing, as some banks do. The former agent could then still pay in between |
| One joint holder ends the mandate of all | Yes, in every country | Ask for all signatures at MA. An agent whom one holder no longer trusts would then stay |
| Adding or removing a holder on an open account | Not possible. A new account is opened | Allow it with the written agreement of all. Every older rule on shares, attachments and events would then need a date for each holder |
| Money ordered by a former agent before the bank knew | Given back, as [[Payment-Exceptions]] says | The bank relies on the law that protects those who did not know |

## Out of scope

Cards and other instruments that the former agent still holds, powers over safes and securities, children and their parents, and how a company chooses its directors. If an order depends on one of these, the verdict is inconclusive.
