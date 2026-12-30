# Account mandates, directors and joint holders

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

This note says how a bank records, changes and ends the power of a person to act on an account that is already open, and what happens when somebody wants to join or leave a joint account. Many other rules rely on the recorded mandate. Sources and limits are in [[Account-Mandate-Evidence]]. Public cases are in [[Account-Mandate-Cases]].

**Words.** An *agent* acts for a holder because the holder gave a mandate. A *director* acts for a company because the law, its statutes or an appointment says so. The owner has not decided whether businesses may hold accounts. Everything about directors and companies applies only if they may. Until then a test that depends on it is inconclusive. A *power* is what one agent or director may do on one account. A *notice of end* is any statement that a power has ended, was withdrawn or was given up.

**Which rule comes first.** The rules in [[Account-Holder-Events]] and [[Joint-Account-Events]] decide when a holder has died, lost control or become insolvent, and also about a mandate that then starts or ends. EXC-07 to EXC-11 decide about a payment that somebody denies. [[Lost-Logins]] decides about a login that somebody else may have used. CFG-06 decides about an order that was given before a power ended.

A change of power never blocks the account. Money still arrives, and everyone else whose power is recorded can go on.

## Rules

| Rule | Condition | Decision |
|---|---|---|
| MND-01 | A holder asks the bank to record a new power or a wider one | Follow **Recording a power**. Until the bank has recorded it, the person sees nothing and can order nothing. |
| MND-02 | A person with a recorded power acts | Allow only what the record names, under CFG-05. Follow **What a power covers**. |
| MND-03 | The bank receives a notice of end or a request for a narrower power, or an end date is reached | Stop the power at once, then check. Follow **Ending a power**. |
| MND-04 | An order was given near the time of a change | Follow **Orders around a change**. |
| MND-05 | A company reports a new director, a director who left or new signing rules | Follow **Directors**. |
| MND-06 | A person wants to join or leave a joint account, or the holders want to change who may sign | Follow **Joint holders**. |
| MND-07 | Two people make opposite claims about a power, or the record leaves a doubt | Follow **Doubt and dispute**. |
| MND-08 | A power or the position of a joint holder has begun or ended at BE or FR | Report it to the national register as **Reports to the registers** says. A late or failed report opens a case. It never delays the change. |

## Recording a power

1. *Who can give it.* A sole holder. For a company, those who may bind it. On a joint account the table below applies. An agent cannot give a power to somebody else, widen their own, or add or remove a holder. That is a local choice, because the law can allow an agent to pass a mandate on.
2. *Form.* In writing with the holder's signature, or online with the holder's own login and strong authentication. A document from a notary or a court is also accepted. The laws of BE and FR accept a spoken mandate, but the bank must be able to prove it. So the bank asks for one of these forms.
3. *Content.* The request names the person, the holder, each account, the first day and any last day. It says separately whether the person may see the account, give orders, dispute payments for the holder and close the account. It gives any limit, says whether the person signs alone or with whom, and whether earlier powers stay. What the request does not name is not given. Without an answer on earlier powers the request is not complete.
4. *Checks.* Before the first act the bank identifies the person, verifies the identity as OPN-02 requires for a holder, checks the proof of the power and searches for a freeze. The law asks for the first three at BE and FR and for identification data at MA. The rest is a local choice.
5. *Decision.* The bank records the power or refuses it by the end of the next business day after the last document needed. It refuses if a check fails, if the request is unclear or if the person giving it could not. It tells the holder why, unless the reason must stay secret as described in [[Account-Opening]]. A refused power changes nothing else. The period is a proposed value.
6. *Start.* The power starts when it is recorded, or on a later first day that the holder chose. It is never backdated. An order given earlier by that person had no authority, and MND-04 applies.
7. *Notice.* Tell every current holder at once, by a safe way as defined in [[Lost-Logins]], who got which power. A thief could otherwise add an agent without being noticed. If a holder says that they did not give it, stop the power at once and treat it as misuse of the login or signature that was used.

| Joint account | Who must give a mandate |
|---|---|
| BE and FR, recorded as “each alone” | All holders for an agent of all. One holder is enough for an agent who acts for that holder only. The others are told at once |
| BE and FR, recorded as “all together” | All holders for an agent who signs for all. One holder can appoint an agent who gives only that holder's signature |
| MA | All holders, because the model agreement speaks of a mandate given by the co-holders (S442, model Article 16) |
| “Unproved” | All holders |

That one holder is enough on an account “each alone” is a local choice. French banks differ on it.

**A power for later incapacity.** At BE a mandate can be made for the time when the holder can no longer decide. The bank acts on it only after proof that it is in the central register of mandates, and it goes to REVIEW as ACC-20 says. A similar document at FR or MA also goes to REVIEW.

## What a power covers

