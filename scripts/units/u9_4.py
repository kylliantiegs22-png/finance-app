import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('RBA: Cash rate and monetary policy', 'https://www.rba.gov.au/monetary-policy/'), ('RBA Table A2: Changes in monetary policy', 'https://www.rba.gov.au/statistics/cash-rate/')]
register_concepts({'cash-rate': 'The cash rate', 'rate-pass-through': 'How rate moves reach your loan', 'inflation-target': 'The inflation target'})
register_terms({'cash rate': 'The interest rate on overnight loans between banks, set as a target by the RBA. It is the starting point for most other rates.',
                'monetary policy': 'The RBA\'s use of interest rates to keep inflation on target and support jobs.'})

L = Lesson('9.4', 'The RBA and interest rates', 'Explain the cash rate, the inflation target and how a rate move reaches your loan', sources=SRC)
L.hook(mcq('cash-rate', 'Guess: who sets the [[cash rate]] target in Australia?', ['The RBA board', ('Your bank', 'Banks set their own loan rates.'), ('The Treasurer', 'The RBA is independent for this.')], 0, 'The Reserve Bank Board sets the cash rate target.'))
L.tryit(tf('inflation-target', 'True or false: the RBA raises rates when inflation is too high.', True, 'Higher rates slow spending and cool prices.'))
L.core('The cash rate', 'The RBA board sets a target for the [[cash rate]], the rate on overnight loans between banks. At the time of writing it is {{rbaCashRate}} after a rise on 4 November 2026 (RBA table A2). Check the RBA site for the latest.',
       v_stat('Cash rate target', 'the base price of money'))
L.core('Why they move it', '[[Monetary policy]] aims to keep inflation at {{rbaInflationTarget}} while supporting jobs. If inflation runs hot, the RBA raises the rate to cool spending. If the economy is weak, it lowers it. Higher rates mean borrowers pay more and savers earn more.',
       v_compare(('Rates up', ['Dearer loans', 'Cooler spending']), ('Rates down', ['Cheaper loans', 'More spending'])))
L.core('Reaching your loan', 'Banks usually pass a variable-rate change on within weeks, but they set their own rates. A rise of 0.25 percentage points on a $500,000 variable loan adds about $1,250 a year in interest, or about $104 a month.',
       v_steps('RBA moves cash rate', 'Banks adjust variable rates', 'Your repayment changes'))
L.example('Worked example: Kim\'s repayments', 'Kim owes **$600,000** on a variable loan. The cash rate rises **0.25** points and her bank passes it on. How much extra interest in a year, and a month?',
          v_steps('Extra: $600,000 × 0.25% = **$1,500** a year', 'Per month: $1,500 ÷ 12 = **$125**', 'Before any change in loan balance'))
L.guided(num('rate-pass-through', 'A $400,000 loan, rate up 0.5 points. Extra interest in a year?', '400000 * 0.005', '0.5% of $400,000 = $2,000.', prefix='$', hint='Balance × rise.'))
L.guided(num('rate-pass-through', 'That is how much extra per month?', '2000 / 12', '$2,000 ÷ 12 ≈ $167.', prefix='$', tol=1, hint='Divide the yearly figure by 12.'))
L.guided(mcq('cash-rate', 'Inflation is well above target. What would the RBA tend to do?', ['Raise the cash rate', ('Cut the cash rate', 'That would add spending and inflation.')], 0, 'Raise rates to cool demand.', hint='Cool or heat?'))
L.guided(tf('cash-rate', 'True or false: banks must pass on every RBA move exactly.', False, 'Banks set their own rates, though they usually follow.', hint='They are separate firms.'))
L.independent(num('rate-pass-through', '$750,000 loan, rate rises 0.25 points. Extra interest a year?', '750000 * 0.0025', '0.25% of $750,000 = $1,875.', prefix='$', d=2))
L.independent(num('rate-pass-through', 'Rate falls 0.5 points on a $300,000 loan. Yearly saving?', '300000 * 0.005', '0.5% of $300,000 = $1,500.', prefix='$', d=2))
L.independent(sort('cash-rate', 'Rates rising or falling?', ['Raise rates', 'Cut rates'], [('Inflation well above target', 0), ('Economy overheating', 0), ('Unemployment rising sharply', 1), ('Inflation below target', 1)], 'Cool an overheating economy, support a weak one.', d=2))
L.apply('Check the cash rate', 'Open the RBA\'s cash rate page. Note the current rate and the last change.', 'Work out the dollar effect on a **$500,000** loan.')
L.recap('The RBA sets the cash rate target.', 'Higher rates cool inflation; lower rates support growth.', 'Banks usually pass changes to variable loans.')
L.review(num('rate-pass-through', '$200,000 loan, rate up 1 point. Extra interest a year?', '200000 * 0.01', '1% of $200,000 = $2,000.', prefix='$', d=1))
L.review(tf('inflation-target', 'True or false: the RBA targets inflation of 2–3% on average over time.', True, 'That is the stated target.'))
L.review(blank('cash-rate', 'The RBA sets a target for the ___ rate.', ['cash', 'tax'], 0, 'The cash rate.'))
L.review(mcq('rate-pass-through', 'Higher rates mean borrowers…', ['Pay more interest', ('Pay less interest', 'The reverse.'), ('Pay no change', 'Variable loans move.')], 0, 'Variable borrowers pay more.'))
print(L.write())
