import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('AASB 15 and AASB 116 (overview)', 'https://www.aasb.gov.au/'), ('CPA Australia: Accounting basics', 'https://www.cpaaustralia.com.au/')]
register_concepts({'accrual': 'Accrual accounting', 'depreciation': 'Depreciation', 'profit-cash-gap': 'Why profit and cash differ'})
register_terms({'accrual accounting': 'Recording income when it is earned and costs when they are incurred, not when cash moves.',
                'depreciation': 'Spreading the cost of a long-lived asset over the years it is used. It reduces profit but no cash leaves in that year.',
                'receivable': 'Money a customer owes you for something already delivered.'})

L = Lesson('10.6', 'Accrual vs cash', 'Explain why profit and cash differ, including depreciation', sources=SRC)
L.hook(mcq('accrual', 'Guess: a firm delivers $10,000 of work in June. The client pays in August. Under [[accrual accounting]] when is the revenue recorded?', ['June, when earned', ('August, when paid', 'That would be cash accounting.')], 0, 'Accrual counts revenue when it is earned.'))
L.tryit(tf('depreciation', 'True or false: [[depreciation]] reduces profit but no cash leaves that year.', True, 'The cash went out when the asset was bought.'))
L.core('Accrual versus cash', 'Cash accounting records money when it moves. [[Accrual accounting]] records revenue when earned and costs when incurred, matching them to the period. Most companies use accrual because it shows the real performance of a period.',
       v_compare(('Cash basis', ['When money moves']), ('Accrual basis', ['When earned or incurred'])))
L.core('Depreciation', 'A $50,000 truck lasting five years is not a $50,000 cost in year one. [[Depreciation]] spreads it: $10,000 a year of expense. Profit falls by $10,000 a year, but cash left only when the truck was bought.',
       v_steps('Buy truck: cash −$50,000', 'Each year: expense $10,000', 'Profit lower, cash unchanged'))
L.core('Why they differ', 'Profit can exceed cash if customers have not paid yet (a [[receivable]]). Cash can exceed profit when depreciation is added back. A profitable firm can run out of cash if receivables pile up. Always read both statements.',
       v_stat('Profit ≠ cash', 'timing and non-cash items'))
L.example('Worked example: Omar\'s year', 'Omar invoices **$100,000**, but customers have paid **$70,000**. Expenses are **$60,000** cash plus **$10,000** depreciation. What are his profit and operating cash?',
          v_steps('Profit: 100 − 60 − 10 = **$30,000**', 'Cash: 70 − 60 = **+$10,000**', 'Gap: **$30,000** still owed by customers, depreciation not paid'))
L.guided(num('depreciation', 'A $60,000 machine lasts 6 years. Yearly depreciation (straight line)?', '60000 / 6', '$60,000 ÷ 6 = $10,000.', prefix='$', hint='Cost ÷ years.'))
L.guided(num('profit-cash-gap', 'Revenue $120,000 earned, only $90,000 received. Receivables increase by?', '120000 - 90000', '$120,000 − $90,000 = $30,000.', prefix='$', hint='Earned minus received.'))
L.guided(num('profit-cash-gap', 'Profit $40,000, depreciation $15,000, receivables up $20,000. Approximate operating cash?', '40000 + 15000 - 20000', '$40,000 + $15,000 − $20,000 = $35,000.', prefix='$', hint='Add back non-cash, subtract unpaid.'))
L.guided(tf('accrual', 'True or false: a profitable company can still run short of cash.', True, 'If customers pay late, cash is tight.', hint='Think timing.'))
L.independent(num('depreciation', 'A $90,000 vehicle lasts 5 years. Yearly depreciation?', '90000 / 5', '$90,000 ÷ 5 = $18,000.', prefix='$', d=2))
L.independent(num('profit-cash-gap', 'Profit $55,000, depreciation $12,000, receivables up $18,000. Approximate operating cash?', '55000 + 12000 - 18000', '$55,000 + $12,000 − $18,000 = $49,000.', prefix='$', d=3))
L.independent(sort('accrual', 'Cash method or accrual method?', ['Cash', 'Accrual'], [('Record sale when payment arrives', 0), ('Record cost when money leaves', 0), ('Record sale when delivered', 1), ('Spread asset cost over years', 1)], 'Accrual matches to when earned.', d=2))
L.apply('Spot the gap', 'In a real annual report, compare net profit with operating cash flow.', 'Write the gap and one reason.')
L.recap('Accrual records when earned or incurred.', 'Depreciation spreads an asset\'s cost.', 'Profit and cash can differ.')
L.review(num('depreciation', '$40,000 asset, 4 years. Yearly depreciation?', '40000 / 4', '$40,000 ÷ 4 = $10,000.', prefix='$', d=1))
L.review(tf('depreciation', 'True or false: depreciation is a cash outflow each year.', False, 'The cash left when the asset was bought.'))
L.review(blank('accrual', 'Money a customer owes you is a ___.', ['receivable', 'liability'], 0, 'A receivable.'))
L.review(mcq('accrual', 'Accrual accounting records revenue when…', ['It is earned', ('Cash arrives', 'That is cash accounting.'), ('Tax is due', 'No.')], 0, 'When earned.'))
print(L.write())