- *Orders.* An order within the recorded power counts as the holder's order. The power to give orders covers every kind of payment that the holder may use, up to the limit, unless the record says less.
- *Payment to the agent.* A payment from the holder's account to the agent's own account is within the power unless the record forbids it. It is no sign of misuse on its own. The request form asks the holder about it.
- *Not covered unless named.* Disputing a payment for the holder, seeing complaints, changing the holder's address, telephone number or limit, and closing the account.
- *Internal limits.* If a company's statutes limit a director and the bank's record does not, the record decides. Whether the company is bound beyond that is between the company and its director. If the company asks the bank to record a limit or a second signature, the bank applies it from then on.
- *One person, several positions.* Each power is recorded and ended separately. A person who is both a holder and an agent for somebody else keeps their own account when the mandate ends.

## Ending a power

1. *Stop first.* From the moment the bank receives the notice, that person's power to see and to order stops. The bank does not wait for a form, a letter or the agent. A notice by telephone or in a branch counts. This is a local choice. Belgian terms often allow the bank one to three business days, and the Moroccan model agreement asks for a written notice.
2. *Then check.* By the end of the next business day the bank checks that the notice came from somebody in the table below. If so, the end stands. If somebody else gave it, the bank tells the holder and gives the power back in the same step that records the result. If the bank cannot find out, the power stays stopped and REVIEW decides with the holder.
3. *Who learns it.* The bank confirms the end and its time to every current holder. It reminds the person who ended the mandate that they must tell the agent themselves. The agent learns only that the access has ended. If the agent gave up the mandate, the bank tells the holder at once, because nobody may be left to act.
4. *No reason needed.* The holder can end a mandate at any time without a reason, and a clause that says otherwise does not stop the bank. At MA the code says this in words.
5. *What ends with it.* The logins and the view that this person had for this holder. Their own accounts and their powers for others stay. A later request from the former agent for information goes to the holder.
6. *A new power does not end an old one.* The holder says in the request whether the earlier ones stay.

| Whose power | Who can end it | From when it counts for the bank |
|---|---|---|
| Agent of a sole holder | The holder, or the agent | The notice arrives |
| Agent of all joint holders | Any one of them, or the agent | The notice arrives. The mandate then ends for all. The others may give a new one as the table above allows. At MA the code asks for the agreement of all who gave an indivisible mandate, so this is a cautious local choice there |
| Agent of one joint holder | That holder, or the agent. Another holder can object as **Joint holders** says | The notice arrives |
| Director | The company, or the director, see **Directors** | The notice arrives with the proof named there |
| Any of them, last day in the record | Nobody has to act | The end of that day. The bank reminds the holder 30 days before, a proposed value |
| Agent or director who died, or who can no longer act for themselves | Anybody can report it | The report arrives. If it is disproved, the power returns |
| Agent who became insolvent | Anybody can report it | The report arrives. REVIEW decides whether this mandate ends, because the laws do not say the same |
| Any of them, account closed | Follows the closing | The closing takes effect. A power to dispute earlier payments stays only if the holder says so |

**End by the bank.** The bank ends a power itself only if it can no longer identify the person as the law requires, if a freeze or another legal ban covers the person, or on a decision of a court. Before the first of these it asks the person and tells the holder, and it allows 30 days, a proposed value. During that time the person can see the account but give no order. A suspicion about the person's orders follows SUS-04 and does not end the power by itself.

## Orders around a change

| Order | Treatment |
|---|---|
| Given while the power was in force, not sent yet | It goes on (CFG-06). The holder is shown it with the confirmation of the end and can withdraw it as far as the product allows, or deny it |
| Given while the power was in force, sent | It keeps its normal result |
| Given after the bank received the notice | Refuse it as FORBIDDEN before any hold |
| Given after the power had ended, but before the bank was told | If it is not sent, stop it. If it was sent, *Lack of authority on record* in [[Payment-Exceptions]] decides. That part gives the money back as a cautious local choice. The law may protect a bank that did not know |
| Given before the power was recorded | The person had no authority. If it is not sent, end it. If it was sent, **Orders without valid consent** in [[Account-Holder-Events]] applies |
| Needs several signatures, and one signer loses the power before the last one signs | That signature no longer counts. The order was not yet given. It waits for another valid signature until its time limit. This is a local choice |

The notice and the acceptance of an order get one durable order in the bank's records, also if they arrive together. The later of the two meets the state that the earlier one left. A retry never changes it.

The end of a power is no denial of older orders. Whoever says that an older order was not given must say so, and then EXC-07 to EXC-09 apply.

## Directors

