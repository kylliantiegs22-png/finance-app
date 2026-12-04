import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from author import *
qs = [
 num('cost-of-debt', 'A $6,000 card balance at 20%. Interest for one year, ignoring compounding?', '6000 * 0.2', '$6,000 × 20% = $1,200.', prefix='$'),
 sort('debt-purpose', 'Sort each by what the debt buys.', ('May build income or assets', 'Mostly consumption'), [('A course that raises your pay', 0), ('A home you will live in', 0), ('Concert tickets on a card', 1), ('Takeaway on pay-later', 1)], 'Value-building borrowing can repay itself. Spending on things used up cannot.'),
 num('card-payoff-time', 'A $2,400 card balance at 15%. Interest in one month?', '2400 * 0.15 / 12', '$2,400 × 15% ÷ 12 = $30.', prefix='$'),
 mcq('card-interest-free', 'How do you keep card purchases interest-free?', ['Pay the full statement balance by the due date', ('Pay the minimum', 'You lose the interest-free period.'), ('Pay when you can', 'Late or part payment costs interest.')], 0, 'Full, on-time payment keeps purchases interest-free.'),
 num('bnpl-fees', 'A $10 late fee on a $200 pay-later order is what percentage of the order?', '10 / 200 * 100', '$10 ÷ $200 = 5%.', suffix='%'),
 tf('bnpl-stacking', 'True or false: several pay-later plans at once can crowd out rent and bills.', True, 'Each instalment is a fixed claim on your pay.'),
 num('loan-total-cost', 'A loan costs $350 a month for 48 months plus a $200 fee. Total cost?', '350 * 48 + 200', '$350 × 48 = $16,800, plus $200 = $17,000.', prefix='$', d=2),
 mcq('loan-fees-compare', 'Which number best compares two loans with different fees?', ['The comparison rate', ('The monthly payment alone', 'It ignores term and fees.'), ('The brand', 'Not a cost measure.')], 0, 'The comparison rate folds most fees in.'),
 num('credit-utilisation', '$1,800 owed on a $6,000 limit is what percent used?', '1800 / 6000 * 100', '$1,800 ÷ $6,000 = 30%.', suffix='%'),
 num('help-indexation', 'A $30,000 HELP debt is indexed 3% (an example). New balance?', '30000 * 1.03', '$30,000 × 1.03 = $30,900.', prefix='$'),
 tf('debt-early-action', 'True or false: asking a lender for hardship help works best before you miss payments.', True, 'Early contact keeps options open and limits fees.'),
 num('compound-interest', '$2,000 at 5% compounding yearly for 2 years?', '2000 * 1.05^2', '$2,000 × 1.1025 = $2,205.', prefix='$', tol=0.5, d=2),
]
write_check(3, 'Unit 3 check: Debt and credit', qs)
print('ok')
