import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Managed fund fee calculator', 'https://moneysmart.gov.au/'), ('MIT OpenCourseWare 15.401 Finance Theory I', 'https://ocw.mit.edu/courses/15-401-finance-theory-i-fall-2008/')]
register_concepts({'fee-compounding': 'How fees compound', 'fee-types': 'Kinds of investment fees', 'fee-percent': 'Fee as a percentage'})
register_terms({'management fee': 'A yearly percentage of your balance charged by a fund for running it. It comes out of returns, so you rarely see a bill.',
                'expense ratio': 'The total yearly running cost of a fund as a percentage of its assets.'})

L = Lesson('6.6', 'Fees matter', 'Calculate how a 1% fee difference compounds over 30 years', sources=SRC)
L.hook(slider('fee-compounding', 'Guess: $10,000 grows at 7% a year for 30 years. A fund charging **1% a year** leaves it growing at 6%. About how many dollars does that 1% cost you over the 30 years?', 0, 30000, 1000, '10000 * 1.07^30 - 10000 * 1.06^30', 3000,
              'About $18,700. The 1% fee takes nearly a quarter of the final balance, because the fee compounds too.', prefix='$'))
L.tryit(tf('fee-types', 'True or false: you always see investment fees as a separate bill.', False,
           'Most are taken straight out of the fund, so the unit price and returns are already lower. You rarely get an invoice.'))
L.core('Small percentages, big dollars', 'A yearly fee is a percentage of your **whole balance**, every year, not just your returns. Over decades the lost growth also stops compounding. A 1% difference can cost a fifth or more of your final balance, so it deserves a close look.',
       v_stat('1% less a year', '≈ 25% less after 30 years: $76,123 vs $57,435'))
L.core('What to look for', 'Look for the total yearly cost, the [[expense ratio]] or [[management fee]], plus any entry, exit or performance fees and brokerage. Lower is not automatically better, but you need clear reasons for any extra cost. Compare like with like.',
       v_steps('Total yearly cost (% of balance)', 'Entry, exit, performance fees', 'Brokerage and other charges'))
L.core('Regular saving feels it too', 'Fees also bite when you add money monthly. $300 a month for 30 years at 7% grows to about $366,000, but at 6% only about $301,000. The same deposits, a $65,000 gap, just from a 1% yearly fee difference.',
       v_compare(('7% (low fee)', ['≈ $366,000']), ('6% (1% higher fee)', ['≈ $301,000'])))
L.example('Worked example: Mei\'s lump sum', 'Mei, a young professional, invests **$10,000** for 30 years. Fund A grows 7% after fees. Fund B grows 6% after fees. These are examples, not forecasts.',
          v_steps('A: $10,000 × 1.07^30 = **$76,123**', 'B: $10,000 × 1.06^30 = **$57,435**', 'Gap: **$18,688**'))
L.guided(num('fee-compounding', 'What is $10,000 worth after 30 years at 7% a year, to the nearest dollar?', '10000 * 1.07^30', '$10,000 × 1.07^30 ≈ $76,123.', prefix='$', tol=1, d=2, hint='Multiply by 1.07 thirty times.'))
L.guided(num('fee-compounding', 'And at 6% a year?', '10000 * 1.06^30', '$10,000 × 1.06^30 ≈ $57,435.', prefix='$', tol=1, d=2, hint='Same calculation at 1.06.'))
L.guided(num('fee-percent', 'A fund charges 0.85% on a $40,000 balance. Yearly fee in dollars?', '40000 * 0.0085', '$40,000 × 0.85% = $340.', prefix='$', hint='0.85% of $40,000.'))
L.guided(mcq('fee-types', 'Where do most fund fees come from?', ['Out of the fund, reducing your returns', ('A separate bill each month', 'They are usually taken from the fund.'), ('Only when you sell', 'Many are ongoing.')], 0, 'Fees are typically deducted inside the fund.', hint='Look at how returns are quoted.'))
L.independent(num('fee-compounding', 'Difference in final value between 7% and 6% on $10,000 over 30 years?', '10000 * 1.07^30 - 10000 * 1.06^30', '$76,123 − $57,435 ≈ $18,688.', prefix='$', tol=2, d=3))
L.independent(num('fee-compounding', 'That gap as a percentage of the $76,123 low-fee balance, to the nearest whole number?', '(10000 * 1.07^30 - 10000 * 1.06^30) / (10000 * 1.07^30) * 100', '$18,688 ÷ $76,123 ≈ 25%.', suffix='%', tol=1, d=3))
L.independent(num('fee-percent', 'A 0.2% fee vs a 1.2% fee on a $100,000 balance. How many dollars more per year?', '100000 * 0.012 - 100000 * 0.002', '$1,200 − $200 = $1,000 a year.', prefix='$', d=2))
L.apply('Find your fees', 'Find the total yearly cost of one fund you hold, in its product disclosure statement or online. Put it as a percentage and a dollar figure.', 'Note your **dollar fee** for a year.')
L.recap('Fees are a percentage of your whole balance, every year.', 'A 1% gap can cost about a quarter of the final balance over 30 years.', 'Compare total cost, not headline returns.')
L.review(num('fee-percent', '0.5% fee on $60,000?', '60000 * 0.005', '$60,000 × 0.5% = $300.', prefix='$', d=1))
L.review(tf('fee-compounding', 'True or false: lost fees also lose their own future growth.', True, 'Money paid in fees cannot compound for you.'))
L.review(blank('fee-types', 'The total yearly cost of a fund as a percentage is its ___ ratio.', ['expense', 'happiness'], 0, 'The expense ratio summarises running costs.'))
L.review(mcq('fee-compounding', 'Over decades, a small fee difference becomes…', ['A large dollar difference', ('Irrelevant', 'It compounds.'), ('Tax-free', 'Unrelated.')], 0, 'Compounding magnifies it.'))
print(L.write())
