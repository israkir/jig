# Legal position standard

These rules ask the questions that hold in most countries. The law of the operator's and the users' countries decides the answer. `legal-sources.md` says how to find it. A rule about a subject the project does not touch is not applicable.

## Position

| Id | Severity | Rule |
|----|----------|------|
| LEG1 | mandatory | The project knows who operates it: a person or a company, in which country, for users in which countries. The pages name the same operator as the contracts, the store listings, and the payment provider. With no company, a named person carries the liability, and the report says so. |
| LEG2 | mandatory | Each activity that may need a licence, registration, or notice is identified from what the product does for a user, and has an answer: held, exempt with the exact exemption, not carried on and why, or open. Look at finance, payments, insurance, health, law, education, gambling, telecoms, employment, and marketplaces. A label such as "educational", "research", or "beta" is not an answer. |
| LEG3 | mandatory | When the position depends on a limit, such as a country, an age, professional users only, or no personal advice, the code enforces the limit and a test guards it. A sentence in the terms does not. |
| LEG4 | mandatory | Every surface tells the same story: home page, app, emails, alerts, generated text, store listing, social posts, and the notice. "Not advice" in the footer and "buy now" in an alert is a fail. |

## Money and investments

| Id | Severity | Rule |
|----|----------|------|
| LEG5 | conditional | Each output about a financial product is placed on this scale: facts, general education, an opinion published the same to everyone, a calculation on the user's own holdings with no suggestion, a suggestion shaped by the user's holdings, goals, or answers, an instruction, an action taken for the user. From the suggestion on, treat it as regulated advice until the law of the user's country says otherwise. The opinion and the calculation need a check too: publishing recommendations has rules of its own, and some exemptions end where a person's own portfolio begins. |
| LEG6 | conditional | A score, screener, model portfolio, ranking, or chat answer is judged by how a user would take it. Test it: enter a portfolio, ask "what should I do?", and keep the output. Filters the user sets with neutral results are safer than a pick chosen for them. |
| LEG7 | conditional | Holding or moving money or assets, placing orders, arranging deals or credit, handling crypto-assets for others, reading bank accounts, and taking a fee tied to a trade each get their own answer under LEG2. Using a licensed provider covers what its contract says it covers and no more. |
| LEG8 | conditional | Performance, backtests, forecasts, and risk are shown fairly: method, period, costs, and limits next to the number, with no promise of return. A paid link, a holding of the author, or any other interest is disclosed where the recommendation appears. A financial promotion is allowed in the country it reaches. |

## Personal data

| Id | Severity | Rule |
|----|----------|------|
| LEG9 | mandatory | A data map lists each kind of personal data with its source, purpose, legal ground, storage place, retention, and recipients. It includes logs, analytics, backups, support tools, and prompts sent to a model. The project knows for each whether it decides the purpose or acts for someone else. |
| LEG10 | mandatory | The notice is easy to find before data is collected and matches the map. A recipient, purpose, or kind of data in the code but not in the notice is a fail. So is a promise the code does not keep, such as "we never store" or "deleted at once". |
| LEG11 | mandatory | Only what a purpose needs is collected. Financial, health, biometric, location, and children's data, and data that reveals belief or origin, get a separate look: the stricter ground, the assessment the law asks for, and tighter access. Financial records are sensitive to people even where the law does not list them. |
| LEG12 | mandatory | Each company that receives personal data has data processing terms that apply to the project's plan, and a lawful route for data that leaves the country. |
| LEG13 | mandatory | A person can get, correct, and delete their data, and withdraw consent, within the legal time. Try it on a local account. Deletion reaches every store on the map, or the notice says what is kept and why. |
| LEG14 | conditional | Tracking that is not needed for the service waits for consent where the law asks for it. Refusing is as easy as accepting. Check it in the browser: storage and requests before any click. |
| LEG15 | recommended | There is a written way to notice, judge, and report a breach within the shortest deadline that applies, with a named person. |

## Data and services from others

