# Frontend architecture

Proposed on 31 December 2026 · Part of the new version of the technical design of [[First-Release]], after [[SDK-And-Command-Line]]. It lets nobody build, and no page has been drawn.

[[First-Release-Screens]] and [[First-Release-Supplement]] say what each person sees and does. They were accepted and stay. This note says how the pages are built, how a payment runs through them, what a bank can brand, and which two pages are new.

## The applications

| Application | For | Screens | In the image |
|---|---|---|---|
| `customer` | Customers | C1 to C7, and the two new pages below | `frontend` |
| `staff` | Staff of a bank | B1 to B10, and the pages of the desk | `frontend` |
| `service` | The three people of the service | V1 to V5 | An image of the lab |

They share a library of parts, the SDK and the texts. They are built apart, so a customer never downloads a page of the staff. Hiding a page is no protection. The backend decides what a person gets.

Each is a set of static files. There is no server that draws pages, because every figure must come fresh from the bank, and a second program that sees all customers would be one more thing to protect.

## Layers

| Layer | Does | Rule |
|---|---|---|
| Pages | One for each screen | Shows what an operation returned. Calculates no amount, day or right |
| Parts | Fields, tables, dialogs, messages | Built on React Aria Components, which bring keyboard, focus and announcements |
| Data | Reads and keeps answers for a moment | Only through the SDK. Never shows a change before the bank has confirmed it |
| Texts | Fixed texts come with ID and version from the API. Labels stand in one catalog | A fixed text is shown whole and unchanged |
| Brand | Values for colour, font, logo | Only through named values, never through a style of its own |

## Fresh figures

- A page shows `asOf`, the moment for which a figure is true.
- An open page asks again every five real seconds, for figures, alerts and proposals that wait. These calls carry `Bank-Background: true`, and the bank does not count them as activity. Otherwise an open page would keep a session alive for ever, against CUS-05.
- When the page loads, it also loads `readPublicInfo`: the name of the bank, its customer line and address, and the texts for *no answer* and *signed out*. So it has the accepted words when the bank cannot be reached. If even the first page cannot be loaded, the browser shows its own message, and no design changes that.
- If an answer is older than the last order or notice of the person, the page says so with the text that came with it (SEE-06).
- Time on a page is the time of the bank. The page never uses the clock of the computer to say how long something lasts.

## A payment on the pages

| Moment | What the page does |
|---|---|
| Typing | Sends a field when the person leaves it. A new name or number makes a new name check. The page says that it is waiting, at most five seconds of the run |
| Warning about the name | A status message tells a screen reader that the answer is there. The focus stays where the person types. *Go on* stands after the warning in the page and cannot be used before the warning is shown |
| Terms | Shows what `showTerms` returned. A change leads back and makes new terms |
| Confirm | `startConsent` leads to the provider. The page keeps nothing, because the bank holds the order key with the prepared payment |
| Back from the provider | The bank leads the browser to the page of the prepared payment. The page reads it and finds the consent. If it was given, it sends the order with the `orderKey`. If not, it says “You did not confirm. Nothing was ordered” and shows the terms again |
| Reload, a second tab, the way back | The page reads the prepared payment. If the bank has decided, it shows the payment. Otherwise it goes on with the same key |
| No answer, or `may-still-count` | Shows S09, that the order may still be paid. *Try again* sends the same key |
| The day has changed | Shows the new terms. The old ones cannot be confirmed |
| One minute before the session ends | A message that a screen reader reads: “You will be signed out in one minute” with *Stay signed in*, which calls `readSession`. The page counts from `asOf` and not from the clock of the computer |
| The session has ended | Leads to the sign-in and back to the same payment. The entry and its name check have ended, as [[Payment-Entry]] says. The typed values are still there as a draft, and the bank asks for the name again |

*For the staff* nothing is kept at the bank before it is sent. A form of the staff therefore keeps its text in the page through the sign-in, and only there. If the page is closed, it is gone, and the page says so before.

## Two new pages

The accepted screens do not know a program of a customer. These two are proposals and go to the owner with their words.

