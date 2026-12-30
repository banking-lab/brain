# Clearing and settlement

Draft for owner review · 2026-12-30 · Apply the shared evidence and failure rules in [[Business-Specifications]].

These rules describe two fictional euro services that move money between BE and FR. One carries ordinary transfers and the other instant transfers. MA uses neither. Its euros at FR belong to [[Correspondent-Operations]]. Public cases are in [[Clearing-Cases]].

**What these rules leave to others.** They say what a service does with an item that a bank sends to it. They do not say when a bank may or must send an item, and they never permit it to send one. They also do not say what a bank books or tells its customer. [[Ordinary-Transfers]], [[Instant-Transfers]], [[Payment-Exceptions]] and the approved rules in [[Message-Contracts]] and [[Payment-Exception-Basics]] own that. If those rules do not settle whether a bank may send money back, the bank does not send it.

**Words used here.**

- An *item* is one instruction to move one amount from the sending to the receiving bank. An *original* is a new transfer. *Money going back* is a Return of an ordinary transfer or a positive answer to a recall or customer request.
- A *position* is the money that a bank has at one service. BE and FR each have one position at each service. Money at one service never covers an item at the other. No position can be negative, and there is no credit.
- *Cover* is the position less every reservation that is still open.
- A *window* is one of three times on an open day, 09:00, 12:00 and 16:00, at which the ordinary service settles. The run of all queued items at a window is its *pass*.
- An *open day* is a day on which T2 is open in the calendar that the run records. Dates and times are those of Brussels, which are the same as those of Paris. A day ends at midnight. The instant service works at every hour of every day.
- *Receipt* is the time at which the service durably recorded an item. If two items have the same time, the order in which the service recorded them counts. A time given for a window includes that millisecond.

**Opening money and funding.** A run declares the opening position of each bank at each service and every later funding event with its own ID, bank, service, amount and time. The service adds each event once at its time. Nothing else adds money to a service, takes money from it or moves money from one service to the other. No person books such an event by hand. If an event falls into an outage of the service, it is added after the restart, once the missed passes have run or the instant service has done what **Deadline** says about a restart. It counts only from then on. A second event with the same ID and other content is not added, and operations are alerted.

**Which items are accepted.** The service first validates an item under [[Message-Contracts]] and then tests CFG-02 once, with the version of the configuration in force at receipt. If a flag or the link is off, it rejects the item at once. If a flag or a version is missing or two versions overlap, it isolates the item and alerts operations. An accepted item goes on under the rules below, also when a flag changes later.

**Accepting money going back.** Flags do not matter for it, whether they are off or missing, because it belongs to an original that has already settled. If the link is off, it is rejected and the bank can send a new one later. The service must have settled the original, and the money goes the reverse path for the full amount. An item that differs from this is isolated. For each original at most one item of money going back can be isolated, waiting or settled. Another one is isolated too. A new item after a rejected one is no repeat.

## Ordinary service

| Rule | Condition | Service result |
|---|---|---|
| CLR-01 | The ordinary service accepts an item | Queue it behind the earlier items of the same sending bank, in the order of receipt. Its first window is the first one at or after its receipt. An item received after 16:00 or on a closed day waits for 09:00 on the next open day. Each item names its *last window*, see below. If no window is left up to that one, reject the item at once. |
| CLR-07 | A window arrives | Run one pass. Visit the queue of BE first and then that of FR, each once, under **How a pass runs**. |
| CLR-02 | An item in a pass is larger than the cover of its sender | If this is not the last window of the item, it stays in its place. If it is, reject the item in this pass. No item is settled in part. |
| CLR-08 | A bank sends money back through the ordinary service | Treat it as any other item, with its own ID and a link to the original. It uses the queue of the bank that sends it. If its last window passes without enough cover, it is rejected like any other item. That rejection ends only this attempt. It is no result for the original, which stays settled, and the money stays with the bank that wanted to send it. |

**Last window.** The sending bank writes the date of the last window in the envelope record that MSG-01 describes, because the service cannot know when the customer's bank counts an order as received. The last window is always at 16:00 on an open day. For an original it is on the open day after the day on which the order counts as received. For a Return it is on the third open day after the day on which the original settled. For a positive answer to a recall or customer request it is on the last day for that answer. If the bank sends money back only after that window, it names the next 16:00 window. The service does not check whether the bank chose the right day. An item without a last window, or with one on a closed day, is isolated.

**How a pass runs.**

