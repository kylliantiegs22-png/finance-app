import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Equity valuation', 'https://www.cfainstitute.org/'), ('MIT OpenCourseWare: Finance theory', 'https://ocw.mit.edu/')]
register_concepts({'price-vs-value': 'Price versus value', 'valuation-approaches': 'Three valuation approaches', 'margin-of-safety': 'Margin of safety'})
register_terms({'intrinsic value': 'Your estimate of what a business is really worth, based on its cash flows, assets or comparable companies, as opposed to its market price.',
                'margin of safety': 'Buying well below your estimate of value so errors in your estimate do not hurt you.',
                'relative valuation': 'Valuing a company by comparing it with similar companies using multiples such as P/E.'})

L = Lesson('12.1', 'What valuation means', 'Tell price from value and name the three main approaches', sources=SRC)
L.hook(mcq('price-vs-value', 'Guess: you buy a share at $10 that you think is worth $14. What is the $4 gap called?', ['Your estimated upside, or margin of safety', ('Guaranteed profit', 'Your estimate can be wrong.')], 0, 'The gap between price and your value estimate.'))
L.tryit(tf('price-vs-value', 'True or false: price and [[intrinsic value]] are always equal.', False, 'Price is what the market pays. Value is your estimate.'))
L.core('Price is not value', 'Price is what buyers and sellers agree today. [[Intrinsic value]] is your estimate of what the business is worth from its cash flows and assets. They can differ, and your estimate may be wrong. Valuation is reasoned estimation, not prediction.',
       v_compare(('Price', ['Market says now']), ('Value', ['Your estimate', 'Can be wrong'])))
L.core('Three approaches', '**Relative**: compare multiples like P/E with similar companies. **Income / cash flow**: discount future dividends or free cash flow. **Asset**: add up what the business owns minus what it owes. Good analysts use more than one.',
       v_steps('Relative: multiples', 'Cash flow: discount the future', 'Asset: what it owns minus owes'))
L.core('Margin of safety', 'Your estimate has errors. A [[margin of safety]] means buying well below value, so a wrong estimate does not sink you. The bigger the uncertainty, the larger the margin you want. It is humility, built into a price.',
       v_stat('Value − price', '= your cushion'))
L.example('Worked example: Isla\'s estimate', 'Isla values a company at **$14** a share. It trades at **$10**. She wants a **20%** margin of safety. Does it qualify?',
          v_steps('Gap: $14 − $10 = **$4**', 'Margin: 4 ÷ 14 ≈ **29%**', '29% > 20%: **yes**, if her estimate is sound'))
L.guided(num('margin-of-safety', 'Value estimate $50, price $40. Margin of safety (percent of value)?', '(50 - 40) / 50 * 100', '$10 ÷ $50 = 20%.', suffix='%', hint='Gap ÷ value.'))
L.guided(num('margin-of-safety', 'Value estimate $30, price $27. Margin (percent of value)?', '(30 - 27) / 30 * 100', '$3 ÷ $30 = 10%.', suffix='%', hint='Same method.'))
L.guided(num('price-vs-value', 'A share is priced at $25 and you estimate $20. Overvalued by how many dollars?', '25 - 20', '$25 − $20 = $5.', prefix='$', hint='Price minus value.'))
L.guided(mcq('valuation-approaches', 'Which approach compares a company with similar ones?', ['Relative valuation', ('Asset valuation', 'That adds up what it owns.')], 0, 'Multiples compare companies.', hint='Think P/E.'))
L.independent(num('margin-of-safety', 'Value $80, price $60. Margin (percent of value)?', '(80 - 60) / 80 * 100', '$20 ÷ $80 = 25%.', suffix='%', d=2))
L.independent(num('margin-of-safety', 'Value $45, price $50. Premium to value (percent of value)?', '(50 - 45) / 45 * 100', '$5 ÷ $45 ≈ 11.1%.', suffix='%', tol=0.1, d=2))
L.independent(match('valuation-approaches', 'Match each approach to its method.', [('Relative', 'Compare multiples'), ('Cash flow', 'Discount future cash'), ('Asset', 'Add up what it owns, less debts'), ('Margin of safety', 'Buy below value')], 'Each approach has a different basis.', d=1))
L.apply('Write a view', 'Pick a company you know. Write a value estimate in a range, and a price you would pay.', 'Write the range and the price.')
L.recap('Price is not value.', 'Three approaches: relative, cash flow, asset.', 'Build in a margin of safety.')
L.review(num('margin-of-safety', 'Value $100, price $85. Margin?', '(100 - 85) / 100 * 100', '$15 ÷ $100 = 15%.', suffix='%', d=1))
L.review(tf('price-vs-value', 'True or false: a low price always means good value.', False, 'It may reflect problems.'))
L.review(blank('valuation-approaches', 'Comparing P/E across companies is ___ valuation.', ['relative', 'asset'], 0, 'Relative valuation.'))
L.review(mcq('margin-of-safety', 'A margin of safety protects against…', ['Errors in your estimate', ('Dividends', 'No.'), ('Tax', 'No.')], 0, 'It is a cushion.'))
print(L.write())
