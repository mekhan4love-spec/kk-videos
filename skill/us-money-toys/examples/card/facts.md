# us02 Still Paying for Christmas in 2034 (credit card minimum payment) - facts, checked 1 Jan 2027

| claim on screen | source |
|---|---|
| Average APR on credit card accounts assessed interest: 22.36% (Q3 2026) | Federal Reserve G.19 Consumer Credit, released 12/07/2026: https://www.federalreserve.gov/Releases/g19/Current/ |
| $1,240 = average amount borrowed for the holidays (26% of shoppers took on holiday debt; 13% of them pay only minimums) | LendingTree holiday debt survey, conducted 12/9-12/13/2026, published 12/17/2026: https://www.lendingtree.com/debt-consolidation/holiday-debt-survey/ |
| Minimum payment is usually the greater of 1%-3% of the balance plus interest and fees, or a fixed $25-$35 | CBS News MoneyWatch, "How are credit card minimum payments calculated?" (12/13/2024): https://www.cbsnews.com/news/how-are-credit-card-minimum-payments-calculated |
| Statements must carry a "Minimum Payment Warning", a payoff time and total cost if you pay only the minimum, and the monthly payment / total cost / savings for paying it off in 36 months | 12 CFR 1026.7(b)(12) (Regulation Z, CARD Act): https://www.consumerfinance.gov/rules-policy/regulations/1026/7/ |

## Sums (card/sums.py, monthly interest = APR/12, no new charges, minimum = 1% of balance + interest, $25 floor)
- $1,240 at 22.36%: first minimum $35.51 = $23.11 interest + $12.40 principal.
- Minimum shrinks to the $25 floor by about month 36; 92 payments (7 yrs 8 mos), total $2,475, interest $1,235. Payments from Feb 2027 end Sep 2034.
- 36-month payment $47.59 (about $48): interest $473, total $1,713. Saving vs minimum only: $762.
- The statement on screen rounds 92 months to "8 years" (Reg Z: whole years when over 2 years). It is labelled EXAMPLE; a real card's numbers depend on its own formula and APR.