1. The pass covers every item and every funding event that the service recorded up to the time of the window. The service first records all of them and then starts. A request to cancel that it recorded later is handled after the pass. An item that a bank sends because something settled in this pass waits for the next window, even if it has the same time.
2. Go through the queue of BE in order. Settle each item that has cover. At the first item that lacks cover and may still wait for a later window, stop settling items that may wait. From there on try only the items for which this is the last window, in order.
3. Do the same for FR. Money that FR received from BE in this pass counts as its cover. The queue of BE is not visited again, even if FR has paid BE in the meantime.
4. After the pass every item is settled, rejected or still in its old place. No item is tried twice in one pass. If the service crashes during a pass, it goes on after the last item with a recorded decision.

So an item on its last window can pass an earlier one that may still wait. Nothing else passes an earlier item without cover. No item is rejected for lack of cover without having been tried on its last window.

**A window that the service missed.** After a restart on the same day the service runs each missed window in order. It uses only the items, requests to cancel and funding events that it had recorded up to the time of that window, and it records the real time of each settlement. A pass that was missed or interrupted is never run or continued after midnight. The service then first carries out the requests to cancel that it had recorded before the outage. After that it rejects at once each queued item whose last window was on a day that has ended, even if the item had cover. The other items keep their place and wait for the next window. An isolated item waits for its finding.

## Instant service

| Rule | Condition | Service result |
|---|---|---|
| CLR-03 | The instant service receives an original that it can accept | If the cover of the sending bank is smaller than the amount, reject at once. Otherwise reserve the amount once and ask the receiving bank whether it accepts. An item received at or after its deadline is rejected at once. Nothing is queued. |

**Deadline.** It is 7,000 ms after the time at which the payer's bank received the order. The item carries that time. The answer of the receiving bank is in time if the service receives it at 7,000 ms or earlier. If none has been received by then, the service rejects the item. If it already knows that its question cannot reach the receiving bank before the deadline, it rejects the item at once.

- *Acceptance in time.* The service records the acceptance and settles in the same durable step. If it crashes before that step, the answer counts as not received. The same holds for a refusal. The receiving bank sends it again, and the time of the new receipt counts.
- *Refusal in time.* The service rejects the item at once with the reason that it was given.
- *Both at the same millisecond.* The service decides on an answer only when its millisecond has ended. If an acceptance and a refusal have the same time, neither counts, and no later answer does. The service alerts operations and rejects the item at the deadline.
- *Restart.* An open reservation survives a restart. After it the service first tests the items that were recorded before the outage and not yet tested, in the order of receipt. One whose deadline has passed is rejected in its turn and reserves nothing. Then it rejects each reserved item whose deadline has passed. Only then does it add funding from the outage. For each item that is still in time it sends its question again with the same ID, unless the delivery is proven.

**Money going back.** A positive answer to a recall or customer request for an instant transfer uses the instant service. It settles at once if the bank that sends it has cover and is rejected at once if not. It reserves nothing, has no deadline at the service and needs no acceptance by the other bank. After a rejection the bank can send a new item with its own ID.

## Both services

| Rule | Condition | Service result |
|---|---|---|
| CLR-04 | An item with cover is due for settlement in a pass, on a timely acceptance or as money going back | In one durable step take the amount from the position of the sending bank, add it to that of the receiving bank, end any reservation for it and record one settlement ID with the time. This is final. Nothing cancels or reverses it. |
| CLR-05 | An item ends without settlement, because it was rejected or cancelled | In one durable step record this result with its reason, take the item out of the queue and end any reservation for it. No position changes. |
| CLR-06 | Settlement committed before notification loss | Replay advice only. Any return is a new related settlement with its own identity. |

**Messages that a service has isolated.** The approved ends of an isolated message apply to banks. At a service these ends apply:

- Two authorised operators of the service settle the finding. One proposes it and the other confirms it. Until then the message has no effect, and an alert stays open. A finding is confirmed when the service has recorded the confirmation. The service then carries it out, and it tests the state of the other items again at that moment. A finding confirmed at the time of a window or earlier counts for that pass.
- *Not a new item.* This is a known message ID with other content, a forged message, or an answer that comes too late or contradicts a result. It is closed without effect. The authenticated sender is told why, and what the state of the first item is if there is one. This is never sent as a rejection, because the bank could take it for a rejection of the first item.
- *Valid.* An ordinary item takes the place in the queue that its receipt gives it and takes part from the next window on. No earlier pass is repeated. If its last window has passed, it is rejected. An instant original is tested under CLR-03 at that moment and rejected if its deadline has passed. Money going back through the instant service is tested at that moment.
- *Invalid.* A new item that cannot be used is rejected under CLR-05.
- *A repeat of an item that the service already has.* It is closed without any effect on the first item, and the sender is told the state of the first. This is the end of money going back if another item for the same original waits or has settled. If two of them are isolated, the finding on the one received first comes first.

