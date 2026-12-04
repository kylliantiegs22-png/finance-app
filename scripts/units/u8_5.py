import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Insurance', 'https://moneysmart.gov.au/'), ('Services Australia: Medicare', 'https://www.servicesaustralia.gov.au/')]
register_concepts({'insurance-basics': 'Premium, excess and cover', 'insurance-need': 'Which cover you actually need', 'excess-tradeoff': 'Excess versus premium'})
register_terms({'premium': 'What you pay to keep an insurance policy, monthly or yearly.',
                'excess': 'The amount you pay towards a claim before the insurer pays the rest.',
                'income protection': 'Insurance that pays part of your income if illness or injury stops you working.',
                'underinsured': 'Not covered for enough, such as a car or home insured for less than it would cost to replace.'})

L = Lesson('8.5', 'Insurance', 'Decide which covers matter for your situation and compare premium and excess', sources=SRC)
L.hook(mcq('insurance-basics', 'Guess: insurance is best for…', ['Losses that would wreck your finances', ('Every small repair', 'Pay small stuff from savings.'), ('Making a profit', 'On average it costs more than it pays.')], 0, 'Insure the big, unaffordable risks. Self-fund the small ones.'))
L.tryit(tf('excess-tradeoff', 'True or false: a higher [[excess]] usually lowers your [[premium]].', True, 'You take more of the first loss, so the insurer charges less.'))
L.core('The big idea', 'You pay a [[premium]] so the insurer pays a large loss you could not afford. On average insurers pay out less than they collect, so insure risks that would hurt badly and cover small ones from savings.',
       v_steps('Premium paid regularly', 'Rare big loss', 'Insurer pays the claim'))
L.core('The common covers', '**Health**: hospital and extras. **[[Income protection]]**: replaces income if you cannot work. **Life**: pays dependants if you die. **Home and contents**, **car**: property. Which you need depends on dependants, debts and savings.',
       v_compare(('Protects you', ['Health', 'Income protection', 'Life']), ('Protects things', ['Home and contents', 'Car'])))
L.core('Excess and underinsurance', 'A higher [[excess]] lowers the premium, but you must be able to pay it on the day. Insuring for too little ([[underinsured]]) can leave a gap after a claim. Compare the cover, not just the price.',
       v_stat('Cheapest ≠ best', 'check what is covered'))
L.example('Worked example: Mei\'s car cover', 'Mei\'s premium is **$900** a year with a **$600** excess. A higher excess of **$1,200** cuts the premium to **$780**. She has $2,000 saved. Is the higher excess worth it?',
          v_steps('Saving: $900 − $780 = **$120** a year', 'Extra cost if she claims: $1,200 − $600 = **$600**', 'Break-even: $600 ÷ $120 = **5 years** with no claim'))
L.guided(num('excess-tradeoff', 'Premium falls from $1,000 to $850 with a higher excess. Yearly saving?', '1000 - 850', '$1,000 − $850 = $150.', prefix='$', hint='Subtract.'))
L.guided(num('excess-tradeoff', 'Excess rises by $500 for a $100 yearly saving. Years of no claims to break even?', '500 / 100', '$500 ÷ $100 = 5 years.', hint='Extra excess ÷ yearly saving.'))
L.guided(mcq('insurance-need', 'Who most needs income protection?', ['Someone whose bills depend on their pay', ('Someone with a paid-off house and no costs', 'Less need.')], 0, 'It replaces lost pay.', hint='Who loses if pay stops?'))
L.guided(tf('insurance-basics', 'True or false: the cheapest policy always gives the best value.', False, 'It may cover less. Compare what is included.', hint='Cheap can mean thin.'))
L.independent(num('excess-tradeoff', 'Premium $1,200 vs $1,020 with a higher excess. Yearly saving?', '1200 - 1020', '$1,200 − $1,020 = $180 a year.', prefix='$', d=1))
L.independent(num('insurance-need', 'You owe $400,000 and earn $80,000. Debt in years of income?', '400000 / 80000', '$400,000 ÷ $80,000 = 5 years.', d=2))
L.independent(sort('insurance-need', 'Insure it or self-fund it?', ['Insure', 'Self-fund'], [('Loss of your house in a fire', 0), ('Losing your income for months', 0), ('A $60 phone case', 1), ('A small repair', 1)], 'Insure big losses. Self-fund small ones.', d=2))
L.apply('Cover check', 'List what you would struggle to replace or live without. Match each to a cover and check you have it.', 'Write one gap.')
L.recap('Insure losses you could not afford.', 'Higher excess, lower premium, if you can pay it.', 'Compare cover, not just price.')
L.review(num('excess-tradeoff', 'Premium $800 to $650 with higher excess. Saving?', '800 - 650', '$800 − $650 = $150 a year.', prefix='$', d=1))
L.review(tf('insurance-basics', 'True or false: insure small, affordable repairs.', False, 'Self-fund small ones.'))
L.review(blank('insurance-basics', 'You pay a ___ for cover.', ['premium', 'dividend'], 0, 'Regular payment.'))
L.review(mcq('insurance-need', 'Income protection covers…', ['Lost income from illness or injury', ('House repairs', 'That is home cover.'), ('Share losses', 'Not covered.')], 0, 'Replaces part of income.'))
print(L.write())
