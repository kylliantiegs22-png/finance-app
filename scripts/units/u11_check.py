import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 mcq('debt-vs-equity', 'Which funding requires fixed repayments?', ['Debt', ('Equity', 'Equity holders share in profits instead.')], 0, 'Debt has fixed repayments.'),
 num('dilution', 'You own 1,000,000 of 40,000,000 shares and 10,000,000 new shares are issued. New ownership %?', '1000000 / 50000000 * 100', '1m ÷ 50m = 2%.', suffix='%'),
 num('cost-of-debt', 'Loan rate 9%, tax 30%. After-tax cost of debt?', '9 * 0.7', '9% × 0.70 = 6.3%.', suffix='%', tol=0.01),
 num('wacc', '40% debt at 4% after tax, 60% equity at 10%. WACC?', '0.4 * 4 + 0.6 * 10', '1.6 + 6 = 7.6%.', suffix='%', tol=0.01),
 num('capm', 'Risk-free 4%, beta 1.3, premium 5%. Expected return?', '4 + 1.3 * 5', '4% + 6.5% = 10.5%.', suffix='%', tol=0.01),
 tf('beta', 'True or false: a beta above 1 means a share swings more than the market.', True, 'Higher beta, bigger swings.'),
 num('discounting', '$3,300 in 2 years at 10%. Present value?', '3300 / 1.1^2', '$3,300 ÷ 1.21 ≈ $2,727.', prefix='$', tol=1),
 num('npv', 'Cost $2,000. One cash flow of $2,420 in 2 years at 10%. NPV?', '2420 / 1.1^2 - 2000', '$2,000 − $2,000 = $0.', prefix='$', tol=1, d=3),
 mcq('npv-decision', 'A project has a positive NPV. The company should…', ['Accept it', ('Reject it', 'It adds value.')], 0, 'Positive NPV adds value.'),
 num('payback', 'Cost $36,000, yearly cash $9,000. Payback in years?', '36000 / 9000', '$36,000 ÷ $9,000 = 4.'),
 num('interest-cover', 'EBIT $150,000, interest $50,000. Interest cover?', '150000 / 50000', '$150,000 ÷ $50,000 = 3.'),
 num('payout-ratio', 'Net profit $60m, dividends $15m. Payout ratio?', '15 / 60 * 100', '$15m ÷ $60m = 25%.', suffix='%'),
 num('ccc', 'Stock 45 days, receivable 35 days, payable 30 days. Cash conversion cycle?', '45 + 35 - 30', '45 + 35 − 30 = 50 days.'),
 tf('cash-crunch', 'True or false: a profitable business can still run out of cash.', True, 'Timing of cash can fail a profitable firm.'),
]
write_check(11, 'Unit 11 check: Corporate finance', qs)
print('ok')