**One result.** An item has one result, and the first one recorded stands. A message that says something else is isolated and operations are alerted.

**Notices.** The service stores every notice of a settlement, a rejection or a cancellation in the same step as the result. It sends the notice until the delivery is proven. A repeat has the same content and the same ID and never settles anything again.

**What the banks are told.** After an ordinary item has settled, the receiving bank gets the item with the settlement ID, and the sending bank gets an advice of the change of its position under MSG-08. Before the settlement the receiving bank gets nothing, so that it never credits money that has not come. For an instant original both banks get the confirmation of the settlement. It does not prove that the payee can use the money. The sending bank also gets every rejection. The receiving bank gets one only if it was asked and gave no valid answer in time, and then with TM01. For an instant item TM01 is never sent to the sending bank. A rejection gives the true reason. In the ordinary service ED05 is used only for an original without cover. If the profile has no true code, the service tells the bank outside the profile that the item was not executed. When a bank asks for the state of its own item, the service answers with what it has recorded. The receiving bank is told of an ordinary item that ended without settlement only if it had received something about it.

**Cancelling.** The sending bank can ask the ordinary service to cancel its own original while it is queued or isolated. The service records the request like an item. A request about an item that the service has not received changes nothing, and the answer says so. A request that names a known message ID means the first item with that ID. If the item is isolated because it may repeat another one, the request waits for the finding. If the item is then closed, the answer gives the state of the first item and never says cancelled. If the item is not settled or rejected yet, it is cancelled under CLR-05. A request recorded at the time of a window or earlier counts before that pass. After the settlement the service answers that the item has settled and changes nothing. A recall is then a matter between the banks. An instant item and money going back cannot be cancelled. The request is a record between the bank and the service, not a message to the other bank. Whether the bank may ask is not decided here.

**Conservation.** At every moment the two positions at one service add up to the opening positions and the funding so far. A reservation changes cover and no position, and it is no settlement.

**Records.** OPS-01 to OPS-09 in [[Operational-Evidence]] apply to both services. Record each receipt with its order, the positions and open reservations before and after each change, each pass with the items it tried, and each result and notice. A missed window, a notice without proven delivery and an isolated item without a finding are overdue items under OPS-03. A rejected Return is one at the bank that wanted to send it. When a run ends, the services go on until the declared end of follow-up. They still accept originals for orders that a bank accepted before the run ended, and money going back. An item still queued then is reported as open and gets no result. If the receipts, their order, the positions or the settlement record cannot be read, the check that needs them is inconclusive.

**Examples.** BE has €100 and FR €30 at the ordinary service. A settlement of €100 from BE to FR leaves €0 and €130. BE cannot send another cent without funding, even if it has €200 at the instant service.

FR has €99.99. Its queue holds a Return of €100 that may wait until Thursday and behind it an original of €1 whose last window is today. At noon nothing settles, because the Return comes first and €1 may still wait. At 16:00 the €1 passes the Return and settles. The Return waits with €98.99 of cover.

## Sources and choices

The sources describe real services in general terms. None of them sets the design above.

- STEP2 settles ordinary transfers continuously in central bank money on days on which T2 is open (S045, S161). Payments without enough liquidity wait in a queue, and those not settled by the end of the business day are cancelled (S161). Failed settlement instructions can be sent again (S045). Keeping an item overnight until its last window, three windows, a queue in the order of receipt, the two visits in a fixed order and the exception on the last window are choices of this lab.
- TIPS reserves the money, asks the other bank and then settles or releases the reservation. It settles a positive answer to a recall at once, without a reservation (S053). The limit of 7,000 ms is that of the instant scheme (S050). TIPS also lets banks move money to and from other accounts in central bank money (S053). Allowing none of that, taking an answer at exactly 7,000 ms as in time, and rejecting an item whose acceptance was lost in a crash and one with two opposite answers in the same millisecond are choices of this lab.
- The ordinary scheme lets a transfer be rejected before settlement. It requires a Return, together with the money, for the original amount, at the latest three banking business days after the settlement date. A banking business day is a T2 day. A request to cancel before the settlement follows the procedures of the service (S160). ED05 says that the bank of the payer lacks cover (S176). The rejection of an item after a missed last window, the treatment of a Return without cover, the last moment for a request to cancel, giving a positive answer to a recall or customer request only in full and the rule that money going back cannot be cancelled are choices of this lab.
