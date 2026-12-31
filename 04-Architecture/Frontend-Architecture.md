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
- If an answer is older than the last order or notice of the person, the page says so with the text that came with it (SEE-06).
- Time on a page is the time of the bank. The page never uses the clock of the computer to say how long something lasts.

## A payment on the pages

| Moment | What the page does |
|---|---|
| Typing | Sends a field when the person leaves it. A new name or number makes a new name check. The page says that it is waiting, at most five seconds of the run |
| Warning about the name | It is read out by a screen reader before *go on* can be used, and it has the focus |
| Terms | Shows what `showTerms` returned. A change leads back and makes new terms |
| Confirm | Makes the order key first and keeps it with the number of the page in the storage of this tab, without a name or number. Then leads to the provider |
| Back from the provider | Sends the order with the proof and this key. The button cannot be used twice |
| Reload, a second tab, the way back | The page finds the key and asks for the state of the order. It never makes a new key for the same terms |
| No answer | Shows that the order may still be paid. *Try again* sends the same key |
| The day has changed | Shows the new terms. The old ones cannot be confirmed |
| The session ends | Leads to the sign-in and back to the same payment. Nothing that was typed is lost, because the prepared payment lies at the bank |

## Two new pages

The accepted screens do not know a program of a customer. These two are proposals and go to the owner with their words.

**C9. Let a program in.** The person comes here from `bank sign-in`.

| Sees | Does |
|---|---|
| The name of the bank and that a program on this computer asks for access. Whether it said that an AI agent uses it | |
| Three levels: *only look*, *look and prepare payments*, *everything except confirming a payment*. For an agent of a customer the second one is marked | Chooses one |
| “This program never gets your device or your secret. It cannot confirm a payment. The access ends when you sign out or after five minutes without use” | Signs in with both elements, or stops |

**C10. A payment that a program prepared.** The person comes here from the link.

| Sees | Does |
|---|---|
| After the sign-in: “A program prepared this payment. Check it as if you had typed it yourself” | |
| Everything of C4 and C5: the result of the name check with its warning, both parties, amount, charges, days | Goes on after the warning, corrects, or stops |
| | Confirms with both elements, as in C5 |

The link holds only the opaque ID of the prepared payment. Another customer who opens it gets *not found*.

## The brand of a bank

A folder that `edge` reads at its start:

| File or value | Form | Test |
|---|---|---|
| `brand.json` | Follows [brand.v1.schema.json](contracts/brand.v1.schema.json). An unknown key is refused | Schema |
| Colours: main, on main, accent, background, text, danger | `#RRGGBB` | Contrast of text at least 4.5 to 1, of borders and signs at least 3 to 1, as WCAG 2.2 asks at level AA |
| Logo, light and dark | SVG or PNG, at most 100 KiB | An SVG with a script, a link or a foreign address is refused |
| Font | One WOFF2 file, at most 200 KiB, or the font of the system | Its licence is named |
| Help line, help page | Text and an https address | Form |

A bank cannot brand the words of a notice, a warning or a contract, the order of a page, or the colour of a warning below the contrast. The brand shows the name of the bank only as a picture. The name in words comes from the settings.

`bank brand check ./brand` tests the folder and makes a page with all parts in this brand, so that a person can look at it before it is used.

## Access for everybody

The goal is WCAG 2.2 at level AA, as the accepted screens ask for keyboard and screen reader. Three tests carry it:

1. An automatic test with axe on every page, in each state. It finds only a part of the faults.
2. A test with the keyboard alone for each of the four runs.
3. A person or an agent reads each page with a screen reader once for each release, and writes down what was said. Without such a reading the release says that nobody did it.

## Protection in the browser

- The session lies in a cookie that no script can read. A page keeps no token.
- A strict content policy allows scripts and styles only from the own address, no inline script and no frame around a page.
- Text of others is shown as text. No part of a page takes HTML from an answer.
- No font, script, picture or measurement comes from another address.
- A page that shows an account is never stored by the browser.

[[Security-Architecture]] has the rest.

## Size and browsers

The first page of a customer needs at most 150 KiB of script after compression. This is a goal and not a measurement. A build above it stops until somebody raises the limit with a reason. The browsers are those of the SDK, see [[SDK-And-Command-Line]].
