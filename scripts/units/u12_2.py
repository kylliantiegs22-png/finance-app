import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
SRC = [('CFA Institute: Equity valuation', 'https://www.cfainstitute.org/'), ('ASX: Company announcements', 'https://www.asx.com.au/')]
register_concepts({'pe': 'Price-to-earnings ratio', 'ev-ebitda': 'EV/EBITDA', 'pb': 'Price-to-book ratio', 'multiples-limits': 'Limits of multiples'})
register_terms({'p/e': 'Price-to-earnings ratio: share price divided by earnings per share. It shows how many dollars investors pay for each dollar of yearly profit.',
                'enterprise value': 'Market value of equity plus debt minus cash: what it would cost to buy the whole business, debts included.',
                'ev/ebitda': 'Enterprise value divided by EBITDA. It lets you compare firms with different debt levels.',
                'p/b': 'Price-to-book ratio: share price divided by book value (equity) per share.'})

L = Lesson('12.2', 'Multiples', 'Use P/E, EV/EBITDA and P/B to compare companies', sources=SRC)
L.hook(slider('pe', 'Guess: a share costs **$30** and earns **$2** a year per share. What is the [[P/E]]?', 0, 40, 1, '30 / 2', 1, '15: $30 ÷ $2.', suffix='×'))
L.tryit(tf('pe', 'True or false: a higher [[P/E]] means investors pay more per dollar of profit.', True, 'It reflects expectations of growth, or sometimes overpricing.'))
L.core('P/E', '[[P/E]] = share price ÷ earnings per share. A P/E of 15 means you pay $15 for each $1 of yearly profit. Compare it with similar companies and the company\'s own history. High P/E often reflects high growth expectations.',
       v_stat('Price ÷ EPS', 'dollars paid per dollar of profit'))
L.core('EV/EBITDA and P/B', '[[Enterprise value]] = market cap + debt − cash. [[EV/EBITDA]] compares the whole business to its operating earnings, which handles different debt levels. [[P/B]] = price ÷ book value per share, often used for banks and asset-heavy firms.',
       v_compare(('EV/EBITDA', ['Whole business', 'Ignores capital structure']), ('P/B', ['Price vs book value', 'Banks, asset-heavy'])))
L.core('Use with care', 'Multiples are quick but blunt. Compare similar companies in the same industry. A low multiple can be a bargain or a warning. Check growth, debt and risk. Use multiples to ask questions, not to end them.',
       v_steps('Pick true peers', 'Compare the multiple', 'Ask why it differs'))
L.example('Worked example: Banks compared', 'Bank A: price **$30**, EPS **$2.50**. Bank B: price **$40**, EPS **$2.00**. Which looks cheaper on P/E?',
          v_steps('A: 30 ÷ 2.5 = **12**', 'B: 40 ÷ 2.0 = **20**', 'A is cheaper on P/E. Ask why B is rated higher'))
L.guided(num('pe', 'Price $45, EPS $3. P/E?', '45 / 3', '$45 ÷ $3 = 15.', hint='Price ÷ EPS.'))
L.guided(num('ev-ebitda', 'Market cap $800m, debt $300m, cash $100m. Enterprise value (millions)?', '800 + 300 - 100', '$800m + $300m − $100m = $1,000m.', prefix='$', suffix='m', hint='Add debt, subtract cash.'))
L.guided(num('ev-ebitda', 'Enterprise value $1,000m, EBITDA $125m. EV/EBITDA?', '1000 / 125', '$1,000m ÷ $125m = 8.', hint='EV ÷ EBITDA.'))
L.guided(num('pb', 'Price $18, book value per share $12. P/B?', '18 / 12', '$18 ÷ $12 = 1.5.', tol=0.01, hint='Price ÷ book value.'))
L.independent(num('pe', 'Price $60, EPS $4. P/E?', '60 / 4', '$60 ÷ $4 = 15.', d=2))
L.independent(num('ev-ebitda', 'Market cap $2,000m, debt $600m, cash $200m, EBITDA $300m. EV/EBITDA? (1 decimal place)', '(2000 + 600 - 200) / 300', '$2,400m ÷ $300m = 8.', tol=0.05, d=3))
L.independent(num('pe', 'A company has P/E 12 and EPS $2.50. Share price?', '12 * 2.5', '12 × $2.50 = $30.', prefix='$', d=2))
L.independent(sort('multiples-limits', 'Good use or misuse?', ['Good use', 'Misuse'], [('Compare banks with banks', 0), ('Ask why one multiple is higher', 0), ('Compare a miner with a software firm', 1), ('Buy just because P/E is low', 1)], 'Compare like with like, then ask why.', d=2))
L.apply('Compare peers', 'Pick two companies in the same industry. Look up their P/E.', 'Write which is cheaper and one reason it might not be.')
L.recap('P/E = price ÷ EPS.', 'EV/EBITDA compares whole businesses.', 'Compare like with like, and ask why.')
L.review(num('pe', 'Price $24, EPS $2. P/E?', '24 / 2', '$24 ÷ $2 = 12.', d=1))
L.review(tf('multiples-limits', 'True or false: a low P/E always means a bargain.', False, 'It might signal problems.'))
L.review(blank('ev-ebitda', 'Enterprise value adds debt and subtracts ___.', ['cash', 'dividends'], 0, 'Cash is subtracted from enterprise value.'))
L.review(mcq('pb', 'P/B compares price with…', ['Book value per share', ('EBITDA', 'That is EV/EBITDA.'), ('Dividends', 'No.')], 0, 'Equity per share.'))
print(L.write())