| Id | Severity | Rule |
|----|----------|------|
| LEG16 | mandatory | Each API, feed, dataset, model, and scraped page has one row: the account and plan in use, the terms with URL and date, and who in the project accepted them. Data that comes through a library is a source too. The library's licence gives no right to the data. |
| LEG17 | mandatory | The real use fits those terms on each point: commercial use, display to end users, redistribution or an API of our own, storage and its length, derived values, use with a model, number and type of users, countries, rate, and required credit. Silence in the terms is not permission: mark it unproven and write the question for the vendor. |
| LEG18 | mandatory | Data is taken in a way the source allows. An unofficial endpoint, scraping against the terms, a shared or personal account behind a product, or a false client name is a fail, also when it works and others do it. Free to read is not free to republish. |
| LEG19 | conditional | Data that passes through a vendor may have an owner behind it, such as an exchange, a publisher, a map provider, or a public body. Both sets of terms are met, including user types, fees, usage reports, and notices that the owner asks for. |
| LEG20 | recommended | Limits the vendor puts on end users are passed on in our terms. The project can remove a source's data when the contract ends, and knows which features stop. |

## Ownership

| Id | Severity | Rule |
|----|----------|------|
| LEG21 | mandatory | The licence of the project fits how it is distributed or hosted, and the notices and source offers its parts require are delivered. Package licences follow DEP10 in the dependency standard. |
| LEG22 | recommended | The operator can show its right to everything it ships: code from contractors and contributors, an employer's claim, fonts, images, text, training data, and copied snippets. Names and logos of others are used only to identify them, with no hint of endorsement. The project's own name was searched for conflicts. |

## Customers

| Id | Severity | Rule |
|----|----------|------|
| LEG23 | conditional | Terms are shown before the user is bound, accepted by a clear act, and stored with version and time. They describe this product, not a template's, and a sentence the product contradicts is a fail here. They cover use limits, ending an account, changes, governing law, and disputes. |
| LEG24 | conditional | Price, tax, renewal, and trial end are shown before payment. Cancelling is as easy as joining. Withdrawal and refund rights of the user's country work in the product. |
| LEG25 | mandatory | Each claim about accuracy, coverage, speed, savings, security, certification, or customers has proof in the project's hands. Reviews and user counts are real. |
| LEG26 | conditional | Where the law asks for an accessible service, the project meets the named standard and publishes the statement. The technical check is the web standard of `audit-frontend`. |

## Models and automated decisions

| Id | Severity | Rule |
|----|----------|------|
| LEG27 | conditional | People are told when they talk to a machine or read generated content, where the law asks. A decision about credit, work, insurance, housing, or access to a service made by software is placed in its risk class, can be explained, and can be reviewed by a person. The model provider's terms allow the use, and personal or licensed data goes to it only as LEG12 and LEG17 allow. |

## Liability

| Id | Severity | Rule |
|----|----------|------|
| LEG28 | recommended | For each way the product can cost a user money, health, or data, the project knows who would bear it: limits in the terms and where the law voids them, what vendors exclude, insurance, and whether a person or a company stands behind it. Limits never replace fixing the cause. |

## Evidence

LEG1: the imprint, terms, store listing, and payment account side by side, or the user's answer. LEG2: the activity list with the exemption's citation. LEG3: the guard in code and its test. LEG4: the quoted lines from each surface. LEG5 and LEG6: the prompt or input and the output it gave, with the step on the scale. LEG7: the flow of money or orders and the provider's contract clause. LEG8: the screen with the figure and what stands next to it. LEG9: the map, built from schema and network calls. LEG10: the notice's sentence next to the code that agrees or differs. LEG11: the field, its use, and the assessment. LEG12: the processor's terms and the transfer mechanism. LEG13: the local request and the stores checked after it. LEG14: storage and requests on first load and after a refusal. LEG15: the document. LEG16: the client or library call and the terms' URL and date. LEG17 and LEG18: the clause next to the line of code that uses the data, and the screen with the credit. LEG19: the owner's policy next to the vendor's, and the user type in the product. LEG20: the passed-on clause, and the way to purge. LEG21: the licence files and the delivered notices. LEG22: the agreement, licence, or purchase. LEG23: the sign-up flow and the stored acceptance. LEG24: the checkout and the cancel path, in test mode. LEG25: the claim and its proof. LEG26: the statement and the last check. LEG27: the screen, the risk class, and the provider's clause. LEG28: the clause, the policy, or the user's answer.
