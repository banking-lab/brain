# Payment exception evidence

Checked 29 December 2026 for [[Payment-Exceptions]] and [[Payment-Exception-Basics]]. The question was what a bank must do with money it cannot match, how fast it must answer a recall of an instant transfer, and when it must refund a payment that the customer did not order. These are readings of public texts, not legal advice.

## What other rules already cover

| Subject | Covered by | What was missing |
|---|---|---|
| Money that cannot be matched | SCT-06 and SCT-12 return an ordinary transfer that cannot be credited. MAD-09 and MAD-15 limit returns from Morocco. ACC-11, ACC-12 and ACC-18 cover restricted accounts and holder events | Money without an instruction, a return that matches nothing, extra money and an unusable international instruction |
| Recall | SCT-15, SCT-16 and SCT-19 for ordinary transfers. PRF-01 names the instant messages | Reasons, periods, answer time, agreement and bookings for instant transfers |
| Payment not ordered | ACC-17, **Orders without valid consent**, restores the account after an order by someone without authority, including a stranger with a stolen login | How the bank decides that a reported payment was of that kind. Who bears the loss. How the bank recovers the money. The time for a decision in Morocco |

## Money that cannot be matched

| Source | Finding | Limit |
|---|---|---|
| S160 §4.3.2.2 | An ordinary transfer that cannot be credited goes back within three banking business days after settlement, for the original amount and on the original path. It may not be used once the payee was credited | One scheme. It needs the original transfer |
| S179 pp. 5, 18 and 20 | Once settled, money goes back with pacs.004. A rejection by pacs.002 is only for unsettled payments | Best practice. No number of days was found in it |
| S470 [PMPG exceptions and investigations, version 1.0, November 2012, pp. 4–5](https://www.swift.com/sites/default/files/documents/swift_pmpg_guidelines_exceptionsandinvestigations.pdf) | “Unable to apply” is an inquiry that asks for the missing details. The guide suggests status updates daily for fraud and compliance cases, every second business day above USD 100,000 and every fifth business day otherwise | Read through a text extract because the download was refused. Old practice guidance. It sets no day on which money must go back |
| S471 [Belgian Civil Code, Articles 5.133 and 5.134](https://wetwetwet.be/fr/nbw/a/5.134) | Whoever received a payment that was not owed must give it back | Unofficial text. No period, and no rule about banks |
| S378 French civil code, Articles 1302 and 1302-1 | What was received without being owed must be returned to the person from whom it was received | Unofficial text. No period, and no rule about banks |
| S472 [Moroccan code of obligations, WIPO Lex, amended up to Law 31-18, Articles 66, 68 and 75](https://wipolex-res.wipo.int/edocs/lexdocs/laws/fr/ma/ma064fr.pdf) | Whoever holds a value that belongs to someone else without cause must return it to the person at whose expense it was gained | Older consolidation. No period, and exchange control applies separately |
| S326 OCC, printed pp. 55–57 | Suspense items are reconciled and old or large ones escalated | US guidance. No right to move money |

The texts agree that money without a cause goes back to the one who sent it. None sets a time for the cases that were missing. The day on which the bank stops waiting is therefore a choice of the lab. Sending the money to anyone but the bank it came from has no support in these texts.

## Recall of an instant transfer

S092, version 1.2 of 30 September 2026, §§4.3.2.2 and 4.3.2.3, pp. 39–45, was read in full for this question.

| Point | Recall by the payer bank | Request by the payer |
|---|---|---|
| Reason | Duplicate, technical error or fraud only | Any other reason that the payer gives |
| Period | Ten banking business days after execution for the first two, 13 months for fraud | The debit lies within the 13 months before the payer's bank received the request |
| Number | One per transfer | One per transfer |
| Answer | Within 15 banking business days after receipt. Without an answer from the payee the bank must refuse for that reason. No answer is a breach | The same |
| Agreement | Depends on national law and the contract. The bank may debit at once, may ask, or may have to ask | The payee must agree. The payer is told that there is no guarantee |
| Positive answer | The prescribed message, never a new transfer. The amount may differ and a fee may be charged | The same |
| No answer in time | The payer bank may send one kind of message, a request for status. No second recall | The same |

Both rulebooks define a banking business day as a T2 day. A national bank holiday therefore does not stop the count. These periods are the same as for ordinary transfers in S160 §§4.3.2.3 and 4.3.2.4. The seconds of an instant payment do not apply to a recall. Only forwarding between the banks and the service is immediate.

## Payments that the customer did not order

| Source | Finding | Limit |
|---|---|---|
| S077 Articles 70 to 74 | The payer reports without undue delay and within 13 months after the debit. These limits fall away if the bank did not give the payment information. The bank refunds at once, by the end of the next business day at the latest. The account is put back in the state it would have had. The only exception is a reasonable suspicion of fraud, sent to the authority in writing. The text does not say whose fraud. The bank proves authentication, correct recording and booking, and the absence of a technical fault. A recorded login is not necessarily enough. Article 74 sets the loss of the payer. After a report the bank blocks the instrument | EU directive, applied through national law |
| S077 Article 61(1) | A user who is not a consumer can agree other reporting periods and can give up Articles 72 and 74, but not Article 73 | Belgium has the same in VII.29 and France in L133-2 for L133-19, L133-20 and L133-23 |
| S077 Article 2(4) | Articles 71 to 74 also cover the part carried out in the Union when the other bank is outside it | It does not govern the Moroccan bank |
| S190 paragraphs 28 to 52 | The bank may not refuse the immediate refund because the payer was grossly negligent. It may claim the loss afterwards and must prove the negligence. The court describes the exception as fraud by the user | Judgment of 15 October 2026. The payment was accepted to be unauthorised. It does not decide a dispute about consent itself |
| S191 | A payer who reports with undue delay can lose the claim even within 13 months. After misuse of a payment instrument this needs a delay on purpose or by gross negligence | Decided under the older directive. It does not say that the bank may wait with the refund |
| S371 VII.41 to VII.44 | The same rules in Belgium. The text says fraud without saying by whom. VII.43 §3 adds other financial consequences, such as the cost of establishing the damage. VII.44 was read without finding the rule on a missing way to report, which is in Article 74(3) of the directive. The written grounds go to the FPS Economy. The 13 months run from the debit or credit date | Unofficial French text |
| S335 L133-18 to L133-20, L133-23 and L133-24 | The same rules in France. The suspected fraud is that of the user, and the grounds go to the Banque de France. Late refunds carry extra interest. The €50 applies only to loss or theft. The payer bears no loss if no personal security data were used, if the means of payment was misused without the payer's knowledge or if it was counterfeited while the payer had it | Unofficial text. L133-1-1 sets 70 days, or up to 120 by contract, for card payments to a bank outside the European Economic Area. Cards are not in this lab |
| S199 Articles 55 to 57 and the article on the payer's liability | The new regulation will allow 18 months to report. It will let the bank keep the money for up to 15 business days if it has objective reasons to suspect gross negligence or fraud | Signed on 16 December 2026 and not found as published. It applies long after publication. Do not use it now |

**Morocco.** No Moroccan text found sets a time for a refund. One sets a time for the answer to a complaint. The central bank's model agreement gives the client a time to dispute a statement.

| Source | Finding | Limit |
|---|---|---|
| S250 Articles 509, 510 and 519 | A bank that pays without an order signed by the depositor or an agent is not freed from its duty to return the deposit | It names neither a login nor a time. See [[Holder-Event-Evidence]] |
| S441 press report of a ruling in Marrakech | The court ordered repayment of card operations. The bank argued that the report was late and that its records showed the use. An expert found that it could not show where the operations came from | Press report. The customer had to go to court. Card operations, not a transfer |
| S473 [Banque Populaire remote banking terms, file of 7 September 2026, Articles 5 and 13](https://bpnet.gbp.ma/Content/pdffiles/Convention_BAD.pdf) | Every operation with the login counts as the customer's own. A lost login must be reported and confirmed in one day. Statement entries count as approved 30 days after the statement is published | Terms of one bank. Whether a court would apply them against a customer who proves fraud is open |
| S491 [Bank Al-Maghrib circular 10/W/16 of 10 June 2016, Articles 1 to 8](https://www.bkam.ma/content/download/746673/8469196/Circulaire%20n%C2%B010%20W%202016%20relative%20aux%20modalit%C3%A9s%20de%20traitement%20des%20r%C3%A9clamations.pdf) | Any dispute that a customer sends to a bank is a complaint. The bank confirms receipt at once. It has ten working days to call it inadmissible and 40 working days to answer. If special circumstances prevent that, it tells the customer the new date. It must also fix its own times by kind of complaint | It says nothing on the result, a refund or the time to report. The signed scan does not name the first day. The published text in S442, pp. 1146 to 1148, counts from receipt. |
| S492 [Crédit du Maroc terms for its mobile and online service, Article 12](https://www.creditdumaroc.ma/particulier/mentions-legales-mycdm) | A dispute must be reasoned and sent by registered letter within six months after execution. Silence counts as approval and ends the right to sue. The bank's books are proof | Terms of one bank, undated page. The article speaks of operations made by the client, so it may not cover a stranger's order. Whether a court would apply them is open |
| S442, model Articles 40, 43 and 46, printed pp. 1070 and 1071 | The client can dispute an entry within at most 30 days from receipt of the statement. The bank's books prove an operation until the client shows otherwise, and electronic records are sufficient proof. After the ten years for which the bank keeps documents the client can no longer dispute them | A bank must include these minimum clauses (law 103-12, Article 151, printed p. 81, and circular 15/W/16, Article 2, p. 1059). The law accepts statements in court until the contrary is proved (Article 156, p. 82). No text read says that the bank must use the 30 days or the proof against a client, or that it may not refund without them. It does not say what happens to a stranger's order. No ruling on either clause was found. [[Account-Holder-Events]] uses it too |
| S487 Moroccan law 31-08, Articles 2, 15, 18 and 19 | A term is unfair to a consumer if it creates a significant imbalance. One example hinders a claim in court by unduly limiting the means of proof or by shifting the burden of proof to the consumer. The supplier must show that a term is fair. An unfair term is void. A consumer acts for non-professional needs and can be a legal person | An indicative list that leaves room for special laws and the courts. Not applied to a bank's reporting period in any ruling found |

The terms and the ruling point in different directions. S442, circular on mobile payment of 2018, gives five business days for complaints about a mobile wallet and at least seven days to dispute. This lab has no such wallet, so neither applies here. A builder must not copy the EU deadline into Morocco as law, nor treat a login record as final proof.

**The €50.** S335 L133-19 limits the losses from the use of the lost or stolen means of payment, up to the report, to one ceiling of €50. S371 Article VII.44 and S077 Article 74 name the losses from any unauthorised payments that follow from it, with one maximum. All three read more easily as one total for one event than as €50 for each payment. S508, an answer of the [EBA on Article 74(1)](https://www.eba.europa.eu/single-rule-book-qa/qna/view/publicId/2021_6305), says that gross negligence removes the limit. It does not treat several payments, and no ruling on that was found.

**Two holders.** S077 Article 73 starts the refund when the bank notes a payment that was not authorised or is notified of it, and S371 Article VII.42 speaks of a user who denies having authorised a payment. For an order given with an agent's login that user is the holder. This lab therefore lets the holder deny it without waiting for the agent. That is a reading, and no ruling was found. The texts speak of the payer and do not say what a bank must do when one holder reports an order that carries the login of another holder or of an agent. S077 Article 72 says that a recorded login is not necessarily proof that the payer agreed. That supports looking for signs of misuse within the refund deadline. No text or ruling was searched for that says whether the silence of the other holder is enough to keep the payment.

**Not found.** No ruling was found that says what a Belgian or French bank must do by the next business day if it believes that the customer did order the payment. S190 leaves that open. The search covered the texts above, the press release and judgment of S190, and four web searches on Moroccan law and terms in French and Arabic. A second search on the same day read the contents of the official collection S442 and the current lists of rules on the site of Bank Al-Maghrib. It found S491 but no ruling on a disputed transfer that could be opened. Local counsel must still say whether the bank must refund before it decides, how long a customer may wait before reporting and what follows if the bank misses the 40 days.