1. *Proof of a new director.* The decision that appointed the person, the statutes or signing rules that apply, and an extract of the public register. The bank checks at every change that the power fits the law and the statutes. The French Court of Cassation asks this of a bank. The same check at BE and MA is a local choice.
2. *Not published yet.* The bank may act on a proven decision before the register shows it, because the company cannot use the missing entry against the bank. It looks at the register again after one month. If the entry is still missing, it asks the company and goes to REVIEW. The recorded power stays meanwhile.
3. *A director who left.* A notice with the decision or the register entry stops the power at once. It can come from the company, from the director concerned or from a new director. The bank does not wait for the publication, although the law protects somebody who relied on the register. A notice from a recorded director or agent of the company without proof also stops the power, but only until the end of the next business day unless the proof arrives. A notice without proof from anybody else changes nothing yet. The bank asks the company the same day.
4. *Resignation.* A director who says that they have resigned loses the access at once. The bank tells the company.
5. *Agents of the company.* A mandate that a former director signed for the company stays, because the company gave it. The bank sends the new director the list of all recorded powers and asks which ones end.
6. *Nobody left.* If no director or agent is left, or those left can only sign together with somebody missing, the account takes no new order. Money still arrives and older orders follow the table above. The bank tells the company at its last known address. It accepts a new director under point 1, or a person whom a court has named. It never chooses one itself.
7. *Not an event of the company.* The death, incapacity or insolvency of a director is no event of the holder under ACC-15. It ends only that person's power. If the company itself becomes insolvent or is dissolved, [[Account-Holder-Events]] decides.

## Joint holders

1. *Joining.* As a local choice nobody is added to an open account. The people who want an account together ask for a joint one under [[Account-Opening]], and the holder of the old one moves the money with an ordinary order. So each new holder is checked, the shares and earlier events of the old account stay clear, and a restriction on the old account cannot reach the newcomer.
2. *Leaving.* No holder can be taken off an open account, and none can turn it into the sole account of another. A holder who wants to leave tells the bank. The notice works as an objection under **Objection** in [[Joint-Account-Events]] from the moment it arrives, so nothing new is sent without all holders. The bank tells the others the same day.
3. *The money.* The bank divides nothing by itself. The holders tell it together in writing who gets what. Then the account closes under ACC-13 and each may ask for an own one. If they do not agree, the account stays “all together” until they do or a court decides. At MA a registered letter from one holder can also lead to closing, see **Moroccan joint accounts** there.
4. *Debts.* Leaving frees nobody from what was owed before. The lab has no overdraft, so this concerns only an amount that the bank may still claim.
5. *From “each alone” to “all together”.* Any one holder can bring this about, as an objection. The way back needs all of them, see **End of an objection** there.
6. *Agents.* Agents of all holders stay when an account becomes “all together”, unless a holder ends the mandate. An agent of one holder then gives only that holder's signature.

## Doubt and dispute

- *Doubt whether an order is covered.* The bank stops the order before sending, asks the holder the same day by a safe way and says exactly what it asks. Silence never gives a power. Without an answer the order is refused at its time limit. An instant order is refused at once. French law lets a bank read silence as a yes if its letter said so. This lab does not use that.
- *Two proven and opposite claims.* For example two directors each bring a decision that removed the other. The bank does not judge which is right. It stops the power of both to act alone and accepts only what both sign, until one of them brings a later decision that the other accepts, a court decides, or the register settles it and REVIEW agrees. It tells both the same thing.
- *One proven claim.* It prevails over one without proof.
- *Older orders.* A dispute changes nothing about an order that was given with a recorded power before the first claim reached the bank. The company can still withdraw or deny it as the rules allow.
- *Record missing.* If the bank cannot show who gave a power or when, the person can order nothing new, and REVIEW looks for the document or asks the holder. Orders already sent follow the rules on consent.

REVIEW decides by the end of the next business day or records why it could not. It then escalates each business day.

## Reports to the registers

| Bank | What is reported | By when |
|---|---|---|
| BE | The start and the end of the position of holder, joint holder or agent, for each person, to the central contact point (S524) | Business day 5 after the day of the change, counted as in [[Account-Opening]] |
| FR | A changed holder or agent, with the full current record of the account, to the national file of accounts (S526). For a company that includes its legal representatives and whoever holds a delegation of power. A person who may only sign is not reported (S546) | One month after the change |
| MA | No such register was found | Not applicable |

A power that was stopped and given back within the check of MND-03 did not end, and nothing is reported. No live register is contacted.

## Choices for the owner

| Choice | Suggestion | Alternative |
|---|---|---|
| When a notice of end counts | At once, in any form | After one to three business days, or only in writing, as some banks do. The former agent could then still pay in between |
| One joint holder ends the mandate of all | Yes, in every country | Ask for all signatures at MA. An agent whom one holder no longer trusts would then stay |
| Adding or removing a holder on an open account | Not possible. A new account is opened | Allow it with the written agreement of all. Every older rule on shares, attachments and events would then need a date for each holder |
| Money ordered by a former agent before the bank knew | Given back, as [[Payment-Exceptions]] says | The bank relies on the law that protects those who did not know |

## Out of scope

Cards and other instruments that the former agent still holds, powers over safes and securities, children and their parents, and how a company chooses its directors. If an order depends on one of these, the verdict is inconclusive.
