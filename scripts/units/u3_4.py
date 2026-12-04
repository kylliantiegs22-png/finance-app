import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
register_concepts({'loan-total-cost': 'Total cost of a loan', 'loan-term': 'Loan term trade-off', 'loan-fees-compare': 'Comparing loans with fees'})
register_terms({'secured loan': 'A loan backed by an asset, like a car. If you stop paying, the lender can take it. It usually costs less than an unsecured loan.'})

L = Lesson('3.4', 'Personal and car loans', 'Compare loans by comparison rate, fees and total cost',
           sources=[('ASIC Moneysmart: Personal loans', 'https://moneysmart.gov.au/'), ('ASIC Moneysmart: Car loans', 'https://moneysmart.gov.au/')])
L.hook(slider('loan-total-cost', 'Guess: a **$20,000** car loan at 8% over 5 years costs **$405.53** a month. What do you pay back in total?', 20000, 30000, 500, '405.53 * 60', 600,
              'About $24,332. You repay $20,000 plus roughly $4,332 of interest, so the monthly payment hides the real price.', prefix='$'))
L.tryit(tf('loan-term', 'True or false: a longer loan term lowers the monthly repayment but usually raises the total interest.', True,
           'Spreading the debt out makes each payment smaller, but interest runs for more months, so the total goes up.'))
L.core('Judge a loan by its total cost', 'A low monthly payment can hide a costly loan. **Total cost = repayments × months + fees.** Subtract what you borrowed to see what the loan really costs. Comparing the monthly payment alone is how people end up paying far more.',
       v_steps('$405.53 × 60 = $24,332', 'Minus $20,000 borrowed', '= **$4,332** cost of borrowing'))
L.core('The term trade-off', 'A shorter term has a bigger payment but costs less overall. A longer term feels easier but costs more. On $20,000 at 8%, three years costs $22,562 in total and five years $24,332. That is **$1,769** extra for smaller payments.',
       v_compare(('3 years', ['$626.73 a month', '$22,562 total']), ('5 years', ['$405.53 a month', '$24,332 total'])))
L.core('Fees and the comparison rate', 'Loans may add an upfront fee, monthly fees and early-repayment charges. A [[comparison rate]] folds most of them in, so a lower headline rate can lose to a slightly higher rate with no fees. A [[secured loan]] backed by the car usually costs less than an unsecured one.',
       v_stat('Rate + fees = true cost', 'check the comparison rate and total repayments'))
L.example('Worked example: Dev\'s car loan', 'Dev, 22, borrows **$20,000** over 5 years. Loan A: 7.5% with a **$395** fee. Loan B: 7.9%, no fee. These are example rates.',
          v_steps('A: $400.76 × 60 + $395 = **$24,441**', 'B: $404.57 × 60 = **$24,274**', 'B is **$167** cheaper despite the higher rate'))
L.guided(num('loan-total-cost', 'A loan costs $405.53 a month for 60 months. What is the total repaid?', '405.53 * 60', '$405.53 × 60 ≈ $24,332.', prefix='$', tol=1, hint='Payment × number of months.'))
L.guided(num('loan-total-cost', 'How much of that is interest, if you borrowed $20,000?', '405.53 * 60 - 20000', '$24,332 − $20,000 ≈ $4,332 of interest.', prefix='$', tol=1, d=2, hint='Total repaid minus the amount borrowed.'))
L.guided(mcq('loan-fees-compare', 'Which loan did Dev find cheaper overall, and why?', ['Loan B, because the fee outweighs the lower rate on A', ('Loan A, because it has the lower rate', 'The $395 fee outweighs the small rate gain.'), ('They cost the same', 'The totals differ by about $167.')], 0,
             'Add fees to repayments before comparing. A lower rate does not always win.', d=2, hint='Compare the totals, not the rates.'))
L.guided(match('loan-term', 'Match each term to what it means.', [('Secured loan', 'Backed by an asset'), ('Comparison rate', 'Rate including most fees'), ('Term', 'Months you take to repay')], 'Secured loans use an asset as backing, the comparison rate folds in fees, and the term is how long you repay over.', hint='Think asset, fees, time.'))
L.independent(num('loan-total-cost', '$15,000 over 4 years at 9% costs $373.28 a month. How many dollars of interest in total?', '373.28 * 48 - 15000', '$373.28 × 48 = $17,917, minus $15,000 ≈ $2,917 interest.', prefix='$', tol=1, d=3))
L.independent(num('loan-fees-compare', 'Dev\'s Loan A costs $400.76 a month for 60 months plus a $395 fee. Total cost?', '400.76 * 60 + 395', '$400.76 × 60 = $24,046, plus $395 = about $24,441.', prefix='$', tol=1, d=2))
L.independent(num('loan-term', 'Extra cost of a 5-year loan over a 3-year loan? Use $405.53 × 60 and $626.73 × 36.', '405.53 * 60 - 626.73 * 36', '$24,332 − $22,562 ≈ $1,770 more for the longer term.', prefix='$', tol=2, d=3))
L.apply('Run the numbers', 'Next time you see a loan ad, multiply the monthly repayment by the number of months, then add any fees. Subtract the amount borrowed.', 'Write down the **total cost of borrowing**.')
L.recap('Total cost = repayments × months + fees.', 'Longer terms cut the payment but raise total interest.', 'Compare comparison rates and total cost, not the headline rate.')
L.review(num('loan-total-cost', 'A loan costs $300 a month for 24 months plus a $100 fee. Total repaid?', '300 * 24 + 100', '$300 × 24 = $7,200, plus $100 = $7,300.', prefix='$', d=1))
L.review(tf('loan-term', 'True or false: a shorter loan term usually costs less in total interest.', True, 'Fewer months of interest means lower total cost, with bigger payments.'))
L.review(mcq('loan-fees-compare', 'Why can a lower headline rate still lose?', ['Fees can outweigh it', ('Rates are always accurate', 'The rate leaves out fees.'), ('Lenders reverse it', 'That is not how it works.')], 0, 'Add fees before comparing.'))
L.review(blank('loan-total-cost', 'Borrowing cost = total repaid minus the amount ___.', ['borrowed', 'earned'], 0, 'What you repay beyond what you borrowed is the cost.'))
print(L.write())
