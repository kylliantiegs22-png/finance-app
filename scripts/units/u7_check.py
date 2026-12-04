import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 num('market-cap', 'A company has 4,000,000 shares at $2.50. Market capitalisation?', '4000000 * 2.5', '4,000,000 × $2.50 = $10,000,000.', prefix='$', d=1),
 mcq('asx-basics', 'How does an individual normally buy shares on the ASX?', ['Through a broker', ('Directly from the ASX', 'Individuals trade through brokers.'), ('Through the ATO', 'Not related.')], 0, 'A broker places your order.'),
 num('broker-brokerage', 'A $12 fee on a $600 trade. Fee as a percentage?', '12 / 600 * 100', '$12 ÷ $600 = 2%.', suffix='%'),
 tf('settlement', 'True or false: a limit order lets you set the most you will pay.', True, 'It only fills at your price or better.'),
 num('dividends', 'A $60 share pays $3 a year. Dividend yield?', '3 / 60 * 100', '$3 ÷ $60 = 5%.', suffix='%'),
 num('gross-up', 'A fully franked cash dividend is $280. Grossed up at 30% company tax?', '280 / 0.7', '$280 ÷ 0.70 = $400.', prefix='$', d=2),
 mcq('franking', 'A franking credit represents…', ['Tax the company already paid', ('A guaranteed return', 'Nothing is guaranteed.'), ('A broker discount', 'Unrelated.')], 0, 'It stops the same profit being taxed twice.'),
 num('mer', 'A fund charges 0.8% on $25,000. Yearly fee?', '25000 * 0.008', '0.8% of $25,000 = $200.', prefix='$', d=2),
 match('etf', 'Match each to its feature.', [('ETF', 'Trades on the ASX'), ('Managed fund', 'Daily unit price'), ('Index fund', 'Copies a market')], 'Each has a distinct feature.'),
 num('fee-drag', '$10,000 at 5% a year for 10 years. End balance to the nearest dollar?', '10000 * 1.05^10', '$10,000 × 1.05^10 ≈ $16,289.', prefix='$', tol=2, d=3),
 num('bond-basics', 'A $3,000 bond pays a 4% coupon. Yearly interest?', '3000 * 0.04', '4% of $3,000 = $120.', prefix='$'),
 mcq('bond-price-rate', 'Interest rates rise. Existing bond prices usually…', ['Fall', ('Rise', 'They move opposite to rates.')], 0, 'New bonds pay more, so old ones lose value.'),
 num('rental-yield', 'Rent $30,000, costs $9,000, property $600,000. Net yield?', '(30000 - 9000) / 600000 * 100', '$21,000 ÷ $600,000 = 3.5%.', suffix='%', tol=0.01, d=3),
 order('invest-order', 'Put in a sensible order.', ['Build an emergency buffer', 'Clear expensive debt', 'Invest regularly for the long term'], 'Safety first, then growth.'),
]
write_check(7, 'Unit 7 check: Shares, funds and property', qs)
print('ok')
