import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 tf('price-vs-value', 'True or false: price and intrinsic value are always equal.', False, 'Price is what the market pays. Value is your estimate.'),
 num('margin-of-safety', 'Value estimate $60, price $48. Margin of safety (percent of value)?', '(60 - 48) / 60 * 100', '$12 ÷ $60 = 20%.', suffix='%'),
 num('pe', 'Price $54, EPS $3. P/E?', '54 / 3', '$54 ÷ $3 = 18.'),
 num('ev-ebitda', 'Market cap $900m, debt $400m, cash $100m, EBITDA $150m. EV/EBITDA?', '(900 + 400 - 100) / 150', '$1,200m ÷ $150m = 8.'),
 num('gordon', 'Next dividend $2.40, required return 10%, growth 4%. Value?', '2.4 / (0.10 - 0.04)', '$2.40 ÷ 0.06 = $40.', prefix='$', tol=0.01),
 mcq('ddm-sensitivity', 'In the Gordon model, if growth rises close to the required return, value…', ['Rises sharply', ('Falls', 'The denominator shrinks, so value rises.')], 0, 'Tiny r − g inflates value.'),
 num('fcf-forecast', 'NOPAT $120m, depreciation $30m, capex $50m, working capital up $10m. FCF?', '120 + 30 - 50 - 10', '$120m + $30m − $50m − $10m = $90m.', prefix='$', suffix='m'),
 num('dcf-discount', '$242m in two years at 10%. Present value?', '242 / 1.1^2', '$242m ÷ 1.21 = $200m.', prefix='$', suffix='m'),
 num('terminal-value', 'Final FCF $60m, growth 2%, WACC 8%. Terminal value?', '60 * 1.02 / (0.08 - 0.02)', '$60m × 1.02 ÷ 0.06 = $1,020m.', prefix='$', suffix='m', tol=1),
 num('equity-bridge', 'Enterprise value $1,800m, net debt $500m, 130m shares. Value per share?', '(1800 - 500) / 130', '$1,300m ÷ 130m = $10.', prefix='$', tol=0.01),
 num('portfolio-return', '70% shares at 8% and 30% bonds at 4%. Expected return?', '0.7 * 8 + 0.3 * 4', '5.6 + 1.2 = 6.8%.', suffix='%', tol=0.01),
 num('rebalancing', '$90,000 shares and $60,000 bonds, target 50/50. Dollars of shares to sell?', '90000 - 150000 * 0.5', '$90,000 − $75,000 = $15,000.', prefix='$'),
 num('sharpe', 'Return 10%, risk-free 3%, volatility 14%. Sharpe ratio?', '(10 - 3) / 14', '7 ÷ 14 = 0.5.', tol=0.01),
 sort('benchmark', 'Fair or unfair comparison?', ('Fair', 'Unfair'), [('Balanced fund vs balanced index', 0), ('Five years after fees', 0), ('Bond fund vs the share market', 1), ('One hot year', 1)], 'Match the mix and the period.'),
]
write_check(12, 'Unit 12 check: Valuation and portfolios', qs)
print('ok')
