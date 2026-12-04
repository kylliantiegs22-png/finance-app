import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 num('cash-erosion', '$10,000 at 0% with 3% inflation for 10 years: buying power to the nearest dollar?', '10000 / 1.03^10', '$10,000 ÷ 1.03^10 ≈ $7,441.', prefix='$', tol=1, d=3),
 mcq('asset-classes', 'Which asset class usually has the biggest swings and the highest expected long-run return?', ['Shares', ('Cash', 'Cash is steadiest.'), ('Bonds', 'Between cash and shares.')], 0, 'Shares carry the most risk and expected return.'),
 num('total-return', 'Bought at $40, now $42, dividends $1. Total return in percent?', '(42 - 40 + 1) / 40 * 100', '$3 ÷ $40 = 7.5%.', suffix='%', tol=0.1, d=2),
 num('drawdown', 'A portfolio falls from $80,000 to $60,000. Drawdown?', '(80000 - 60000) / 80000 * 100', '$20,000 ÷ $80,000 = 25%.', suffix='%'),
 tf('sequencing-risk', 'True or false: bad returns early in retirement can hurt more than bad returns later.', True, 'Withdrawals during early losses shrink the balance that must recover.'),
 num('portfolio-return', '60% in A (+10%) and 40% in B (+5%). Portfolio return?', '0.6 * 10 + 0.4 * 5', '6 + 2 = 8%.', suffix='%'),
 sort('diversification', 'Sort each as spreading or concentrating risk.', ('Spreads risk', 'Concentrates risk'), [('A broad index fund', 0), ('Shares across industries', 0), ('All savings in one company', 1), ('One country only', 1)], 'Spreading reduces single-name risk.'),
 mcq('time-horizon', 'Money needed in 12 months usually belongs…', ['Somewhere stable', ('All in shares', 'A fall could leave you short.'), ('In a lottery', 'No.')], 0, 'Short horizons need stability.'),
 num('fee-compounding', 'A 1% fee turns 7% growth into 6%. On $10,000 over 30 years, how many dollars is the gap to the nearest hundred?', '10000 * 1.07^30 - 10000 * 1.06^30', '$76,123 − $57,435 ≈ $18,700.', prefix='$', tol=100, d=3),
 num('guaranteed-return', 'Repaying $6,000 of a 20% debt saves how much in a year?', '6000 * 0.2', '$6,000 × 20% = $1,200.', prefix='$'),
 match('loss-aversion', 'Match each bias to its effect.', [('Loss aversion', 'Panic selling'), ('Recency bias', 'Chasing last year\'s winner'), ('Herd behaviour', 'Buying because everyone is')], 'Each is a shortcut that can mislead.'),
 num('real-return', 'Earlier unit: nominal 7%, inflation 3%. Real return estimate?', '7 - 3', '7% − 3% is about 4% in real terms.', suffix='%'),
]
write_check(6, 'Unit 6 check: Investing fundamentals', qs)
print('ok')
