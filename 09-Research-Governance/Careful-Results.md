# Careful results

Method · 2026-12-30. The owner chose on 30 December 2026 how the lab treats a case in which no law or ruling gives a clear answer: with a careful result that the owner picks from prepared suggestions. Such a rule can move on to design, marked as not legally confirmed, and a lawyer checks it before any real use. The owner still approves each set of rules. The decision itself stands in [[Decision-Log]].

A careful result is a choice for a lab with made-up banks and money. It says nothing about what the law requires. The question stays open in [[Knowledge-Gaps]], and `--ready` stays blocked for every rule that builds on it.

## When it is allowed

All of these must hold for the question and the country. `python3 -B scripts/research.py --design RULE` checks what the tables show. The rest is for the reviewer.

- **The question is legal and open.** Its row in [[Resolution-Questions]] says qualified, and the class of the gap in [[Blocker-Register]] is legal or regulation. A question of behavior, money or policy keeps its own way.
- **The law gives no answer.** No finding for the question in that country is supported, no source of the gap decides it, and the position in [[Legal-Opinions]] is reasoned, qualified-review or contract-dependent. If the law answers one issue of the question, apply it and split the question.
- **The research is finished.** The row in [[Blocker-Register]] says silent. No evidence entry of the gap is pending, unavailable, overdue or in conflict, whichever question or country it belongs to. The official law of each country and of the EU was read where it is in scope. The last attempt for the question is limited and current. A position of evidence-unavailable is unfinished research, because somebody has not read the law yet.
- **Others have challenged it.** The challenge of the gap and the challenge of the legal position are passed, current and not by the author. Whoever prepared the result did neither of them.
- **The owner picked exactly this text.** The entry in [[Decision-Log]] quotes what the lab does word for word, as the owner saw it, and a line there names the result and its revision.
- **Nothing else is open.** Every open legal question of the gap, in every country of its scope, has a result that names the rule. Questions of policy or scheme are supported. A conditional one still waits for a choice or a proof, so settle it first. A conditional answer on behavior, operations or money holds under the condition that it states and does not block. If one question does not touch the rule, split the gap or the rule first.

If one condition fails later, for example because a new ruling is found, `--design` blocks again and says why. A pick lapses when the text, the question, a finding or the legal position changes.

## How to record one

