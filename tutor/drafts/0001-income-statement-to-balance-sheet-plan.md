# Plan 0001: how the income statement connects to the balance sheet

**Objective O1:** the learner can explain how the income statement connects to the balance sheet - net income flowing into retained earnings (and so equity), why the balance sheet still balances, the role of dividends, and accrual items (e.g., revenue earned on credit raising accounts receivable, expenses accrued raising liabilities, depreciation reducing an asset) - and trace one period's transactions from income statement to balance sheet.

**Requested minutes:** 20. **Total word budget:** 3,000 words of visible text (150 per minute).

**Tangible win:** the learner takes five small transactions (a credit sale, accrued wages, depreciation, a dividend, a cash sale), builds the income statement, rolls net income into retained earnings, and shows that assets equal liabilities plus equity.

Notes for the writer. There is no MISSION.md or NOTES.md yet, so no warm-up from earlier records: use a short pre-question on what each statement is for. `PREFERENCES.md`: a short, simple explanation first (at most five sentences), then the detail with each formula explained, one idea at a time, one to three worked examples per new idea. Analogies only from computer science (for example a running balance as state, the income statement as a log of events over a window and the balance sheet as the state snapshot after replaying it; double entry as a checksum/invariant). Do not use accounting-course or finance analogies as the big picture. Casual, direct tone.

## Sources

1. PRIMARY: OpenStax, Principles of Accounting Vol. 1, 4.5 Prepare Financial Statements Using the Adjusted Trial Balance - https://openstax.org/books/principles-financial-accounting/pages/4-5-prepare-financial-statements-using-the-adjusted-trial-balance - the order of the statements and how net income and dividends produce ending retained earnings that goes onto the balance sheet.
2. OpenStax, Principles of Accounting Vol. 1, 4.3 Record and Post the Common Types of Adjusting Entries - https://openstax.org/books/principles-financial-accounting/pages/4-3-record-and-post-the-common-types-of-adjusting-entries - worked entries for accrued revenue, accrued expense and depreciation, and their effect on assets, liabilities, equity and net income.
3. OpenStax, Principles of Accounting Vol. 1, 2.3 Prepare an Income Statement, Statement of Owner's Equity, and Balance Sheet - https://openstax.org/books/principles-financial-accounting/pages/2-3-prepare-an-income-statement-statement-of-owners-equity-and-balance-sheet - the accounting equation as the balance sheet.
4. OpenStax, Principles of Accounting Vol. 1, 2.1 (statements and how they interrelate) - https://openstax.org/books/principles-financial-accounting/pages/2-1-describe-the-income-statement-statement-of-owners-equity-balance-sheet-and-statement-of-cash-flows-and-how-they-interrelate - what each statement is, snapshot versus period, accrual basis.
5. OpenStax, Principles of Finance 2e, 5.3 The Relationship Between the Balance Sheet and the Income Statement - https://openstax.org/books/principles-of-finance-2e/pages/5-3-the-relationship-between-the-balance-sheet-and-the-income-statement - net income feeding retained earnings, dividends, double entry, expense versus payable.

## Required points

