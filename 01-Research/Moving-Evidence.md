# Moving evidence

Checked 30 December 2026 for [[Moving-Abroad]]. The question was what a bank in Belgium, France or Morocco must do for a private person who opens an account in another country. These are readings of public texts, not legal advice.

S335, S371, S442 and S521 were already in the registry and were read further. S701 and S702 are new.

## Sources

| Source | What it settles | Limit |
|---|---|---|
| S521 Directive 2014/92/EU, Article 11 | If a consumer says that they wish to open an account in another member state, the old bank gives on request a free list, transfers the positive balance if the new account is identified, and closes the account. It does this on the day that the consumer names, at least six business days after the request unless both agree otherwise. It says at once if open obligations prevent the closing | Binds through national law. Read in the original edition. Article 10 on two banks in one country does not apply |
| S701 Belgian economic code, Article VII.62/3 | The same three steps and the deletion of payment instruments, for a bank “in another country”. The list covers standing orders, debit mandates, incoming recurring transfers, dated transfers and debits of the last 13 months. The day is at least six business days after the request. The bank says without delay if obligations prevent the closing | Unofficial text. No exception for an earlier day. The 13 months end with an “authorisation” that this article does not explain |
| S702 Belgian economic code, Articles VII.2, VII.62/4 and VII.62/5 | VII.62/3 applies whenever the old bank is in Belgium, and the rest of the chapter only if both are. So the free service of VII.62/4 and the duty to repair a loss in VII.62/5 count only inside the country | Unofficial text |
| S371 Belgian economic code, VII.25 | The holder can end the contract at any time without cost and at once, unless a notice of at most one month was agreed | Unofficial text |
| S335 French monetary code, L. 312‑1‑7 I, V, VI and VII | Closing is free. For an account in another member state the old bank offers within six business days after the request to close a free summary of automatic and recurring operations of the last 13 months. It transfers the positive balance on the day asked for, at the earliest six business days after the request, if it can identify the new account. A bank repairs harm from a breach without delay. The service is for natural persons who do not act for a trade | Unofficial text in the edition of 29 December 2026. It names no other country outside the Union and does not say what happens with open payments |
| S335, R. 312‑4‑4 | A recurring transfer is one that the same payer sent at least twice in 13 months | Written for the service inside France |
| S442 Bank Al-Maghrib, directive 5/W/2019 of 4 November 2019, pp. 1129 and 1130 | A person can move a sight account from one bank to another. The new bank starts it. The old one gives a list for six months within 30 business days and transfers the balance and closes if asked | It names no bank abroad. That it covers only banks under Moroccan supervision is a reading |

## Where the texts leave a doubt

| Doubt | Draft position |
|---|---|
| Does BE owe the help for a move to Morocco? | Yes, by the words of S701. The directive behind it speaks only of member states |
| Can the person end the account sooner than after six days? | Yes, with END-01 alone |
| Does the French summary exist without a request to close? | The text starts from such a request. The bank gives it anyway |
| Can the person ask for the transfer on a day and keep the account? | Yes. S701 lists the steps one by one. S335 starts from a request to close, so at FR this is a choice |
| Does an account end if the person names no new account? | Yes, on the named day. The money stays owed |
| Which obligations prevent a closing? | Payments without a result, a debt on the account and legal restrictions. An unsent order does not |
| May one holder of a joint account get the list alone? | Yes, if this holder may see the account |

No gap was opened in [[Knowledge-Gaps]], because no payment rule waits for these points. No terms of a real bank were compared.

## Independent reading

Before the draft was shown, a reader without the proposal listed 14 situations from the texts and the notes of this vault. They cover a wish to close today, a payment without a result, a move from Belgium to Morocco and the other way round, a wish to keep the account, a missing or wrong new account, limits and the check of the name, a joint account, an empty list, the start of the 13 months, a wage after the end, events during the six days, the Moroccan directive and a person who trades. The draft takes up all of them.

A second reader then compared the draft at commit `3c290ab` with the texts and the other notes. Five serious faults are corrected. The draft kept an account open against the wish of its holder, gave two results for a name that does not fit, delayed the effect of a request on a joint account, forgot that a closing at MA waits for no payment, and gave a wrong source for the free service. A second look at `af30708` found that a transfer on a named day without the end had been lost, and that a low limit had no result. Both are now covered. A look after the merge of the notes on personal data found that the list could have shown a secret hold, and that the approved entry rules know no payout with an open amount. The list now follows the statement, and the payout has its own conditions.
