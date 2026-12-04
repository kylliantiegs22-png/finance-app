import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('ASIC Moneysmart: Buying a home', 'https://moneysmart.gov.au/'), ('Housing Australia', 'https://www.housingaustralia.gov.au/')]
register_concepts({'rent-vs-buy': 'Renting versus buying costs', 'owner-costs': 'The running costs of owning', 'opportunity-cost': 'What a deposit could earn elsewhere'})
register_terms({'opportunity cost': 'What you give up by choosing one option over another, such as the interest your deposit could have earned.',
                'equity': 'The part of a property you own: its value minus what you still owe on it.',
                'capital growth': 'The rise in a property\'s value over time.'})

L = Lesson('8.1', 'Rent vs buy', 'Compare the true yearly cost of renting and owning, not just the repayment', sources=SRC)
L.hook(mcq('rent-vs-buy', 'Guess: Dani rents for $600 a week. A mortgage on a similar place is $600 a week too. Is owning the same cost?', ['No, owning has extra costs', ('Yes, identical', 'Rates, insurance and repairs come on top of repayments.'), ('Owning is always cheaper', 'Not automatically.')], 0, 'Repayments are only part of the cost of owning.'))
L.tryit(tf('opportunity-cost', 'True or false: a deposit has no cost because it is your own money.', False, 'It could have earned interest or returns elsewhere. That lost earning is the [[opportunity cost]].'))
L.core('Rent is simple', 'Renting costs the rent, plus contents insurance. The landlord pays rates, building insurance and big repairs. Your savings stay yours, free to earn interest or be invested. You can move without selling.',
       v_steps('Rent', 'Contents insurance', 'Savings keep earning', 'Easy to move'))
L.core('Owning has layers', 'Owning means mortgage interest, council rates, insurance and maintenance, often about 1% of the home\'s value a year. Your deposit also stops earning elsewhere ([[opportunity cost]]). Part of each repayment pays down the loan and builds [[equity]].',
       v_compare(('Costs that vanish', ['Interest, rates, insurance', 'Repairs', 'Deposit earnings lost']), ('Builds wealth', ['Loan paid down', '[[Capital growth]]'])))
L.core('Compare yearly, then add growth', 'Add up the yearly cost of owning that you never get back, then subtract any [[capital growth]]. Compare that with the rent. Growth is not guaranteed, so test a flat year too. There is no universal answer.',
       v_stat('Cost − growth', 'versus rent'))
L.example('Worked example: Dani\'s numbers', 'Rent is **$31,200** a year. Buying a **$700,000** home: interest **$32,000**, rates and insurance **$3,500**, upkeep **$7,000**, deposit earnings lost **$7,000**. Compare, assuming growth of 3%.',
          v_steps('Owning costs: 32,000 + 3,500 + 7,000 + 7,000 = **$49,500**', 'Growth: 3% × $700,000 = **$21,000**', 'Net cost **$28,500**, vs rent **$31,200**'))
L.guided(num('owner-costs', 'Upkeep of 1% a year on a $650,000 home. Dollars a year?', '650000 * 0.01', '1% of $650,000 = $6,500.', prefix='$', hint='Multiply by 0.01.'))
L.guided(num('opportunity-cost', 'A $100,000 deposit could earn 4% elsewhere. Yearly earnings given up?', '100000 * 0.04', '4% of $100,000 = $4,000.', prefix='$', hint='Deposit × rate.'))
L.guided(num('rent-vs-buy', 'Owning costs $45,000 a year and the home grows $15,000. Net yearly cost?', '45000 - 15000', '$45,000 − $15,000 = $30,000.', prefix='$', hint='Subtract the growth.'))
L.guided(tf('rent-vs-buy', 'True or false: capital growth is guaranteed, so owning always beats renting.', False, 'Property can stagnate or fall, so always test a flat year.', hint='Is growth promised?'))
L.independent(num('rent-vs-buy', 'Rent is $28,000. Owning costs $52,000 a year with no growth. Extra cost of owning in a flat year?', '52000 - 28000', '$52,000 − $28,000 = $24,000.', prefix='$', d=2))
L.independent(num('owner-costs', 'Interest $24,000, rates and insurance $3,000, upkeep $5,000. Total holding cost?', '24000 + 3000 + 5000', '$24,000 + $3,000 + $5,000 = $32,000.', prefix='$', d=2))
L.independent(sort('owner-costs', 'Cost you never get back, or wealth you build?', ['Never back', 'Builds wealth'], [('Mortgage interest', 0), ('Council rates', 0), ('Loan principal repaid', 1), ('Capital growth', 1)], 'Interest and rates are gone. Principal and growth build equity.', d=2))
L.apply('Run your own numbers', 'Pick a home you might buy and a similar rental. List yearly costs of both. Test a year with 0% growth.', 'Write which is cheaper in a flat year.')
L.recap('Owning costs more than repayments: rates, insurance and upkeep.', 'A deposit has an opportunity cost.', 'Always test a year with no growth.')
L.review(num('owner-costs', '1% upkeep on a $500,000 home. Yearly?', '500000 * 0.01', '1% of $500,000 = $5,000.', prefix='$', d=1))
L.review(tf('opportunity-cost', 'True or false: a deposit has an opportunity cost.', True, 'It could have been earning elsewhere.'))
L.review(blank('rent-vs-buy', 'The part of a home you own is your ___.', ['equity', 'rent'], 0, 'Value minus what you owe.'))
L.review(mcq('rent-vs-buy', 'Which is NOT a cost of owning?', ['Landlord\'s agent fees', ('Council rates', 'This is a cost of owning.'), ('Building insurance', 'This is a cost of owning.')], 0, 'Agent fees are the landlord\'s.'))
print(L.write())