P1: The income statement reports revenue minus expenses over a period (net income), while the balance sheet is a snapshot of assets, liabilities and equity on one date; the two statements are linked, and the income statement comes first because the balance sheet needs its result. (source: https://openstax.org/books/principles-of-finance-2e/pages/5-3-the-relationship-between-the-balance-sheet-and-the-income-statement; https://openstax.org/books/principles-financial-accounting/pages/2-1-describe-the-income-statement-statement-of-owners-equity-balance-sheet-and-statement-of-cash-flows-and-how-they-interrelate)
> "The income statement was first since net income (or loss) is a required figure in preparing the balance sheet."
> The balance sheet "lists what the organization owns (assets), what it owes (liabilities), and what it is worth (equity) on a specific date"

P2: Net income, the one bridge number, adds to retained earnings (the equity account for cumulative earnings kept in the business), so a profit raises equity and a loss lowers it. (source: https://openstax.org/books/principles-of-finance-2e/pages/5-3-the-relationship-between-the-balance-sheet-and-the-income-statement)
> "Thus the result (net income) of the income statement feeds the retained earnings account on the balance sheet."
> "net income increases the value of the organization" (source: 2.1 page above)

P3: Dividends are a payout of earnings to owners: they reduce retained earnings (so equity and, on the asset side, usually cash), and they are not an expense, so they never appear on the income statement and never change net income. Formula: ending retained earnings = beginning retained earnings + net income - dividends. Limit: a dividend lowers equity without being a cost of earning revenue. (source: https://openstax.org/books/principles-financial-accounting/pages/4-5-prepare-financial-statements-using-the-adjusted-trial-balance)
> "Dividends are taken away from the sum of beginning retained earnings and net income"
> "issuing dividends does, in fact, reduce the organization's assets" (source: 2.1 page above)

P4: The balance sheet still balances because Assets = Liabilities + Equity and every transaction is recorded with two equal sides; a revenue or expense changes equity (through retained earnings) and an asset or liability by the same amount, so the equation holds after each one. (source: https://openstax.org/books/principles-financial-accounting/pages/2-3-prepare-an-income-statement-statement-of-owners-equity-and-balance-sheet; https://openstax.org/books/principles-of-finance-2e/pages/5-3-the-relationship-between-the-balance-sheet-and-the-income-statement)
> "Notice the balance sheet is the accounting equation in financial statement form: Assets = Liabilities + Owner's Equity."
> "This means that every transaction has two sides: a debit and a credit. They must be equal."

P5: Revenue earned on credit is recorded when earned, even though no cash has arrived: assets (accounts receivable, or interest receivable in the book's example) rise and equity rises through revenue and net income, with liabilities unchanged. (source: https://openstax.org/books/principles-financial-accounting/pages/4-3-record-and-post-the-common-types-of-adjusting-entries)
> "Interest is revenue for the company on money kept in a savings account at the bank."
> Entry in the page: Debit Interest Receivable $140; Credit Interest Revenue $140. Effect stated: assets increase by $140, stockholders' equity increases by $140 through revenue, net income increases, liabilities unchanged.
> "transactions are generally recorded in the financial statement when the transactions occur" (accrual basis, 2.1 page above)

P6: An expense incurred but not yet paid is recorded now: the expense lowers net income and equity, and a liability (such as salaries payable) rises by the same amount, with assets unchanged until the cash goes out. (source: https://openstax.org/books/principles-financial-accounting/pages/4-3-record-and-post-the-common-types-of-adjusting-entries)
> "The company has an accrued expense." Salaries earned but unpaid: "Cash will be given to the employees at a later time."
> Entry in the page: Debit Salaries Expense $1,500; Credit Salaries Payable $1,500. Effect stated: liabilities increase by $1,500, stockholders' equity and net income decrease by $1,500, assets unchanged.

P7: Depreciation spreads the cost of equipment over its use: depreciation expense lowers net income and equity, and the asset's book value falls through a contra-asset account (accumulated depreciation) that is deducted from the equipment's cost; no cash moves. (source: https://openstax.org/books/principles-financial-accounting/pages/4-3-record-and-post-the-common-types-of-adjusting-entries; https://openstax.org/books/principles-financial-accounting/pages/4-5-prepare-financial-statements-using-the-adjusted-trial-balance)
> "Accumulated Depreciation–Equipment is a contra account to Equipment."
> Entry in the page: Debit Depreciation Expense–Equipment $75; Credit Accumulated Depreciation–Equipment $75. Effect stated: book value of assets decreases by $75, stockholders' equity and net income decrease by $75, liabilities unchanged.
> "The accumulated depreciation ($75) is taken away from the original cost of the equipment" (4.5 page)

P8: Limit and misconception: net income is not cash. Under accrual accounting the three items above change net income without cash moving (a credit sale, unpaid wages, depreciation), while a dividend moves cash without touching net income; likewise an expense and its payable are two separate things (the expense is on the income statement, the payable is on the balance sheet). Retained earnings is likewise an equity figure, not a pile of cash. (source: https://openstax.org/books/principles-of-finance-2e/pages/5-3-the-relationship-between-the-balance-sheet-and-the-income-statement)
> "The two are often assumed to be the same thing."
> "The expense incurred caused the payable, but it is distinctly separate from the payable."
> "Accounts payable is a liability found on the balance sheet, normally a current liability."

P9: To trace one period: (1) income statement from revenues and expenses, giving net income; (2) retained earnings roll-forward: beginning + net income - dividends = ending; (3) balance sheet, where the ending retained earnings is the equity figure and assets equal liabilities plus equity (a check that the trace was right). (source: https://openstax.org/books/principles-financial-accounting/pages/4-5-prepare-financial-statements-using-the-adjusted-trial-balance)
> "The statement of retained earnings is prepared second to determine the ending retained earnings balance for the period."
> "The statement of retained earnings is prepared before the balance sheet because the ending retained earnings amount is a required element of the balance sheet."
> "This ending retained earnings balance is transferred to the balance sheet."

Scope notes (not dropped, left for the next lesson): the statement of cash flows and how it reconciles net income to cash; contributed capital and stock issuance in equity beyond a starting balance; closing entries; prepaid and unearned (deferral) adjustments; how to read a real 10-K. The lesson stays with a corporation's retained earnings (the objective's term); say once that a sole proprietor's statement of owner's equity plays the same role.

## Sections

1. **Opening and pre-question (250 words).** Points: none new (frames P1). The win in one sentence, why it matters for reading any company's numbers, and a recall-free pre-question: "which statement covers a stretch of time and which a single date?" with the answer on demand. Example: none. Practice check: that pre-question.

2. **The bridge: net income into retained earnings (450 words).** Points: P1, P2. Short answer first (five sentences or fewer), then detail. Example: a small software-as-a-service startup with a one-month income statement (revenue, expenses, net income) and the opening balance sheet; show net income added to retained earnings. Figure: two boxes, a period bar for the income statement and a dated snapshot for the balance sheet, with one arrow labelled "net income". Practice check: a `data-check` question on what a $12,000 net income does to retained earnings and equity.

3. **Dividends (350 words).** Points: P3. Example: the same startup pays a $4,000 dividend; show the roll-forward formula with each term explained. Practice check: `data-check` asking whether a dividend changes net income and what it changes (misconception: dividends are an expense).

4. **Why the balance sheet still balances (450 words).** Points: P4. Example: the startup's credit sale and cash expense entered as two-sided entries, with the equation checked after each (a CS analogy: an invariant that each atomic update preserves). Figure: the equation Assets = Liabilities + Equity as a scale with the two-sided entry moving both sides. Practice check: `data-check` on which side of the equation a given transaction touches.

5. **Accrual items: the cases where net income is not cash (700 words).** Points: P5, P6, P7, P8. Three short sub-blocks, each with its entry and effect table (assets, liabilities, equity, net income, cash): a $5,000 credit sale (accounts receivable), $1,500 of wages earned but unpaid (wages payable), $75 of depreciation (contra asset). End with the misconception callout: net income is not cash, and an expense is not its payable. Examples: those three entries, kept parallel to the OpenStax ones but with fresh numbers. Practice check: `data-check` per sub-block is too long; use two `data-check` questions, one on the accrued expense (which statement shows the expense and which the payable) and one on depreciation (what falls, and does cash move).

6. **Worked example and traced practice (550 words).** Points: P9, with P2 to P8 applied. Worked example, steps shown: five transactions for one month (a cash sale, a credit sale, accrued wages, depreciation, a dividend) go to the income statement, then net income, then retained earnings roll-forward, then the balance sheet and the equation check. Then a similar task with the steps faded (new numbers, one different mix of the same transaction types), solution on demand. Practice check: the faded task, ending with "does it balance?".

7. **Summary and go further (250 words).** Points: restates P1 to P9 in three to five lines; a prompt to explain in their own words how a credit sale in one month reaches the balance sheet; the primary source (4.5 page) and two to four of the others; an offer to ask questions in chat and `/quiz`. Practice check: the explain-in-your-own-words prompt. A community pointer is optional (no judgment-only skill here), and say what the next lesson covers (see scope notes).

Budget check: 250 + 450 + 350 + 450 + 700 + 550 + 250 = 3,000 words.