1. Finish the research and both challenges. Prepare at least two results that the owner can pick from. Say for each what a bank then does, who bears the loss if a court decides otherwise, and which one is suggested. The proposed meaning of careful is that the customer does not lose money or a right because the question is open, and that no money leaves the bank that could not come back. If these two pull apart, or if somebody else has a claim, such as a creditor or an heir, say so and let the owner weigh it.
2. Ask the owner through [[Owner-Choices]] and the steps in [[Definition-Of-Ready#Ask the owner]], with the exact words that the row will have under *What the lab does*. An answer picks a result and approves no rule. The entry in [[Decision-Log]] quotes the words of the picked result between “ and ”, and names the other results that the owner could have chosen. Those get no row, because one question has one result for a rule.
3. Add a row below. Write **Not legally confirmed (LR001)**, with the actual ID, at the end of the outcome of each rule that the row names. The check asks for the mark in the rule and the row together. Commit both.
4. Print the line with `--design`. It names the result, its rules and the revision. In a later commit, put it into the entry of [[Decision-Log]] that holds the owner's words. The delivery check refuses a pick whose text no earlier commit holds. A result can have one such line. Withdraw an older one first. The decision log holds no code block, comment or HTML tag, because a line in one would count although readers do not take it for a decision.
5. Have the set reviewed and approved as [[Definition-Of-Ready]] says. Ask the reviewer to compare the outcome of each marked rule with the words of the result. No script can see that a rule says the opposite.
6. Renew the attempt for the question and then both challenges, because the mark changed the text that they cover. Do this after the entry with the pick. Its last line makes none of them stale, but its text can when it names the gap or one of its rules.
7. When the question is answered, take the mark, the row and the gap out together and follow the answer. Start the pick line with *Withdrawn* and name the law or ruling, before the words *Owner picked*. A withdrawn pick without a reason is an error, and the delivery check shows the reviewer each new one. It cannot see whether the reason is true, so the reviewer reads the law or ruling. A pick without its row, or for a rule that the row no longer names, is an error. A question that somebody closed by mistake can therefore not end as an ordinary rule without anybody noticing. Until the mark is gone the release check stays blocked, also if the gap has been closed by mistake.

```text
- Owner picked LR001 for RULES REVISION
```

A public case must show what happens under the result and call the legal part inconclusive. A judge never reports it as lawful or as a breach.

## Results

The first four belong to one choice of the owner on 31 December 2026. The pick counts only with its line in [[Decision-Log]].

| Result | Gap | Question/area | Rules | What the lab does | Why it is careful | What would overturn it | Prepared by |
|---|---|---|---|---|---|---|---|
| LR001 | G002 | Q006/BE | LIM-03 | The bank counts an instant payment that has no result after ten seconds toward the daily limit of its day, as it did before. After a success it goes on counting it. As soon as a failure is known, it stops. It refuses an instant order that would exceed the limit. If the order fails only because of the open payment, the bank says so at once. It always says how to raise the limit, and a new limit counts at once unless the customer has chosen a delay. | No order is accepted above the limit that is in force. The customer can usually pay after raising it. Risk: a refusal for a payment that never happened, and the bank answers for it | A ruling or an answer of the Commission or the European Banking Authority that an open payment does not count, or the new EU rules on limits when they apply | Claude |
| LR002 | G002 | Q006/FR | LIM-03 | The bank counts an instant payment that has no result after ten seconds toward the daily limit of its day, as it did before. After a success it goes on counting it. As soon as a failure is known, it stops. It refuses an instant order that would exceed the limit. If the order fails only because of the open payment, the bank says so at once. It always says how to raise the limit, and a new limit counts at once unless the customer has chosen a delay. | No order is accepted above the limit that is in force. The customer can usually pay after raising it. Risk: a refusal for a payment that never happened, and the bank answers for it | A ruling or an answer of the Commission or the European Banking Authority that an open payment does not count, or the new EU rules on limits when they apply | Claude |
| LR003 | G002 | Q012/BE | LIM-03 | After ten seconds without a result the bank makes the money usable again and places no new hold for that payment, whatever the contract says. If the payment turns out to have arrived, the bank debits nothing by itself and asks the customer for the money. | The customer keeps the use of the money. Risk: the bank can lose the amount if the payment arrived | A ruling or an answer of an authority that allows a new hold. A customer's own agreement was the other choice | Claude |
| LR004 | G002 | Q012/FR | LIM-03 | After ten seconds without a result the bank makes the money usable again and places no new hold for that payment, whatever the contract says. If the payment turns out to have arrived, the bank debits nothing by itself and asks the customer for the money. | The customer keeps the use of the money. Risk: the bank can lose the amount if the payment arrived | A ruling or an answer of an authority that allows a new hold. A customer's own agreement was the other choice | Claude |

## Limits

- The check compares records. It cannot tell whether a search was good, whether a result is careful or whether the words of the pick are the owner's. A person or another agent reads those.
- A challenge goes stale when the text changes and not with age. Changes of the law are caught in two other ways: a source whose review is overdue blocks, and so does a last attempt that is 90 days old. A new ruling that nobody has looked for in that time stays unseen.
- The entry can also quote a result that the owner refused. The reviewer reads which quote was the pick.
- Some gaps have a plan for an experiment. G002 is one. Their attempts and challenge go stale with an entry in the decision log that names the gap or speaks of an experiment, see step 3 under [[Blocker-Resolution#Continue until the accessible work is done]]. A new sentence elsewhere that shares words with the question does the same for every gap, so `--design` can ask for a renewal although no answer changed. The pick and the approval stay valid.
- On 30 December 2026 no open question met all conditions. The French questions of G002 were nearest. They lacked current challenges, a current record that the search has ended, and an answer to Q005 and Q011, two conditional questions of policy. They cannot pass alone, because G002 also covers Belgium, unless the gap is split by country. For G003 and G014 the search of documents was also recorded as incomplete. For Belgium most official texts were still missing, and G015 to G017 were still under research. On 31 December the Belgian text for G002 was confirmed too, see [[Belgian-Bill-Check]], and the owner picked the four results above. They are the first ones.