The words are proposals. None of them is an accepted text yet.

**C9. Let a program in.** The person comes here from `bank sign-in`. Customers and staff have the same page, with their own words for the levels.

| Sees | Does |
|---|---|
| The name of the bank, and “A program on this computer asks for access” | |
| “Does an AI agent use this program?” If the program said so, *yes* is chosen | Answers yes or no |
| For a customer: *only look*, *look and prepare payments*, *everything except confirming a payment*. With an agent the second one is marked | Chooses one |
| For the staff: *only look*, *look and prepare*, *everything that you may do*. With an agent also “An agent cannot give the second approval and cannot record who somebody is” | Chooses one |
| “This program never gets your device or your secret. It cannot confirm a payment. What it reads, it can pass on. The access ends when you sign out, after five minutes without use, and at the latest after one hour”. For the staff without the second sentence, and with eight hours | Signs in with both elements, or stops |
| Below, also when it is opened from the menu: the open sessions with start, last use, level and whether an agent uses them | Ends one |

**C10. A payment that a program prepared.** The person comes here from the link.

| Sees | Does |
|---|---|
| After the sign-in, from `preparedBy`: “A program prepared this payment. Check it as if you had typed it yourself”. For an agent “An AI agent” | |
| Everything of C4 and C5, with a name check made now: its result with the warning, both parties, amount, charges, days | Goes on after the warning, takes over the name, corrects, or stops |
| If an earlier answer was no match: “The program first asked for the name *Mark Petit*. The other bank answered that it is almost right” | |
| | Confirms with both elements, as in C5 |

The link holds only the opaque ID of the prepared payment. Another customer who opens it gets *not found*.

## The brand of a bank

A folder. `setup files` tests it and writes what `edge` serves into a place of its own. `edge` never reads the folder of the bank, because a web server cannot test it:

| File or value | Form | Test |
|---|---|---|
| `brand.json` | Follows [brand.v1.schema.json](contracts/brand.v1.schema.json). An unknown key is refused | Schema |
| Colours: main, on main, accent, background, text, danger | `#RRGGBB` | Contrast of text at least 4.5 to 1, of borders and signs at least 3 to 1, as WCAG 2.2 asks at level AA |
| Logo, light and dark | SVG or PNG, at most 100 KiB | An SVG with a script, a link or a foreign address is refused |
| Font | One WOFF2 file, at most 200 KiB, or the font of the system | Its licence is named |
| Help page | An https address | Form |

A bank cannot brand the words of a notice, a warning or a contract, the order of a page, or the colour of a warning below the contrast. The brand shows the name of the bank only as a picture. The name in words, the customer line and the text that a screen reader says for the logo come from the settings, so a page cannot name something else than the contract.

`bank brand check ./brand` tests the folder and makes a page with all parts in this brand, so that a person can look at it before it is used.

## Access for everybody

The goal is WCAG 2.2 at level AA, as the accepted screens ask for keyboard and screen reader. Three tests carry it:

1. An automatic test with axe on every page, in each state. It finds only a part of the faults.
2. A test with the keyboard alone for each of the four runs.
3. A person or an agent reads each page with a screen reader once for each release, and writes down what was said. Without such a reading the release says that nobody did it.

## Protection in the browser

- The session lies in a cookie that no script can read. A page keeps no token.
- A strict content policy allows scripts and styles only from the own address, no inline script and no frame around a page. React Aria Components adds one small style by itself, as its program text shows. The builders put this rule into the own style file and allow the added one by its check value. A new version of the library can change it, so the tests in a browser run with the policy on, and a blocked style is a failure.
- Text of others is shown as text. No part of a page takes HTML from an answer.
- No font, script, picture or measurement comes from another address.
- A page that shows an account is never stored by the browser.

[[Security-Architecture]] has the rest.

## Size and browsers

The first page of a customer needs at most 150 KiB of script after compression. This is a goal and not a measurement. A build above it stops until somebody raises the limit with a reason. The browsers are those of the SDK, see [[SDK-And-Command-Line]].
